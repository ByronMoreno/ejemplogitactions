import pytest

from calculadora import sumar, restar, multiplicar, dividir

def test_sumar():
    assert sumar(5, 3) == 8

def test_restar():
    assert restar(10, 4) == 6

def test_multiplicar():
    assert multiplicar(5, 3) == 15

def test_dividir():
    assert dividir(10, 2) == 5

def test_dividir_para_cero():
    with pytest.raises(ValueError):
        dividir(10, 0)
