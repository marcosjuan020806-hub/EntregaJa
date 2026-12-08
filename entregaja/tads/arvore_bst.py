class NoBST:
    def __init__(self, chave, dado):
        self.chave = chave
        self.dado = dado
        self.esquerda = None
        self.direita = None


class ArvoreBST:
    """
    Árvore binária de busca.
    Operações: inserir, buscar, remover, pré/em/pós-ordem, altura.
    Pré: chave comparável; dado não None na inserção.
    Pós: em_ordem retorna sequência não decrescente de chaves.
    """

    def __init__(self, chave_de=None):
        self.raiz = None
        self._tamanho = 0
        self._chave_de = chave_de

    def esta_vazia(self):
        return self.raiz is None

    def quantidade(self):
        return self._tamanho

    def _obter_chave(self, dado, chave=None):
        if chave is not None:
            return chave
        if self._chave_de is not None:
            return self._chave_de(dado)
        return dado

    def inserir(self, dado, chave=None):
        if dado is None:
            raise ValueError("Dado não pode ser None.")
        k = self._obter_chave(dado, chave)
        if self.buscar(k) is not None:
            return False
        self.raiz = self._inserir(self.raiz, k, dado)
        self._tamanho += 1
        return True

    def _inserir(self, no, chave, dado):
        if no is None:
            return NoBST(chave, dado)
        if chave < no.chave:
            no.esquerda = self._inserir(no.esquerda, chave, dado)
        elif chave > no.chave:
            no.direita = self._inserir(no.direita, chave, dado)
        return no

    def buscar(self, chave):
        no = self.raiz
        while no is not None:
            if chave == no.chave:
                return no.dado
            if chave < no.chave:
                no = no.esquerda
            else:
                no = no.direita
        return None

    def remover(self, chave):
        if self.buscar(chave) is None:
            return False
        self.raiz = self._remover(self.raiz, chave)
        self._tamanho -= 1
        return True

    def _remover(self, no, chave):
        if no is None:
            return None
        if chave < no.chave:
            no.esquerda = self._remover(no.esquerda, chave)
        elif chave > no.chave:
            no.direita = self._remover(no.direita, chave)
        else:
            if no.esquerda is None:
                return no.direita
            if no.direita is None:
                return no.esquerda
            sucessor = self._minimo(no.direita)
            no.chave = sucessor.chave
            no.dado = sucessor.dado
            no.direita = self._remover(no.direita, sucessor.chave)
        return no

    def _minimo(self, no):
        while no.esquerda is not None:
            no = no.esquerda
        return no

    def em_ordem(self):
        resultado = []
        self._em_ordem(self.raiz, resultado)
        return resultado

    def _em_ordem(self, no, resultado):
        if no is not None:
            self._em_ordem(no.esquerda, resultado)
            resultado.append(no.dado)
            self._em_ordem(no.direita, resultado)

    def pre_ordem(self):
        resultado = []
        self._pre_ordem(self.raiz, resultado)
        return resultado

    def _pre_ordem(self, no, resultado):
        if no is not None:
            resultado.append(no.dado)
            self._pre_ordem(no.esquerda, resultado)
            self._pre_ordem(no.direita, resultado)

    def pos_ordem(self):
        resultado = []
        self._pos_ordem(self.raiz, resultado)
        return resultado

    def _pos_ordem(self, no, resultado):
        if no is not None:
            self._pos_ordem(no.esquerda, resultado)
            self._pos_ordem(no.direita, resultado)
            resultado.append(no.dado)

    def altura(self):
        return self._altura(self.raiz)

    def _altura(self, no):
        if no is None:
            return -1
        return 1 + max(self._altura(no.esquerda), self._altura(no.direita))
