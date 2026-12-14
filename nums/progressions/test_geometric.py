from geometric import Geometric


def test_geometric():
    gp1 = Geometric(2, 2)
    assert gp1.get_item(10) == 1024.0
    assert gp1.get_sum(10) == 2046

    gp2 = Geometric(3, 3)
    assert gp2.get_item(10) == 59049
    assert gp2.get_sum(10) == 88572

    gp3 = Geometric(4, 5)
    assert gp3.get_item(10) == 7812500
    assert gp3.get_sum(10) == 9765624

    gp4 = Geometric(5, 2)
    assert gp4.get_item(10) ==2560
    assert gp4.get_sum(10) == 5115

    gp5 = Geometric(1, 0.5)
    assert gp5.get_sum_infinity() == 2

    gp6 = Geometric(0.5, 0.5)
    assert gp6.get_sum_infinity() == 1


