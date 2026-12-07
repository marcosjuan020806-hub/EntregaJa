class NoPilha:
    def __init__(self, dado):
        self.dado = dado
        self.abaixo = None


class Pilha:
    """
    Pilha LIFO com nós encadeados (sem list.append/pop).

    Pré: desempilhar em vazia retorna None.
    Pós: empilhar torna o novo elemento o topo.
    """

    def __init__(self):
        self._topo = None
        self._tamanho = 0

    def esta_vazia(self):
        return self._topo is None

    def empilhar(self, dado):
        novo = NoPilha(dado)
        novo.abaixo = self._topo
        self._topo = novo
        self._tamanho += 1

    def desempilhar(self):
        if self.esta_vazia():
            return None
        dado = self._topo.dado
        self._topo = self._topo.abaixo
        self._tamanho -= 1
        return dado

    def topo(self):
        if self.esta_vazia():
            return None
        return self._topo.dado

    def quantidade(self):
        return self._tamanho

    def limpar(self):
        self._topo = None
        self._tamanho = 0
