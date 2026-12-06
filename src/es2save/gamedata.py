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

"""The game's item definitions, read from game_identifiers.json.

That file is made from the installed game by gameidentifiers.py, which the editor does when
it first runs. It tells the tools what an item is called, which attributes, affixes and catalysts it can
have, and the range of every attribute, and lists the ship colours, decals and appearance
modules there are to unlock. Everything here degrades to "unknown" when the file or an item
is missing.

The catalogue also has the game's texts in each of its languages. set_language() chooses the
language of the names and descriptions. Without the texts of a language, they are in English.
"""

import json
import os
import re
import struct
from collections.abc import Collection, Iterable, Sequence
from typing import Any

from . import gamepaths, gametexts
from .i18n import pgettext

GAME_DATA_NAME = 'game_identifiers.json'
# the sections of the catalogue that GameData reads
SECTIONS = (
    'items',
    'affixes',
    'catalysts',
    'attributes',
    'categories',
    'ship_colors',
    'ship_decals',
    'ship_modules',
    'mutators',
    'texts',
)
_TAGS = re.compile(r'</?[A-Za-z_]*>')  # rich-text markup such as <highlight>10s</>
_LABEL = re.compile(r'^(\{0\} ?[^.{}<]+|[^.{}<]+ ?\{0\})$')  # a value and a name: '{0} Armor'
_LABEL_EDGES = ' :.\u00a0\u202f'  # what is left of a label when the value is taken out

EQUIPMENT_CATEGORIES = (
    'cat_weapon',
    'cat_launcher',
    'cat_energy_core',
    'cat_shield',
    'cat_plating',
    'cat_sensor',
    'cat_thrusters',
    'cat_cargo_unit',
)
RARITIES = ['None', 'Common', 'Uncommon', 'Rare', 'Superior', 'Ascendant', 'Legendary']  # lowest first


def level_scale(meta: dict[str, Any], level: float) -> float:
    """What an attribute's range value is multiplied by on an item of an effective level
    (ItemLevel + VirtualLevelOffset), from its growth in attributes.CSV.

    'c' accumulates: growth x (1 + 2 + ... + level), which is exact against recorded values
    (x703 at level 37). '*' compounds per level from level 1, which matches the game's
    card for a level 30 Ascendant autocannon (11 x 1.13^35 = 598 kinetic damage)."""
    growth = meta.get('growth', 1)
    op = meta.get('growth_op', '*')
    if not isinstance(growth, (int, float)):
        return 1.0
    if op == 'c':
        return growth * level * (level + 1) / 2
    if op == '*':
        # the growth is first raised to a power of its own, which is 1 for everything but the
        # slot counts of ships (UItemLib::MakeAttributeInstance in the game)
        power = meta.get('growth_exp', 1)
        return (growth ** (power if isinstance(power, (int, float)) else 1)) ** (level - 1)
    return 1.0


def value_in_range(r: Sequence[Any] | None, position: float) -> float | None:
    """The unscaled value at a position in an items.CSV (min, operator, max) range."""
    if not r or not isinstance(r[0], (int, float)) or not isinstance(r[2], (int, float)):
        return None
    return r[0] + position * (r[2] - r[0])


def cache_file() -> str:
    """Where the editor writes the file when it first runs, from the installed game."""
    return os.path.join(gamepaths.cache_dir(), GAME_DATA_NAME)


def cache_to_build(game: GameData) -> str | None:
    """The cache file, if the editor must build it from the game. This is when there is no
    cache yet, or when `game` came from the cache and is outdated. None otherwise."""
    cache = cache_file()
    if not os.path.exists(cache) or (game.path == cache and game.outdated):
        return cache
    return None


def candidates(near: str | None = None) -> list[str]:
    """Where game_identifiers.json is looked for: where the editor writes it, the current
    directory, next to `near`, and this checkout."""
    here = os.path.dirname(os.path.abspath(__file__))
    out = [cache_file(), GAME_DATA_NAME]
    if near:
        out.append(os.path.join(os.path.dirname(os.path.abspath(near)), GAME_DATA_NAME))
    return out + [os.path.join(here, '..', '..', GAME_DATA_NAME)]


