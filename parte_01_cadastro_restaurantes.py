"""Camada de aplicação responsável pelo cadastro de restaurantes.

Este módulo coordena duas estruturas já implementadas pelo grupo:
- VetorRegistros: mantém os registros e permite operações CRUD por ID.
- ArvoreBST: mantém um índice secundário por nome para busca eficiente.

A classe não conhece o menu de terminal nem os pedidos. Essa separação permite
que outra interface (web ou mobile) reutilize o mesmo cadastro futuramente.
"""
from typing import Optional

from ..dominio.modelos import Restaurante
from ..tads.arvore_bst import ArvoreBST
from ..tads.vetor_registros import VetorRegistros


class CadastroRestaurantes:
    """Gerencia os restaurantes do EntregaJá.

    Pré-condições:
        - A capacidade do vetor deve ser positiva.
        - O ID e o nome dos restaurantes devem ser únicos.
        - Nome, bairro e categoria não podem ficar vazios.
        - A avaliação deve estar no intervalo de 0 a 5.

    Pós-condições:
        - Cadastro bem-sucedido atualiza o vetor e a BST.
        - Alteração mantém o vetor e o índice BST apontando para o mesmo registro.
        - Exclusão remove o restaurante das duas estruturas.
    """

    def __init__(self, capacidade: int = 2000) -> None:
        self.registros: VetorRegistros[Restaurante] = VetorRegistros(capacidade)
        self.indice_nome: ArvoreBST[Restaurante, str] = ArvoreBST(
            lambda restaurante: self._normalizar_nome(restaurante.nome)
        )

    @staticmethod
    def _normalizar_nome(nome: str) -> str:
        """Padroniza nomes para busca sem diferenciar maiúsculas/minúsculas."""
        return nome.strip().casefold()

    @staticmethod
    def _validar_dados(restaurante: Restaurante) -> None:
        if not restaurante.nome.strip():
            raise ValueError("O nome do restaurante é obrigatório.")
        if not restaurante.bairro.strip():
            raise ValueError("O bairro do restaurante é obrigatório.")
        if not restaurante.categoria.strip():
            raise ValueError("A categoria do restaurante é obrigatória.")
        if not 0 <= restaurante.avaliacao <= 5:
            raise ValueError("A avaliação deve estar entre 0 e 5.")

    def cadastrar(self, restaurante: Restaurante) -> None:
        """Insere restaurante no vetor e na BST.

        Complexidade esperada: O(n) para verificar ID no vetor e O(h) para
        inserir na BST, em que h é a altura da árvore.
        """
        self._validar_dados(restaurante)

        if self.registros.buscar(restaurante.id, lambda r: r.id) is not None:
            raise ValueError("Já existe restaurante com esse ID.")

        chave_nome = self._normalizar_nome(restaurante.nome)
        if self.indice_nome.buscar(chave_nome) is not None:
            raise ValueError("Já existe restaurante com esse nome.")

        if self.registros.tamanho >= self.registros.capacidade:
            raise OverflowError("O cadastro de restaurantes está cheio.")

        # Primeiro atualiza a BST. Se a gravação no vetor falhar, desfaz o índice.
        if not self.indice_nome.inserir(restaurante):
            raise ValueError("Já existe restaurante com esse nome.")
        try:
            self.registros.inserir(restaurante)
        except Exception:
            self.indice_nome.remover(chave_nome)
            raise

    def alterar(self, restaurante_atualizado: Restaurante) -> None:
        """Atualiza os dados e sincroniza a chave correspondente na BST."""
        self._validar_dados(restaurante_atualizado)
        indice = self.registros.indice_de(restaurante_atualizado.id, lambda r: r.id)
        if indice < 0:
            raise KeyError("Restaurante não encontrado.")

        atual = self.registros.obter(indice)
        nova_chave = self._normalizar_nome(restaurante_atualizado.nome)
        chave_antiga = self._normalizar_nome(atual.nome)

        encontrado = self.indice_nome.buscar(nova_chave)
        if encontrado is not None and encontrado.id != restaurante_atualizado.id:
            raise ValueError("Já existe outro restaurante com esse nome.")

        if not self.indice_nome.remover(chave_antiga):
            raise RuntimeError("O índice BST não contém o restaurante que será alterado.")

        self.registros.alterar(indice, restaurante_atualizado)
        if not self.indice_nome.inserir(restaurante_atualizado):
            # Restaura as estruturas para o estado anterior em caso inesperado.
            self.registros.alterar(indice, atual)
            self.indice_nome.inserir(atual)
            raise RuntimeError("Não foi possível atualizar o índice de restaurantes.")

    def excluir(self, restaurante_id: int) -> Restaurante:
        """Remove restaurante pelo ID e devolve o registro removido."""
        indice = self.registros.indice_de(restaurante_id, lambda r: r.id)
        if indice < 0:
            raise KeyError("Restaurante não encontrado.")

        restaurante = self.registros.obter(indice)
        chave = self._normalizar_nome(restaurante.nome)
        if not self.indice_nome.remover(chave):
            raise RuntimeError("O índice BST não contém o restaurante que será excluído.")

        self.registros.excluir(indice)
        return restaurante

    def buscar_por_id(self, restaurante_id: int) -> Optional[Restaurante]:
        """Busca por ID usando o vetor de registros (busca sequencial)."""
        return self.registros.buscar(restaurante_id, lambda r: r.id)

    def buscar_por_nome(self, nome: str) -> Optional[Restaurante]:
        """Busca por nome usando a árvore binária de busca."""
        return self.indice_nome.buscar(self._normalizar_nome(nome))

    def listar(self) -> tuple[Restaurante, ...]:
        """Retorna todos os registros na ordem de cadastro."""
        return tuple(self.registros.iterar())

    def buscar_prefixo(self, prefixo: str) -> tuple[Restaurante, ...]:
        """Retorna nomes que começam com o prefixo, em ordem alfabética."""
        termo = self._normalizar_nome(prefixo)
        encontrados: tuple[Restaurante, ...] = ()
        for restaurante in self.indice_nome.em_ordem():
            if self._normalizar_nome(restaurante.nome).startswith(termo):
                encontrados = encontrados + (restaurante,)
        return encontrados
