# Exemplo de deck didático no motor do check-in: "Como funciona o funil de vendas" (genérico, números ilustrativos).
# Playbook: references/playbook-deck-didatico.md. Componentes extras (arquitetura, BowTie, loja, métricas) em deck_didatico_extra.py.
# Rodar: python3 deck_didatico_exemplo.py <pasta de saída>
import shutil, pathlib, sys

SKILL = pathlib.Path(__file__).resolve().parent.parent
MOTOR = SKILL / "assets" / "didatico" / "motor-didatico.html"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.cwd() / "deck-didatico-deploy"
(OUT / "assets").mkdir(parents=True, exist_ok=True)
for f in ["colli-white.png", "colli-red.png"]:
    shutil.copy(SKILL / "assets" / "fixos" / f, OUT / "assets" / f)
(OUT / "vercel.json").write_text('{"public": true}')

lines = MOTOR.read_text().split("\n")
head = "\n".join(lines[:554]).replace("<title>Deck didático</title>", "<title>Como funciona o funil de vendas</title>")
cover_css = "\n".join(lines[555:657])
cover_last = lines[657]
tail = "\n".join(lines[next(i for i, l in enumerate(lines) if 'class="slide-footer"' in l) - 1:])

CSS = """
        .fz{position:relative;height:600px;margin-top:6px}
        .fz .stg{position:absolute;display:flex;align-items:center;justify-content:center;color:#fff;text-align:center;line-height:1.1}
        .fz .stg b{font:600 25px/1.05 "IBM Plex Sans";letter-spacing:-.01em}
        .fz .stg small{display:block;font:500 12px/1.3 "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase;opacity:.85;margin-top:3px}
        .fz .stg .n{font:600 30px/1 "IBM Plex Sans";letter-spacing:-.02em;margin-right:10px}
        .fz .ln{position:absolute;height:0;border-top:2px dashed rgba(229,9,20,.45)}
        .fz .ln:after{content:"";position:absolute;right:-6px;top:-7px;width:12px;height:12px;border-radius:50%;background:var(--v4-red)}
        .fz .df{position:absolute;display:flex;flex-direction:column;justify-content:center}
        .fz .df b{font-size:22px;line-height:1.15;margin-bottom:3px}
        .fz .df span{font-size:16.5px;line-height:1.35;color:var(--ink-soft)}
        .fz .df .ex{font:600 11.5px/1.3 "IBM Plex Mono",monospace;letter-spacing:.04em;text-transform:uppercase;color:var(--v4-red);margin-top:4px}
        .fz .grp{position:absolute;left:0;width:34px;border-radius:12px;display:flex;align-items:center;justify-content:center}
        .fz .grp span{transform:rotate(-90deg);white-space:nowrap;font:600 12.5px/1 "IBM Plex Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:#fff}
        .fz .br{position:absolute;border:2px solid rgba(255,255,255,.75);border-right:none;border-radius:14px 0 0 14px}
        .fz .br.o{border-color:rgba(255,180,160,.9)}
        .fz .rt{position:absolute;font:600 17px/1 "IBM Plex Mono",monospace;color:#7ee2a8;text-align:right}
        .fz .rt small{display:block;font:500 10.5px/1.3 "IBM Plex Mono",monospace;letter-spacing:.05em;text-transform:uppercase;color:rgba(255,255,255,.55);margin-top:3px}
        .fz .ct{position:absolute;background:#f5cf47;color:#141414;border-radius:9px;padding:9px 12px;font:600 15px/1 "IBM Plex Sans";box-shadow:0 6px 18px rgba(0,0,0,.35)}
        .fz .ct small{display:block;font:600 10px/1.2 "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase;opacity:.7;margin-bottom:3px}
        .hero-num{font:700 120px/0.95 "IBM Plex Sans";letter-spacing:-.05em;color:#fff}
        .hero-num small{font-size:60px}
        .inv{display:inline-block;margin-top:16px;background:rgba(229,9,20,.35);border:1px solid rgba(255,180,160,.35);border-radius:8px;padding:10px 16px;font-size:16px;color:#fff}
        .kbox{border:1.5px solid rgba(126,226,168,.55);border-radius:12px;padding:14px 18px;color:#fff;font-size:17px}
        .kbox b{font-size:24px;margin-right:6px}
        .rule{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:14px}
        .rule .card{padding:24px 24px;display:flex;flex-direction:column;gap:8px}
        .rule .rk{font:600 12px/1 "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--v4-red)}
        .rule b{font-size:23px;line-height:1.2}
        .rule .rs{font-size:17px;line-height:1.45;color:var(--ink-soft)}
        .rule .when{font-size:16.5px;line-height:1.4;color:#333;background:#fff4f4;border-radius:10px;padding:10px 12px;margin-top:auto}
        .rule .when strong{color:var(--v4-red)}
        .loop{display:grid;grid-template-columns:1fr 120px 1fr;align-items:stretch;margin-top:16px;gap:0}
        .loop .card{padding:28px 32px;display:flex;flex-direction:column;gap:10px}
        .loop .a{border-color:rgba(229,9,20,.35);background:linear-gradient(160deg,#fff 0%,#fff3f3 100%)}
        .loop .b{border-color:rgba(30,138,76,.35);background:linear-gradient(160deg,#fff 0%,#eef8f2 100%)}
        .loop .lk{font:600 12px/1 "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase}
        .loop .a .lk{color:var(--v4-red)} .loop .b .lk{color:var(--safe)}
        .loop h3{font-size:32px;margin:0}
        .loop .q{font-size:18.5px;line-height:1.45;color:#333}
        .loop .row{display:grid;grid-template-columns:130px 1fr;gap:12px;font-size:17px;line-height:1.4;padding-top:10px;border-top:1px solid var(--line)}
        .loop .row b{font:600 11.5px/1.5 "IBM Plex Mono",monospace;letter-spacing:.05em;text-transform:uppercase;color:var(--ink-soft)}
        .loop .mid{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:var(--ink-soft);font:600 12px/1.3 "IBM Plex Mono",monospace;text-transform:uppercase;letter-spacing:.05em;text-align:center}
        .loop .mid .arw{font-size:44px;color:var(--v4-red);line-height:1}
        .tl6{display:grid;grid-template-columns:repeat(6,1fr);margin-top:22px;position:relative}
        .tl6:before{content:"";position:absolute;left:4%;right:4%;top:17px;height:3px;background:linear-gradient(90deg,var(--v4-red),var(--v4-orange) 55%,#1e8a4c)}
        .tl6 .ev{padding:0 10px;text-align:center;position:relative}
        .tl6 .dot{width:36px;height:36px;border-radius:50%;margin:0 auto;background:#fff;border:3px solid var(--v4-red);position:relative;z-index:1}
        .tl6 .ev.nv .dot{background:var(--v4-red)} .tl6 .ev.rc .dot{border-color:var(--safe);background:#e8f5ee}
        .tl6 .m{font:600 14px/1 "IBM Plex Mono",monospace;letter-spacing:.05em;text-transform:uppercase;color:var(--ink-soft);margin:16px 0 8px}
        .tl6 b{display:block;font-size:20px;line-height:1.2;margin-bottom:6px}
        .tl6 span{font-size:15.5px;line-height:1.4;color:var(--ink-soft);display:block}
        .pill{display:inline-block;margin-top:10px;font:600 12px/1 "IBM Plex Mono",monospace;letter-spacing:.05em;text-transform:uppercase;border-radius:999px;padding:7px 12px}
        .pill.g{background:#e8f5ee;color:var(--safe)} .pill.r{background:#fdecec;color:var(--v4-red)}
        .tx{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:14px}
        .tx .card{padding:26px 28px;display:flex;flex-direction:column;gap:10px}
        .tx .tn{font:600 13px/1 "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--v4-red)}
        .tx h3{font-size:26px;margin:0}
        .tx .tf{font:600 15px/1.3 "IBM Plex Mono",monospace;color:var(--ink-soft)}
        .tx p{margin:0;font-size:17.5px;line-height:1.5;color:#333}
        .tx .own{margin-top:auto;font-size:16px;background:#fff4f4;border-radius:10px;padding:10px 12px}
        .tx .own b{color:var(--v4-red)}
"""

