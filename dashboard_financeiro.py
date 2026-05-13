import pandas as pd
import streamlit as st
import plotly.express as px
from io import BytesIO
from datetime import datetime

# =========================
# CONFIGURAÇÃO DA PÁGINA
# =========================

st.set_page_config(
    page_title="Dashboard Financeiro",
    layout="wide"
)

# =========================
# ESTILO
# =========================

st.markdown("""
<style>

.main {
    background-color: #0f1117;
}

h1, h2, h3 {
    color: white;
}

[data-testid="metric-container"] {
    background-color: #1c1f26;
    border: 1px solid #31333f;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TÍTULO
# =========================

st.title("📊 Dashboard Financeiro")

st.markdown("---")

# =========================
# UPLOAD CSV
# =========================

arquivo = st.file_uploader(
    "Faça upload do relatório CSV",
    type=["csv"]
)

# =========================
# PROCESSAR ARQUIVO
# =========================

if arquivo is not None:

    # =========================
    # LER CSV
    # =========================

    df = pd.read_csv(
        arquivo,
        encoding="latin1",
        sep=";"
    )

    # =========================
    # RENOMEAR COLUNA
    # =========================

    df = df.rename(
        columns={"datahorasaida": "data"}
    )

    # =========================
    # CONVERTER DATA
    # =========================

    df["data"] = pd.to_datetime(
        df["data"],
        dayfirst=True,
        errors="coerce"
    )

    df = df.dropna(subset=["data"])

    # =========================
    # FORMATAR VALORES
    # =========================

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

    # =========================
    # CRIAR COLUNAS
    # =========================

    df["mes"] = (
        df["data"]
        .dt.strftime("%m/%Y")
    )

    df["dia"] = (
        df["data"]
        .dt.strftime("%d/%m/%Y")
    )

    # =========================
    # ORDENAR DATAS
    # =========================

    df = df.sort_values("data")

    # =========================
    # FILTROS
    # =========================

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

    # =========================
    # APLICAR FILTROS
    # =========================

    df_filtrado = df[
        (df["mes"].isin(filtro_mes))
        &
        (
            df["descformadepagamento"]
            .isin(filtro_pagamento)
        )
    ]

    # =========================
    # KPIs
    # =========================

    total_vendido = (
        df_filtrado["valorpago"]
        .sum()
    )

    qtd_vendas = len(df_filtrado)

    ticket_medio = (
        total_vendido / qtd_vendas
        if qtd_vendas > 0 else 0
    )

    melhor_mes = (
        df_filtrado
        .groupby("mes")["valorpago"]
        .sum()
        .idxmax()
        if qtd_vendas > 0 else "-"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "💰 Total Vendido",
        f"R$ {total_vendido:,.2f}"
    )

    col2.metric(
        "🛒 Quantidade de Vendas",
        qtd_vendas
    )

    col3.metric(
        "📈 Ticket Médio",
        f"R$ {ticket_medio:,.2f}"
    )

    col4.metric(
        "🏆 Melhor Mês",
        melhor_mes
    )

    st.markdown("---")

    # =========================
    # VENDAS DIÁRIAS
    # =========================

    vendas_diarias = (
        df_filtrado
        .groupby("dia")
        .agg(
            total_vendido=("valorpago", "sum")
        )
        .reset_index()
    )

    grafico_linha = px.line(
        vendas_diarias,
        x="dia",
        y="total_vendido",
        title="📅 Vendas por Dia",
        markers=True
    )

    grafico_linha.update_layout(
        xaxis_title="Dias",
        yaxis_title="Valor Vendido",
        hovermode="x unified"
    )

    st.plotly_chart(
        grafico_linha,
        use_container_width=True
    )

    # =========================
    # VENDAS MENSAIS
    # =========================

    vendas_mensais = (
        df_filtrado
        .groupby("mes")
        .agg(
            total_vendido=("valorpago", "sum")
        )
        .reset_index()
    )

    grafico_barra = px.bar(
        vendas_mensais,
        x="mes",
        y="total_vendido",
        title="📊 Vendas por Mês",
        text_auto=True
    )

    grafico_barra.update_layout(
        xaxis_title="Mês",
        yaxis_title="Valor Vendido"
    )

    st.plotly_chart(
        grafico_barra,
        use_container_width=True
    )

    # =========================
    # FORMAS DE PAGAMENTO
    # =========================

    pagamentos = (
        df_filtrado
        .groupby("descformadepagamento")
        .agg(
            total=("valorpago", "sum")
        )
        .reset_index()
    )

    grafico_pizza = px.pie(
        pagamentos,
        names="descformadepagamento",
        values="total",
        title="💳 Formas de Pagamento",
        hole=0.4
    )

    st.plotly_chart(
        grafico_pizza,
        use_container_width=True
    )

    # =========================
    # TOP CARTÕES
    # =========================

    st.markdown("---")

    st.subheader("🏅 Ranking de Formas de Pagamento")

    ranking = pagamentos.sort_values(
        "total",
        ascending=False
    )

    st.dataframe(
        ranking,
        use_container_width=True
    )

    # =========================
    # RESUMO COMPLETO
    # =========================

    resumo_pagamento = (
        df_filtrado
        .groupby(
            ["mes", "descformadepagamento"]
        )
        .agg(
            total=("valorpago", "sum"),
            qtd_vendas=("valorpago", "count")
        )
        .reset_index()
    )

    st.markdown("---")

    st.subheader("📋 Resumo Completo")

    st.dataframe(
        resumo_pagamento,
        use_container_width=True
    )

    # =========================
    # GERAR EXCEL EM MEMÓRIA
    # =========================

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

    # =========================
    # DOWNLOAD
    # =========================

    nome_arquivo = (
        f"RESUMO_FINANCEIRO_"
        f"{datetime.now().strftime('%d%m%Y_%H%M%S')}.xlsx"
    )

    st.download_button(
        label="📥 Baixar Excel",
        data=output.getvalue(),
        file_name=nome_arquivo,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )