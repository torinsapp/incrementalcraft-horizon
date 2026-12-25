"""Turn your own copy of the IncrementalCraft pack into what the Incremental mod and the launcher read.

    python -I tools/import_pack.py PACK.zip [--home <game folder>]

Reads from the pack zip (nothing is unpacked or run):

  overrides/config/voidislandcontrolstructures/*.nbt   the room         -> config/incremental/layout.txt
  overrides/config/ftbquests/normal/chapters           the quests       -> config/incremental/guide.txt
  overrides/config/ProjectE/custom_emc.json            EMC overrides    -> config/incremental/emc.txt
  overrides/scripts/*.zs                               the recipes      -> new-world-datapacks/incrementalcraft/

The game folder is the launcher's profile for the imported pack unless --home names another. The
recipes go in as a data pack for new worlds: that is also what lets the launcher start the
profile, which it refuses while nothing of the pack is there.

The pack is its author's work and stays yours to download: none of it is in this repository,
and what this tool writes goes to your game folder only. The tables below only say which 26.3
block or item stands in for each 1.12 one. Needs Python 3.10 or newer.
"""
import argparse, json, os, re, sys, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nbtread, snbt  # noqa: E402

M = "incremental:"
MATTER = ["magenta", "pink", "purple", "violet", "blue", "cyan", "green", "lime", "yellow", "orange", "white", "fading"]
COLOURS = {"silver": "light_gray"}

# 1.12 item "id" or "id:meta" -> 26.3 item id. None drops the item.
ITEMS = {
    "minecraft:coal": "minecraft:coal", "minecraft:stained_hardened_clay": "minecraft:red_terracotta",
    "thermalfoundation:ore:0": "minecraft:copper_ore", "thermalfoundation:ore:1": M + "tin_ore",
    "thermalfoundation:ore:2": M + "silver_ore",
    "thermalfoundation:storage:0": "minecraft:copper_block", "thermalfoundation:storage:1": M + "tin_block",
    "thermalfoundation:storage:2": M + "silver_block", "thermalfoundation:storage:3": M + "lead_block",
    "thermalfoundation:upgrade:34": M + "kit_advanced", "thermalfoundation:upgrade:3": M + "kit_elite",
    "thermalfoundation:upgrade:35": M + "kit_elite_conversion",
    "thermalexpansion:augment:257": M + "ore_augment",
    "thermaldynamics:servo:0": M + "servo", "thermaldynamics:servo:4": M + "fast_servo",
    "thermaldynamics:duct_32": M + "item_duct",
    "thermalfoundation:tool.hammer_iron": M + "iron_hammer",
    "thermalfoundation:tool.hammer_diamond": M + "diamond_hammer",
    "thermalfoundation:tool.hammer_platinum": M + "platinum_hammer",
    "thermalfoundation:wrench": None,
    "enderio:item_material:20": M + "charged_dust", "enderio:item_material:5": M + "silicon",
    "enderio:item_basic_capacitor:0": M + "capacitor", "enderio:item_basic_capacitor:2": M + "dense_capacitor",
    "enderio:item_alloy_ball": M + "grinding_ball",
    "randomthings:ingredient:3": M + "ghost_ingot", "randomthings:advanceditemcollector": M + "item_collector",
    "botania:manaresource:0": M + "infused_ingot", "botania:manaresource:16": M + "infused_thread",
    "botania:manaresource:22": M + "infused_cloth", "botania:manaresource:23": M + "infused_dust",
    "botania:storage:0": M + "infused_block", "botania:storage:1": M + "terra_block",
    "botania:storage:2": M + "elder_block",
    "botania:manatablet": M + "mana_slate", "botania:supertravelbelt": M + "spring_sash",
    "botania:glasspick": M + "glass_pick", "botania:terrapick": M + "terra_pick",
    "projectex:personal_link": M + "emc_link", "projectex:stone_table": M + "stone_table",
    "projectex:arcane_tablet": M + "pocket_table", "projectex:collector": M + "emc_collector",
    "projectex:power_flower": M + "emc_flower",
    "projecte:item.pe_matter:0": M + "dark_matter", "projecte:item.pe_matter:1": M + "red_matter",
    "projecte:matter_block:0": M + "dark_matter_block", "projecte:matter_block:1": M + "red_matter_block",
    "projecte:dm_pedestal": M + "pedestal", "projecte:item.pe_time_watch": M + "time_watch",
    "projecte:item.pe_gem_armor_2": M + "sated_chestplate",
    "projecte:item.pe_rm_morning_star": M + "matter_maul", "projecte:item.pe_tome": M + "tome",
    "projecte:item.pe_repair_talisman": M + "repair_charm",
    "projecte:item.pe_covalence_dust:0": M + "binding_dust_low",
    "projecte:item.pe_covalence_dust:1": M + "binding_dust_medium",
    "projecte:item.pe_covalence_dust:2": M + "binding_dust_high",
    "itemfilters:filter": None, "randomthings:itemfilter": None, "minecraft:written_book": None,
}
ITEMS.update({f"projectex:matter:{i}": f"{M}matter_{n}" for i, n in enumerate(MATTER)})

