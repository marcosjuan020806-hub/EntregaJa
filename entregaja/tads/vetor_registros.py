
class VetorRegistros:
    """
    Armazena registros do EntregaJá em um vetor
    de capacidade fixa.
    """

    def __init__(self, capacidade):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")

        self.capacidade = capacidade
        self.dados = [None] * capacidade
        self.tamanho = 0

    @staticmethod
    def obter_identificador(registro):
        if hasattr(registro, "id"):
            return registro.id

        raise AttributeError(
            "O registro precisa possuir um atributo 'id'."
        )

    def inserir(self, registro):
        if self.tamanho >= self.capacidade:
            raise OverflowError("Vetor cheio.")

        identificador = self.obter_identificador(registro)

        if self.buscar_por_id(identificador) is not None:
            raise ValueError("Já existe um registro com esse ID.")

        self.dados[self.tamanho] = registro
        self.tamanho += 1

    def listar(self):
        return [
            self.dados[i]
            for i in range(self.tamanho)
        ]

    def buscar_por_id(self, identificador):
        for i in range(self.tamanho):
            registro = self.dados[i]

            if self.obter_identificador(registro) == identificador:
                return registro

        return None

    def alterar(self, identificador, novo_registro):
        if self.obter_identificador(novo_registro) != identificador:
            raise ValueError("O ID do registro não pode ser alterado.")

        for i in range(self.tamanho):
            if self.obter_identificador(self.dados[i]) == identificador:
                self.dados[i] = novo_registro
                return True

        return False

    def excluir(self, identificador):
        for i in range(self.tamanho):
            if self.obter_identificador(self.dados[i]) == identificador:

                for j in range(i, self.tamanho - 1):
                    self.dados[j] = self.dados[j + 1]

                self.dados[self.tamanho - 1] = None
                self.tamanho -= 1

                return True

        return False
