def sum_one_to_fifty() -> int:
    total = 0
    for number in range(1, 51):
        total += number
    return total


def main() -> None:
    total = sum_one_to_fifty()
    print(f"The sum of integers from 1 to 50 is {total}.")


if __name__ == "__main__":
    main()
