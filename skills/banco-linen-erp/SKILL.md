---
name: "banco-linen-erp"
description: "Knowledge of the Linen ERP Firebird 5 database: structure, sales domain and calculation rules. Use when writing SQL, views or reports on this database."
---

# Linen database (Firebird 5)

Database: `C:\Linen\Dados\Linen.fdb`, charset ISO8859_1, dialect 3. 388 tables, 353 procedures and 103 triggers. A food-service ERP (tables, counter, delivery, POS).

The full map (`mapa_banco_linen.zip`: one file per table/procedure, `VENDAS.md`, `estrutura.json`, `dependencias.csv`) is kept by the user. When you need detail on a table or procedure not covered here, ask for that zip. If the structure changed, ask them to rerun `extrair_linen.bat`: it uses isql -x and produces `estrutura.sql` + `dependencias_e_registros.txt`.

## Validating SQL without access to the database

Download Firebird 5 for Linux from GitHub (FirebirdSQL/firebird releases, linux-x64.tar.gz). Extract the buildroot and install libtommath1 via apt. Create an empty ISO8859_1 database and load `estrutura.sql`: strip the CRs and remove `COLL-VERSION=...;ICU-VERSION=...;` from the UNICODE_NUMERIC collation. Use embedded mode: FIREBIRD=/path/opt/firebird and LD_LIBRARY_PATH=$FIREBIRD/lib. Then create the views and test with inserted data (PRODUTO has many NOT NULL fields).

## Sales: where they are

- **ATENDIMENTO** (394k) / **ITEMATENDIMENTO** (1.7M) / **ITEMPAGTOATENDIMENTO** (541k): practically all revenue.
- VENDA / ITEMVENDA / ITEMPAGTOVENDA: rarely used (~110 sales). ORDSERVICO is empty.
- Delivery: DELIVERY_PEDIDO, TELEENTREGA. Fractions and flavours: AGRUPAMENTO (procedure LISTA_AGRUPAMENTOS). Tax: NFMATERIAL / ITEMNFM.
- There is no FK from ITEMATENDIMENTO to ATENDIMENTO: the link is only through ATEND_NUMERO.
- Payment → FINALIZADORA (FIN_CODIGO, FIN_DESCRICAO, FIN_TIPOFINANCEIRO 'V' = paid immediately, "à vista"); ABCX_NUMERO → ABERTURACAIXA → CAIXA.
- Product → GRUPOPRODUTO (GRP_NOME), SETOR (SET_NOME), MARCA (MARCA_DESCRICAO).
- Staff/waiter and customer → CLIENTE (CLI_NOME, CLI_NOMEFANTASIA); staff have extra data in COLABORADOR.

## Statuses

- ATEND_SITUACAO: A open, F closed, P (treated as closed), C cancelled.
- ITA_SITUACAO: A active, E deleted.
- ITPATE_SITUACAO: A active.
- VEN_SITUACAO: A / F / C.

## Standard calculation rule (used by most procedures)

- Closed document: ATEND_SITUACAO IN ('F','P').
- Valid item: ITA_SITUACAO <> 'E'.
- Net of the ticket: ATEND_TOTAL - ATEND_DESCONTO.
- Net of the item: ITA_VALORCOMTAXA * (1 - ATEND_DESCONTO / NULLIF(ATEND_TOTAL,0)). ITA_TOTAL excludes the service charge; ITA_VALORCOMTAXA includes it.
- Cost: ITA_CUSTO is per unit, written by trigger ITA_CUSTO (ATUALIZA_PRECOCUSTO, parameter 261). The trigger rewrites the cost on every UPDATE.
- Received: ITPATE_VALOR - ITPATE_TROCO.
- VENDA: gross = VEN_BRUTO + VEN_ACRESCIMO + VEN_ENCARGOS; the discount is apportioned by ITV_TOTAL over that gross.

## Known inconsistencies in the procedures

- REL_CMV, REL_QTDE_PESSOAS_ATENDIMENTO and the FECHAMENTO_CAIXA discount treat only 'F' as closed.
- ITA_SITUACAO: 17 places use <> 'E' and 19 use = 'A'.
- REL_VENDAS_SIMPLES computes the value from the sum of payments (VALOR - TROCO + DESCONTO); REL_VENDAS_COM_FINANCEIRO uses VALOR - TROCO.
- REL_ITENS_POR_TURNO recomputes the charge with ATEND_TAXA; REL_CMV uses ITA_TOTAL - ITA_ACRESCIMO.
- REL_ITENS_MAIS_VENDIDOS and REL_QTDE_PESSOAS_ATENDIMENTO divide by ATEND_TOTAL without NULLIF.
- CONSULTA_VENDAS_RESUMO uses UNION without ALL.
- No procedure uses ATEND_TAXAENTREGA, ATEND_DESCSUBSIDIADO or ATEND_DIARIA.
- ATENDIMENTO has no index on its date columns.

