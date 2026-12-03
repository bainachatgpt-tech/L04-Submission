from exercise3 import average, first_word, percent


def test_case_1():
    assert average([]) == 0
    assert average([4, 5]) == 4.5


def test_case_2():
    assert first_word('   ') == ''
    assert first_word('hello world') == 'hello'


def test_case_3():
    assert percent(3, 0) == 0
    assert percent(1, 4) == 25
