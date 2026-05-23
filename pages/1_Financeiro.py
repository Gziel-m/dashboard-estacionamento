import streamlit as st
import pandas as pd
from config import USAR_SQLITE
from services.financeiro_service import (
    gerar_vendas_diarias,
    gerar_vendas_mensais,
    gerar_pagamentos,
    gerar_ranking,
    gerar_resumo_pagamento
)
from utils.banco import (
    criar_tabela,
    salvar_vendas,
    carregar_vendas
)
from utils.tratamento import (
    carregar_csv,
    tratar_dados
)

from utils.filtros import (
    aplicar_filtros
)

from utils.metricas import (
    calcular_kpis
)

from utils.graficos import (
    grafico_vendas_diarias,
    grafico_vendas_mensais,
    grafico_pagamentos
)

from utils.excel import (
    gerar_excel,
    nome_arquivo_excel
)

from utils.formatacao import (
    moeda
)

# =========================
# CONFIGURAÇÃO
# =========================

st.set_page_config(
    page_title="Financeiro",
    layout="wide"
)

# =========================
# TÍTULO
# =========================

st.title("📊 Dashboard Financeiro")
if USAR_SQLITE:
    criar_tabela()

st.markdown("---")

# =========================
# UPLOAD CSV
# =========================

arquivo = st.file_uploader(
    "Faça upload do relatório CSV",
    type=["csv"]
)

# =========================
# PROCESSAR
# =========================

if arquivo is not None:

    with st.spinner(
        "Processando relatório..."
    ):

        df = carregar_csv(arquivo)
    

    # =========================
    # CARREGAR CSV
    # =========================



    # =========================
    # TRATAR DADOS
    # =========================

    df = tratar_dados(df)
    if USAR_SQLITE:
        salvar_vendas(df)

    # =========================
    # FILTROS
    # =========================

    df_filtrado = aplicar_filtros(df)
    st.success(
        "Relatório processado com sucesso!"
    )
    # =========================
    # KPIS
    # =========================

    kpis = calcular_kpis(df_filtrado)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "💰 Total Vendido",
        moeda(kpis["total_vendido"])
    )

    col2.metric(
        "🛒 Quantidade de Vendas",
        kpis["qtd_vendas"]
    )

    col3.metric(
        "📈 Ticket Médio",
        moeda(kpis["ticket_medio"])
    )

    col4.metric(
        "🏆 Melhor Mês",
        kpis["melhor_mes"]
    )

    st.markdown("---")

    # =========================
    # VENDAS DIÁRIAS
    # =========================

    vendas_diarias = gerar_vendas_diarias(
    df_filtrado
    )
    

    fig_linha = grafico_vendas_diarias(
        vendas_diarias
    )

    st.plotly_chart(
        fig_linha,
        use_container_width=True
    )

    # =========================
    # VENDAS MENSAIS
    # =========================

    vendas_mensais = gerar_vendas_mensais(
        df_filtrado
    )
    

    fig_barra = grafico_vendas_mensais(
        vendas_mensais
    )

    st.plotly_chart(
        fig_barra,
        use_container_width=True
    )

    # =========================
    # PAGAMENTOS
    # =========================

    pagamentos = gerar_pagamentos(
        df_filtrado
    )

    fig_pizza = grafico_pagamentos(
        pagamentos
    )

    st.plotly_chart(
        fig_pizza,
        use_container_width=True
    )

    # =========================
    # RANKING
    # =========================

    st.markdown("---")

    st.subheader(
        "🏅 Ranking de Formas de Pagamento"
    )

    ranking = gerar_ranking(
    pagamentos
)

    st.dataframe(
        ranking,
        use_container_width=True
    )

    # =========================
    # RESUMO
    # =========================

    resumo_pagamento = gerar_resumo_pagamento(
    df_filtrado
)

    st.markdown("---")

    st.subheader("📋 Resumo Completo")

    st.dataframe(
        resumo_pagamento,
        use_container_width=True
    )

    # =========================
    # EXCEL
    # =========================

    output = gerar_excel(
        resumo_pagamento,
        vendas_diarias,
        ranking
    )

    st.download_button(
        label="📥 Baixar Excel",
        data=output.getvalue(),
        file_name=nome_arquivo_excel(),
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )