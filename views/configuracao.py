"""Parte 3 — Configuração (visão do gestor de produto).

v2: separa o que é REAL (modelos locais na extensão, métricas do repositório) do
que é PLANEJADO (back-end multiagente + RAG / Neo4j). Tudo em session_state.
"""
import streamlit as st
from shared import (MODELOS_LLM, DOCUMENTOS_INDEXADOS, NEO4J_NODES,
                    METRICAS_REAIS, AGENTES_BACKEND, tag)

st.markdown("<span class='dor-badge'>Dør</span>", unsafe_allow_html=True)
st.title("Configuração da ferramenta")
st.caption("Visão do **gestor de produto**: modelos locais, back-end em integração e avaliação.")

aba_modelo, aba_agentes, aba_conhecimento, aba_aval = st.tabs(
    ["\U0001f9e0 Modelos locais", "\U0001f916 Back-end (agentes)",
     "\U0001f4d6 Conhecimento", "\U0001f4ca Avaliação"])

# -------------------------------------------------- Modelos locais (no navegador)
with aba_modelo:
    st.markdown("#### No navegador, sem servidor " + tag("real", "real"), unsafe_allow_html=True)
    st.caption("A extensão roda as redes localmente (Transformers.js + ONNX). Privacidade por padrão.")
    provedor = st.selectbox("Provedor", list(MODELOS_LLM.keys()), key="cfg_provedor")
    st.selectbox("Modelo", MODELOS_LLM[provedor], key="cfg_modelo")
    st.toggle("Usar modelo fine-tunado local (ONNX int8)", value=True, key="cfg_finetune",
              help="Se desligado, cai no fallback. A extensão loga qual modelo carregou.")
    st.divider()
    st.markdown("**Estágios de rejeição** — prefere não decidir a decidir errado:")
    st.slider("Confiança mínima", 0.0, 1.0, 0.65, 0.05, key="cfg_confianca")
    st.slider("Margem mínima entre o 1º e o 2º tópico", 0.0, 0.5, 0.20, 0.05, key="cfg_margem")
    st.toggle("Rejeitar entrada ambígua com mensagem clara", value=True, key="cfg_rejeicao")

# ----------------------------------------------- Back-end (agentes) — planejado
with aba_agentes:
    st.info("Back-end **em integração** com o Guilherme (`Projeto-dor-acessibilidade`). "
            "A extensão funciona sem ele; estes controles projetam a fiação futura.", icon="🚧")
    for ag in AGENTES_BACKEND:
        st.markdown(f"#### `{ag['nome']}` " + tag("planejado", "planejado"), unsafe_allow_html=True)
        st.caption(ag["papel"])
    st.divider()
    st.slider("Trechos recuperados / opções ao usuário (top-k)", 1, 5, 4, key="cfg_top_k",
              help="Vale também para a aba Usuário (quantas opções aparecem).")
    st.toggle("Evidence Gate (bloquear respostas sem comprovação)", value=True, key="cfg_evidence_gate")
    st.toggle("Validar URLs e fontes", value=True, key="cfg_valida_url")

# --------------------------------------------------------------- Conhecimento
with aba_conhecimento:
    st.markdown("#### Grafo de navegação — Neo4j " + tag("planejado", "planejado"),
                unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    c1.text_input("URI", "bolt://localhost:7687", key="cfg_neo4j_uri")
    c2.text_input("Base", "puc-portal", key="cfg_neo4j_db")
    st.dataframe(NEO4J_NODES, use_container_width=True, hide_index=True)
    st.divider()
    st.markdown("#### Base vetorial — documentos e editais " + tag("mock", "mock"),
                unsafe_allow_html=True)
    st.dataframe(DOCUMENTOS_INDEXADOS, use_container_width=True, hide_index=True)
    st.file_uploader("Adicionar documento (PDF/HTML)", type=["pdf", "html"],
                     accept_multiple_files=True, key="cfg_upload")

# ------------------------------------------------------------ Avaliação (real)
with aba_aval:
    st.markdown("#### Métricas do produto " + tag("real", "real"), unsafe_allow_html=True)
    st.caption("Avaliação de verdade: o link certo apareceu? foi o 1º? (success@k) — "
               "em vez de latência/CSAT fictícios.")
    cols = st.columns(len(METRICAS_REAIS))
    for col, (rotulo, valor) in zip(cols, METRICAS_REAIS.items()):
        col.metric(rotulo, valor)
    st.divider()
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### Registro de modelo")
        st.markdown("- **Ativo:** `reia-finetunado` (ONNX int8)\n"
                    "- Fine-tune pt-BR validado sem overlap (**+25pp**)\n"
                    "- Fallback puro disponível")
    with c2:
        st.markdown("#### Pipeline")
        st.markdown("- Coleta → fine-tune → export ONNX → deploy na extensão\n"
                    "- CI: GitHub Actions (Python + checagem JS)\n"
                    "- A fazer: success@1/@4 como métrica contínua")

st.divider()
if st.button("Salvar configuração", type="primary"):
    st.toast("Configuração salva (sessão).", icon="✅")
    st.success("Preferências aplicadas nesta sessão. O top-k também vale na aba Usuário.")
