"""Program 23: Sort a list in ascending order using Bubble Sort."""


def bubble_sort(numbers):
    """Return a new sorted list in ascending order without modifying numbers."""
    result = list(numbers)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


if __name__ == "__main__":
    nums = [5, 2, 9, 1]
    print("Sorted list:", bubble_sort(nums))
