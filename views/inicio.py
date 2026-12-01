"""Parte 1 — Início: explica o projeto Dør (conteúdo dos slides)."""
import streamlit as st
from shared import card

st.markdown("<span class='dor-badge'>Dør</span>", unsafe_allow_html=True)
st.title("Uma extensão de IA para acessibilidade no site da PUC-Campinas")
st.caption("PUC-Campinas · Instituto Eldorado — Residência em IA")

st.divider()

# ---- O que estamos fazendo? (slide 2)
st.header("O que estamos fazendo?")
c1, c2, c3 = st.columns(3)
with c1:
    card("<span class='dor-kicker'>Problema</span>Dificuldade de acesso ao portal da "
         "PUC por pessoas com baixa acuidade visual.")
with c2:
    card("<span class='dor-kicker'>Intervenção</span>Desenvolvimento de uma API "
         "(protótipo em evolução).")
with c3:
    card("<span class='dor-kicker'>Resultado</span>API que auxilia pessoas com baixa "
         "visão a acessar o portal da PUC e encontrar informações.")

st.divider()

# ---- Sistema multiagente (slides 3 e 4)
st.header("Sistema multiagente integrado com API externa")
col_a, col_b = st.columns(2)
with col_a:
    card("<span class='dor-kicker'>O que são agentes?</span>Sistemas baseados em "
         "inteligência artificial que observam o ambiente, tomam decisões e executam "
         "tarefas de forma autônoma para atingir um objetivo específico.")
with col_b:
    card("<span class='dor-kicker'>E sistemas multiagentes?</span>Conjuntos de múltiplos "
         "agentes inteligentes que interagem, colaboram ou competem entre si para resolver "
         "problemas complexos.")

st.divider()

# ---- Os dois agentes (slides 5 a 8)
st.header("Agentes trabalhando juntos")

with st.expander("\U0001f9ed  Agente 1 — Coordenador  (`coordinator_agent`)", expanded=True):
    o1, o2 = st.columns([2, 1])
    with o1:
        st.markdown("**Objetivo**")
        st.markdown("- Interpreta intenções\n- Mantém contexto\n- Coordena agentes\n"
                    "- Distribui tarefas\n- Integra resultados")
        st.markdown("**Processamento**")
        st.markdown("Recebe a solicitação, faz a triagem inicial e decide entre resposta "
                    "imediata ou acionamento dos agentes especializados.")
        st.markdown("1. **Validação de entrada** — rejeita consultas vazias.\n"
                    "2. **Respostas rápidas (fast-path)** — identifica saudações e "
                    "agradecimentos e responde na hora.")
    with o2:
        st.markdown("**Usuário atendido**")
        st.info("Usuário final — comunidade universitária e candidatos com baixa visão.")

with st.expander("\U0001f4da  Agente 2 — RAG / Factual  (`rag_agent`)"):
    o1, o2 = st.columns([2, 1])
    with o1:
        st.markdown("**Objetivo**")
        st.markdown("Atuar como a **autoridade factual** da solução, unificando a navegação "
                    "no portal mapeado em grafo (**Neo4j**) e a consulta vetorial a documentos, "
                    "editais e manuais oficiais via **RAG estrito** com diagnóstico de evidências.")
        st.markdown("**Processamento**")
        st.markdown(
            "1. **Recuperação de documentos** — até 5 trechos; registra evidências e fontes.\n"
            "2. **Integração com Neo4j** — ferramentas de navegação; extração direta de etapas.\n"
            "3. **Geração de respostas** — até 4 chamadas de ferramentas; combina contexto e evidências.\n"
            "4. **Validação de evidências** — aplica o *Evidence Gate*; bloqueia o que não tem "
            "comprovação; valida URLs e fontes.\n"
            "5. **Diagnóstico RAG** — avalia o status da recuperação; evita respostas sem documentos.")
    with o2:
        st.markdown("**Usuário atendido**")
        st.info("Usuário final — comunidade universitária e candidatos com baixa visão.")

st.divider()

# ---- Próximos passos (slide 9)
st.header("Para as próximas etapas")
st.markdown(
    "- [ ] Iniciar as entrevistas\n"
    "- [ ] Definir o(s) modelo(s) de LLM\n"
    "- [x] Iniciar o desenvolvimento do front-end\n"
    "- [ ] Testar o fluxo integrado na camada de agentes\n"
    "- [ ] Realizar entrevistas com o grupo-alvo")
