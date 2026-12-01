"""Dør — modelo visual do frontend (Streamlit).

Três partes: Início (explica o projeto), Configuração (gestor de produto)
e Usuário (experiência final). Dados mock — fase de modelo visual.

Rodar:  streamlit run frontend-streamlit/app.py
"""
import streamlit as st
from shared import apply_global_style, accessibility_sidebar

st.set_page_config(page_title="Dør — Acessibilidade por IA",
                   page_icon="\U0001f6aa", layout="wide")

accessibility_sidebar()
apply_global_style()

inicio = st.Page("views/inicio.py", title="Início", icon="\U0001f3e0", default=True)
config = st.Page("views/configuracao.py", title="Configuração", icon="⚙️")
usuario = st.Page("views/usuario.py", title="Usuário", icon="\U0001f9d1")

pg = st.navigation({"Dør": [inicio, config, usuario]})
pg.run()
