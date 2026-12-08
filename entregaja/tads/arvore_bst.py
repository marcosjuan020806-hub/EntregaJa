
class NoBST:
    """Nó de uma árvore binária de busca."""

    def __init__(self, chave, dado):
        self.chave = chave
        self.dado = dado
        self.esquerda = None
        self.direita = None


class NoAuxiliar:
    """Nó usado pelas estruturas auxiliares encadeadas."""

    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class PilhaAuxiliar:
    """Pilha encadeada interna para percorrer a árvore."""

    def __init__(self):
        self.topo_no = None

    def esta_vazia(self):
        return self.topo_no is None

    def empilhar(self, dado):
        novo = NoAuxiliar(dado)
        novo.proximo = self.topo_no
        self.topo_no = novo

    def desempilhar(self):
        if self.esta_vazia():
            return None

        removido = self.topo_no
        self.topo_no = removido.proximo
        return removido.dado


class FilaAuxiliar:
    """Fila encadeada interna para percorrer a árvore."""

    def __init__(self):
        self.inicio = None
        self.fim = None

    def esta_vazia(self):
        return self.inicio is None

    def enfileirar(self, dado):
        novo = NoAuxiliar(dado)

        if self.esta_vazia():
            self.inicio = novo
        else:
            self.fim.proximo = novo

        self.fim = novo

    def desenfileirar(self):
        if self.esta_vazia():
            return None

        removido = self.inicio
        self.inicio = removido.proximo

        if self.inicio is None:
            self.fim = None

        return removido.dado


class NoResultadoBST:
    """Nó da sequência encadeada devolvida pelos percursos."""

    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class ResultadoBST:
    """
    Sequência encadeada de resultados.

    Permite percorrer os dados sem utilizar listas nativas.
    A comparação com listas preserva a compatibilidade dos testes.
    """

    def __init__(self):
        self.inicio = None
        self.fim = None
        self._tamanho = 0

    def adicionar(self, dado):
        novo = NoResultadoBST(dado)

        if self.inicio is None:
            self.inicio = novo
        else:
            self.fim.proximo = novo

        self.fim = novo
        self._tamanho += 1

    def __iter__(self):
        atual = self.inicio

        while atual is not None:
            yield atual.dado
            atual = atual.proximo

    def __len__(self):
        return self._tamanho

    def __getitem__(self, indice):
        if not isinstance(indice, int):
            raise TypeError("O índice deve ser inteiro.")

        if indice < 0:
            indice += self._tamanho

        if indice < 0 or indice >= self._tamanho:
            raise IndexError("Índice fora dos limites.")

        atual = self.inicio
        posicao = 0

        while posicao < indice:
            atual = atual.proximo
            posicao += 1

        return atual.dado

    def __eq__(self, outro):
        try:
            iterador = iter(outro)
        except TypeError:
            return False

        atual = self.inicio

        for dado in iterador:
            if atual is None or atual.dado != dado:
                return False
            atual = atual.proximo

        return atual is None

    def __repr__(self):
        return "ResultadoBST(" + repr(tuple(self)) + ")"


