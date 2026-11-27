import elements
from . import elements as alchemy_elem


def healing_potion() -> str:
    return (
        f"Healing potion brewed with "
        f"{alchemy_elem.create_earth()} and "
        f"{alchemy_elem.create_air()}"
    )


def strength_potion() -> str:
    return (
        f"Strength potion brewed with "
        f"{elements.create_fire()} and "
        f"{elements.create_water()}"
    )
