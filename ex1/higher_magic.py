from collections.abc import Callable
import random


TARGETS: dict[str, int] = {
    "Dragon": 80,
    "Human": 45,
    "Goblin": 0,
    "Lizardman": 66
}

POWER_RANGE: tuple = (40, 80)


class SpellFail(Exception):
    ...

# Spell modifiers
def spell_verifier(target: str, power: int) -> bool:
    if target in TARGETS and power >= TARGETS[target]:
        return True
    return False


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    if not callable(spell1) or not callable(spell2):
        raise TypeError("Invalid spell or spells")
    else:
        def wrapper(target: str, power: int) -> tuple:
            return (spell1(target, power), spell2(target, power))
        return wrapper

def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    if not callable(base_spell):
        raise TypeError("Invalid spell")
    else:
        def wrapper(target: str, power: int) -> str:
            return base_spell(target, (power * multiplier))
        return wrapper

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

def spell_sequence(spells: list[Callable]) -> Callable:
    if not all(callable(spell) for spell in spells):
        raise TypeError("All spells must be valid")
    else:
        def wrapper(target: str, power: int):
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
    target: str = random.choice(list(TARGETS))
    power: int = random.randint(POWER_RANGE[0], POWER_RANGE[1])
    print("Testing spell_combiner function:")
    try:
        ice_fire_ball = spell_combiner(fireball, ice_spear)
        print(f"Spell combined: {ice_fire_ball(target, power)}")
    except TypeError as error:
        print(error)
    print()
    print("Testing power_amplifier function:")
    try:
        mega_fireball = power_amplifier(fireball, 5)
        print(f"Spell amplified: {mega_fireball(target, power)}")
    except TypeError as error:
        print(error)
    print()
    print("Testing conditional_caster function:")
    try:
        conditional_spell = conditional_caster(spell_verifier, earth_wall)
        print(f"Spell outcome: {conditional_spell(target, power)}")
    except TypeError as error:
        print(error)
    except SpellFail as error:
        print(error)
    print()
    print("Testing spell_sequence function:")
    try:
        l_spells: list[Callable] = [
            fireball,
            ice_fire_ball,
            heal
        ]
        sequence = spell_sequence(l_spells)
        print(f"Spell sequence: {sequence(target, power)}")
    except TypeError as error:
        print(error)
