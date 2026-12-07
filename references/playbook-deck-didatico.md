# Playbook: deck didático no motor do check-in

Para materiais que **explicam um conceito** (funil, métricas, metodologia, processo) para cliente ou para um
leigo, no mesmo visual do check-in (1600x900, vermelho V4, Colli&Co no rodapé). Aprovado em 27/11/2026 com o
deck "Como funciona o funil de vendas" (elogiado pelo usuário). Exemplo completo em
`assets/didatico/exemplo-como-funciona-o-funil.html`, gerado por `scripts/deck_didatico_exemplo.py`.

Não é check-in: não usa `dados.json` nem o `build_deck.py`. Para deck de aprovação de estrutura de campanha
(celular, formulário, WhatsApp, planilha), usar `scripts/visual_kit.py`.

## 1. Quando usar e regras de conteúdo

- Pedido do tipo "tem um material que explique X?", "monta uma apresentação de como funciona Y".
- **Genérico por padrão quando o cliente pedir "algo genérico"**: nada de logo, nome, número ou pessoa do
  cliente. Números ilustrativos, redondos e **consistentes entre todos os slides** (o mesmo exemplo do começo
  ao fim), com a etiqueta `exemplo ilustrativo` (`<span class="tag-ilustr">`).
- Se for para um cliente específico, os exemplos usam os dados reais dele (com a fonte).
- Público leigo: sempre uma **analogia do mundo físico** (ex.: a loja de rua) e, para cada métrica, quatro
  coisas: fórmula, frase simples, analogia e conta de exemplo.
- Quando o tema tiver um framework de referência, mostrar onde ele se encaixa (ex.: arquitetura de receita da
  Winning by Design, com a BowTie, para funil).
- Texto em pt-BR, sem travessão (usar dois-pontos), título que já é a conclusão, `expl` de 1 a 2 linhas.

## 2. Estrutura narrativa que funcionou (16 slides)

1. Capa vermelha (só Colli&Co, sem logo de cliente quando é genérico).
2. **O sistema maior**: onde o assunto se encaixa (pirâmide de camadas).
3. **Visão grande e escura** do framework (BowTie em SVG, com as 3 famílias de métrica embaixo).
4. **Tradução**: tabela que liga o nome do framework ao nome do dia a dia e à métrica.
5. **O visual principal, claro**: funil em trapézios com seta tracejada apontando para a definição de cada etapa,
   e faixas laterais de dono (Marketing / Comercial).
6. **Analogia** em setas (chevrons) com legenda embaixo de cada passo.
7. e 8. **Métricas explicadas em cartões** (mídia em 4x2; vendas e receita em 3x3, modo `dense`).
9. **O visual principal, escuro e numérico** (padrão do PPT de check-in): número herói à esquerda, funil com
   volumes, chaves verdes com a taxa entre etapas, chave salmão com a taxa geral, etiquetas amarelas de custo.
10. O filtro de cada etapa: 4 cartões com "não conta / quem marca".
11. A regra (quando contabilizar): 4 cartões com exemplo em destaque no rodapé do cartão + callout.
12. Comparação lado a lado (ex.: aquisição x recorrência) com seta "o cliente entra na carteira" no meio.
13. Exemplo passo a passo: linha do tempo de 6 eventos (pílulas vermelha/verde) + tabela "como fica no relatório".
14. Diagnóstico: 3 cartões (taxa, fórmula, "se cair", "quem age").
15. Glossário em tabela de 4 colunas (termo, definição, termo, definição).
16. Encerramento vermelho com uma frase-resumo.

Alternar fundo: branco na maioria, **escuro só nos slides de visual-herói** (framework e funil numérico),
vermelho na capa e no fim.

## 3. Direção visual

- Motor: `assets/didatico/motor-didatico.html` (head com tokens, CSS base, navegação, barra de progresso,
  contador e rodapé Colli&Co). Tokens: `--v4-red #e50914`, `--v4-orange #ff481f`, `--v4-dark #280001`,
  `--safe #1e8a4c`, `--care #b06400`, `--ink #141414`, `--ink-soft #5a5a5a`. Fontes IBM Plex Sans + Mono.
