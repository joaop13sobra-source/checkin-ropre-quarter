# Slides extras: arquitetura de receita, BowTie e métricas para leigo.
# Executado pelo deck_didatico_exemplo.py antes de montar o HTML (usa slides, white, CSS do escopo dele).

EXTRA = """
        .arq{display:flex;flex-direction:column;align-items:center;gap:8px;margin-top:6px}
        .arq .lv{display:grid;grid-template-columns:64px 360px 1fr;align-items:center;gap:16px;border-radius:14px;padding:14px 22px;color:#fff}
        .arq .lv .nn{font:600 30px/1 "IBM Plex Mono",monospace;opacity:.75}
        .arq .lv b{font-size:23px;line-height:1.15}
        .arq .lv span{font-size:17px;line-height:1.4;opacity:.92}
        .arq .lv.hl{outline:3px solid #f5cf47;outline-offset:3px}
        .arq .lv .tag{display:inline-block;margin-left:8px;background:#f5cf47;color:#141414;font:600 11px/1 "IBM Plex Mono",monospace;letter-spacing:.05em;text-transform:uppercase;border-radius:999px;padding:5px 9px;vertical-align:middle}
        .arq-side{position:absolute;right:0;font:600 12px/1.3 "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-soft);writing-mode:vertical-rl;transform:rotate(180deg)}
        .bt-head{display:grid;grid-template-columns:1fr 1fr;margin-top:10px;font:600 13px/1.3 "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase}
        .bt-head div:first-child{color:#ffb4a0}.bt-head div:last-child{color:#7ee2a8;text-align:right}
        .bt-head small{display:block;font-weight:500;letter-spacing:.04em;text-transform:none;color:rgba(255,255,255,.6);font-size:13px;margin-top:3px}
        .bt-svg text{font-family:"IBM Plex Sans",sans-serif}
        .fam{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:10px}
        .fam .card.on-dark{padding:16px 20px;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14);color:#fff}
        .fam b{display:block;font-size:19px;margin-bottom:3px}
        .fam span{font-size:15.5px;line-height:1.4;color:rgba(255,255,255,.75)}
        .map td,.map th{font-size:18px;padding-top:19px;padding-bottom:19px;vertical-align:top}
        .shop{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-top:18px}
        .shop .sp{position:relative;padding:22px 26px 22px 34px;color:#fff;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%,22px 50%);min-height:150px;display:flex;flex-direction:column;justify-content:center}
        .shop .sp:first-child{clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%);padding-left:22px}
        .shop .sp b{font-size:22px;line-height:1.1}
        .shop .sp small{display:block;font:600 11.5px/1.3 "IBM Plex Mono",monospace;letter-spacing:.05em;text-transform:uppercase;opacity:.85;margin-top:6px}
        .shop-desc{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-top:14px}
        .shop-desc div{font-size:16px;line-height:1.4;color:#333;padding:0 8px}
        .mt{display:grid;gap:12px;margin-top:12px}
        .mt .card{padding:16px 20px;display:flex;flex-direction:column;gap:6px}
        .mt .mh{display:flex;justify-content:space-between;align-items:baseline;gap:10px}
        .mt .mh b{font-size:22px}
        .mt .mh code{font:600 12px/1 "IBM Plex Mono",monospace;color:var(--ink-soft);background:#f5f1f1;border-radius:6px;padding:5px 7px;white-space:nowrap}
        .mt .si{font-size:16.5px;line-height:1.42;color:#222}
        .mt .an{font-size:14.5px;line-height:1.4;color:var(--ink-soft)}
        .mt .an .lj{color:var(--v4-red);font-weight:600}
        .mt.dense .card{padding:12px 18px;gap:4px}.mt.dense .mh b{font-size:20px}.mt.dense .si{font-size:15.5px;line-height:1.35}.mt.dense .an{font-size:14px}
        .mt .ex{margin-top:auto;font:600 12.5px/1.35 "IBM Plex Mono",monospace;color:var(--v4-red);background:#fff4f4;border-radius:8px;padding:7px 10px}
"""
slides[0] = slides[0].replace("</style>", EXTRA + "</style>", 1)

