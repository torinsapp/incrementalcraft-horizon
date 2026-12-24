# IncrementalCraft on Horizon

How to play the 1.12.2 pack **IncrementalCraft** 1.3 by Fieno
([CurseForge](https://www.curseforge.com/minecraft/modpacks/incrementalcraft)) on
[Horizon](https://playhorizon.dev), the Rust rewrite of Minecraft Java 26.3. Unofficial: not made or endorsed
by the pack's author.

The pack is All Rights Reserved, so nothing of it is in this repository: no room, no quest text, no recipe.
What is here is a tool that reads **your own download** of the pack and writes the files the
[Incremental](https://github.com/torinsapp/incremental-horizon) mod reads, into your game folder.

## Play it

1. In the Horizon launcher make an instance (this port uses one named `IncrementalCraft Horizon`) and allow
   native mods.
2. Build the Incremental mod into it: `python tools/dev_install.py` in that mod's repository.
3. Download the pack zip from CurseForge and run

       python -I tools/import_pack.py IncrementalCraft-1.3.zip

   It writes `layout.txt`, `guide.txt`, `emc.txt` and `recipes/` to `config/incremental/` of the instance
   (`--out` names another folder).
4. Play a **new** world in that instance. The room is built at 0, 200, 0 and you are moved into it.
   Right click with the Room Guide for the quests.

## What stands in for what

See [PLAN.md](PLAN.md): the pack's 28 mods, what the room uses of each and what plays that part on Horizon.
