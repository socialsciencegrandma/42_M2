class Plant:
    class _Statistics:
        def __init__(self) -> None:
            self.__grow_calls = 0
            self.__age_calls = 0
            self.__show_calls = 0

        def record_grow(self) -> None:
            self.__grow_calls += 1

        def record_age(self) -> None:
            self.__age_calls += 1

        def record_show(self) -> None:
            self.__show_calls += 1

        def show(self) -> None:
            print(
                f"Stats: {self.__grow_calls} grow, {self.__age_calls} age, "
                f"{self.__show_calls} show"
            )

    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age_days: int = 0,
        growth_rate: float = 0.8,
    ) -> None:
        self._name = name
        self._height = 0.0
        self._age_days = 0
        self._growth_rate = growth_rate
        self._statistics = self._Statistics()

        self.set_height(height, silent=True)
        self.set_age(age_days, silent=True)

    @staticmethod
    def is_older_than_year(age_days: int) -> bool:
        return age_days > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant")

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

        self._height = height + 0.0
        if not silent:
            display_height = f"{height}"
            if display_height[-2:] == ".0":
                display_height = display_height[:-2]
            print(f"Height updated: {display_height}cm")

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
        self._statistics.record_grow()
        self._height = round(self._height + self._growth_rate, 1)

    def age(self, days: int = 1) -> None:
        self._statistics.record_age()
        if days > 0:
            self._age_days += days

    def show(self) -> None:
        self._statistics.record_show()
        print(f"{self._name}: {self._height}cm, {self._age_days} days old")

    def show_statistics(self) -> None:
        print(f"[statistics for {self.get_name()}]")
        self._statistics.show()


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age_days: int = 0,
        color: str = "",
        growth_rate: float = 0.8,
    ) -> None:
        super().__init__(name, height, age_days, growth_rate)
        self.color = color
        self._has_bloomed = False

    def bloom(self) -> None:
        self._has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self._has_bloomed:
            print(f" {self.get_name()} is blooming beautifully!")
        else:
            print(f" {self.get_name()} has not bloomed yet")


class Tree(Plant):
    class _Statistics(Plant._Statistics):
        def __init__(self) -> None:
            super().__init__()
            self.__shade_calls = 0

        def record_shade(self) -> None:
            self.__shade_calls += 1

        def show(self) -> None:
            super().show()
            print(f" {self.__shade_calls} shade")

    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age_days: int = 0,
        trunk_diameter: float = 0.0,
        growth_rate: float = 0.8,
    ) -> None:
        super().__init__(name, height, age_days, growth_rate)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        self._statistics.record_shade()
        print(
            f"Tree {self.get_name()} now produces a shade of "
            f"{self.get_height()}cm long and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age_days: int = 0,
        harvest_season: str = "",
        growth_rate: float = 0.8,
    ) -> None:
        super().__init__(name, height, age_days, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = 0.0

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 0.5

    def age(self, days: int = 1) -> None:
        previous_age = self.get_age()
        super().age(days)
        self.nutritional_value += (self.get_age() - previous_age) / 2

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value:g}")


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age_days: int = 0,
        color: str = "",
        seed_count: int = 0,
        growth_rate: float = 0.8,
    ) -> None:
        super().__init__(name, height, age_days, color, growth_rate)
        self._seed_count = seed_count
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = self._seed_count

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


def show_statistics(plant: Plant) -> None:
    plant.show_statistics()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    for days in (30, 400):
        print(f"Is {days} days more than a year? -> "
              f"{Plant.is_older_than_year(days)}")
    print()

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red", growth_rate=8.0)
    rose.show()
    show_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    show_statistics(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    show_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    show_statistics(oak)
    print()

    print("=== Seed")
    sunflower = Seed(
        "Sunflower", 80.0, 45, "yellow", seed_count=42, growth_rate=30.0
    )
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    show_statistics(sunflower)
    print()

    print("=== Anonymous")
    anonymous = Plant.anonymous()
    anonymous.show()
    show_statistics(anonymous)


if __name__ == "__main__":
    main()