# ---------- arquitetura de receita
levels = [
    (6, "Modelo GTM", "Como a empresa vai ao mercado: canais e tipo de venda.", "#3a0003", 760),
    (5, "Modelo de Crescimento", "Quanto a empresa quer crescer e quanto custa esse crescimento.", "#5a0106", 860),
    (4, "Modelo Operacional", "Como o time trabalha cada etapa: processo, roteiro de qualificação, ritmo de atendimento.", "#86030b", 960),
    (3, "Modelo Matemático", "As contas: quantos em cada etapa, quanto converte de uma para outra e quanto tempo leva.", "#b0060f", 1060),
    (2, "Modelo de Dados", "As etapas que o cliente percorre, do primeiro contato à recompra. É a BowTie.", "#e50914", 1160),
    (1, "Modelo de Receita", "Como a empresa ganha dinheiro: venda única, assinatura ou cobrança por uso. A base de tudo.", "#ff481f", 1260),
]
lv = ""
for n, name, d, c, w in levels:
    hl = " hl" if n in (2, 3) else ""
    tag = '<span class="tag">o funil mora aqui</span>' if n == 2 else ('<span class="tag">as taxas</span>' if n == 3 else "")
    lv += f'<div class="lv{hl}" style="width:{w}px;background:{c}"><span class="nn">0{n}</span><b>{name}{tag}</b><span>{d}</span></div>'
arq = white("Arquitetura de receita", "Arquitetura de receita · onde o funil se encaixa",
  "O funil é uma peça de um sistema maior: a arquitetura de receita",
  f"""<p class="expl">A arquitetura de receita (<i>Revenue Architecture</i>, da Winning by Design) trata a geração de receita como uma fábrica, montada em seis camadas. Cada camada se apoia na de baixo. O funil de vendas vive na camada 2, e as taxas de conversão, na camada 3.</p>
  <div class="arq grow" style="justify-content:center">{lv}</div>
  <p class="note" style="text-align:center">Camadas 1 a 3: a estrutura, que muda pouco. Camadas 4 a 6: a operação, que se ajusta conforme o mercado e a fase da empresa.</p>""")

# ---------- BowTie
W, H, cy = 1380, 380, 190
L = [(0, 380), (215, None), (430, None), (630, 104)]
def hh(x, side):
    if side == "L":
        return 380 - (380 - 104) * x / 630
    return 104 + (380 - 104) * (x - 750) / 630
segL = [("Conscientização", "Descobre o problema", "Lead", "#4a0004"), ("Educação", "Entende as soluções", "MQL", "#9a040d"), ("Seleção", "Compara fornecedores", "SQL", "#e50914")]
segR = [("Onboarding", "Tem o 1º resultado", "Receita inicial", "#1e6b40"), ("Retenção", "Segue comprando", "Receita recorrente", "#1e8a4c"), ("Expansão", "Compra mais e indica", "Recompra e LTV", "#2fae66")]
svg = [f'<svg class="bt-svg" viewBox="0 0 {W} {H}" width="100%" height="{H}">']
xs = [0, 210, 420, 630]
for i, (nm, d, vm, c) in enumerate(segL):
    x0, x1 = xs[i] + (0 if i == 0 else 4), xs[i + 1] - 4
    h0, h1 = hh(x0, "L"), hh(x1, "L")
    svg.append(f'<polygon points="{x0},{cy-h0/2} {x1},{cy-h1/2} {x1},{cy+h1/2} {x0},{cy+h0/2}" fill="{c}"/>')
    mx = (x0 + x1) / 2
    svg.append(f'<text x="{mx}" y="{cy-20}" text-anchor="middle" fill="#fff" font-size="22" font-weight="600">{nm}</text>')
    svg.append(f'<text x="{mx}" y="{cy+6}" text-anchor="middle" fill="rgba(255,255,255,.8)" font-size="15">{d}</text>')
    svg.append(f'<rect x="{mx-52}" y="{cy+22}" width="104" height="26" rx="13" fill="rgba(255,255,255,.16)"/><text x="{mx}" y="{cy+40}" text-anchor="middle" fill="#fff" font-size="14" font-weight="600" font-family="IBM Plex Mono">{vm}</text>')
