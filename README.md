# EntregaJá — Sistema de Triagem e Atendimento (Delivery)

Aplicativo em Python para a disciplina **Estrutura de Dados** (Trabalho Final — 3ª Avaliação).  
Tema adaptado: **Tema 5 — Triagem e atendimento** aplicado a um sistema fictício de delivery.

**Data de entrega:** 09/12/2026  
**Instituição:** UNI-CET — Coordenação de Engenharia de Computação com IA

---

## Visão geral

O **EntregaJá** simula o atendimento de pedidos de delivery com:

- Cadastro de restaurantes (vetor de registros + índices BST e Hash)
- Triagem automática de prioridade por interseção de conjuntos de categorias
- Itens de cada pedido guardados em lista encadeada simples
- Filas por nível de prioridade (alta / normal / baixa)
- Histórico navegável nos dois sentidos (lista dupla)
- Estorno do último atendimento (pilha)
- Roteamento entre bairros (grafo + BFS/DFS + matriz de distâncias)
- Slots de entregadores (lista estática de capacidade fixa)
- Ordenação e busca com benchmark
- Relatórios de tempo de espera (média, mediana, p90, p95) e alertas de atraso

Todos os dados são **fictícios**.

---

## Requisitos

- Python 3.10+
- `matplotlib` (apenas para o módulo de benchmark)

```bash
pip install -r requirements.txt
```

## Como executar

Na raiz do projeto:

```bash
python main.py
```

### No menu interativo

| Opção | Função |
| --- | --- |
| 1–5 | Cadastro e busca de restaurantes |
| 6–10 | Pedidos, filas, atendimento, estorno e histórico |
| 11–12 | Rotas (BFS) e alcance (DFS) |
| 13–14 | Demo de ordenação e buscas |
| 15 | Slots de entregadores |
| 16 | Carregar dados de demonstração |
| 17–18 | Relatórios complementares (média/mediana/percentis de espera e alertas) |
| 0 | Sair |

Para carregar um cenário pronto, escolha a opção 16.

## Estrutura do projeto

```
projeto/
├── main.py                      # Orquestra o menu e a execução
├── README.md
├── requirements.txt
├── dominio/                     # Camada de aplicação / regras de negócio
│   ├── modelos.py               # Dataclasses (Restaurante, Pedido, …)
│   ├── cadastro.py              # Cadastro de restaurantes
│   ├── pedidos.py               # Gerenciador de pedidos e triagem
│   └── estatisticas.py          # Mediana e percentis do tempo de espera
├── entregaja/
│   └── tads/                    # Tipos Abstratos de Dados implementados
│       ├── vetor_registros.py
│       ├── lista_estatica.py
│       ├── lista_simples.py
│       ├── lista_dupla.py
│       ├── pilha.py
│       ├── fila_prioridade.py
│       ├── matriz_distancias.py
│       ├── arvore_bst.py
│       ├── grafo.py
│       ├── tabela_hash.py
│       └── conjunto.py
├── algoritmos/
│   ├── ordenacao.py             # Bubble, Selection, Insertion, Quick, Merge
│   └── busca.py                 # Sequencial e binária
├── benchmark/
│   └── benchmark.py             # Medições + CSV + gráficos
├── testes/
│   └── test_tads.py             # Testes automatizados (unittest)
└── test_cadastro_restaurantes.py
```

## Mapeamento rápido das estruturas

| Item da ementa | Onde aparece no sistema |
| --- | --- |
| Vetor de registros (1.4) | Cadastro de restaurantes |
| Lista estática (1.5) | Slots de entregadores (capacidade 8) |
| Matriz (1.2) | Matriz de distâncias entre bairros |
| Lista encadeada simples | Itens de um pedido (`pedido.itens`) |
| Lista dupla (2.3) | Histórico de atendimentos (ida e volta) |
| Pilha (2.4) | Estorno do último atendimento |
| Fila (2.4) | Filas por prioridade (alta / normal / baixa) |
| BST (2.5) | Índice de restaurantes por nome + listagem em-ordem |
| Grafo + BFS/DFS (2.5) | Rede de bairros; rota com menos paradas; alcance |
| Ordenação (3.1 e 3.2) | Ordenação do cadastro + módulo benchmark |
| Busca e hash (3.3) | Hash por ID; sequencial/binária; comparação com BST |
| Conjunto (3.4) | Categorias do pedido × perfis de triagem |
| IA / Ciência de Dados (3.5) | Triagem por interseção de conjuntos + estatísticas de espera |

## Funcionalidades complementares implementadas

- Relatório de tempo de espera por prioridade: média, mediana, percentil 90 e percentil 95 (opção 17)
- Alerta de pedidos acima do limite de espera (opção 18)

## Testes

```bash
python -m unittest testes.test_tads -v
python -m unittest test_cadastro_restaurantes -v
```

## Benchmark

### Execução completa (1.000 / 10.000 / 50.000 elementos)

```bash
python benchmark/benchmark.py
```

### Modo rápido (para verificação)

```bash
python benchmark/benchmark.py --rapido
```

Arquivos gerados em `benchmark/`:

- `resultados_ordenacao.csv`, `grafico_aleatorio.png`, `grafico_ordenado.png`, `grafico_inverso.png`
- `resultados_buscas.csv`, `grafico_buscas.png`

## Uso de ferramentas de IA

O apoio de ferramentas de IA foi utilizado em apoio à escrita de documentação, organização de módulos e revisão de pré/pós-condições.

## Autores

Emanoel Cesar Guimarães Araujo  
Marcos Juan  
João Luis  
Lucas Eduardo