STAGES = [
    ("Impressões", "Quantas vezes o anúncio apareceu", "Alcance da mídia", "400.000"),
    ("Cliques", "Pessoas que clicaram e foram para a página ou WhatsApp", "Interesse no anúncio", "8.000"),
    ("Leads", "Contatos que deixaram nome e telefone ou chamaram", "Levantou a mão", "400"),
    ("MQL", "Leads com o perfil mínimo para comprar", "Lead qualificado pelo marketing", "120"),
    ("SQL", "MQL em que o vendedor abriu negociação real", "Oportunidade de venda", "48"),
    ("Vendas", "Negócio fechado: primeira compra do cliente", "Cliente novo", "12"),
]
COLORS = ["#3a0003", "#6e0208", "#a3050f", "#e50914", "#f0301a", "#ff481f"]

def funnel(x0, top, wmax, wmin, h, gap, with_num=False):
    n = len(STAGES); html = []; geo = []
    widths = [wmax - (wmax - wmin) * i / n for i in range(n + 1)]
    for i, (name, d, short, num) in enumerate(STAGES):
        wt, wb = widths[i], widths[i + 1]
        y = top + i * (h + gap)
        inset = (wt - wb) / 2
        left = x0 - wt / 2
        label = f'<span class="n">{num}</span><b>{name}</b>' if with_num else f'<div><b>{name}</b><small>{short}</small></div>'
        html.append(f'<div class="stg" style="left:{left:.0f}px;top:{y}px;width:{wt:.0f}px;height:{h}px;background:{COLORS[i]};clip-path:polygon(0 0,100% 0,calc(100% - {inset:.0f}px) 100%,{inset:.0f}px 100%);border-radius:4px">{label}</div>')
        geo.append((y, y + h, x0 + (wt + wb) / 4, x0 - (wt + wb) / 4))
    return "".join(html), geo

