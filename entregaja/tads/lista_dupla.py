
class ResultadoLista:
    
    def __init__(self, dados=()):
        self._dados = tuple(dados)

    def __iter__(self):
        return iter(self._dados)

    def __len__(self):
        return len(self._dados)

    def __getitem__(self, indice):
        return self._dados[indice]

    def __eq__(self, outro):
        try:
            return self._dados == tuple(outro)
        except TypeError:
            return False

    def __repr__(self):
        return repr(self._dados)


class NoDuplo:
    """Nó com referências para o próximo e o anterior."""

    def __init__(self, dado):
        self.dado = dado
        self.proximo = None
        self.anterior = None


class ListaDupla:
    """
    Lista duplamente encadeada.

    Permite percorrer os elementos nos dois sentidos.
    O início aponta para o primeiro nó e o fim para o último.
    """

    def __init__(self):
        self.inicio = None
        self.fim = None
        self._tamanho = 0

    def esta_vazia(self):
        """Retorna True quando não existem elementos."""
        return self.inicio is None

    def quantidade(self):
        """Retorna a quantidade de elementos armazenados."""
        return self._tamanho

    def inserir_inicio(self, dado):
        """Insere um elemento no início da lista."""
        novo = NoDuplo(dado)

        if self.esta_vazia():
            self.inicio = novo
            self.fim = novo
        else:
            novo.proximo = self.inicio
            self.inicio.anterior = novo
            self.inicio = novo

        self._tamanho += 1

    def inserir_fim(self, dado):
        """Insere um elemento no final da lista."""
        novo = NoDuplo(dado)

        if self.esta_vazia():
            self.inicio = novo
            self.fim = novo
        else:
            novo.anterior = self.fim
            self.fim.proximo = novo
            self.fim = novo

        self._tamanho += 1

    def inserir_meio(self, posicao, dado):
        """
        Insere um elemento na posição indicada.

        Pré-condição: 0 <= posicao <= quantidade.
        Pós-condição: a lista ganha um elemento.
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

        atual = self.inicio

        for _ in range(posicao):
            atual = atual.proximo

        novo = NoDuplo(dado)
        anterior = atual.anterior

        novo.anterior = anterior
        novo.proximo = atual
        anterior.proximo = novo
        atual.anterior = novo

        self._tamanho += 1

    def remover(self, dado):
        """
        Remove a primeira ocorrência do elemento.

        Retorna True se removeu ou False se não encontrou.
        """
        atual = self.inicio

        while atual is not None:
            if atual.dado == dado:
                if atual.anterior is None:
                    self.inicio = atual.proximo
                else:
                    atual.anterior.proximo = atual.proximo

                if atual.proximo is None:
                    self.fim = atual.anterior
                else:
                    atual.proximo.anterior = atual.anterior

                self._tamanho -= 1
                return True

            atual = atual.proximo

        return False

    def buscar(self, dado):
        """Retorna o elemento encontrado ou None."""
        atual = self.inicio

        while atual is not None:
            if atual.dado == dado:
                return atual.dado

            atual = atual.proximo

        return None

    def listar(self):
        """Retorna os elementos do início ao fim."""
        resultado = ()
        atual = self.inicio

        while atual is not None:
            resultado += (atual.dado,)
            atual = atual.proximo

        return ResultadoLista(resultado)

    def listar_reverso(self):
        """Retorna os elementos do fim ao início."""
        resultado = ()
        atual = self.fim

        while atual is not None:
            resultado += (atual.dado,)
            atual = atual.anterior

        return ResultadoLista(resultado)

    def limpar(self):
        """Remove todos os elementos da lista."""
        self.inicio = None
        self.fim = None
        self._tamanho = 0
