import unittest

from entregaja.tads.pilha import Pilha
from entregaja.tads.fila_prioridade import Fila, FilaPrioridade
from entregaja.tads.arvore_bst import ArvoreBST
from entregaja.tads.tabela_hash import TabelaHash
from entregaja.tads.conjunto import Conjunto
from entregaja.tads.lista_simples import ListaSimples
from entregaja.tads.lista_dupla import ListaDupla
from entregaja.tads.vetor_registros import VetorRegistros
from entregaja.tads.lista_estatica import ListaEstatica
from entregaja.tads.grafo import Grafo
from dominio.pedidos import GerenciadorPedidos
from dominio.estatisticas import mediana, percentil


class Registro:
    def __init__(self, id, nome):
        self.id = id
        self.nome = nome


class TestPilha(unittest.TestCase):
    def test_vazia(self):
        p = Pilha()
        self.assertTrue(p.esta_vazia())
        self.assertIsNone(p.desempilhar())
        self.assertIsNone(p.topo())

    def test_lifo(self):
        p = Pilha()
        p.empilhar(1)
        p.empilhar(2)
        self.assertEqual(p.topo(), 2)
        self.assertEqual(p.desempilhar(), 2)
        self.assertEqual(p.desempilhar(), 1)
        self.assertTrue(p.esta_vazia())


class TestFila(unittest.TestCase):
    def test_vazia(self):
        f = Fila()
        self.assertTrue(f.esta_vazia())
        self.assertIsNone(f.desenfileirar())

    def test_fifo(self):
        f = Fila()
        f.enfileirar("a")
        f.enfileirar("b")
        self.assertEqual(f.desenfileirar(), "a")
        self.assertEqual(f.desenfileirar(), "b")


class TestFilaPrioridade(unittest.TestCase):
    def test_ordem_prioridade(self):
        fp = FilaPrioridade()
        fp.inserir("baixo", "baixa")
        fp.inserir("urgente", "alta")
        fp.inserir("medio", "normal")
        self.assertEqual(fp.remover_proximo(), "urgente")
        self.assertEqual(fp.remover_proximo(), "medio")
        self.assertEqual(fp.remover_proximo(), "baixo")
        self.assertTrue(fp.esta_vazia())


class TestBST(unittest.TestCase):
    def test_inserir_buscar_ordem(self):
        t = ArvoreBST()
        for x in [5, 3, 7, 1, 4]:
            t.inserir(x, chave=x)
        self.assertEqual(t.buscar(4), 4)
        self.assertIsNone(t.buscar(99))
        self.assertEqual(t.em_ordem(), [1, 3, 4, 5, 7])

    def test_remover(self):
        t = ArvoreBST()
        for x in [5, 3, 7]:
            t.inserir(x, chave=x)
        self.assertTrue(t.remover(3))
        self.assertIsNone(t.buscar(3))
        self.assertEqual(t.quantidade(), 2)

    def test_vazia(self):
        t = ArvoreBST()
        self.assertTrue(t.esta_vazia())
        self.assertEqual(t.altura(), -1)


class TestHash(unittest.TestCase):
    def test_inserir_buscar_remover(self):
        h = TabelaHash(capacidade=7)
        h.inserir(10, "a")
        h.inserir(17, "b")  # possível colisão com 10 se hash%7
        self.assertEqual(h.buscar(10), "a")
        self.assertEqual(h.buscar(17), "b")
        self.assertTrue(h.remover(10))
        self.assertIsNone(h.buscar(10))

    def test_inexistente(self):
        h = TabelaHash()
        self.assertIsNone(h.buscar("x"))
        self.assertFalse(h.remover("x"))


class TestConjunto(unittest.TestCase):
    def test_operacoes(self):
        a = Conjunto([1, 2, 3])
        b = Conjunto([2, 3, 4])
        self.assertTrue(a.pertence(2))
        self.assertFalse(a.pertence(9))
        self.assertEqual(sorted(a.intersecao(b).listar()), [2, 3])
        self.assertEqual(sorted(a.uniao(b).listar()), [1, 2, 3, 4])
        self.assertEqual(sorted(a.diferenca(b).listar()), [1])

    def test_vazio(self):
        c = Conjunto()
        self.assertTrue(c.esta_vazio())


