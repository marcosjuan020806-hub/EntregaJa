"""
Benchmark de ordenação e buscas + demonstração de desbalanceamento da BST.
Uso:
  python benchmark/benchmark.py
Para a entrega, use tamanhos (1000, 10000, 50000).
"""

import random
import time
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algoritmos.ordenacao import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    quick_sort,
    merge_sort,
)
from algoritmos.busca import busca_sequencial, busca_binaria
from entregaja.tads.arvore_bst import ArvoreBST
from entregaja.tads.tabela_hash import TabelaHash


def medir(fn, dados, key=lambda x: x):
    copia = list(dados)
    t0 = time.perf_counter()
    fn(copia, key=key)
    return time.perf_counter() - t0


def rodar_ordenacao(tamanhos=(1000, 10000, 50000)):
    algoritmos = [
        ("Bubble", bubble_sort),
        ("Selection", selection_sort),
        ("Insertion", insertion_sort),
        ("Quick", quick_sort),
        ("Merge", merge_sort),
    ]
    # Bubble/Selection/Insertion ficam lentos em 50k — opcional pular
    pesados = {"Bubble", "Selection", "Insertion"}

    print("\n=== BENCHMARK ORDENAÇÃO (segundos) ===")
    print(f"{'Alg':12s} {'N':>8s} {'aleatorio':>12s} {'ordenado':>12s} {'inverso':>12s}")

    resultados = []
    for n in tamanhos:
        base = list(range(n))
        cenarios = {
            "aleatorio": base[:],
            "ordenado": sorted(base),
            "inverso": sorted(base, reverse=True),
        }
        random.shuffle(cenarios["aleatorio"])

        for nome, fn in algoritmos:
            if n >= 50000 and nome in pesados:
                print(f"{nome:12s} {n:8d} {'(pulado)':>12s} {'(pulado)':>12s} {'(pulado)':>12s}")
                continue
            tempos = {}
            for cnome, dados in cenarios.items():
                tempos[cnome] = medir(fn, dados)
            print(
                f"{nome:12s} {n:8d} "
                f"{tempos['aleatorio']:12.4f} "
                f"{tempos['ordenado']:12.4f} "
                f"{tempos['inverso']:12.4f}"
            )
            resultados.append((nome, n, tempos))
    return resultados


def rodar_buscas(n=10000):
    print("\n=== BENCHMARK BUSCAS ===")
    dados = list(range(n))
    random.shuffle(dados)
    alvo = dados[n // 3]

    t0 = time.perf_counter()
    busca_sequencial(dados, alvo)
    t_seq = time.perf_counter() - t0

    ordenados = sorted(dados)
    t0 = time.perf_counter()
    busca_binaria(ordenados, alvo)
    t_bin = time.perf_counter() - t0

    bst = ArvoreBST()
    for x in dados:
        bst.inserir(x, chave=x)
    t0 = time.perf_counter()
    bst.buscar(alvo)
    t_bst = time.perf_counter() - t0

    h = TabelaHash(capacidade=max(97, n // 2 * 2 + 1))
    for x in dados:
        h.inserir(x, x)
    t0 = time.perf_counter()
    h.buscar(alvo)
    t_hash = time.perf_counter() - t0

    print(f"N = {n}")
    print(f"  Sequencial : {t_seq:.6f} s")
    print(f"  Binária    : {t_bin:.6f} s")
    print(f"  BST        : {t_bst:.6f} s")
    print(f"  Hash       : {t_hash:.6f} s")


def demonstrar_desbalanceamento_bst(n=2000):
    print("\n=== DESBALANCEAMENTO BST ===")
    # Inserção ordenada → degenera em lista
    t = ArvoreBST()
    t0 = time.perf_counter()
    for i in range(n):
        t.inserir(i, chave=i)
    t_ins = time.perf_counter() - t0
    h_ord = t.altura()
    t0 = time.perf_counter()
    t.buscar(n - 1)
    t_busca_ord = time.perf_counter() - t0

    # Inserção aleatória → altura ~ log n
    t2 = ArvoreBST()
    dados = list(range(n))
    random.shuffle(dados)
    t0 = time.perf_counter()
    for i in dados:
        t2.inserir(i, chave=i)
    t_ins2 = time.perf_counter() - t0
    h_rnd = t2.altura()
    t0 = time.perf_counter()
    t2.buscar(n - 1)
    t_busca_rnd = time.perf_counter() - t0

    print(f"N = {n}")
    print(f"  Ordenado : altura={h_ord:4d}  inserir={t_ins:.4f}s  buscar={t_busca_ord:.6f}s")
    print(f"  Aleatório: altura={h_rnd:4d}  inserir={t_ins2:.4f}s  buscar={t_busca_rnd:.6f}s")
    print("  Conclusão: inserção ordenada degenera a BST (altura ~ n); aleatória ~ log n.")


if __name__ == "__main__":
    # Para entrega final use:
    # rodar_ordenacao(tamanhos=(1000, 10000, 50000))
    rodar_ordenacao(tamanhos=(1000, 5000, 10000))  # mais rápido no dia a dia
    rodar_buscas(10000)
    demonstrar_desbalanceamento_bst(2000)
    print("\nBenchmark concluído.")
