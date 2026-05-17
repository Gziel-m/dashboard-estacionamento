def calcular_kpis(df):

    total_vendido = (
        df["valorpago"]
        .sum()
    )

    qtd_vendas = len(df)

    ticket_medio = (
        total_vendido / qtd_vendas
        if qtd_vendas > 0 else 0
    )

    melhor_mes = (
        df
        .groupby("mes")["valorpago"]
        .sum()
        .idxmax()
        if qtd_vendas > 0 else "-"
    )

    return {
        "total_vendido": total_vendido,
        "qtd_vendas": qtd_vendas,
        "ticket_medio": ticket_medio,
        "melhor_mes": melhor_mes
    }