slides = []

# 1 capa
cover = cover_last.replace("</style>", CSS + "</style>", 1)
cover = cover.split('<div class="cover-content">')[0] + '<div class="cover-content"><div class="brand-lockup"><img src="assets/colli-white.png" alt="V4 Company Colli&amp;Co"></div><div><span class="eyebrow" style="background:rgba(255,255,255,.14);color:#fff;border-color:rgba(255,255,255,.3)">Material de apoio</span><h1 class="cover-title" style="margin-top:18px">Como funciona o funil de vendas</h1><p class="cover-subtitle">Lead, MQL, SQL e venda: o que significa cada etapa, quando ela conta e o que fazer com a venda recorrente</p></div></div></section>'
slides.append(lines[554].replace('data-title="Capa"', 'data-title="Como funciona o funil de vendas"') + "\n" + cover_css + "\n" + cover)

# 2 o que significa cada etapa
fh, geo = funnel(x0=440, top=10, wmax=640, wmin=150, h=86, gap=12)
parts = [fh]
for i, (name, d, short, num) in enumerate(STAGES):
    y0, y1, xr, xl = geo[i]
    cy = (y0 + y1) / 2
    parts.append(f'<div class="ln" style="left:{xr+14:.0f}px;top:{cy:.0f}px;width:{860-xr-14:.0f}px"></div>')
    parts.append(f'<div class="df" style="left:885px;top:{y0-4}px;width:600px;height:{y1-y0+8}px"><b>{name}</b><span>{d}</span></div>')
mk_top, mk_bot = geo[0][0], geo[3][1]; cm_top, cm_bot = geo[4][0], geo[5][1]
parts.append(f'<div class="grp" style="top:{mk_top}px;height:{mk_bot-mk_top}px;background:#280001"><span>Marketing</span></div>')
parts.append(f'<div class="grp" style="top:{cm_top}px;height:{cm_bot-cm_top}px;background:var(--v4-orange)"><span>Comercial</span></div>')
slides.append(f'''<section class="slide white" data-title="O que significa cada etapa"><div class="topline"></div><span class="eyebrow">O funil · etapa por etapa</span><h2 style="margin-top:12px;font-size:42px">O que significa cada etapa do funil</h2>
<div class="fz">{"".join(parts)}</div></section>''')

