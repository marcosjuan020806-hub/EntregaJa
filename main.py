
"""
EntregaJá — sistema de atendimento delivery (Tema 5 adaptado).
Menu principal: cadastro, pedidos, filas, rotas, estatísticas e complementares.
"""

from dominio.modelos import Restaurante, Pedido
from dominio.cadastro import CadastroRestaurantes
from dominio.pedidos import GerenciadorPedidos
from entregaja.tads.grafo import Grafo
from entregaja.tads.lista_estatica import ListaEstatica
from entregaja.tads.matriz_distancias import MatrizDistancias

from algoritmos.ordenacao import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    quick_sort,
    merge_sort,
)

from algoritmos.busca import busca_sequencial, busca_binaria


def carregar_demo(cadastro, pedidos, grafo, slots, matriz):
    """Dados fictícios para demonstração rápida."""

    restaurantes = [
        Restaurante(1, "Pizza da Praça", "Centro", "lanche", 4.5),
        Restaurante(2, "Burger House", "Jardins", "lanche", 4.2),
        Restaurante(3, "Farmácia Rápida", "Centro", "medicamento", 4.8),
        Restaurante(4, "Doces da Vovó", "Bela Vista", "doce", 4.0),
        Restaurante(5, "Mercado Bom Preço", "Jardins", "mercado", 3.9),
    ]

    for r in restaurantes:
        try:
            cadastro.cadastrar(r)
        except Exception:
            pass

    pedidos.registrar_pedido(
        1, 3, ["dipirona", "máscara"], 25.0,
        categorias=["medicamento", "urgente"],
        tempo_espera_min=5
    )

    pedidos.registrar_pedido(
        2, 1, ["pizza calabresa"], 48.0,
        categorias=["lanche"],
        tempo_espera_min=18
    )

    pedidos.registrar_pedido(
        3, 4, ["brigadeiro"], 12.0,
        categorias=["doce"],
        tempo_espera_min=25
    )

    pedidos.registrar_pedido(
        4, 2, ["x-burger"], 32.0,
        categorias=["lanche"],
        tempo_espera_min=10
    )

    bairros = ("Centro", "Jardins", "Bela Vista", "Mooca", "Santana")

    for bairro in bairros:
        grafo.adicionar_vertice(bairro)

    # Cadastro das conexões no grafo.
    grafo.adicionar_aresta("Centro", "Jardins", 2)
    grafo.adicionar_aresta("Centro", "Bela Vista", 1.5)
    grafo.adicionar_aresta("Jardins", "Santana", 3)
    grafo.adicionar_aresta("Bela Vista", "Mooca", 2)
    grafo.adicionar_aresta("Mooca", "Santana", 2.5)

    # Cadastro das mesmas distâncias na matriz.
    matriz.definir_distancia(
        matriz.bairros.index("Centro"),
        matriz.bairros.index("Jardins"),
        2
    )

    matriz.definir_distancia(
        matriz.bairros.index("Centro"),
        matriz.bairros.index("Bela Vista"),
        1.5
    )

    matriz.definir_distancia(
        matriz.bairros.index("Jardins"),
        matriz.bairros.index("Santana"),
        3
    )

    matriz.definir_distancia(
        matriz.bairros.index("Bela Vista"),
        matriz.bairros.index("Mooca"),
        2
    )

    matriz.definir_distancia(
        matriz.bairros.index("Mooca"),
        matriz.bairros.index("Santana"),
        2.5
    )

    for i, nome in enumerate(
        ["Entregador A", "Entregador B", "Entregador C"]
    ):
        try:
            slots.inserir({
                "id": i + 1,
                "nome": nome,
                "livre": True
            })
        except Exception:
            pass


def menu():
    print(
        """
======== EntregaJá ========
 1) Cadastrar restaurante
 2) Listar restaurantes
 3) Listar restaurantes (ordem alfabética / BST)
 4) Buscar restaurante por nome
 5) Buscar restaurante por ID (hash)
 6) Registrar pedido (com triagem)
 7) Listar fila de pedidos
 8) Atender próximo pedido
 9) Desfazer último atendimento (pilha)
10) Histórico de atendimentos
11) Rota entre bairros (BFS + matriz de distâncias)
12) Verificar alcance (DFS)
13) Ordenar restaurantes (demo)
14) Busca sequencial / binária (demo)
15) Slots de entregadores (lista estática)
16) Carregar dados de demonstração
17) Relatório: tempo de espera (média, mediana, p90, p95)
18) Alerta: pedidos acima do limite de espera
 0) Sair
"""
    )


