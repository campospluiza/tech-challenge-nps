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

## 4. Modelo preditivo

### Objetivo

Desenvolver um modelo de classificação capaz de identificar o risco de insatisfação do cliente após a confirmação do pedido e antes da conclusão da entrega, permitindo que a empresa avalie a possibilidade de ações preventivas para melhorar a experiência do consumidor.

### Definição da variável-alvo (target)

Foi adotada uma abordagem de classificação binária, utilizando a nota NPS arredondada para o inteiro mais próximo:

- **Classe 1 — Detrator:** notas de 0 a 6.
- **Classe 0 — Não detrator:** notas de 7 a 10, agrupando clientes neutros e promotores.

A base apresenta desbalanceamento entre as classes, com aproximadamente 80% de registros classificados como detratores e 20% como não detratores.

### Seleção das variáveis preditoras

Foram consideradas variáveis relacionadas ao perfil do cliente e às características do pedido, como:

- Idade do cliente;
- Região;
- Tempo de relacionamento com a empresa;
- Valor do pedido;
- Quantidade de itens;
- Valor do desconto;
- Quantidade de parcelas;
- Valor do frete;
- Prazo de entrega (`delivery_time_days`).

A inclusão do prazo de entrega considera a premissa de que essa informação representa uma previsão disponível no momento da confirmação do pedido. Essa premissa precisa ser validada com a documentação da base.

Variáveis potencialmente associadas a informações posteriores à experiência de entrega, como reclamações, contatos com atendimento e tempo de resolução, não foram utilizadas no modelo inicial, para reduzir o risco de vazamento de dados (*data leakage*).

### Estratégia de modelagem

Foram avaliadas as seguintes abordagens:

- **Baseline:** Dummy Classifier, utilizado como referência inicial;
- **Regressão Logística:** modelo de classificação utilizado como primeira abordagem;
- **Regressão Logística com balanceamento:** aplicação de `class_weight='balanced'` para considerar o desbalanceamento das classes;
- **Random Forest:** modelo baseado em árvores de decisão, utilizado para avaliar relações não lineares entre as variáveis.

A base foi dividida em conjuntos de treinamento e teste, na proporção de 80% e 20%, respectivamente, utilizando estratificação para preservar a distribuição das classes.

### Avaliação e validação

A avaliação considerou métricas de classificação, incluindo acurácia, precisão, recall, F1-score, matriz de confusão e ROC-AUC.

Também foi realizada validação cruzada estratificada com cinco divisões (*Stratified K-Fold*).

Resultados médios de ROC-AUC na validação cruzada:

| Modelo | ROC-AUC médio | Desvio padrão |
|---|---:|---:|
| Regressão Logística | 0,4814 | 0,0120 |
| Random Forest | 0,5087 | 0,0198 |

Os resultados indicam desempenho próximo ao de uma classificação aleatória, demonstrando que as variáveis disponíveis não apresentam, nesta etapa, capacidade preditiva suficiente para identificar os detratores com confiabilidade.

### Interpretabilidade

A análise de importância das variáveis do Random Forest indicou maior participação de características relacionadas ao valor do pedido, frete, descontos e tempo de relacionamento com o cliente.

Entretanto, a importância calculada pelo modelo não representa causalidade e deve ser interpretada com cautela, especialmente diante do baixo desempenho preditivo obtido.

### Aplicação prática e limitações

A proposta de aplicação consiste em utilizar o modelo como apoio à identificação preventiva de pedidos com maior risco de insatisfação, possibilitando que a empresa avalie intervenções antes da conclusão da entrega.

Contudo, considerando os resultados obtidos, o modelo ainda não deve ser utilizado em produção ou para decisões operacionais automatizadas.

Como próximos passos, recomenda-se revisar a qualidade e a disponibilidade temporal das variáveis, investigar novos atributos relacionados à experiência de compra e logística, testar outras estratégias de modelagem e reavaliar o desempenho em uma base mais representativa.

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
