from time import sleep


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda art: art["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda name: "* " + name + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    result: dict = {}
    high: dict = max(mages, key=lambda m: m["power"])
    result["max_power"] = high["power"]
    low: dict = min(mages, key=lambda m: m["power"])
    result["min_power"] = low["power"]
    average: float = round(
        sum(list(map(lambda m: m["power"], mages))) / len(mages), 2
        )
    result["avg_power"] = average
    return result


if __name__ == "__main__":
    print("Welcome to the first year of Magic")
    sleep(0.5)
    print()
    l_artifacts: list[dict] = [
        {
            "name": "Fire Staff",
            "power": 92,
            "type": "Staff"
        },
        {
            "name": "Mana Brace",
            "power": 57,
            "type": "Bracelet"
        },
        {
            "name": "Crystal Orb",
            "power": 85,
            "type": "Orb"
        }
    ]
    print("Artifact available for 1st years:")
    print()
    for artifact in l_artifacts:
        sleep(0.4)
        for stat, value in artifact.items():
            print(f"{stat}: {value}")
        print()
    sleep(0.3)
    print("Sorting", end=" ", flush=True)
    sleep(0.4)
    print(".", end=" ", flush=True)
    sleep(0.4)
    print(".", end=" ", flush=True)
    sleep(0.4)
    print(".")
    sleep(0.4)
    try:
        l_artifacts = artifact_sorter(l_artifacts)
    except Exception as error:
        print(error)
    else:
        print("Artifacts sorted by power:")
        sleep(0.1)
        print()
        for artifact in l_artifacts:
            sleep(0.4)
            for stat, value in artifact.items():
                print(f"{stat}: {value}")
            print()
        sleep(0.2)
        print("=== SORTED ===")
    sleep(0.2)
    print(
        "",
        "Presenting the new students:",
        sep="\n"
    )
    l_mages: list[dict] = [
        {
            "name": "Elren",
            "power": 134,
            "element": "Wood"
        },
        {
            "name": "Bryce",
            "power": 279,
            "element": "Ice"
        },
        {
            "name": "Alfeas",
            "power": 67,
            "element": "Light"
        }
    ]
    print("List of mages:")
    for mage in l_mages:
        sleep(0.4)
        for stat, value in mage.items():
            print(f"{stat}: {value}")
        print()
    sleep(0.2)
    print(
        "Filtering Class A students (required 100 power)", end="", flush=True
        )
    sleep(0.2)
    print(". ", end="", flush=True)
    sleep(0.2)
    print(". ", end="", flush=True)
    sleep(0.2)
    print(". ")
    sleep(0.2)
    try:
        l_filtered_mages: list[dict] = power_filter(l_mages, 100)
    except Exception as error:
        print(error)
    else:
        print("Filtered list of mages by power >= 100")
        print()
        for mage in l_filtered_mages:
            sleep(0.4)
            for stat, value in mage.items():
                print(f"{stat}: {value}")
            print()
        sleep(0.3)
        print("=== CONGRATZ ===")
    print()
    sleep(0.2)
    print("Transforming available spells")
    sleep(0.5)
    l_spells: list[str] = [
        "Fire Ball",
        "Heal",
        "Ice Spear"
    ]
    print("List of spells:\n")
    for spell in l_spells:
        sleep(0.3)
        print(spell)
        print()
    l_spells = spell_transformer(l_spells)
    sleep(0.2)
    print("List of processable spells:")
    for spell in l_spells:
        sleep(0.3)
        print(spell)
        print()
    print()
    print("Calculating new mages's stats", end="")
    sleep(0.2)
    print(". ", end="", flush=True)
    sleep(0.2)
    print(". ", end="", flush=True)
    sleep(0.2)
    print(". ", flush=True)
    sleep(0.2)
    stats: dict = mage_stats(l_mages)
    print("\nStats:")
    for stat, value in stats.items():
        sleep(0.3)
        print(f"{stat}", end="", flush=True)
        sleep(0.2)
        print(":", end="", flush=True)
        sleep(0.2)
        print(f" {value}", flush=True)
    sleep(0.2)
    print("\n=== SUCCESS ===")
