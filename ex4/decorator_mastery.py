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
    def wrapper(*args, **kwargs) -> Any:
        try:
            start: float = round(perf_counter(), 3)
            print(f"Casting {func.__name__}")
            return func(*args, **kwargs)
        except Exception as error:
            print(error)
        finally:
            print(f"Spell complete in {round(round(perf_counter(), 3) - start, 3)} seconds")
    wrapper = functools.wraps(func)(wrapper)    
    return wrapper


def power_validator(min_power: int) -> Callable:
    def validator(func: Callable) -> Callable:
        sig: inspect.Signature = inspect.signature(func)
        def wrapper(*args, **kwargs) -> str:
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
        def wrapper(*args, **kwargs) -> str:
            for i in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if i < max_attempts:
                        print(f"Spell failed, retrying..(attempt {i}/{max_attempts})")
                    elif i == max_attempts:
                        return f"Spell casting failed after {max_attempts} attempts"
        wrapper = functools.wraps(func)(wrapper)
        return wrapper
    return spell_counter
            

def fireball(power: int) -> str:
    """Fireball spell"""
    sleep(random.random())
    return "Casting fireball!"


def ice_spear(power: int) -> str:
    """Ice Spear spell"""
    sleep(random.random())
    if random.random() < 0.7:
        raise SpellFail
    return "Casting Ice Spear!"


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


if __name__ == "__main__":
    mage_guild = MageGuild()
    print("Testing spell timer...\n")
    fireball = spell_timer(fireball)
    print(f"Result: {fireball(52)}")
    print()
    print("Testing metadata")
    print(fireball.__name__)
    print(fireball.__doc__)
    print("\n=== SUCCESS ===")
    print()
    lightning_valid = power_validator(50)(lightning)
    print(lightning_valid(random.randint(40, 60)))
    print(f"{lightning_valid.__name__}")
    print()
    print("=== SUCCESS ===")
    print()
    retry_ice = retry_spell(3)(ice_spear)
    print(retry_ice(40))
    print()
    print("=== SUCCESS ===")
    print()
    print("Testing mage guild")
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
    for mage in l_mages:
        print(
            f"{mage["name"]}: "
            f"{
                'VALID' if mage_guild.validate_mage_name(mage["name"]) 
                else 'INVALID'
                }"
            )
        print(
            mage_guild.cast_spell(
                mage['element'] + random.choice(SPELLS), mage["power"]
                )
            )
        print()
    print("=== SUCCESS ===")
