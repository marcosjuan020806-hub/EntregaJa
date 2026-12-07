
from entregaja.dominio.modelos import Restaurante
from entregaja.tads.vetor_registros import VetorRegistros


class CadastroRestaurantes:
    """Gerencia o cadastro de restaurantes do EntregaJá."""

    def __init__(self, capacidade=100):
        self.restaurantes = VetorRegistros(capacidade)

    @staticmethod
    def _normalizar_nome(nome):
        return nome.strip().casefold()

    @staticmethod
    def _validar_dados(restaurante):
        if not restaurante.nome.strip():
            raise ValueError("O nome é obrigatório.")

        if not restaurante.bairro.strip():
            raise ValueError("O bairro é obrigatório.")

        if not restaurante.categoria.strip():
            raise ValueError("A categoria é obrigatória.")

        if not 0 <= restaurante.avaliacao <= 5:
            raise ValueError("A avaliação deve estar entre 0 e 5.")

    def cadastrar(self, restaurante):
        self._validar_dados(restaurante)

        if self.buscar_por_id(restaurante.id) is not None:
            raise ValueError("ID já cadastrado.")

        if self.buscar_por_nome(restaurante.nome) is not None:
            raise ValueError("Nome de restaurante já cadastrado.")

        self.restaurantes.inserir(restaurante)

    def listar(self):
        return tuple(self.restaurantes.listar())

    def buscar_por_id(self, identificador):
        return self.restaurantes.buscar_por_id(identificador)

    def buscar(self, identificador):
        return self.buscar_por_id(identificador)

    def buscar_por_nome(self, nome):
        nome = self._normalizar_nome(nome)

        for restaurante in self.restaurantes.listar():
            if self._normalizar_nome(restaurante.nome) == nome:
                return restaurante

        return None

    def buscar_prefixo(self, prefixo):
        prefixo = self._normalizar_nome(prefixo)

        encontrados = [
            restaurante
            for restaurante in self.restaurantes.listar()
            if self._normalizar_nome(restaurante.nome).startswith(prefixo)
        ]

        encontrados.sort(
            key=lambda restaurante: self._normalizar_nome(restaurante.nome)
        )

        return tuple(encontrados)

    def alterar(self, restaurante_ou_id, novo_restaurante=None):
        # Aceita tanto alterar(restaurante) quanto
        # alterar(identificador, novo_restaurante).
        if novo_restaurante is None:
            restaurante = restaurante_ou_id
            identificador = restaurante.id
        else:
            identificador = restaurante_ou_id
            restaurante = novo_restaurante

        self._validar_dados(restaurante)

        if restaurante.id != identificador:
            raise ValueError("O ID do restaurante não pode ser alterado.")

        atual = self.buscar_por_id(identificador)

        if atual is None:
            raise KeyError("Restaurante não encontrado.")

        outro_com_mesmo_nome = self.buscar_por_nome(restaurante.nome)

        if (
            outro_com_mesmo_nome is not None
            and outro_com_mesmo_nome.id != identificador
        ):
            raise ValueError("Já existe outro restaurante com esse nome.")

        return self.restaurantes.alterar(identificador, restaurante)

    def excluir(self, identificador):
        restaurante = self.buscar_por_id(identificador)

        if restaurante is None:
            raise KeyError("Restaurante não encontrado.")

        self.restaurantes.excluir(identificador)

        return restaurante
