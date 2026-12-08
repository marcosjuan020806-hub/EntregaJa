class NoDuplo:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None
        self.anterior = None


class ListaDupla:
    """
    Lista duplamente encadeada (2.3).
    Uso: histórico do pedido/cliente (mais antigo ↔ mais recente).
    """

    def __init__(self):
        self.inicio = None
        self.fim = None
        self._tamanho = 0

    def esta_vazia(self):
        return self.inicio is None

    def quantidade(self):
        return self._tamanho

    def inserir_inicio(self, dado):
        novo = NoDuplo(dado)
        if self.esta_vazia():
            self.inicio = self.fim = novo
        else:
            novo.proximo = self.inicio
            self.inicio.anterior = novo
            self.inicio = novo
        self._tamanho += 1

    def inserir_fim(self, dado):
        novo = NoDuplo(dado)
        if self.esta_vazia():
            self.inicio = self.fim = novo
        else:
            novo.anterior = self.fim
            self.fim.proximo = novo
            self.fim = novo
        self._tamanho += 1

    def inserir_meio(self, posicao: int, dado):
        if posicao < 0 or posicao > self._tamanho:
            raise IndexError("Posição inválida.")
        if posicao == 0:
            self.inserir_inicio(dado)
            return
        if posicao == self._tamanho:
            self.inserir_fim(dado)
            return
        novo = NoDuplo(dado)
        atual = self.inicio
        for _ in range(posicao):
            atual = atual.proximo
        ant = atual.anterior
        ant.proximo = novo
        novo.anterior = ant
        novo.proximo = atual
        atual.anterior = novo
        self._tamanho += 1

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
                self._tamanho -= 1
                return True
            atual = atual.proximo
        return False

    def listar(self):
        """Do início ao fim (mais antigo → mais recente)."""
        r = []
        atual = self.inicio
        while atual is not None:
            r.append(atual.dado)
            atual = atual.proximo
        return r

    def listar_reverso(self):
        """Do fim ao início (mais recente → mais antigo)."""
        r = []
        atual = self.fim
        while atual is not None:
            r.append(atual.dado)
            atual = atual.anterior
        return r

    def limpar(self):
        self.inicio = None
        self.fim = None
        self._tamanho = 0
