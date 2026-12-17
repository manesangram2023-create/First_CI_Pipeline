"""Program 22: Check whether two strings are anagrams."""


def is_anagram(first, second):
    """Return True if first and second are anagrams, ignoring case and spaces."""
    counts = {}
    for ch in first:
        if ch != " ":
            key = ch.lower()
            counts[key] = counts.get(key, 0) + 1

    for ch in second:
        if ch != " ":
            key = ch.lower()
            if key not in counts or counts[key] == 0:
                return False
            counts[key] -= 1

    for remaining in counts.values():
        if remaining != 0:
            return False
    return True


if __name__ == "__main__":
    s1 = input("Enter first string: ")
    s2 = input("Enter second string: ")
    print("Anagram:", is_anagram(s1, s2))
