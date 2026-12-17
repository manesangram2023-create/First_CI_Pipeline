import importlib

module = importlib.import_module("27_rotate_list")
rotate_list = module.rotate_list


def test_rotate_right():
    original = [1, 2, 3, 4, 5]
    assert rotate_list(original, 2) == [4, 5, 1, 2, 3]
    assert original == [1, 2, 3, 4, 5]


def test_rotate_larger_than_length():
    assert rotate_list([1, 2, 3], 5) == [2, 3, 1]


def test_rotate_negative_k_left():
    assert rotate_list([1, 2, 3, 4, 5], -1) == [2, 3, 4, 5, 1]


def test_empty_list():
    assert rotate_list([], 3) == []
