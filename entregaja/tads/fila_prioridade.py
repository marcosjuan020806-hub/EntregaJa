
class FilaPrioridade:
    """
    Organiza pedidos por nível de prioridade.

    Dentro de cada nível, respeita a ordem de chegada.
    """

    PRIORIDADES = ("alta", "normal", "baixa")

    def __init__(self):
        self.filas = {
            prioridade: []
            for prioridade in self.PRIORIDADES
        }

    def esta_vazia(self):
        return all(
            len(fila) == 0
            for fila in self.filas.values()
        )

    def inserir(self, pedido, prioridade="normal"):
        prioridade = prioridade.lower()

        if prioridade not in self.PRIORIDADES:
            raise ValueError("Prioridade inválida.")

        if pedido is None:
            raise ValueError("É necessário informar um pedido.")

        self.filas[prioridade].append(pedido)

    def remover_proximo(self):
        for prioridade in self.PRIORIDADES:
            if self.filas[prioridade]:
                return self.filas[prioridade].pop(0)

        return None

    def consultar_proximo(self):
        for prioridade in self.PRIORIDADES:
            if self.filas[prioridade]:
                return self.filas[prioridade][0]

        return None

    def listar(self):
        resultado = []

        for prioridade in self.PRIORIDADES:
            resultado.extend(self.filas[prioridade])

        return resultado

    def quantidade(self):
        return sum(
            len(fila)
            for fila in self.filas.values()
        )

    def limpar(self):
        for fila in self.filas.values():
            fila.clear()
