import importlib

module = importlib.import_module("24_merge_sorted_lists")
merge_sorted_lists = module.merge_sorted_lists


def test_normal_merge():
    assert merge_sorted_lists([1, 3, 5], [2, 4]) == [1, 2, 3, 4, 5]


def test_one_empty_list():
    assert merge_sorted_lists([], [1, 2, 3]) == [1, 2, 3]
    assert merge_sorted_lists([1, 2, 3], []) == [1, 2, 3]


def test_both_empty():
    assert merge_sorted_lists([], []) == []


def test_negative_and_duplicates():
    assert merge_sorted_lists([-5, 0, 2], [-3, 0, 4]) == [-5, -3, 0, 0, 2, 4]
