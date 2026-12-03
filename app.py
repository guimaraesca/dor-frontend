"""Dør — modelo visual do frontend (Streamlit) · v2.

Quatro partes:
  • Início        — o produto (extensão de navegação assistida por voz).
  • Requisitos    — a pesquisa com o grupo-alvo (AS-IS → TO-BE) que guia o produto.
  • Configuração  — visão do gestor: modelos locais, back-end planejado, operação.
  • Usuário       — a experiência final: "o que você procura?" → orientar / adaptar.

A barra lateral traz o painel de acessibilidade (o próprio produto se demonstrando).
Dados reais vêm do repositório; o resto é mock/planejado, sempre rotulado.

Rodar:  streamlit run frontend-streamlit/app.py
"""
import streamlit as st
from shared import apply_global_style, accessibility_sidebar

st.set_page_config(page_title="Dør — Acessibilidade por IA",
                   page_icon="\U0001f6aa", layout="wide")

accessibility_sidebar()
apply_global_style()

inicio = st.Page("views/inicio.py", title="Início", icon="\U0001f3e0", default=True)
requisitos = st.Page("views/requisitos.py", title="Requisitos", icon="\U0001f9ed")
config = st.Page("views/configuracao.py", title="Configuração", icon="⚙️")
usuario = st.Page("views/usuario.py", title="Usuário", icon="\U0001f9d1")

pg = st.navigation({"Dør": [inicio, requisitos, config, usuario]})
pg.run()
