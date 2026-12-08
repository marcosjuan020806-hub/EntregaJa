class Conjunto:
    """
    Conjunto com operações de união, interseção e diferença.
    Implementação própria (sem set built-in nas operações centrais).

    Pré: elementos hasháveis / comparáveis por ==.
    Pós: uniao/intersecao/diferenca retornam novo Conjunto.
    Uso no tema: categorias do pedido ∩ perfis de triagem → prioridade.
    """

    def __init__(self, elementos=None):
        self._dados = []
        if elementos is not None:
            for e in elementos:
                self.inserir(e)

    def quantidade(self):
        return len(self._dados)

    def esta_vazio(self):
        return len(self._dados) == 0

    def inserir(self, elemento):
        if not self.pertence(elemento):
            self._dados.append(elemento)
            return True
        return False

    def remover(self, elemento):
        for i, e in enumerate(self._dados):
            if e == elemento:
                # remove sem list.remove: desloca
                for j in range(i, len(self._dados) - 1):
                    self._dados[j] = self._dados[j + 1]
                self._dados.pop()  # só no final do deslocamento; alternativa manual:
                return True
        return False

    def pertence(self, elemento):
        for e in self._dados:
            if e == elemento:
                return True
        return False

    def uniao(self, outro):
        r = Conjunto(self._dados)
        for e in outro._dados:
            r.inserir(e)
        return r

    def intersecao(self, outro):
        r = Conjunto()
        for e in self._dados:
            if outro.pertence(e):
                r.inserir(e)
        return r

    def diferenca(self, outro):
        r = Conjunto()
        for e in self._dados:
            if not outro.pertence(e):
                r.inserir(e)
        return r

    def listar(self):
        return list(self._dados)

    def __repr__(self):
        return f"Conjunto({self._dados!r})"
