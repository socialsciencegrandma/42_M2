def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1 / 0
    elif operation_number == 2:
        with open("/non/existent/file"):
            pass
    elif operation_number == 3:
        "plant" + 5


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for number in (0, 1, 2, 3, 4):
        print(f"\nTesting operation {number}...")
        try:
            garden_operations(number)
        except (
            ValueError, ZeroDivisionError, FileNotFoundError, TypeError
        ) as error:
            print(f"Caught {error.__class__.__name__}: {error}")
        else:
            print("Operation completed successfully")
    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
