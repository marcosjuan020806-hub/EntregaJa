class NoFila:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class Fila:

    def __init__(self):
        self._inicio = None
        self._fim = None
        self._tamanho = 0

    def esta_vazia(self):
        return self._inicio is None

    def enfileirar(self, dado):
        novo = NoFila(dado)
        if self.esta_vazia():
            self._inicio = self._fim = novo
        else:
            self._fim.proximo = novo
            self._fim = novo
        self._tamanho += 1

    def desenfileirar(self):
        if self.esta_vazia():
            return None
        dado = self._inicio.dado
        self._inicio = self._inicio.proximo
        if self._inicio is None:
            self._fim = None
        self._tamanho -= 1
        return dado

    def frente(self):
        if self.esta_vazia():
            return None
        return self._inicio.dado

    def listar(self):
        r = []
        atual = self._inicio
        while atual is not None:
            r.append(atual.dado)
            atual = atual.proximo
        return r

    def quantidade(self):
        return self._tamanho

    def limpar(self):
        self._inicio = None
        self._fim = None
        self._tamanho = 0


class FilaPrioridade:
    """Três filas próprias: alta, normal, baixa."""

    PRIORIDADES = ("alta", "normal", "baixa")

    def __init__(self):
        self._alta = Fila()
        self._normal = Fila()
        self._baixa = Fila()
        self._por_nome = {
            "alta": self._alta,
            "normal": self._normal,
            "baixa": self._baixa,
        }

    def esta_vazia(self):
        return (
            self._alta.esta_vazia()
            and self._normal.esta_vazia()
            and self._baixa.esta_vazia()
        )

    def inserir(self, pedido, prioridade="normal"):
        prioridade = prioridade.lower()
        if prioridade not in self._por_nome:
            raise ValueError("Prioridade inválida.")
        if pedido is None:
            raise ValueError("Pedido não pode ser None.")
        self._por_nome[prioridade].enfileirar(pedido)

    def remover_proximo(self):
        for nome in self.PRIORIDADES:
            fila = self._por_nome[nome]
            if not fila.esta_vazia():
                return fila.desenfileirar()
        return None

    def consultar_proximo(self):
        for nome in self.PRIORIDADES:
            fila = self._por_nome[nome]
            if not fila.esta_vazia():
                return fila.frente()
        return None

    def listar(self):
        r = []
        for nome in self.PRIORIDADES:
            r.extend(self._por_nome[nome].listar())
        return r

    def quantidade(self):
        return (
            self._alta.quantidade()
            + self._normal.quantidade()
            + self._baixa.quantidade()
        )

    def limpar(self):
        self._alta.limpar()
        self._normal.limpar()
        self._baixa.limpar()
