from homework_l04 import square, is_teen, initials, median, longest_increasing_run


def test_case_1():
    assert square(-4) == 16


def test_case_2():
    assert is_teen(13) == True


def test_case_3():
    assert initials('  Mohamed Nour Baina ') == 'MNB'


def test_case_4():
    assert median([7, 1, 3, 9]) == 5.0


def test_case_5():
    assert longest_increasing_run([3, 5, 7, 1, 2]) == 3
