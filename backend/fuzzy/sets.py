"""
fuzzy/sets.py
=============
Conjuntos fuzzy e funções de pertinência.
 
Cada função retorna um callable µ(x) → [0, 1].
"""
import numpy

class FuzzySet:
    def __init__(self, universo, funcao_pertinencia, nome=""):
        self.universo = numpy.array(universo)    # Domínio numérico onde o conjunto existe; usa numpy.array() para limitar a apenas um tipo de dado
        self.funcao_pertinencia = funcao_pertinencia    # Função usada para calcular o grau de pertinência de um valor sobre esse conjunto
        self.nome = nome    # Nome (opcional) para o conjunto

    def show_func(self):    # mostra os parametros da funcao do FuzzySet
            self.funcao_pertinencia.show_self()

    def grau_pertinencia(self, x):
        # Coloca o valor X na função de pertinência dada anteriormente; retorna µ(x) entre [0, 1]; o numpy.clip()
        grau = self.funcao_pertinencia.calcular_grau(x) # grau recebe o grau de pertinencia de X dentro do conjunto a partir da função dada
        return grau

    

class FuncaoTriangular:
    def __init__(self, pico, limite_inferior, limite_superior):
        self.pico = pico
        self.limite_inferior = limite_inferior
        self.limite_superior = limite_superior

    def show_self(self):    # mostra os parametros da função
        print(f'Limite Inferior {self.limite_inferior}')
        print(f'Pico: {self.pico}')
        print(f'Limite Superior: {self.limite_superior}')

    def calcular_grau(self, x):     # retorna o grau de pertinência de X baseado na função
        #caso 1: µ(x) = 0, se x <= limite_inferior
        #caso 2: µ(x) = (x - limite_inferior) / (pico - limite_inferior), se limite_inferior < x <= pico
        #caso 3: µ(x) = (limite_superior - x) / (limite_superior - pico), se pico < x < limite_superior
        #caso 4: µ(x) = 0, se x >= limite_superior
        
        #casos 1 e 4
        if (x <= self.limite_inferior) or (x >= self.limite_superior):
            print('Caso 1 ou 4')
            return 0
        
        #caso 2
        if self.limite_inferior < x <= self.pico:
            print('Caso 2')
            return (x - self.limite_inferior) / (self.pico - self.limite_inferior)
        
        #caso 3
        if self.pico < x < self.limite_superior:
            print('Caso 3')
            return (self.limite_superior - x) / (self.limite_superior - self.pico)
            

''' descontinuado; estou criando uma classe pra função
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
'''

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



## TESTES

func_teste = FuncaoTriangular(38, 36, 40)   # cria um objeto de funcao triangular

print(func_teste)   # printa o objeto
#func_teste.show_self() # printa os parametros
print(func_teste.calcular_grau(36.5))   # calcula o grau de pertinencia a partir de X


print()
fuzset_test = FuzzySet(100, func_teste, nome='teste')  # cria um FuzzySet pra testar

fuzset_test.show_func()    # mostra os parametros da funcao dada

print()

print(fuzset_test.grau_pertinencia(36.5))   # calcular o grau de pertinencia a partir de dada funcao

#   Por enquanto apenas Funcao Triangular

##