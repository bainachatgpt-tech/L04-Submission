from exercise3 import average, first_word, percent


def test_case_1():
    assert average([]) == 0


def test_case_2():
    assert first_word('   ') == ''


def test_case_3():
    assert percent(3, 0) == 0
