import elements
from .. import elements as alchemy_elem
from .. import potions as alchemy_pot


def lead_to_gold() -> str:
    return (f"Recipe transmuting Lead to Gold: "
            f"brew {alchemy_elem.create_air()} and "
            f"'{alchemy_pot.strength_potion()}' "
            f"mixed with {elements.create_fire()}")
