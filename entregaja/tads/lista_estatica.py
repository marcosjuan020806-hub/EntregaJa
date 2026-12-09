class ListaEstatica:
    """
    TAD Lista Estática de capacidade fixa.

    Representa um conjunto de slots (posições) de tamanho constante.
    Cada posição pode estar ocupada ou vazia (None).
    Não utiliza list.append / pop / insert.

    Uso típico no sistema: slots de entregadores.

    Invariantes:
        - 0 <= tamanho <= capacidade
        - tamanho corresponde à quantidade de posições não-None
    """

    def __init__(self, capacidade: int = 8):
        """
        Cria uma lista estática vazia.

        Pré-condição:
            capacidade > 0
        Pós-condição:
            todas as posições são None e tamanho == 0
        """
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")
        self.capacidade = capacidade
        self.dados = [None] * capacidade
        self.tamanho = 0

    def esta_vazia(self):
        """
        Indica se não há nenhum slot ocupado.

        Pós-condição:
            retorna True se e somente se tamanho == 0
        """
        return self.tamanho == 0

    def esta_cheia(self):
        """
        Indica se todos os slots estão ocupados.

        Pós-condição:
            retorna True se e somente se tamanho == capacidade
        """
        return self.tamanho >= self.capacidade

    def _validar_posicao(self, posicao: int):
        if not isinstance(posicao, int):
            raise TypeError("A posição deve ser inteiro.")
        if posicao < 0 or posicao >= self.capacidade:
            raise IndexError("Posição inexistente.")

    def inserir(self, item):
        """
        Insere o item no primeiro slot vazio encontrado.

        Pré-condições:
            - item não é None
            - a lista não está cheia
        Pós-condição:
            o item é colocado em uma posição livre
            tamanho é incrementado
            retorna o índice onde o item foi colocado
        """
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
        """
        Libera o slot da posição indicada.

        Pré-condição:
            0 <= posicao < capacidade
        Pós-condição:
            a posição passa a ser None (se estava ocupada)
            tamanho é decrementado apenas se a posição estava ocupada
            retorna True se removeu, False se já estava vazia
        """
        self._validar_posicao(posicao)
        if self.dados[posicao] is None:
            return False
        self.dados[posicao] = None
        self.tamanho -= 1
        return True

    def atualizar(self, posicao: int, item):
        """
        Substitui o conteúdo de um slot já ocupado.

        Pré-condições:
            - 0 <= posicao < capacidade
            - a posição está ocupada
            - item não é None
        Pós-condição:
            a posição passa a conter o novo item
        """
        self._validar_posicao(posicao)
        if self.dados[posicao] is None:
            raise ValueError("Posição vazia; use inserir.")
        if item is None:
            raise ValueError("Item não pode ser None.")
        self.dados[posicao] = item

    def consultar(self, posicao: int):
        """
        Consulta o conteúdo de uma posição.

        Pré-condição:
            0 <= posicao < capacidade
        Pós-condição:
            retorna o item da posição ou None se estiver vazia
        """
        self._validar_posicao(posicao)
        return self.dados[posicao]

    def listar(self):
        """
        Retorna todas as posições (incluindo as vazias).

        Pós-condição:
            a lista tem comprimento == capacidade
        """
        return [self.dados[i] for i in range(self.capacidade)]

    def listar_ocupados(self):
        """
        Retorna apenas os itens que estão ocupando slots.

        Pós-condição:
            a lista contém exatamente 'tamanho' elementos
        """
        return [x for x in self.dados if x is not None]

    def quantidade(self):
        """
        Retorna a quantidade de slots ocupados.

        Pós-condição:
            retorna o valor atual de tamanho
        """
        return self.tamanho
