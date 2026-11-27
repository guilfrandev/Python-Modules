def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1 / 0
    elif operation_number == 2:
        open("test.txt")
    elif operation_number == 3:
        "abc" + 2


def test_error_types() -> None:
    tests = [0, 1, 2, 3, 4]
    print("=== Garden Error Types Demo ===")
    for i in tests:
        try:
            print(f"Testing operation {i}...")
            garden_operations(i)
            print("Operation completed successfully")
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as error:
            print(f"Caught {error.__class__.__name__}: {error}")
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
