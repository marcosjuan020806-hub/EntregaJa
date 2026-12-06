from entregaja.dominio.modelos import Restaurante
from entregaja.aplicacao.relatorios import gerar_resumo_restaurante
from entregaja.apresentacao.console import exibir_mensagem


def main():
    restaurante = Restaurante(
        id=1,
        nome="Lanchonete do Juan",
        bairro="Centro",
        categoria="Lanches",
        avaliacao=4.8
    )

    resumo = gerar_resumo_restaurante(restaurante)

    exibir_mensagem(resumo)


if __name__ == "__main__":
    main()
