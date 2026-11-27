import random

ACHIEVEMENTS: set[str] = {
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder"
}


def gen_player_achievements() -> set[str]:
    return set(random.sample(ACHIEVEMENTS, random.randint(5, 9)))


if __name__ == "__main__":
    players: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]

    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    players_achiv: list[set[str]] = [alice, bob, charlie, dylan]

    print("=== Achievement Tracker System ===\n")
    i = 0
    while i < len(players):
        print(f"Player {players[i]}: {players_achiv[i]}")
        i += 1
    print(f"\nAll distinct achievements: {set().union(*players_achiv)}")
    print(
        f"\nCommon achievements: "
        f"{players_achiv[0].intersection(*players_achiv)}\n"
    )
    i = 0
    while i < len(players):
        others: set[str] = set()
        j = 0
        while j < len(players_achiv):
            if j != i:
                others = others.union(players_achiv[j])
            j += 1
        only_player = players_achiv[i].difference(others)
        print(f"Only {players[i]} has: {only_player}")
        i += 1
    print()
    i = 0
    while i < len(players):
        missing: set[str] = set(ACHIEVEMENTS.difference(players_achiv[i]))
        print(f"{players[i]} is missing: {missing}")
        i += 1
