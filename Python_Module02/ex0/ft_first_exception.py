def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    tests = ["25", "abc"]
    print("=== Garden Temperature ===")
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
