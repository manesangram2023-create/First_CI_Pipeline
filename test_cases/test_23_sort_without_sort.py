import importlib

module = importlib.import_module("23_sort_without_sort")
bubble_sort = module.bubble_sort


def test_normal_list():
    original = [5, 2, 9, 1]
    assert bubble_sort(original) == [1, 2, 5, 9]
    assert original == [5, 2, 9, 1]


def test_empty_list():
    assert bubble_sort([]) == []


def test_single_element():
    assert bubble_sort([42]) == [42]


def test_negative_and_duplicates():
    assert bubble_sort([3, -1, 2, -1, 0]) == [-1, -1, 0, 2, 3]