xr = [750, 960, 1170, 1380]
for i, (nm, d, vm, c) in enumerate(segR):
    x0, x1 = xr[i] + 4, xr[i + 1] - (0 if i == 2 else 4)
    h0, h1 = hh(x0, "R"), hh(x1, "R")
    svg.append(f'<polygon points="{x0},{cy-h0/2} {x1},{cy-h1/2} {x1},{cy+h1/2} {x0},{cy+h0/2}" fill="{c}"/>')
    mx = (x0 + x1) / 2
    svg.append(f'<text x="{mx}" y="{cy-20}" text-anchor="middle" fill="#fff" font-size="22" font-weight="600">{nm}</text>')
    svg.append(f'<text x="{mx}" y="{cy+6}" text-anchor="middle" fill="rgba(255,255,255,.85)" font-size="15">{d}</text>')
    w = 150 if len(vm) > 12 else 120
    svg.append(f'<rect x="{mx-w/2}" y="{cy+22}" width="{w}" height="26" rx="13" fill="rgba(255,255,255,.18)"/><text x="{mx}" y="{cy+40}" text-anchor="middle" fill="#fff" font-size="14" font-weight="600" font-family="IBM Plex Mono">{vm}</text>')
svg.append(f'<circle cx="690" cy="{cy}" r="66" fill="#f5cf47"/><text x="690" y="{cy-4}" text-anchor="middle" fill="#141414" font-size="22" font-weight="700">Commit</text><text x="690" y="{cy+18}" text-anchor="middle" fill="#141414" font-size="14" font-weight="600" font-family="IBM Plex Mono">a venda</text>')
svg.append('</svg>')
bowtie = f'''<section class="slide dark" data-title="Funil BowTie"><div class="topline"></div><span class="eyebrow">Arquitetura de receita · o funil BowTie</span><h2 style="margin-top:12px;font-size:42px;color:#fff">O funil BowTie: a venda não é o fim, é o meio</h2>
<p class="expl" style="color:rgba(255,255,255,.78)">O funil comum termina na venda. A BowTie (gravata-borboleta) continua depois dela, porque é no cliente que fica, volta a comprar e indica que está a maior parte da receita. O nó do meio é o <b style="color:#f5cf47">Commit</b>: o momento em que cliente e empresa fecham negócio.</p>
<div class="bt-head"><div>← Aquisição: trazer o cliente<small>medida em quantidade de pessoas</small></div><div>Retenção e expansão: fazer crescer →<small>medida em dinheiro</small></div></div>
{"".join(svg)}
<div class="fam">
  <div class="card on-dark"><b>Volume</b><span>Quantos estão em cada etapa. Ex.: 400 leads, 120 MQL, 12 vendas.</span></div>
  <div class="card on-dark"><b>Conversão</b><span>Quantos passam de uma etapa para a próxima. Ex.: 30% dos leads viram MQL.</span></div>
  <div class="card on-dark"><b>Tempo</b><span>Quanto demora de uma etapa para a outra. Ex.: 45 dias entre o lead e a venda.</span></div>
</div></section>'''

bowmap = white("Do funil à BowTie", "Arquitetura de receita · o mesmo funil, com outros nomes",
  "Cada etapa da BowTie tem um nome no dia a dia e uma métrica",
  """<p class="expl">A BowTie usa nomes que valem para qualquer negócio. Na prática, cada etapa corresponde a um número que a empresa já acompanha. O lado esquerdo é o funil de vendas, e o lado direito é a carteira de clientes.</p>
  <div class="card grow" style="padding:4px 24px"><table class="data-table map"><thead><tr><th>Etapa da BowTie</th><th>O que acontece com o cliente</th><th>Nome no dia a dia</th><th>Taxa que mede a passagem</th></tr></thead><tbody>
    <tr><td><strong>Conscientização</strong></td><td>Vê o anúncio, descobre que tem um problema e deixa o contato</td><td>Impressões, cliques, <b>lead</b></td><td>Clique → lead</td></tr>
    <tr><td><strong>Educação</strong></td><td>Entende as soluções e mostra que tem perfil para comprar</td><td><b>MQL</b></td><td>Lead → MQL</td></tr>
    <tr><td><strong>Seleção</strong></td><td>Conversa com o vendedor, recebe proposta e compara</td><td><b>SQL</b> (oportunidade)</td><td>MQL → SQL</td></tr>
    <tr style="background:#fffbe8"><td><strong>Commit</strong></td><td>Fecha negócio com a empresa</td><td><b>Venda nova</b></td><td>SQL → venda</td></tr>
    <tr><td><strong>Onboarding</strong></td><td>Começa a usar o produto e tem o primeiro resultado</td><td>Receita inicial, ativação</td><td>Clientes que ficam depois do início</td></tr>
    <tr><td><strong>Retenção</strong></td><td>Continua tendo resultado e segue comprando ou pagando</td><td><b>Receita recorrente</b>, recompra</td><td>Retenção (quanto da receita fica)</td></tr>
    <tr><td><strong>Expansão</strong></td><td>Compra mais, outros produtos, e indica outros clientes</td><td>Upsell, venda cruzada, <b>LTV</b></td><td>Expansão (quanto a receita cresce)</td></tr>
  </tbody></table></div>""")

