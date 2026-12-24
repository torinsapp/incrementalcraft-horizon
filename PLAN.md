# Plan: IncrementalCraft 1.3 on Horizon

The pack is Minecraft 1.12.2 on Forge with 28 mods. None of them has a Horizon port that this pack could use
(the ported mods on the registry are for newer versions and other content), and the pack uses a thin slice of
each. So the port is one native mod, [Incremental](https://github.com/torinsapp/incremental-horizon), that
plays the parts the room uses, plus an importer for the pack's own files.

| In the pack | What the room uses | On Horizon |
|---|---|---|
| ProjectE, ProjectEX | EMC, transmutation table and tablet, personal link, collector, power flower, matter tiers, pedestal and time watch, a few tools | Incremental: stone table, pocket table, EMC link, EMC collector, EMC flower, matter, pedestal, time watch |
| Storage Drawers (creative) | endless item sources | Incremental: source drawer |
| Thermal Dynamics | item ducts and servos | Incremental: item duct, servo, fast servo |
| Thermal Expansion, Thermal Foundation | redstone furnace, upgrade kits, augment, ores, hammers | Incremental: furnace, kits, ore augment, tin and silver ore, hammers |
| Ender IO | SAG mill, alloy smelter, capacitors, conduits, lit glass | Incremental: crusher, alloy smelter, capacitors, conduit; stained glass with light blocks |
| Botania | creative mana pool, open crate, a few items and tools | Incremental: mana pool, open crate, infused items, glass pick, terra pick |
| Random Things | item collector, a chest, an ingot | Incremental: item collector, ghost ingot; a vanilla chest |
| FTB Quests | the quest book | Incremental: room guide |
| Void Island Control | the start structure in a void world | the room is built at 0, 200, 0 of a normal world |
| CraftTweaker scripts | recipes with adventure-mode rules | 26.3 recipe files with `can_place_on` and `can_break` |
| JEI | recipe lookup | JEI for Horizon |
| the rest (libraries, HUD and tweak mods) | nothing the room needs | left out |

## Where the numbers come from

Read from the pack's own files and from the data and recipe code of the mods it uses, without running them:

- EMC: ProjectE's default tables (vanilla items, metals), its rule that ores and dusts have no EMC, the pack's
  `custom_emc.json`, and the recipes left after the pack's scripts (so a red matter block has no recipe and no
  EMC, a time watch is 568,512, magenta matter is 1,449,984 and each tier nine times the last).
- EMC a second: `projectex.cfg` (fading collector 6.7108864e8, final power flower 4.8e13) and the time watch's
  pedestal bonus of 18 in `ProjectE.cfg`.
- Machines: Thermal Expansion's furnace (2,000 energy an item at 20 a tick, tiers at 1, 1.5, 2.5, 4 and 6 times
  the power, the ore augment's doubled ore for half the energy again), Ender IO's SAG mill and alloy smelter
  (30 a tick with a basic capacitor, 150 with an octadic one; 3,600 an ore; the mill's outputs and chances; the
  End Steel grinding ball), Thermal Dynamics' servos (8 items every 60 ticks, 64 every 10).
- Recipes of the base mods that the room needs and the scripts leave alone: the philosopher's stone and the
  three fuels, dark and red matter, magenta matter, the time watch, the basic capacitor, manaweave cloth,
  storage blocks.

## Differences from the original

- Machines have no screens: right click loads and unloads them. They need no power, but run at the pace the
  original gives them with power to spare.
- Conduits are ducts you switch on; the item collector needs no filter.
- Hammers break one block at a time, and tools do not wear out.
- An alloy smelter smelts one stack at a time, not three.
- Left out of the crusher: cobblestone as a by-product of ore, and nickel from iron ore.
- The catalyst stone's item-for-item conversions (iron to gold and the like) are not there.
- The world around the room is a normal Overworld, not a void.

## Status

Playable from a new world of the launcher's IncrementalCraft profile. Checked in game through the first steps
of the first room, the corrected values at the table, and one crusher line in the second room.