# 1.12 block ids in CanPlaceOn / CanDestroy lists -> 26.3 blocks.
BLOCK_LISTS = {
    "minecraft:stained_hardened_clay": ["minecraft:red_terracotta"],
    "projectex:personal_link": [M + "emc_link"],
    "storagedrawers:customdrawers": [M + "source_drawer"],
    "botania:storage": [M + "terra_block", M + "elder_block", M + "infused_block"],
    "projecte:matter_block": [M + "red_matter_block", M + "dark_matter_block"],
    "thermaldynamics:duct_32": [M + "item_duct"],
    "randomthings:advanceditemcollector": [M + "item_collector"],
}

unknown = set()


def item(old, meta=0):
    """The 26.3 item for a 1.12 id and metadata."""
    for key in (f"{old}:{meta}", old):
        if key in ITEMS:
            return ITEMS[key]
    if old.startswith("minecraft:") and meta == 0:
        return old
    unknown.add(f"{old}:{meta}")
    return None


def state(name, props):
    """The 26.3 block state for a 1.12 palette entry, or None for nothing."""
    colour = COLOURS.get(props.get("color"), props.get("color"))
    simple = {
        "projectex:stone_table": M + "stone_table", "storagedrawers:customdrawers": M + "source_drawer",
        "botania:pool": M + "mana_pool", "botania:opencrate": M + "open_crate",
        "thermaldynamics:duct_32": M + "item_duct", "enderio:block_conduit_bundle": M + "conduit",
        "enderio:block_alloy_smelter": M + "alloy_smelter", "enderio:block_sag_mill": M + "crusher",
        "thermalexpansion:cell": M + "energy_cell", "thermaldynamics:duct_0": M + "energy_duct",
    }
    if name in simple:
        return simple[name]
    if name == "minecraft:concrete":
        return f"minecraft:{colour}_concrete"
    if name == "minecraft:stained_hardened_clay":
        return f"minecraft:{colour}_terracotta"
    if name == "enderio:block_enlightened_fused_glass":
        return f"minecraft:{colour}_stained_glass"
    if name.endswith("_glazed_terracotta"):
        return f"{name}[facing={props.get('facing', 'north')}]"
    if name in ("projecte:alchemical_chest", "randomthings:specialchest"):
        return f"minecraft:chest[facing={props.get('facing', 'north')}]"
    if name == "minecraft:hopper":
        return f"minecraft:hopper[facing={props.get('facing', 'down')}]"
    if name == "projecte:matter_block":
        return M + ("red_matter_block" if props.get("tier") == "red_matter" else "dark_matter_block")
    if name == "botania:storage":
        return M + {"terrasteel": "terra_block", "elementium": "elder_block"}.get(props.get("variant"), "infused_block")
    if name == "thermalexpansion:machine":
        return M + "furnace" if props.get("type") == "furnace" else None
    if name in ("minecraft:air", "minecraft:structure_block"):
        return None
    if name.startswith("minecraft:") and not props:
        return name
    unknown.add(name)
    return None


