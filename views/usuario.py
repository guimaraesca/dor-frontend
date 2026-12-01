"""Parte 3 — Usuário final: a experiência de quem usa a ferramenta."""
import streamlit as st
from shared import consultar, eh_saudacao

st.markdown("<span class='dor-badge'>Dør</span>", unsafe_allow_html=True)
st.title("O que você procura?")
st.caption("Diga em poucas palavras o que precisa no portal da PUC-Campinas — "
           "o Dør devolve **até 4 opções** com a fonte de cada uma.")

# top_k vem da página de Configuração, se já tiver sido ajustado
top_k = st.session_state.get("cfg_top_k", 4)

col_in, col_mic = st.columns([5, 1])
with col_in:
    pergunta = st.text_input("Sua pergunta", key="pergunta_usuario",
                             placeholder="ex.: qual a data da prova e o edital",
                             label_visibility="collapsed")
with col_mic:
    st.button("\U0001f3a4 Falar", use_container_width=True, help="(mock) entrada por voz")

buscar = st.button("Buscar", type="primary", use_container_width=True)

st.divider()

if buscar or pergunta:
    texto = (pergunta or "").strip()
    if not texto:
        st.warning("Digite o que você procura para começar.")  # validação de entrada
    elif eh_saudacao(texto):
        # fast-path do coordinator_agent
        st.success("\U0001f44b Olá! Sou o **Dør**. É só me dizer o que procura no portal da "
                   "PUC — por exemplo *“edital do vestibular”* ou *“cursos de graduação”*.")
    else:
        resultados = consultar(texto, top_k=top_k)
        st.markdown(f"**{len(resultados)} opção(ões)** para “{texto}”:")
        for i, r in enumerate(resultados, 1):
            with st.container(border=True):
                st.markdown(f"### {i}. {r['titulo']}")
                st.markdown(f"\U0001f517 [{r['url']}]({r['url']})")
                with st.expander("Por que esta opção? (evidência)"):
                    st.markdown(r["evidencia"])
                    st.caption(f"Fonte: {r['fonte']} · validada pelo *Evidence Gate*")
else:
    st.info("\U0001f4a1 Experimente: *“edital e data da prova”*, *“cursos de graduação”*, "
            "*“como pedir bolsa”* ou apenas *“olá”*.")
