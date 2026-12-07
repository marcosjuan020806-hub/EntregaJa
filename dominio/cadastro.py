from dominio.modelos import Restaurante
from entregaja.tads.vetor_registros import VetorRegistros


class CadastroRestaurantes:
    """Cadastro de restaurantes (vetor). BST e Hash entram no próximo passo."""

    def __init__(self, capacidade: int = 100):
        self.registros = VetorRegistros(capacidade)

    @staticmethod
    def _normalizar_nome(nome: str) -> str:
        return nome.strip().casefold()

    @staticmethod
    def _validar(restaurante: Restaurante) -> None:
        if not restaurante.nome.strip():
            raise ValueError("O nome é obrigatório.")
        if not restaurante.bairro.strip():
            raise ValueError("O bairro é obrigatório.")
        if not restaurante.categoria.strip():
            raise ValueError("A categoria é obrigatória.")
        if not 0 <= restaurante.avaliacao <= 5:
            raise ValueError("A avaliação deve estar entre 0 e 5.")

    def cadastrar(self, restaurante: Restaurante) -> None:
        self._validar(restaurante)
        if self.buscar_por_id(restaurante.id) is not None:
            raise ValueError("ID já cadastrado.")
        if self.buscar_por_nome(restaurante.nome) is not None:
            raise ValueError("Nome de restaurante já cadastrado.")
        if self.registros.esta_cheio():
            raise OverflowError("Cadastro cheio.")
        self.registros.inserir(restaurante)

    def listar(self):
        return tuple(self.registros.listar())

    def buscar_por_id(self, restaurante_id: int):
        return self.registros.buscar_por_id(restaurante_id)

    def buscar_por_nome(self, nome: str):
        chave = self._normalizar_nome(nome)
        for r in self.registros.listar():
            if self._normalizar_nome(r.nome) == chave:
                return r
        return None

    def buscar_prefixo(self, prefixo: str) -> tuple:
        termo = self._normalizar_nome(prefixo)
        encontrados = []
        for r in self.registros.listar():
            if self._normalizar_nome(r.nome).startswith(termo):
                encontrados.append(r)
        return tuple(encontrados)

    def alterar(self, atualizado: Restaurante) -> None:
        self._validar(atualizado)
        if self.registros.buscar_por_id(atualizado.id) is None:
            raise KeyError("Restaurante não encontrado.")
        outro = self.buscar_por_nome(atualizado.nome)
        if outro is not None and outro.id != atualizado.id:
            raise ValueError("Já existe outro restaurante com esse nome.")
        self.registros.alterar(atualizado.id, atualizado)

    def excluir(self, restaurante_id: int) -> Restaurante:
        r = self.registros.buscar_por_id(restaurante_id)
        if r is None:
            raise KeyError("Restaurante não encontrado.")
        self.registros.excluir(restaurante_id)
        return r
