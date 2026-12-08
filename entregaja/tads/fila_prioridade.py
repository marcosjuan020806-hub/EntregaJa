
class NoFila:
    """Nó de uma fila encadeada."""

    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class Fila:
    """
    Fila encadeada com comportamento FIFO.

    Pré-condições:
    - Enfileirar recebe um elemento válido.
    - Desenfileirar e frente podem ser chamados com a fila vazia.

    Pós-condições:
    - Enfileirar adiciona o elemento ao fim.
    - Desenfileirar remove e retorna o elemento do início.
    - Se estiver vazia, desenfileirar e frente retornam None.
    """

    def __init__(self):
        self._inicio = None
        self._fim = None
        self._tamanho = 0

    def esta_vazia(self):
        return self._inicio is None

    def enfileirar(self, dado):
        """Insere um elemento no fim da fila."""
        novo = NoFila(dado)

        if self.esta_vazia():
            self._inicio = novo
            self._fim = novo
        else:
            self._fim.proximo = novo
            self._fim = novo

        self._tamanho += 1

    def desenfileirar(self):
        """Remove e retorna o primeiro elemento da fila."""
        if self.esta_vazia():
            return None

        dado = self._inicio.dado
        self._inicio = self._inicio.proximo

        if self._inicio is None:
            self._fim = None

        self._tamanho -= 1
        return dado

    def frente(self):
        """Consulta o primeiro elemento sem removê-lo."""
        if self.esta_vazia():
            return None

        return self._inicio.dado

    def listar(self):
        """Retorna os elementos na ordem da fila, em uma tupla."""
        resultado = ()
        atual = self._inicio

        while atual is not None:
            resultado = resultado + (atual.dado,)
            atual = atual.proximo

        return resultado

    def quantidade(self):
        return self._tamanho

    def limpar(self):
        """Remove todos os elementos da fila."""
        self._inicio = None
        self._fim = None
        self._tamanho = 0


class FilaPrioridade:
    """
    Gerencia três filas encadeadas independentes.

    A ordem de atendimento é:
    1. alta
    2. normal
    3. baixa

    Elementos de mesma prioridade são atendidos em FIFO.

    Pré-condições:
    - A prioridade deve ser 'alta', 'normal' ou 'baixa'.
    - O pedido não pode ser None.

    Pós-condições:
    - Inserir coloca o pedido no fim da fila correspondente.
    - Remover_proximo retira o primeiro pedido da maior prioridade
      que ainda possuir elementos.
    """

    PRIORIDADES = ("alta", "normal", "baixa")

    def __init__(self):
        self._alta = Fila()
        self._normal = Fila()
        self._baixa = Fila()

    def esta_vazia(self):
        return (
            self._alta.esta_vazia()
            and self._normal.esta_vazia()
            and self._baixa.esta_vazia()
        )

    def _obter_fila(self, prioridade):
        """Seleciona uma fila sem utilizar dicionário."""
        if prioridade == "alta":
            return self._alta
        elif prioridade == "normal":
            return self._normal
        elif prioridade == "baixa":
            return self._baixa

        raise ValueError("Prioridade inválida.")

    def inserir(self, pedido, prioridade="normal"):
        """Insere um pedido na fila da prioridade informada."""
        if pedido is None:
            raise ValueError("Pedido não pode ser None.")

        if not isinstance(prioridade, str):
            raise ValueError("Prioridade deve ser um texto.")

        prioridade = prioridade.lower()
        fila = self._obter_fila(prioridade)
        fila.enfileirar(pedido)

    def remover_proximo(self):
        """Remove o próximo pedido respeitando a prioridade."""
        if not self._alta.esta_vazia():
            return self._alta.desenfileirar()

        if not self._normal.esta_vazia():
            return self._normal.desenfileirar()

        if not self._baixa.esta_vazia():
            return self._baixa.desenfileirar()

        return None

    def consultar_proximo(self):
        """Consulta o próximo pedido sem removê-lo."""
        if not self._alta.esta_vazia():
            return self._alta.frente()

        if not self._normal.esta_vazia():
            return self._normal.frente()

        if not self._baixa.esta_vazia():
            return self._baixa.frente()

        return None

    def listar(self):
        """
        Retorna todos os pedidos em uma tupla:
        primeiro alta, depois normal e por último baixa.
        """
        resultado = ()
        resultado = resultado + self._alta.listar()
        resultado = resultado + self._normal.listar()
        resultado = resultado + self._baixa.listar()

        return resultado

    def quantidade(self):
        """Retorna a quantidade total de pedidos nas três filas."""
        return (
            self._alta.quantidade()
            + self._normal.quantidade()
            + self._baixa.quantidade()
        )

    def limpar(self):
        """Esvazia as três filas."""
        self._alta.limpar()
        self._normal.limpar()
        self._baixa.limpar()