# 3 funil com números (estilo check-in)
fh, geo = funnel(x0=620, top=0, wmax=580, wmin=190, h=82, gap=12, with_num=True)
parts = [fh]
rates = [("2,0%", "CTR"), ("5,0%", "clique → lead"), ("30%", "lead → MQL"), ("40%", "MQL → SQL"), ("25%", "SQL → venda")]
costs = [("CPM", "R$ 25"), ("CPC", "R$ 1,25"), ("CPL", "R$ 25"), ("Custo/MQL", "R$ 83"), ("Custo/SQL", "R$ 208"), ("CAC", "R$ 833")]
for i in range(5):
    ya = (geo[i][0] + geo[i][1]) / 2; yb = (geo[i + 1][0] + geo[i + 1][1]) / 2
    xl = min(geo[i][3], geo[i + 1][3]) - 26
    parts.append(f'<div class="br" style="left:{xl:.0f}px;top:{ya:.0f}px;width:16px;height:{yb-ya:.0f}px"></div>')
    parts.append(f'<div class="rt" style="left:{xl-150:.0f}px;top:{(ya+yb)/2-14:.0f}px;width:140px">{rates[i][0]}<small>{rates[i][1]}</small></div>')
ya = (geo[2][0] + geo[2][1]) / 2; yb = (geo[5][0] + geo[5][1]) / 2; xo = geo[0][3] - 40
parts.append(f'<div class="br o" style="left:{xo-150:.0f}px;top:{ya:.0f}px;width:18px;height:{yb-ya:.0f}px"></div>')
parts.append(f'<div class="rt" style="left:{xo-300:.0f}px;top:{(ya+yb)/2-14:.0f}px;width:140px;color:#ffb4a0">3,0%<small>lead → venda</small></div>')
for i in range(6):
    y0, y1, xr, xl = geo[i]
    parts.append(f'<div class="ct" style="left:{xr+18:.0f}px;top:{(y0+y1)/2-21:.0f}px"><small>{costs[i][0]}</small>{costs[i][1]}</div>')
slides.append(f'''<section class="slide dark" data-title="Como ler o funil"><div class="topline"></div><span class="eyebrow">O funil · como ler os números</span><h2 style="margin-top:12px;font-size:42px;color:#fff">Como ler o funil: volume, taxa e custo de cada etapa<span class="tag-ilustr">exemplo ilustrativo</span></h2>
<div style="display:grid;grid-template-columns:330px 1fr;gap:0;margin-top:18px">
  <div style="display:flex;flex-direction:column;justify-content:center;gap:10px;color:#fff">
    <div class="hero-num">60<small>mil</small></div><div style="font-size:20px;font-weight:600">em vendas faturadas</div>
    <div class="inv">Investimento em mídia: R$ 10.000</div>
    <div style="display:flex;flex-direction:column;gap:10px;margin-top:22px">
      <div class="kbox"><b>R$ 5.000</b>ticket médio</div><div class="kbox"><b>6,0x</b>ROAS</div>
    </div>
    <div style="font-size:15px;line-height:1.5;color:rgba(255,255,255,.7);margin-top:16px"><span style="color:#7ee2a8;font-weight:600">Verde</span>: taxa de conversão entre as etapas.<br><span style="color:#f5cf47;font-weight:600">Amarelo</span>: quanto custou cada unidade da etapa.</div>
  </div>
  <div class="fz" style="height:560px">{"".join(parts)}</div>
</div></section>''')

# 4 detalhe das etapas de qualificação
def white(title, eyebrow, h2, body):
    return f'<section class="slide white vfill" data-title="{title}"><div class="topline"></div><span class="eyebrow">{eyebrow}</span><h2 style="margin-top:12px;font-size:42px;max-width:1400px">{h2}</h2>\n{body}\n</section>'