# ---------- analogia da loja
shop = [("Impressão", "viu a vitrine", "#3a0003"), ("Clique", "entrou na loja", "#6e0208"), ("Lead", "chamou o vendedor", "#a3050f"), ("MQL", "é o público da loja", "#e50914"), ("SQL", "pediu o preço", "#f0301a"), ("Venda", "comprou", "#ff481f"), ("Recorrência", "voltou e comprou de novo", "#1e8a4c")]
desc = ["Passou pela frente e viu a vitrine. Pode nem ter reparado.", "Gostou do que viu e entrou para olhar.", "Pediu ajuda: deixou nome e telefone ou chamou no WhatsApp.", "Tem o que a loja precisa: o tamanho, o dinheiro e a necessidade certos.", "Experimentou, gostou e pediu o preço: virou negociação.", "Pagou e levou. Virou cliente.", "Gostou tanto que voltou. Essa compra já não é do funil."]
sp = "".join(f'<div class="sp" style="background:{c}"><b>{n}</b><small>{s}</small></div>' for n, s, c in shop)
sd = "".join(f"<div>{d}</div>" for d in desc)
loja = white("O funil como uma loja", "Métricas explicadas · a analogia da loja",
  "Pense no funil como uma loja de rua",
  f"""<p class="expl">Todo funil, de qualquer empresa, segue a mesma lógica de uma loja física. A internet só troca a vitrine pelo anúncio e o balcão pelo formulário ou pelo WhatsApp.</p>
  <div class="grow" style="display:flex;flex-direction:column;justify-content:center"><div class="shop">{sp}</div><div class="shop-desc">{sd}</div></div>
  <div class="callout" style="margin-top:10px">Em cada passagem, parte das pessoas fica pelo caminho. É normal e esperado. <strong>O trabalho é fazer passar mais gente certa de uma etapa para a outra.</strong></div>""")

def mcards(items, cols, dense=False):
    out = ""
    for nm, form, simple, an, ex in items:
        out += f'<div class="card"><div class="mh"><b>{nm}</b><code>{form}</code></div><div class="si">{simple}</div><div class="an">{an}</div><div class="ex">{ex}</div></div>'
    return f'<div class="mt grow{" dense" if dense else ""}" style="grid-template-columns:repeat({cols},1fr)">{out}</div>'

