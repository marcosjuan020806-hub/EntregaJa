from dominio.modelos import Restaurante
from entregaja.tads.vetor_registros import VetorRegistros
from entregaja.tads.arvore_bst import ArvoreBST
from entregaja.tads.tabela_hash import TabelaHash


class CadastroRestaurantes:
    """
    Cadastro de restaurantes.
    Vetor de registros + BST (índice por nome) + Hash (índice por id).
    """

    def __init__(self, capacidade: int = 100):
        self.registros = VetorRegistros(capacidade)
        self.indice_nome = ArvoreBST(
            chave_de=lambda r: self._normalizar_nome(r.nome)
        )
        self.indice_id = TabelaHash(capacidade=97)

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
        if self.indice_id.buscar(restaurante.id) is not None:
            raise ValueError("ID já cadastrado.")
        chave = self._normalizar_nome(restaurante.nome)
        if self.indice_nome.buscar(chave) is not None:
            raise ValueError("Nome de restaurante já cadastrado.")
        if self.registros.esta_cheio():
            raise OverflowError("Cadastro cheio.")
        if not self.indice_nome.inserir(restaurante, chave=chave):
            raise ValueError("Nome de restaurante já cadastrado.")
        try:
            self.registros.inserir(restaurante)
            self.indice_id.inserir(restaurante.id, restaurante)
        except Exception:
            self.indice_nome.remover(chave)
            raise

    def listar(self):
        return tuple(self.registros.listar())

    def listar_em_ordem(self):
        """Listagem em ordem alfabética via BST (em-ordem)."""
        return tuple(self.indice_nome.em_ordem())

    def buscar_por_id(self, restaurante_id: int):
        return self.indice_id.buscar(restaurante_id)

    def buscar_por_nome(self, nome: str):
        return self.indice_nome.buscar(self._normalizar_nome(nome))

    def buscar_prefixo(self, prefixo: str) -> tuple:
        termo = self._normalizar_nome(prefixo)
        encontrados = []
        for r in self.indice_nome.em_ordem():
            if self._normalizar_nome(r.nome).startswith(termo):
                encontrados.append(r)
        return tuple(encontrados)

    def alterar(self, atualizado: Restaurante) -> None:
        self._validar(atualizado)
        atual = self.indice_id.buscar(atualizado.id)
        if atual is None:
            raise KeyError("Restaurante não encontrado.")
        chave_antiga = self._normalizar_nome(atual.nome)
        chave_nova = self._normalizar_nome(atualizado.nome)
        if chave_nova != chave_antiga:
            if self.indice_nome.buscar(chave_nova) is not None:
                raise ValueError("Já existe outro restaurante com esse nome.")
        self.indice_nome.remover(chave_antiga)
        self.indice_nome.inserir(atualizado, chave=chave_nova)
        self.registros.alterar(atualizado.id, atualizado)
        self.indice_id.inserir(atualizado.id, atualizado)

    def excluir(self, restaurante_id: int) -> Restaurante:
        r = self.indice_id.buscar(restaurante_id)
        if r is None:
            raise KeyError("Restaurante não encontrado.")
        self.indice_nome.remover(self._normalizar_nome(r.nome))
        self.indice_id.remover(restaurante_id)
        self.registros.excluir(restaurante_id)
        return r
