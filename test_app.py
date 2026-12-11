from app import sumar


def test_suma():
    assert sumar(5, 3) == 8


def test_suma_cero():
    assert sumar(5, 0) == 5