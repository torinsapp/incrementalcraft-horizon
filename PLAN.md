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

The EMC values are ProjectE's own: the original pack was run once as a local Forge 1.12.2 server with
`pregenerate` on in `ProjectE/mapping.cfg`, and every item of this port was compared with the table it wrote. The
rest is read from the pack's files and from the data and code of the mods it uses.

- EMC: ores, dusts, kits, augments, capacitors and red matter blocks have none; a time watch is 568,512, magenta
  matter 1,449,984 and each tier nine times the last. Vanilla items that a 26.3 recipe makes for less than their
  1.12 value are left without one, and so are tools and armour.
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

Playable from a new world of the launcher's IncrementalCraft profile. Each station of the four rooms, the tools
that open them and every guide entry were checked in game; the list is in the Incremental mod's README. Worlds
made before the chests were filled (22 glowstone, the pocket table and the watch in the red room's chest) have
empty ones: start a new world.