def adventure(stack):
    """What a 1.12 stack may be placed on or break in adventure mode, as 26.3 components in SNBT
    (with the space before them), or nothing."""
    tag = stack.get("tag") or {}
    comps = {}
    for key, comp in (("CanPlaceOn", "minecraft:can_place_on"), ("CanDestroy", "minecraft:can_break")):
        blocks = [new for old in tag.get(key, []) for new in BLOCK_LISTS.get(old, [old])]
        if blocks:
            comps[comp] = [{"blocks": blocks}]
    return " " + json.dumps(comps, separators=(",", ":")) if comps else ""


def layout(raw):
    d = nbtread.read_nbt(raw)
    palette = d["palette"]
    out, filled = [], {}
    spawn = (8, 1, 8)
    for b in d["blocks"]:
        entry = palette[b["state"]]
        name, props, pos = entry["Name"], entry.get("Properties", {}), tuple(b["pos"])
        nbt = b.get("nbt") or {}
        if name == "minecraft:structure_block":
            spawn = pos
            continue
        new = state(name, props)
        if new is None:
            continue
        filled[pos] = new
        out.append(("b", pos, new))
        if name == "storagedrawers:customdrawers":
            for drawer in nbt.get("Drawers", []):
                it = drawer.get("Item") or {}
                new_item = item(it.get("id", ""), it.get("Damage", 0)) if it else None
                if new_item:
                    out.append(("drawer", pos, new_item))
        elif "Items" in nbt:
            slot = 0
            for it in sorted(nbt["Items"], key=lambda i: i.get("Slot", 0)):
                new_item = item(it["id"], it.get("Damage", 0))
                if new_item and slot < 27:
                    out.append(("items", pos, f"{slot} {it.get('Count', 1)} {new_item}{adventure(it)}"))
                    slot += 1
        if name == "thermalexpansion:machine":
            out.append(("int", pos, f"Auto {int(nbt.get('EnableOut', 1))}"))
            out.append(("int", pos, f"Lvl {int(nbt.get('Level', 0))}"))
            out.append(("int", pos, f"energy {int(nbt.get('Energy', 0))}"))
    # The 1.12 walls gave light. Stained glass does not, so the top air layer gets light blocks.
    sx, sy, sz = d["size"]
    roof = max(p[1] for p in filled)
    top = roof - 1
    for x in range(sx):
        for z in range(sz):
            pos = (x, top, z)
            inside = (x, 0, z) in filled and (x, roof, z) in filled
            if pos not in filled and inside:
                out.append(("b", pos, "minecraft:light[level=15]"))
    order = {"b": 0, "drawer": 1, "int": 2, "items": 3}
    out.sort(key=lambda r: (order[r[0]], r[1][1], r[1][2], r[1][0]))
    lines = [f"spawn {spawn[0]} {spawn[1]} {spawn[2]}"]
    lines += [f"{kind} {p[0]} {p[1]} {p[2]} {rest}" for kind, p, rest in out]
    return "\n".join(lines) + "\n"


ITEM_RE = re.compile(r"<([a-z0-9_.]+:[A-Za-z0-9_.]+?)(?::(\d+))?>")
TAG_RE = re.compile(r"\.(?:only)?[wW]ithTag\(\{[^}]*\}\)")


