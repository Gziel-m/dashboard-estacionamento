import pandas as pd
import streamlit as st

@st.cache_data
def carregar_csv(arquivo):

    df = pd.read_csv(
        arquivo,
        encoding="latin1",
        sep=";"
    )

    return df


def renomear_colunas(df):

    df = df.rename(
        columns={
            "datahorasaida": "data"
        }
    )

    return df


def converter_datas(df):

    df["data"] = pd.to_datetime(
        df["data"],
        dayfirst=True,
        errors="coerce"
    )

    df = df.dropna(subset=["data"])

    return df


def converter_valores(df):

    colunas_valores = [
        "tarifa",
        "valorpago",
        "desconto"
    ]

    for col in colunas_valores:

        df[col] = (
            df[col]
            .astype(str)
            .str.replace(",", ".", regex=False)
            .astype(float)
        )

    return df


def criar_colunas_auxiliares(df):

    df["mes"] = (
        df["data"]
        .dt.strftime("%m/%Y")
    )

    df["dia"] = (
        df["data"]
        .dt.strftime("%d/%m/%Y")
    )

    return df


def ordenar_dados(df):

    df = df.sort_values("data")

    return df


@st.cache_data
def tratar_dados(df):

    df = renomear_colunas(df)

    df = converter_datas(df)

    df = converter_valores(df)

    df = criar_colunas_auxiliares(df)

    df = ordenar_dados(df)

    return df