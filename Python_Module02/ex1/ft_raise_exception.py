def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)
    if temp_int > 40:
        raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
    elif temp_int < 0:
        raise ValueError(f"{temp_int}°C is too cold for plants (min 0°C)")
    else:
        return temp_int


def test_temperature() -> None:
    tests = ["25", "abc", "100", "-50"]
    print("=== Garden Temperature Checker ===")
    for i in tests:
        try:
            print()
            print(f"Input data is '{i}'")
            input_temperature(i)
            print(f"Temperature is now {i}°C")
        except ValueError as error:
            print(f"Caught input_temperature error: {error}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
