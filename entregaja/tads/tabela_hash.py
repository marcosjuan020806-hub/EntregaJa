class TabelaHash:
    """
    Tabela hash com encadeamento para colisões.
    Uso típico: id → registro (pedido, restaurante, cliente).

    Pré: capacidade > 0; chave hashável.
    Pós: após inserir, buscar(chave) retorna o valor.
    Complexidade média: O(1); pior caso O(n) com muitas colisões.
    """

    def __init__(self, capacidade: int = 97):
        if capacidade <= 0:
            raise ValueError("A capacidade deve ser positiva.")
        self.capacidade = capacidade
        self._baldes = [[] for _ in range(capacidade)]
        self._tamanho = 0

    def _indice(self, chave):
        return hash(chave) % self.capacidade

    def quantidade(self):
        return self._tamanho

    def esta_vazia(self):
        return self._tamanho == 0

    def inserir(self, chave, valor):
        if valor is None:
            raise ValueError("Valor não pode ser None.")
        i = self._indice(chave)
        balde = self._baldes[i]
        for j, (k, _) in enumerate(balde):
            if k == chave:
                balde[j] = (chave, valor)
                return
        balde.append((chave, valor))
        self._tamanho += 1

    def buscar(self, chave):
        i = self._indice(chave)
        for k, v in self._baldes[i]:
            if k == chave:
                return v
        return None

    def remover(self, chave):
        i = self._indice(chave)
        balde = self._baldes[i]
        for j, (k, _) in enumerate(balde):
            if k == chave:
                balde.pop(j)
                self._tamanho -= 1
                return True
        return False

    def contem(self, chave):
        return self.buscar(chave) is not None

    def chaves(self):
        resultado = []
        for balde in self._baldes:
            for k, _ in balde:
                resultado.append(k)
        return resultado

    def valores(self):
        resultado = []
        for balde in self._baldes:
            for _, v in balde:
                resultado.append(v)
        return resultado

    def itens(self):
        resultado = []
        for balde in self._baldes:
            for par in balde:
                resultado.append(par)
        return resultado

    def fator_carga(self):
        return self._tamanho / self.capacidade

    def limpar(self):
        self._baldes = [[] for _ in range(self.capacidade)]
        self._tamanho = 0
