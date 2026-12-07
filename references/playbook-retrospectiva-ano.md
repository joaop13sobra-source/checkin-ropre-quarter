# Playbook: retrospectiva do ano + projeção do ano seguinte (dez/2026)

Deck aprovado pelo usuário como "excelente" (39 slides, motor V2 do check-in de quarter). Molde completo em
`assets/retrospectiva-ano/` (scripts-molde de um cliente real, já anonimizados, com nomes terminados em `-EXEMPLO`: copiar para a pasta do cliente e trocar fontes/regras).

## Estrutura (cinco blocos, menu escuro `menu_capa` com o bloco ativo em vermelho)
1. **Indicadores Gerais**: O ano em números (funil em trapézios) · aquisição, recorrência e resultado líquido mês a mês (gráfico de linhas alinhado a uma tabela mensal) · taxa de qualificação mês a mês (linha + média do ano até o mês) · funil mar–nov.
2. **Campanhas**: Google e Meta separados (print real da plataforma primeiro, depois indicadores do ano; palavras-chave e posicionamento/público).
3. **Embasamento** de uma ação (ex.: lead score): estado, e-mail, CNAE com faixas.
4. **Plano de ação** no formato do quarter (capa menu + um slide por plano com "Por que", como, indicador, responsável, prazo).
5. **Projeção do ano seguinte** (ver abaixo). Colli Conecta no penúltimo slide.
Sem sumário e sem "visão geral dos planos" quando o usuário pedir para tirar.

## Regras de dado (as que mais mudaram número)
- Fonte do realizado: Growth Pack / planilha de leads do cliente; nunca misturar fontes sem avisar. Pedido gigante isolado (ex.: KPN, R$ 789 mil) entra na aquisição do mês, mas sai das comparações de tendência e de ticket médio ("sem a KPN").
- Taxa de qualificação por semestre: leads qualificados ÷ leads (jan–jun e jul–nov). Mês parcial (março, 15 leads) pesa pouco; dezembro = novembro enquanto não fecha.
- Sazonalidade: o 2º semestre sempre derruba a qualificação (2025: 25,5% → 10,8%; 2026: 44,1% → 21,9%). Toda projeção mantém essa queda.
- Sanity check obrigatório antes de mostrar a projeção: aquisição do 1º mês não pode ser muito acima da do mesmo mês do ano anterior; recorrência costuma ser maior que a aquisição; clientes novos do ano na ordem do ano anterior.

## Modelo de projeção (cenário `cenario2` no build)
`leads(mês) × lead→MQL(mês) × MQL→SQL(mês) × SQL→venda(mês) = clientes novos` → aquisição = clientes × ticket médio da 1ª compra (sem pedido gigante).
Recorrência = recorrência da base no mesmo mês do ano anterior (dezembro = média) + **recompra dos clientes novos por frequência**: cada cliente novo recompra a cada 3 meses (3, 6 e 9 meses depois), R$ 4.500 por compra (= R$ 1.500/mês, conservador).
- Verba real do cliente (R$ 5.000), nunca constante o resto: **leads oscilam** (sazonalidade do ano anterior × fator, perto da média dos últimos 3 meses).
- Curva lead→MQL definida pelo usuário (começa perto do último mês real, sobe até o pico no 1º semestre, cai em julho e fica quase estável). MQL→SQL e SQL→venda oscilam com o índice sazonal do ano anterior (`sazon()`: 3 meses suavizados, encolhido pela metade, normalizado para a média desejada).
- Margem 25% e serviço da V4 (R$ 5.000/mês): lucro = faturamento × 25% − mídia − serviço.
- **Cenário de verba maior** (R$ 8.000): leads sobem na proporção da verba com o mesmo CPL e as mesmas taxas (premissa a validar; CPL pode subir).

## Slides da projeção (nesta ordem)
1. **Break-even 2027**: cards à esquerda (volume, lead→MQL com pico, MQL→SQL, SQL→venda com faixa de oscilação) + **print real clicável** da aba nova da planilha (seção 3b do SKILL.md; `sheet_print.py`).
2. **Qualificação por semestre**: 4 barras (1º/2º sem. do ano anterior em cinza, 1º/2º sem. projetados em vermelho) + 3 cards (queda do ano anterior, queda projetada, 2º semestre contra o ano anterior) + callout honesto (se o 1º semestre projetado ficar abaixo, dizer por quê).
3. **Aquisição ano anterior × projetada**: dois gráficos de linha lado a lado, mesma escala (`linha_graf(esq=0, ncols=n)`), nota "não vamos crescer de forma abrupta com a mesma estrutura" + card com a pergunta da meta.
4. **Plano de mídia** (condicional à meta): imagem no formato da aba "2.0 Plano de Mídia [Mês]" do Growth Pack com a verba maior (`plano-midia-print-EXEMPLO.py`, mesma estrutura de % por campanha) + cards do efeito (leads, clientes, aquisição, faturamento, lucro).
5. **Resultado por verba** (seletor): dois botões redondos (R$ 5.000 plano atual / R$ 8.000 ampliado) que trocam o bloco inteiro (linha de faturamento, tabela, cards); o de verba maior mostra a linha tracejada do plano atual. JS inline `pqSel()`; título pode ser a pergunta da meta.
6. **Novos canais**: 4 colunas (Google Ads e Meta Ads "Já rodamos", ChatGPT Ads e LinkedIn Ads "Novo") com logo em preto (`assets/retrospectiva-ano/logo-*.svg`), mockup HTML de como o anúncio aparece com a marca do cliente e uma linha de papel do canal; pergunta grande embaixo ("Qual o planejamento de marketing…?"). ChatGPT Ads: confirmar disponibilidade.

## Aba de break-even do ano novo (planilha do cliente)
`assets/retrospectiva-ano/breakeven-aba-nova-EXEMPLO.py`: duplica a aba do ano anterior (herda formato), insere 2 linhas "Valor de Venda: Aquisição / Recorrência" depois da linha 23, escreve só valores/fórmulas (`USER_ENTERED`, separador `;` no pt-BR), copia formato para a coluna de total, formata contagens com `#,##0`, move o gráfico herdado, lê de volta e confere contra o modelo do deck (diferença < R$ 100). Premissas (ticket, base, ticket de recompra e recompra por frequência) num bloco abaixo.

## Armadilhas aprendidas
- `callout` dentro de `fill(row(...))` quebra o layout: usar `grid` com colunas fixas ou pôr o callout na coluna esquerda.
- Títulos curtos e autoexplicativos (~8 palavras); nada de "Growth Pack/planilha" no texto dos slides; sem azul (exceção: busca do Google).
- Deck: hash `#N` no URL (já no template) para não voltar ao slide 1 ao recarregar.
- Publicar sempre no mesmo alias do Vercel depois de validar com `shot.js` (e testar o clique do seletor com puppeteer).
