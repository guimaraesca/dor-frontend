"""Parte 1 — Início: o produto Dør (extensão de navegação assistida por voz).

v2.1 — layout compacto (menos rolagem): o essencial fica visível; os detalhes
(redes neurais, arquitetura, estado atual) ficam em expansores — nada se perde.
"""
import streamlit as st
from shared import card, tag, PROJETO, REDES_NEURAIS, METRICAS_REAIS

st.markdown("<span class='dor-badge'>Dør · v2</span>", unsafe_allow_html=True)
st.title("Navegação web assistida por voz e IA")
st.markdown("#### O Dør **indica e orienta** — quem **decide e clica é a pessoa usuária**.")
st.caption(f"{PROJETO['instituicoes']}  ·  Entrega: {PROJETO['entrega']}")

# ---- O problema (da pesquisa) e a ideia do produto
st.subheader("O que estamos fazendo")
c1, c2, c3 = st.columns(3)
with c1:
    card("<span class='dor-kicker'>Problema</span>Portais institucionais têm centenas de "
         "links — barreira real para quem tem baixa visão: achar o caminho certo cansa, "
         "gera cliques errados e desistência.")
with c2:
    card("<span class='dor-kicker'>Intervenção</span>Uma <b>extensão de navegador</b> que "
         "reduz a página a uma pergunta: <i>“o que você procura?”</i> — e devolve "
         "<b>≤ 4 opções</b> ranqueadas por rede neural.")
with c3:
    card("<span class='dor-kicker'>Resultado</span>Um <b>guia visual</b> acompanha o mouse "
         "até o link certo e orienta por áudio, preservando a <b>autonomia</b> da pessoa.")
st.caption("Foco primário: **a extensão**. A “apresentação de produto” (configurar por "
           "modelos/exemplos para vários sites) é secundária. *(alinhado à call de 02/12)*")

# ---- Os três pilares, mapeados aos requisitos
st.subheader("Como o Dør responde às necessidades reais")
p1, p2, p3 = st.columns(3)
with p1:
    card("<span class='dor-kicker'>Reduz o ruído</span>De centenas de links para "
         "<b>≤ 4 opções</b> com a fonte de cada uma.")
with p2:
    card("<span class='dor-kicker'>Guia até o alvo</span>O <b>halo</b> segue o mouse e muda "
         "de cor — escala <b>RdYlBu, segura para daltonismo</b>; e <b>encolhe</b> ao "
         "aproximar (a cor nunca é a única pista).")
with p3:
    card("<span class='dor-kicker'>Orienta por áudio</span>Voz na entrada e na resposta, "
         "com passo a passo — sem enviar nada a terceiros.")
st.caption("Cada pilar nasce de um requisito da pesquisa com o grupo-alvo — veja o mapa na aba **Requisitos**.")

# ---- Métricas reais (compactas, ficam à vista)
mc = st.columns(len(METRICAS_REAIS))
for col, (rotulo, valor) in zip(mc, METRICAS_REAIS.items()):
    col.metric(rotulo, valor)
st.caption("Métricas reais do repositório (avaliação do produto: o link certo apareceu? foi o 1º?).")

# ---- Detalhes em expansores — menos rolagem, tudo continua disponível
with st.expander("🧠 Onde estão as redes neurais — todas reais, no navegador"):
    st.caption("Pequenas, treináveis e executadas **localmente**: nada é enviado a terceiros.")
    for r in REDES_NEURAIS:
        card(f"<b>{r['nome']}</b> &nbsp;{tag('real', 'real')}<br>"
             f"<span class='dor-mock'>{r['tipo']} · <code>{r['local']}</code></span><br>{r['papel']}")

with st.expander("🧩 Arquitetura — front-end real + back-end planejado"):
    a1, a2 = st.columns(2)
    with a1:
        card(f"<span class='dor-kicker'>Front-end — a extensão</span>{tag('real', 'real')}<br>"
             "Lê a página, classifica a intenção (rede local), ranqueia por significado "
             "(ONNX fine-tunado via Transformers.js) e <b>destaca ≤ 4 links + guia o mouse</b>. "
             "Adapta contraste, tamanho e destaque conforme as preferências.")
    with a2:
        card(f"<span class='dor-kicker'>Back-end — multiagente + RAG</span>{tag('planejado', 'planejado')}<br>"
             "<code>coordinator_agent</code> + <code>rag_agent</code> (RAG estrito, Neo4j, "
             "Evidence Gate) — projeto <code>Projeto-dor-acessibilidade</code>, em integração "
             "com o Guilherme. A extensão funciona de forma independente enquanto isso.")

with st.expander("✅ Estado atual e próximas etapas"):
    e1, e2 = st.columns(2)
    with e1:
        st.markdown("**Já funciona** " + tag("real", "real"), unsafe_allow_html=True)
        st.markdown(
            "- [x] Extensão com modal acessível + guia visual (halo)\n"
            "- [x] Classificação local da intenção + ranqueamento semântico on-device\n"
            "- [x] Fine-tune pt-BR exportado em ONNX int8 (succ@1 56%→68%)\n"
            "- [x] Pipeline Python de referência (297 testes) + CI")
    with e2:
        st.markdown("**A fazer** " + tag("planejado", "planejado"), unsafe_allow_html=True)
        st.markdown(
            "- [ ] **Entrevistas com o grupo-alvo** usando a pesquisa (ver aba Requisitos)\n"
            "- [ ] Integrar o back-end multiagente + RAG (com o Guilherme)\n"
            "- [ ] Métrica de acerto do link (success@1 / @4) como medida do produto\n"
            "- [ ] Testes de acessibilidade com usuários reais (WCAG 2.2 AA, leitores de tela)")
