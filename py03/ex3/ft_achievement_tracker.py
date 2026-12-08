import random


ACHIEVEMENTS = [
    "Crafting Genius", "World Savior", "Master Explorer",
    "Collector Supreme", "Untouchable", "Boss Slayer", "Strategist",
    "Unstoppable", "Speed Runner", "Survivor", "Treasure Hunter",
    "First Steps", "Sharp Mind", "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 9)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()
    players = {
        "Alice": gen_player_achievements(),
        "Bob": gen_player_achievements(),
        "Charlie": gen_player_achievements(),
        "Dylan": gen_player_achievements(),
    }

    all_distinct = set()
    common = set(ACHIEVEMENTS)
    for player in players:
        achievements = players[player]
        print(f"Player {player}: {achievements}")
        all_distinct = all_distinct.union(achievements)
        common = common.intersection(achievements)

    print()
    print(f"All distinct achievements: {all_distinct}")
    print()
    print(f"Common achievements: {common}")
    print()

    for player in players:
        others = set()
        for other in players:
            if other != player:
                others = others.union(players[other])
        only_player = players[player].difference(others)
        print(f"Only {player} has: {only_player}")

    print()
    for player in players:
        missing = set(ACHIEVEMENTS).difference(players[player])
        print(f"{player} is missing: {missing}")


if __name__ == "__main__":
    main()