class ArvoreBST:
    """
    Árvore Binária de Busca (BST).

    Interface:
        inserir(dado, chave=None)
        buscar(chave)
        remover(chave)
        em_ordem()
        pre_ordem()
        pos_ordem()
        altura()
        esta_vazia()
        quantidade()

    Pré-condições:
        - O dado inserido não pode ser None.
        - As chaves devem permitir comparação entre si.
        - A chave utilizada na busca ou remoção deve ser compatível
          com as chaves armazenadas.

    Pós-condições:
        - A inserção mantém as chaves menores à esquerda e maiores
          à direita.
        - Chaves duplicadas não são inseridas.
        - A remoção preserva as propriedades da BST.
        - Os percursos devolvem os dados na ordem correspondente.
        - A altura de uma árvore vazia é -1.

    Complexidade:
        - Busca, inserção e remoção: O(h), sendo h a altura.
        - Percursos e altura: O(n).
        - Espaço auxiliar dos percursos: O(h).
        - No pior caso, uma BST desbalanceada pode ter h = n - 1.
    """

    def __init__(self, chave_de=None):
        self.raiz = None
        self._tamanho = 0
        self._chave_de = chave_de

    def esta_vazia(self):
        return self.raiz is None

    def quantidade(self):
        return self._tamanho

    def _obter_chave(self, dado, chave=None):
        if chave is not None:
            return chave

        if self._chave_de is not None:
            return self._chave_de(dado)

        return dado

    def inserir(self, dado, chave=None):
        """Insere um dado e retorna False se a chave já existir."""

        if dado is None:
            raise ValueError("Dado não pode ser None.")

        nova_chave = self._obter_chave(dado, chave)

        if nova_chave is None:
            raise ValueError("A chave não pode ser None.")

        novo = NoBST(nova_chave, dado)

        if self.raiz is None:
            self.raiz = novo
            self._tamanho += 1
            return True

        atual = self.raiz
        anterior = None

        while atual is not None:
            anterior = atual

            if nova_chave == atual.chave:
                return False

            if nova_chave < atual.chave:
                atual = atual.esquerda
            else:
                atual = atual.direita

        if nova_chave < anterior.chave:
            anterior.esquerda = novo
        else:
            anterior.direita = novo

        self._tamanho += 1
        return True

    def buscar(self, chave):
        """Retorna o dado associado à chave ou None se não existir."""

        atual = self.raiz

        while atual is not None:
            if chave == atual.chave:
                return atual.dado

            if chave < atual.chave:
                atual = atual.esquerda
            else:
                atual = atual.direita

        return None

    def remover(self, chave):
        """
        Remove a chave informada.

        Retorna True se removeu e False se a chave não existe.
        """

        atual = self.raiz
        pai = None

        while atual is not None and atual.chave != chave:
            pai = atual

            if chave < atual.chave:
                atual = atual.esquerda
            else:
                atual = atual.direita

        if atual is None:
            return False

        # Caso 1 e 2: nó com zero ou um filho.
        if atual.esquerda is None:
            substituto = atual.direita
        elif atual.direita is None:
            substituto = atual.esquerda
        else:
            # Caso 3: nó com dois filhos.
            # Localiza o menor nó da subárvore direita.
            pai_sucessor = atual
            sucessor = atual.direita

            while sucessor.esquerda is not None:
                pai_sucessor = sucessor
                sucessor = sucessor.esquerda

            atual.chave = sucessor.chave
            atual.dado = sucessor.dado

            if pai_sucessor == atual:
                pai_sucessor.direita = sucessor.direita
            else:
                pai_sucessor.esquerda = sucessor.direita

            self._tamanho -= 1
            return True

        # Atualiza a ligação do pai ou a raiz.
        if pai is None:
            self.raiz = substituto
        elif pai.esquerda == atual:
            pai.esquerda = substituto
        else:
            pai.direita = substituto

        self._tamanho -= 1
        return True

    def em_ordem(self):
        """Percorre esquerda, raiz e direita."""

        resultado = ResultadoBST()
        pilha = PilhaAuxiliar()
        atual = self.raiz

        while atual is not None or not pilha.esta_vazia():
            while atual is not None:
                pilha.empilhar(atual)
                atual = atual.esquerda

            atual = pilha.desempilhar()
            resultado.adicionar(atual.dado)
            atual = atual.direita

        return resultado

    def pre_ordem(self):
        """Percorre raiz, esquerda e direita."""

        resultado = ResultadoBST()

        if self.raiz is None:
            return resultado

        pilha = PilhaAuxiliar()
        pilha.empilhar(self.raiz)

        while not pilha.esta_vazia():
            atual = pilha.desempilhar()
            resultado.adicionar(atual.dado)

            if atual.direita is not None:
                pilha.empilhar(atual.direita)

            if atual.esquerda is not None:
                pilha.empilhar(atual.esquerda)

        return resultado

    def pos_ordem(self):
        """Percorre esquerda, direita e raiz."""

        resultado = ResultadoBST()
        pilha = PilhaAuxiliar()
        atual = self.raiz
        ultimo_visitado = None

        while atual is not None or not pilha.esta_vazia():
            if atual is not None:
                pilha.empilhar(atual)
                atual = atual.esquerda
            else:
                candidato = pilha.topo_no.dado

                if (
                    candidato.direita is not None
                    and ultimo_visitado != candidato.direita
                ):
                    atual = candidato.direita
                else:
                    resultado.adicionar(candidato.dado)
                    ultimo_visitado = pilha.desempilhar()

        return resultado

    def altura(self):
        """
        Calcula a altura em arestas.

        Árvore vazia: -1.
        Árvore com apenas a raiz: 0.
        """

        if self.raiz is None:
            return -1

        fila = FilaAuxiliar()
        fila.enfileirar((self.raiz, 0))
        maior_altura = 0

        while not fila.esta_vazia():
            no, nivel = fila.desenfileirar()

            if nivel > maior_altura:
                maior_altura = nivel

            if no.esquerda is not None:
                fila.enfileirar((no.esquerda, nivel + 1))

            if no.direita is not None:
                fila.enfileirar((no.direita, nivel + 1))

        return maior_altura
