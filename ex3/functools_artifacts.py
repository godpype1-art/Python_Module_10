from collections.abc import Callable
from typing import Any
import functools
from operator import add, mul
from time import sleep


OPERATIONS: dict[str, Any] = {
    "Add": add,
    "Multiply": mul,
    "Max": max,
    "Min": min
}


# Skeleton function for the partial versions
def base__enchantment(power: int, element: str, target: str) -> str:
    return (
        f"Enchantment: power = {power}, element = {element}, target = {target}"
        )


# Joins the values in the list in single value through the operation given
def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    elif not all(isinstance(spell, int) for spell in spells):
        raise TypeError("Invalid spells")
    elif operation.capitalize() in OPERATIONS:
        return functools.reduce(OPERATIONS[operation.capitalize()], spells)
    else:
        raise ValueError("Unrecognized operation!")


# Partially implements versions of the skeleton function and returns them
def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    if not callable(base_enchantment):
        raise TypeError("Partial enchanter receives a Callable")
    partial_dark = functools.partial(
        base_enchantment, power=50, element="Dark"
        )
    partial_light = functools.partial(
        base_enchantment, power=50, element="Light"
        )
    partial_neutral = functools.partial(
        base_enchantment, power=50, element="Neutral"
        )
    return {
        "Dark Power": partial_dark,
        "Neutral Power": partial_neutral,
        "Light Power": partial_light
        }


# Creates cache for the Fibonacci sequence
def memoized_fibonacci(n: int) -> int:
    print(f"Storing the value: F({n})")
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        sleep(0.1)
        return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


# Define a base function and make it a generic function
def spell_dispatcher() -> Callable[[Any], str]:
    def dispatcher(arg: Any) -> str:
        return "Unknown spell type"
    dispatcher = functools.singledispatch(dispatcher)
    dispatcher.register(int, spell_damage)
    dispatcher.register(str, enchantment)
    dispatcher.register(list, multicast)
    return dispatcher


# generic function additions
def spell_damage(power: int) -> str:
    return f"Damage spell: {power} damage"


def enchantment(spell: str) -> str:
    return f"Enchantment: {spell}"


def multicast(l_spells: list) -> str:
    return f"Multi-cast: {len(l_spells)} spells"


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
        print("\n=== END ===")
    print()
    sleep(0.5)
    print("Testing partial enchantment function...")
    sleep(0.5)
    item: list[str] = [
        "Shield",
        "Sword",
        "Helmet"
        ]
    try:
        grimoire: dict[str, Callable] = partial_enchanter(base__enchantment)
        print("Testing Dark Power")
        sleep(0.2)
        print(grimoire["Dark Power"](target=item[0]))
        sleep(0.2)
        print("Testing Neutral Power")
        sleep(0.2)
        print(grimoire["Neutral Power"](target=item[1]))
        sleep(0.2)
        print("Testing Light Power")
        sleep(0.2)
        print(grimoire["Light Power"](target=item[2]))
        sleep(0.3)
        print("\n=== SUCCESS ===")
    except Exception as error:
        print(error)
    print()
    print("Testing cached fibbonacci\n")
    sleep(0.2)
    memoized_fibonacci = functools.lru_cache(maxsize=None)(memoized_fibonacci)
    print(f"Fib = {memoized_fibonacci(10)}")
    print("\nTest cache status in a stored call\n")
    sleep(0.2)
    print(f"Fib = {memoized_fibonacci(5)}")
    print("\nTest updating cache\n")
    sleep(0.2)
    print(f"Fib = {memoized_fibonacci(15)}")
    print()
    print("Cache visualizer:")
    print(memoized_fibonacci.cache_info())
    print("\n=== SUCCESS ===")
    print()
    dispatcher = spell_dispatcher()
    print("Testing spell dispatcher function...\n")
    testing_data: list[Any] = [
        42,
        "fireball",
        [1, 2, 3],
        None
    ]
    for input in testing_data:
        sleep(0.3)
        print(dispatcher(input))
