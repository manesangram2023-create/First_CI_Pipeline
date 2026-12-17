"""Program 26: Find the sum of elements in a list using a loop."""


def sum_of_list(numbers):
    """Return the sum of all elements in numbers; return 0 for an empty list."""
    total = 0
    for num in numbers:
        total += num
    return total


if __name__ == "__main__":
    print("Sum:", sum_of_list([1, 2, 3, 4]))
