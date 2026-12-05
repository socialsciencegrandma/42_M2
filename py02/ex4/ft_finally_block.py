class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        self.args = (message,)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


def water_plant(plant_name: str) -> None:
    if not plant_name or plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    test_cases = (
        ("Testing valid plants...", ("Tomato", "Lettuce", "Carrots")),
        ("Testing invalid plants...", ("Tomato", "lettuce", "Carrots")),
    )

    for label, plant_names in test_cases:
        print(f"\n{label}")
        print("Opening watering system")
        try:
            for plant_name in plant_names:
                water_plant(plant_name)
        except PlantError as error:
            print(f"Caught PlantError: {error}")
            print(".. ending tests and returning to main")
            return
        finally:
            print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    test_watering_system()
    print("\nCleanup always happens, even with errors!")
