"""Utilidades compartilhadas, estilo acessível e dados MOCK do frontend Dør.

Tudo aqui é fictício (mock): serve para o modelo visual. A fiação real com o
backend (Projeto-dor-acessibilidade / multiagente + RAG) entra numa fase seguinte.
"""
import streamlit as st

# ---------------------------------------------------------------- Identidade
ROXO = "#8a63d2"
ROXO_ESCURO = "#5e3fa3"


# ------------------------------------------------- Estilo global + acessibilidade
def apply_global_style() -> None:
    """Injeta CSS global, respeitando os controles de acessibilidade."""
    alto_contraste = st.session_state.get("alto_contraste", False)
    escala = st.session_state.get("escala_fonte", "Normal")
    tamanho = {"Normal": "1.0rem", "Grande": "1.25rem", "Muito grande": "1.5rem"}[escala]

    bg = "#000000" if alto_contraste else "#ffffff"
    fg = "#ffffff" if alto_contraste else "#1a1a2e"
    card = "#111111" if alto_contraste else "#f4f1fb"
    borda = "#ffd000" if alto_contraste else "#e2d9f3"

    st.markdown(
        f"""
        <style>
          html, body, [class*="st-"] {{ font-size: {tamanho}; }}
          .stApp {{ background-color: {bg}; color: {fg}; }}
          .dor-card {{
            background: {card}; border: 2px solid {borda}; border-radius: 14px;
            padding: 1.1rem 1.3rem; margin-bottom: .8rem;
          }}
          .dor-badge {{
            display:inline-block; background:{ROXO}; color:#fff;
            padding:.2rem .7rem; border-radius:999px; font-weight:700; font-size:.9em;
          }}
          .dor-kicker {{
            color:{ROXO}; font-weight:700; letter-spacing:.04em; text-transform:uppercase;
            font-size:.8em; display:block; margin-bottom:.35rem;
          }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def accessibility_sidebar() -> None:
    with st.sidebar:
        st.markdown("### ♿ Acessibilidade")
        st.toggle("Alto contraste", key="alto_contraste")
        st.radio("Tamanho da fonte", ["Normal", "Grande", "Muito grande"], key="escala_fonte")
        st.divider()
        st.caption("Dør · Residência em IA\n\nCPS · PUC-Campinas · Instituto Eldorado")


def card(html: str) -> None:
    st.markdown(f"<div class='dor-card'>{html}</div>", unsafe_allow_html=True)


# ------------------------------------------------------------------ Dados MOCK
MODELOS_LLM = {
    "Anthropic": ["claude-opus-4-8", "claude-sonnet-5-5", "claude-haiku-5-5"],
    "OpenAI": ["gpt-4o", "gpt-4o-mini"],
    "Ollama (local)": ["llama3.1:8b", "qwen2.5:7b", "phi3:mini"],
}

DOCUMENTOS_INDEXADOS = [
    {"nome": "Edital Vestibular 2026", "tipo": "PDF", "trechos": 142, "status": "Indexado"},
    {"nome": "Manual do Candidato", "tipo": "PDF", "trechos": 88, "status": "Indexado"},
    {"nome": "Cursos de Graduação", "tipo": "HTML", "trechos": 210, "status": "Indexado"},
    {"nome": "Calendário Acadêmico", "tipo": "HTML", "trechos": 36, "status": "Pendente"},
]

NEO4J_NODES = [
    {"no": "Página Inicial", "tipo": "Página", "links": 18},
    {"no": "Vestibular", "tipo": "Seção", "links": 9},
    {"no": "Cursos", "tipo": "Seção", "links": 64},
    {"no": "Edital", "tipo": "Documento", "links": 3},
]

MLOPS_METRICAS = {
    "Latência média (s)": "2,3",
    "Respostas com evidência (%)": "94",
    "Bloqueios pelo Evidence Gate (%)": "6",
    "Satisfação (CSAT)": "4,6",
}
MLOPS_LATENCIA_7D = [2.9, 2.7, 2.6, 2.4, 2.5, 2.3, 2.3]

# ----------------------------------------------------- Consulta MOCK (RAG fake)
SAUDACOES = {"oi", "ola", "olá", "bom dia", "boa tarde", "boa noite",
             "obrigado", "obrigada", "valeu", "ei", "ola!"}

def eh_saudacao(texto: str) -> bool:
    t = texto.strip().lower()
    return any(t == s or t.startswith(s + " ") for s in SAUDACOES)

_BASE = [
    {"titulo": "Edital do Vestibular 2026",
     "url": "https://www.puc-campinas.edu.br/vestibular/edital",
     "evidencia": "Trecho do “Edital Vestibular 2026”: inscrições de 10/01 a 28/02.",
     "fonte": "Edital Vestibular 2026 · p. 2",
     "chaves": ["edital", "vestibular", "inscri", "prova", "data"]},
    {"titulo": "Cursos de Graduação oferecidos",
     "url": "https://www.puc-campinas.edu.br/graduacao",
     "evidencia": "Página “Cursos de Graduação”: 64 cursos por área e campus.",
     "fonte": "Portal · Cursos de Graduação",
     "chaves": ["curso", "gradua", "campus", "area", "área"]},
    {"titulo": "Calendário Acadêmico",
     "url": "https://www.puc-campinas.edu.br/calendario",
     "evidencia": "“Calendário Acadêmico”: início das aulas em 03/02.",
     "fonte": "Portal · Calendário",
     "chaves": ["calend", "aula", "prazo", "semestre"]},
    {"titulo": "Bolsas e Financiamento (ProUni/FIES)",
     "url": "https://www.puc-campinas.edu.br/bolsas",
     "evidencia": "Seção “Bolsas”: ProUni, FIES e bolsas institucionais.",
     "fonte": "Portal · Bolsas",
     "chaves": ["bolsa", "prouni", "fies", "financi", "desconto"]},
    {"titulo": "Como fazer a inscrição",
     "url": "https://www.puc-campinas.edu.br/vestibular/inscricao",
     "evidencia": "Passo a passo de inscrição no vestibular.",
     "fonte": "Portal · Inscrição",
     "chaves": ["inscri", "cadastro", "como", "passo"]},
]

def consultar(texto: str, top_k: int = 4):
    """Devolve no máximo top_k opções ranqueadas (mock de recuperação)."""
    t = texto.strip().lower()
    pontuados = []
    for item in _BASE:
        score = sum(1 for c in item["chaves"] if c in t)
        if score:
            pontuados.append((score, item))
    pontuados.sort(key=lambda x: x[0], reverse=True)
    resultados = [i for _, i in pontuados[:top_k]]
    if not resultados:               # fallback: nada casou
        resultados = _BASE[:top_k]
    return resultados
