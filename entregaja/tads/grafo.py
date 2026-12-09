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
            origem deve existir no grafo (caso contrário retorna vazio/False)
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
