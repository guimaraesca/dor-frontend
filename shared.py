"""Utilidades compartilhadas, acessibilidade e dados do frontend Dør (v2).

v2 — o modelo visual passa a refletir o PRODUTO real (a extensão de navegação
assistida por voz) e a ser guiado pelos REQUISITOS da pesquisa com o grupo-alvo
(AS-IS → TO-BE). O painel de acessibilidade é o próprio produto se demonstrando.

Rótulos honestos:
  • "real"      → já existe/validado no repositório (extensão, redes locais, testes).
  • "mock"      → dado fictício só para o modelo visual.
  • "planejado" → back-end multiagente + RAG (Projeto-dor-acessibilidade / Guilherme),
                  em integração — ainda não concluído.
"""
from __future__ import annotations
import streamlit as st

# ------------------------------------------------------------------- Identidade
ROXO = "#8a63d2"          # acento / preenchimentos
ROXO_ESCURO = "#5e3fa3"   # texto/links sobre branco (contraste AA)

PROJETO = {
    "nome": "Dør",
    "subtitulo": "Navegação web assistida por voz e IA, com foco em acessibilidade",
    "instituicoes": "CPS · PUC-Campinas · Instituto Eldorado — Residência em IA",
    "repo": "GuiGuedes10/Dor-Residencia-Eldorado",
    "entrega": "11/12/2026",
}

# Escala divergente ColorBrewer RdYlBu — segura para daltonismo (usada no "halo").
# A cor NUNCA é a única pista: o guia também encolhe ao se aproximar do alvo.
HALO = {"longe": "#d73027", "quase": "#fdae61", "perto": "#4575b4"}


# ============================================================== Acessibilidade
# Preferências espelham a Seção 5.2 da pesquisa (recursos a personalizar).
PREFS_DEFAULT = {
    "escala_fonte": "Normal",          # tamanho dos textos
    "ampliar_icones": False,           # tamanho das imagens e ícones
    "alto_contraste": False,           # cores e contraste
    "destacar_elementos": False,       # destaque de botões e links
    "reduzir_ruido": False,            # quantidade de informação na tela
    "modalidade": "Visual + áudio",    # Seção 5.1 — modalidade assistiva
    "velocidade_audio": 1.0,           # velocidade da leitura por áudio
}
_QP_BOOL = {"ampliar_icones", "alto_contraste", "destacar_elementos", "reduzir_ruido"}


def _seed_prefs_from_url() -> None:
    """Semeia as preferências a partir da URL (só na 1ª carga da sessão).

    Demonstra a Seção 5.3 da pesquisa ("manter preferências para os próximos
    acessos"): a URL carrega e compartilha as escolhas do usuário.
    """
    qp = st.query_params
    for chave, padrao in PREFS_DEFAULT.items():
        if chave in st.session_state:
            continue
        if chave in qp:
            valor = qp[chave]
            if chave in _QP_BOOL:
                valor = valor == "1"
            elif chave == "velocidade_audio":
                try:
                    valor = float(valor)
                except ValueError:
                    valor = padrao
            st.session_state[chave] = valor
        else:
            st.session_state[chave] = padrao


def _sync_prefs_to_url() -> None:
    """Grava as preferências atuais na URL (persistência + compartilhável)."""
    novo = {}
    for chave in PREFS_DEFAULT:
        v = st.session_state.get(chave, PREFS_DEFAULT[chave])
        if chave in _QP_BOOL:
            novo[chave] = "1" if v else "0"
        else:
            novo[chave] = str(v)
    try:
        st.query_params.update(novo)
    except Exception:
        pass  # nunca quebrar a UI por causa da URL


def prefs() -> dict:
    """Snapshot das preferências de acessibilidade ativas."""
    return {k: st.session_state.get(k, v) for k, v in PREFS_DEFAULT.items()}


