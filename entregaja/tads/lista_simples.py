class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class ListaSimples:
    """
    Lista encadeada simples (2.1 e 2.2).
    Uso no tema: itens do pedido atual.
    """

    def __init__(self):
        self.inicio = None
        self._tamanho = 0

    def esta_vazia(self):
        return self.inicio is None

    def quantidade(self):
        return self._tamanho

    def inserir_inicio(self, dado):
        novo = No(dado)
        novo.proximo = self.inicio
        self.inicio = novo
        self._tamanho += 1

    def inserir_fim(self, dado):
        novo = No(dado)
        if self.esta_vazia():
            self.inicio = novo
        else:
            atual = self.inicio
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo
        self._tamanho += 1

    def inserir_meio(self, posicao: int, dado):
        """posicao 0 = início; posicao == tamanho = fim."""
        if posicao < 0 or posicao > self._tamanho:
            raise IndexError("Posição inválida.")
        if posicao == 0:
            self.inserir_inicio(dado)
            return
        if posicao == self._tamanho:
            self.inserir_fim(dado)
            return
        novo = No(dado)
        atual = self.inicio
        for _ in range(posicao - 1):
            atual = atual.proximo
        novo.proximo = atual.proximo
        atual.proximo = novo
        self._tamanho += 1

    def remover(self, dado):
        if self.esta_vazia():
            return False
        if self.inicio.dado == dado:
            self.inicio = self.inicio.proximo
            self._tamanho -= 1
            return True
        ant = self.inicio
        atual = self.inicio.proximo
        while atual is not None:
            if atual.dado == dado:
                ant.proximo = atual.proximo
                self._tamanho -= 1
                return True
            ant = atual
            atual = atual.proximo
        return False

    def buscar(self, dado):
        atual = self.inicio
        while atual is not None:
            if atual.dado == dado:
                return atual.dado
            atual = atual.proximo
        return None

    def listar(self):
        r = []
        atual = self.inicio
        while atual is not None:
            r.append(atual.dado)
            atual = atual.proximo
        return r

    def limpar(self):
        self.inicio = None
        self._tamanho = 0
