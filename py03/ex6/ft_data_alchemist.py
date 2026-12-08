import random


def main() -> None:
    print("=== Game Data Alchemist ===")
    print()
    names = [
        "Alice", "bob", "Charlie", "dylan", "Emma", "Gregory", "john",
        "kevin", "Liam",
    ]
    capitalized = [name.capitalize() for name in names]
    already_capitalized = [name for name in names if name[0].isupper()]
    scores = {name: random.randint(0, 1000) for name in capitalized}
    average = sum(scores[name] for name in scores) / len(scores)
    high_scores = {
        name: scores[name] for name in scores if scores[name] > average
    }

    print(f"Initial list of players: {names}")
    print(f"New list with all names capitalized: {capitalized}")
    print(f"New list of capitalized names only: {already_capitalized}")
    print()
    print(f"Score dict: {scores}")
    print(f"Score average is {round(average, 2)}")
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
