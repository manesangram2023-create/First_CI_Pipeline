"""Program 27: Rotate a list to the right by k positions."""


def rotate_list(items, k):
    """Return a new list rotated right by k positions (negative k rotates left)."""
    if not items:
        return []
    shift = k % len(items)
    if shift == 0:
        return list(items)
    return items[-shift:] + items[:-shift]


if __name__ == "__main__":
    print("Rotated:", rotate_list([1, 2, 3, 4, 5], 2))
