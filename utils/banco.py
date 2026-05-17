import sqlite3


def conectar():

    conn = sqlite3.connect(
        "database/financeiro.db"
    )

    return conn