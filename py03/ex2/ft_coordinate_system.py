import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw: str = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts: list[str] = raw.split(",")
        if len(parts) != 3:
            print("Invalid syntax")
            continue

        coords: list[float] = []
        valid: bool = True
        for part in parts:
            cleaned: str = part.strip()
            try:
                coords.append(float(cleaned))
            except ValueError as err:
                print(f"Error on parameter '{cleaned}': {err}")
                valid = False
                break

        if valid:
            return (coords[0], coords[1], coords[2])


def calc_distance(
    p1: tuple[float, float, float],
    p2: tuple[float, float, float]
) -> float:
    dist: float = math.sqrt(
        (p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2 + (p2[2] - p1[2]) ** 2
    )
    return round(dist, 4)


def main() -> None:
    print("=== Game Coordinate System ===\n")

    print("Get a first set of coordinates")
    first_pos: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {first_pos}")
    x, y, z = first_pos
    print(f"It includes: X={x}, Y={y}, Z={z}")
    center: tuple[float, float, float] = (0.0, 0.0, 0.0)
    print(f"Distance to center: {calc_distance(center, first_pos)}\n")

    print("Get a second set of coordinates")
    second_pos: tuple[float, float, float] = get_player_pos()
    print(
        "Distance between the 2 sets of coordinates: "
        f"{calc_distance(first_pos, second_pos)}"
    )


if __name__ == "__main__":
    main()
