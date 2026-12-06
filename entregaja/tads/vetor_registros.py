class VetorRegistros:

    def __init__(self, capacidade):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")

        self.capacidade = capacidade
        self.dados = [None] * capacidade
        self.tamanho = 0

    def inserir(self, registro):
        if self.tamanho >= self.capacidade:
            raise OverflowError("Vetor cheio.")

        self.dados[self.tamanho] = registro
        self.tamanho += 1

    def listar(self):
        resultado = []

        for i in range(self.tamanho):
            resultado.append(self.dados[i])

        return resultado

    def buscar_por_id(self, identificador):
        for i in range(self.tamanho):
            if self.dados[i].id == identificador:
                return self.dados[i]

        return None

    def alterar(self, identificador, novo_registro):
        for i in range(self.tamanho):
            if self.dados[i].id == identificador:
                self.dados[i] = novo_registro
                return True

        return False

    def excluir(self, identificador):
        for i in range(self.tamanho):
            if self.dados[i].id == identificador:

                for j in range(i, self.tamanho - 1):
                    self.dados[j] = self.dados[j + 1]

                self.dados[self.tamanho - 1] = None
                self.tamanho -= 1

                return True

        return Falseentregaja/tads/vetor_registros.py
