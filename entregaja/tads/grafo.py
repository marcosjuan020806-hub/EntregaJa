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
        
def adicionar_aresta(self, u, v, peso=1.0):
    """
    Cria uma aresta não direcionada entre dois vértices.
    Os vértices são criados automaticamente se ainda não existirem.
    """
    origem = self._buscar_vertice(u)
    if origem is None:
        self.adicionar_vertice(u)
        origem = self._buscar_vertice(u)

    destino = self._buscar_vertice(v)
    if destino is None:
        self.adicionar_vertice(v)
        destino = self._buscar_vertice(v)

    atual = origem.arestas
    while atual is not None:
        if atual.destino is destino:
            return False
        atual = atual.proximo

    self._adicionar_adjacencia(origem, destino, peso)
    if origem is not destino:
        self._adicionar_adjacencia(destino, origem, peso)

    return True

        self._adicionar_adjacencia(origem, destino, peso)
        if origem is not destino:
            self._adicionar_adjacencia(destino, origem, peso)
        return True

    def vertices(self):
        """
        Retorna os vértices na ordem de cadastro.

        Pós-condição:
            retorna uma SequenciaGrafo com todos os valores dos vértices
        """
        resultado = SequenciaGrafo()
        atual = self._inicio
        while atual is not None:
            resultado.adicionar(atual.valor)
            atual = atual.proximo
        return resultado

    def vizinhos(self, valor):
        """
        Retorna os vizinhos e os pesos das arestas.

        Pós-condição:
            retorna SequenciaGrafo de pares (vizinho, peso)
            se o vértice não existir, retorna sequência vazia
        """
        resultado = SequenciaGrafo()
        vertice = self._buscar_vertice(valor)
        if vertice is None:
            return resultado

        aresta = vertice.arestas
        while aresta is not None:
            resultado.adicionar((aresta.destino.valor, aresta.peso))
            aresta = aresta.proximo
        return resultado

    def _reiniciar_visitas(self):
        atual = self._inicio
        while atual is not None:
            atual.visitado = False
            atual.anterior = None
            atual = atual.proximo

    def _reconstruir_caminho(self, destino):
        """Reconstrói o caminho encontrado pela BFS."""
        pilha = PilhaGrafo()
        resultado = SequenciaGrafo()
        atual = destino
        while atual is not None:
            pilha.empilhar(atual.valor)
            atual = atual.anterior
        while not pilha.esta_vazia():
            resultado.adicionar(pilha.desempilhar())
        return resultado

    def bfs(self, origem, destino=None):
        """
        Busca em largura (BFS).

        Pré-condição:
            origem deve existir no grafo (caso contrário retorna vazio)
        Pós-condição:
            - sem destino: retorna a ordem de visita (SequenciaGrafo)
            - com destino: retorna o caminho com menor número de arestas
              ou sequência vazia se o destino for inalcançável
        """
        resultado = SequenciaGrafo()
        vertice_origem = self._buscar_vertice(origem)
        if vertice_origem is None:
            return resultado

        self._reiniciar_visitas()
        fila = FilaGrafo()
        vertice_origem.visitado = True
        fila.enfileirar(vertice_origem)

        while not fila.esta_vazia():
            atual = fila.desenfileirar()
            resultado.adicionar(atual.valor)

            if destino is not None and atual.valor == destino:
                return self._reconstruir_caminho(atual)

            aresta = atual.arestas
            while aresta is not None:
                vizinho = aresta.destino
                if not vizinho.visitado:
                    vizinho.visitado = True
                    vizinho.anterior = atual
                    fila.enfileirar(vizinho)
                aresta = aresta.proximo

        if destino is None:
            return resultado
        return SequenciaGrafo()

    def _visitar_dfs(self, vertice, destino, ordem):
        """Executa recursivamente a busca em profundidade."""
        vertice.visitado = True
        ordem.adicionar(vertice.valor)
        if destino is not None and vertice.valor == destino:
            return True

        aresta = vertice.arestas
        while aresta is not None:
            vizinho = aresta.destino
            if not vizinho.visitado:
                encontrou = self._visitar_dfs(vizinho, destino, ordem)
                if encontrou:
                    return True
            aresta = aresta.proximo
        return False

    def dfs(self, origem, destino=None):
        """
        Busca em profundidade (DFS).

        Pré-condição:
            origem deve existir no grafo
        Pós-condição:
            - sem destino: retorna a ordem de visita (SequenciaGrafo)
            - com destino: retorna True se o destino for alcançável,
              False caso contrário
        """
        vertice_origem = self._buscar_vertice(origem)
        if vertice_origem is None:
            if destino is None:
                return SequenciaGrafo()
            return False

        self._reiniciar_visitas()
        ordem = SequenciaGrafo()
        encontrou = self._visitar_dfs(vertice_origem, destino, ordem)

        if destino is None:
            return ordem
        return encontrou

    def caminho_mais_proximo(self, origem, destino):
        """
        Atalho para encontrar o caminho com menor número de arestas (BFS).

        Pós-condição:
            igual a bfs(origem, destino)
        """
        return self.bfs(origem, destino)
