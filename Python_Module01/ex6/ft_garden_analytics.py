class Plant:
    class Stats:
        def __init__(self) -> None:
            self.grow_count = 0
            self.age_count = 0
            self.show_count = 0
            self.shade_count = 0

        def show(self) -> None:
            print(f"Stats: {self.grow_count} grow, "
                  f"{self.age_count} age, "
                  f"{self.show_count} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name_plant = name
        self._height_plant = height
        self._age_plant = age
        self.stats = self.Stats()

    def show(self) -> None:
        print(
                f"{self.name_plant}: "
                f"{self._height_plant}cm, "
                f"{self._age_plant} days old")
        self.stats.show_count += 1

    def grow(self) -> None:
        self._height_plant = round(self._height_plant + 0.8, 1)
        self.stats.grow_count += 1

    def age(self) -> None:
        self._age_plant += 1
        self.stats.age_count += 1

    @staticmethod
    def is_older(day: int) -> bool:
        return day > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unkwnown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.bloomed is False:
            print(f" {self.name_plant} has not bloomed yet")
        else:
            print(f" {self.name_plant} is blooming beautifully!")

    def bloom(self) -> None:
        self.bloomed = True


class Seed(Flower):
    def __init__(self, name: str, height: float,
                 age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seeds = 0

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")

    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self.shade_count = 0

        def show(self) -> None:
            super().show()
            print(f" {self.shade_count} shade")

    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}")

    def produce_shade(self) -> None:
        print(f"Tree {self.name_plant} now produces a shade of "
              f"{self._height_plant}cm long and "
              f"{self.trunk_diameter} wide.")
        self.stats.shade_count += 1


class Vegetable(Plant):
    def __init__(self, name: str, height: float,
                 age: int, harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1


def ft_garden_analytics() -> None:
    rose = Flower("Rose", 15.0, 10, "red")
    oak = Tree("Oak", 200.0, 365, 5.0)
    anonymous = Plant.anonymous()
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    print("=== Garden statistics ===")
    print("=== Check year-old ===")
    print(f"Is 30 days more than a year? -> {Plant.is_older(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older(400)}")
    print()
    print("=== Flower")
    rose.show()
    print(f"[statistics for {rose.name_plant}]")
    rose.stats.show()
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    print(f"[statistics for {rose.name_plant}]")
    rose.stats.show()
    print()
    print("=== Tree")
    oak.show()
    print(f"[statistics for {oak.name_plant}]")
    oak.stats.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print(f"[statistics for {oak.name_plant}]")
    oak.stats.show()
    print()
    print("=== Seed")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    print(f"[statistics for {sunflower.name_plant}]")
    sunflower.stats.show()
    print()
    print("=== Anonymous")
    anonymous.show()
    print(f"[statistics for {anonymous.name_plant}]")
    anonymous.stats.show()


if __name__ == "__main__":
    ft_garden_analytics()