def accessibility_sidebar() -> None:
    """Painel de acessibilidade — o produto se demonstrando (Seções 5.1/5.2)."""
    _seed_prefs_from_url()
    with st.sidebar:
        st.markdown("### ♿ Acessibilidade")
        st.caption("Ajuste e o app inteiro se adapta. Suas escolhas ficam na URL "
                   "(mantidas ao recarregar e compartilháveis).")

        st.radio("Tamanho do texto", ["Normal", "Grande", "Muito grande"],
                 key="escala_fonte")
        st.toggle("Ampliar ícones e imagens", key="ampliar_icones")
        st.toggle("Alto contraste", key="alto_contraste",
                  help="Preto/amarelo — foco em quem distingue mal cores e baixo contraste.")
        st.toggle("Destacar botões e links", key="destacar_elementos",
                  help="Contorno forte nos elementos interativos.")
        st.toggle("Reduzir ruído visual", key="reduzir_ruido",
                  help="Menos enfeites; foco no essencial.")

        st.divider()
        st.radio("Modalidade", ["Visual", "Áudio", "Visual + áudio"], key="modalidade",
                 help="Como você prefere receber a assistência.")
        st.slider("Velocidade da leitura por áudio", 0.6, 1.4, key="velocidade_audio",
                  step=0.1)

        st.divider()
        st.caption(f"{PROJETO['nome']} · {PROJETO['instituicoes']}")
    _sync_prefs_to_url()


def apply_global_style() -> None:
    """CSS global que responde às preferências (contraste, tamanho, destaque)."""
    p = prefs()
    tamanho = {"Normal": "1.0rem", "Grande": "1.22rem", "Muito grande": "1.5rem"}[p["escala_fonte"]]
    icone = "1.5em" if p["ampliar_icones"] else "1em"

    if p["alto_contraste"]:
        bg, fg, card_bg, borda, link = "#000000", "#ffffff", "#0a0a0a", "#ffd400", "#66d9ff"
        acento = "#ffd400"
    else:
        bg, fg, card_bg, borda, link = "#ffffff", "#1a1a2e", "#f4f1fb", "#d9cdf0", ROXO_ESCURO
        acento = ROXO

    # destaque de elementos interativos (Seção 4.1 — destacar botões e links)
    realce = (f"""
      .stButton>button, .stTextInput input, a {{
        outline: 3px solid {acento} !important; outline-offset: 2px;
      }}""" if p["destacar_elementos"] else "")

    # reduzir ruído visual (Seção 5.2 — quantidade de informação)
    ruido = (""".dor-card{box-shadow:none !important;} hr{opacity:.35;}"""
             if p["reduzir_ruido"] else "")

    st.markdown(
        f"""
        <a href="#conteudo" class="dor-skip">Pular para o conteúdo</a>
        <style>
          :root {{ --dor-acento:{acento}; --dor-borda:{borda}; }}
          html, body, [class*="st-"], .stMarkdown, p, li, label {{ font-size:{tamanho}; }}
          .stApp {{ background:{bg}; color:{fg}; }}
          h1,h2,h3,h4 {{ color:{fg}; }}
          a {{ color:{link}; }}
          /* a barra de controles também respeita o contraste */
          section[data-testid="stSidebar"] {{ background:{card_bg} !important; border-right:2px solid {borda}; }}
          section[data-testid="stSidebar"] * {{ color:{fg}; }}
          [data-testid="stMarkdownContainer"] svg,
          .dor-emoji {{ font-size:{icone}; }}

          /* alvos grandes e foco visível (WCAG 2.4.7 / 2.5.5) */
          .stButton>button {{ min-height:2.9rem; border-radius:10px; font-weight:600; }}
          *:focus-visible {{ outline:3px solid {acento}; outline-offset:2px; border-radius:4px; }}

          .dor-skip {{
            position:absolute; left:-999px; top:0; z-index:9999;
            background:{acento}; color:#000; padding:.5rem .9rem; border-radius:0 0 8px 0;
          }}
          .dor-skip:focus {{ left:0; }}

          .dor-card {{
            background:{card_bg}; border:2px solid {borda}; border-radius:14px;
            padding:1.05rem 1.25rem; margin-bottom:.8rem;
          }}
          .dor-badge {{
            display:inline-block; background:{acento}; color:{'#000' if p['alto_contraste'] else '#fff'};
            padding:.2rem .7rem; border-radius:999px; font-weight:700; font-size:.9em;
          }}
          .dor-kicker {{
            color:{acento}; font-weight:700; letter-spacing:.04em; text-transform:uppercase;
            font-size:.8em; display:block; margin-bottom:.35rem;
          }}
          .dor-tag {{ font-size:.72em; font-weight:700; padding:.12rem .5rem; border-radius:6px;
            border:1px solid {borda}; }}
          .dor-real {{ color:#1b7f3b; border-color:#1b7f3b; }}
          .dor-plan {{ color:#b26a00; border-color:#b26a00; }}
          .dor-mock {{ color:#555; }}

          /* ---- layout compacto: menos barra de rolagem ---- */
          .block-container, [data-testid="stMainBlockContainer"] {{
            padding-top:1.3rem !important; padding-bottom:1.6rem !important;
          }}
          [data-testid="stVerticalBlock"] {{ gap:.55rem; }}
          [data-testid="stHorizontalBlock"] {{ gap:.75rem; }}
          h1 {{ font-size:1.8rem !important; line-height:1.15; margin:.05rem 0 .2rem !important; }}
          h2 {{ font-size:1.28rem !important; margin:.6rem 0 .12rem !important; padding:0 !important; }}
          h3 {{ font-size:1.12rem !important; margin:.55rem 0 .12rem !important; padding:0 !important; }}
          h4 {{ margin:.15rem 0 .05rem !important; }}
          hr {{ margin:.4rem 0 !important; }}
          .dor-card {{ padding:.65rem .85rem !important; margin-bottom:.4rem !important; }}
          [data-testid="stMetric"] {{ padding:0; }}
          [data-testid="stExpander"] {{ margin:.1rem 0; }}
          .stAlert {{ padding:.55rem .9rem; }}
          [data-testid="stCaptionContainer"] p {{ margin-bottom:0; }}
          {realce}
          {ruido}
          @media (prefers-reduced-motion: reduce) {{ * {{ transition:none !important; animation:none !important; }} }}
        </style>
        <div id="conteudo"></div>
        """,
        unsafe_allow_html=True,
    )


