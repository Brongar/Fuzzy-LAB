"""
fuzzy/sets.py
=============
Conjuntos fuzzy e funções de pertinência.
 
Cada função retorna um callable µ(x) → [0, 1].
"""
import numpy

class FuzzySet:
    def __init__(self, universo, funcao_pertinencia="triang", nome=""):
        self.universo = numpy.array(universo)    # Domínio numérico onde o conjunto existe; usa numpy.array() para limitar a apenas um tipo de dado
        self.funcao_pertinencia = funcao_pertinencia    # Função usada para calcular o grau de pertinência de um valor sobre esse conjunto
        self.nome = nome    # Nome (opcional) para o conjunto
    def grau_pertinencia(self, x):
        # Coloca o valor X na função de pertinência dada anteriormente; retorna µ(x) entre [0, 1]; o numpy.clip()
        # Ainda estou pensando em como implementar as funções dentro dessa função de classe
        pass

def funcao_triangular(x, pico, limite_inferior, limite_superior):
    #caso 1: µ(x) = 0, se x <= limite_inferior
    #caso 2: µ(x) = (x - limite_inferior) / (pico - limite_inferior), se limite_inferior < x <= pico
    #caso 3: µ(x) = (limite_superior - x) / (limite_superior - pico), se pico < x < limite_superior
    #caso 4: µ(x) = 0, se x >= limite_superior
    
    #casos 1 e 4
    if (x <= limite_inferior) or (x >= limite_superior):
        print('Caso 1 ou 4')
        return 0
    
    #caso 2
    if limite_inferior < x <= pico:
        print('Caso 2')
        return (x - limite_inferior) / (pico - limite_inferior)
    
    #caso 3
    if pico < x < limite_superior:
        print('Caso 3')
        return (limite_superior - x) / (limite_superior - pico)


def funcao_trapezoidal(x, limite_inferior, pico_inferior, pico_superior, limite_superior):
    """
    Parâmetros:
    limite_inferior : Ponto onde µ(x) começa a subir a partir de 0
    pico_inferior   : Ponto onde µ(x) atinge 1 (início do "platô")
    pico_superior   : Ponto onde µ(x) começa a descer a partir de 1 (fim do "platô")
    limite_superior : Ponto onde µ(x) volta a 0

    Retorna:
    O grau de pertinência µ(x) no intervalo [0, 1].
    """
    #caso 1: µ(x) = 0, se x <= limite_inferior ou x >= limite_superior
    #caso 2: µ(x) = (x - limite_inferior) / (pico_inferior - limite_inferior), se limite_inferior < x <= pico_inferior (transição linear de subida)
    #caso 3: µ(x) = 1, se pico_inferior < x <= pico_superior (platô)
    #caso 4: µ(x) = (limite_superior - x) / (limite_superior - pico_superior), se pico_superior < x < limite_superior (transição linear de descida)

    #caso 1
    if (x <= limite_inferior) or (x >= limite_superior):
        print('Caso 1')
        return 0

    #caso 2 (transição linear de subida)
    if limite_inferior < x <= pico_inferior:
        print('Caso 2')
        return (x - limite_inferior) / (pico_inferior - limite_inferior)

    #caso 3 (platô)
    if pico_inferior < x <= pico_superior:
        print('Caso 3')
        return 1

    #caso 4 (transição linear de descida)
    if pico_superior < x < limite_superior:
        print('Caso 4')
        return (limite_superior - x) / (limite_superior - pico_superior)


def funcao_gaussiana(x, media, sigma):
    """
    Parâmetros:
    media : Centro da curva (ponto onde µ(x) = 1)
    sigma : Desvio padrão; controla a largura/abertura da curva (não pode ser zero)

    Retorna:
    O grau de pertinência µ(x) no intervalo [0, 1], calculado por:
    µ(x) = exp(-((x - media) ** 2) / (2 * sigma ** 2))
    """
    if sigma == 0:
        raise ValueError("O parâmetro 'sigma' (desvio padrão) não pode ser zero.")

    return numpy.exp(-((x - media) ** 2) / (2 * sigma ** 2))
