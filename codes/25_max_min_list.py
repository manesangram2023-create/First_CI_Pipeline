"""Program 25: Find the maximum and minimum elements in a list without max()/min()."""


def find_max_min(numbers):
    """Return a tuple (maximum, minimum) from numbers; raise ValueError if empty."""
    if not numbers:
        raise ValueError("Cannot find max and min of an empty list")

    maximum = numbers[0]
    minimum = numbers[0]
    for num in numbers[1:]:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num
    return (maximum, minimum)


if __name__ == "__main__":
    print("Max and Min:", find_max_min([4, 9, 1, 7]))
