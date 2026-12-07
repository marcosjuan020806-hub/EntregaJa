"""TADs do EntregaJá — importe o que já existe; o resto será adicionado aos poucos."""

from .vetor_registros import VetorRegistros
from .lista_estatica import ListaEstatica
from .lista_simples import No, ListaSimples
from .lista_dupla import NoDuplo, ListaDupla
from .pilha import Pilha
from .fila_prioridade import Fila, FilaPrioridade
from .matriz_distancias import MatrizDistancias

__all__ = [
    "VetorRegistros",
    "ListaEstatica",
    "No",
    "ListaSimples",
    "NoDuplo",
    "ListaDupla",
    "Pilha",
    "Fila",
    "FilaPrioridade",
    "MatrizDistancias",
]
