"""Parte 2 — Configuração (gestor de produto).

Inspirada no Multi-Agent-Web-Accessibility-Improvement-System (AkshatBhat):
o gestor escolhe modelo, liga/desliga agentes, ajusta o RAG, a base de
conhecimento e acompanha a operação (MLOps). Tudo mock / em session_state.
"""
import streamlit as st
from shared import MODELOS_LLM, DOCUMENTOS_INDEXADOS, NEO4J_NODES, MLOPS_METRICAS, MLOPS_LATENCIA_7D

st.markdown("<span class='dor-badge'>Dør</span>", unsafe_allow_html=True)
st.title("Configuração da ferramenta")
st.caption("Visão do **gestor de produto**: modelos, agentes, base de conhecimento e operação.")

aba_modelo, aba_agentes, aba_conhecimento, aba_mlops = st.tabs(
    ["\U0001f9e0 Modelo (LLM)", "\U0001f916 Agentes", "\U0001f4d6 Conhecimento", "\U0001f4ca MLOps"])

# ----------------------------------------------------------------- Modelo LLM
with aba_modelo:
    provedor = st.selectbox("Provedor", list(MODELOS_LLM.keys()), key="cfg_provedor")
    st.selectbox("Modelo", MODELOS_LLM[provedor], key="cfg_modelo")
    st.slider("Temperatura", 0.0, 1.0, 0.2, 0.05, key="cfg_temperatura",
              help="Mais baixo = respostas mais determinísticas (recomendado para factual).")
    st.slider("Máx. de tokens na resposta", 256, 4096, 1024, 128, key="cfg_max_tokens")

# -------------------------------------------------------------------- Agentes
with aba_agentes:
    st.markdown("#### Coordenador (`coordinator_agent`)")
    st.toggle("Agente ativo", value=True, key="cfg_coord_ativo")
    st.toggle("Respostas rápidas (fast-path para saudações)", value=True, key="cfg_fastpath")
    st.toggle("Validar entrada (rejeitar consultas vazias)", value=True, key="cfg_valida_entrada")

    st.divider()
    st.markdown("#### RAG / Factual (`rag_agent`)")
    st.toggle("Agente ativo", value=True, key="cfg_rag_ativo")
    st.slider("Trechos recuperados (top-k)", 1, 5, 4, key="cfg_top_k",
              help="Define também quantas opções o usuário vê na Parte 3.")
    st.slider("Máx. de chamadas de ferramentas", 1, 6, 4, key="cfg_max_tools")
    st.toggle("Evidence Gate (bloquear respostas sem comprovação)", value=True, key="cfg_evidence_gate")
    st.toggle("Validar URLs e fontes", value=True, key="cfg_valida_url")

# --------------------------------------------------------------- Conhecimento
with aba_conhecimento:
    st.markdown("#### Grafo de navegação — Neo4j")
    c1, c2 = st.columns(2)
    c1.text_input("URI", "bolt://localhost:7687", key="cfg_neo4j_uri")
    c2.text_input("Base", "puc-portal", key="cfg_neo4j_db")
    st.dataframe(NEO4J_NODES, use_container_width=True, hide_index=True)

    st.divider()
    st.markdown("#### Base vetorial — documentos e editais")
    st.dataframe(DOCUMENTOS_INDEXADOS, use_container_width=True, hide_index=True)
    st.file_uploader("Adicionar documento (PDF/HTML)", type=["pdf", "html"],
                     accept_multiple_files=True, key="cfg_upload")

# --------------------------------------------------------------------- MLOps
with aba_mlops:
    st.caption("Ciclo de vida do modelo em produção: versionamento, monitoramento e re-treino.")
    cols = st.columns(len(MLOPS_METRICAS))
    for col, (rotulo, valor) in zip(cols, MLOPS_METRICAS.items()):
        col.metric(rotulo, valor)

    st.markdown("**Latência média — últimos 7 dias (s)**")
    st.line_chart(MLOPS_LATENCIA_7D, height=180)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### Registro de modelo")
        st.markdown("- **Versão ativa:** `dor-rag-v1.3`\n- Promovida em 24/11/2026\n"
                    "- Versão anterior: `dor-rag-v1.2` (rollback disponível)")
    with c2:
        st.markdown("#### Pipeline")
        st.markdown("- Coleta → indexação → avaliação → deploy\n"
                    "- Re-treino: **semanal** (ou sob demanda)\n- CI/CD: GitHub Actions")

st.divider()
if st.button("Salvar configuração", type="primary"):
    st.toast("Configuração salva (mock).", icon="✅")
    st.success("Preferências aplicadas nesta sessão. O top-k também vale na Parte 3 (Usuário).")
