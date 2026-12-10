from collections.abc import Callable
from typing import Any
from functools import reduce, wraps, partial
from operator import add, mul


OPERATIONS: dict[str, str] = {
    "add": add,
    "multiply": mul,
    "max": max,
    "min": min
}


def spell_reducer(spells: list[int], operation: str) -> int:
    reduce()


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    pass


def memoized_fibonacci(n: int) -> int:
    pass


def spell_dispatcher() -> Callable[[Any], str]:
    pass

if __name__ == "__main__":
    pass