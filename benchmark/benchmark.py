
"""
Benchmark de ordenação, buscas e desbalanceamento da BST.

Execução completa:
    python benchmark/benchmark.py

Execução reduzida para testes:
    python benchmark/benchmark.py --rapido

A execução completa utiliza:
    1.000, 10.000 e 50.000 elementos.

Os resultados são salvos em:
    benchmark/resultados_ordenacao.csv
    benchmark/grafico_aleatorio.png
    benchmark/grafico_ordenado.png
    benchmark/grafico_inverso.png
    benchmark/resultados_buscas.csv
    benchmark/grafico_buscas.png
"""

import csv
import random
import time
import sys
import os
import argparse


RAIZ_PROJETO = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, RAIZ_PROJETO)

from algoritmos.ordenacao import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    quick_sort,
    merge_sort,
)

from algoritmos.busca import (
    busca_sequencial,
    busca_binaria,
)

from entregaja.tads.arvore_bst import ArvoreBST
from entregaja.tads.tabela_hash import TabelaHash


PASTA_BENCHMARK = os.path.dirname(os.path.abspath(__file__))


def medir(fn, dados, key=lambda x: x):
    """
    Mede o tempo de execução de um algoritmo.

    A cópia dos dados é preparada antes da medição.
    Retorna o tempo e o resultado produzido.
    """

    copia = list(dados)

    inicio = time.perf_counter()
    resultado = fn(copia, key=key)
    fim = time.perf_counter()

    return fim - inicio, resultado


def criar_cenarios(tamanho):
    """
    Cria três conjuntos de dados:
    - aleatório;
    - ordenado;
    - ordem inversa.
    """

    ordenado = list(range(tamanho))

    aleatorio = ordenado[:]
    random.shuffle(aleatorio)

    inverso = list(range(tamanho - 1, -1, -1))

    return {
        "aleatorio": aleatorio,
        "ordenado": ordenado,
        "inverso": inverso,
    }


def resultado_ordenado(resultado):
    """Confere se os valores retornados estão em ordem crescente."""

    for i in range(1, len(resultado)):
        if resultado[i - 1] > resultado[i]:
            return False

    return True


def salvar_csv(resultados):
    """Salva os resultados completos em um arquivo CSV."""

    caminho = os.path.join(
        PASTA_BENCHMARK,
        "resultados_ordenacao.csv"
    )

    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)

        escritor.writerow([
            "Algoritmo",
            "Quantidade",
            "Cenario",
            "Tempo_segundos"
        ])

        for resultado in resultados:
            escritor.writerow([
                resultado["algoritmo"],
                resultado["quantidade"],
                resultado["cenario"],
                f'{resultado["tempo"]:.8f}'
            ])

    print(f"\nCSV salvo em: {caminho}")


def gerar_graficos(resultados):
    """
    Gera um gráfico para cada cenário de ordenação.

    Requer matplotlib instalado no ambiente Python.
    """

    try:
        import matplotlib.pyplot as plt

    except ImportError:
        print(
            "\nERRO: matplotlib não está instalado."
            "\nInstale com: python -m pip install -r requirements.txt"
        )
        return

    cenarios = (
        "aleatorio",
        "ordenado",
        "inverso"
    )

    algoritmos = (
        "Bubble",
        "Selection",
        "Insertion",
        "Quick",
        "Merge"
    )

    for cenario in cenarios:
        plt.figure(figsize=(10, 6))

        for algoritmo in algoritmos:
            pontos_x = []
            pontos_y = []

            for resultado in resultados:
                if (
                    resultado["algoritmo"] == algoritmo
                    and resultado["cenario"] == cenario
                ):
                    pontos_x.append(resultado["quantidade"])
                    pontos_y.append(resultado["tempo"])

            if pontos_x:
                plt.plot(
                    pontos_x,
                    pontos_y,
                    marker="o",
                    label=algoritmo
                )

        plt.title(
            f"Desempenho dos algoritmos - {cenario}"
        )

        plt.xlabel("Quantidade de elementos")
        plt.ylabel("Tempo (segundos)")

        plt.xscale("log")
        plt.yscale("log")

        plt.legend()
        plt.grid(True)

        nome_arquivo = f"grafico_{cenario}.png"

        caminho = os.path.join(
            PASTA_BENCHMARK,
            nome_arquivo
        )

        plt.tight_layout()
        plt.savefig(caminho, dpi=150)
        plt.close()

        print(f"Gráfico salvo em: {caminho}")


