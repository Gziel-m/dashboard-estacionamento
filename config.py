TITULO = "Dashboard Financeiro"

COR_PRIMARIA = "#00BFFF"

ARQUIVO_BANCO = "database/financeiro.db"
import os

# ==================================
# AMBIENTE
# ==================================

MODO_CLOUD = os.getenv(
    "STREAMLIT_CLOUD",
    "False"
) == "True"

# ==================================
# NOME SISTEMA
# ==================================

NOME_APP = "Dashboard Estacionamento"

# ==================================
# BANCO
# ==================================

USAR_SQLITE = not MODO_CLOUD