def card(html: str) -> None:
    st.markdown(f"<div class='dor-card'>{html}</div>", unsafe_allow_html=True)


def tag(texto: str, tipo: str = "real") -> str:
    """Selo inline: real (verde) / planejado (âmbar) / mock (cinza)."""
    classe = {"real": "dor-real", "planejado": "dor-plan", "mock": "dor-mock"}.get(tipo, "dor-mock")
    return f"<span class='dor-tag {classe}'>{texto}</span>"


def falar(texto: str, key: str) -> None:
    """Botão "ouvir" real: usa a Web Speech API do navegador (pt-BR).

    Demonstra a modalidade por áudio (mesma API usada pela extensão). Respeita a
    velocidade escolhida no painel. Em áudio/visual+áudio, lê automaticamente.
    """
    import html as _html
    import streamlit.components.v1 as components
    p = prefs()
    auto = "true" if p["modalidade"] in ("Áudio", "Visual + áudio") else "false"
    seguro = _html.escape(texto).replace("\n", " ")
    components.html(
        f"""
        <div style="font-family:sans-serif">
          <button onclick="falarDor_{key}()" aria-label="Ouvir a resposta"
            style="min-height:2.9rem;padding:.5rem 1rem;border-radius:10px;border:2px solid {ROXO};
                   background:{ROXO};color:#fff;font-weight:700;cursor:pointer">🔊 Ouvir</button>
          <button onclick="window.speechSynthesis.cancel()" aria-label="Parar a leitura"
            style="min-height:2.9rem;padding:.5rem 1rem;border-radius:10px;border:2px solid {ROXO};
                   background:#fff;color:{ROXO_ESCURO};font-weight:700;cursor:pointer">⏹ Parar</button>
        </div>
        <script>
          const txt_{key} = "{seguro}";
          function falarDor_{key}() {{
            try {{
              window.speechSynthesis.cancel();
              const u = new SpeechSynthesisUtterance(txt_{key});
              u.lang = "pt-BR"; u.rate = {p['velocidade_audio']};
              window.speechSynthesis.speak(u);
            }} catch (e) {{}}
          }}
          if ({auto}) {{ setTimeout(falarDor_{key}, 350); }}
        </script>
        """,
        height=60,
    )


