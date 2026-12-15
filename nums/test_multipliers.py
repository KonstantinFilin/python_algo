from multipliers import *

def test_ferma():
    assert ferma(17) == [1, 17]
    assert ferma(36) == [2, 18]
    assert ferma(27) == [3, 9]
    assert ferma(121) == [11, 11]