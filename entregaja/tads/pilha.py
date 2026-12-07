
class Pilha:
    """
    Armazena operações recentes realizadas no sistema EntregaJá.

    Segue o princípio LIFO:
    o último elemento inserido é o primeiro a sair.
    """

    def __init__(self):
        self.dados = []

    def esta_vazia(self):
        return len(self.dados) == 0

    def empilhar(self, operacao):
        self.dados.append(operacao)

    def desempilhar(self):
        if self.esta_vazia():
            return None

        return self.dados.pop()

    def consultar_topo(self):
        if self.esta_vazia():
            return None

        return self.dados[-1]

    def quantidade(self):
        return len(self.dados)

    def limpar(self):
        self.dados.clear()
