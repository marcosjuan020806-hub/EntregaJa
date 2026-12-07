
class VetorRegistros:
    """
    Armazena registros de pacientes em um vetor de capacidade fixa.
    """

    def __init__(self, capacidade):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")

        self.capacidade = capacidade
        self.dados = [None] * capacidade
        self.tamanho = 0

    @staticmethod
    def obter_identificador(registro):
        """
        Retorna o prontuário do paciente.
        Também aceita o atributo id dos modelos antigos.
        """

        if hasattr(registro, "prontuario"):
            return registro.prontuario

        if hasattr(registro, "id"):
            return registro.id

        raise AttributeError(
            "O registro precisa ter um atributo 'prontuario' ou 'id'."
        )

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
            registro = self.dados[i]

            if self.obter_identificador(registro) == identificador:
                return registro

        return None

    def buscar_por_prontuario(self, prontuario):
        return self.buscar_por_id(prontuario)

    def alterar(self, identificador, novo_registro):
        for i in range(self.tamanho):
            registro = self.dados[i]

            if self.obter_identificador(registro) == identificador:
                self.dados[i] = novo_registro
                return True

        return False

    def excluir(self, identificador):
        for i in range(self.tamanho):
            registro = self.dados[i]

            if self.obter_identificador(registro) == identificador:

                for j in range(i, self.tamanho - 1):
                    self.dados[j] = self.dados[j + 1]

                self.dados[self.tamanho - 1] = None
                self.tamanho -= 1

                return True

        return False
