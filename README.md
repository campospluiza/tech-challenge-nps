# NPS Preditivo · Tech Challenge Fase 1

Projeto do grupo para o Tech Challenge da Fase 1 da Pós Tech AI Scientist. O objetivo é entender o que move a satisfação dos clientes de um e-commerce (NPS), explicar isso para gestores e, se der tempo, prever a nota antes da pesquisa.

> Repositório criado como **privado**. O enunciado pede repositório **público**: trocar a visibilidade em *Settings → General → Danger Zone* antes da entrega (18/01/2027).

## Squad

| Papel | Pessoa | Responsabilidades |
| --- | --- | --- |
| Product Owner / Analytics Translator | Dani | Problema de negócio, backlog, etapas 1 e 2, narrativa |
| Data Engineer | Felipe | Ingestão, limpeza, dicionário de dados, scripts em `src/`, `requirements.txt` |
| Data Analyst | Fernando | EDA, visualizações, ponto de ruptura, perfis de cliente |
| Data Scientist / ML | Carol | Estratégia de modelagem, validação, métricas, explicabilidade, uso prático |
| Scrum Master / Storyteller | Luiza | Rituais, quadro e prazos; slides, roteiro e vídeo |

## Entregáveis

1. Este repositório (preparação da base, EDA com foco em negócio, modelo opcional).
2. Slides de storytelling para público não técnico.
3. Vídeo executivo de até 5 minutos.

## Etapas do case

1. Entendimento do negócio
2. Definição da target
3. EDA com foco em negócio
4. Modelo preditivo (opcional)

## Base de dados

`data/raw/desafio_nps_fase_1.csv`: 2.500 pedidos, 19 colunas (cliente, pedido, entrega, atendimento, `nps_score`, `repeat_purchase_30d`, `complaints_count`, `csat_internal_score`). Fonte: repositório de material do curso. O dicionário de dados fica em `docs/dicionario_dados.md`.

**Atenção:** `nps_score` é a nota individual (0 a 10, com casas decimais). O NPS da empresa é % promotores (9–10) − % detratores (0–6). `repeat_purchase_30d` e `csat_internal_score` podem ser coletadas depois ou junto do NPS (risco de vazamento no modelo).

## Estrutura

```
tech-challenge-nps/
├── data/
│   ├── raw/          base original (não editar)
│   └── processed/    base tratada (gerada pelo notebook 01)
├── notebooks/
│   ├── 01_preparacao.ipynb
│   ├── 02_eda.ipynb
│   └── 03_modelo.ipynb
├── src/              funções reutilizáveis
├── models/           modelo salvo
├── reports/          figuras e slides
├── docs/             dicionário de dados e textos das etapas 1 e 2
├── requirements.txt
└── README.md
```

## Como reproduzir

```bash
git clone https://github.com/campospluiza/tech-challenge-nps.git
cd tech-challenge-nps
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Rode os notebooks na ordem 01 → 02 → 03.

## Como trabalhamos

- Quadro kanban: Backlog → Doing → Review → Done. Uma issue por pergunta do enunciado.
- Fluxo: issue → branch (`tipo/descricao-curta`, ex.: `feat/limpeza-base`) → pull request → review → merge na `main`.
- Ninguém faz merge do próprio PR. Todo notebook é revisado por outra pessoa.
- Rituais: planning no primeiro dia de cada sprint (30 min), daily assíncrona no grupo (fiz / vou fazer / travado em), review no último dia (30 min) com retro de 10 min.

### Combinados de código

- Variáveis em `snake_case` e em inglês, como no dicionário.
- Markdown explicando cada bloco e cada conclusão.
- Seed fixa e caminhos relativos (use `src/config.py`).
- Notebook roda de cima a baixo sem erro antes do PR.
- Gráficos com título e eixos em português, salvos em `reports/figures/`.

## Cronograma

Replanejado em 11/12, quando o repo e o quadro foram compartilhados. A entrega continua em 18/01.

| Sprint | Datas | Foco |
| --- | --- | --- |
| 1 | 11–15/12 | Setup, limpeza da base, dicionário, etapas 1 e 2. Base tratada até 15/12 |
| 2 | 16–22/12 | EDA, detratores, ponto de ruptura, perfis. Checkpoint de insights em 22/12 |
| Festas | 23/12–04/01 | Só tarefas assíncronas: baseline do modelo, pipeline em `src/` |
| 3 | 05–11/01 | Modelo final, uso prático, slides |
| 4 | 12–18/01 | README, vídeo, teste do repo do zero, entrega em 18/01 |
