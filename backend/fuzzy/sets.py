"""
fuzzy/sets.py
=============
Conjuntos fuzzy e funções de pertinência.
 
Cada função retorna um callable µ(x) → [0, 1].
<<<<<<< Updated upstream
"""
=======
"""
from typing import Callable


import numpy

class FuzzySet:
    def __init__(self, universo, funcao_pertinencia, nome=""):
        self.universo = numpy.array(universo)    # Domínio numérico onde o conjunto existe; usa numpy.array() para limitar a apenas um tipo de dado
        self.funcao_pertinencia = funcao_pertinencia    # Função usada para calcular o grau de pertinência de um valor sobre esse conjunto
        self.nome = nome    # Nome (opcional) para o conjunto
    def grau_pertinencia(self, x):
        # Vai receber um valor X e inserir esse valor na funcao de pertinência (self.funcao_pertinencia) atribuida ao conjunto
        pass



def sino_fuzzy(a: float, b: float, c: float) -> Callable[[float], float]:
    """
    Parâmetros:
    a : Largura do sino (não pode ser zero)
    b : Inclinação das bordas
    c : Centro (ponto máximo do sino)
    
    Retorna:
    Um callable μ(x) que calcula o grau de pertinência no intervalo [0, 1].
    """
    if a == 0:
        raise ValueError("O parâmetro 'a' (largura) não pode ser zero.")
        
    def mu(x: float) -> float:
        return 1.0 / (1.0 + abs((x - c) / a) ** (2 * b))
        
    return mu

>>>>>>> Stashed changes
