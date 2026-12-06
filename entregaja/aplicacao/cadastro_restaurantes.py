from entregaja.dominio.modelos import Restaurante
from entregaja.tads.vetor_registros import VetorRegistros


class CadastroRestaurantes:

    def __init__(self, capacidade=100):
        self.restaurantes = VetorRegistros(capacidade)

    def cadastrar(self, restaurante):

        if not restaurante.nome.strip():
            raise ValueError("O nome é obrigatório.")

        if self.restaurantes.buscar_por_id(restaurante.id):
            raise ValueError("ID já cadastrado.")

        self.restaurantes.inserir(restaurante)

    def listar(self):
        return self.restaurantes.listar()

    def buscar(self, identificador):
        return self.restaurantes.buscar_por_id(identificador)

    def alterar(self, identificador, novo_restaurante):
        return self.restaurantes.alterar(
            identificador,
            novo_restaurante
        )

    def excluir(self, identificador):
        return self.restaurantes.excluir(identificador)