## Unified views (final version, package vendas_linen_todos_relatorios.zip, 23/11/2026)

- VW_VENDA_DOCUMENTO: header. FECHADO, VALOR_BRUTO/DESCONTO/LIQUIDO, DATAHORA_LANCAMENTO (= date + start, no coalesce), EXER_CODIGO, HORA_INICIO/TERMINO, TIPO_DOCUMENTO.
- VW_VENDA_ITEM: item. VALIDO (document closed and item not deleted), ITEM_ATIVO (item only), VALOR_BRUTO, VALOR_TAXA_SERVICO, VALOR_COM_TAXA, DESCONTO_RATEADO, VALOR_LIQUIDO, CUSTO_UNITARIO (null as in the item), CUSTO_TOTAL, LUCRO_BRUTO, DATAHORA_ITEM, DATAHORA_LANCAMENTO, DATAHORA_PAGAMENTO, ABCX_NUMERO, DESCRICAO_ITEM, VALOR_ACRESCIMO, EXER_CODIGO, DESCONTO_PROPRIO_ITEM. COL_CODIGO is the item's, no coalesce.
- VENDA item: header surcharge + charges + discount apportioned by ITV_TOTAL/VEN_BRUTO, so the sum of items matches the sale's net.
- Ticket discount: ITA_VALORCOMTAXA * ATEND_DESCONTO / ATEND_TOTAL (multiply before dividing). The old calculation truncated the ratio to 4 decimals and gave cent differences.
- VW_VENDA_PAGAMENTO: ATIVO, VALOR_RECEBIDO (value - change), DESCONTO_NO_PAGAMENTO, CX_NUMERO via the opening.
- VW_VENDA_DIARIA: daily summary of closed documents.

## Applied batch: 24 procedures rewritten on top of the views

Sales queries and reports for items, profit, ABC curve, shift, time band, people, chart, COGS (CMV), offers, simple sales and with finance, payment summary, sales table and commissions. Parameters and outputs are the originals; the bodies are in the package. Undo: desfazer_todos.sql, with the exact original code.

- REL_VENDAS_SIMPLES and REL_VENDAS_COM_FINANCEIRO still go through payments, because a ticket can be received at more than one cash register.
- Commissions: only read payments through the view. They keep the status 'F' rule until the meaning of 'P' is confirmed.
- Bug fixes: time '12.00.00' is invalid in FB5 (REL_ITENS_MAIS_VENDIDOS, DADOS_REL_RESUMOGRAFICO). REL_VENDAS_COM_FINANCEIRO had a singleton with several rows and TIPO VARCHAR(5) receiving 'ATENDE'; it now outputs 'ATEND'.
- Known issues, not fixed: the ticket average in REL_QTDE_PESSOAS_ATENDIMENTO divides by people × items; REL_CMV looks up the ticket tax in the VENDA invoice with the same number; the period profit in REL_RESUMO_ITENS_LUCRO_LIQUIDO can inherit the previous row's value; the Monday value in REL_TABELA_ATENDIMENTO is INTEGER.
- Deliberately unchanged: cash closing, credit, card, treasury, NFP, cancellations, days without purchase and average days.

## How to validate a change

Use a local FB5 database with the structure loaded. Procedure bodies come from copies with the corrupted comments removed. Generate coherent fake data, including a version without the cases that change on purpose: no 'P', no discount and no 'E' items. Run the original and the new procedures with several filters and compare outputs as multisets, with a cents tolerance. On the neutral base the expected result is IDENTICAL.

Pending confirmation with real data (CONFERÊNCIAS block of the file): meaning of 'P', other values of ITA_SITUACAO, whether ATEND_TOTAL = sum of ITA_VALORCOMTAXA, whether delivery fee and subsidised discount are part of the total, and whether any VENDA is generated from a ticket.

## Procedure conventions

- Filters are VARCHAR lists ('0' = all) read by GETINTEGERLIST / SPLIT_STRING.
- Period by posting ('L', ATEND_DATA + ATEND_INICIO) or by payment ('P', ATEND_DATAHORAPAGAMENTO).
- The CONNECT_DATABASE trigger only accepts the users AOWNERDBGS and INTEGRACAO.