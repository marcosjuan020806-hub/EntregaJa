import unittest
from dominio.pedidos import GerenciadorPedidos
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


if __name__ == "__main__":
    unittest.main()
