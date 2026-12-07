def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    sorter: list[dict] = sorted(artifacts, key= lambda art: art["power"])
    return sorter

def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    filtered: list[dict] = list(filter(lambda m: m["power"] >= min_power, mages))
    return filtered

def spell_transformer(spells: list[str]) -> list[str]:
    transformed: list[str] = list(map(lambda name: "* " + name + " *", spells))
    return transformed

def mage_stats(mages: list[dict]) -> dict:
    result: dict = {}
    high: dict = max(mages, key= lambda m: m["power"])
    result["max_power"] = high["power"]
    low: dict = min(mages, key= lambda m: m["power"])
    result["min_power"] = low["power"]
    average: float = round(sum(list(map(lambda m: m["power"], mages))) / len(mages), 2)
    result["avg_power"] = average
    return result



if __name__ == "__main__":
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
    print(f"List of artifacts: \n{l_artifacts}")
    l_artifacts = artifact_sorter(l_artifacts)
    print(f"Artifacts sorted by power: \n{l_artifacts}")
    print()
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
    print(f"List of mages: \n{l_mages}")
    l_filtered_mages: list[dict] = power_filter(l_mages, 100)
    print(f"Filtered list of mages by power >= 100")
    print(l_filtered_mages)
    print()
    l_spells: list[str] = [
        "Fire Ball",
        "Heal",
        "Ice Spear"
    ]
    print(f"List of spells: \n {l_spells}")
    l_spells = spell_transformer(l_spells)
    print(f"List of processable spells: \n{l_spells}")
    print()
    print("Calculate mage stats:")
    stats: dict = mage_stats(l_mages)
    print(stats)