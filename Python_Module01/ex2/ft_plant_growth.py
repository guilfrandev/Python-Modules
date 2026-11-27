class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name_plant = name
        self.height_plant = height
        self.age_plant = age

    def show(self) -> None:
        print(
                f"{self.name_plant}: "
                f"{self.height_plant}cm, "
                f"{self.age_plant} days old")

    def grow(self) -> None:
        self.height_plant = round(self.height_plant + 0.8, 1)

    def age(self) -> None:
        self.age_plant += 1


def ft_plant_growth() -> None:
    rose = Plant("Rose", 25.0, 30)
    height_initial = rose.height_plant
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: "
          f"{round(rose.height_plant - height_initial, 1)}cm")


if __name__ == "__main__":
    ft_plant_growth()
