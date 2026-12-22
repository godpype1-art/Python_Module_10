from collections.abc import Callable
from typing import Any
from time import sleep, perf_counter
import inspect
import functools
import random


SPELLS: list[str] = [
    "Ball",
    "Spear",
    "Strike",
    "Wave"
]


class SpellFail(Exception):
    ...


def spell_timer(func: Callable) -> Callable:
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start: float = round(perf_counter(), 3)
        print(f"Casting {func.__name__}")
        result: Any = func(*args, **kwargs)
        print(
            "Spell complete in "
            f"{round(round(perf_counter(), 3) - start, 3)} seconds"
            )
        return result
    wrapper = functools.wraps(func)(wrapper)
    return wrapper


def power_validator(min_power: int) -> Callable:
    def validator(func: Callable) -> Callable:
        sig: inspect.Signature = inspect.signature(func)

        def wrapper(*args: Any, **kwargs: Any) -> Any:
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()
            power: int = bound.arguments["power"]
            if power >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        wrapper = functools.wraps(func)(wrapper)
        return wrapper
    return validator


def retry_spell(max_attempts: int) -> Callable:
    def spell_counter(func: Callable) -> Callable:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for i in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if i < max_attempts:
                        print(
                            "Spell failed, retrying.."
                            f"(attempt {i}/{max_attempts})"
                            )
                    elif i == max_attempts:
                        return (
                            "Spell casting failed after "
                            f"{max_attempts} attempts"
                            )
        wrapper = functools.wraps(func)(wrapper)
        return wrapper
    return spell_counter


# Function for spell_timer decorator
def fireball() -> str:
    """Fireball spell"""
    sleep(random.random())
    return "Casting fireball!"


# Function for retry_spell decorator
def ice_spear() -> str:
    """Ice Spear spell"""
    sleep(random.random())
    if random.random() < 0.7:
        raise SpellFail
    return "Casting Ice Spear!"


# Function for power_validator decorator
def lightning(power: int) -> str:
    """lightning spell"""
    sleep(random.random())
    return "Casting lightning!"


class MageGuild:

    def __init__(self) -> None:
        pass

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        for c in name:
            if c.isalpha() or c.isspace():
                continue
            else:
                return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Sucessfully cast {spell_name} with {power} power"

    # Method to test stacking decorators - with @ syntax
    @power_validator(10)
    @retry_spell(3)
    @spell_timer
    def testing_spell(self, spell_name: str, power: int) -> str:
        sleep(random.random())
        return f"Sucessfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    mage_guild = MageGuild()
    print("Testing spell timer...\n")
    sleep(0.5)
    try:
        timed_fireball = spell_timer(fireball)
        print(f"Result: {timed_fireball()}")
    except Exception as error:
        print(error)
    else:
        print()
        print("Testing metadata")
    sleep(0.2)
    print(timed_fireball.__name__)
    print(timed_fireball.__doc__)
    sleep(0.2)
    print("\n=== SUCCESS ===")
    print()
    sleep(0.1)
    print("Testing power validator in a standalone function...\n")
    sleep(0.5)
    try:
        lightning_valid = power_validator(50)(lightning)
        print(lightning_valid(random.randint(40, 60)))
    except Exception as error:
        print(error)
    else:
        print(f"Metadata:{lightning_valid.__name__}")
        print()
        sleep(0.2)
        print("=== SUCCESS ===")
    sleep(0.1)
    print()
    print("Testing retry spell function...\n")
    sleep(0.5)
    try:
        retry_ice = retry_spell(3)(ice_spear)
        print(retry_ice())
    except Exception as error:
        print(error)
    else:
        print()
        sleep(0.2)
        print("=== SUCCESS ===")
    print()
    sleep(0.1)
    print("Testing mage guild")
    print()
    sleep(0.5)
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
    for mage in l_mages:
        print(
            f"{mage['name']}:",
            'VALID' if mage_guild.validate_mage_name(mage['name'])
            else 'INVALID'
            )
        print(
            mage_guild.cast_spell(
                mage['element'] + random.choice(SPELLS), mage["power"]
                )
            )
        print()
    sleep(0.2)
    print("=== SUCCESS ===")
    sleep(0.1)
    print()
    print("Testing stacked decorators")
    test = random.choice(l_mages)
    print(
        mage_guild.testing_spell(
            test['element'] + random.choice(SPELLS), random.randint(0, 20)
            )
        )
    print()
    sleep(0.2)
    print("=== SUCCESS ===")
