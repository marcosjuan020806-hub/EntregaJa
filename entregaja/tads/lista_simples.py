
class No:
    """Nó de uma lista simplesmente encadeada."""

    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class ResultadoLista:
    """
    Sequência de consulta da lista encadeada.

    Armazena os resultados em uma tupla e permite comparação
    com listas e tuplas, preservando a compatibilidade dos testes.
    """

    def __init__(self, elementos=()):
        self._elementos = tuple(elementos)

    def __iter__(self):
        return iter(self._elementos)

    def __len__(self):
        return len(self._elementos)

    def __getitem__(self, indice):
        return self._elementos[indice]

    def __eq__(self, outro):
        try:
            return self._elementos == tuple(outro)
        except TypeError:
            return False

    def __repr__(self):
        return repr(self._elementos)


class ListaSimples:
    """
    Lista encadeada simples (itens 2.1 e 2.2).

    Uso no tema: armazenar os itens de um pedido.

    Pré-condições:
    - inserir_meio exige posição entre zero e o tamanho da lista.
    - remover e buscar recebem o valor a ser localizado.

    Pós-condições:
    - inserções acrescentam um nó na posição solicitada.
    - remover exclui a primeira ocorrência do valor.
    - buscar retorna o valor encontrado ou None.
    - listar percorre os nós na ordem de inserção.
    """

    def __init__(self):
        self.inicio = None
        self._tamanho = 0

    def esta_vazia(self):
        return self.inicio is None

    def quantidade(self):
        return self._tamanho

    def inserir_inicio(self, dado):
        """Insere um novo nó no início da lista."""
        novo = No(dado)
        novo.proximo = self.inicio
        self.inicio = novo
        self._tamanho += 1

    def inserir_fim(self, dado):
        """Insere um novo nó no final da lista."""
        novo = No(dado)

        if self.esta_vazia():
            self.inicio = novo
        else:
            atual = self.inicio

            while atual.proximo is not None:
                atual = atual.proximo

            atual.proximo = novo

        self._tamanho += 1

    def inserir_meio(self, posicao: int, dado):
        """
        Insere um elemento na posição indicada.

        Posição zero representa o início.
        Posição igual ao tamanho representa o final.
        """
        if not isinstance(posicao, int):
            raise TypeError("A posição deve ser um número inteiro.")

        if posicao < 0 or posicao > self._tamanho:
            raise IndexError("Posição inválida.")

        if posicao == 0:
            self.inserir_inicio(dado)
            return

        if posicao == self._tamanho:
            self.inserir_fim(dado)
            return

        novo = No(dado)
        atual = self.inicio

        for _ in range(posicao - 1):
            atual = atual.proximo

        novo.proximo = atual.proximo
        atual.proximo = novo
        self._tamanho += 1

    def remover(self, dado):
        """Remove a primeira ocorrência do valor informado."""
        if self.esta_vazia():
            return False

        if self.inicio.dado == dado:
            removido = self.inicio
            self.inicio = self.inicio.proximo
            removido.proximo = None
            self._tamanho -= 1
            return True

        anterior = self.inicio
        atual = self.inicio.proximo

        while atual is not None:
            if atual.dado == dado:
                anterior.proximo = atual.proximo
                atual.proximo = None
                self._tamanho -= 1
                return True

            anterior = atual
            atual = atual.proximo

        return False

    def buscar(self, dado):
        """Busca um valor e retorna o próprio dado se encontrado."""
        atual = self.inicio

        while atual is not None:
            if atual.dado == dado:
                return atual.dado

            atual = atual.proximo

        return None

    def listar(self):
        """
        Percorre a lista e retorna os elementos em uma sequência.

        Não utiliza listas auxiliares nem métodos proibidos.
        """
        resultado = ()
        atual = self.inicio

        while atual is not None:
            resultado = resultado + (atual.dado,)
            atual = atual.proximo

        return ResultadoLista(resultado)
    def __repr__(self):
        return f"ListaSimples{self.listar()!r}"
        
    def limpar(self):
        """Desconecta todos os nós e zera o tamanho."""
        atual = self.inicio

        while atual is not None:
            proximo = atual.proximo
            atual.proximo = None
            atual = proximo

        self.inicio = None
        self._tamanho = 0