midia = [
    ("Impressões", "contagem", "Quantas vezes o anúncio apareceu na tela de alguém.", "<span class='lj'>Na loja:</span> quantas vezes alguém passou pela vitrine.", "Exemplo: 400.000 impressões"),
    ("CPM", "invest. ÷ impr. × 1.000", "Quanto custa mostrar o anúncio mil vezes.", "<span class='lj'>Na loja:</span> o aluguel do ponto, por mil pessoas que passam.", "R$ 10.000 ÷ 400 mil × 1.000 = R$ 25"),
    ("Cliques", "contagem", "Quantas pessoas clicaram no anúncio e foram para o site ou WhatsApp.", "<span class='lj'>Na loja:</span> quem entrou para olhar.", "Exemplo: 8.000 cliques"),
    ("CTR", "cliques ÷ impressões", "De cada 100 pessoas que viram o anúncio, quantas clicaram. Mede se o anúncio chama atenção.", "<span class='lj'>Na loja:</span> quanto a vitrine atrai.", "8.000 ÷ 400.000 = 2,0%"),
    ("CPC", "invest. ÷ cliques", "Quanto custou, em média, cada clique.", "<span class='lj'>Na loja:</span> quanto custou trazer cada pessoa para dentro.", "R$ 10.000 ÷ 8.000 = R$ 1,25"),
    ("Leads", "contagem", "Pessoas que deixaram o contato ou chamaram pedindo atendimento.", "<span class='lj'>Na loja:</span> quem chamou o vendedor.", "Exemplo: 400 leads"),
    ("Conversão da página", "leads ÷ cliques", "De cada 100 que chegaram ao site, quantas deixaram o contato. Mede se a página convence.", "<span class='lj'>Na loja:</span> quanto o atendimento do balcão segura quem entrou.", "400 ÷ 8.000 = 5,0%"),
    ("CPL", "invest. ÷ leads", "Custo por lead: quanto a mídia gastou para conseguir cada contato.", "<span class='lj'>Na loja:</span> quanto custou cada pessoa que pediu ajuda.", "R$ 10.000 ÷ 400 = R$ 25"),
]
vendas = [
    ("MQL", "contagem", "Leads com o perfil mínimo para comprar: o cliente certo, com a necessidade certa.", "<span class='lj'>Na loja:</span> é o público da loja, não só um curioso.", "Exemplo: 120 MQL"),
    ("Lead → MQL", "MQL ÷ leads", "De cada 100 leads, quantos têm perfil. Mede a qualidade do que o marketing traz.", "<span class='lj'>Na loja:</span> quantos dos que chamaram são compradores de verdade.", "120 ÷ 400 = 30%"),
    ("SQL", "contagem", "MQL em que o vendedor abriu negociação: reunião, proposta ou orçamento.", "<span class='lj'>Na loja:</span> quem experimentou e pediu o preço.", "Exemplo: 48 SQL · 40% dos MQL"),
    ("Vendas novas", "contagem", "Clientes novos que fecharam a primeira compra.", "<span class='lj'>Na loja:</span> quem pagou e levou.", "Exemplo: 12 vendas · 25% dos SQL"),
    ("CAC", "invest. ÷ vendas novas", "Custo para trazer um cliente novo. Quanto menor, mais eficiente.", "<span class='lj'>Na loja:</span> quanto custou conquistar cada cliente.", "R$ 10.000 ÷ 12 = R$ 833"),
    ("Ticket médio", "faturam. ÷ vendas", "Quanto cada cliente novo gastou, em média, na primeira compra.", "<span class='lj'>Na loja:</span> o valor médio da sacola.", "R$ 60.000 ÷ 12 = R$ 5.000"),
    ("ROAS", "faturam. ÷ invest.", "Quantos reais voltaram em vendas para cada real investido em mídia.", "<span class='lj'>Na loja:</span> quanto a vitrine paga de volta.", "R$ 60.000 ÷ R$ 10.000 = 6,0x"),
    ("LTV", "soma das compras", "Quanto um cliente fatura em todo o tempo em que compra da empresa, com as recompras.", "<span class='lj'>Na loja:</span> tudo o que o cliente fiel gasta em anos.", "Se recompra 3 vezes: R$ 20.000"),
    ("LTV ÷ CAC", "LTV ÷ CAC", "Quantas vezes o cliente devolve o que custou para trazê-lo. Acima de 3 é saudável.", "<span class='lj'>Na loja:</span> se o cliente vale o que custou.", "R$ 20.000 ÷ R$ 833 = 24x"),
]
s_midia = white("Métricas de mídia", "Métricas explicadas · 1. mídia: do anúncio ao contato",
  "O que significa cada métrica de mídia, em palavras simples",
  "<p class=\"expl\">Números do mesmo exemplo do funil: R$ 10.000 investidos em anúncios.</p>" + mcards(midia, 4))
s_vendas = white("Métricas de vendas", "Métricas explicadas · 2. vendas e receita: do contato ao dinheiro",
  "O que significa cada métrica de vendas e receita",
  "<p class=\"expl\">Continuação do exemplo: dos 400 leads até o faturamento de R$ 60.000.</p>" + mcards(vendas, 3, dense=True))

# ordem: capa, arquitetura, bowtie, mapa, [o que significa cada etapa], loja, mídia, vendas, [como ler], ...
slides[1:1] = [arq, bowtie, bowmap]
slides[5:5] = [loja, s_midia, s_vendas]
