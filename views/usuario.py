"""Parte 4 — Usuário final: assistência adaptativa.

O Dør pode ORIENTAR (responder + guiar por áudio e passo a passo) ou ADAPTAR a
página (destacar/ampliar o alvo) — a pessoa escolhe. Em ambos, quem clica é ela.
(Resolve o "editar ou mandar uma resposta" levantado na call de 02/12.)
"""
import streamlit as st
from shared import consultar, eh_saudacao, falar, prefs, HALO

p = prefs()
st.markdown("<span class='dor-badge'>Dør</span>", unsafe_allow_html=True)
st.title("O que você procura?")
st.caption("Diga em poucas palavras o que precisa no portal da PUC-Campinas. O Dør "
           "**indica e orienta** — **quem decide e clica é você**.")

st.markdown("O Dør pode **🧭 orientar** (responder e guiar) ou **✨ adaptar a página** "
            "(destacar e ampliar). Escolha em cada opção abaixo.")

# top-k vem da Configuração; "reduzir ruído" mostra menos opções
top_k = st.session_state.get("cfg_top_k", 4)
if p["reduzir_ruido"]:
    top_k = min(top_k, 3)

col_in, col_mic = st.columns([5, 1])
with col_in:
    pergunta = st.text_input("Sua pergunta", key="pergunta_usuario",
                             placeholder="ex.: qual a data da prova e o edital",
                             label_visibility="collapsed")
with col_mic:
    st.button("\U0001f3a4 Falar", use_container_width=True,
              help="Entrada por voz (Web Speech API na extensão).")

buscar = st.button("Buscar", type="primary", use_container_width=True)
st.divider()

if not (buscar or pergunta):
    st.info("\U0001f4a1 Experimente: *“edital e data da prova”*, *“cursos de graduação”*, "
            "*“como pedir bolsa”* ou apenas *“olá”*.")
    st.stop()

texto = (pergunta or "").strip()

if not texto:
    st.warning("Digite o que você procura para começar.")          # validação de entrada
    st.stop()

if eh_saudacao(texto):                                             # fast-path do coordenador
    saud = ("Olá! Sou o Dør. É só dizer o que procura no portal da PUC — "
            "por exemplo: edital do vestibular, ou cursos de graduação.")
    st.success("\U0001f44b " + saud)
    if p["modalidade"] in ("Áudio", "Visual + áudio"):
        falar(saud, key="saud")
    st.stop()

resultados = consultar(texto, top_k=top_k)

# -------- Resposta do Dør (modo ORIENTAR): resumo falado + passo a passo
principal = resultados[0]
resumo = (f"Encontrei {len(resultados)} opção(ões) para “{texto}”. "
          f"A mais provável é: {principal['titulo']}. "
          f"Para chegar lá: {'; '.join(principal['passos'])}.")

st.markdown(f"<h3 role='status' aria-live='polite'>🧭 {len(resultados)} opção(ões) para "
            f"“{texto}”</h3>", unsafe_allow_html=True)

if p["modalidade"] != "Visual":
    with st.container(border=True):
        st.markdown("**Resposta por áudio** — resumo e passo a passo da opção mais provável:")
        st.caption(resumo)
        falar(resumo, key="resp")

# -------- As opções (modo ADAPTAR por opção)
for i, r in enumerate(resultados, 1):
    with st.container(border=True):
        st.markdown(f"### {i}. {r['titulo']}")
        st.markdown(f"\U0001f517 [{r['url']}]({r['url']})  ·  tópico: `{r['topico']}`")

        with st.expander("Por que esta opção? (evidência)", expanded=not p["reduzir_ruido"]):
            st.markdown(r["evidencia"])
            st.caption(f"Fonte: {r['fonte']} · validada pelo *Evidence Gate* (planejado)")

        ca, cb = st.columns(2)
        with ca:
            with st.expander("🧭 Orientar (passo a passo)"):
                for n, passo in enumerate(r["passos"], 1):
                    st.markdown(f"{n}. {passo}")
                st.caption("O Dør mostra o caminho; **você clica** quando quiser.")
        with cb:
            with st.expander("✨ Adaptar a página (destacar / ampliar)"):
                st.markdown(
                    f"""
                    <div style="border:1px dashed var(--dor-borda); border-radius:12px;
                                padding:1rem; background:rgba(127,127,127,.06)">
                      <div style="opacity:.6; font-size:.85em">www.puc-campinas.edu.br</div>
                      <a href="{r['url']}" target="_blank" style="display:inline-block;
                         margin-top:.6rem; font-size:1.35em; font-weight:800;
                         text-decoration:underline; outline:3px solid {HALO['perto']};
                         outline-offset:4px; border-radius:6px; padding:.2rem .4rem;
                         box-shadow:0 0 0 7px rgba(69,117,180,.28)">{r['titulo']}</a>
                      <div style="margin-top:.7rem; font-size:.9em">
                        Siga o <b>guia (halo)</b> até aqui — ele fica
                        <span style="color:{HALO['longe']}">vermelho longe</span> →
                        <span style="color:{HALO['quase']}">âmbar perto</span> →
                        <span style="color:{HALO['perto']}">azul no alvo</span>, e
                        <b>encolhe</b> ao acertar (a cor nunca é a única pista).
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

st.caption("Segurança: o Dør aplica só ações previamente autorizadas e **nunca clica por você**.")
