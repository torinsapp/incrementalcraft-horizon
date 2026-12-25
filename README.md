# IncrementalCraft on Horizon

How to play the 1.12.2 pack **IncrementalCraft** 1.3 by Fieno
([CurseForge](https://www.curseforge.com/minecraft/modpacks/incrementalcraft)) on
[Horizon](https://playhorizon.dev), the Rust rewrite of Minecraft: Java Edition. Unofficial: not made or endorsed
by the pack's author.

The pack is All Rights Reserved, so nothing of it is in this repository: no room, no quest text, no recipe.
What is here is a tool that reads **your own download** of the pack and writes the files the
[Incremental](https://github.com/torinsapp/incremental-horizon) mod reads, into your game folder.

## Play it

You need:

- **Horizon Nightly 2026-12-20** (`c666da0`, for Minecraft 26.3; the launcher's Versions page calls it "Dec 20 update"),
  installed and prepared. The Incremental mod works on exactly that one. Nightlies from 2026-12-23 on play Minecraft
  26.4.1, and the mod has not been moved to them yet: there the launcher leaves it out and the world stays empty. The
  launcher does not offer the older one any more, but you can still [get it](#getting-that-nightly).
- Python 3.10 or newer (`python3` on macOS and Linux), and a download of this repository and of the Incremental one.

Then:

1. Import the pack zip in the Horizon launcher (Modpacks). That makes the profile **IncrementalCraft**. The launcher
   finds nothing it can port by itself and will not start the profile yet.
2. Build the Incremental mod into the profile, in that mod's repository:

       python -I tools/dev_install.py

   It allows native mods on the launcher, and it keeps the profile on that Nightly. If it does not find the launcher,
   set the environment variable `HORIZON_LAUNCHER` to its program.
3. Run the importer on the same zip, in this repository:

       python -I tools/import_pack.py "path to/IncrementalCraft-1.3.zip"

   It writes the room, the guide and the EMC overrides to `config/incremental/` of the profile, and the pack's
   recipes and empty world as a data pack to `new-world-datapacks/incrementalcraft/`. With that data pack there
   the launcher starts the profile. If its window is still open from step 1, close it and open it again first: it
   reads imported packs only when it starts. (`--home` names another game folder, for both tools; for another instance
   give `dev_install.py` its `--instance` too. If you port or import the pack again in the launcher, run the importer
   again: the launcher clears that folder.)
4. Optional: put [JEI for Horizon](https://github.com/redere1234/jei-horizon/releases) 0.4.10 into the profile's
   `horizon-mods/` and switch it on with the line `mod.jei_horizon:true` in its `horizon-mods.txt`. Without it the
   crafting table's own recipe book shows every pattern.
5. Play a **new** world in the profile. Your room is built and you are moved into it. Right click with the Room Guide
   for the quests. In a shared world everybody gets a room of their own, as in the original.

## Getting that Nightly

Horizon's own GitHub still has it, and the launcher takes it from a folder:

1. Download the archive for your system from the release
   [nightly-2026-12-20](https://github.com/horizon-rust/horizon/releases/tag/nightly-2026-12-20).
2. Put everything from the one folder in the archive into `versions/nightly-2026-12-20-c666da0/` in the launcher's data
   folder. That is `%APPDATA%\horizon-launcher` on Windows, `~/.local/share/horizon-launcher` on Linux and
   `~/Library/Application Support/horizon-launcher` on macOS. Add an empty file named `.installed` beside the programs.
3. Prepare it, signed in to the launcher with an account that owns Minecraft: Java Edition (on Windows give the
   launcher's full path, as its setup does not put it on the PATH):

       horizon-launcher prepare --version nightly-2026-12-20-c666da0

A build of the mod was made and started this way on Windows, in an empty launcher folder; only the prepared game files
came from another copy. The launcher leaves a version you put there yourself alone. One it installed by itself as an
update it deletes when two newer ones have come, unless a profile or a mod build uses it: the same steps bring it back.

## What stands in for what

See [PLAN.md](PLAN.md): the pack's 28 mods, what the room uses of each and what plays that part on Horizon.
