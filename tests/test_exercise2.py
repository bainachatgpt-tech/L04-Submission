from exercise2 import is_passing, is_valid_password, clamp


def test_case_1():
    assert is_passing(5) == True


def test_case_2():
    assert is_valid_password('abcdefg1') == True


def test_case_3():
    assert clamp(15, 2, 10) == 10
