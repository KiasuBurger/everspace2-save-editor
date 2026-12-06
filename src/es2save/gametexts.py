# Copyright (C) 2026 KiasuBurger
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""The game's own translations of the names and descriptions that the editor shows.

The game keeps its texts in ES2/Content/Localization/ShortTexts/<language>/ShortTexts.locres
inside pakchunk0-Windows.pak. A .locres file maps (namespace, key) to a text. Every language
has the same keys. The editor keeps the namespaces in NAMESPACES, for all languages, in the
'texts' section of the catalogue (see gameidentifiers.py).

The data files give each text in English. Texts.find gets the translation of such an English
text. It looks for the English text among the English texts of the game, and then takes the
text that has the same key in the other language. A key can be given for texts that the data
files and the game write in different ways.

The game puts grammar in some texts:

    {0}|genderedNoun(Energiekern,m)          an item name: the noun, its gender and number
    {0}|genderAdv(Beschleunigter,...) {ItemName}
                                             an affix: one form for each gender and number
    {X}|gender(der,die)                      a form for each gender of argument X
    {X}|plural(one=Slot,other=Slots)         a form for each count of argument X

with_affix() and plain() apply these rules.
"""

import difflib
import os
import re
import struct
from collections.abc import Iterable
from typing import Any

from . import gamepaths, pak

LOCALIZATION = 'ES2/Content/Localization/ShortTexts/'
ENGLISH = 'en'
# the name of each language of the game in that language, in the order the game lists them
LANGUAGES = {
    'en': 'English',
    'cs': 'Čeština',
    'de': 'Deutsch',
    'es': 'Español',
    'fr': 'Français',
    'it': 'Italiano',
    'ja': '日本語',
    'ko': '한국어',
    'pl': 'Polski',
    'pt': 'Português',
    'ru': 'Русский',
    'zh-Hans': '简体中文',
    'zh-Hant': '繁體中文',
}
# the namespaces of the texts that the editor shows, in the order Texts.find prefers them
NAMESPACES = (
    'Items',
    'Attributes',
    'Item Affix Names',
    'items',
    'colors',
    'decals',
    'ship_modules',
    'Item Sets',
)
# Steam's names of the languages that the game has
STEAM_LANGUAGES = {
    'english': 'en',
    'czech': 'cs',
    'german': 'de',
    'spanish': 'es',
    'latam': 'es',
    'french': 'fr',
    'italian': 'it',
    'japanese': 'ja',
    'koreana': 'ko',
    'polish': 'pl',
    'portuguese': 'pt',
    'brazilian': 'pt',
    'russian': 'ru',
    'schinese': 'zh-Hans',
    'tchinese': 'zh-Hant',
}

Strings = dict[str, dict[str, str]]  # {namespace: {key: text}}

_TAGS = re.compile(r'</?[A-Za-z_]*>')  # rich-text markup such as <highlight>10s</>
_NOUN = re.compile(r'\{\w+\}\|genderedNoun\(([^)]*)\)')
_ADJECTIVE = re.compile(r'\{\w+\}\|genderAdv\(([^)]*)\)')
_GENDER = re.compile(r'\{\w+\}\|gender\(([^)]*)\)')
_PLURAL = re.compile(r'\{\w+\}\|plural\(([^)]*)\)')
_GENDERS = 'mfn'
SIMILAR = 0.9  # how alike two English texts are when Texts.find takes one for the other


# ---------------------------------------------------------------- .locres files


def parse_locres(data: bytes) -> Strings:
    """The texts of a .locres file of version 0 to 3, as {namespace: {key: text}}."""
    p = 0

    def take(fmt: str) -> Any:
        nonlocal p
        values = struct.unpack_from('<' + fmt, data, p)
        p += struct.calcsize('<' + fmt)
        return values[0]

    def string() -> str:
        nonlocal p
        n = take('i')
        if n < 0:
            text = data[p : p - 2 * n].decode('utf-16-le')
            p -= 2 * n
        else:
            text = data[p : p + n].decode('latin-1')
            p += n
        return text.rstrip('\0')

    p = 16  # the magic GUID
    version = take('B')
    if version > 3:
        raise ValueError('a .locres of version %d' % version)
    strings_at = take('q')
    if version >= 2:
        take('I')  # the number of entries
    keys_at = p
    p = strings_at
    strings = []
    for _ in range(take('i')):
        strings.append(string())
        if version >= 2:
            take('i')  # how many keys use the string
    p = keys_at
    out: Strings = {}
    for _ in range(take('I')):
        if version >= 2:
            take('I')  # the hash of the namespace
        namespace = string()
        for _ in range(take('I')):
            if version >= 2:
                take('I')  # the hash of the key
            key = string()
            take('I')  # the hash of the source string
            out.setdefault(namespace, {})[key] = strings[take('i')]
    return out


def read(game: str, namespaces: Iterable[str] = NAMESPACES) -> dict[str, Strings]:
    """The texts of the game installed at `game`, as {language: {namespace: {key: text}}}.
    Only the given namespaces are kept. Raises OSError, or ValueError if the game's files
    are not as expected."""
    wanted = set(namespaces)
    files = pak.read_files(game, LOCALIZATION, lambda name: name.endswith('/ShortTexts.locres'))
    out = {}
    for name, data in files.items():
        try:
            texts = parse_locres(data)
        except struct.error, IndexError, UnicodeDecodeError:
            raise ValueError('%s is damaged' % name) from None
        out[name.split('/')[0]] = {ns: keys for ns, keys in texts.items() if ns in wanted}
    if ENGLISH not in out:
        raise ValueError('the game has no English texts')
    return out


# ---------------------------------------------------------------- the game's language


def language_code(name: str) -> str | None:
    """The language of the game that a culture name ('de-DE', 'zh-CN', 'pt-BR') or a Steam
    language name ('german') is, or None."""
    name = name.strip()
    if name.lower() in STEAM_LANGUAGES:
        return STEAM_LANGUAGES[name.lower()]
    parts = name.replace('_', '-').split('-')
    first = parts[0].lower()
    if first == 'zh':
        rest = [p.lower() for p in parts[1:]]
        return 'zh-Hant' if {'hant', 'tw', 'hk', 'mo'} & set(rest) else 'zh-Hans'
    return first if first in LANGUAGES else None


def _ini_culture(path: str) -> str | None:
    """The Culture of the [Internationalization] section of an .ini file, or None."""
    section = ''
    try:
        with open(path, encoding='utf-8-sig', errors='replace') as f:
            for line in f:
                line = line.strip()
                if line.startswith('['):
                    section = line
                elif section == '[Internationalization]' and line.startswith('Culture='):
                    return line.split('=', 1)[1]
    except OSError:
        pass
    return None


def _steam_language(game: str) -> str | None:
    """The language that Steam is set to give the game, from the game's app manifest."""
    manifest = os.path.join(os.path.dirname(os.path.dirname(game)), 'appmanifest_%s.acf' % gamepaths.STEAM_APP)
    try:
        with open(manifest, encoding='utf-8', errors='replace') as f:
            for line in f:
                parts = line.split('"')
                if len(parts) >= 4 and parts[1] == 'language':
                    return parts[3]
    except OSError:
        pass
    return None


