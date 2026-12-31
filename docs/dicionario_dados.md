# Dicionário de dados

Base: `data/raw/desafio_nps_fase_1.csv` · 2.500 linhas (uma por pedido) · 19 colunas · sem nulos · `order_id` único.

A base não traz documentação de campos. **Significados, unidades e momento de coleta foram inferidos** pelos nomes e valores; confirmar com o enunciado.

**Momento** (em relação à pesquisa NPS, supondo que ela é enviada após a entrega):
**Antes** = já disponível no envio · **Depois** = só existe depois · **A confirmar** = pode mudar após o envio.

| Coluna | Tipo | Significado | Unidade | Momento |
| --- | --- | --- | --- | --- |
| `customer_id` | inteiro | Identificador do cliente | — | Antes |
| `customer_age` | inteiro | Idade do cliente | anos | Antes |
| `customer_region` | texto | Região (Norte, Nordeste, Centro-Oeste, Sudeste, Sul) | — | Antes |
| `customer_tenure_months` | inteiro | Tempo como cliente | meses | Antes |
| `order_id` | inteiro | Identificador do pedido | — | Antes |
| `order_value` | decimal | Valor do pedido (antes ou depois do desconto: a confirmar) | moeda (presumida R$) | Antes |
| `items_quantity` | inteiro | Quantidade de itens | itens | Antes |
| `discount_value` | decimal | Desconto concedido | moeda (presumida R$) | Antes |
| `payment_installments` | inteiro | Número de parcelas | parcelas | Antes |
| `delivery_time_days` | inteiro | Tempo de entrega (real ou prometido: a confirmar) | dias | Antes |
| `delivery_delay_days` | inteiro | Atraso na entrega | dias | Antes |
| `freight_value` | decimal | Valor do frete | moeda (presumida R$) | Antes |
| `delivery_attempts` | inteiro | Tentativas de entrega | tentativas | Antes |
| `customer_service_contacts` | inteiro | Contatos com o atendimento | contatos | A confirmar |
| `resolution_time_days` | inteiro | Tempo de resolução do atendimento | dias | A confirmar |
| `nps_score` | decimal | Nota do cliente, de 0 a 10 (**target**) | pontos | É a própria pesquisa |
| `repeat_purchase_30d` | inteiro (0/1) | Recompra em 30 dias. Igual a `nps_score >= 8` em todas as linhas | — | Depois |
| `complaints_count` | inteiro | Número de reclamações (período de contagem desconhecido) | reclamações | A confirmar |
| `csat_internal_score` | decimal | Índice interno de satisfação, de 0 a 10 | pontos | A confirmar |

## Colunas criadas pelo notebook 01

| Coluna | Tipo | Significado |
| --- | --- | --- |
| `order_value_outlier` | 0/1 | Acima de Q3 + 1,5 × IQR |
| `discount_value_outlier` | 0/1 | Acima de Q3 + 1,5 × IQR |
| `discount_gt_order_value` | 0/1 | Desconto maior que o valor do pedido |
| `nps_category` | texto | detrator / neutro / promotor. **Só é criada após a decisão da regra de corte** |

## Origem de `repeat_purchase_30d` e `csat_internal_score`

Não informada na base nem no README.

- **`repeat_purchase_30d`:** determinada pela nota (vazamento). Não usar no modelo.
- **`csat_internal_score`:** 90% da variação é explicada por tempo de resolução, atraso, contatos e reclamações. Provável índice calculado (inferência).