# ============================================================ Dados do produto
# Tópicos reais que o classificador local da extensão reconhece (models/intent.json).
TOPICOS = ["vestibular", "cursos", "extensão", "concursos", "bolsas", "pós", "contato"]

# Redes neurais REAIS do repositório (README · extension/ · reia/).
REDES_NEURAIS = [
    {"nome": "Classificador de tópicos", "local": "extension/models/intent.json",
     "tipo": "MLP bag-of-words", "papel": "Frase → tópico do portal", "estado": "real"},
    {"nome": "Rede do \"halo\"", "local": "extension/nn.js",
     "tipo": "MLP 5→8→1 (treinável pelo usuário)",
     "papel": "Mede, a cada movimento, o quanto você está \"dando certo\"", "estado": "real"},
    {"nome": "Ranqueamento semântico on-device", "local": "extension/vendor/…/reia-finetunado",
     "tipo": "Sentence-transformers · ONNX int8 fine-tunado (Transformers.js)",
     "papel": "Ordena os links por significado, no navegador", "estado": "real"},
    {"nome": "Rede de intenção de referência", "local": "reia/neural/",
     "tipo": "MLP PyTorch 58→16→3 + 4 estágios de rejeição (fallback puro)",
     "papel": "Base matemática testável; prefere não decidir a decidir errado", "estado": "real"},
]

# Métricas REAIS (README): avaliação do produto, não latência fictícia.
METRICAS_REAIS = {
    "succ@1 (fine-tune)": "68%",
    "succ@3": "84%",
    "Ganho do fine-tune pt-BR": "+25pp",
    "Testes (pytest · standalone)": "297 · 160",
}

# Back-end multiagente + RAG — PLANEJADO (Projeto-dor-acessibilidade / Guilherme).
AGENTES_BACKEND = [
    {"nome": "coordinator_agent", "papel": "Interpreta a intenção, faz triagem e "
     "distribui tarefas; fast-path para saudações; rejeita consultas vazias.", "estado": "planejado"},
    {"nome": "rag_agent", "papel": "Autoridade factual: RAG estrito sobre editais/manuais + "
     "navegação em grafo (Neo4j), com Evidence Gate e validação de fontes.", "estado": "planejado"},
]

MODELOS_LLM = {
    "Local (extensão)": ["reia-finetunado (ONNX int8)", "intent.json (MLP)"],
    "Anthropic": ["claude-opus-4-8", "claude-sonnet-5-5", "claude-haiku-5-5"],
    "Ollama (local)": ["llama3.1:8b", "qwen2.5:7b"],
}