slides.append(white("Lead, MQL, SQL e venda", "O funil · o que entra e o que fica de fora",
  "A diferença entre lead, MQL, SQL e venda está no filtro de cada etapa",
  """<p class="expl">Cada etapa é um filtro. O que separa uma da outra é um critério claro, combinado entre marketing e comercial e anotado no CRM. Sem esse combinado, cada pessoa conta de um jeito e os números não fecham.</p>
  <div class="tx grow" style="grid-template-columns:repeat(4,1fr)">
    <div class="card"><span class="tn">Lead</span><h3>Levantou a mão</h3><p>Qualquer contato que pediu informação, preço ou atendimento, por formulário, WhatsApp, ligação ou e-mail.</p><div class="own"><b>Não conta:</b> o mesmo contato repetido no período, spam, fornecedor, candidato a vaga.</div></div>
    <div class="card"><span class="tn">MQL</span><h3>Tem perfil</h3><p>Lead que passa nos critérios mínimos da empresa: o tipo de cliente que ela atende, a região, o produto e o volume certos, e que respondeu.</p><div class="own"><b>Quem marca:</b> SDR ou atendimento, no primeiro contato.</div></div>
    <div class="card"><span class="tn">SQL</span><h3>Virou oportunidade</h3><p>MQL em que o vendedor confirmou a necessidade e abriu negociação: reunião feita, proposta ou orçamento enviado.</p><div class="own"><b>Quem marca:</b> o vendedor, quando a proposta sai.</div></div>
    <div class="card"><span class="tn">Venda</span><h3>Fechou</h3><p>O cliente novo fez a primeira compra: contrato assinado ou pedido faturado, conforme a régua combinada.</p><div class="own"><b>Depois:</b> as compras seguintes do mesmo cliente são recorrência.</div></div>
  </div>"""))

# 5 quando conta
slides.append(white("Quando cada etapa conta", "Quando contabilizar · a regra de cada etapa",
  "Cada etapa conta uma vez, numa data fixa, e não sai mais da conta",
  """<p class="expl">Um lead pode levar semanas ou meses para virar venda. Para o número de um mês não mudar toda vez que alguém atualiza o CRM, cada etapa precisa de uma data de referência que não muda.</p>
  <div class="rule grow">
    <div class="card"><span class="rk">Lead</span><b>No dia em que o contato chegou</b><span class="rs">Uma vez por contato no período. Se depois for desqualificado, continua contando como lead.</span><div class="when"><strong>Chegou em 30/03:</strong> conta em março, mesmo que a conversa siga em abril.</div></div>
    <div class="card"><span class="rk">MQL</span><b>Uma vez, quando foi qualificado</b><span class="rs">Para comparar taxas, o MQL costuma ser atribuído ao mês em que o lead entrou (leitura por safra).</span><div class="when"><strong>Qualificou em abril</strong> um lead de março: na safra, soma em março.</div></div>
    <div class="card"><span class="rk">SQL</span><b>Uma vez, quando a proposta saiu</b><span class="rs">Mesma lógica do MQL. Se a negociação morrer, o SQL continua na conta: a etapa foi alcançada.</span><div class="when"><strong>Uma vez SQL, sempre SQL.</strong> Muda a situação, não o histórico.</div></div>
    <div class="card"><span class="rk">Venda</span><b>Na data do fechamento</b><span class="rs">Contrato assinado ou pedido faturado. A empresa escolhe uma régua e usa sempre a mesma.</span><div class="when"><strong>Fechou em maio</strong> um lead de março: a venda soma em maio.</div></div>
  </div>
  <div class="callout" style="margin-top:14px">Em ciclos de venda longos, a venda de um mês quase nunca vem dos leads daquele mês. Por isso a taxa SQL → venda se lê no <strong>trimestre</strong>, não no mês isolado.</div>"""))

# 6 recorrência
slides.append(white("Venda nova e recorrente", "Recorrência · quando a venda é recorrente",
  "A primeira compra é aquisição. Da segunda em diante, é recorrência",
  """<p class="expl">O funil mede quanto custa e quanto rende <b>trazer um cliente novo</b>. Quando esse cliente volta a comprar, renova ou paga a mensalidade, a receita é da carteira e não volta a passar pelo funil.</p>
  <div class="loop grow">
    <div class="card a"><span class="lk">Aquisição · venda nova</span><h3>1ª compra do cliente</h3><p class="q">Um cliente que nunca comprou fecha o primeiro negócio.</p>
      <div class="row"><b>Entra em</b><span>Funil (lead → MQL → SQL → venda), meta de vendas novas, CAC e retorno da mídia.</span></div>
      <div class="row"><b>Conta</b><span>1 venda nova, na data do fechamento.</span></div>
      <div class="row"><b>Exemplo</b><span>Primeiro pedido, assinatura do contrato, primeira mensalidade.</span></div></div>
    <div class="mid"><span class="arw">→</span>o cliente entra na carteira</div>
    <div class="card b"><span class="lk">Recorrência · carteira</span><h3>2ª compra em diante</h3><p class="q">O cliente que já comprou volta a comprar, renova ou continua pagando.</p>
      <div class="row"><b>Entra em</b><span>Receita recorrente, retenção, valor do cliente no tempo (LTV), venda de outros produtos.</span></div>
      <div class="row"><b>Não entra</b><span>Não é lead, não é MQL, não é SQL e não é venda nova, mesmo que o cliente chame pelo site.</span></div>
      <div class="row"><b>Exemplo</b><span>Recompra, renovação, mensalidades seguintes, upgrade de plano.</span></div></div>
  </div>
  <div class="callout" style="margin-top:14px">Somar recompra no resultado do funil faz o mês parecer melhor do que foi e esconde se a aquisição está funcionando. <strong>Os dois números existem, mas em lugares diferentes.</strong></div>"""))

