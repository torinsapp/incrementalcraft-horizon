# Plan: IncrementalCraft 1.3 on Horizon

The pack is Minecraft 1.12.2 on Forge with 28 mods. None of them has a Horizon port that this pack could use
(the ported mods on the registry are for newer versions and other content), and the pack uses a thin slice of
each. So the port is one native mod, [Incremental](https://github.com/torinsapp/incremental-horizon), that
plays the parts the room uses, plus an importer for the pack's own files.

| In the pack | What the room uses | On Horizon |
|---|---|---|
| ProjectE, ProjectEX | EMC, transmutation table and tablet, personal link, collector, power flower, matter tiers, pedestal and time watch, a few tools | Incremental: Transmutation Table, Pocket Transmutation Tablet, Personal EMC Link, Fading Collector, EMC Flower, matter, Matter Pedestal, Watch of Hours |
| Storage Drawers (creative) | endless item sources | Incremental: Endless Drawer |
| Thermal Dynamics | item ducts and servos, a line of energy ducts | Incremental: Item Duct, Servo, High-Speed Servo, Energy Duct |
| Thermal Expansion, Thermal Foundation | a creative energy cell, redstone furnace, upgrade kits, augment, ores, hammers | Incremental: Endless Energy Cell, Powered Furnace, machine kits, Ore Doubling Augment, tin and silver ore, hammers |
| Ender IO | SAG mill, alloy smelter, capacitors, conduits, lit glass | Incremental: Crusher, Alloy Smelter, capacitors, Item Conduit; stained glass with light blocks |
| Botania | creative mana pool, open crate, a few items and tools | Incremental: Mana Pool, Open Crate, infused items, Glass Pick, Terra Pick |
| Random Things | item collector, a chest, an ingot | Incremental: Item Collector, Ghost Ingot; a vanilla chest |
| FTB Quests | the quest book | Incremental: Room Guide |
| Void Island Control | a copy of the start structure for every new player, in a void world | the same: rooms at height 200, 1,024 blocks apart, the first at 0, 200, 0 (the importer's data pack makes the Overworld empty) |
| CraftTweaker scripts | recipes with adventure-mode rules | 26.3 recipe files with `can_place_on` and `can_break` |
| JEI | recipe lookup | JEI for Horizon 0.4.10 (the version for this Nightly) |
| the rest (libraries, HUD and tweak mods) | nothing the room needs | left out |

## Where the numbers come from

The EMC values are ProjectE's own: the original pack was run once as a local Forge 1.12.2 server with
`pregenerate` on in `ProjectE/mapping.cfg`, and every item of this port was compared with the table it wrote. The
rest is read from the pack's files and from the data and code of the mods it uses.

- EMC: ores, metal dusts, kits, augments, capacitors and red matter blocks have none; a time watch is 568,512, magenta
  matter 1,449,984 and each tier nine times the last. Vanilla items that a 26.3 recipe makes for less than their
  1.12 value are left without one, and so are tools and armour, except shears, the Chestplate of Plenty and the Red
  Matter Maul.
- EMC a second: `projectex.cfg` (fading collector 6.7108864e8, final power flower 4.8e13) and the time watch's
  pedestal bonus of 18 in `ProjectE.cfg`.
- Power: the room's own line. A creative energy cell gives up to 25,000 a tick through 28 energy ducts, and each
  machine stores, takes in and uses what the original does.
- Machines: Thermal Expansion's furnace (2,000 energy an item and 1,500 a dust, at 20, 30, 40, 50 or 60 a tick by
  tier, less as its store runs low; the ore augment's doubled ore for half the energy again), Ender IO's SAG mill
  and alloy smelter (30 a tick with a basic capacitor, 150 with an octadic one; 3,600 an ore; the mill's outputs and
  chances; the End Steel grinding ball), Thermal Dynamics' servos (8 items every 60 ticks, 64 every 10), Ender IO's
  item conduit (4 every 11).
- Recipes of the base mods that the room needs and the scripts leave alone: the philosopher's stone and the
  three fuels, dark and red matter, magenta matter, the time watch, the basic capacitor, manaweave cloth,
  storage blocks.

## Differences from the original

- A machine's screen has one Output button, which sends what it makes into the block below, instead of a setting for
  each side. There are no redstone settings and no slot to charge items in.
- The Alloy Smelter does the plain smelting the room uses, not the original's alloys.
- A Servo works as soon as it is on a duct. A conduit has no screen: a click on the one that touches the drawer switches
  the line on and off.
- The Item Collector has no screen, so no filter and no range to set. It reaches five blocks, leaves an item lying for
  two and a half seconds so that you can pick it up yourself, and a click switches it off and on.
- The sash and the chestplate work while you carry them; there is nowhere to put them on.
- A Watch of Hours works on a pedestal, not from a player's hotbar.
- Hammers break one block at a time, and tools do not wear out.
- The Catalyst Stone's item-for-item conversions (iron to gold and the like) are not there.
- A broken machine drops what is in it and what it was making. It keeps its tier, not its stored power.
- Crates and ducts take plain items only from hoppers: a name or an enchantment would be lost on the way.
- The Overworld is empty around the room, as in the pack. The Nether and the End are the game's own.

## Status

Playable from a new world of the launcher's IncrementalCraft profile, on Horizon Nightly 2026-12-20 (the
[README](README.md) says how to get it). A script has played it from a new world to survival mode with nothing but what
the rooms give, and every station, the tools that open the rooms and a world shared by several players were checked in
game; the list is in the Incremental mod's README. Nobody has played it by hand from start to finish yet.

Still to do: move the mod to the Nightlies for Minecraft 26.4.1.

**Coming from Incremental 0.1.0:** that version had machines without screens and without power, and furnace, crusher
and watch numbers that were off. Update the mod, run the importer again, and start a new world: a room built
before has no power line, so its machines stand still.

**Coming from 0.2.0:** update the mod and run the importer again; it brings the guide's new names and hints. A world
goes on as it is. Horizon asks before it opens one that was saved with another version of a mod: "Back Up and Open"
is the safe answer.
