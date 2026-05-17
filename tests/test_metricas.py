import pandas as pd

from utils.metricas import (
    calcular_kpis
)


def test_calcular_kpis():

    dados = {
        "valorpago": [10, 15, 35],
        "mes": [
            "01/2026",
            "01/2026",
            "02/2026"
        ]
    }

    df = pd.DataFrame(dados)

    resultado = calcular_kpis(df)

    assert resultado["total_vendido"] == 60

    assert resultado["qtd_vendas"] == 3

    assert resultado["ticket_medio"] == 20

    assert resultado["melhor_mes"] == "02/2026"