def game_language(game: str | None) -> str:
    """The language the game shows its texts in. This is the culture in the game's own
    settings, else the language that Steam gives the game, else English."""
    saves = gamepaths.find_save_dir()
    if saves:
        config = os.path.join(os.path.dirname(saves), 'Config', 'Windows')
        for name in ('GameUserSettings.ini', 'Engine.ini', 'Game.ini'):
            culture = _ini_culture(os.path.join(config, name))
            if culture and language_code(culture):
                return language_code(culture) or ENGLISH
    steam = _steam_language(game) if game else None
    return (steam and language_code(steam)) or ENGLISH


# ---------------------------------------------------------------- grammar


def _arguments(text: str) -> list[str]:
    return [a.strip() for a in text.split(',')]


def noun(text: str) -> tuple[str, str, bool]:
    """(noun, gender, plural) of an item name. The gender is 'm', 'f' or 'n'. A name with no
    grammar is a neuter singular noun."""
    m = _NOUN.search(text)
    if not m:
        return plain(text), 'n', False
    args = _arguments(m.group(1))
    gender = next((a for a in args[1:] if a in _GENDERS), 'n')
    plural = 'p' in args[1:]
    if plural and gender == 'n' and 'n' not in args[1:]:
        gender = 'm'  # a plural with no gender: the masculine plural form
    return plain(text[: m.start()] + args[0] + text[m.end() :]), gender, plural