def find_game_data(explicit: str | None = None, near: str | None = None) -> str | None:
    """Path of game_identifiers.json: the given one, else the first of candidates() that is
    there. None if there is none."""
    if explicit:
        return explicit if os.path.exists(explicit) else None
    for c in candidates(near):
        if os.path.exists(c):
            return os.path.normpath(c)
    return None


def _float32(value: float) -> float:
    return float(struct.unpack('<f', struct.pack('<f', value))[0])


class GameData:
    def __init__(self, data: dict[str, Any] | None = None, path: str | None = None) -> None:
        data = data or {}
        self.path = path
        self.items = data.get('items', {})
        self.affixes = data.get('affixes', {})
        self.catalysts = data.get('catalysts', {})
        self.attributes = data.get('attributes', {})
        self.categories = data.get('categories', {})
        self.mutators = data.get('mutators', {})  # the modifiers of high-risk areas and rifts
        # True if an older editor wrote the catalogue. Such a catalogue does not have all the
        # sections, or its mutators have a 'weight' instead of a loot quality.
        self.outdated = bool(data) and (
            any(key not in data for key in SECTIONS) or any('loot_quality' not in m for m in self.mutators.values())
        )
        # what a ship can be made to look like (see unlocks.py)
        self.ship_colors = data.get('ship_colors', {})
        self.ship_decals = data.get('ship_decals', {})
        self.ship_modules = data.get('ship_modules', {})
        self.texts = data.get('texts', {})
        self.tr = gametexts.Texts(self.texts)
        self._marks = self._tell_apart()

    def set_language(self, language: str) -> None:
        """Shows the names and descriptions in a language of the game. A language that the
        catalogue has no texts for gives English."""
        self.tr = gametexts.Texts(self.texts, language)

    @property
    def language(self) -> str:
        return self.tr.language

    def languages(self) -> list[str]:
        """The languages the catalogue has texts in, in the order of gametexts.LANGUAGES."""
        return [code for code in gametexts.LANGUAGES if code in self.texts] or [gametexts.ENGLISH]

    def _tell_apart(self) -> dict[str, tuple[str, str]]:
        """{catalyst: (kind, mark)}: the game gives some catalysts the same name (Kinetic Damage
        comes as an uncommon +15% and a rare +30%). Those get what they do after the name, or
        their rarity where the data does not say. The kind is 'change' or 'rarity'."""
        named: dict[str, list[str]] = {}
        for cid, info in self.catalysts.items():
            if info.get('is_item') and info.get('name'):
                named.setdefault(info['name'], []).append(cid)
        out = {}
        for ids in named.values():
            for cid in ids if len(ids) > 1 else ():
                changes = [v for v in self.catalysts[cid].get('modifiers', {}).values() if isinstance(v, (int, float))]
                if len(set(changes)) == 1:
                    out[cid] = ('change', '%+d%%' % round(changes[0] * 100))
                else:
                    out[cid] = ('rarity', self.item(cid).get('max_rarity', cid))
        return out

    def _told_apart(self, template: str, name: str) -> str:
        kind, mark = self._marks.get(template, ('', ''))
        if kind == 'rarity':
            mark = '(%s)' % self.rarity_name(mark)
        return '%s %s' % (name, mark) if mark else name

    def _item_text(self, template: str, field: str, suffix: str) -> str:
        """The raw text of an item's field in the chosen language, as the game has it, with
        its grammar. The English text of the catalogue if there is no translation."""
        english = self.item(template).get(field) or ''
        return self.tr.find(english, 'Items', '%s %s' % (template, suffix)) or english

    @classmethod
    def load(cls, explicit: str | None = None, near: str | None = None) -> GameData:
        path = find_game_data(explicit, near)
        if not path:
            return cls()
        with open(path) as f:
            return cls(json.load(f), path)

    def __bool__(self) -> bool:
        return bool(self.items)

    # ---- items

    def item(self, template: str) -> dict[str, Any]:
        return self.items.get(template, {})

    def name(self, template: str) -> str:
        if not self.item(template).get('name'):
            return template
        return self._told_apart(template, gametexts.plain(self._item_text(template, 'name', 'Name')))

    def item_name(self, template: str, affix: str | None = None) -> str:
        """'Primed Shield': the template's name with the affix, as the game shows it. In some
        languages the affix comes after the name, or takes the gender of the name."""
        if not affix or affix not in self.affixes or not self.item(template).get('name'):
            return self.name(template) if not affix else '%s %s' % (affix, self.name(template))
        english = self.affixes[affix].get('name') or affix
        pattern = self._affix(affix)
        if not pattern:
            return '%s %s' % (english, self.name(template))
        return self._told_apart(template, gametexts.with_affix(pattern, self._item_text(template, 'name', 'Name')))

    def item_description(self, template: str) -> str:
        """A template's description as the catalogue has it, in the chosen language."""
        return gametexts.plain(self._item_text(template, 'description', 'Description'))

    def legendary_effect(self, template: str) -> str:
        """The text of a legendary item's effect, in the chosen language."""
        return gametexts.plain(self._item_text(template, 'legendary_effect', 'Legendary'))

    def rarity_name(self, rarity: str) -> str:
        return gametexts.plain(self.tr.get('items', 'rarity_' + rarity.lower()) or '') or rarity

    def category(self, template: str) -> str:
        return self.item(template).get('main_category', '')

    def sub_category(self, template: str) -> str:
        return self.item(template).get('sub_category', '')

    def category_name(self, template: str) -> str:
        """'Shield', or the sub-category where there is one ('Rail Gun')."""
        info = self.item(template)
        cat = self.categories.get(info.get('main_category'), {})
        english = cat.get('sub_categories', {}).get(info.get('sub_category')) or cat.get('name', '')
        return self.translate(english)

    def translate(self, english: str, namespace: str = 'Items') -> str:
        """Any English text of the catalogue in the chosen language, or as it is."""
        return gametexts.plain(self.tr.find(english, namespace) or '') or english

    def area_mutator(self, attribute: str) -> bool:
        """Whether a mutator can occur in a high-risk area, and thus on a signal decoder. True
        if the catalogue has no mutators table."""
        if not self.mutators:
            return True
        return bool(self.mutators.get(attribute, {}).get('high_risk_areas'))

    def loot_quality(self, attributes: Iterable[str]) -> float | None:
        """The loot quality of an area with these mutators, as a fraction (0.3 is +30%). The
        value is the sum of their bonuses, as UItemLib::GetMutatorValueSum calculates it. A
        signal decoder's card shows it as a percentage. Attributes that are not mutators add 0.
        Returns None if the catalogue has no mutators table."""
        if not self.mutators:
            return None
        total = 0.0  # the game adds the bonuses as float32 values, in the order of the attributes
        for a in attributes:
            total = _float32(total + _float32(self.mutators.get(a, {}).get('loot_quality', 0)))
        return total

    def is_equipment(self, template: str) -> bool:
        return self.category(template) in EQUIPMENT_CATEGORIES

    def rarities(self, template: str) -> list[str]:
        """The rarities the template allows, lowest first. While the game may not generate
        certain equipment at Ascendant quality, it always allows Superior equipment to be
        upgraded to Ascendant."""
        info = self.item(template)
        lo, hi = info.get('min_rarity'), info.get('max_rarity')
        if lo not in RARITIES or hi not in RARITIES:
            return list(RARITIES)
        if hi == 'Superior' and self.is_equipment(template):
            hi = 'Ascendant'
        return RARITIES[RARITIES.index(lo) : RARITIES.index(hi) + 1]

    def templates(self, main_category: str | None = None) -> list[str]:
        return [t for t, d in self.items.items() if main_category is None or d['main_category'] == main_category]

    # ---- attributes

    def ranges(self, template: str) -> dict[str, list[Any]]:
        """{attribute: [min, operator, max]} in the game's attribute order."""
        return self.item(template).get('attributes', {})

    def fixed_attributes(self, template: str) -> list[str]:
        """Attributes every item of the template has (everything but the level-scaled bonus stats)."""
        return [a for a, r in self.ranges(template).items() if r[1] != '-']

    def bonus_attributes(self, template: str) -> list[str]:
        """The level-scaled stats an item rolls a few of."""
        return [a for a, r in self.ranges(template).items() if r[1] == '-']

    def attribute_name(self, attribute: str) -> str:
        """The name of an attribute. The game names only some attributes. In another language
        than English, the others get the editor's own translation (attribute_names.py), else the
        label that the item card puts next to the value ('{0} Shield Recharge Delay'), where the
        attribute has such a label."""
        meta = self.attributes.get(attribute, {})
        english = meta.get('name') or attribute.replace('_', ' ')
        text = self.tr.find(english, 'Attributes', english + ' Name') if self.tr else None
        if text:
            return gametexts.plain(text).replace('{0}', '').strip(_LABEL_EDGES) or english
        # the editor's own translation of a name that the game does not translate (attribute_names.py)
        own = pgettext('attribute', english)
        if own != english or not self.tr:
            return own
        for field in ('format', 'short_format'):
            if _LABEL.match(meta.get(field) or ''):
                local = gametexts.plain(self._format(attribute, field))
                if local.count('{0}') == 1:
                    return local.replace('{0}', '').strip(_LABEL_EDGES) or english
        return english

    def _format(self, attribute: str, field: str) -> str:
        """An attribute's sentence ('format') or short sentence ('short_format') in the chosen
        language, with its markup."""
        meta = self.attributes.get(attribute, {})
        english = meta.get(field) or ''
        key = (meta.get('name') or '') + ' Description' if field == 'format' else ''
        return self.tr.find(english, 'Attributes', key) or english

    def range_value(self, template: str, attribute: str, position: float) -> float | None:
        """The unscaled value at a position in the attribute's range, or None."""
        return value_in_range(self.ranges(template).get(attribute), position)

    def format_value(self, attribute: str, value: float | None, precise: bool = True) -> str:
        """A value with its unit: percentages, metres (stored as centimetres), seconds.
        With precise=False it is rounded the way the game's item cards show it."""
        if value is None:
            return ''
        meta = self.attributes.get(attribute, {})
        kind, unit = meta.get('type', ''), meta.get('unit', '')
        if kind == 'percent' or unit == '%':
            number, unit = value * 100, '%'
        elif unit in ('m', 'm/s', 'm/s^2'):
            number = value / 100  # distances are stored in centimetres
        elif unit == 'km':
            number = value / 100000
        else:
            number = value
        if precise:
            return _number(number) + unit
        sign = '+' if meta.get('prefix') == '+' and number > 0 else ''
        if 'decimals' in meta:  # how many decimals the game shows for this attribute
            if abs(number) >= 10000 and unit != '%':
                return '%s%.1fk%s' % (sign, number / 1000, unit)  # '18.0k', as the game writes it
            # decimals are dropped from large values: the game writes 11.5/s but 1895/s
            decimals = meta['decimals'] if abs(number) < 1000 else 0
            return '%s%.*f%s' % (sign, decimals, number, unit)
        if kind == 'float' and abs(number) < 100:
            return sign + ('%.1f' % number).rstrip('0').rstrip('.') + unit
        return '%s%d%s' % (sign, round(number), unit)

    def read_value(self, attribute: str, text: str) -> float | None:
        """The stored value of typed text. The text has the format that format_value writes, with
        or without the unit. None if the text is not a number."""
        meta = self.attributes.get(attribute, {})
        kind, unit = meta.get('type', ''), meta.get('unit', '')
        if kind == 'percent':
            unit = '%'
        text = text.strip()
        if unit and text.endswith(unit):
            text = text[: -len(unit)].strip()
        thousands = text.lower().endswith('k')
        try:
            number = float(text[:-1] if thousands else text) * (1000 if thousands else 1)
        except ValueError:
            return None
        if unit == '%':
            return number / 100
        if unit in ('m', 'm/s', 'm/s^2'):
            return number * 100
        if unit == 'km':
            return number * 100000
        return number

    def stat_text(self, attribute: str, value: float | None) -> str:
        """An attribute as an item card states it: the short sentence where the game has one
        ('11.5/s Fire Rate'), else the full one ('10% of kinetic damage bypasses the shield.'),
        else the value and the attribute's name."""
        meta = self.attributes.get(attribute, {})
        shown = self.format_value(attribute, value, precise=False)
        template = self._format(attribute, 'short_format' if meta.get('short_format') else 'format')
        template = gametexts.plain(template) if template != '{0}' else template
        if '{0}' in template and template != '{0}':
            return _TAGS.sub('', template.replace('{0}', shown))
        if template and '{0}' not in template:
            return _TAGS.sub('', template)
        return '%s %s' % (shown, self.attribute_name(attribute))

    def modifier(self, item_affix: str, catalysts: Iterable[str], attribute: str) -> float:
        """The combined multiplier an item's prefix and catalysts apply to an attribute:
        affixes.csv and catalysts.csv list them as fractions (0.15 is +15%)."""
        factor = 1.0
        sources = [self.affixes.get(item_affix, {})] + [self.catalysts.get(c, {}) for c in catalysts]
        for source in sources:
            change = source.get('modifiers', {}).get(attribute)
            if isinstance(change, (int, float)):
                factor *= 1 + change
        return factor

    # ---- affixes and catalysts

    def _in_scope(self, scope: Collection[str], template: str) -> bool:
        info = self.item(template)
        return template in scope or info.get('main_category') in scope or info.get('sub_category') in scope

    def affixes_for(self, template: str) -> list[str]:
        return [a for a, d in self.affixes.items() if self._in_scope(d['applies_to'], template)]

    def catalysts_for(self, template: str) -> list[str]:
        """Catalysts that fit the template and exist as items in the game."""
        return [c for c, d in self.catalysts.items() if d.get('is_item') and self._in_scope(d['applies_to'], template)]

    def description(self, template: str) -> str:
        """A template's description with its {placeholders} filled in. They name attributes
        of the template's own definition, each with a single value (catalysts, perks)."""
        text = self.item_description(template)

        def value(match: re.Match[str]) -> str:
            v = self.range_value(template, match.group(1), 0.0)
            return match.group(0) if v is None else self.format_value(match.group(1), v, precise=False)

        return _TAGS.sub('', re.sub(r'\{(\w+)\}', value, text))

    def catalyst_description(self, catalyst: str) -> str:
        return self.description(catalyst)

    def attribute_text(self, attribute: str, value: float | None) -> str:
        """The sentence the game shows for an attribute ('Gains 50% shield and armor
        piercing.'), from its format string, or '' when it has none of its own."""
        template = gametexts.plain(self._format(attribute, 'format'))
        if not template or template == '{0}':
            return ''
        text = template.replace('{0}', self.format_value(attribute, value, precise=False))
        return _TAGS.sub('', text)

    def affix_name(self, affix: str) -> str:
        """The affix on its own, in the form it takes before a neuter singular noun."""
        english = self.affixes.get(affix, {}).get('name') or affix
        pattern = self._affix(affix)
        return gametexts.plain(pattern.replace('{ItemName}', '')) if pattern else english

    def _affix(self, affix: str) -> str | None:
        """The text of an affix in the chosen language, with {ItemName} where the item's
        name goes. None in English, or if the game has no text for the affix."""
        return self.tr.get('Item Affix Names', affix + ' Name') if self.tr else None

    def catalyst_name(self, catalyst: str) -> str:
        """A catalyst's name without the 'Catalyst: ' in front of it."""
        english = self.catalysts.get(catalyst, {}).get('name') or self.item(catalyst).get('name') or ''
        if not english:
            return catalyst
        name = gametexts.plain(self.tr.find(english, 'Items', catalyst + ' Name') or english)
        if english.startswith('Catalyst: ') and ': ' in name:
            name = name.split(': ', 1)[1]
        return self._told_apart(catalyst, name)

    def ship_color_name(self, color: str) -> str:
        return self.translate(self.ship_colors.get(color, {}).get('name') or '', 'colors') or color

    def ship_decal_name(self, decal: str) -> str:
        return self.translate(self.ship_decals.get(decal, {}).get('name') or '', 'decals') or decal


def _number(value: float) -> str:
    if abs(value - round(value)) < 5e-3 or abs(value) >= 1000:
        return '%d' % round(value)
    return ('%.2f' % value).rstrip('0').rstrip('.')
