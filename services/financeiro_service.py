import streamlit as st
@st.cache_data
def gerar_vendas_diarias(df):

    vendas_diarias = (
        df
        .groupby("dia")
        .agg(
            total_vendido=("valorpago", "sum")
        )
        .reset_index()
    )

    return vendas_diarias


@st.cache_data
def gerar_vendas_mensais(df):

    vendas_mensais = (
        df
        .groupby("mes")
        .agg(
            total_vendido=("valorpago", "sum")
        )
        .reset_index()
    )

    return vendas_mensais


@st.cache_data
def gerar_pagamentos(df):

    pagamentos = (
        df
        .groupby("descformadepagamento")
        .agg(
            total=("valorpago", "sum")
        )
        .reset_index()
    )

    return pagamentos


@st.cache_data
def gerar_ranking(pagamentos):

    ranking = pagamentos.sort_values(
        "total",
        ascending=False
    )

    return ranking


@st.cache_data
def gerar_resumo_pagamento(df):

    resumo = (
        df
        .groupby(
            ["mes", "descformadepagamento"]
        )
        .agg(
            total=("valorpago", "sum"),
            qtd_vendas=("valorpago", "count")
        )
        .reset_index()
    )

    return resumo