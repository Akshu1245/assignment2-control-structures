def is_even(number: int) -> bool:
    """Return True if the given number is even."""
    return number % 2 == 0


def main() -> None:
    raw_input = input("Enter an integer: ")
    try:
        value = int(raw_input.strip())
    except ValueError:
        print("Please enter a valid integer.")
        return

    if is_even(value):
        print(f"{value} is even.")
    else:
        print(f"{value} is odd.")


if __name__ == "__main__":
    main()
