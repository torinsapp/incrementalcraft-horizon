# IncrementalCraft on Horizon

How to play the 1.12.2 pack **IncrementalCraft** 1.3 by Fieno
([CurseForge](https://www.curseforge.com/minecraft/modpacks/incrementalcraft)) on
[Horizon](https://playhorizon.dev), the Rust rewrite of Minecraft Java 26.3. Unofficial: not made or endorsed
by the pack's author.

The pack is All Rights Reserved, so nothing of it is in this repository: no room, no quest text, no recipe.
What is here is a tool that reads **your own download** of the pack and writes the files the
[Incremental](https://github.com/torinsapp/incremental-horizon) mod reads, into your game folder.

## Play it

1. In the Horizon launcher import the pack zip (Modpacks, or `horizon-launcher modpack import <zip>`). That
   makes the profile **IncrementalCraft**. The launcher finds nothing it can port by itself and will not start
   the profile yet.
2. Allow native mods on the launcher and build the Incremental mod into the profile:
   `python tools/dev_install.py` in that mod's repository.
3. Run the importer on the same zip:

       python -I tools/import_pack.py IncrementalCraft-1.3.zip

   It writes the room, the guide and the EMC overrides to `config/incremental/` of the profile, and the pack's
   recipes and empty world as a data pack to `new-world-datapacks/incrementalcraft/`. With that data pack there
   the launcher starts the profile. (`--home` names another game folder. If you port or import the pack again
   in the launcher, run the importer again: the launcher clears that folder.)
4. Play a **new** world in the profile. The room is built at 0, 200, 0 and you are moved into it.
   Right click with the Room Guide for the quests.

## What stands in for what

See [PLAN.md](PLAN.md): the pack's 28 mods, what the room uses of each and what plays that part on Horizon.
