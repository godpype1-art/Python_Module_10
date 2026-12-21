from collections.abc import Callable
from typing import Any
from time import sleep
import random


ENCHANTMENTS: list[str] = [
    "Absolute",
    "Demonic",
    "Holy",
    "Rejuvenating",
    "Corrupted"
]


# Creates a counter function
def mage_counter() -> Callable[[], int]:
    count: int = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


# Creates a function that adds a value each call
def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    def accumulator(power: int) -> int:
        nonlocal initial_power
        initial_power += power
        return initial_power
    return accumulator


# Creates a function that adds a str to the beginning
def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def enchanter(item: str) -> str:
        nonlocal enchantment_type
        enchantment_type += " "
        return enchantment_type + item
    return enchanter


# Creates a small memory managment system
def memory_vault() -> dict[str, Callable]:
    memory: dict[Any, Any] = {}

    def store(key: Any, value: Any) -> str:
        memory[key] = value
        return f"Store '{key}' = {value}"

    def recall(key: Any) -> Any:
        if key in memory:
            return memory[key]
        else:
            return "Memory not found"
    return {"store": store, "recall": recall}


if __name__ == "__main__":
    print("== Magic Workshop ==")
    sleep(0.5)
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
    sleep(0.3)
    print(f"Number of mages {len(l_mages)}")
    sleep(0.3)
    for mage in l_mages:
        print(f"Mage detected: Call {mages()} - {mage['name']}")
        sleep(0.3)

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
    sleep(0.3)
    print(f"Number of artifacts {len(l_artifacts)}")
    sleep(0.3)
    for artifact in l_artifacts:
        print(f"Artifact detected: Call {artifacts()} - {artifact['name']}")
        sleep(0.3)
    print()
    print("Calling mages twice and artifacts once to test independency")
    sleep(0.3)
    mages()
    print(f"Mage counter: {mages()}")
    print(f"Artifact counter: {artifacts()}")
    sleep(0.3)
    print()
    print("=== SUCCESS ===")
    sleep(0.2)
    print("\n")
    testing_power: int = 100
    adder_1: int = 30
    adder_2: int = 50
    power_acc = spell_accumulator(testing_power)
    print("Testing the spell accumulator")
    sleep(0.5)
    print(f"Base: {testing_power}, add: {adder_1} = {power_acc(adder_1)}")
    sleep(0.3)
    print(f"Base: {testing_power}, add: {adder_2} = {power_acc(adder_2)}")
    sleep(0.3)
    print()
    print("=== SUCCESS ===")
    sleep(0.2)
    print("\n")
    print("Testing enchating factory")
    sleep(0.2)
    for artifact in l_artifacts:
        enchanter = enchantment_factory(random.choice(ENCHANTMENTS))
        print(
            f"Enchanting {artifact['name']} --> {enchanter(artifact['name'])}"
            )
        sleep(0.3)
    print()
    print("=== SUCCESS ===")
    sleep(0.2)
    print("\n")
    print("Testing memory vault")
    sleep(0.5)
    memory = memory_vault()
    print(memory["store"]("secret", 42))
    sleep(0.3)
    print(f"Recall 'secret' : {memory['recall']('secret')}")
    sleep(0.3)
    print(f"Recall 'unknown' : {memory['recall']('unknown')}")
    sleep(0.3)
    print()
    print("=== SUCCESS ===")
