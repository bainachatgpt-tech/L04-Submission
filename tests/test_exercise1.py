from exercise1 import is_even, rectangle_area, double


def test_case_1():
    assert is_even(4) == True
    assert not is_even(7)


def test_case_2():
    assert rectangle_area(3, 5) == 15


def test_case_3():
    assert double(6) == 12
    assert double(0) == 0