def adjective(forms: list[str], gender: str, plural: bool) -> str:
    """The form of an affix that agrees with a noun. The forms are, in the order the game
    gives them: masculine, feminine and neuter singular, then the plural. A language with
    five forms has a masculine and a feminine plural. A language with six forms has a
    plural for each gender."""
    index = _GENDERS.index(gender) if gender in _GENDERS else 2
    if plural and len(forms) > 3:
        index = 3 + (min(index, len(forms) - 4))
    return forms[min(index, len(forms) - 1)] if forms else ''


def with_affix(affix: str, name: str) -> str:
    """An item name with its affix: the affix's text with {ItemName} filled in, and the form
    of the affix that agrees with the item name."""
    item, gender, plural = noun(name)
    m = _ADJECTIVE.search(affix)
    if m:
        affix = affix[: m.start()] + adjective(_arguments(m.group(1)), gender, plural) + affix[m.end() :]
    if '{ItemName}' not in affix:
        affix += ' {ItemName}'
    return re.sub(r'\s+', ' ', plain(affix).replace('{ItemName}', item)).strip()


def plain(text: str) -> str:
    """A text with no grammar and no markup: a noun or an affix takes its first form, a
    gender its first form, and a plural its 'other' form."""
    text = _NOUN.sub(lambda m: _arguments(m.group(1))[0], text)
    text = _ADJECTIVE.sub(lambda m: _arguments(m.group(1))[0], text)
    text = _GENDER.sub(lambda m: _arguments(m.group(1))[0], text)

    def other(m: re.Match[str]) -> str:
        forms = dict(f.split('=', 1) for f in _arguments(m.group(1)) if '=' in f)
        return forms.get('other') or next(iter(forms.values()), '')

    text = _PLURAL.sub(other, text)
    return _TAGS.sub('', text).strip()


# ---------------------------------------------------------------- lookups


def _normal(text: str) -> str:
    return re.sub(r'\s+', ' ', plain(text)).replace('…', '...').lower()


class Texts:
    """The texts of one language, with the English texts to find them by."""

    def __init__(self, texts: dict[str, Strings] | None = None, language: str = ENGLISH) -> None:
        texts = texts or {}
        self.language = language if language in texts else ENGLISH
        self.english = texts.get(ENGLISH, {})
        self.local = texts.get(self.language, {})
        self._sources: dict[str, list[tuple[str, str]]] | None = None

    def __bool__(self) -> bool:
        return self.language != ENGLISH and bool(self.local)

    def _index(self) -> dict[str, list[tuple[str, str]]]:
        """{English text: [(namespace, key), ...]}, in the order of NAMESPACES."""
        if self._sources is None:
            self._sources = {}
            order = list(NAMESPACES) + sorted(set(self.english) - set(NAMESPACES))
            for ns in order:
                for key, text in self.english.get(ns, {}).items():
                    self._sources.setdefault(_normal(text), []).append((ns, key))
        return self._sources

    def get(self, namespace: str, key: str) -> str | None:
        """The text of a key in this language, as the game has it, or None. A text of only
        white space is a text that the game has no translation for."""
        text = self.local.get(namespace, {}).get(key)
        return text if text and text.strip() else None

    def find(self, english: str, namespace: str = '', key: str = '') -> str | None:
        """The text in this language, as the game has it, that has the English text `english`.
        A namespace prefers its own texts when the English text occurs more than once. The
        key is the text's own key, if it has one. It is used when the game writes the English
        text in another way than the data files do, if the two English texts are similar.
        Two attributes can share a name, and thus a key. None if there is no such text."""
        if not self or not english:
            return None
        hits = self._index().get(_normal(english), [])
        if (namespace, key) in hits:
            return self.get(namespace, key)
        for ns, k in sorted(hits, key=lambda hit: hit[0] != namespace):
            text = self.get(ns, k)
            if text:
                return text
        source = self.english.get(namespace, {}).get(key, '') if key else ''
        if source and difflib.SequenceMatcher(None, _normal(source), _normal(english)).ratio() >= SIMILAR:
            return self.get(namespace, key)
        return None
