class VetorRegistros:
    """
    TAD Vetor de Registros (capacidade fixa).

    Armazena registros que possuem atributo 'id', em posições contíguas
    a partir do índice 0. Não utiliza list.append / pop / insert.

    Invariantes:
        - 0 <= tamanho <= capacidade
        - posições [0 .. tamanho-1] contêm registros válidos
        - posições [tamanho .. capacidade-1] são None
    """

    def __init__(self, capacidade: int):
        """
        Cria um vetor vazio com a capacidade informada.

        Pré-condição:
            capacidade > 0
        Pós-condição:
            tamanho == 0 e capacidade == valor informado
        """
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")
        self.capacidade = capacidade
        self.dados = [None] * capacidade
        self.tamanho = 0

    def esta_vazio(self):
        """
        Indica se o vetor não contém registros.

        Pós-condição:
            retorna True se e somente se tamanho == 0
        """
        return self.tamanho == 0

    def esta_cheio(self):
        """
        Indica se o vetor atingiu a capacidade máxima.

        Pós-condição:
            retorna True se e somente se tamanho == capacidade
        """
        return self.tamanho >= self.capacidade

    def _id_de(self, registro):
        if hasattr(registro, "id"):
            return registro.id
        raise AttributeError("O registro precisa ter atributo 'id'.")

    def inserir(self, registro):
        """
        Insere um novo registro no final da parte ocupada.

        Pré-condições:
            - o vetor não está cheio
            - o registro possui atributo 'id'
            - não existe outro registro com o mesmo id
        Pós-condição:
            o registro passa a ocupar a posição tamanho-1
            e tamanho é incrementado em 1
        """
        if self.esta_cheio():
            raise OverflowError("Vetor cheio.")
        identificador = self._id_de(registro)
        if self.buscar_por_id(identificador) is not None:
            raise ValueError("Já existe registro com esse ID.")
        self.dados[self.tamanho] = registro
        self.tamanho += 1

    def listar(self):
        """
        Retorna uma lista com os registros válidos na ordem de inserção.

        Pós-condição:
            a lista retornada contém exatamente os registros
            das posições [0 .. tamanho-1]
        """
        return [self.dados[i] for i in range(self.tamanho)]

    def buscar_por_id(self, identificador):
        """
        Busca linear pelo identificador.

        Pós-condição:
            retorna o registro correspondente ou None se não existir
        """
        for i in range(self.tamanho):
            if self._id_de(self.dados[i]) == identificador:
                return self.dados[i]
        return None

    def indice_de(self, identificador):
        """
        Retorna o índice do registro com o id informado.

        Pós-condição:
            retorna o índice (0 .. tamanho-1) ou -1 se não existir
        """
        for i in range(self.tamanho):
            if self._id_de(self.dados[i]) == identificador:
                return i
        return -1

    def obter(self, indice: int):
        """
        Obtém o registro na posição indicada.

        Pré-condição:
            0 <= indice < tamanho
        Pós-condição:
            retorna o registro da posição indice
        """
        if not (0 <= indice < self.tamanho):
            raise IndexError("Índice inválido.")
        return self.dados[indice]

    def alterar(self, identificador, novo_registro):
        """
        Substitui o registro que possui o id informado.

        Pré-condições:
            - existe registro com o id
            - o novo_registro possui o mesmo id
        Pós-condição:
            a posição do registro antigo passa a conter novo_registro
            retorna True se a alteração ocorreu, False caso contrário
        """
        if self._id_de(novo_registro) != identificador:
            raise ValueError("O ID do registro não pode ser alterado.")
        idx = self.indice_de(identificador)
        if idx < 0:
            return False
        self.dados[idx] = novo_registro
        return True

    def excluir(self, identificador):
        """
        Remove o registro com o id informado, fechando o buraco.

        Pré-condição:
            existe registro com o id
        Pós-condição:
            o registro é removido, os posteriores são deslocados
            uma posição à esquerda e tamanho é decrementado
            retorna True se a exclusão ocorreu, False caso contrário
        """
        idx = self.indice_de(identificador)
        if idx < 0:
            return False
        for j in range(idx, self.tamanho - 1):
            self.dados[j] = self.dados[j + 1]
        self.dados[self.tamanho - 1] = None
        self.tamanho -= 1
        return True

    def iterar(self):
        """
        Gera os registros válidos na ordem de inserção.

        Pós-condição:
            produz exatamente os elementos das posições [0 .. tamanho-1]
        """
        for i in range(self.tamanho):
            yield self.dados[i]