def recipes(scripts):
    found = []
    for name, text in scripts:
        for line in text.splitlines():
            line = line.strip()
            m = re.match(r"recipes\.add(Shaped|Shapeless)\((.*)\);?$", line)
            if not m:
                continue
            kind, body = m.groups()
            head, _, grid = body.partition(", [")
            out = ITEM_RE.search(head)
            if not out:
                continue
            result = item(out.group(1), int(out.group(2) or 0))
            if "mana: 2147483646" in head:
                result = M + "terra_pick_charged"
            if not result:
                continue
            count = int((re.search(r"\*\s*(\d+)", head) or [0, 1])[1])
            comps = {}
            for key, comp in (("CanPlaceOn", "minecraft:can_place_on"), ("CanDestroy", "minecraft:can_break")):
                lm = re.search(key + r":\s*\[([^\]]*)\]", head)
                if lm:
                    blocks = []
                    for old in re.findall(r'"([^"]+)"', lm.group(1)):
                        blocks += BLOCK_LISTS.get(old, [old])
                    comps[comp] = [{"blocks": blocks if len(blocks) > 1 else blocks[0]}]
            grid = TAG_RE.sub("", "[" + grid)
            rows = []
            for row in re.findall(r"\[([^\[\]]*)\]", grid):
                cells = []
                for cell in row.split(","):
                    cm = ITEM_RE.search(cell)
                    cells.append(item(cm.group(1), int(cm.group(2) or 0)) if cm else None)
                rows.append(cells)
            res = {"id": result, "count": count}
            if comps:
                res["components"] = comps
            if kind == "Shapeless":
                recipe = {"type": "minecraft:crafting_shapeless", "category": "misc",
                          "ingredients": [c for r in rows for c in r if c], "result": res}
            else:
                while rows and not any(rows[0]):
                    rows.pop(0)
                while rows and not any(rows[-1]):
                    rows.pop()
                width = max(len(r) for r in rows)
                rows = [r + [None] * (width - len(r)) for r in rows]
                cols = [i for i in range(width) if any(r[i] for r in rows)]
                rows = [r[cols[0]:cols[-1] + 1] for r in rows]
                keys = {}
                pattern = []
                for r in rows:
                    line_out = ""
                    for c in r:
                        if not c:
                            line_out += " "
                        else:
                            line_out += keys.setdefault(c, "ABCDEFGHI"[len(keys)])
                    pattern.append(line_out)
                recipe = {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": pattern,
                          "key": {v: k for k, v in keys.items()}, "result": res}
            stem = result.split(":")[1]
            n = sum(1 for f, _ in found if f == stem or f.startswith(stem + "_"))
            found.append((stem if n == 0 else f"{stem}_{n + 1}", recipe))
    return found


def quest_item(spec):
    """An FTB Quests item, "id count meta" or {id, Damage}, as (26.3 id, count)."""
    if isinstance(spec, dict):
        if "item" in spec:
            return quest_item(spec["item"])
        new = item(spec.get("id", ""), int(spec.get("Damage", 0)))
        if spec.get("id") == "botania:terrapick" and (spec.get("tag") or {}).get("mana", 0) > 100000:
            new = M + "terra_pick_charged"
        return new, int(spec.get("Count", 1))
    parts = str(spec).split()
    return item(parts[0], int(parts[2]) if len(parts) > 2 else 0), int(parts[1]) if len(parts) > 1 else 1


def clean(text):
    return " ".join(str(text).replace("\t", " ").split())


# What the quest texts call things, and what the same things are called here.
NAMES = {
    "ender io conduit": "Item Conduit", "sag mill": "Crusher", "resonant servo": "High-Speed Servo",
    "advanced item collector": "Item Collector", "terrasteel": "Terra Block",
    "ss tier terra shatterer": "Charged Terra Pick", "watch of flowing time": "Watch of Hours",
    "auto-autput": "the Output button",
}
NAMES_RE = re.compile("|".join(map(re.escape, NAMES)), re.IGNORECASE)

# Quests whose text asks for something that works differently here, and a line for each.
CONDUIT = "On Horizon a conduit is never lost: a click switches it off, and the next one on again."
NOTES = {
    "6abaad17": [CONDUIT],
    "8432197d": [CONDUIT, "The sash works from anywhere in your inventory."],
    "c339c9ee": ["The chestplate works from anywhere in your inventory."],
    "fa9ada03": ["On Horizon a servo has no redstone mode: it works at once."],
    "c1838fe0": ["On Horizon a collector has no filter. It leaves what was just dropped alone for a moment, "
                 "so that you can pick it up, and a click switches it off and on."],
    "f53bb16c": ["On Horizon you can also click the duct with the better servo: the two are swapped."],
}


