# Dør — Frontend (modelo visual) · v2

Modelo visual do frontend do **Dør** (extensão de navegação assistida por voz e IA
para acessibilidade), em **Streamlit**. A v2 reflete o **produto real** e é guiada pelos
**requisitos da pesquisa** com o grupo-alvo.

## Quatro partes

1. **Início** — o produto: *“o que você procura?”* → **≤ 4 opções** + **guia visual (halo)**;
   o Dør **indica e orienta**, a pessoa **decide e clica**. Redes neurais locais e estado real.
2. **Requisitos** — a pesquisa (AS-IS → TO-BE) que guia o produto. Mapa *necessidade → feature*.
   Requisitos antes da tecnologia *(alinhado à call de 02/12)*.
3. **Configuração** — visão do gestor: modelos locais (ONNX/Transformers.js), back-end
   multiagente + RAG (planejado) e avaliação com **métricas reais** (success@k).
4. **Usuário** — assistência adaptativa: **🧭 orientar** (responder + áudio + passo a passo)
   ou **✨ adaptar a página** (destacar/ampliar) — resolve o *“editar ou mandar resposta”* da call.

## Acessibilidade (o produto se demonstrando)

Painel na barra lateral, espelhando a **Seção 5** da pesquisa: tamanho do texto, ampliar
ícones, alto contraste, destacar botões/links, reduzir ruído, modalidade (visual/áudio) e
velocidade da leitura. As preferências ficam na **URL** (mantidas ao recarregar e
compartilháveis — demonstra a persistência da Seção 5.3). Inclui *skip link*, foco visível,
alvos grandes e `prefers-reduced-motion`. A leitura por áudio usa a **Web Speech API** real.

## Rótulos honestos

🟢 **real** (já existe no repo) · 🟠 **planejado** (back-end do Guilherme, em integração) ·
⚪ **mock** (só para o modelo visual). O app não inventa dados nem resultados de pesquisa.

## Como rodar

```bash
source .venv/bin/activate          # na raiz do repo reia
pip install -r frontend-streamlit/requirements.txt
streamlit run frontend-streamlit/app.py
```

> Próxima fase: trocar as funções mock de `shared.py` (`consultar`, dados de config) por
> chamadas ao back-end real (`Projeto-dor-acessibilidade` / multiagente + RAG).
