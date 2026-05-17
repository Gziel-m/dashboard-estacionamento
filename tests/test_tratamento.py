import pandas as pd

from utils.tratamento import (
    converter_valores
)


def test_converter_valores():

    dados = {
        "tarifa": ["10,50"],
        "valorpago": ["20,90"],
        "desconto": ["5,00"]
    }

    df = pd.DataFrame(dados)

    df = converter_valores(df)

    assert df["tarifa"][0] == 10.50

    assert df["valorpago"][0] == 20.90

    assert df["desconto"][0] == 5.00