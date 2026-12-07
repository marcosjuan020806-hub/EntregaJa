
class No:
    """Representa um elemento da lista encadeada."""

    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class ListaSimples:
    """
    Implementa uma lista simplesmente encadeada.

    Pode ser utilizada para organizar os elementos
    relacionados a um pedido.
    """

    def __init__(self):
        self.inicio = None
        self.tamanho = 0

    def esta_vazia(self):
        return self.inicio is None

    def inserir_inicio(self, dado):
        novo_no = No(dado)
        novo_no.proximo = self.inicio
        self.inicio = novo_no
        self.tamanho += 1

    def inserir_fim(self, dado):
        novo_no = No(dado)

        if self.esta_vazia():
            self.inicio = novo_no
        else:
            atual = self.inicio

            while atual.proximo is not None:
                atual = atual.proximo

            atual.proximo = novo_no

        self.tamanho += 1

    def listar(self):
        resultado = []
        atual = self.inicio

        while atual is not None:
            resultado.append(atual.dado)
            atual = atual.proximo

        return resultado

    def buscar(self, dado):
        atual = self.inicio

        while atual is not None:
            if atual.dado == dado:
                return True

            atual = atual.proximo

        return False

    def remover(self, dado):
        if self.esta_vazia():
            return False

        if self.inicio.dado == dado:
            self.inicio = self.inicio.proximo
            self.tamanho -= 1
            return True

        anterior = self.inicio
        atual = self.inicio.proximo

        while atual is not None:
            if atual.dado == dado:
                anterior.proximo = atual.proximo
                self.tamanho -= 1
                return True

            anterior = atual
            atual = atual.proximo

        return False

    def quantidade(self):
        return self.tamanho

    def limpar(self):
        self.inicio = None
        self.tamanho = 0
