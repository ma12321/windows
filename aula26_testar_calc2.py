from aula24_calculadora_3 import quadrado

def test_square_positive_par():
    assert quadrado(2) == 4
    assert quadrado(4) == 16

def test_square_positive_impar():
    assert quadrado(5) == 25

def test_square_positive_impar():
    assert quadrado(5) == 25
    
def test_square_neutro():
    assert quadrado(0) == 0
    
def test_square_negativo_impar():
    assert quadrado(-5) == 25
    
def test_square_negative_par():
    assert quadrado(-4) == 16

#digitar pytest aula26_testar_calc2.py no terminal