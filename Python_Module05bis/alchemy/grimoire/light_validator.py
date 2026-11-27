def validate_ingredients(ingredients: str) -> str:
    from . import light_spellbook

    allowed = light_spellbook.light_spell_allowed_ingredients()
    split = ingredients.lower().split(" ")
    for i in split:
        if i in allowed:
            return (f"({ingredients} - VALID)")
    return (f"({ingredients} - INVALID)")
