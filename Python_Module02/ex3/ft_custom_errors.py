class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        GardenError.__init__(self, message)


def ft_custom_error() -> None:
    tests = ["PlantError", "WaterError"]
    print("=== Custom Garden Errors Demo ===")
    for i in tests:
        try:
            print(f"\nTesting {i}...")
            if i == "PlantError":
                raise PlantError("The tomato plant is wilting!")
            elif i == "WaterError":
                raise WaterError("Not enough water in the tank!")
        except (PlantError, WaterError) as error:
            print(f"Caught {error.__class__.__name__}: {error}")
    print("\nTesting catching all garden errors...")
    for i in tests:
        try:
            if i == "PlantError":
                raise PlantError("The tomato plant is wilting!")
            elif i == "WaterError":
                raise WaterError("Not enough water in the tank!")
        except GardenError as error:
            print(f"Caught GardenError: {error}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    ft_custom_error()
