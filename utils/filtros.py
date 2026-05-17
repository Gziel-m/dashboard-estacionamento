import streamlit as st


def aplicar_filtros(df):

    st.sidebar.header("🎯 Filtros")

    meses = sorted(df["mes"].unique())

    formas = sorted(
        df["descformadepagamento"]
        .dropna()
        .unique()
    )

    filtro_mes = st.sidebar.multiselect(
        "Selecione os meses",
        meses,
        default=meses
    )

    filtro_pagamento = st.sidebar.multiselect(
        "Forma de pagamento",
        formas,
        default=formas
    )

    df_filtrado = df[
        (df["mes"].isin(filtro_mes))
        &
        (
            df["descformadepagamento"]
            .isin(filtro_pagamento)
        )
    ]

    return df_filtrado