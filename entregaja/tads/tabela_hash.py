
class NoHash:
    """Nó utilizado para encadear colisões na tabela hash."""

    def __init__(self, chave, valor, proximo=None):
        self.chave = chave
        self.valor = valor
        self.proximo = proximo


class TabelaHash:
    """
    Tabela hash com tratamento de colisões por encadeamento.

    O vetor de baldes possui capacidade fixa.
    Cada posição aponta para o primeiro nó de uma lista encadeada.

    Pré-condições:
        - capacidade deve ser maior que zero;
        - as chaves devem ser objetos hashable;
        - valores não podem ser None.

    Pós-condições:
        - inserir mantém uma única ocorrência por chave;
        - buscar retorna o valor associado ou None;
        - remover elimina a chave sem perder os demais nós.

    Complexidade:
        - busca e inserção: O(1) médio;
        - pior caso: O(n);
        - remoção: O(1) médio e O(n) no pior caso.
    """

    def __init__(self, capacidade=97):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")

        self.capacidade = capacidade

        # Vetor de capacidade fixa, permitido pelo enunciado.
        self._baldes = [None] * capacidade

        self._tamanho = 0

    def _indice(self, chave):
        """Calcula a posição da chave no vetor."""
        return hash(chave) % self.capacidade

    def quantidade(self):
        return self._tamanho

    def esta_vazia(self):
        return self._tamanho == 0

    def inserir(self, chave, valor):
        """
        Insere ou atualiza uma chave.

        Pré: valor não pode ser None.
        Pós: a chave aponta para o novo valor.
        """
        if valor is None:
            raise ValueError("Valor não pode ser None.")

        indice = self._indice(chave)
        atual = self._baldes[indice]

        # Verifica se a chave já existe.
        while atual is not None:
            if atual.chave == chave:
                atual.valor = valor
                return

            atual = atual.proximo

        # Cria um novo nó no início do encadeamento.
        novo = NoHash(
            chave,
            valor,
            self._baldes[indice]
        )

        self._baldes[indice] = novo
        self._tamanho += 1

    def buscar(self, chave):
        """
        Procura uma chave.

        Pós: retorna o valor associado ou None.
        """
        indice = self._indice(chave)
        atual = self._baldes[indice]

        while atual is not None:
            if atual.chave == chave:
                return atual.valor

            atual = atual.proximo

        return None

    def remover(self, chave):
        """
        Remove uma chave da tabela.

        Pós: retorna True se removeu; False se não encontrou.
        """
        indice = self._indice(chave)

        atual = self._baldes[indice]
        anterior = None

        while atual is not None:

            if atual.chave == chave:

                if anterior is None:
                    # Remove o primeiro nó do balde.
                    self._baldes[indice] = atual.proximo

                else:
                    # Liga o nó anterior ao próximo.
                    anterior.proximo = atual.proximo

                self._tamanho -= 1
                return True

            anterior = atual
            atual = atual.proximo

        return False

    def contem(self, chave):
        return self.buscar(chave) is not None

    def chaves(self):
        """Retorna as chaves em uma tupla."""
        resultado = ()

        for inicio in self._baldes:
            atual = inicio

            while atual is not None:
                resultado += (atual.chave,)
                atual = atual.proximo

        return resultado

    def valores(self):
        """Retorna os valores em uma tupla."""
        resultado = ()

        for inicio in self._baldes:
            atual = inicio

            while atual is not None:
                resultado += (atual.valor,)
                atual = atual.proximo

        return resultado

    def itens(self):
        """Retorna pares (chave, valor) em uma tupla."""
        resultado = ()

        for inicio in self._baldes:
            atual = inicio

            while atual is not None:
                resultado += ((atual.chave, atual.valor),)
                atual = atual.proximo

        return resultado

    def fator_carga(self):
        return self._tamanho / self.capacidade

    def limpar(self):
        """Esvazia a tabela mantendo sua capacidade."""
        self._baldes = [None] * self.capacidade
        self._tamanho = 0
