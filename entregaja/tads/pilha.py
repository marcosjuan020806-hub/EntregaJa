class NoPilha:
    def __init__(self, dado):
        self.dado = dado
        self.abaixo = None


class Pilha:
    """
    TAD Pilha (LIFO) com nós encadeados.

    Uso no sistema: estorno do último atendimento.

    Invariantes:
        - _tamanho é a quantidade de nós a partir de _topo
        - _topo é None se e somente se a pilha está vazia
    """

    def __init__(self):
        """
        Pós-condição:
            pilha vazia (tamanho == 0)
        """
        self._topo = None
        self._tamanho = 0

    def esta_vazia(self):
        """
        Pós-condição:
            retorna True se e somente se não há elementos
        """
        return self._topo is None

    def empilhar(self, dado):
        """
        Pós-condição:
            dado passa a ser o topo; tamanho aumenta em 1
        """
        novo = NoPilha(dado)
        novo.abaixo = self._topo
        self._topo = novo
        self._tamanho += 1

    def desempilhar(self):
        """
        Pré-condição:
            nenhuma (em pilha vazia não ocorre erro)
        Pós-condição:
            retorna e remove o topo; retorna None se estava vazia
        """
        if self.esta_vazia():
            return None
        dado = self._topo.dado
        self._topo = self._topo.abaixo
        self._tamanho -= 1
        return dado

    def topo(self):
        """
        Pós-condição:
            retorna o topo sem removê-lo, ou None se vazia
        """
        if self.esta_vazia():
            return None
        return self._topo.dado

    def quantidade(self):
        """
        Pós-condição:
            retorna o número de elementos empilhados
        """
        return self._tamanho

    def limpar(self):
        """
        Pós-condição:
            pilha vazia
        """
        self._topo = None
        self._tamanho = 0
