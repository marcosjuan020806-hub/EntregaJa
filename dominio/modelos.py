
from dataclasses import dataclass


# Modelo de Restaurante
@dataclass
class Restaurante:
    id: int
    nome: str
    bairro: str
    categoria: str
    avaliacao: float


# Modelo de Produto
@dataclass
class Produto:
    id: int
    restaurante_id: int
    nome: str
    descricao: str
    preco: float
    disponivel: bool = True


# Modelo de Pedido
@dataclass
class Pedido:
    id: int
    restaurante_id: int
    produtos: tuple
    valor_total: float
    status: str = "Pendente"
