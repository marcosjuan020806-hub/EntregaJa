from dataclasses import dataclass
from typing import Tuple

from entregaja.tads.lista_simples import ListaSimples

@dataclass
class Restaurante:
    id: int
    nome: str
    bairro: str
    categoria: str
    avaliacao: float


@dataclass
class Produto:
    id: int
    restaurante_id: int
    nome: str
    descricao: str
    preco: float
    disponivel: bool = True


@dataclass
class Cliente:
    id: int
    nome: str
    bairro: str
    categorias_favoritas: Tuple[str, ...] = ()


@dataclass
class Entregador:
    id: int
    nome: str
    disponivel: bool = True


@dataclass
class Pedido:
    id: int
    cliente_id: int
    restaurante_id: int
    itens: ListaSimples  # lista encadeada simples com os itens
    valor_total: float
    prioridade: str = "normal"
    status: str = "Pendente"
    tempo_espera_min: int = 0
