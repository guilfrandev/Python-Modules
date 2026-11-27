class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name_plant = name
        self._height_plant = height
        self._age_plant = age

    def show(self) -> None:
        print(
                f"{self.name_plant}: "
                f"{self._height_plant}cm, "
                f"{self._age_plant} days old")

    def grow(self) -> None:
        self._height_plant = round(self._height_plant + 0.8, 1)

    def age(self) -> None:
        self._age_plant += 1

    def get_height(self) -> float:
        return self._height_plant

    def get_age(self) -> int:
        return self._age_plant

    def set_height(self, new_height: float) -> None:
        if new_height >= 0:
            self._height_plant = new_height
            print(f"Height updated: {self._height_plant}cm")
        else:
            print(f"{self.name_plant}: Error, height can't be negative")
            print("Height update rejected")

    def set_age(self, new_age: int) -> None:
        if new_age > 0:
            self._age_plant = new_age
            print(f"Age updated: {self._age_plant} days")
        else:
            print(f"{self.name_plant}: Error, age can't be negative")
            print("Age update rejected")


def ft_garden_security() -> None:
    rose = Plant("Rose", 15.0, 10)
    print("=== Garden Security System===")
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-25.0)
    rose.set_age(-30)
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_garden_security()