def quest_text(text):
    return NAMES_RE.sub(lambda m: NAMES[m.group().lower()], clean(text))


def guide(files):
    index = snbt.loads(files["index.snbt"])
    lines = []
    icons = {"white": "minecraft:white_concrete", "gray": "minecraft:light_gray_concrete",
             "lime": "minecraft:lime_concrete", "red": "minecraft:red_concrete"}
    for ch in index["index"]:
        chapter = snbt.loads(files[f"{ch}/chapter.snbt"])
        title = clean(chapter.get("title", ch))
        icon = next((v for k, v in icons.items() if k in title.lower()), "minecraft:book")
        lines.append(f"chapter\t{title}\t{icon}")
        quests = []
        for path, text in files.items():
            if path.startswith(ch + "/") and not path.endswith("chapter.snbt"):
                quests.append((path.split("/")[1][:-5], snbt.loads(text)))
        quests.sort(key=lambda q: (q[1].get("x", 0), q[1].get("y", 0)))
        for qid, q in quests:
            lines.append(f"quest\t{qid}\t{quest_text(q.get('title', ''))}")
            icon = None
            body = []
            if q.get("description"):
                body.append(quest_text(q["description"]))
            body += [quest_text(t) for t in q.get("text", []) if clean(t)]
            body += NOTES.get(qid, [])
            tasks, rewards = [], []
            for t in q.get("tasks", []):
                if t.get("type") == "item" and t.get("items"):
                    new, _ = quest_item(t["items"][0])
                    if new:
                        tasks.append(f"task\titem\t{new}\t{int(t.get('count', 1))}\t{int(bool(t.get('consume_items')))}")
                        icon = icon or new
                        continue
                if t.get("type") == "observation":
                    seen = item(t.get("match", ""), 0)
                    icon = icon or seen
                tasks.append("task\tcheck")
            for r in q.get("rewards", []):
                if r.get("type") == "item":
                    spec = r["item"]
                    if isinstance(spec, dict) and spec.get("id") == "minecraft:written_book":
                        for page in (spec.get("tag") or {}).get("pages", []):
                            try:
                                page = json.loads(page).get("text", "")
                            except (ValueError, AttributeError):
                                pass
                            rewards.append(f"reward\ttell\t{clean(page)}")
                        continue
                    new, n = quest_item(spec)
                    if new:
                        rewards.append(f"reward\titem\t{new}\t{int(r.get('count', n))}")
                elif r.get("type") == "command":
                    cmd = r.get("command", "")
                    if "gamemode" in cmd:
                        rewards.append("reward\tsurvival")
                    elif "playtime" in cmd:
                        rewards.append("reward\tplaytime")
            if icon:
                lines.append(f"icon\t{icon}")
            lines += [f"text\t{t}" for t in body]
            lines += [f"dep\t{d}" for d in (q.get("dependencies") or [])]
            lines += tasks or ["task\tcheck"]
            lines += rewards
    return "\n".join(lines) + "\n"


def emc(text):
    lines = ["# EMC overrides from the pack's custom_emc.json"]
    for entry in json.loads(text).get("entries", []):
        old, _, meta = entry["item"].partition("|")
        new = item(old, int(meta or 0))
        if new:
            lines.append(f"{new} {int(entry['emc'])}")
    return "\n".join(dict.fromkeys(lines)) + "\n"


# 26.3's data pack format.
PACK_FORMAT = 121
DATAPACK = "incrementalcraft"
# The pack plays in an empty world with nothing but the room in it (voidislandcontrol.cfg:
# worldGenType=VOID). It also spares the server thousands of chunks of terrain and animals.
VOID_WORLD = {
    "type": "minecraft:overworld",
    "generator": {
        "type": "minecraft:flat",
        "settings": {"biome": "minecraft:the_void", "features": False, "lakes": False, "layers": [],
                     "structure_overrides": []},
    },
}


