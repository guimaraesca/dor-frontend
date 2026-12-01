# Dør — Frontend (modelo visual)

Protótipo visual do frontend do **Dør** (extensão de IA para acessibilidade no
portal da PUC-Campinas), feito em **Streamlit**. Três partes:

1. **Início** — explica o projeto (problema, agentes, fluxo).
2. **Configuração** — visão do gestor de produto: modelo LLM, agentes, RAG,
   base de conhecimento (Neo4j + vetorial) e MLOps.
3. **Usuário** — a experiência de quem usa: "o que você procura?" → até 4 opções
   com fonte/evidência.

> ⚠️ Dados **mock**. A integração real com o backend
> (`Projeto-dor-acessibilidade` / multiagente + RAG) é a próxima fase:
> trocar as funções de `shared.py` (`consultar`, dados de config) por chamadas à API.

## Como rodar

```bash
source .venv/bin/activate          # na raiz do repo reia
pip install -r frontend-streamlit/requirements.txt
streamlit run frontend-streamlit/app.py
```

## Acessibilidade
Na barra lateral: **alto contraste** e **tamanho da fonte**. Tema com destaque
roxo (#8a63d2) e contraste pensado para WCAG.
