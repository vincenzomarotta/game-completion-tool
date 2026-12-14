"""Sea of Sorrow additions outside the base-game completionist dictionary."""
from functools import cache
import re

from ss_env import AA, UnityPy

DLC_PICKUPS = {"Bay_02": "Bay Gull Egg", "Bay_06": "Fishing Hook", "Bay_Island_Twins": "Fishing Hook",
               "Bay_Island_Clam": "Fishing Hook", "Bay_Island_Test": "Fishing Hook"}


@cache
def bundle(path):
    env = UnityPy.load(AA + "/dataassets_assets_assets/dataassets/" + path + ".bundle")
    return {obj.path_id: obj.parse_as_dict() for obj in env.objects if obj.type.name == "MonoBehaviour"}


def build_dlc(sheet, records, portraits, base_journal, refs):
    localized = cache(sheet)

    def english(key):
        return localized("EN", key["Sheet"])[key["Key"]]

    def assets(path):
        return {asset["m_Name"]: asset for asset in bundle(path).values()}

    items = []

    def add(section, icon, name, kind, key, scene, where):
        items.append(({"c": section, "s": "Sea of Sorrow", "n": name, "d": where, "a": 0, "dlc": 1,
                      "t": {"type": kind, "internalId": key}}, scene, icon))

    def named(path, section, icon, kind, rows):
        source = assets(path)
        for key, scene, where in rows:
            add(section, icon, english(source[key]["displayName"]), kind, [key] if kind == "tool" else key, scene, where)

    named("tools/toolitems", "DLC Gear", "tool", "tool", [
        ("Deep Pearl", "bay_cave_10", "Defeat Plasmidia in Drowned Depths and pick up the reward. See Daughter of the Depths in Achievements."),
        ("Dustpilo", "bay_fort_11", "Look for the pickup in the prison section of Scourer's Fort."),
        ("Linecaster", "bay_mansion_interior", "Speak to Saltservant Scratch in Saltbreak Manor to start Reeler's Rite."),
        ("Salt Satchel", "bay_01", "Turn in four Squib Jigs at the Pharloom Bay wish wall."),
        ("Treasure Tracker", "bay_01", "Buy from Squill in Pharloom Bay for 350 rosaries."),
    ])
    add("DLC Gear", "crest", "Seafarer Crest", "crest", "Seafarer", "bay_fort_08",
        "Solve the Sharpshoal Reef chime puzzle to find Scourer's Fort, then reclaim the stolen crest inside.")
    add("DLC Gear", "crest", "Seafarer Crest Upgrade", "flag", "upgradedSeafarerCrest", None,
        "Finish the Sea of Sorrow wish and bind the upgrade at Hatchery Rock.")
    add("DLC Gear", "bellway", "Seaswimmer", "flag", "UnlockedBaySubmersible", "bay_island_basement_03",
        "Descend through Gamorga's laboratory to the dock beneath the island.")

    for key, name, scene, where in [
        ("HasBayTownMap", "Pharloom Bay Map", "bay_01", "Buy from Squill in Pharloom Bay for 80 rosaries."),
        ("HasBaySeaMap", "Island Maps", "bay_01", "Buy from Squill in Pharloom Bay for 120 rosaries."),
        ("HasBayFortMap", "Scourer's Fort Map", "bay_fort_12", "Inspect the cloth map inside Scourer's Fort."),
        ("HasBlueIslandMap", "Gamorga Map", "bay_island", "Inspect the cloth map on Gamorga."),
        ("HasBayGalleonMap", "Dauntilus Map", None, "Before destroying the engines, go left from the entrance bench and drop to the lower corridor. Inspect the map above the pirate past the steam."),
        ("HasBayKelpForestMap", "Drowned Depths Map", "bay_cave_08", "Inspect the rough map in Drowned Depths."),
    ]:
        add("DLC Maps", "quill", name, "flag", key, scene, where)

    for key, name, scene in [
        ("Bone Record Bay Fort", "Bone Record", "bay_fort_07"),
        ("Psalm Cylinder Bay Kelp Caves", "Psalm Cylinder", "bay_cave_07"),
        ("Seal Chit Bay Mansion Basement", "Seal Chit", "bay_mansion_basement"),
    ]:
        add("DLC Collectibles", "relic", name, "relic", key, scene, "")
    named("collectables/materium", "DLC Collectibles", "materium", "materium", [
        ("Bay Gull Egg", "bay_02", "Look in the nests on the cliffs above Pharloom Bay."),
        ("Groll Plume", "bay_island_pillars", "Defeat Abersham the Insatiable at The Pillars."),
        ("Rosary Pearl", "bay_cave_05", "Look in the Drowned Depths."),
        ("Salt", None, "Find the specimen in the Sea of Sorrow region and check the Materium board."),
    ])
    for key, name, scene, where in [
        ("BayMansionAttendantGaveMemento", "Reeler's Memento", "bay_mansion_interior", "Register all 60 Reelbugs with Scratch at Saltbreak Manor."),
        ("BoatbugGaveGameReward", "Bright Shells", "bay_01", "Rescue Boatbug from the fort and earn the reward in her flinn-catching minigame."),
        ("bayTownGreeter_gaveFlag", "Scourer's Flag", "bay_01", "Speak to Brack in Pharloom Bay after rescuing Boatbug."),
        ("BayMansionAttendantGaveKey", "Bedchamber Key", "bay_mansion_interior", "Register 36 different Reelbugs with Scratch."),
        ("hasLavaLure", "Lava Lure", "bay_mansion_interior", "Register 22 different Reelbugs with Scratch."),
        ("HasLocketLure", "Lifeblood Lure", "bay_mansion_interior_top", "Unlock the upper bedchamber at Saltbreak Manor."),
        ("pickedUpLightningBulb", "Lightning Bulb", None, "Complete Bugs Adrift and bring the Lightning Bulb to Boatbug for the voyage to Gamorga."),
        ("collectedPirateLodestone", "Lodestone", "bay_cave_11", "Defeat Dreadclaw in Drowned Depths, then collect the Lodestone."),
        ("collectedFortCellKey", "Brig Key", "bay_island_test", "Find the Brig Key on Sharpshoal Reef and use it to free Boatbug."),
        ("PurchasedBayMemoryLocket", "Memory Locket — Squill", "bay_01", "Buy from Squill in Pharloom Bay for 320 rosaries."),
        ("PurchasedBaySimpleKey", "Simple Key — Squill", "bay_01", "Buy from Squill in Pharloom Bay for 660 rosaries."),
    ]:
        add("DLC Collectibles", "key" if key.endswith("Key") else "memento", name, "flag", key, scene, where)

    named("questsystem/quests", "DLC Wishes", "wish", "quest", [
        ("Courier Bay Access", None, "Speak with the Bellhart couriers, find Pharloom Bay through Putrified Ducts, then report back."),
        ("Courier Delivery Bay", "bay_01", "Deliver the couriers' supplies to Brack."),
        ("Bay Gull Eggs", "bay_01", "Find six Groll Eggs on the cliffs above the town and return them to the wish wall."),
        ("Retrieve Fishing Hooks", "bay_01", "Find one Squib Jig each in Pharloom Bay, Twin Isles, Clambite Cove and Sharpshoal Reef."),
        ("Bay Donation 1", "bay_01", "Donate 360 rosaries at the Pharloom Bay wish wall."),
        ("Bay Donation 2", "bay_01", "Donate 580 rosaries at the Pharloom Bay wish wall."),
        ("Giant Gull Hunt", "bay_island_tavern_interior", "Talk to Gurly at The Salty Shell, defeat Abersham at The Pillars and return with the Groll Plume."),
        ("Obtain Lightning Shield", "bay_island_tavern", "Ask about the missing reelers at The Salty Shell, then search the waters toward Gamorga."),
        ("Bay Linecaster", "bay_mansion_interior", "Register 12 distinct Reelbugs with Scratch at Saltbreak Manor."),
        ("Bay Final Treasure Final", "bay_fort_12", "Take the Lodestone from Dreadclaw to Meego, cross the fleet aboard The Dauntilus and defeat Captain Blueblood at Hatchery Rock."),
    ])
    for scene, kind in DLC_PICKUPS.items():
        objects = sorted({hit[3] for hit in refs.get("collectable:" + kind, [])
                          if hit[0].lower() == scene.lower() and hit[3].startswith("Collectable Item Pickup")})
        for i, obj in enumerate(objects, 1):
            name, goal = (f"Groll Egg {i}", "Egg Gathering") if kind == "Bay Gull Egg" else ("Squib Jig", "Retrieve Squib Jigs")
            add("DLC Collectibles", "wish", name, "sceneDataBool", [scene, obj], scene, f"Pickup for {goal}.")

    regions = bundle("reelbugregions")
    for fish in sorted(bundle("collectables/reelbugs").values(), key=lambda asset: english(asset["displayName"])):
        region = regions[fish["region"]["m_PathID"]]
        hint = english(region["hintDescription"])
        add("Reelbugs", "beast", english(fish["displayName"]), "reelbug", fish["m_Name"], None, hint)

    def slug(name):
        return re.sub(r"[^a-z0-9]", "", name.lower())

    portrait_ids = {slug(key.split("_", 2)[2]): idx for key, idx in portraits.items()
                    if re.match(r"^Bay-_\d+_", key)}
    journal = []
    for jid, record in records.items():
        if jid in base_journal:
            continue
        name = english(record["displayName"])
        entry = {"id": jid, "n": name, "it": name, "k": record["killsRequired"]}
        portrait = portrait_ids.get(slug(jid))
        if portrait is not None:
            entry["i"] = portrait
        if jid == "Pirate Boss":
            entry["d"] = "Hatchery Rock. Reach the final arena after escaping The Dauntilus."
        journal.append(entry)
    journal.sort(key=lambda entry: entry["n"])
    return items, journal
