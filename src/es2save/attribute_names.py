# Written by scripts/translations.py attributes: do not change it here.

"""The names of the item attributes that the game does not translate. The game shows an
attribute only as a sentence on the item card, but the editor also shows the name of the
attribute. GameData.attribute_name translates these names with the context 'attribute'."""

from .i18n import NC_

NAMES = (
    # TRANSLATORS: the item card says "ARC-9000 damage increases by {0} every second after being fired."
    NC_('attribute', 'ARC-9000 Damage Increase'),
    # TRANSLATORS: the item card says "When ARC-9000 is manually detonated, gain {0} increased ARC-9000 shockwave damage."
    NC_('attribute', 'ARC-9000 Damage Increase Shockwave'),
    # TRANSLATORS: the item card says "Take {0} reduced damage from ARC-9000 explosion."
    NC_('attribute', 'ARC-9000 Protection'),
    # TRANSLATORS: the item card says "Activating ARC-9000 fully restores secondary weapon energy."
    NC_('attribute', 'ARC-9000 Use Restores Secondary'),
    # TRANSLATORS: the item card says "+{0} armor damage reduction."
    NC_('attribute', 'All Modules Armor Damage Reduction'),
    # TRANSLATORS: the item card says "+{0} hull damage reduction."
    NC_('attribute', 'All Modules Hull Damage Reduction'),
    # TRANSLATORS: the item card says "+{0} shield damage reduction."
    NC_('attribute', 'All Modules Shield Damage Reduction'),
    # TRANSLATORS: the item card says "Annihilator Virus deals {0} increased damage per infected target."
    NC_('attribute', 'Annihilator Virus Damage Increase'),
    # TRANSLATORS: the item card says "{0} increased damage against armor."
    NC_('attribute', 'Anti Armor'),
    # TRANSLATORS: the item card says "Enemy missiles only deal half of their energy damage to the shield."
    NC_('attribute', 'Anti Missile Shield'),
    # TRANSLATORS: the item card says "{0} of energy damage bypasses the armor."
    NC_('attribute', 'Armor Piercing'),
    # TRANSLATORS: the item card says "After 10s of not being hit, gain {0} armor recovery every second, up to half total armor."
    NC_('attribute', 'Armor Recovery while not hit'),
    # TRANSLATORS: the item card says "{0} of armor regeneration on kill also applies to hull."
    NC_('attribute', 'Armor Regeneration on kill also restores hull'),
    # TRANSLATORS: the item card says "Activating Quantum Tether instantly repairs {0} of armor."
    NC_('attribute', 'Armor Repair'),
    # TRANSLATORS: the item card says "{0} increased armor repair per kill."
    NC_('attribute', 'Armor Repair Increase'),
    # TRANSLATORS: the item card says "Killing an enemy temporarily increases this weapon's damage by {0} up to 25% for 8 seconds."
    NC_('attribute', 'Bonus Damage On Kill'),
    # TRANSLATORS: the item card says "Deals {0} bonus damage against Ancients and Ancient-controlled units."
    NC_('attribute', 'Bonus Damage vs Ancients'),
    # TRANSLATORS: the item card says "Deals {0} bonus damage against Capital Ships."
    NC_('attribute', 'Bonus Damage vs Capital Ships'),
    # TRANSLATORS: the item card says "Deals {0} bonus damage against G&B."
    NC_('attribute', 'Bonus Damage vs G&B'),
    # TRANSLATORS: the item card says "Deals {0} bonus damage against Okkar."
    NC_('attribute', 'Bonus Damage vs Okkar'),
    # TRANSLATORS: the item card says "Deals {0} bonus damage against Outlaws."
    NC_('attribute', 'Bonus Damage vs Outlaws'),
    # TRANSLATORS: the item card says "Deals {0} bonus damage against Turrets."
    NC_('attribute', 'Bonus Damage vs Turrets'),
    # TRANSLATORS: the item card says "The last shot before running out of energy deals {0} more damage, can only occur once every 5 seconds."
    NC_('attribute', 'Bonus damage on last shot'),
    # TRANSLATORS: the item card says "{0} increased boost energy regeneration during Shadow Strike."
    NC_('attribute', 'Boost Energy Regeneration'),
    # TRANSLATORS: the item card says "When entering a location, gain {0} increased boost and fire rate for 60s."
    NC_('attribute', 'Buff on enter location'),
    # TRANSLATORS: the item card says "Consumables have a {0} chance not to be spent upon use."
    NC_('attribute', 'Chance not spend consumable'),
    # TRANSLATORS: the item card says "{0} chance for each hit to deal its damage as area damage in a 200m radius."
    NC_('attribute', 'Chance to deal AOE damage on-hit'),
    # TRANSLATORS: the item card says "Hull damage has a {0} chance to be ignored."
    NC_('attribute', 'Chance to ignore hull damage'),
    # TRANSLATORS: the item card says "Devices have a {0} chance to instantly reset their cooldown when used."
    NC_('attribute', 'Chrono Battery Effect'),
    # TRANSLATORS: the item card says "Become cloaked for {0} after shield is depleted."
    NC_('attribute', 'Cloak After Shield Down'),
    # TRANSLATORS: the item card says "{0} increased cloaking duration."
    NC_('attribute', 'Cloak Duration'),
    # TRANSLATORS: the item card says "{0} Collision Damage"
    NC_('attribute', 'Collision Damage'),
    # TRANSLATORS: the item card says "Convert mines instead of triggering them when flying close without boosting."
    NC_('attribute', 'Convert Mines'),
    # TRANSLATORS: the item card says "{0} chance with each hit to deal corrosion damage for 3 seconds."
    NC_('attribute', 'Corrosion'),
    # TRANSLATORS: the item card says "Non-critical hits increase the chance of a critical hit by {0} until a critical hit is made."
    NC_('attribute', 'Critical Hit Chain'),
    # TRANSLATORS: the item card says "Critical hits have a {0} chance to recharge Weapon Overdrive by 1%."
    NC_('attribute', 'Crits increase ULT'),
    # TRANSLATORS: the item card says "Can activate cruise drive with enemies nearby."
    NC_('attribute', 'Cruise Drive Override'),
    # TRANSLATORS: the item card says "{0} increased primary weapon damage."
    NC_('attribute', 'Damage Increase'),
    # TRANSLATORS: the item card says "{0} damage reduction while boost energy is at 100%."
    NC_('attribute', 'Damage Reduction on full boost energy'),
    # TRANSLATORS: the item card says "{0} chance for each shot to increase all damage dealt to the target's hull by 100% for 5s."
    NC_('attribute', 'Destabilizer'),
    # TRANSLATORS: the item card says "{0} reduced enemy detection range."
    NC_('attribute', 'Detection Range'),
    # TRANSLATORS: the item card says "Using a device restores {0} shields."
    NC_('attribute', 'Device Powers Shield'),
    # TRANSLATORS: the item card says "{0} increased device activation range."
    NC_('attribute', 'Device Range Passive'),
    # TRANSLATORS: the item card says "Using a device restores {0} boost energy."
    NC_('attribute', 'Device restores boost'),
    # TRANSLATORS: the item card says "Enemy support drones within {0} range have passive abilities disrupted and disabled."
    NC_('attribute', 'Disable Passive from Enemy drones'),
    # TRANSLATORS: the item card says "When a drone is destroyed, gain {0} increased weapon damage for 6s."
    NC_('attribute', 'Drone Death Damage Bonus'),
    # TRANSLATORS: the item card says "Drones are immune to all debuff conditions."
    NC_('attribute', 'Drone Debuff Immunity'),
    # TRANSLATORS: the item card says "Drones violently explode on death, damaging and slowing nearby enemies."
    NC_('attribute', 'Drone Explosion'),
    # TRANSLATORS: the item card says "Drones regenerate {0} hull per second."
    NC_('attribute', 'Drone Regeneration'),
    # TRANSLATORS: the item card says "When a drone is destroyed, the drone has a {0} chance to be reconstructed instantly."
    NC_('attribute', 'Drone instant revive chance'),
    # TRANSLATORS: the item card says "When colliding with an enemy, the enemy becomes EMP'd for {0}."
    NC_('attribute', 'EMP on collision'),
    # TRANSLATORS: the item card says "{0} Output at stop"
    NC_('attribute', 'Energy Core Stand Still Recharge Bonus'),
    # TRANSLATORS: the item card says "{0} increased energy recharge rate for each enemy within 500m."
    NC_('attribute', 'Energy Recharge Increase for Enemy in Range'),
    # TRANSLATORS: the item card says "{0} experience per kill."
    NC_('attribute', 'Experience per kill'),
    # TRANSLATORS: the item card says "{0} reduced damage from enemy explosives."
    NC_('attribute', 'Explosive Damage Reduction'),
    # TRANSLATORS: the item card says "On primary weapon critical hit: {0} chance to fire a free missile at the locked target. 1.5s cooldown. 60% reduced damage / effect."
    NC_('attribute', 'Fire Missile Critical'),
    # TRANSLATORS: the item card says "Damage is increased by {0} every second fire is held up to a maximum of 100%."
    NC_('attribute', 'Full Auto'),
    # TRANSLATORS: the item card says "While shields are fully charged, gain {0} reduced boost energy and weapon energy consumption."
    NC_('attribute', 'Full Charged Shields less consumption'),
    # TRANSLATORS: the item card says "Weapon damage increases by {0} when standing still."
    NC_('attribute', 'Full Stop'),
    # TRANSLATORS: the item card says "Fully charged shots destabilize the target for {0}."
    NC_('attribute', 'Fully charged shots destabilize target'),
    # TRANSLATORS: the item card says "Within 200m range, primary weapons gain {0} shield and armor piercing."
    NC_('attribute', 'Gain Piercing at range'),
    # TRANSLATORS: the item card says "Can grab and throw drones."
    NC_('attribute', 'Grab Drones'),
    # TRANSLATORS: the item card says "{0} increased boost speed."
    NC_('attribute', 'Gunship Boost Bonus'),
    # TRANSLATORS: the item card says "When using a consumable, restore {0} armor."
    NC_('attribute', 'Gunship Consumable gains Armor'),
    # TRANSLATORS: the item card says "{0} bonus damage against drones."
    NC_('attribute', 'Gunship Drone Damage'),
    # TRANSLATORS: the item card says "Repair 30% of the kinetic damage dealt as hull hitpoints with each hit."
    NC_('attribute', 'Heal on Hit'),
    # TRANSLATORS: the item card says "{0} chance to regenerate 20% of hull hitpoints with each kill."
    NC_('attribute', 'Heal on Kill'),
    # TRANSLATORS: the item card says "Primary weapon hits refund {0} of their energy cost."
    NC_('attribute', 'Hit Refund'),
    # TRANSLATORS: the item card says "{0} reduced damage from enemy drones."
    NC_('attribute', 'Hostile Drone Damage'),
    # TRANSLATORS: the item card says "{0} increased cruise mode speed."
    NC_('attribute', 'Increase Cruise Mode Speed'),
    # TRANSLATORS: the item card says "{0} increased lateral boost speed."
    NC_('attribute', 'Increase Lateral Boost Speed'),
    # TRANSLATORS: the item card says "{0} increased armor hitpoints."
    NC_('attribute', 'Increased Armor Hitpoints'),
    # TRANSLATORS: the item card says "{0} increased armor repair."
    NC_('attribute', 'Increased Armor Repair'),
    # TRANSLATORS: the item card says "{0} increased boost speed while depleted."
    NC_('attribute', 'Increased Boost Speed while Shield depleted'),
    # TRANSLATORS: the item card says "{0} increased corrosion damage."
    NC_('attribute', 'Increased Corrosion Damage'),
    # TRANSLATORS: the item card says "While firing primary weapons, gain {0} increased critical hit damage every second, to a maximum of 20%."
    NC_('attribute', 'Increased Crit Damage while'),
    # TRANSLATORS: the item card says "{0} critical hit chance."
    NC_('attribute', 'Increased Critical Hit Chance Direct'),
    # TRANSLATORS: the item card says "{0} increased critical hit damage."
    NC_('attribute', 'Increased Critical Hit Damage'),
    # TRANSLATORS: the item card says "{0} increased damage while cloaked."
    NC_('attribute', 'Increased Damage cloaked'),
    # TRANSLATORS: the item card says "{0} increased destabilized damage."
    NC_('attribute', 'Increased Destabilized Damage'),
    # TRANSLATORS: the item card says "{0} increased device damage."
    NC_('attribute', 'Increased Device Damage'),
    # TRANSLATORS: the item card says "{0} increased device range."
    NC_('attribute', 'Increased Device Range'),
    # TRANSLATORS: the item card says "{0} increased EMP duration."
    NC_('attribute', 'Increased EMP Duration'),
    # TRANSLATORS: the item card says "{0} increased EMP duration."
    NC_('attribute', 'Increased EMP duration'),
    # TRANSLATORS: the item card says "{0} increased energy damage."
    NC_('attribute', 'Increased Energy Damage'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints."
    NC_('attribute', 'Increased Hull Hitpoints'),
    # TRANSLATORS: the item card says "{0} increased hull repair."
    NC_('attribute', 'Increased Hull Repair'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Bomber."
    NC_('attribute', 'Increased Hull for Bomber'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Gunship."
    NC_('attribute', 'Increased Hull for Gunship'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Interceptor."
    NC_('attribute', 'Increased Hull for Interceptor'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Scout."
    NC_('attribute', 'Increased Hull for Scout'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Sentinel."
    NC_('attribute', 'Increased Hull for Sentinel'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Stinger."
    NC_('attribute', 'Increased Hull for Stinger'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Striker."
    NC_('attribute', 'Increased Hull for Striker'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Vanguard."
    NC_('attribute', 'Increased Hull for Vanguard'),
    # TRANSLATORS: the item card says "{0} increased hull hitpoints for Vindicator."
    NC_('attribute', 'Increased Hull for Vindicator'),
    # TRANSLATORS: the item card says "{0} increased kinetic damage."
    NC_('attribute', 'Increased Kinetic Damage'),
    # TRANSLATORS: the item card says "{0} increased primary weapon damage."
    NC_('attribute', 'Increased Primary Weapon Damage'),
    # TRANSLATORS: the item card says "{0} increased primary weapon range."
    NC_('attribute', 'Increased Primary Weapon Range'),
    # TRANSLATORS: the item card says "{0} increased secondary weapon damage."
    NC_('attribute', 'Increased Secondary Weapon Damage'),
    # TRANSLATORS: the item card says "{0} increased secondary weapon range."
    NC_('attribute', 'Increased Secondary Weapon Range'),
    # TRANSLATORS: the item card says "{0} increased shield hitpoints."
    NC_('attribute', 'Increased Shield Hitpoints'),
    # TRANSLATORS: the item card says "{0} increased ULT damage."
    NC_('attribute', 'Increased Ult Damage'),
    # TRANSLATORS: the item card says "{0} increased ULT duration."
    NC_('attribute', 'Increased Ult Duration'),
    # TRANSLATORS: the item card says "{0} increased ULT generation."
    NC_('attribute', 'Increased Ult Generation'),
    # TRANSLATORS: the item card says "{0} increased armor hitpoints for each equipped warfare device."
    NC_('attribute', 'Increased armor capacity for each support device'),
    # TRANSLATORS: the item card says "Corrosion Injector deals {0} increased damage."
    NC_('attribute', 'Increased corrosion injector damage'),
    # TRANSLATORS: the item card says "{0} increased shield capacity for each equipped support device."
    NC_('attribute', 'Increased shield capacity for each support device'),
    # TRANSLATORS: the item card says "Instantly starts recharging when depleted. Can only occur once every 20s."
    NC_('attribute', 'Instant Shield Recharge'),
    # TRANSLATORS: the item card says "When flying toward a locked enemy target beyond 1500m range, gain {0} increased speed."
    NC_('attribute', 'Interceptor Speed Increase Lockon'),
    # TRANSLATORS: the item card says "Gain {0} of invincibility after Shadow Strike ends."
    NC_('attribute', 'Invincible After ULT'),
    # TRANSLATORS: the item card says "Drones are invulnerable during Phalanx."
    NC_('attribute', 'Invulnerable Drones'),
    # TRANSLATORS: the item card says "{0} chance to jam the target's weapon system with each hit for 2 seconds."
    NC_('attribute', 'Jamming'),
    # TRANSLATORS: the item card says "Pulse Laser Turret."
    NC_('attribute', 'Laser Turret'),
    # TRANSLATORS: the item card says "The last 3 missiles do {0} damage."
    NC_('attribute', 'Last Missiles Damage Increase'),
    # TRANSLATORS: the item card says "{0} increased damage against units with a higher level than your own."
    NC_('attribute', 'Level Dependence'),
    # TRANSLATORS: the item card says "Target lock-on duration reduced by {0}."
    NC_('attribute', 'Lock Duration'),
    # TRANSLATORS: the item card says "Locked enemy targets suffer {0} speed reduction."
    NC_('attribute', 'Locked Target Speed'),
    # TRANSLATORS: the item card says "Locked enemy targets suffer {0} increased damage from drones."
    NC_('attribute', 'Locked target Drone damage buff'),
    # TRANSLATORS: the item card says "Going below {0} armor fully recharges weapon energy, can only occur once every 10 seconds."
    NC_('attribute', 'Low Armor Recharges Weapon Energy'),
    # TRANSLATORS: the item card says "When hull is 50% or lower, gain {0} hull damage reduction."
    NC_('attribute', 'Low Hull Damage Reduction'),
    # TRANSLATORS: the item card says "Going below {0} hull fully recharges shield energy, can only occur once every 60 seconds."
    NC_('attribute', 'Low Hull Recharges Shield Energy'),
    # TRANSLATORS: the item card says "Going below {0} shield fully recharges boost energy, can only occur once every 10 seconds."
    NC_('attribute', 'Low Shield Recharges Boost Energy'),
    # TRANSLATORS: the item card says "Mines are magnetic and will fly towards enemies in a {0} radius."
    NC_('attribute', 'Magnetic Mines'),
    # TRANSLATORS: the item card says "Can't be detected by mines during Shadow Strike."
    NC_('attribute', 'Mine Detection'),
    # TRANSLATORS: the item card says "Tag mines at {0} range."
    NC_('attribute', 'Mines On Radar'),
    # TRANSLATORS: the item card says "{0} chance to mine an additional resource with every resource mined."
    NC_('attribute', 'Mining Bonus'),
    # TRANSLATORS: the item card says "Gain {0} additional higher rarity resource when finishing a resource node."
    NC_('attribute', 'Mining Quality'),
    # TRANSLATORS: the item card says "Gain {0} additional resources when finishing a resource node."
    NC_('attribute', 'Mining Quantity'),
    # TRANSLATORS: the item card says "Refund {0} weapon energy when mining."
    NC_('attribute', 'Mining Refund'),
    # TRANSLATORS: the item card says "{0} chance to refund ammo when firing."
    NC_('attribute', 'Missile Ammo Refund'),
    # TRANSLATORS: the item card says "{0} damage for each second the missile flies."
    NC_('attribute', 'Missile Damage Flytime'),
    # TRANSLATORS: the item card says "Missile Defense System increases the damage of your secondary weapons by {0} while active."
    NC_('attribute', 'Missile Defense System Increase Secondary Weapon Damage'),
    # TRANSLATORS: the item card says "Lock duration is decreased by {0}."
    NC_('attribute', 'Missile Lock Duration Halfed'),
    # TRANSLATORS: the item card says "{0} increased boost speed while under missile lock."
    NC_('attribute', 'Missile Lock Speed'),
    # TRANSLATORS: the item card says "Maximum number of active drones increased by {0}."
    NC_('attribute', 'More Drones Buff'),
    # TRANSLATORS: the item card says "Cannot be damaged."
    NC_('attribute', 'No Damage'),
    # TRANSLATORS: the item card says "Cannot be intercepted."
    NC_('attribute', 'No Interception'),
    # TRANSLATORS: the item card says "While depleted, {0} increase in speed and handling."
    NC_('attribute', 'On Shield depleted gain handling and speed'),
    # TRANSLATORS: the item card says "While Weapon Overdrive is active, gain {0} increased energy orb collection range."
    NC_('attribute', 'Orb Collection Increase'),
    # TRANSLATORS: the item card says "Collecting an energy orb grants {0} increased critical hit chance for 6s, up to 20%."
    NC_('attribute', 'Orb Focus'),
    # TRANSLATORS: the item card says "Collecting an energy orb deploys an energy shield for {0}."
    NC_('attribute', 'Orb shield deploy'),
    # TRANSLATORS: the item card says "Overcharge is gained {0} faster."
    NC_('attribute', 'Overcharge faster'),
    # TRANSLATORS: the item card says "Overcharge never deflates."
    NC_('attribute', 'Overcharge never deflates'),
    # TRANSLATORS: the item card says "{0} reduced spread to all primary weapons."
    NC_('attribute', 'Projectile Spread'),
    # TRANSLATORS: the item card says "{0} increased velocity to all primary weapon projectiles."
    NC_('attribute', 'Projectile Velocity Passive'),
    # TRANSLATORS: the item card says "Flying closely behind an enemy grants {0} increased weapon damage."
    NC_('attribute', 'Rear Damage Bonus'),
    # TRANSLATORS: the item card says "Regenerates {0} weapon, shield and boost energy for each enemy stunned by EMP."
    NC_('attribute', 'Recharge Energy on EMP stun'),
    # TRANSLATORS: the item card says "When picking up loot, immediately start to recharge the shield."
    NC_('attribute', 'Recharge Shield on Loot'),
    # TRANSLATORS: the item card says "Critical hits have a 40% chance to recharge weapon energy by {0}."
    NC_('attribute', 'Recharge Weapon Energy on Critical Hit'),
    # TRANSLATORS: the item card says "Each stack of “Ethereal Resonance” reduces the hull decay during Spectral Form by {0}."
    NC_('attribute', 'Reduce hull decay for Etheral Resonance stacks'),
    # TRANSLATORS: the item card says "{0} reduced boost energy consumption."
    NC_('attribute', 'Reduced Boost Consumption'),
    # TRANSLATORS: the item card says "{0} debuff duration reduction."
    NC_('attribute', 'Reduced Debuff Duration'),
    # TRANSLATORS: the item card says "{0} reduced device cooldowns."
    NC_('attribute', 'Reduced Device Cooldown'),
    # TRANSLATORS: the item card says "Enemies within 1000m range deal {0} less damage."
    NC_('attribute', 'Reduced Enemy Damage'),
    # TRANSLATORS: the item card says "{0} hull damage reduction."
    NC_('attribute', 'Reduced Hull Damage'),
    # TRANSLATORS: the item card says "{0} reduced self-damage."
    NC_('attribute', 'Reduced Self Damage'),
    # TRANSLATORS: the item card says "{0} reduced weapon energy consumption."
    NC_('attribute', 'Reduced Weapon Energy Consumption'),
    # TRANSLATORS: the item card says "Okkar units will initially only detect you if you are  in their field of view and closer than {0}."
    NC_('attribute', 'Reduced detection range'),
    # TRANSLATORS: the item card says "{0} chance to reflect a projectile back to the unit that fired it."
    NC_('attribute', 'Reflect projectile back to instigator'),
    # TRANSLATORS: the item card says "{0} chance to reflect the shot to enemies closer than 300m."
    NC_('attribute', 'Reflect to enemies in range'),
    # TRANSLATORS: the item card says "Instantly reset all warfare device cooldowns when armor depletes (once every 2 minutes)."
    NC_('attribute', 'Reset Warefare Devices'),
    # TRANSLATORS: the item card says "When stopped, resource scanning range is increased by {0} every second, to a maximum of +50%."
    NC_('attribute', 'Resource Scanner'),
    # TRANSLATORS: the item card says "Time Extender immediately restores all weapon and boost energy."
    NC_('attribute', 'Restore Energy on ULT'),
    # TRANSLATORS: the item card says "Killing an enemy with this weapon has a {0} chance to refill your currently equipped secondary weapon by 1."
    NC_('attribute', 'Secondary Ammo Refund On Kill'),
    # TRANSLATORS: the item card says "{0} reduced energy consumption for all secondary weapons."
    NC_('attribute', 'Secondary Reduce Energy Consumption'),
    # TRANSLATORS: the item card says "While Weapon Overdrive is active, gain {0} chance to refund secondary weapons upon use."
    NC_('attribute', 'Secondary Weapon Refund'),
    # TRANSLATORS: the item card says "Autocannons deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Autocannon'),
    # TRANSLATORS: the item card says "Beam Lasers deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Beam Laser'),
    # TRANSLATORS: the item card says "Blasters deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Blaster'),
    # TRANSLATORS: the item card says "Coil Guns deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Coil Gun'),
    # TRANSLATORS: the item card says "Flaks deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Flak'),
    # TRANSLATORS: the item card says "Gauss Cannons deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Gaus Cannon'),
    # TRANSLATORS: the item card says "Mine Launchers deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Mine Launcher'),
    # TRANSLATORS: the item card says "Missile Launchers deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Missile Launcher'),
    # TRANSLATORS: the item card says "Pulse Lasers deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Pulse Laser'),
    # TRANSLATORS: the item card says "Rail Guns deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Rail Gun'),
    # TRANSLATORS: the item card says "Rocket Launchers deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Rocket Launcher'),
    # TRANSLATORS: the item card says "Scatter Guns deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Scatter Gun'),
    # TRANSLATORS: the item card says "Thermo Guns deal {0} increased damage."
    NC_('attribute', 'Sensor Increased Damage Thermo Gun'),
    # TRANSLATORS: the item card says "{0} increased shield hitpoints."
    NC_('attribute', 'Shield Capacity Increase'),
    # TRANSLATORS: the item card says "While shields are at least {0} charged, gain corrosion immunity."
    NC_('attribute', 'Shield Corrosion immunity'),
    # TRANSLATORS: the item card says "{0} chance to disable the target's shield for 2 seconds with each hit."
    NC_('attribute', 'Shield Disrupt'),
    # TRANSLATORS: the item card says "Enemies within {0} cannot regenerate shields."
    NC_('attribute', 'Shield Disrupt for close enemies'),
    # TRANSLATORS: the item card says "Deal {0} of energy damage back to the attackers's own shield."
    NC_('attribute', 'Shield Leech'),
    # TRANSLATORS: the item card says "While shields are overcharged, gain {0} increased critical hit damage."
    NC_('attribute', 'Shield Overcharge Crit'),
    # TRANSLATORS: the item card says "{0} of kinetic damage bypasses the shield."
    NC_('attribute', 'Shield Piercing'),
    # TRANSLATORS: the item card says "Using a consumable immediately triggers the shield to recharge."
    NC_('attribute', 'Shield Recharge'),
    # TRANSLATORS: the item card says "Fires an EMP blast with a 500m radius that stuns for {0} when the shield enters shutdown state."
    NC_('attribute', 'Shutdown EMP'),
    # TRANSLATORS: the item card says "{0} chance to slow target by 50% with each hit for 3 seconds."
    NC_('attribute', 'Slow'),
    # TRANSLATORS: the item card says "Entering Spectral Form fully restores weapon and boost energy."
    NC_('attribute', 'Spectral Form restores weapon and boost energy'),
    # TRANSLATORS: the item card says "{0} reduced cooldowns for support devices."
    NC_('attribute', 'Support Device Cooldowns'),
    # TRANSLATORS: the item card says "Up to {0} support device cooldown reduction depending on overcharge percentage."
    NC_('attribute', 'Support Device Overcharge Cooldowns'),
    # TRANSLATORS: the item card says "Instantly reset all support device cooldowns when shield depletes (once every 2 minutes)."
    NC_('attribute', 'Support Device Reset'),
    # TRANSLATORS: the item card says "Each kill reduces the cooldown of a random device by {0}."
    NC_('attribute', 'Swift Tech'),
    # TRANSLATORS: the item card says "Target lock-on is maintained off-screen."
    NC_('attribute', 'Target-Lock Maintain'),
    # TRANSLATORS: the item card says "Turret will also attack mines."
    NC_('attribute', 'Turret attacks Mines'),
    # TRANSLATORS: the item card says "Killing an enemy using Static Overload restores {0} of shield hitpoints."
    NC_('attribute', 'ULT Shield Restore'),
    # TRANSLATORS: the item card says "Static Overload has a {0} chance per second to apply EMP to affected targets for 5s."
    NC_('attribute', 'ULT deals EMP'),
    # TRANSLATORS: the item card says "The third hardpoint consumes no additional energy."
    NC_('attribute', 'Ult reduces energy consumption'),
    # TRANSLATORS: the item card says "Void Swarm radius increased by {0}."
    NC_('attribute', 'Void Swarm Radius'),
    # TRANSLATORS: the item card says "{0} reduced cooldowns for warfare devices."
    NC_('attribute', 'Warfare Cooldown'),
    # TRANSLATORS: the item card says "{0} reduced cooldowns for warfare devices."
    NC_('attribute', 'Warfare Device Cooldowns'),
    # TRANSLATORS: the item card says "{0} increased weapon range."
    NC_('attribute', 'Weapon Range Increase'),
    # TRANSLATORS: the item card says "{0} reduced web effect."
    NC_('attribute', 'Web Protection'),
    # TRANSLATORS: the item card says "Collecting wreckage restores {0} shields."
    NC_('attribute', 'Wreckage Shield Restore'),
)
