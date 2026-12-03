"""Parte 2 — Requisitos: a pesquisa com o grupo-alvo guia o produto (AS-IS → TO-BE).

Fonte: "Pesquisa de Acessibilidade Digital — Projeto Dør" (Challenge 2).
Primeiro os requisitos, depois a tecnologia — como alinhado na call de 02/12.
"""
import streamlit as st
from shared import REQUISITOS, tag

st.markdown("<span class='dor-badge'>Dør</span>", unsafe_allow_html=True)
st.title("Requisitos — a pesquisa guia o produto")
st.markdown("> *“Vamos nos preocupar com tecnologia? Não — primeiro pego o requisito.”* "
            "Cada escolha do Dør parte de uma necessidade real do grupo-alvo.")

st.warning("A pesquisa é o **instrumento** (14 perguntas, 5 seções). As **entrevistas com o "
           "grupo-alvo são o próximo passo** — por isso aqui há o *mapa de requisitos*, "
           "não resultados. Nada de dados inventados.", icon="🧭")

st.divider()

# ---- DE (AS-IS) → PARA (TO-BE)
st.header("Do estado atual ao estado desejado")
col_de, col_para = st.columns(2)
with col_de:
    card_de = (
        "<span class='dor-kicker'>DE — hoje (AS-IS)</span>"
        "<b>Seção 2 · Perfil funcional</b><br>"
        "dificuldade visual, limitações, dispositivos, tecnologias assistivas, autonomia.<br><br>"
        "<b>Seção 3 · Experiência de navegação</b><br>"
        "tarefas difíceis e situações vividas (ampliar demais, clicar errado, desistir)."
    )
    st.markdown(f"<div class='dor-card'>{card_de}</div>", unsafe_allow_html=True)
with col_para:
    card_para = (
        "<span class='dor-kicker'>PARA — desejado (TO-BE)</span>"
        "<b>Seção 4 · Acessibilidade adaptativa</b><br>"
        "adaptações visuais, localização de informações, voz e passo a passo.<br><br>"
        "<b>Seção 5 · Autonomia e personalização</b><br>"
        "modalidade, recursos personalizáveis, persistência e independência digital."
    )
    st.markdown(f"<div class='dor-card'>{card_para}</div>", unsafe_allow_html=True)

st.caption("Seção 1 (participação voluntária, faixa etária, LGPD) enquadra ética e "
           "caracterização. Participação anônima, para maiores de 18 anos.")

st.divider()

# ---- Mapa requisito → feature
st.header("Mapa: necessidade → como o Dør responde")
fase = st.radio("Filtrar por fase", ["Todas", "AS-IS", "TO-BE"], horizontal=True)
linhas = [r for r in REQUISITOS if fase == "Todas" or r["fase"] == fase]

cols = st.columns(2)
for i, r in enumerate(linhas):
    selo = tag(r["fase"], "mock" if r["fase"] == "AS-IS" else "planejado")
    with cols[i % 2]:
        st.markdown(
            f"<div class='dor-card'>{selo} &nbsp;<b>{r['secao']}</b><br>"
            f"<span class='dor-kicker'>Necessidade</span>{r['necessidade']}<br>"
            f"<span class='dor-kicker'>No Dør</span>{r['feature']}</div>",
            unsafe_allow_html=True,
        )

st.info("Experimente essas respostas na aba **Usuário** e ajuste o painel de "
        "**Acessibilidade** (barra lateral) para ver a adaptação acontecendo.")

st.divider()

# ---- O instrumento, por seção (referência)
st.header("O instrumento, por seção")
with st.expander("Seção 1 — Participação voluntária e faixa etária"):
    st.markdown("- 1.1 Faixa etária *(caracterização; LGPD; participação anônima)*")
with st.expander("Seção 2 — Perfil funcional  ·  AS-IS"):
    st.markdown(
        "- 2.1 Grau de dificuldade visual (leve / moderada / severa)\n"
        "- 2.2 Limitações (textos pequenos, baixo contraste, ícones, botões/links, ampliação, leitura longa)\n"
        "- 2.3 Dispositivos (computador, smartphone, tablet)\n"
        "- 2.4 Recursos de acessibilidade usados hoje (zoom, lupa, alto contraste, leitor de tela, voz…)\n"
        "- 2.5 Nível de autonomia na navegação")
with st.expander("Seção 3 — Experiência de navegação  ·  AS-IS"):
    st.markdown(
        "- 3.1 Tarefas difíceis (localizar informação, menus, botões/links, imagens, formulários, cadastros)\n"
        "- 3.2 Situações vividas (ampliar demais, demorar, não compreender, clicar errado, pedir ajuda, desistir)")
with st.expander("Seção 4 — Acessibilidade adaptativa  ·  TO-BE"):
    st.markdown(
        "- 4.1 Adaptações visuais (ampliar textos/imagens, contraste, cores, destaque, reduzir ruído)\n"
        "- 4.2 Localização de informações (destaque, organização, seções, **voz**, **passo a passo**, resumo)")
with st.expander("Seção 5 — Autonomia e personalização  ·  TO-BE"):
    st.markdown(
        "- 5.1 Modalidade preferida (visual / áudio / ambos / conforme a tarefa)\n"
        "- 5.2 Recursos a personalizar (tamanho, cores, destaque, velocidade/volume do áudio, densidade)\n"
        "- 5.3 Manter preferências para os próximos acessos\n"
        "- 5.4 O que daria mais independência (encontrar/compreender, passo a passo, controle da interface)")
