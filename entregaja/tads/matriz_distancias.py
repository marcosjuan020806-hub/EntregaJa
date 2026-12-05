
class MatrizDistancias:
    """
    Representa as distâncias entre bairros do EntregaJá.

    Pré-condições:
    - A quantidade de bairros deve ser positiva.
    - Os índices devem existir na matriz.
    - A distância não pode ser negativa.

    Pós-condições:
    - A distância registrada fica disponível para consulta.
    - A matriz mantém distâncias simétricas.
    """

    def __init__(self, bairros):
        if len(bairros) == 0:
            raise ValueError("É necessário cadastrar pelo menos um bairro.")

        self.bairros = tuple(bairros)
        self.tamanho = len(bairros)

        # Criação de uma matriz quadrada inicializada com zero.
        self.matriz = [
            [0.0 for coluna in range(self.tamanho)]
            for linha in range(self.tamanho)
        ]

    def definir_distancia(self, origem, destino, distancia):
        """Registra a distância entre dois bairros."""

        if not (0 <= origem < self.tamanho):
            raise IndexError("Bairro de origem inválido.")

        if not (0 <= destino < self.tamanho):
            raise IndexError("Bairro de destino inválido.")

        if distancia < 0:
            raise ValueError("A distância não pode ser negativa.")

        # A distância é registrada nos dois sentidos.
        self.matriz[origem][destino] = distancia
        self.matriz[destino][origem] = distancia

    def obter_distancia(self, origem, destino):
        """Consulta a distância entre dois bairros."""

        if not (0 <= origem < self.tamanho):
            raise IndexError("Bairro de origem inválido.")

        if not (0 <= destino < self.tamanho):
            raise IndexError("Bairro de destino inválido.")

        return self.matriz[origem][destino]

    def exibir_matriz(self):
        """Exibe a matriz de distâncias."""

        print("\nMATRIZ DE DISTÂNCIAS")

        print("          ", end="")

        for bairro in self.bairros:
            print(f"{bairro:>12}", end="")

        print()

        for i in range(self.tamanho):
            print(f"{self.bairros[i]:<10}", end="")

            for j in range(self.tamanho):
                print(f"{self.matriz[i][j]:>12.1f}", end="")

            print()
