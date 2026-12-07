class ListaEstatica:
    def __init__(self, capacidade: int = 8):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")
        self.capacidade = capacidade
        self.dados = [None] * capacidade
        self.tamanho = 0

    def esta_vazia(self):
        return self.tamanho == 0

    def esta_cheia(self):
        return self.tamanho >= self.capacidade

    def _validar_posicao(self, posicao: int):
        if not isinstance(posicao, int):
            raise TypeError("A posição deve ser inteiro.")
        if posicao < 0 or posicao >= self.capacidade:
            raise IndexError("Posição inexistente.")

    def inserir(self, item):
        if item is None:
            raise ValueError("Item não pode ser None.")
        if self.esta_cheia():
            raise OverflowError("Lista estática cheia.")
        for i in range(self.capacidade):
            if self.dados[i] is None:
                self.dados[i] = item
                self.tamanho += 1
                return i
        raise OverflowError("Lista estática cheia.")

    def remover(self, posicao: int):
        self._validar_posicao(posicao)
        if self.dados[posicao] is None:
            return False
        self.dados[posicao] = None
        self.tamanho -= 1
        return True

    def atualizar(self, posicao: int, item):
        self._validar_posicao(posicao)
        if self.dados[posicao] is None:
            raise ValueError("Posição vazia; use inserir.")
        if item is None:
            raise ValueError("Item não pode ser None.")
        self.dados[posicao] = item

    def consultar(self, posicao: int):
        self._validar_posicao(posicao)
        return self.dados[posicao]

    def listar(self):
        return [self.dados[i] for i in range(self.capacidade)]

    def listar_ocupados(self):
        return [x for x in self.dados if x is not None]

    def quantidade(self):
        return self.tamanho
