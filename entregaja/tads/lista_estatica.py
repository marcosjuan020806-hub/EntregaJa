
class ListaEstatica:
    """
    Representa os oito consultórios de uma unidade de saúde.

    Cada posição guarda o número do consultório,
    o paciente atendido e seu estado de ocupação.
    """

    CAPACIDADE = 8

    def __init__(self):
        self.consultorios = []

        for numero in range(1, self.CAPACIDADE + 1):
            consultorio = {
                "numero": numero,
                "paciente": None,
                "status": "Livre"
            }

            self.consultorios.append(consultorio)

    def verificar_numero(self, numero):
        if not isinstance(numero, int):
            raise TypeError("O número do consultório deve ser inteiro.")

        if numero < 1 or numero > self.CAPACIDADE:
            raise ValueError("Consultório inexistente.")

    def listar(self):
        return [consultorio.copy() for consultorio in self.consultorios]

    def buscar_por_numero(self, numero):
        self.verificar_numero(numero)

        indice = numero - 1

        return self.consultorios[indice].copy()

    def ocupar(self, numero, paciente):
        self.verificar_numero(numero)

        if paciente is None:
            raise ValueError("É necessário informar um paciente.")

        indice = numero - 1
        consultorio = self.consultorios[indice]

        if consultorio["status"] == "Ocupado":
            raise ValueError("Esse consultório já está ocupado.")

        consultorio["paciente"] = paciente
        consultorio["status"] = "Ocupado"

        return True

    def liberar(self, numero):
        self.verificar_numero(numero)

        indice = numero - 1
        consultorio = self.consultorios[indice]

        if consultorio["status"] == "Livre":
            return False

        consultorio["paciente"] = None
        consultorio["status"] = "Livre"

        return True

    def quantidade_ocupados(self):
        quantidade = 0

        for consultorio in self.consultorios:
            if consultorio["status"] == "Ocupado":
                quantidade += 1

        return quantidade

    def quantidade_livres(self):
        return self.CAPACIDADE - self.quantidade_ocupados()
