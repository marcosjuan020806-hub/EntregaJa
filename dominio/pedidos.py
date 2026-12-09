from entregaja.tads.fila_prioridade import FilaPrioridade
from entregaja.tads.pilha import Pilha
from entregaja.tads.lista_dupla import ListaDupla
from entregaja.tads.lista_simples import ListaSimples
from entregaja.tads.conjunto import Conjunto
from dominio.modelos import Pedido
from dominio.estatisticas import mediana, percentil


# Perfis de triagem: interseção de categorias → prioridade sugerida
PERFIS_TRIAGEM = {
    "alta": Conjunto(["urgente", "medicamento", "hospitalar", "gelado"]),
    "normal": Conjunto(["lanche", "refeicao", "bebida", "mercado"]),
    "baixa": Conjunto(["doce", "sobremesa", "brinquedo", "outro"]),
}


class GerenciadorPedidos:
    """
    Filas por prioridade, pilha de estorno, histórico (lista dupla),
    itens do pedido (lista simples) e triagem por conjuntos.
    Complementares:
      1) tempo de espera por prioridade (média, mediana, p90, p95)
      2) alerta de pedidos acima do limite de espera
    """

    def __init__(self):
        self.filas = FilaPrioridade()
        self.estorno = Pilha()  # último atendimento / status
        self.historico = ListaDupla()  # navegável nos dois sentidos
        self._pedidos = {}  # id -> Pedido (acesso rápido interno)
        self._proximo_id = 1

    def sugerir_prioridade(self, categorias):
        """
        Triagem (item 3.5): interseção do conjunto de categorias
        com os perfis; maior sobreposição ganha. Empate: alta > normal > baixa.
        """
        atual = Conjunto(categorias)
        melhor = "normal"
        melhor_score = -1
        for prioridade in ("alta", "normal", "baixa"):
            inter = atual.intersecao(PERFIS_TRIAGEM[prioridade])
            score = inter.quantidade()
            if score > melhor_score:
                melhor_score = score
                melhor = prioridade
        return melhor

    def registrar_pedido(
        self,
        cliente_id: int,
        restaurante_id: int,
        itens,
        valor_total: float,
        prioridade: str = None,
        categorias=None,
        tempo_espera_min: int = 0,
    ) -> Pedido:
        """
        Cria pedido, define prioridade (manual ou por triagem) e enfileira.
        itens: lista/tupla de strings; cada item é inserido em uma
        ListaSimples, que fica guardada em pedido.itens.
        """
        if categorias and prioridade is None:
            prioridade = self.sugerir_prioridade(categorias)
        if prioridade is None:
            prioridade = "normal"
        prioridade = prioridade.lower()
        if prioridade not in ("alta", "normal", "baixa"):
            raise ValueError("Prioridade inválida.")

        lista_itens = ListaSimples()
        for item in itens:
            lista_itens.inserir_fim(item)

        pedido = Pedido(
            id=self._proximo_id,
            cliente_id=cliente_id,
            restaurante_id=restaurante_id,
            itens=lista_itens,
            valor_total=valor_total,
            prioridade=prioridade,
            status="Pendente",
            tempo_espera_min=tempo_espera_min,
        )
        self._proximo_id += 1
        self._pedidos[pedido.id] = pedido
        self.filas.inserir(pedido, prioridade)
        return pedido

    def atender_proximo(self):
        """
        Desenfileira o de maior prioridade, marca como Atendido,
        guarda na pilha de estorno e no histórico.
        """
        pedido = self.filas.remover_proximo()
        if pedido is None:
            return None
        pedido.status = "Atendido"
        self.estorno.empilhar(pedido)
        self.historico.inserir_fim(pedido)
        return pedido

    def desfazer_ultimo_atendimento(self):
        """
        Pilha de estorno: desfaz o último atendimento
        (volta status para Pendente e reenfileira).
        """
        pedido = self.estorno.desempilhar()
        if pedido is None:
            return None
        pedido.status = "Pendente"
        self.filas.inserir(pedido, pedido.prioridade)
        return pedido

    def itens_do_pedido(self, pedido_id):
        """Retorna os itens (na ordem de inserção) ou None se o pedido não existe."""
        pedido = self._pedidos.get(pedido_id)
        if pedido is None:
            return None
        return pedido.itens.listar()

    def adicionar_item(self, pedido_id, item):
        """Insere um item no fim da lista do pedido. False se o pedido não existe."""
        pedido = self._pedidos.get(pedido_id)
        if pedido is None:
            return False
        pedido.itens.inserir_fim(item)
        return True

    def remover_item(self, pedido_id, item):
        """Remove a 1ª ocorrência do item. False se o pedido ou o item não existem."""
        pedido = self._pedidos.get(pedido_id)
        if pedido is None:
            return False
        return pedido.itens.remover(item)

    def listar_fila(self):
        return self.filas.listar()

    def listar_historico(self):
        return self.historico.listar()

    def listar_historico_reverso(self):
        """Do mais recente ao mais antigo (lista dupla)."""
        if hasattr(self.historico, "listar_reverso"):
            return self.historico.listar_reverso()
        # fallback se a lista dupla só tiver listar
        dados = self.historico.listar()
        return list(reversed(dados))

    # ----- Complementar 1: tempo de espera por prioridade -----

    def tempo_medio_por_prioridade(self):
        """
        Retorna dict: prioridade -> (media_minutos, quantidade).
        Considera pedidos ainda na fila + já atendidos no histórico.
        """
        somas = {"alta": 0, "normal": 0, "baixa": 0}
        contagens = {"alta": 0, "normal": 0, "baixa": 0}

        for p in self.filas.listar():
            pri = p.prioridade
            somas[pri] = somas.get(pri, 0) + p.tempo_espera_min
            contagens[pri] = contagens.get(pri, 0) + 1

        for p in self.historico.listar():
            pri = p.prioridade
            somas[pri] = somas.get(pri, 0) + p.tempo_espera_min
            contagens[pri] = contagens.get(pri, 0) + 1

        resultado = {}
        total_soma = 0
        total_n = 0
        for pri in ("alta", "normal", "baixa"):
            n = contagens[pri]
            if n > 0:
                media = somas[pri] / n
            else:
                media = 0.0
            resultado[pri] = (media, n)
            total_soma += somas[pri]
            total_n += n
        resultado["geral"] = (total_soma / total_n if total_n else 0.0, total_n)
        return resultado

    def estatisticas_espera(self):
        """
        Retorna dict: prioridade -> (n, media, mediana, p90, p95).
        Inclui as chaves "alta", "normal", "baixa" e "geral".
        Considera pedidos na fila + já atendidos (histórico).
        """
        esperas = {"alta": [], "normal": [], "baixa": [], "geral": []}

        for p in self.filas.listar():
            esperas[p.prioridade].append(p.tempo_espera_min)
            esperas["geral"].append(p.tempo_espera_min)

        for p in self.historico.listar():
            esperas[p.prioridade].append(p.tempo_espera_min)
            esperas["geral"].append(p.tempo_espera_min)

        resultado = {}
        for chave, valores in esperas.items():
            n = len(valores)
            media = sum(valores) / n if n else 0.0
            resultado[chave] = (
                n,
                media,
                mediana(valores),
                percentil(valores, 90),
                percentil(valores, 95),
            )
        return resultado

    # ----- Complementar 2: alerta acima do limite -----

    def pedidos_acima_do_limite(self, limite_minutos: int = 15):
        """Pedidos ainda na fila com tempo_espera_min > limite."""
        alertas = []
        for p in self.filas.listar():
            if p.tempo_espera_min > limite_minutos:
                alertas.append(p)
        return alertas

    def relatorio_espera(self, limite_minutos: int = 15):
        """Imprime as duas complementares (útil no menu)."""
        print("=== Tempo de espera por prioridade ===")
        medias = self.tempo_medio_por_prioridade()
        stats = self.estatisticas_espera()
        for pri in ("alta", "normal", "baixa", "geral"):
            n, media, med, p90, p95 = stats[pri]
            print(
                f"  {pri:8s} n={n:3d} | média={media:6.1f} | "
                f"mediana={med:6.1f} | p90={p90:6.1f} | p95={p95:6.1f} min"
            )

        print(f"\n=== Pedidos com espera > {limite_minutos} min ===")
        alertas = self.pedidos_acima_do_limite(limite_minutos)
        if not alertas:
            print("  Nenhum pedido acima do limite.")
        else:
            for p in alertas:
                print(
                    f"  ⚠ Pedido {p.id} | {p.prioridade} | {p.status} | "
                    f"{p.tempo_espera_min} min | valor R$ {p.valor_total:.2f}"
                )
        return medias, alertas
