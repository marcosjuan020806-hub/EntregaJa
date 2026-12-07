
class Pilha:
    """
    Implementa uma pilha para armazenar operações recentes.

    No sistema de triagem, será utilizada para permitir
    desfazer o último agendamento registrado.
    """

    def __init__(self):
        self.dados = []

    def esta_vazia(self):
        return len(self.dados) == 0

    def empilhar(self, elemento):
        self.dados.append(elemento)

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
