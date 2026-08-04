"""
fuzzy/sets.py
=============
Conjuntos fuzzy e funções de pertinência.
 
Cada função retorna um callable µ(x) → [0, 1].
"""
import numpy as np
import matplotlib.pyplot as plt

class Entradas:   # Não sei que nome botar
    """
    Junta todas funções de pertinência de uma entrada
    """
    def __init__(self, nome=''):
        self.sets = []
        self.nome = nome

    def plotar(self, show=True):
        if self.sets != None:
            for i in self.sets:
                i.plot()
            plt.title(self.nome)    # Titula o gráfico com o nome dado
            plt.show()

    def adicionar_mf(self, mf:FuzzySet):
        self.sets.append(mf)
                

class FuzzySet:
    def __init__(self, universo, funcao_pertinencia, nome=""):
        self.universo = np.array(universo)    # Domínio numérico onde o conjunto existe; usa numpy.array() para limitar a apenas um tipo de dado
        self.funcao_pertinencia = funcao_pertinencia    # Função usada para calcular o grau de pertinência de um valor sobre esse conjunto
        self.nome = nome    # Nome (opcional) para o conjunto

    def show_func(self):    # mostra os parametros da funcao do FuzzySet
            self.funcao_pertinencia.show_self()

    def grau_pertinencia(self, x):
        """
        Coloca o valor X na função de pertinência dada anteriormente; retorna µ(x) entre [0, 1]; o numpy.clip()
        """
        grau = self.funcao_pertinencia.calcular_grau(x) # grau recebe o grau de pertinencia de X dentro do conjunto a partir da função dada
        return grau

    def plot(self, show=False):
        """
        Transforma os valores em um gráfico
        """
        valores_y = []
        for x in self.universo:
            valores_y.append(self.grau_pertinencia(x))

        plt.plot(self.universo, valores_y, label=self.nome)
        plt.ylim(-0.05, 1.05)   # Define os limites de vizualização do gráfico no eixo Y
        plt.grid(True)  # Aplica um grid para melhor vizualização do gráfico
        plt.legend()    # Aplica uma breve legenda usando o parâmetro <label> dado no plt.plot()
        if show:
            plt.show()  # Abre uma janela para vizualizar o gráfico
    

class FuncaoTriangular:
    def __init__(self, pico, limite_inferior, limite_superior):
        self.pico = pico
        self.limite_inferior = limite_inferior
        self.limite_superior = limite_superior

    def show_self(self):    # mostra os parametros da função
        print(f'Limite Inferior {self.limite_inferior}')
        print(f'Pico: {self.pico}')
        print(f'Limite Superior: {self.limite_superior}')

    def calcular_grau(self, x):
        """
        Retorna o grau de pertinência de X baseado na função
        """
        #caso 1: µ(x) = 0, se x <= limite_inferior
        #caso 2: µ(x) = (x - limite_inferior) / (pico - limite_inferior), se limite_inferior < x <= pico
        #caso 3: µ(x) = (limite_superior - x) / (limite_superior - pico), se pico < x < limite_superior
        #caso 4: µ(x) = 0, se x >= limite_superior
        
        #casos 1 e 4
        if (x <= self.limite_inferior) or (x >= self.limite_superior):
            return 0
        
        #caso 2
        if self.limite_inferior < x <= self.pico:
            return (x - self.limite_inferior) / (self.pico - self.limite_inferior)
        
        #caso 3
        if self.pico < x < self.limite_superior:
            return (self.limite_superior - x) / (self.limite_superior - self.pico)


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

    return np.exp(-((x - media) ** 2) / (2 * sigma ** 2))


if __name__ == '__main__':
    ## TESTES

    universo_temp = np.linspace(35, 45, 100)

    func_teste = FuncaoTriangular(38, 36, 40)   # cria um objeto de funcao triangular
    func_teste2 = FuncaoTriangular(40, 38, 42)  # segundo teste, pico em 40


    fuzset_test = FuzzySet(universo_temp, func_teste, nome='Febre')  # cria um FuzzySet pra testar
    fuzset_test2 = FuzzySet(universo_temp, func_teste2, nome='Febre Alta')  # cria um FuzzySet pra testar

    #   Por enquanto apenas Funcao Triangular

    """     Essas duas linhas abrem janelas separadas de gráfico, um pra cada subconjunto
    fuzset_test.plot(show=True)
    fuzset_test2.plot(show=True)
    """

    teste_sistema = Entradas(nome='Temperatura Corporal')
    teste_sistema.adicionar_mf(fuzset_test)
    teste_sistema.adicionar_mf(fuzset_test2)
    teste_sistema.plotar()  # abre uma janela com um gráfico que mostra todos subconjuntos do sistema