class Grafo:
    """
    Grafo não direcionado com lista de adjacência própria.
    BFS: caminho / unidade (bairro) mais próxima.
    DFS: verificação de alcance.

    Pré: vértices comparáveis (ex.: str de bairro).
    Pós: BFS retorna lista do caminho ou []; DFS retorna bool.
    """

    def __init__(self):
        self._adj = {}  # vertice -> lista de (vizinho, peso)

    def adicionar_vertice(self, v):
        if v not in self._adj:
            self._adj[v] = []

    def adicionar_aresta(self, u, v, peso: float = 1.0):
        self.adicionar_vertice(u)
        self.adicionar_vertice(v)
        # evita aresta duplicada u-v
        for viz, _ in self._adj[u]:
            if viz == v:
                return
        self._adj[u].append((v, peso))
        self._adj[v].append((u, peso))

    def vertices(self):
        return list(self._adj.keys())

    def vizinhos(self, v):
        if v not in self._adj:
            return []
        return list(self._adj[v])

    def bfs(self, origem, destino=None):
        """
        BFS a partir de origem.
        Se destino for dado, retorna o caminho (lista de vértices) ou [].
        Se destino for None, retorna a ordem de visita.
        """
        if origem not in self._adj:
            return []
        visitado = {origem: True}
        anterior = {origem: None}
        fila = [origem]  # fila manual (índice início)
        inicio = 0
        ordem = []

        while inicio < len(fila):
            atual = fila[inicio]
            inicio += 1
            ordem.append(atual)
            if destino is not None and atual == destino:
                break
            for viz, _ in self._adj[atual]:
                if viz not in visitado:
                    visitado[viz] = True
                    anterior[viz] = atual
                    fila.append(viz)

        if destino is None:
            return ordem
        if destino not in anterior and destino != origem:
            return []
        # reconstrói caminho
        caminho = []
        atual = destino
        while atual is not None:
            caminho.append(atual)
            atual = anterior.get(atual)
        caminho.reverse()
        if not caminho or caminho[0] != origem:
            return []
        return caminho

    def dfs(self, origem, destino=None):
        """
        DFS a partir de origem.
        Se destino for dado, retorna True se destino é alcançável.
        Se destino for None, retorna a ordem de visita.
        """
        if origem not in self._adj:
            return [] if destino is None else False
        visitado = {}
        ordem = []

        def _dfs(v):
            visitado[v] = True
            ordem.append(v)
            if destino is not None and v == destino:
                return True
            for viz, _ in self._adj[v]:
                if viz not in visitado:
                    if _dfs(viz):
                        return True
            return False

        alcançou = _dfs(origem)
        if destino is None:
            return ordem
        return alcançou

    def caminho_mais_proximo(self, origem, destino):
        """Atalho semântico: BFS para caminho mais curto em arestas."""
        return self.bfs(origem, destino)
