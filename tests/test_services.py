import pandas as pd

from services.financeiro_service import (
    gerar_ranking
)


def test_gerar_ranking():

    dados = {
        "descformadepagamento": [
            "PIX",
            "CRÉDITO",
            "DÉBITO"
        ],
        "total": [100, 300, 200]
    }

    df = pd.DataFrame(dados)

    ranking = gerar_ranking(df)

    assert ranking.iloc[0]["total"] == 300