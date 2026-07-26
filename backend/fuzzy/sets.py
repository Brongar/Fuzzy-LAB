"""
fuzzy/sets.py
=============
Conjuntos fuzzy e funções de pertinência.
 
Cada função retorna um callable µ(x) → [0, 1].
"""
from typing import Callable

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