def main():
    cadastro = CadastroRestaurantes(capacidade=100)
    pedidos = GerenciadorPedidos()
    grafo = Grafo()

    bairros = ("Centro", "Jardins", "Bela Vista", "Mooca", "Santana")
    matriz = MatrizDistancias(bairros)

    slots = ListaEstatica(capacidade=8)

    while True:
        menu()
        op = input("Opção: ").strip()

        try:
            if op == "0":
                print("Encerrando.")
                break

            elif op == "1":
                rid = int(input("ID: "))
                nome = input("Nome: ")
                bairro = input("Bairro: ")
                cat = input("Categoria: ")
                av = float(input("Avaliação (0-5): "))

                cadastro.cadastrar(
                    Restaurante(rid, nome, bairro, cat, av)
                )

                print("Cadastrado.")

            elif op == "2":
                for r in cadastro.listar():
                    print(
                        f"  [{r.id}] {r.nome} | {r.bairro} | "
                        f"{r.categoria} | ★{r.avaliacao}"
                    )

            elif op == "3":
                for r in cadastro.listar_em_ordem():
                    print(f"  [{r.id}] {r.nome}")

            elif op == "4":
                nome = input("Nome: ")
                r = cadastro.buscar_por_nome(nome)
                print(r if r else "Não encontrado.")

            elif op == "5":
                rid = int(input("ID: "))
                r = cadastro.buscar_por_id(rid)
                print(r if r else "Não encontrado.")

            elif op == "6":
                cid = int(input("Cliente ID: "))
                rid = int(input("Restaurante ID: "))

                itens = [
                    x.strip()
                    for x in input("Itens (vírgula): ").split(",")
                    if x.strip()
                ]

                valor = float(input("Valor total: "))

                cats = [
                    x.strip()
                    for x in input(
                        "Categorias (vírgula, p/ triagem): "
                    ).split(",")
                    if x.strip()
                ]

                espera = int(
                    input("Tempo de espera (min) já decorrido: ") or "0"
                )

                p = pedidos.registrar_pedido(
                    cid,
                    rid,
                    itens,
                    valor,
                    categorias=cats or None,
                    tempo_espera_min=espera
                )

                print(
                    f"Pedido {p.id} registrado com prioridade "
                    f"'{p.prioridade}'."
                )

            elif op == "7":
                fila = pedidos.listar_fila()

                if not fila:
                    print("Fila vazia.")

                for p in fila:
                    print(
                        f"  #{p.id} | {p.prioridade:6s} | "
                        f"espera {p.tempo_espera_min} min | "
                        f"R$ {p.valor_total:.2f} | "
                        f"{p.itens.quantidade()} item(ns): "
                        f"{', '.join(p.itens.listar())}"
                    )

            elif op == "8":
                p = pedidos.atender_proximo()
                print(
                    f"Atendido: {p}"
                    if p else "Nenhum pedido na fila."
                )

            elif op == "9":
                p = pedidos.desfazer_ultimo_atendimento()

                print(
                    f"Estornado: pedido {p.id}"
                    if p else "Nada para desfazer."
                )

            elif op == "10":
                print("-- do mais antigo ao mais recente --")

                for p in pedidos.listar_historico():
                    print(f"  #{p.id} | {p.status} | {p.prioridade}")

                print("-- reverso --")

                for p in pedidos.listar_historico_reverso():
                    print(f"  #{p.id} | {p.status} | {p.prioridade}")

            elif op == "11":
                origem_digitada = input("Bairro origem: ").strip()
                destino_digitado = input("Bairro destino: ").strip()

                # Recupera os nomes oficiais dos bairros,
                # ignorando diferenças entre maiúsculas e minúsculas.
                origem = None
                destino = None

                for bairro in matriz.bairros:
                    if bairro.casefold() == origem_digitada.casefold():
                        origem = bairro

                    if bairro.casefold() == destino_digitado.casefold():
                        destino = bairro

                if origem is None or destino is None:
                    print("Bairro não encontrado na matriz de distâncias.")
                    continue

                caminho = grafo.bfs(origem, destino)

                if not caminho:
                    print("Sem caminho disponível.")
                    continue

                print("Caminho:", " -> ".join(caminho))

                distancia_total = 0.0

                for i in range(len(caminho) - 1):
                    origem_indice = matriz.bairros.index(caminho[i])
                    destino_indice = matriz.bairros.index(caminho[i + 1])

                    distancia = matriz.obter_distancia(
                        origem_indice,
                        destino_indice
                    )

                    if distancia <= 0:
                        raise ValueError(
                            "Distância não cadastrada entre "
                            f"{caminho[i]} e {caminho[i + 1]}."
                        )

                    distancia_total += distancia

                print(
                    f"Distância total da rota: "
                    f"{distancia_total:.1f} km"
                )


            elif op == "12":
                origem = input("Origem: ").strip()
                destino = input("Destino: ").strip()

                print(
                    "Alcançável:"
                    if grafo.dfs(origem, destino)
                    else "Não alcançável."
                )

            elif op == "13":
                lista = list(cadastro.listar())

                if not lista:
                    print("Cadastro vazio. Use a opção 16.")
                    continue

                print(
                    "1 Bubble  2 Selection  3 Insertion "
                    "4 Quick  5 Merge"
                )

                alg = input("Algoritmo: ").strip()

                print("Campo: 1 nome  2 avaliacao")
                campo = input("Campo: ").strip()

                key = (
                    lambda r: r.nome.casefold()
                ) if campo != "2" else (
                    lambda r: r.avaliacao
                )

                funcs = {
                    "1": bubble_sort,
                    "2": selection_sort,
                    "3": insertion_sort,
                    "4": quick_sort,
                    "5": merge_sort,
                }

                fn = funcs.get(alg, quick_sort)
                ordenada = fn(lista, key=key)

                for r in ordenada:
                    print(f"  {r.nome} | ★{r.avaliacao}")

            elif op == "14":
                lista = list(cadastro.listar())

                if not lista:
                    print("Cadastro vazio.")
                    continue

                nome = input("Nome a buscar: ").strip()

                seq = busca_sequencial(
                    lista,
                    nome.casefold(),
                    key=lambda r: r.nome.casefold()
                )

                print("Sequencial:", seq)

                ordenada = quick_sort(
                    lista,
                    key=lambda r: r.nome.casefold()
                )

                bin_ = busca_binaria(
                    ordenada,
                    nome.casefold(),
                    key=lambda r: r.nome.casefold()
                )

                print("Binária:", bin_)

            elif op == "15":
                print(
                    f"Slots ({slots.quantidade()}/{slots.capacidade}):"
                )

                for i, s in enumerate(slots.listar()):
                    print(f"  [{i}] {s}")

            elif op == "16":
                carregar_demo(
                    cadastro,
                    pedidos,
                    grafo,
                    slots,
                    matriz
                )

                print("Demo carregada.")

            elif op == "17":
                stats = pedidos.estatisticas_espera()

                print(
                    "=== Tempo de espera por prioridade ==="
                )

                for pri in ("alta", "normal", "baixa", "geral"):
                    n, media, med, p90, p95 = stats[pri]

                    print(
                        f"  {pri:8s} n={n:3d} | média={media:6.1f} | "
                        f"mediana={med:6.1f} | p90={p90:6.1f} | "
                        f"p95={p95:6.1f} min"
                    )

            elif op == "18":
                limite = input("Limite em minutos [15]: ").strip()
                limite = int(limite) if limite else 15

                alertas = pedidos.pedidos_acima_do_limite(limite)

                print(
                    f"=== Pedidos com espera > {limite} min ==="
                )

                if not alertas:
                    print("  Nenhum.")

                for p in alertas:
                    print(
                        f"  ⚠ #{p.id} | {p.prioridade} | {p.status} | "
                        f"{p.tempo_espera_min} min | "
                        f"R$ {p.valor_total:.2f}"
                    )

            else:
                print("Opção inválida.")

        except Exception as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    main()
