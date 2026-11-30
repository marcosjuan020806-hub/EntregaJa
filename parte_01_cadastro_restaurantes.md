# Parte 01 — Cadastro de restaurantes

## Objetivo

Separar o gerenciamento de restaurantes em um módulo próprio da camada de aplicação. O serviço principal do delivery não precisa conhecer os detalhes internos de inclusão, alteração, exclusão e indexação por nome.

## Arquivos envolvidos

- `entregaja/dominio/modelos.py`: define o registro `Restaurante`.
- `entregaja/tads/vetor_registros.py`: armazena os registros em vetor de capacidade fixa.
- `entregaja/tads/arvore_bst.py`: implementa a árvore binária de busca usada como índice por nome.
- `entregaja/aplicacao/cadastro_restaurantes.py`: coordena as operações do cadastro e mantém o vetor e a BST sincronizados.
- `entregaja/aplicacao/servico_delivery.py`: utiliza o módulo de cadastro para atender os demais casos de uso.
- `entregaja/testes/test_cadastro_restaurantes.py`: verifica operações normais e condições de borda.

## Fluxo das camadas

```text
Menu do terminal
      |
      v
ServicoDelivery
      |
      v
CadastroRestaurantes
      |                 |
      v                 v
VetorRegistros       ArvoreBST
(registros por ID)   (índice por nome)
```

## Operações implementadas

| Operação | Método | Resultado |
|---|---|---|
| Cadastrar | `cadastrar(restaurante)` | Insere no vetor e na BST, rejeitando IDs e nomes repetidos. |
| Alterar | `alterar(restaurante)` | Atualiza o registro e troca a chave antiga pela nova na BST. |
| Excluir | `excluir(id)` | Retira o registro do vetor e o nome da BST. |
| Consultar ID | `buscar_por_id(id)` | Busca sequencial no vetor. |
| Consultar nome | `buscar_por_nome(nome)` | Busca pela chave na BST, sem diferenciar maiúsculas e minúsculas. |
| Autocompletar | `buscar_prefixo(prefixo)` | Percorre a BST em ordem e retorna nomes com o prefixo informado. |
| Listar | `listar()` | Percorre os registros na ordem de cadastro. |

## Pré-condições e validações

- A capacidade do vetor deve ser positiva.
- O ID e o nome devem ser únicos.
- Nome, bairro e categoria são obrigatórios.
- A avaliação deve estar entre 0 e 5.
- Não se cadastra um registro se o vetor estiver cheio.
- Não se altera nem exclui um ID inexistente.
- A exclusão pelo serviço principal é bloqueada quando existem produtos ou pedidos vinculados ao restaurante.

## Pós-condições

Depois de um cadastro bem-sucedido, o restaurante está no vetor e na BST. Depois de uma alteração, as duas estruturas apontam para o registro atualizado e a chave antiga deixa de existir. Depois de uma exclusão válida, o registro e seu índice são removidos.

## Complexidade esperada

Considere `n` registros no vetor e `h` como a altura da BST:

- Busca por ID no vetor: `O(n)`.
- Busca por nome na BST: `O(h)`, que é `O(log n)` em árvore equilibrada e pode chegar a `O(n)` no pior caso.
- Inserção no vetor: `O(1)` quando há espaço; inserção na BST: `O(h)`.
- Exclusão do vetor: `O(n)` devido ao deslocamento; exclusão da BST: `O(h)`.
- Busca por prefixo: `O(n)` no percurso em ordem, além do custo de comparar os prefixos.

## Testes

A nova suíte verifica cadastro, busca por ID e nome, IDs/nome duplicados, alteração que sincroniza o índice, exclusão, prefixo, avaliação inválida e vetor cheio. Para executar todos os testes, a partir da pasta raiz do projeto:

```bash
python -m unittest discover -s entregaja/testes -t . -v
```

## Como apresentar esta parte ao professor

1. Mostrar `dominio/modelos.py` e explicar que `Restaurante` é o registro.
2. Mostrar `tads/vetor_registros.py` e apontar o armazenamento de capacidade fixa.
3. Mostrar `tads/arvore_bst.py` e explicar que ela funciona como índice por nome.
4. Abrir `aplicacao/cadastro_restaurantes.py` e demonstrar como a camada de aplicação mantém as duas estruturas sincronizadas.
5. Mostrar os testes e executar o comando acima.

Esta é uma parte do projeto, não uma declaração de que o trabalho completo está finalizado. O benchmark completo, relatório definitivo e revisão oral dos demais módulos continuam sob responsabilidade da equipe.
