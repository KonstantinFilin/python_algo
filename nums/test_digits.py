from digits import *

def digits_fixtures():
    return [
        (123456, [1, 2, 3, 4, 5, 6]),
        (987, [9, 8, 7])
    ]

def test_digits():
    for i, o in digits_fixtures():
        assert o == digits_str(i)
        assert o == digits_math(i)
