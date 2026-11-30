import unittest

from entregaja.aplicacao.cadastro_restaurantes import CadastroRestaurantes
from entregaja.dominio.modelos import Restaurante


class TestCadastroRestaurantes(unittest.TestCase):
    def setUp(self):
        self.cadastro = CadastroRestaurantes(capacidade=2)
        self.primeiro = Restaurante(1, "Sabor da Praça", "Centro", "Regional", 4.7)

    def test_cadastrar_e_buscar_por_id_e_nome(self):
        self.cadastro.cadastrar(self.primeiro)
        self.assertIs(self.cadastro.buscar_por_id(1), self.primeiro)
        self.assertIs(self.cadastro.buscar_por_nome("SABOR DA PRAÇA"), self.primeiro)

    def test_nao_permite_id_duplicado(self):
        self.cadastro.cadastrar(self.primeiro)
        with self.assertRaises(ValueError):
            self.cadastro.cadastrar(Restaurante(1, "Outro Nome", "Centro", "Regional", 4.0))

    def test_nao_permite_nome_duplicado_sem_diferenciar_caixa(self):
        self.cadastro.cadastrar(self.primeiro)
        with self.assertRaises(ValueError):
            self.cadastro.cadastrar(Restaurante(2, "sabor da praça", "Norte", "Regional", 4.0))

    def test_alteracao_atualiza_vetor_e_bst(self):
        self.cadastro.cadastrar(self.primeiro)
        atualizado = Restaurante(1, "Sabor Atualizado", "Zona Sul", "Brasileira", 4.9)
        self.cadastro.alterar(atualizado)
        self.assertIs(self.cadastro.buscar_por_id(1), atualizado)
        self.assertIs(self.cadastro.buscar_por_nome("Sabor Atualizado"), atualizado)
        self.assertIsNone(self.cadastro.buscar_por_nome("Sabor da Praça"))

    def test_alteracao_de_nome_duplicado_e_rejeitada(self):
        self.cadastro.cadastrar(self.primeiro)
        segundo = Restaurante(2, "Pizza Central", "Centro", "Italiana", 4.5)
        self.cadastro.cadastrar(segundo)
        with self.assertRaises(ValueError):
            self.cadastro.alterar(Restaurante(2, "Sabor da Praça", "Centro", "Italiana", 4.5))
        self.assertIs(self.cadastro.buscar_por_id(2), segundo)

    def test_excluir_remove_das_duas_estruturas(self):
        self.cadastro.cadastrar(self.primeiro)
        removido = self.cadastro.excluir(1)
        self.assertIs(removido, self.primeiro)
        self.assertIsNone(self.cadastro.buscar_por_id(1))
        self.assertIsNone(self.cadastro.buscar_por_nome("Sabor da Praça"))

    def test_nao_exclui_id_inexistente(self):
        with self.assertRaises(KeyError):
            self.cadastro.excluir(999)

    def test_validacao_da_avaliacao(self):
        with self.assertRaises(ValueError):
            self.cadastro.cadastrar(Restaurante(3, "Restaurante X", "Centro", "Brasileira", 5.5))

    def test_vetor_com_capacidade_esgotada(self):
        self.cadastro.cadastrar(self.primeiro)
        self.cadastro.cadastrar(Restaurante(2, "Pizza Central", "Centro", "Italiana", 4.5))
        with self.assertRaises(OverflowError):
            self.cadastro.cadastrar(Restaurante(3, "Café Sul", "Sul", "Café", 4.2))

    def test_prefixo_em_ordem_alfabetica(self):
        self.cadastro.cadastrar(self.primeiro)
        self.cadastro.cadastrar(Restaurante(2, "Sabor do Norte", "Norte", "Regional", 4.4))
        encontrados = self.cadastro.buscar_prefixo("SABOR")
        self.assertEqual(tuple(r.nome for r in encontrados), ("Sabor da Praça", "Sabor do Norte"))


if __name__ == "__main__":
    unittest.main()
