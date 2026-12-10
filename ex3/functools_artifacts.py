from collections.abc import Callable
from typing import Any
import functools
from operator import add, mul
from time import sleep


OPERATIONS: dict[str, str] = {
    "Add": add,
    "Multiply": mul,
    "Max": max,
    "Min": min
}


def base__enchantment(power: int, element: str, target: str) -> str:
    return (
        f"Enchantment: power = {power}, element = {element}, target = {target}"
        )


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    elif not all(isinstance(spell, int) for spell in spells):
        raise TypeError("Invalid spells")
    elif operation in OPERATIONS:
        return functools.reduce(OPERATIONS[operation], spells)
    else:
        raise ValueError("Unrecognized operation!")


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    partial_enchantment = functools.partial(50, "Dark", base_enchantment)
    return {"Dark Power": partial_enchantment}


def memoized_fibonacci(n: int) -> int:
    pass


def spell_dispatcher() -> Callable[[Any], str]:
    pass

if __name__ == "__main__":
    print("Testing spell reducer funtion...\n")
    l_spells: list[int] = [1, 2, 3, 4]
    operations: list[str] = [
        "Add",
        "Multiply",
        "Max",
        "Min",
    ]
    try:
        for operation in operations:
            try:
                sleep(0.5)
                print(f"{operation}: {spell_reducer(l_spells, operation)}")
            except Exception as error:
                print(error)
                sleep(0.2)
                print("=== Operation failed ===")
    except Exception as error:
        print(f"UNEXPECTED EXCEPTION FOUND: {error}")
    else:
        sleep(0.3)
        print("\n=== SUCCESS ===")
    #testar quando falha
    print()
    print("Testing partial enchantment function...")
    grimoire: dict = partial_enchanter(base__enchantment)
    print(grimoire("Human"))
