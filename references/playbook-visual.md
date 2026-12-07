# Playbook visual: deck livre no motor do check-in

Quando usar: todo deck que **não é** o check-in de quarter, mas sai no mesmo visual (motor 1600×900, vermelho V4,
IBM Plex, Colli&Co no rodapé). Exemplos: aprovação de estrutura de campanha, semanas da Estruturação Estratégica,
diagnóstico comercial, proposta de processo ou de automação.

O deck explica **com desenho, não com texto**. Cada slide responde a uma pergunta e tem um elemento visual principal
(celular, funil, escada, organograma, planilha, linha do tempo). Card com lista é apoio, nunca o slide inteiro.

Referências que deram certo: diagnóstico comercial da Semana 4 (celulares com prints reais, mockups de CRM, divisores
ilustrados) e o material "Como funciona o funil" (pirâmide de camadas, funil em trapézios, setas de jornada, glossário).
O deck de aprovação de estrutura de campanha de 27/11/2026 juntou tudo e foi aprovado ("ficou muito bom").

## Arquivos
- `scripts/visual_kit.py`: CSS + uma função por componente. Importar e chamar; o kit cuida do HTML.
- `assets/exemplo/deck-visual-exemplo.py`: cliente fictício usando cada componente uma vez. Copiar como ponto de partida.
- O gerador do deck fica na pasta do cliente (ex.: `<cliente>/checkins-e-apresentacoes/<tema>-build.py`), nunca aqui.

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from visual_kit import *
capa(...); sumario(...); divisor(...); slide(titulo, head(...) + fill(...)); ...
montar("<pasta>-deploy", "<Cliente> | <Tema>")   # escreve index.html + vercel.json; copie fotos e logo para <pasta>-deploy/assets/
```

## Estrutura de um deck de aprovação (modelo)
1. **Capa** vermelha com a logo do cliente (transparente, 1024×1024) e subtítulo "para aprovação do time · data".
2. **Sumário** escuro com todos os blocos e subtópicos.
3. Para cada bloco: **divisor com foto real** + 2 a 5 slides.
   - 01 A lógica: `trilha` hoje x com a solução (cinza com "?" preto → vermelho até verde) e o caminho completo em `chev` grande com faixas automático/humano + status (`tag` no ar / pausado / falta).
   - 02 Regra/régua: `phone(ig_form)` + `qscr` das perguntas; `escada_valor` do exemplo; `barras_peso`; `piramide` de tiers; `persona` em grade.
   - 03 Campanhas: `arvore` (conta → campanhas → conjuntos → anúncio); `publico` com barras de alcance; criativo em `phone(reel)` com linha do tempo de validade; Google com `arvore`, `palavras`, `serp` + `negativas`; `duas_trilhas` quando há mais de um canal.
   - 04 Operação: `planilha` (mockup com colunas por quem preenche); `funil_trapezios` com saídas e chave "qualificado ou mais"; `phone(whatsapp)` da mensagem automática + `chev` do fluxo; `phone(whatsapp)` real + `ia_seta` + cards do resultado.
   - 05 Para aprovar: `linha_do_tempo` + 2 cards (em paralelo / o que medir). Decisões só se o usuário pedir.

## Componentes (quando usar)
| Função | Mostra | Quando |
|---|---|---|
| `divisor` | texto à esquerda, foto à direita com fade | abertura de cada bloco |
| `trilha` + `chev` | setas de jornada coloridas | antes x depois, processo em etapas |
| `phone` + `ig_form` / `whatsapp` / `reel` | celular com a tela | formulário, conversa, anúncio |
| `qscr` | pergunta com opções em pílulas (verde sobe, vermelho desce) | perguntas de formulário |
| `escada_valor` | cascata de barras crescendo | como uma conta evolui passo a passo |
| `barras_peso` | barras divergentes do centro | pesos, impacto de cada resposta |
| `piramide` | degraus do mais valioso ao mais largo | tiers, níveis, prioridades |
| `persona` | personagem com valor, barra e selo | exemplos concretos |
| `arvore` | organograma | estrutura de conta/campanhas, time |
| `publico` | card com barras de alcance | públicos de mídia |
| `planilha` | mockup de planilha com grupos coloridos | CRM provisório, relatório |
| `funil_trapezios` | funil em trapézios + saídas | etapas do funil |
| `linha_do_tempo` | bolinhas numa linha | cronograma, próximos passos |
| `palavras` / `negativas` | chips por tema | palavras-chave do Google |
| `serp` | anúncio na busca do Google | anúncio de pesquisa |
| `duas_trilhas` | duas colunas com setas | dois canais, duas rotas |
| `ia_seta` | robô entre o dado e o resultado | automação com IA |
| `card`, `grid`, `callout`, `tag` | apoio | contexto, status, conclusão |

## Regras visuais (pedidos do usuário)
- **Sem azul.** Nem para Google, nem nos mockups de Instagram/Facebook (formulário, botão Cadastre-se). Google em preto/vinho, Meta em vermelho, chips em bege (#f4ece6, texto #7f1d1d), verde só para status positivo. **Exceção: o mockup da busca do Google (`serp`) fica com as cores do Google.**
- Título é a conclusão; eyebrow "NN · tema". Sem parágrafo de leitura embaixo de visual que já fala.
- Divisores com **fotos reais do cliente** (Instagram via API do Meta com `media_url`/`thumbnail_url`, ou Drive). Evitar foto com texto por cima; ajustar `pos`. Citar a origem se perguntarem.
- Celular: 262×530 (já no CSS); com título de 2 linhas ele cabe sem encostar.
- Mockup que não é dado real (planilha, conversa) leva "ilustrativo" no rodapé (`fonte=`). Conversa real: sem nome nem telefone.
- Números de régua/projeção saem do motor ou da fonte, nunca digitados à mão.
- Fonte só quando indispensável, em uma linha.

## Validação e publicação
1. Print de todos: `node scripts/shot.js <deploy>/index.html --all <pasta>/s` (puppeteer no scratchpad) e montar folhas de contato para revisar.
2. Checar: nada encostando no título nem no rodapé, sem texto grudado (nome + legenda em linhas separadas), nenhum azul fora do `serp`.
3. Publicar no Vercel e responder com o link e o que mudou por slide.
