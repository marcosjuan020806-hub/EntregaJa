class VetorRegistros:
    
    def __init__(self, capacidade: int):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")
        self.capacidade = capacidade
        self.dados = [None] * capacidade
        self.tamanho = 0

    def esta_vazio(self):
        return self.tamanho == 0

    def esta_cheio(self):
        return self.tamanho >= self.capacidade

    def _id_de(self, registro):
        if hasattr(registro, "id"):
            return registro.id
        raise AttributeError("O registro precisa ter atributo 'id'.")

    def inserir(self, registro):
        if self.esta_cheio():
            raise OverflowError("Vetor cheio.")
        identificador = self._id_de(registro)
        if self.buscar_por_id(identificador) is not None:
            raise ValueError("Já existe registro com esse ID.")
        self.dados[self.tamanho] = registro
        self.tamanho += 1

    def listar(self):
        return [self.dados[i] for i in range(self.tamanho)]

    def buscar_por_id(self, identificador):
        for i in range(self.tamanho):
            if self._id_de(self.dados[i]) == identificador:
                return self.dados[i]
        return None

    def indice_de(self, identificador):
        for i in range(self.tamanho):
            if self._id_de(self.dados[i]) == identificador:
                return i
        return -1

    def obter(self, indice: int):
        if not (0 <= indice < self.tamanho):
            raise IndexError("Índice inválido.")
        return self.dados[indice]

    def alterar(self, identificador, novo_registro):
        if self._id_de(novo_registro) != identificador:
            raise ValueError("O ID do registro não pode ser alterado.")
        idx = self.indice_de(identificador)
        if idx < 0:
            return False
        self.dados[idx] = novo_registro
        return True

    def excluir(self, identificador):
        idx = self.indice_de(identificador)
        if idx < 0:
            return False
        for j in range(idx, self.tamanho - 1):
            self.dados[j] = self.dados[j + 1]
        self.dados[self.tamanho - 1] = None
        self.tamanho -= 1
        return True

    def iterar(self):
        for i in range(self.tamanho):
            yield self.dados[i]