# 7 exemplo
slides.append(white("Um cliente ao longo do ano", "Recorrência · exemplo passo a passo",
  "Um cliente, seis momentos: onde cada um entra na conta<span class=\"tag-ilustr\">exemplo ilustrativo</span>",
  """<p class="expl">Uma empresa clica num anúncio em março. Veja em que mês e em que número cada passo dela aparece.</p>
  <div class="tl6" style="margin-bottom:22px">
    <div class="ev"><div class="dot"></div><div class="m">10/mar</div><b>Preenche o formulário</b><span>1 lead em março.</span></div>
    <div class="ev"><div class="dot"></div><div class="m">12/mar</div><b>Atendimento qualifica</b><span>Tem o perfil: 1 MQL.</span></div>
    <div class="ev"><div class="dot"></div><div class="m">02/abr</div><b>Proposta enviada</b><span>1 SQL.</span></div>
    <div class="ev nv"><div class="dot"></div><div class="m">20/mai</div><b>Primeira compra</b><span>1 venda nova em maio. Entra no funil, no CAC e na meta.</span><span class="pill r">venda nova</span></div>
    <div class="ev rc"><div class="dot"></div><div class="m">15/jul</div><b>Compra de novo</b><span>Receita da carteira, fora do funil.</span><span class="pill g">recorrente</span></div>
    <div class="ev rc"><div class="dot"></div><div class="m">08/out</div><b>Chama pelo site</b><span>Pede outro produto. Vai para o vendedor da carteira, não vira lead novo.</span><span class="pill g">recorrente</span></div>
  </div>
  <div class="card" style="padding:4px 22px"><table class="data-table tight"><thead><tr><th>Como fica no relatório</th><th class="num">Lead</th><th class="num">MQL</th><th class="num">SQL</th><th class="num">Venda nova</th><th class="num">Recorrente</th></tr></thead><tbody>
    <tr><td><strong>Março e abril</strong> (entrada e qualificação)</td><td class="num">1</td><td class="num">1</td><td class="num">1</td><td class="num muted">0</td><td class="num muted">0</td></tr>
    <tr><td><strong>Maio</strong> (primeira compra)</td><td class="num muted">0</td><td class="num muted">0</td><td class="num muted">0</td><td class="num"><strong>1</strong></td><td class="num muted">0</td></tr>
    <tr><td><strong>Julho e outubro</strong></td><td class="num muted">0</td><td class="num muted">0</td><td class="num muted">0</td><td class="num muted">0</td><td class="num">2 compras</td></tr>
  </tbody></table></div>
  <div class="callout" style="margin-top:16px">Resultado no ano: <strong>1 lead, 1 MQL, 1 SQL e 1 venda nova</strong>, mais duas compras recorrentes. Se o pedido de outubro virasse lead novo, o funil ficaria inflado e a conversão pareceria melhor do que é.</div>"""))

