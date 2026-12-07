
from dataclasses import dataclass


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
class Pedido:
    id: int
    restaurante_id: int
    produtos: tuple
    valor_total: float
    status: str = "Pendente"