DOCUMENTOS_INDEXADOS = [  # mock — base de conhecimento do back-end planejado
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


# ============================= Requisitos da pesquisa (AS-IS → TO-BE → produto)
# Fonte: "Pesquisa de Acessibilidade Digital — Projeto Dør" (Challenge 2).
# São os requisitos do instrumento; as entrevistas com o grupo-alvo são o próximo passo.
REQUISITOS = [
    {"secao": "2 · Perfil funcional", "fase": "AS-IS",
     "necessidade": "Baixa visão: textos pequenos, baixo contraste, ícones e botões difíceis de achar.",
     "feature": "Painel de acessibilidade: tamanho, contraste, ampliar ícones, destacar elementos."},
    {"secao": "2 · Perfil funcional", "fase": "AS-IS",
     "necessidade": "Usa zoom, lupa, alto contraste, leitor de tela, comandos de voz — às vezes depende de outra pessoa.",
     "feature": "Entrada por voz + leitura por áudio; tudo local, sem depender de terceiros."},
    {"secao": "3 · Experiência de navegação", "fase": "AS-IS",
     "necessidade": "Dificuldade de localizar informação e o link certo em páginas cheias; cliques errados; desistência.",
     "feature": "\"O que você procura?\" → ≤4 opções ranqueadas (reduz o ruído de centenas de links)."},
    {"secao": "4 · Acessibilidade adaptativa", "fase": "TO-BE",
     "necessidade": "Ampliar, aumentar contraste, personalizar cores, destacar botões/links, reduzir ruído visual.",
     "feature": "Adaptação da página em tempo de navegação (contraste, ampliação seletiva, destaque)."},
    {"secao": "4 · Acessibilidade adaptativa", "fase": "TO-BE",
     "necessidade": "Navegação por voz, orientação passo a passo e resumo do que há na página.",
     "feature": "Guia que acompanha o mouse até o alvo (halo) + passo a passo + resumo por áudio."},
    {"secao": "5 · Autonomia e personalização", "fase": "TO-BE",
     "necessidade": "Escolher a modalidade (visual/áudio), personalizar recursos e manter as preferências.",
     "feature": "Seletor de modalidade + preferências persistidas na URL (mantidas e compartilháveis)."},
    {"secao": "5 · Autonomia e personalização", "fase": "TO-BE",
     "necessidade": "Navegar com mais independência — encontrar, compreender e concluir tarefas sozinho.",
     "feature": "Dør indica e orienta; quem decide e clica é a pessoa (preserva a autonomia)."},
]


# ---------------------------------------------------- Consulta MOCK (RAG fake)
SAUDACOES = {"oi", "ola", "olá", "bom dia", "boa tarde", "boa noite",
             "obrigado", "obrigada", "valeu", "ei", "ola!"}

def eh_saudacao(texto: str) -> bool:
    t = texto.strip().lower()
    return any(t == s or t.startswith(s + " ") for s in SAUDACOES)

_BASE = [
    {"titulo": "Edital do Vestibular 2026", "topico": "vestibular",
     "url": "https://www.puc-campinas.edu.br/vestibular/edital",
     "evidencia": "Trecho do “Edital Vestibular 2026”: inscrições de 10/01 a 28/02.",
     "fonte": "Edital Vestibular 2026 · p. 2",
     "passos": ["Abra o menu Vestibular", "Clique em Edital 2026", "Veja as datas no topo da página"],
     "chaves": ["edital", "vestibular", "inscri", "prova", "data"]},
    {"titulo": "Cursos de Graduação oferecidos", "topico": "cursos",
     "url": "https://www.puc-campinas.edu.br/graduacao",
     "evidencia": "Página “Cursos de Graduação”: 64 cursos por área e campus.",
     "fonte": "Portal · Cursos de Graduação",
     "passos": ["Abra Graduação", "Filtre por área de interesse", "Abra o curso para ver a grade"],
     "chaves": ["curso", "gradua", "campus", "area", "área"]},
    {"titulo": "Calendário Acadêmico", "topico": "cursos",
     "url": "https://www.puc-campinas.edu.br/calendario",
     "evidencia": "“Calendário Acadêmico”: início das aulas em 03/02.",
     "fonte": "Portal · Calendário",
     "passos": ["Abra Calendário Acadêmico", "Procure o semestre atual", "Veja as datas de aula e prazos"],
     "chaves": ["calend", "aula", "prazo", "semestre"]},
    {"titulo": "Bolsas e Financiamento (ProUni/FIES)", "topico": "bolsas",
     "url": "https://www.puc-campinas.edu.br/bolsas",
     "evidencia": "Seção “Bolsas”: ProUni, FIES e bolsas institucionais.",
     "fonte": "Portal · Bolsas",
     "passos": ["Abra Bolsas e Financiamento", "Escolha o tipo de bolsa", "Veja os requisitos e prazos"],
     "chaves": ["bolsa", "prouni", "fies", "financi", "desconto"]},
    {"titulo": "Como fazer a inscrição", "topico": "vestibular",
     "url": "https://www.puc-campinas.edu.br/vestibular/inscricao",
     "evidencia": "Passo a passo de inscrição no vestibular.",
     "fonte": "Portal · Inscrição",
     "passos": ["Abra Inscrição", "Crie seu cadastro", "Preencha os dados e confirme"],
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
    if not resultados:
        resultados = _BASE[:top_k]
    return resultados
