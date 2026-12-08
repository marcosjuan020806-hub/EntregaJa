
class NoConjunto:
    """Nó da lista encadeada utilizada pelo Conjunto."""

    def __init__(self, dado, proximo=None):
        self.dado = dado
        self.proximo = proximo


class Conjunto:
    """
    TAD Conjunto implementado com lista simplesmente encadeada.

    Não utiliza set, dict ou listas dinâmicas para armazenar elementos.

    Pré-condições:
        - Elementos podem ser comparados utilizando ==.
        - O conjunto recebido nas operações deve ser outro Conjunto.

    Pós-condições:
        - Não existem elementos duplicados.
        - Remover exclui somente a ocorrência encontrada.
        - União, interseção e diferença retornam novos conjuntos.

    Complexidade:
        - pertence: O(n).
        - inserir: O(n).
        - remover: O(n).
        - união: O(n²) no pior caso.
        - interseção: O(n*m) no pior caso.
        - diferença: O(n*m) no pior caso.
    """

    def __init__(self, elementos=None):
        self._inicio = None
        self._tamanho = 0

        if elementos is not None:
            for elemento in elementos:
                self.inserir(elemento)

    def quantidade(self):
        return self._tamanho

    def esta_vazio(self):
        return self._tamanho == 0

    def pertence(self, elemento):
        """Verifica se um elemento existe no conjunto."""
        atual = self._inicio

        while atual is not None:
            if atual.dado == elemento:
                return True

            atual = atual.proximo

        return False

    def inserir(self, elemento):
        """
        Insere elemento se ainda não existir.

        Retorna True quando insere e False quando já existe.
        """
        if self.pertence(elemento):
            return False

        novo = NoConjunto(elemento)

        if self._inicio is None:
            self._inicio = novo
        else:
            atual = self._inicio

            while atual.proximo is not None:
                atual = atual.proximo

            atual.proximo = novo

        self._tamanho += 1
        return True

    def remover(self, elemento):
        """
        Remove um elemento do conjunto.

        Retorna True se removeu e False se não encontrou.
        """
        atual = self._inicio
        anterior = None

        while atual is not None:

            if atual.dado == elemento:

                if anterior is None:
                    self._inicio = atual.proximo
                else:
                    anterior.proximo = atual.proximo

                self._tamanho -= 1
                return True

            anterior = atual
            atual = atual.proximo

        return False

    def uniao(self, outro):
        """
        Retorna um novo conjunto com os elementos dos dois conjuntos.
        """
        if not isinstance(outro, Conjunto):
            raise TypeError("A operação exige outro Conjunto.")

        resultado = Conjunto()

        atual = self._inicio
        while atual is not None:
            resultado.inserir(atual.dado)
            atual = atual.proximo

        atual = outro._inicio
        while atual is not None:
            resultado.inserir(atual.dado)
            atual = atual.proximo

        return resultado

    def intersecao(self, outro):
        """
        Retorna elementos presentes nos dois conjuntos.
        """
        if not isinstance(outro, Conjunto):
            raise TypeError("A operação exige outro Conjunto.")

        resultado = Conjunto()
        atual = self._inicio

        while atual is not None:

            if outro.pertence(atual.dado):
                resultado.inserir(atual.dado)

            atual = atual.proximo

        return resultado

    def diferenca(self, outro):
        """
        Retorna elementos presentes neste conjunto,
        mas ausentes no outro.
        """
        if not isinstance(outro, Conjunto):
            raise TypeError("A operação exige outro Conjunto.")

        resultado = Conjunto()
        atual = self._inicio

        while atual is not None:

            if not outro.pertence(atual.dado):
                resultado.inserir(atual.dado)

            atual = atual.proximo

        return resultado

    def listar(self):
        """Retorna os elementos em uma tupla."""
        resultado = ()
        atual = self._inicio

        while atual is not None:
            resultado += (atual.dado,)
            atual = atual.proximo

        return resultado

    def __repr__(self):
        return f"Conjunto({self.listar()!r})"
