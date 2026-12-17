"""Program 28: Find the intersection of two sets."""


def set_intersection(first, second):
    """Return a new set with elements present in both first and second."""
    result = set()
    for item in first:
        if item in second:
            result.add(item)
    return result


if __name__ == "__main__":
    print("Intersection:", set_intersection({1, 2, 3}, {2, 3, 4}))
