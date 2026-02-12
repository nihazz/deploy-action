from feature_1 import is_even, square


def test_is_even():
    assert is_even(2) is True
    assert is_even(3) is False


def test_square():
    assert square(4) == 16
    assert square(-3) == 9