def rodar_ordenacao(tamanhos=(1000, 10000, 50000)):
    """Executa os cinco algoritmos nos três cenários."""

    algoritmos = [
        ("Bubble", bubble_sort),
        ("Selection", selection_sort),
        ("Insertion", insertion_sort),
        ("Quick", quick_sort),
        ("Merge", merge_sort),
    ]

    resultados = []

    print("\n=== BENCHMARK DE ORDENAÇÃO ===")
    print("Todos os cinco algoritmos serão executados.")
    print("Os tempos são apresentados em segundos.\n")

    for tamanho in tamanhos:
        print(f"\nQuantidade de elementos: {tamanho}")

        cenarios = criar_cenarios(tamanho)

        for nome, funcao in algoritmos:
            print(f"\nAlgoritmo: {nome}")

            for nome_cenario, dados in cenarios.items():
                tempo, resultado = medir(funcao, dados)

                if not resultado_ordenado(resultado):
                    raise RuntimeError(
                        f"{nome} produziu resultado incorreto "
                        f"no cenário {nome_cenario}, N={tamanho}."
                    )

                registro = {
                    "algoritmo": nome,
                    "quantidade": tamanho,
                    "cenario": nome_cenario,
                    "tempo": tempo,
                }

                resultados.append(registro)

                print(
                    f"  {nome_cenario:12s}: "
                    f"{tempo:.6f} segundos"
                )

    print("\n=== RESUMO DOS RESULTADOS ===")

    print(
        f"{'Algoritmo':12s} "
        f"{'N':>8s} "
        f"{'Aleatório':>14s} "
        f"{'Ordenado':>14s} "
        f"{'Inverso':>14s}"
    )

    for tamanho in tamanhos:
        for nome, _ in algoritmos:
            tempos = {}

            for resultado in resultados:
                if (
                    resultado["quantidade"] == tamanho
                    and resultado["algoritmo"] == nome
                ):
                    tempos[resultado["cenario"]] = (
                        resultado["tempo"]
                    )

            print(
                f"{nome:12s} "
                f"{tamanho:8d} "
                f"{tempos['aleatorio']:14.6f} "
                f"{tempos['ordenado']:14.6f} "
                f"{tempos['inverso']:14.6f}"
            )

    salvar_csv(resultados)
    gerar_graficos(resultados)

    return resultados


def salvar_csv_buscas(resultados):
    """Salva os resultados das buscas em CSV."""

    caminho = os.path.join(PASTA_BENCHMARK, "resultados_buscas.csv")

    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)

        escritor.writerow([
            "Metodo",
            "Quantidade",
            "Repeticoes",
            "Tempo_medio_segundos"
        ])

        for r in resultados:
            escritor.writerow([
                r["metodo"],
                r["quantidade"],
                r["repeticoes"],
                f'{r["tempo_medio"]:.10f}'
            ])

    print(f"\nCSV salvo em: {caminho}")


def gerar_grafico_buscas(resultados):
    """Gera o gráfico comparando os quatro métodos de busca."""

    try:
        import matplotlib.pyplot as plt

    except ImportError:
        print(
            "\nERRO: matplotlib não está instalado."
            "\nInstale com: python -m pip install -r requirements.txt"
        )
        return

    metodos = ("Sequencial", "Binaria", "BST", "Hash")

    plt.figure(figsize=(10, 6))

    for metodo in metodos:
        pontos_x = []
        pontos_y = []

        for r in resultados:
            if r["metodo"] == metodo:
                pontos_x.append(r["quantidade"])
                pontos_y.append(r["tempo_medio"])

        if pontos_x:
            plt.plot(pontos_x, pontos_y, marker="o", label=metodo)

    plt.title("Tempo médio por busca")
    plt.xlabel("Quantidade de elementos")
    plt.ylabel("Tempo médio por busca (segundos)")
    plt.xscale("log")
    plt.yscale("log")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    caminho = os.path.join(PASTA_BENCHMARK, "grafico_buscas.png")
    plt.savefig(caminho, dpi=150)
    plt.close()

    print(f"Gráfico salvo em: {caminho}")


