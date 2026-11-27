import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates = input("Enter new coordinates as "
                            "floats in format 'x,y,z': ")
        parts = coordinates.split(",")
        if not parts[2:] or parts[3:]:
            print("Invalid syntax")
            continue
        try:
            param = parts[0]
            x = float(parts[0])
            param = parts[1]
            y = float(parts[1])
            param = parts[2]
            z = float(parts[2])

            return (x, y, z)
        except ValueError as error:
            print(f"Error on parameter '{param}': {error}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    tuple1 = get_player_pos()
    distance_center = round(
        math.sqrt(tuple1[0] ** 2 + tuple1[1] ** 2 + tuple1[2] ** 2), 4
    )
    print(f"Got a first tuple: ({tuple1[0]}, {tuple1[1]}, {tuple1[2]})")
    print(f"It includes: X={tuple1[0]}, Y={tuple1[1]}, Z={tuple1[2]}")
    print(f"Distance to center: {distance_center}")
    print("\nGet a second set of coordinates")
    tuple2 = get_player_pos()
    distance_between = round(
        math.sqrt(
            (tuple2[0] - tuple1[0]) ** 2
            + (tuple2[1] - tuple1[1]) ** 2
            + (tuple2[2] - tuple1[2]) ** 2
        ),
        4,
    )
    print(f"Distance between the 2 sets of coordinates: {distance_between}")