def profile_home():
    """The game folder of the launcher's profile for the pack, where the launcher keeps it by default."""
    if sys.platform == "win32":
        data = Path(os.environ["APPDATA"])
    elif sys.platform == "darwin":
        data = Path.home() / "Library" / "Application Support"
    else:
        data = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    return data / "horizon" / "ports" / "incrementalcraft" / "home"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pack", help="the IncrementalCraft zip, as downloaded")
    ap.add_argument("--home", type=Path, default=profile_home(),
                    help="the game folder to write to (default: the launcher's profile of the imported pack)")
    a = ap.parse_args()
    home = a.home
    if not home.parent.is_dir():
        ap.error(f"there is no {home.parent}: import the pack in the launcher first, or name its game folder with --home")
    if not zipfile.is_zipfile(a.pack):
        ap.error(f"{a.pack} is not there or is not a zip: give the path of the pack as you downloaded it")
    out = home / "config" / "incremental"
    with zipfile.ZipFile(a.pack) as z:
        names = z.namelist()
        read = lambda n: z.read(n)
        structure = next((n for n in names if "voidislandcontrolstructures/" in n and n.endswith(".nbt")), None)
        if structure is None:
            ap.error(f"{a.pack} has no room in it: is it the IncrementalCraft zip?")
        layout_text = layout(read(structure))
        scripts = [(n, read(n).decode("utf-8", "replace")) for n in sorted(names)
                   if n.startswith("overrides/scripts/") and n.endswith(".zs")]
        root = "overrides/config/ftbquests/normal/chapters/"
        quests = {n[len(root):]: read(n).decode("utf-8", "replace") for n in names
                  if n.startswith(root) and n.endswith(".snbt")}
        if "index.snbt" not in quests or not scripts:
            ap.error(f"{a.pack} has the room, but no quests and recipes under overrides/: "
                     "give the zip CurseForge offers, not an exported instance or a server folder")
        emc_name = next((n for n in names if n.endswith("ProjectE/custom_emc.json")), None)
        emc_text = emc(read(emc_name).decode("utf-8")) if emc_name else ""
    found = recipes(scripts)
    guide_text = guide(quests)
    out.mkdir(parents=True, exist_ok=True)
    (out / "layout.txt").write_text(layout_text, encoding="utf-8", newline="\n")
    (out / "guide.txt").write_text(guide_text, encoding="utf-8", newline="\n")
    (out / "emc.txt").write_text(emc_text, encoding="utf-8", newline="\n")
    pack = home / "new-world-datapacks" / DATAPACK
    folder = pack / "data" / DATAPACK / "recipe"
    folder.mkdir(parents=True, exist_ok=True)
    for f in folder.glob("*.json"):
        f.unlink()
    meta = {"pack": {"description": "IncrementalCraft's recipes, from your copy of the pack",
                     "pack_format": PACK_FORMAT, "min_format": PACK_FORMAT, "max_format": PACK_FORMAT}}
    (pack / "pack.mcmeta").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8", newline="\n")
    for stem, recipe in found:
        (folder / f"{stem}.json").write_text(json.dumps(recipe, indent=2) + "\n", encoding="utf-8", newline="\n")
    world = pack / "data" / "minecraft" / "dimension" / "overworld.json"
    world.parent.mkdir(parents=True, exist_ok=True)
    world.write_text(json.dumps(VOID_WORLD, indent=2) + "\n", encoding="utf-8", newline="\n")
    # An earlier version of this tool put the recipes in config/incremental/recipes: take those out.
    old = out / "recipes"
    for stem, _ in found:
        (old / f"{stem}.json").unlink(missing_ok=True)
    if old.is_dir() and not any(old.iterdir()):
        old.rmdir()
    print(f"wrote {home}: layout {layout_text.count(chr(10))} lines, guide "
          f"{guide_text.count('quest' + chr(9))} entries, emc {emc_text.count(chr(10)) - 1} values, "
          f"{len(found)} recipes in the data pack new-world-datapacks/{DATAPACK}")
    if unknown:
        print("no stand-in for:", ", ".join(sorted(unknown)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