class TestVetor(unittest.TestCase):
    def test_cheio_e_borda(self):
        v = VetorRegistros(2)
        v.inserir(Registro(1, "a"))
        v.inserir(Registro(2, "b"))
        with self.assertRaises(OverflowError):
            v.inserir(Registro(3, "c"))
        self.assertIsNone(v.buscar_por_id(99))
        self.assertTrue(v.excluir(1))
        self.assertEqual(v.tamanho, 1)


class TestListaEstatica(unittest.TestCase):
    def test_capacidade(self):
        le = ListaEstatica(2)
        le.inserir("x")
        le.inserir("y")
        with self.assertRaises(OverflowError):
            le.inserir("z")
        le.atualizar(0, "z")
        self.assertEqual(le.consultar(0), "z")


class TestListas(unittest.TestCase):
    def test_simples_meio(self):
        ls = ListaSimples()
        ls.inserir_fim("a")
        ls.inserir_fim("c")
        ls.inserir_meio(1, "b")
        self.assertEqual(ls.listar(), ["a", "b", "c"])

    def test_dupla_reverso(self):
        ld = ListaDupla()
        ld.inserir_fim(1)
        ld.inserir_fim(2)
        ld.inserir_fim(3)
        self.assertEqual(ld.listar(), [1, 2, 3])
        self.assertEqual(ld.listar_reverso(), [3, 2, 1])


class TestGrafo(unittest.TestCase):
    def test_bfs_dfs(self):
        g = Grafo()
        g.adicionar_aresta("A", "B")
        g.adicionar_aresta("B", "C")
        self.assertEqual(g.bfs("A", "C"), ["A", "B", "C"])
        self.assertTrue(g.dfs("A", "C"))
        self.assertFalse(g.dfs("A", "Z"))
        self.assertEqual(g.bfs("A", "Z"), [])


class TestPedidoItens(unittest.TestCase):
    def test_itens_ficam_na_lista_simples(self):
        g = GerenciadorPedidos()
        p = g.registrar_pedido(1, 1, ["pizza", "suco"], 50.0)
        self.assertIsInstance(p.itens, ListaSimples)
        self.assertEqual(p.itens.listar(), ("pizza", "suco"))
        self.assertEqual(p.itens.quantidade(), 2)

    def test_adicionar_e_remover_item(self):
        g = GerenciadorPedidos()
        p = g.registrar_pedido(1, 1, ["pizza"], 40.0)
        self.assertTrue(g.adicionar_item(p.id, "agua"))
        self.assertEqual(g.itens_do_pedido(p.id), ("pizza", "agua"))
        self.assertTrue(g.remover_item(p.id, "pizza"))
        self.assertEqual(g.itens_do_pedido(p.id), ("agua",))
        self.assertFalse(g.remover_item(p.id, "inexistente"))

    def test_pedido_inexistente(self):
        g = GerenciadorPedidos()
        self.assertIsNone(g.itens_do_pedido(99))
        self.assertFalse(g.adicionar_item(99, "x"))


class TestEstatisticasEspera(unittest.TestCase):
    def test_mediana(self):
        self.assertEqual(mediana([]), 0.0)
        self.assertEqual(mediana([5]), 5.0)
        self.assertEqual(mediana([3, 1, 2]), 2.0)
        self.assertEqual(mediana([4, 1, 3, 2]), 2.5)

    def test_percentil(self):
        dados = [10, 20, 30, 40, 50]
        self.assertEqual(percentil(dados, 0), 10)
        self.assertEqual(percentil(dados, 50), 30)
        self.assertEqual(percentil(dados, 100), 50)
        self.assertAlmostEqual(percentil(list(range(1, 11)), 90), 9.1)
        self.assertEqual(percentil([], 90), 0.0)
        with self.assertRaises(ValueError):
            percentil(dados, 101)

    def test_estatisticas_por_prioridade(self):
        g = GerenciadorPedidos()
        for espera in (5, 10, 30):
            g.registrar_pedido(1, 1, ["x"], 1.0, prioridade="alta",
                               tempo_espera_min=espera)
        stats = g.estatisticas_espera()
        n, media, med, p90, p95 = stats["alta"]
        self.assertEqual(n, 3)
        self.assertAlmostEqual(media, 15.0)
        self.assertEqual(med, 10.0)
        self.assertAlmostEqual(p90, 26.0)
        self.assertEqual(stats["baixa"][0], 0)
        self.assertEqual(stats["geral"][0], 3)


if __name__ == "__main__":
    unittest.main()
