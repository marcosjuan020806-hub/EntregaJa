
class ListaEstatica:
    """
    Representa uma lista de capacidade fixa para pedidos.

    Cada posição pode armazenar um pedido ou ficar livre.
    """

    def __init__(self, capacidade=8):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")

        self.capacidade = capacidade
        self.pedidos = [None] * capacidade

    def listar(self):
        return self.pedidos.copy()

    def buscar_por_posicao(self, posicao):
        self._validar_posicao(posicao)
        return self.pedidos[posicao]

    def _validar_posicao(self, posicao):
        if not isinstance(posicao, int):
            raise TypeError("A posição deve ser um número inteiro.")

        if posicao < 0 or posicao >= self.capacidade:
            raise IndexError("Posição inexistente.")

    def inserir(self, pedido):
        if pedido is None:
            raise ValueError("É necessário informar um pedido.")

        for indice in range(self.capacidade):
            if self.pedidos[indice] is None:
                self.pedidos[indice] = pedido
                return indice

        raise OverflowError("Não existem posições livres.")

    def remover(self, posicao):
        self._validar_posicao(posicao)

        if self.pedidos[posicao] is None:
            return False

        self.pedidos[posicao] = None
        return True

    def quantidade_ocupada(self):
        return sum(
            1 for pedido in self.pedidos
            if pedido is not None
        )

    def quantidade_livre(self):
        return self.capacidade - self.quantidade_ocupada()

    def esta_cheia(self):
        return self.quantidade_livre() == 0

    def esta_vazia(self):
        return self.quantidade_ocupada() == 0
