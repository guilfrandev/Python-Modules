from alchemy import grimoire


if __name__ == "__main__":
    print("=== Kaboom 0 ===")
    light_spell = grimoire.light_spellbook.light_spell_record(
        "Fantasy", "Earth, wind and fire")
    print("Using grimoire module directly")
    print(f"Testing record light spell: {light_spell}")
