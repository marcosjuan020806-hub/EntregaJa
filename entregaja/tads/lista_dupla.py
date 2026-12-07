class NoDuplo:
    """
    Representa um nó da lista duplamente encadeada.
    """

    def __init__(self, dado):
        self.dado = dado
        self.anterior = None
        self.proximo = None


class ListaDupla:
    """
    Implementa uma lista duplamente encadeada.

    Será utilizada para armazenar o histórico de atendimentos,
    permitindo percorrer os registros nos dois sentidos.
    """

    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def esta_vazia(self):
        return self.inicio is None

    def inserir_inicio(self, dado):
        novo_no = NoDuplo(dado)

        if self.esta_vazia():
            self.inicio = novo_no
            self.fim = novo_no
        else:
            novo_no.proximo = self.inicio
            self.inicio.anterior = novo_no
            self.inicio = novo_no

        self.tamanho += 1

    def inserir_fim(self, dado):
        novo_no = NoDuplo(dado)

        if self.esta_vazia():
            self.inicio = novo_no
            self.fim = novo_no
        else:
            novo_no.anterior = self.fim
            self.fim.proximo = novo_no
            self.fim = novo_no

        self.tamanho += 1

    def listar_inicio_fim(self):
        resultado = []
        atual = self.inicio

        while atual is not None:
            resultado.append(atual.dado)
            atual = atual.proximo

        return resultado

    def listar_fim_inicio(self):
        resultado = []
        atual = self.fim

        while atual is not None:
            resultado.append(atual.dado)
            atual = atual.anterior

        return resultado

    def buscar(self, dado):
        atual = self.inicio

        while atual is not None:
            if atual.dado == dado:
                return True

            atual = atual.proximo

        return False

    def remover(self, dado):
        atual = self.inicio

        while atual is not None:
            if atual.dado == dado:

                if atual.anterior is not None:
                    atual.anterior.proximo = atual.proximo
                else:
                    self.inicio = atual.proximo

                if atual.proximo is not None:
                    atual.proximo.anterior = atual.anterior
                else:
                    self.fim = atual.anterior

                self.tamanho -= 1
                return True

            atual = atual.proximo

        return False

    def quantidade(self):
        return self.tamanho

    def limpar(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0