- Cabeçalho de slide: `eyebrow` (pílula "Bloco · assunto"), `h2` 42px, `p.expl` 19px.
- **Gradiente do funil** (topo → fundo): `#3a0003, #6e0208, #a3050f, #e50914, #f0301a, #ff481f`;
  verde `#1e8a4c` para o que é recorrência/carteira.
- Escuro: verde `#7ee2a8` para taxa de conversão, amarelo `#f5cf47` para custo e para o nó/realce, salmão
  `#ffb4a0` para a taxa geral.
- Rótulos pequenos sempre em IBM Plex Mono maiúsculo com espaçamento (`letter-spacing:.06em`).
- Destaques de regra em `callout` (barra vermelha) ou caixa `#fff4f4`; positivo em `#eef8f2`.

## 4. Catálogo de componentes (onde estão no exemplo)

| Componente | Função / classe | Uso |
|---|---|---|
| Funil em trapézios com setas para definições | `funnel(x0, top, wmax, wmin, h, gap)` + `.fz .ln/.df/.grp` | Explicar etapas |
| Funil numérico com chaves, taxas e custos | `funnel(..., with_num=True)` + `.fz .br/.rt/.ct` | Ler volumes, taxas, custos |
| Pirâmide de camadas com destaque | `.arq .lv` (+ `.hl`, `.tag`) | Sistema maior, níveis |
| BowTie (gravata-borboleta) em SVG | bloco `bowtie` em `deck_didatico_extra.py` | Aquisição → commit → retenção |
| Tabela de tradução | `.data-table.map` | Nome técnico ↔ dia a dia |
| Analogia em setas | `.shop .sp` + `.shop-desc` | Explicar para leigo |
| Cartões de métrica | `mcards(items, cols, dense)` → `.mt` | Fórmula, frase, analogia, conta |
| Régua de 4 cartões | `.rule` | Regras de contagem |
| Comparação com seta no meio | `.loop` (`.a` vermelho, `.b` verde, `.mid`) | Dois mundos lado a lado |
| Linha do tempo de 6 eventos | `.tl6` (`.nv` vermelho, `.rc` verde, `.pill`) | Caso passo a passo |
| Cartões de diagnóstico | `.tx` (`.own` = quem age) | Onde agir |
| Glossário | `.data-table.score-table.gloss` | Termos |

Coordenadas do funil (`funnel`) são **relativas ao container `.fz`**: num grid com coluna à esquerda, recalcular
`x0` (no exemplo: `x0=440` no slide claro de largura cheia, `x0=620` no escuro com coluna de 330px).

## 5. Armadilhas já encontradas (checar no QA)

- A tag `<i>` é deformada pelo CSS base: para destaque em linha, usar `<span class="lj">` (ou `<strong>`).
- `ul.bullet-list` vira lista de cartões no motor: para lista simples, `<ul>` sem classe.
- Dentro de `.dec`, `<b>` é `display:block`: negrito no meio da frase vai em `<strong>`.
- A abertura `<style>` fica na linha da capa do motor: ao montar a capa, partir sempre de `lines[554]`.
- Cartão com `height:100%` + filhos estoura o slide: usar `display:flex; flex-direction:column` e `flex:1`.
- Texto dentro de segmento de SVG estoura se passar de ~25 caracteres: frases curtas.
- Slide com muito branco: preencher com conteúdo útil (tabela "como fica no relatório", callout de resumo,
  exemplo do trimestre), nunca esticar fonte.

## 6. QA e publicação

1. Gerar com o script, printar **todos** os slides (`node scripts/shot.js --all` ou puppeteer equivalente) e ler
   cada PNG antes de dizer que está pronto.
2. Publicar no Vercel com `vercel deploy --prod --yes` na pasta do deck (`vercel.json` com `{"public": true}`).
   Material genérico vai numa pasta sem nome de cliente (ex.: `growth/como-funciona-o-funil-deploy`).
3. **Não criar alias customizado** (`vercel alias set`): o alias extra fica atrás do login da Vercel (302 para
   SSO). Usar a URL de produção do projeto e conferir com `curl` (tem que dar 200).
4. Registrar o link no `links.md` do cliente quando for para um cliente.
