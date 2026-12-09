class NoSequencia:
    """Nó usado para armazenar resultados sem lista dinâmica."""

    def __init__(self, dado, proximo=None):
        self.dado = dado
        self.proximo = proximo


class SequenciaGrafo:
    """Sequência encadeada para armazenar resultados do grafo."""

    def __init__(self):
        self._inicio = None
        self._fim = None
        self._tamanho = 0

    def adicionar(self, dado):
        novo = NoSequencia(dado)

        if self._inicio is None:
            self._inicio = novo
            self._fim = novo
        else:
            self._fim.proximo = novo
            self._fim = novo

        self._tamanho += 1

    def __len__(self):
        return self._tamanho

    def __iter__(self):
        atual = self._inicio

        while atual is not None:
            yield atual.dado
            atual = atual.proximo

    def __getitem__(self, indice):
        if indice < 0:
            indice += self._tamanho

        if indice < 0 or indice >= self._tamanho:
            raise IndexError("Índice fora dos limites.")

        atual = self._inicio
        posicao = 0

        while posicao < indice:
            atual = atual.proximo
            posicao += 1

        return atual.dado

    def __eq__(self, outro):
        try:
            if len(self) != len(outro):
                return False

            atual = self._inicio

            for elemento in outro:
                if atual.dado != elemento:
                    return False

                atual = atual.proximo

            return True

        except TypeError:
            return False

    def __repr__(self):
        texto = "["
        atual = self._inicio

        while atual is not None:
            texto += repr(atual.dado)

            if atual.proximo is not None:
                texto += ", "

            atual = atual.proximo

        texto += "]"
        return texto


class NoAresta:
    """Representa uma ligação entre dois vértices."""

    def __init__(self, destino, peso, proximo=None):
        self.destino = destino
        self.peso = peso
        self.proximo = proximo


class NoVertice:
    """Representa um vértice e suas adjacências."""

    def __init__(self, valor):
        self.valor = valor
        self.arestas = None
        self.proximo = None
        self.visitado = False
        self.anterior = None


class NoFila:
    """Nó da fila encadeada utilizada pela BFS."""

    def __init__(self, vertice, proximo=None):
        self.vertice = vertice
        self.proximo = proximo


class FilaGrafo:
    """Fila FIFO própria para percorrer o grafo."""

    def __init__(self):
        self.inicio = None
        self.fim = None

    def esta_vazia(self):
        return self.inicio is None

    def enfileirar(self, vertice):
        novo = NoFila(vertice)

        if self.inicio is None:
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.proximo = novo
            self.fim = novo

    def desenfileirar(self):
        if self.esta_vazia():
            return None

        vertice = self.inicio.vertice
        self.inicio = self.inicio.proximo

        if self.inicio is None:
            self.fim = None

        return vertice


class NoPilha:
    """Nó da pilha utilizada na reconstrução do caminho."""

    def __init__(self, dado, proximo=None):
        self.dado = dado
        self.proximo = proximo


class PilhaGrafo:
    """Pilha LIFO própria para reconstruir caminhos."""

    def __init__(self):
        self.topo = None

    def esta_vazia(self):
        return self.topo is None

    def empilhar(self, dado):
        self.topo = NoPilha(dado, self.topo)

    def desempilhar(self):
        if self.esta_vazia():
            return None

        dado = self.topo.dado
        self.topo = self.topo.proximo

        return dado


class Grafo:
    """
    TAD Grafo não direcionado implementado com listas de adjacência
    encadeadas (sem uso de dict ou list dinâmica para a estrutura).

    Cada vértice possui uma lista encadeada de arestas.
    Arestas são bidirecionais.

    Uso no sistema: rede de bairros para roteamento (BFS/DFS).
    """

    def __init__(self):
        """
        Cria um grafo vazio.

        Pós-condição:
            não existem vértices nem arestas
        """
        self._inicio = None
        self._quantidade = 0

    def _buscar_vertice(self, valor):
        atual = self._inicio
        while atual is not None:
            if atual.valor == valor:
                return atual
            atual = atual.proximo
        return None

    def adicionar_vertice(self, valor):
        """
        Adiciona um vértice caso ele ainda não exista.

        Pré-condição:
            valor é comparável por igualdade (==)
        Pós-condição:
            o vértice passa a existir no grafo
            retorna True se foi adicionado, False se já existia
        """
        if self._buscar_vertice(valor) is not None:
            return False

        novo = NoVertice(valor)

        if self._inicio is None:
            self._inicio = novo
        else:
            atual = self._inicio
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo

        self._quantidade += 1
        return True

    def _adicionar_adjacencia(self, origem, destino, peso):
        nova = NoAresta(destino, peso)
        if origem.arestas is None:
            origem.arestas = nova
        else:
            atual = origem.arestas
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = nova

    def adicionar_aresta(self, u, v, peso=1.0):
        """
        Cria uma aresta não direcionada entre dois vértices.
        Os vértices são criados automaticamente se ainda não existirem.

        Pré-condição:
            peso é um número (padrão 1.0)
        Pós-condição:
            existe aresta u↔v com o peso informado
            retorna True se a aresta foi criada, False se já existia
        """
        origem = self._buscar_vertice(u)
        if origem is None:
            self.adicionar_vertice(u)
            origem = self._buscar_vertice(u)

        destino = self._buscar_vertice(v)
        if destino is None:
            self.adicionar_vertice(v)
            destino =
