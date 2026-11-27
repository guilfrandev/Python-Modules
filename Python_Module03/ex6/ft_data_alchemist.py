if __name__ == "__main__":
    players = {
        "Alice": 263,
        "bob": 666,
        "Charlie": 907,
        "dylan": 170,
        "Emma": 568,
        "Gregory": 446,
        "john": 90,
        "kevin": 527,
        "Liam": 54,
    }

    players_keys = players.keys()
    score_average = sum(players.values()) / len(players)

    players_keys = dict.keys(players)
    players_capitalize = [name.capitalize() for name in players]
    only_capitalize = [name for name in players_capitalize if name in players]
    dict_capitalize = {name.capitalize(): players[name] for name in players}
    high_score = {name: players[name] for name in players
                  if players[name] > score_average}

    print("=== Game Data Alchemist ===")
    print(f"Initial list of players: {players_keys}")
    print(f"New list with all names capitalized: {players_capitalize}")
    print(f"New list of capitalized names only: {only_capitalize}")
    print(f"Score dict: {dict_capitalize}")
    print(f"Score average is {round(score_average, 2)}")
    print(f"High scores: {high_score}")
