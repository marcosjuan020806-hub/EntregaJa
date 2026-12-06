def gerar_resumo_restaurante(restaurante):
    resumo = (
        f"Nome: {restaurante.nome}\n"
        f"Bairro: {restaurante.bairro}\n"
        f"Categoria: {restaurante.categoria}\n"
        f"Avaliação: {restaurante.avaliacao}"
    )

    return resumo
