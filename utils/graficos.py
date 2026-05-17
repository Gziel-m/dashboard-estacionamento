import plotly.express as px


def grafico_vendas_diarias(vendas_diarias):

    fig = px.line(
        vendas_diarias,
        x="dia",
        y="total_vendido",
        title="📅 Vendas por Dia",
        markers=True
    )

    fig.update_layout(
        xaxis_title="Dias",
        yaxis_title="Valor Vendido",
        hovermode="x unified"
    )

    return fig


def grafico_vendas_mensais(vendas_mensais):

    fig = px.bar(
        vendas_mensais,
        x="mes",
        y="total_vendido",
        title="📊 Vendas por Mês",
        text_auto=True
    )

    return fig


def grafico_pagamentos(pagamentos):

    fig = px.pie(
        pagamentos,
        names="descformadepagamento",
        values="total",
        title="💳 Formas de Pagamento",
        hole=0.4
    )

    return fig