# 8 taxas
slides.append(white("O que cada taxa indica", "Como usar o funil · achar onde ele quebra",
  "Quando a meta não bate, a taxa de cada etapa mostra onde agir",
  """<p class="expl">Olhar só o número de vendas não diz o que corrigir. Descendo etapa por etapa, dá para ver exatamente onde o funil perde gente, e cada ponto de quebra tem um dono diferente.</p>
  <div class="tx grow">
    <div class="card"><span class="tn">Taxa 1</span><h3>Lead → MQL</h3><span class="tf">MQL ÷ leads</span><p>Se cair, está chegando gente sem perfil: público, anúncio ou palavra-chave atraindo o cliente errado.</p><div class="own"><b>Quem age:</b> marketing (segmentação, mensagem, página).</div></div>
    <div class="card"><span class="tn">Taxa 2</span><h3>MQL → SQL</h3><span class="tf">SQL ÷ MQL</span><p>Se cair, o lead bom não está virando proposta: demora no atendimento, falta de seguimento, abordagem fraca.</p><div class="own"><b>Quem age:</b> comercial (tempo de resposta, cadência).</div></div>
    <div class="card"><span class="tn">Taxa 3</span><h3>SQL → venda</h3><span class="tf">vendas novas ÷ SQL</span><p>Se cair, a proposta não está fechando: preço, condição, prazo, concorrência ou negociação.</p><div class="own"><b>Quem age:</b> comercial e produto (oferta, fechamento).</div></div>
  </div>
  <div class="callout" style="margin-top:14px">E antes das taxas, o volume: <strong>se faltou lead</strong>, olhar primeiro se o investimento e o alcance da mídia ficaram no planejado.</div>"""))

# 9 glossário
slides.append(white("Glossário", "Glossário", "Os termos do funil em uma página",
  """<div class="card grow" style="padding:6px 24px;margin-top:14px"><table class="data-table score-table gloss"><tbody>
    <tr><td><strong>Lead</strong></td><td>Contato que pediu informação, preço ou atendimento.</td><td><strong>Venda nova</strong></td><td>Primeira compra de um cliente. É o fim do funil de aquisição.</td></tr>
    <tr><td><strong>MQL</strong></td><td><i>Marketing Qualified Lead</i>: lead com o perfil mínimo para comprar.</td><td><strong>Recorrência</strong></td><td>Compras seguintes do mesmo cliente: recompra, renovação, mensalidade.</td></tr>
    <tr><td><strong>SQL</strong></td><td><i>Sales Qualified Lead</i>: oportunidade com negociação aberta.</td><td><strong>Taxa de conversão</strong></td><td>Etapa de baixo dividida pela de cima. Ex.: MQL ÷ leads.</td></tr>
    <tr><td><strong>CTR</strong></td><td>Cliques divididos pelas impressões do anúncio.</td><td><strong>CPL</strong></td><td>Custo por lead: investimento dividido pelos leads.</td></tr>
    <tr><td><strong>CAC</strong></td><td>Custo para trazer um cliente novo: investimento dividido pelas vendas novas.</td><td><strong>Ticket médio</strong></td><td>Faturamento das vendas novas dividido pela quantidade delas.</td></tr>
    <tr><td><strong>ROAS</strong></td><td>Faturamento dividido pelo investimento em mídia.</td><td><strong>LTV</strong></td><td>Quanto um cliente fatura em todo o tempo em que compra da empresa.</td></tr>
    <tr><td><strong>Safra</strong></td><td>Leitura que agrupa cada etapa pelo mês em que o lead entrou.</td><td><strong>Ciclo de vendas</strong></td><td>Tempo entre o primeiro contato e a primeira compra.</td></tr>
    <tr><td><strong>BowTie</strong></td><td>Funil em forma de gravata-borboleta: aquisição de um lado, retenção e expansão do outro.</td><td><strong>Commit</strong></td><td>O nó da BowTie: o momento em que cliente e empresa fecham negócio.</td></tr>
    <tr><td><strong>Retenção</strong></td><td>Quanto da receita dos clientes atuais continua no período seguinte.</td><td><strong>Expansão</strong></td><td>Receita extra dos mesmos clientes: compram mais ou outros produtos.</td></tr>
  </tbody></table></div>"""))

slides.append('<section class="slide red" data-title="Resumo"><div class="sphere" style="width:420px;height:420px;left:-120px;bottom:-140px;opacity:.4"></div><div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:20px"><span class="eyebrow" style="align-self:center">Em resumo</span><h1 style="font-size:58px;margin:0;max-width:1300px">Cada etapa conta uma vez, numa data fixa. A primeira compra é do funil, as seguintes são da carteira.</h1></div></section>')

exec(open(pathlib.Path(__file__).with_name("deck_didatico_extra.py")).read())
html = head + "\n" + "\n      ".join(slides) + "\n" + tail.replace("01 / 01", f"01 / {len(slides):02d}")
(OUT / "index.html").write_text(html)
print(len(slides), OUT)
