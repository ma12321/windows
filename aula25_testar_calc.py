from aula24_calculadora_3 import quadrado

def main():
    test_square()

def test_square():
    try:
        assert quadrado(5) == 25
    except:
        print("quadrado de 5 n deu 25")
        
    try:
        assert quadrado(-2) == 4
    except:
        print("quadrado de -2 n deu 4")
    
    try:
        assert quadrado(0) == 0
    except:
        print("quadrado de 0 n deu 0")    
    
    
    '''metodo 1
    if quadrado(2) != 4:
        print("2 ao quadrado n deu 4")
    if quadrado(3) != 9:
        print("3 ao quadrado n deu 9")
    assert quadrado(4) == 12
    '''
    

if __name__ == "__main__":
    main()