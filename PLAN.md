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

## Differences from the original

- Machines have no screens: right click loads and unloads them, and they need no power.
- Conduits are ducts you switch on; the item collector needs no filter.
- Hammers break one block at a time.
- EMC values for vanilla items and the cost of the matter tiers are this port's own, so the pace of the later
  rooms will differ from the original.
- The world around the room is a normal Overworld, not a void.

## Status

Playable from a new world. Checked in game through the first steps of the first room only.
