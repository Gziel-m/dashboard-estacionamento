import pandas as pd
from io import BytesIO
from datetime import datetime


def gerar_excel(
    resumo_pagamento,
    vendas_diarias,
    ranking
):

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        resumo_pagamento.to_excel(
            writer,
            sheet_name="Resumo",
            index=False
        )

        vendas_diarias.to_excel(
            writer,
            sheet_name="Vendas Diarias",
            index=False
        )

        ranking.to_excel(
            writer,
            sheet_name="Ranking",
            index=False
        )

    return output


def nome_arquivo_excel():

    return (
        f"RESUMO_FINANCEIRO_"
        f"{datetime.now().strftime('%d%m%Y_%H%M%S')}.xlsx"
    )