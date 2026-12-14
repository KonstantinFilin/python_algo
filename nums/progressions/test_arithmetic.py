from arithmetic import Arithmetic


def test_arithmetic():
    ap1 = Arithmetic(1)
    assert ap1.get_item(1, 15) == 15
    assert ap1.get_sum(15, 15) == 120

    ap2 = Arithmetic(3)
    assert ap2.get_item(3, 20) == 60
    assert ap2.get_sum(60, 20) == 630

    ap3 = Arithmetic(99)
    assert ap3.get_item(-7, 15) == 1
    assert ap3.get_sum(1, 15) == 750

