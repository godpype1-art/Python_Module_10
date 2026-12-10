from collections.abc import Callable
from typing import Any
import random


ENCHANTMENTS: list[str] = [
    "Absolute ",
    "Demonic ",
    "Holy ",
    "Rejuvenating ",
    "Corrupted "
]


def mage_counter() -> Callable:
    count: int = 0
    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    def accumulator(power: int) -> int:
        nonlocal initial_power
        initial_power += power
        return initial_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchanter(item: str) -> str:
        nonlocal enchantment_type
        return enchantment_type + item
    return enchanter


def memory_vault() -> dict[str, Callable]:
    memory: dict = {}
    def store(key: Any, value: Any) -> str:
        nonlocal memory
        memory[key] = value
        return f"Store '{key}' = {value}"
    def recall(key: Any) -> str:
        nonlocal memory
        if key in memory:
            return memory[key]
        else:
            return "Memory not found"
    return {"store": store, "recall": recall}


if __name__ == "__main__":
    mages = mage_counter()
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
    print()
    print("Testing mage counter")
    print(f"Number of mages {len(l_mages)}")
    for mage in l_mages:
        print(f"Mage detected: Call {mages()} - {mage["name"]}")
        
    print()
    artifacts = mage_counter()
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
    print("Testing artifact counter")
    print(f"Number of artifacts {len(l_artifacts)}")
    for artifact in l_artifacts:
        print(f"Mage detected: Call {artifacts()} - {artifact["name"]}")
    print()
    print("Calling mages twice and artifacts one to test independency")
    mages()
    print(f"Mage counter: {mages()}")
    print(f"Artifact counter: {artifacts()}")
    print()
    print("=== SUCCESS ===")
    print("\n")
    testing_power: int = 100
    adder_1: int = 30
    adder_2: int = 50
    power_accumulator = spell_accumulator(testing_power)
    print("Testing the spell accumulator")
    print(f"Base: {testing_power}, add: {adder_1} = {power_accumulator(adder_1)}")
    print(f"Base: {testing_power}, add: {adder_2} = {power_accumulator(adder_2)}")
    print()
    print("=== SUCCESS ===")
    print("\n")
    print("Testing enchating factory")
    for artifact in l_artifacts:
        enchanter = enchantment_factory(random.choice(ENCHANTMENTS))
        print(f"Enchanting {artifact['name']} ---> {enchanter(artifact['name'])}")
    print()
    print("=== SUCCESS ===")
    print("\n")
    print("Testing memory vault")
    memory = memory_vault()
    print(memory["store"]("secret", 42))
    print(f"Recall 'secret' : {memory['recall']('secret')}")
    print(f"Recall 'unknown' : {memory['recall']('unknown')}")
    print()
    print("=== SUCCESS ===")

