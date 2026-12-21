from collections.abc import Callable
from time import sleep
import random


TARGETS: dict[str, int] = {
    "Dragon": 80,
    "Human": 45,
    "Goblin": 0,
    "Lizardman": 66
}


POWER_RANGE: tuple[int, int] = (40, 90)


class SpellFail(Exception):
    ...


# Aditional function to help with the verification
def spell_verifier(target: str, power: int) -> bool:
    if target in TARGETS and power >= TARGETS[target]:
        return True
    print(f"{target} requires mana input >= {TARGETS[target]} power")
    return False


# Spell modifiers
#  Receives to spells and casts both of them
def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    if not callable(spell1) or not callable(spell2):
        raise TypeError("Invalid spell or spells")
    else:
        def wrapper(target: str, power: int) -> tuple:
            return (spell1(target, power), spell2(target, power))
        return wrapper


#  Receives a spell and increases its power
def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    if not callable(base_spell):
        raise TypeError("Invalid spell")
    else:
        def wrapper(target: str, power: int) -> str:
            print(f"Base power: {power}")
            amplifed = power * multiplier
            print(f"Amplified: {amplifed}")
            return base_spell(target, amplifed)
        return wrapper


#  Takes a codition and casts the spell if validated
def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    if not callable(condition) or not callable(spell):
        raise TypeError("Parameters must be callable")
    else:
        def wrapper(target: str, power: int):
            if condition(target, power):
                return spell(target, power)
            else:
                raise SpellFail("Spell fizzled")
        return wrapper


#  Receives a list os spells and casts them
def spell_sequence(spells: list[Callable]) -> Callable:
    if not all(callable(spell) for spell in spells):
        raise TypeError("All spells must be valid")
    else:
        def wrapper(target: str, power: int) -> list:
            return [spell(target, power) for spell in spells]
        return wrapper


# Spells available
# def spell(target: str, power: int) -> str
def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} DMG"


def heal(target: str, power: int) -> str:
    return f"Heals {target} for {power} HP"


def ice_spear(target: str, power: int) -> str:
    return f"Ice Spear hits {target} for {power} DMG"


def earth_wall(target: str, power: int) -> str:
    return f"Earth Wall protects from {target}'s attack for {power} DMG"


# main script
if __name__ == "__main__":
    print("Welcome to SpellCasting Class")
    sleep(0.5)
    print("Available targets:\n")
    for target in TARGETS:
        sleep(0.3)
        print(target)
    print()
    target = random.choice(list(TARGETS))
    sleep(0.3)
    print(f"Target picked: {target}")
    print()
    sleep(0.2)
    print("Available spells:\n")
    sleep(0.2)
    print(fireball.__name__, flush=True)
    sleep(0.2)
    print(heal.__name__, flush=True)
    sleep(0.2)
    print(ice_spear.__name__, flush=True)
    sleep(0.2)
    print(earth_wall.__name__, flush=True)
    print()
    sleep(0.5)
    print("Spell efectivity depends and mana input:")
    power: int = random.randint(POWER_RANGE[0], POWER_RANGE[1])
    sleep(0.3)
    print(f"Power input: {power}")
    print()
    sleep(0.2)
    print("Testing spell_combiner function:")
    sleep(0.5)
    try:
        ice_fire_spell = spell_combiner(fireball, ice_spear)
        spell = ice_fire_spell(target, power)
        print(f"Spell combined: {spell[0] + ' and ' + spell[1]}")
    except TypeError as error:
        print(error)
    except Exception as error:
        print(f"UNEXPECTED EXCEPTION: {error}")
    print()
    sleep(0.3)
    print("Testing power_amplifier function:")
    sleep(0.5)
    try:
        mega_fireball = power_amplifier(fireball, 5)
        print(f"Spell amplified: {mega_fireball(target, power)}")
    except TypeError as error:
        print(error)
    except Exception as error:
        print(f"UNEXPECTED EXCEPTION: {error}")
    print()
    sleep(0.3)
    print("Testing conditional_caster function:")
    sleep(0.5)
    try:
        conditional_spell = conditional_caster(spell_verifier, earth_wall)
        print(f"Spell outcome: {conditional_spell(target, power)}")
    except TypeError as error:
        print(error)
    except SpellFail as error:
        print(error)
    except Exception as error:
        print(f"UNEXPECTED EXCEPTION: {error}")
    print()
    sleep(0.3)
    print("Testing spell_sequence function:")
    sleep(0.5)
    try:
        l_spells: list[Callable] = [
            fireball,
            ice_fire_spell,
            heal
        ]
        sequence = spell_sequence(l_spells)
        print("Spell sequence:")
        for spell in sequence(target, power):
            if isinstance(spell, tuple):
                sleep(0.3)
                print(spell[0] + " and " + spell[1])
            else:
                sleep(0.3)
                print(spell)
    except TypeError as error:
        print(error)
    except Exception as error:
        print(f"UNEXPECTED EXCEPTION: {error}")
