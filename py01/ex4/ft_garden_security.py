class Plant:
    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age_days: int = 0,
        growth_rate: float = 0.8,
    ) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._age_days: int = 0
        self._growth_rate: float = growth_rate

        self.set_height(height, silent=True)
        self.set_age(age_days, silent=True)

    def get_name(self) -> str:
        return self._name

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_days

    def set_height(self, height: float, silent: bool = False) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            if not silent:
                print("Height update rejected")
            return

        self._height = float(height)
        if not silent:
            display_h = int(height) if height == int(height) else height
            print(f"Height updated: {display_h}cm")

    def set_age(self, age_days: int, silent: bool = False) -> None:
        if age_days < 0:
            print(f"{self._name}: Error, age can't be negative")
            if not silent:
                print("Age update rejected")
            return

        self._age_days = age_days
        if not silent:
            print(f"Age updated: {age_days} days")

    def grow(self) -> None:
        self._height = round(self._height + self._growth_rate, 1)

    def age(self) -> None:
        self._age_days += 1

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age_days} days old")


def main() -> None:
    print("=== Garden Security System ===")
    rose: Plant = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()

    rose.set_height(25)
    rose.set_age(30)
    print()

    rose.set_height(-5)
    rose.set_age(-3)
    print()

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
