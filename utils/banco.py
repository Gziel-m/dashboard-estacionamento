import sqlite3
import pandas as pd


def conectar():

    conn = sqlite3.connect(
        "database/financeiro.db"
    )

    return conn


def criar_tabela():

    conn = conectar()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vendas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT,
            mes TEXT,
            dia TEXT,
            tarifa REAL,
            valorpago REAL,
            desconto REAL,
            descformadepagamento TEXT
        )
    """)

    conn.commit()

    conn.close()


def salvar_vendas(df):

    conn = conectar()

    df[
        [
            "data",
            "mes",
            "dia",
            "tarifa",
            "valorpago",
            "desconto",
            "descformadepagamento"
        ]
    ].to_sql(
        "vendas",
        conn,
        if_exists="append",
        index=False
    )

    conn.close()


def carregar_vendas():

    conn = conectar()

    query = """
        SELECT * FROM vendas
    """

    df = pd.read_sql(
        query,
        conn
    )

    conn.close()

    return df