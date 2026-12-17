"""Program 24: Merge two already sorted lists into one sorted list."""


def merge_sorted_lists(list1, list2):
    """Return a single sorted list containing all elements from list1 and list2."""
    merged = []
    i = 0
    j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    while i < len(list1):
        merged.append(list1[i])
        i += 1

    while j < len(list2):
        merged.append(list2[j])
        j += 1

    return merged


if __name__ == "__main__":
    print("Merged:", merge_sorted_lists([1, 3, 5], [2, 4]))