def rodar_buscas(tamanhos=(1000, 10000, 50000), repeticoes=200):
    """
    Compara busca sequencial, binária, BST e tabela hash.

    Para cada tamanho, sorteia 'repeticoes' alvos existentes e mede
    o tempo médio por busca (uma única busca é rápida demais e gera
    medições ruidosas). A construção das estruturas e a ordenação
    prévia da busca binária não entram na medição.
    """

    print("\n=== BENCHMARK DE BUSCAS ===")
    print(f"Tempo médio de {repeticoes} buscas por método.\n")

    resultados = []

    for n in tamanhos:
        dados = list(range(n))
        random.shuffle(dados)

        ordenados = list(range(n))

        bst = ArvoreBST()
        for valor in dados:
            bst.inserir(valor, chave=valor)

        tabela = TabelaHash(capacidade=max(97, n // 2 * 2 + 1))
        for valor in dados:
            tabela.inserir(valor, valor)

        alvos = [random.randrange(n) for _ in range(repeticoes)]

        metodos = (
            ("Sequencial", lambda a: busca_sequencial(dados, a)),
            ("Binaria", lambda a: busca_binaria(ordenados, a)),
            ("BST", bst.buscar),
            ("Hash", tabela.buscar),
        )

        print(f"Quantidade de elementos: {n}")

        for nome, buscar in metodos:
            inicio = time.perf_counter()

            for alvo in alvos:
                if buscar(alvo) is None:
                    raise RuntimeError(
                        f"{nome} não encontrou {alvo} (N={n})."
                    )

            tempo_medio = (time.perf_counter() - inicio) / repeticoes

            resultados.append({
                "metodo": nome,
                "quantidade": n,
                "repeticoes": repeticoes,
                "tempo_medio": tempo_medio,
            })

            print(f"  {nome:11s}: {tempo_medio:.10f} s/busca")

        print()

    salvar_csv_buscas(resultados)
    gerar_grafico_buscas(resultados)

    return resultados


def demonstrar_desbalanceamento_bst(n=2000):
    """
    Compara BST construída com dados ordenados e aleatórios.

    Mede altura, tempo de inserção e tempo de busca.
    """

    print("\n=== DESBALANCEAMENTO DA BST ===")

    arvore_ordenada = ArvoreBST()

    inicio = time.perf_counter()

    for i in range(n):
        arvore_ordenada.inserir(i, chave=i)

    tempo_insercao_ordenada = time.perf_counter() - inicio

    altura_ordenada = arvore_ordenada.altura()

    inicio = time.perf_counter()
    arvore_ordenada.buscar(n - 1)
    tempo_busca_ordenada = time.perf_counter() - inicio

    arvore_aleatoria = ArvoreBST()

    dados = list(range(n))
    random.shuffle(dados)

    inicio = time.perf_counter()

    for valor in dados:
        arvore_aleatoria.inserir(valor, chave=valor)

    tempo_insercao_aleatoria = time.perf_counter() - inicio

    altura_aleatoria = arvore_aleatoria.altura()

    inicio = time.perf_counter()
    arvore_aleatoria.buscar(n - 1)
    tempo_busca_aleatoria = time.perf_counter() - inicio

    print(f"\nQuantidade de elementos: {n}")

    print(
        f"Ordenada: altura={altura_ordenada} | "
        f"inserção={tempo_insercao_ordenada:.6f}s | "
        f"busca={tempo_busca_ordenada:.8f}s"
    )

    print(
        f"Aleatória: altura={altura_aleatoria} | "
        f"inserção={tempo_insercao_aleatoria:.6f}s | "
        f"busca={tempo_busca_aleatoria:.8f}s"
    )

    print(
        "\nConclusão: a inserção ordenada pode transformar "
        "a BST em uma estrutura degenerada, aumentando sua altura "
        "e o custo das operações."
    )


def main():
    """Controla a execução do benchmark."""

    parser = argparse.ArgumentParser(
        description="Benchmark do projeto EntregaJá."
    )

    parser.add_argument(
        "--rapido",
        action="store_true",
        help="Executa testes menores para validar o benchmark."
    )

    argumentos = parser.parse_args()

    random.seed(42)  # resultados reprodutíveis

    if argumentos.rapido:
        tamanhos = (100, 500, 1000)
        print("\nMODO RÁPIDO: tamanhos reduzidos para validação.")

    else:
        tamanhos = (1000, 10000, 50000)
        print("\nMODO COMPLETO: todos os tamanhos exigidos.")

    rodar_ordenacao(tamanhos)
    rodar_buscas(tamanhos)
    demonstrar_desbalanceamento_bst(2000)

    print("\nBenchmark concluído.")


if __name__ == "__main__":
    main()
