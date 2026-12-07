# Check-in do ano 2026 da Cliente Exemplo (jan–nov): resultados mês a mês, campanhas, embasamento do lead score e o plano de ação (lead score V2).
# Parte 1: cabeçalho, ajudantes de gráfico e os blocos 01 a 03. A parte 2 (blocos do lead score) e o fechamento vêm de lead-score-build-v02.py.
# Dados: Growth Pack (investimento, leads, MQL, SQL), XLSX "2026 - Dados Inbound - Cliente (Novembro).xlsx" (faturamento, vendas, canal), planilha de leads
# da Cliente (abas mensais: qualificação, UF, e-mail, CNAE, UTM). Agregados em checkin-ano-2026/*.json (sem dado de lead).
import json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILL = os.path.expanduser("~/.claude/skills/checkin-ropre-quarter")
sys.path.insert(0, os.path.join(SKILL, "scripts"))
from visual_kit import *

# Títulos curtos e autoexplicativos (regra da skill, seção 7): troca pelo começo do título calculado.
_head0 = head
TITULOS = [("Cada R$ XX investido", "Cada R$ XX em mídia virou R$ XX"),
           ("Abril fechou em", "Abril foi puxado por um único pedido da Cliente A"),
           ("A recorrência sustenta", "A recorrência segurou o caixa do ano"),
           ("O resultado líquido do ano", "Lucro líquido de R$ XX em 2026"),
           ("A qualificação caiu", "Qualificação caiu de 42% para 18%"),
           ("O gargalo foi a entrada", "O funil quebrou na entrada, do lead ao MQL"),
           ("Só 53% das vendas", "Metade das vendas não tem origem rastreada"),
           ("O Google recebe 80%", "Google traz volume, Meta traz lead barato"),
           ("Institucional é a campanha", "Institucional qualifica, topo de funil só enche"),
           ("A busca pelo nome da Cliente", "A busca pelo nome da Cliente é a que mais vende"),
           ("No Meta, Reels e Feed", "No Meta, Reels e Feed qualificam mais"),
           ("Pará, Maranhão e Alagoas", "A Paraíba compra, a Bahia só dá lead"),
           ("O e-mail da empresa não qualifica", "Lead com e-mail da empresa compra mais"),
           ("Faixa A e B qualificam", "Faixas A e B geram a maioria dos clientes"),
           ("Varejo de saneantes", "Saneantes concentram os clientes da Cliente"),
           ("Lead score: a mídia passa", "Lead score: a mídia busca o lead que vale mais"),
           ("Hoje o Google e o Meta contam", "Hoje a mídia trata todo lead como igual"),
           ("Oito passos do formulário", "Do formulário à mídia em segundos"),
           ("Valor do lead = chance", "Valor = chance × ticket"),
           ("CNAE e estado são os dados", "CNAE e estado pesam mais"),
           ("Da V1 para a V2", "V2: estado e e-mail passam a pesar mais"),
           ("A escada tem quatro", "Quatro degraus de valor do lead"),
           ("Seis leads, seis valores", "Seis leads, seis valores diferentes"),
           ("Teste qualquer lead", "Simule o valor de qualquer lead"),
           ("O Google e o Meta passam a saber", "A mídia passa a saber o valor de cada lead"),
           ("Conferir os primeiros leads", "Dezembro: conferir os leads, depois trocar a meta")]
def head(eyebrow, h2, size=40, sub=""):
    for k, v in TITULOS:
        if h2.startswith(k): return _head0(eyebrow, v, 44, sub)
    return _head0(eyebrow, h2, size, sub)

OUT = os.path.join(HERE, "cliente-exemplo-checkin-ano-2026-deploy")
A = os.path.join(OUT, "assets")
os.makedirs(A, exist_ok=True)
shutil.copy(os.path.join(ROOT, "cliente-exemplo-checkin-quarter-ago-out-2026-deploy", "assets", "cliente-logo.png"), os.path.join(A, "cliente-logo.png"))
for f in os.listdir(os.path.join(HERE, "assets-lead-score")):
    shutil.copy(os.path.join(HERE, "assets-lead-score", f), os.path.join(A, f))
for f in ("colli-conecta-flavio.jpg", "qr-colli-conecta.png"):
    shutil.copy(os.path.join(SKILL, "assets", "fixos", f), os.path.join(A, f))

DA = json.load(open(os.path.join(HERE, "checkin-ano-2026", "dados-ano.json")))
FU = json.load(open(os.path.join(HERE, "checkin-ano-2026", "fund.json")))
C7 = json.load(open(os.path.join(HERE, "checkin-ano-2026", "cnae7.json")))
CFG = json.load(open(os.path.join(ROOT, "qualificacao-value-based", "cliente-v0.2.config.json")))
MOTOR = os.path.join(os.path.dirname(ROOT), "skills-gerais", "Invictus Growth", "motor-qualificacao-value-based", "motor", "src", "engine.mjs")
EY = "Cliente Exemplo · check-in 2026"
MS = DA["meses"]
MN = [m["m"] for m in MS]
PEDIDO_GRANDE = 292000.00
MS[3]["aq"] += PEDIDO_GRANDE; MS[3]["rc"] -= PEDIDO_GRANDE; MS[3]["nrc"] = 5   # mesmo critério do check-in de ago–out


def pct(x, d=0): return (("%." + str(d) + "f") % (x * 100)).replace(".", ",") + "%"
def num(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def mil(v):
    if abs(v) >= 1e6: return "R$ " + ("%.2f" % (v / 1e6)).replace(".", ",") + " mi"
    if abs(v) >= 1e5: return "R$ %d mil" % round(v / 1e3)
    return "R$ " + ("%.1f" % (v / 1e3)).replace(".", ",") + " mil"
def soma(k, a=0, b=11): return sum(m[k] for m in MS[a:b])

# ------------------------------------------------------------------ ajudantes de gráfico
def colunas(vals, labs, mx, cor="#c8102e", meta=None, meta_rot="", h=270, corte=None, cores=None, fmt=mil, sub=None):
    """Colunas por mês. Valor acima de mx é cortado (marca de quebra). meta = linha tracejada."""
    cols = ""
    for i, (v, l) in enumerate(zip(vals, labs)):
        c = (cores[i] if cores else cor)
        cut = v > mx
        hh = min(v, mx) / mx * h
        brk = '<i style="position:absolute;left:-2px;right:-2px;top:34%;height:9px;background:#fff;transform:skewY(-6deg)"></i>' if cut else ""
        cols += ('<div style="flex:1 1 0;min-width:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:%dpx">'
                 '<div style="font:700 12px/1.15 IBM Plex Mono,monospace;color:var(--ink);margin-bottom:5px;white-space:nowrap">%s%s</div>'
                 '<div style="position:relative;width:78%%;height:%.1fpx;background:%s;border-radius:7px 7px 0 0">%s</div></div>'
                 % (h + 34, fmt(v), "▲" if cut else "", max(hh, 3), c, brk))
    ml = ""
    if meta:
        ml = ('<div style="position:absolute;left:196px;right:0;bottom:%.1fpx;border-top:2px dashed #141414;opacity:.55"></div>'
              '<div style="position:absolute;right:0;bottom:%.1fpx;font:700 11px/1 IBM Plex Mono,monospace;color:#141414;background:#fff;padding:2px 6px;border-radius:5px">%s</div>'
              % (meta / mx * h, meta / mx * h + 4, meta_rot))
    return ('<div style="position:relative;padding:0 0 0 196px;border-bottom:2px solid rgba(20,20,20,.15)"><div style="display:flex;gap:6px;align-items:flex-end;position:relative;z-index:1">%s</div>%s</div>' % (cols, ml))

def linha_graf(vals, mx, cor="#c8102e", meta=None, meta_rot="", h=250, fmt=mil, pcor=None, serie2=None, esq=196, ncols=None):
    """Gráfico de linhas: um ponto por mês, no centro da coluna da tabela de baixo (mesmo recuo de 196px). Valor acima de mx é cortado (▲)."""
    n = ncols or len(vals)
    pad = 34
    H = h + pad
    xs = [(i + .5) / n * 100 for i in range(n)]
    ys = [min(v, mx) / mx * h + 8 for v in vals]
    pts = " ".join("%.3f,%.1f" % (x, H - y) for x, y in zip(xs, ys))
    area = "%.3f,%d %s %.3f,%d" % (xs[0], H, " ".join("%.3f,%.1f" % (x, H - y) for x, y in zip(xs, ys)), xs[-1], H)
    svg = ('<svg viewBox="0 0 100 %d" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%%;height:%dpx;overflow:visible">'
           '<polygon points="%s" fill="%s" opacity=".08"/><polyline points="%s" fill="none" stroke="%s" stroke-width="3" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg>' % (H, H, area, cor, pts, cor))
    if serie2:
        p2 = " ".join("%.3f,%.1f" % (x, H - (min(v, mx) / mx * h + 8)) for x, v in zip(xs, serie2))
        svg = svg.replace("</svg>", '<polyline points="%s" fill="none" stroke="#141414" stroke-width="2.5" stroke-dasharray="7 6" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg>' % p2)
    dots = ""
    for i, (v, x, y) in enumerate(zip(vals, xs, ys)):
        c = pcor[i] if pcor else cor
        dots += ('<i style="position:absolute;left:%.3f%%;bottom:%.1fpx;width:13px;height:13px;margin:0 0 -6px -6px;border-radius:50%%;background:%s;border:3px solid #fff;box-shadow:0 0 0 1px %s"></i>'
                 '<b style="position:absolute;left:%.3f%%;bottom:%.1fpx;transform:translateX(-50%%);font:700 12px/1 IBM Plex Mono,monospace;color:var(--ink);white-space:nowrap;text-shadow:0 0 3px #f6f4f2,0 0 3px #f6f4f2,0 0 5px #f6f4f2">%s%s</b>'
                 % (x, y, c, c, x, y + 12, fmt(v), "▲" if v > mx else ""))
    ml = ""
    if meta:
        ml = ('<div style="position:absolute;left:0;right:0;bottom:%.1fpx;border-top:2px dashed #141414;opacity:.5"></div>'
              '<div style="position:absolute;right:0;bottom:%.1fpx;font:700 11px/1 IBM Plex Mono,monospace;color:#141414;background:#fff;padding:2px 6px;border-radius:5px">%s</div>'
              % (meta / mx * h + 8, meta / mx * h + 12, meta_rot))
    return '<div style="position:relative;margin-left:%dpx;height:%dpx;border-bottom:2px solid rgba(20,20,20,.15)">%s%s%s</div>' % (esq, H, ml, svg, dots)

def linhas(rotulos, linhas_, cols=None):
    """Tabela mensal: rotulos = nomes das colunas (meses); linhas_ = [(nome, [valores já formatados], destaque)]."""
    n = len(rotulos)
    g = "190px repeat(%d,minmax(0,1fr))" % n
    out = '<div style="display:grid;grid-template-columns:%s;gap:0 6px;font:700 11px/1.2 IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.04em;text-transform:uppercase;padding-bottom:5px;border-bottom:1px solid rgba(20,20,20,.15)"><span></span>%s</div>' % (g, "".join('<span style="text-align:center">%s</span>' % r for r in rotulos))
    for lin in linhas_:
        nome, vs, hi = lin[:3]; cor = lin[3] if len(lin) > 3 else "var(--ink)"; difrow = len(lin) > 3 and lin[3] is None
        out += ('<div style="display:grid;grid-template-columns:%s;gap:0 6px;padding:5px 0;border-bottom:1px solid rgba(20,20,20,.06);align-items:center%s"><span style="font-size:14px;color:var(--ink)">%s</span>%s</div>'
                % (g, ";background:rgba(229,9,20,.05)" if hi else "", nome, "".join('<span style="text-align:center;font:%d 12.5px IBM Plex Mono,monospace;color:%s">%s</span>' % (700 if hi else 500, ("#13633a" if v.startswith("+") else "#c8102e") if difrow else cor, v) for v in vs)))
    return out

def hbar(rot, v, mx, cor, sub="", val=None, lw=250, vw=70):
    return ('<div style="display:grid;grid-template-columns:%dpx 1fr %dpx;gap:12px;align-items:center;margin:6px 0">'
            '<div style="font-size:15px;color:var(--ink);line-height:1.2">%s%s</div>'
            '<div style="height:22px;background:rgba(20,20,20,.05);border-radius:7px;overflow:hidden"><i style="display:block;height:100%%;width:%.1f%%;background:%s;border-radius:7px"></i></div>'
            '<div style="font:700 15px/1 IBM Plex Mono,monospace;color:var(--ink);text-align:right">%s</div></div>'
            % (lw, vw, rot, '<small style="display:block;font-size:12px;color:var(--ink-soft);margin-top:2px">%s</small>' % sub if sub else "", max(1.5, v / mx * 100), cor, val if val is not None else pct(v)))

def tabela(cab, linhas_, cols, hi=()):
    g = cols
    out = '<div style="display:grid;grid-template-columns:%s;gap:6px 14px;align-items:center;font:700 11px/1.2 IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.04em;text-transform:uppercase;padding-bottom:6px;border-bottom:1px solid rgba(20,20,20,.15)">%s</div>' % (g, "".join("<span>%s</span>" % c for c in cab))
    for i, r in enumerate(linhas_):
        out += ('<div style="display:grid;grid-template-columns:%s;gap:6px 14px;align-items:center;padding:6px 0;border-bottom:1px solid rgba(20,20,20,.06)%s">%s</div>'
                % (g, ";background:rgba(30,138,76,.07)" if i in hi else "", "".join(c if c.startswith("<") else '<span style="font-size:14.5px;color:var(--ink)">%s</span>' % c for c in r)))
    return out

def mini(v, mx, cor, txt=None):
    return ('<div style="display:flex;align-items:center;gap:8px"><div style="flex:1;height:13px;background:rgba(20,20,20,.05);border-radius:5px;overflow:hidden">'
            '<i style="display:block;height:100%%;width:%.1f%%;background:%s;border-radius:5px"></i></div><b style="font:700 13px IBM Plex Mono,monospace;width:50px;text-align:right">%s</b></div>' % (max(1.5, v / mx * 100), cor, txt if txt is not None else pct(v)))

def kpi(rot, valor, sub, cls=""):
    return card(rot, '<span style="font-size:40px;letter-spacing:-.03em">%s</span>' % valor, sub, cls)

# ================================================================== números do ano
AQ = [m["aq"] for m in MS]; RC = [m["rc"] for m in MS]; TOT = [m["tot"] for m in MS]; INV = [m["inv"] for m in MS]; LUC = [m["lucro"] for m in MS]
NAQ = [m["naq"] for m in MS]; NRC = [m["nrc"] for m in MS]
T_AQ, T_RC, T_TOT, T_INV, T_LUC = sum(AQ), sum(RC), sum(TOT), sum(INV), sum(LUC)
META_AQ = 40000
Q = lambda a, b: (sum(AQ[a:b]), sum(RC[a:b]), sum(TOT[a:b]))


def sumario_compacto(eyebrow, titulo, blocos):
    """Sumário com cinco blocos: tópicos em linha, para o menu caber no slide."""
    rows = "".join('<div class="menu-row"><div class="menu-num">%02d</div><div class="menu-card" style="padding:12px 22px"><h3>%s</h3><div class="subs" style="flex-direction:row;flex-wrap:wrap;gap:2px 16px;margin-top:6px">%s</div></div></div>'
                   % (i, b, "".join("<div>%s</div>" % t for t in subs)) for i, (b, subs) in enumerate(blocos, 1))
    SL.append('<section class="slide dark" data-title="Sumário"><div class="topline"></div><div style="display:flex;height:100%%;align-items:flex-end;justify-content:space-between;gap:60px;padding-bottom:60px">'
              '<div><span class="menu-hero-eyebrow">%s</span><h1 class="menu-hero-title">%s</h1></div>'
              '<div style="flex:0 0 660px;display:flex;flex-direction:column;gap:9px">%s</div></div></section>' % (eyebrow, titulo, rows))

# ================================================================== capa e sumário
capa("Cliente Exemplo", "Retrospectiva 2026",
     "Indicadores do ano de 2026, acertos, erros e o plano de ação para construirmos um 2027 melhor")
sumario_compacto("Check-in 2026", "Sumário",
        [("Indicadores Gerais", ["O ano em números", "Aquisição e recorrência", "Resultado líquido", "Taxa de qualificação", "Funil"]),
         ("Campanhas", ["Vendas por canal", "Google Ads", "Meta Ads"]),
         ("Embasamento do lead score", ["Estado", "E-mail da empresa", "Atividade (CNAE)"]),
         ("Plano de ação", ["Lead score", "Régua e simulador", "Google, Meta e próximos passos"]),
         ("Projeção 2027", ["Break-even 2027", "Qualificação por semestre", "Aquisição 2026 e 2027", "Plano de mídia", "Resultado por verba", "Novos canais"])])

# ================================================================== 01 Resultados do ano
divisor(1, "Indicadores<br>Gerais", "Quanto faturamos com aquisição e com recorrência, o resultado líquido e como a qualificação se comportou mês a mês.",
        ["O ano em números", "Aquisição e recorrência", "Resultado líquido", "Taxa de qualificação", "Funil"], "foto-laboratorio.jpg", "35% center", EY)

pc_rec = T_RC / T_TOT
GL = [m["leads_gp"] for m in MS]; GM = [m["mql_gp"] for m in MS]; GS = [m["sql_gp"] for m in MS]
f_l, f_m, f_s, f_c = sum(GL[2:]), sum(GM[2:]), sum(GS[2:]), sum(NAQ[2:])
slide("O ano em números",
      head("01 · Indicadores Gerais · funil do ano", "Cada R$ XX investido em mídia virou R$ %d faturados: R$ XX trouxeram %d clientes novos e R$ XXhões em 2026" % (round(T_TOT / T_INV), f_c), 38)
      + row('<style>.f4 .fun9>div{height:88px;font-size:24px}.f4 .fun9 small{font:700 28px/1.1 "IBM Plex Mono",monospace;letter-spacing:0;margin-top:4px;opacity:1}.f4 .exits div{font-size:19px;padding:12px 20px}.f4 .exits small{font-size:20px;font-weight:700;opacity:1}</style><div class="f4" style="flex:0 0 620px">' + funil_trapezios([("Leads", num(f_l), "#7f1d1d"), ("MQL", num(f_m), "#a3131c"), ("SQL", num(f_s), "#c8102e"), ("Clientes novos", num(f_c), "#13633a")],
                                                             [("Lead → MQL", pct(f_m / f_l, 1), "#5f5a5a"), ("MQL → SQL", pct(f_s / f_m, 1), "#5f5a5a"), ("SQL → cliente", pct(f_c / f_s, 1), "#13633a")], 620) + "</div>"
            + '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:14px">'
            + kpi("Investimento em mídia", "R$ " + num(T_INV), "Meta e Google, jan–nov")
            + kpi("Faturamento total", mil(T_TOT), "aquisição + recorrência", "hi")
            + kpi("Aquisição", mil(T_AQ), "abril inclui R$ XX da Cliente A")
            + kpi("Recorrência", mil(T_RC), "%s do faturamento" % pct(pc_rec))
            + kpi("Resultado líquido", mil(T_LUC), "25% de margem − mídia − serviço", "ok")
            + kpi("Retorno sobre a mídia", num(T_TOT / T_INV, 0) + "×", "faturamento ÷ investimento")
            + "</div>", 34, "center"),
      fonte="Funil de março a novembro (jan e fev sem MQL e SQL lançados). Clientes novos = 1ª compra no mês. Sem a Cliente A, a aquisição do ano é %s. Dezembro não entra." % mil(T_AQ - PEDIDO_GRANDE))

NOME_MES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov"]
var = lambda a: ["—"] + [("%+d%%" % round((a[i] / a[i - 1] - 1) * 100) if a[i - 1] else "—") for i in range(1, 11)]
qa = Q(0, 3), Q(3, 6), Q(6, 9), Q(9, 11)
slide("Aquisição mês a mês",
      head("01 · Indicadores Gerais · faturamento de aquisição", "Abril fechou em R$ XX com um único pedido; fora ele, só junho passou da meta de R$ XX e novembro fechou em R$ XX")
      + fill(linha_graf(AQ, 135000, "#c8102e", META_AQ, "Meta R$ XX", 250, pcor=["#13633a" if v >= META_AQ else "#c8102e" for v in AQ])
             + linhas(NOME_MES, [("Aquisição (1ª compra)", ["%s" % num(v) for v in AQ], True), ("Clientes novos", [str(v) for v in NAQ], False),
                                 ("Variação vs mês anterior", var(AQ), False), ("% da meta", ["%d%%" % round(v / META_AQ * 100) for v in AQ], False)])
             + '<div style="font-size:14px;color:var(--ink-soft)">Por trimestre: <b>%s</b> no 1º, <b>%s</b> no 2º, <b>%s</b> no 3º e <b>%s</b> em out–nov. Valores em R$. Abril: ponto cortado; <b>R$ XX</b> são de um pedido da Cliente A, lead de março.</div>' % tuple(mil(q[0]) for q in qa), 12),
      fonte="1ª compra no mês da 1ª venda. Meta como no check-in de ago–out. Abril inclui o pedido de R$ XX da Cliente A, lead de março.")

slide("Recorrência mês a mês",
      head("01 · Indicadores Gerais · faturamento de recorrência", "A recorrência sustenta o faturamento: R$ XXhão no ano, com picos em julho, setembro e novembro")
      + fill(linha_graf(RC, 230000, "#9b2230", None, "", 250)
             + linhas(NOME_MES, [("Recorrência", [num(v) for v in RC], True), ("Clientes recomprando", [str(v) for v in NRC], False),
                                 ("Variação vs mês anterior", var(RC), False), ("% do faturamento total", ["%d%%" % round(RC[i] / TOT[i] * 100) for i in range(11)], False)])
             + '<div style="font-size:14px;color:var(--ink-soft)">Por trimestre: <b>%s</b> no 1º, <b>%s</b> no 2º, <b>%s</b> no 3º e <b>%s</b> em out–nov.</div>' % tuple(mil(q[1]) for q in qa), 12),
      fonte="Recorrência = faturamento do mês de clientes cuja 1ª compra foi em mês anterior.")

# faturamento total + lucro real
slide("Resultado líquido mês a mês",
      head("01 · Indicadores Gerais · aquisição + recorrência", "O resultado líquido do ano foi de R$ XX; abril sozinho responde por R$ XX e só fevereiro ficou perto do zero (R$ XX)", 38)
      + fill(linha_graf(TOT, 300000, "#c8102e", None, "", 130)
             + linhas(NOME_MES, [("Faturamento total", [num(v) for v in TOT], True), ("Margem de contribuição 25%", [num(v * .25) for v in TOT], False),
                                 ("Investimento em mídia", [num(v) for v in INV], False), ("Serviço (R$ XX/mês)", ["5.000"] * 11, False),
                                 ("Resultado líquido", [num(v) for v in LUC], True, "#13633a"),
                                 ("Resultado líquido acumulado", [num(sum(LUC[:i + 1])) for i in range(11)], True, "#13633a")])
             + '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:2px">'
             + card("Faturamento", mil(T_TOT), "") + card("Margem de contribuição", mil(T_TOT * .25), "") + card("Mídia + serviço", mil(T_INV + 55000), "") + card("Resultado líquido", mil(T_LUC), "", "ok") + "</div>", 10),
      fonte="Margem de 25% e serviço de R$ XX/mês (Breakeven); mídia. Resultado = margem − mídia − serviço. Abril: ponto cortado.")

# taxa de qualificação (planilha de leads)
UNI = [m["uni"] for m in MS]; QH = [m["qual_head"] for m in MS]
RH = [QH[i] / UNI[i] for i in range(11)]
def colunas_n(a, b, labs, mx=150, h=250, ca="#cfc9c9", cb="#c8102e", parcial=(2,)):
    cols = ""
    for i in range(len(labs)):
        op = ".45" if i in parcial else "1"
        cols += ('<div style="flex:1 1 0;min-width:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:%dpx"><div style="display:flex;gap:4px;align-items:flex-end;width:92%%">'
                 '<div style="flex:1;text-align:center;opacity:%s"><div style="font:700 12px IBM Plex Mono,monospace;margin-bottom:3px">%d</div><div style="height:%.1fpx;background:%s;border-radius:5px 5px 0 0"></div></div>'
                 '<div style="flex:1;text-align:center;opacity:%s"><div style="font:700 12px IBM Plex Mono,monospace;margin-bottom:3px">%d</div><div style="height:%.1fpx;background:%s;border-radius:5px 5px 0 0"></div></div>'
                 '</div></div>' % (h + 30, op, a[i], a[i] / mx * h, ca, op, b[i], max(b[i] / mx * h, 3), cb))
    return '<div style="display:flex;gap:6px;align-items:flex-end;padding-left:196px;border-bottom:2px solid rgba(20,20,20,.15)">%s</div>' % cols
MEDIA_Q = sum(QH) / sum(UNI)
MED_AC = [sum(RH[:i + 1]) / (i + 1) for i in range(11)]
VAR_MED = ["—"] + [("%+.1f" % ((MED_AC[i] - MED_AC[i - 1]) * 100)).replace(".", ",") + " p.p." for i in range(1, 11)]
mj = sum(QH[4:7]) / sum(UNI[4:7]); an = sum(QH[7:11]) / sum(UNI[7:11])
slide("Taxa de qualificação mês a mês",
      head("01 · Indicadores Gerais · qualificação dos leads", "A qualificação caiu de %s em mai–jul para %s em ago–nov: os leads diminuíram e os qualificados caíram mais rápido" % (pct(mj), pct(an)), 38)
      + fill('<div style="display:flex;gap:22px;font:700 11px IBM Plex Mono,monospace;letter-spacing:.05em;color:var(--ink-soft);text-transform:uppercase"><span><b style="color:#c8102e">━</b> taxa do mês</span><span><b style="color:#141414">╍</b> média do ano até o mês</span></div>'
             + linha_graf(RH, .6, "#c8102e", None, "", 230, fmt=lambda v: pct(v, 1), serie2=MED_AC)
             + linhas(NOME_MES, [("Leads", [str(v) for v in UNI], False), ("Qualificados", [str(v) for v in QH], False),
                                 ("Taxa de qualificação", [pct(v, 1) for v in RH], True),
                                 ("Média do ano até o mês", [pct(v, 1) for v in MED_AC], True),
                                 ("Variação da média no mês", VAR_MED, True, None)])
             , 10),
      fonte="Cliques únicos e leads qualificados por mês. *Março: aba parcial, 15 leads.")

# funil por período (Growth Pack)
GL = [m["leads_gp"] for m in MS]; GM = [m["mql_gp"] for m in MS]; GS = [m["sql_gp"] for m in MS]
per = [("Março", 2, 3), ("Abr–Jun", 3, 6), ("Jul–Set", 6, 9), ("Out–Nov", 9, 11)]
P = []
for n_, a, b in per:
    l_, m_, s_, c_ = sum(GL[a:b]), sum(GM[a:b]), sum(GS[a:b]), sum(NAQ[a:b]); inv_ = sum(INV[a:b])
    P.append((n_, l_, m_, s_, c_, inv_))
fcor = lambda v, lim: "#13633a" if v >= lim else "#e50914"
tot_l, tot_m, tot_s, tot_c = [sum(p[i] for p in P) for i in (1, 2, 3, 4)]
slide("Funil de março a novembro",
      head("01 · Indicadores Gerais · funil de vendas", "O gargalo foi a entrada do funil: Lead → MQL caiu de 50% para 19%, enquanto SQL → cliente novo subiu de 9% para 32%", 38)
      + row('<div style="flex:0 0 520px">' + funil_trapezios([("Leads", num(tot_l), "#7f1d1d"), ("MQL", num(tot_m), "#a3131c"), ("SQL", num(tot_s), "#c8102e"), ("Clientes novos", num(tot_c), "#13633a")],
                                                             [("Lead → MQL", pct(tot_m / tot_l, 1), "#5f5a5a"), ("MQL → SQL", pct(tot_s / tot_m, 1), "#5f5a5a"), ("SQL → cliente", pct(tot_c / tot_s, 1), "#13633a")], 500) + "</div>"
            + '<div style="flex:1">' + linhas([p[0] for p in P], [
                ("Leads", [num(p[1]) for p in P], False), ("MQL", [num(p[2]) for p in P], False), ("SQL", [num(p[3]) for p in P], False), ("Clientes novos", [str(p[4]) for p in P], False),
                ("Lead → MQL", [pct(p[2] / p[1], 1) for p in P], True), ("MQL → SQL", [pct(p[3] / p[2], 1) for p in P], True), ("SQL → cliente", [pct(p[4] / p[3], 1) for p in P], True),
                ("Custo por lead", ["R$ " + num(p[5] / p[1], 0) for p in P], False), ("Custo por cliente novo", ["R$ " + num(p[5] / p[4], 0) for p in P], False)]).replace("190px", "170px")
            + "</div>", 34, "center"),
      fonte="Jan e fev sem MQL e SQL lançados. Clientes novos = 1ª compra no mês.")

# ================================================================== 02 Campanhas
divisor(2, "Campanhas", "De onde vieram as vendas, qual canal e qual campanha entregam mais, e o que a qualificação diz sobre palavras e posicionamentos.",
        ["Vendas por canal", "Google Ads", "Meta Ads"], "foto-tanques.jpg", "center 60%", EY)

CANAIS = [("Google Ads", 12, 36300.00, "#13633a"), ("Meta Ads", 3, 54600.00, "#c8102e"), ("Google, sem UTM de campanha", 4, 4200.00, "#2f9a5c"), ("Instagram orgânico", 2, 2400.00, "#8f8a8a"), ("Sem rastreio", 19, 58200.00, "#5f5a5a")]
TV = sum(c[2] for c in CANAIS)
INVM, INVG = soma("invM"), soma("invG")
slide("Vendas por canal",
      head("01 · Campanhas · vendas por canal", "Só 53% das vendas têm origem identificada: o Google deu mais vendas, o Meta o maior faturamento, em três pedidos", 38)
      + row('<div style="flex:1">' + "".join(hbar(n_, f / 160000, 1, c, "%d vendas" % v, "R$ " + num(f / 1000, 1) + " mil", 250, 130) for n_, v, f, c in CANAIS) + "</div>"
            + '<div style="flex:0 0 440px;display:flex;flex-direction:column;gap:12px">'
            + card("Meta Ads · R$ %s investidos" % num(INVM), "R$ XX de 1ª compra para cada R$ XX", "Três pedidos: R$ XX (Cliente B) e R$ XX (Cliente C), que somam 98% do valor, e R$ XX. Resultado forte, mas concentrado.", "hi")
            + card("Google Ads · R$ %s investidos" % num(INVG), "R$ XX de 1ª compra para cada R$ XX", "16 vendas, contando as sem campanha na UTM, com ticket médio de R$ XX.", "ok")
            + card("Sem rastreio", "19 vendas · R$ XX", "47% das vendas e 37% do valor não têm UTM. Sem isso não dá para medir o ROI de cada canal.")
            + "</div>", 34, "center"),
      fonte="40 primeiras vendas de 2026 (R$ XX); canal pela UTM/URL. Investimento por canal: jan–nov.")

L_M = soma("ldM"); L_G = soma("ldG")
for f_ in ("google-campanhas.png", "meta-campanhas.png"):
    shutil.copy(os.path.join(HERE, "checkin-ano-2026", "prints", f_), os.path.join(A, f_))
def print_card(arq, legenda):
    return ('<div style="background:#fff;border:1px solid rgba(20,20,20,.12);border-radius:14px;padding:14px 16px;box-shadow:0 6px 18px rgba(20,20,20,.05)">'
            '<img src="assets/%s" style="display:block;width:100%%;border-radius:6px" alt=""><div style="font:600 11px IBM Plex Mono,monospace;letter-spacing:.05em;color:var(--ink-soft);text-transform:uppercase;margin-top:8px">%s</div></div>' % (arq, legenda))

# ---- Google
slide("Google: campanhas",
      head("02 · Campanhas · Google Ads", "No Google, o topo de funil faz 83% das conversões", 44)
      + fill(print_card("google-campanhas.png", "Google Ads · campanhas da conta")
             + grid(card("Topo de funil", "211 conversões · R$ XX", "83% das conversões e 82% do custo da conta (R$ XX de R$ XX).", "hi")
                    + card("Institucional", "24 conversões · R$ XX", "O custo por conversão mais baixo, com taxa de conversão de 11,85% e CTR de 21,86%.", "ok")
                    + card("Peróxido 50%", "0 conversão · R$ XX", "170 impressões e 9 cliques, sem nenhuma conversão.")
                    , 3, 14), 14),
      fonte="Print do Google Ads, campanhas da conta. Total da conta: 255 conversões, R$ XX por conversão, R$ XX de custo.")
slide("Google no ano",
      head("02 · Campanhas · Google Ads", "Google traz o volume: %s dos leads, a R$ %s cada" % (pct(L_G / (L_G + L_M)), num(INVG / L_G)), 44)
      + fill(grid(kpi("Investimento", "R$ " + num(INVG), "%s da verba, jan–nov" % pct(INVG / T_INV))
                  + kpi("Leads", num(L_G), "conversões do Google", "hi")
                  + kpi("Custo por lead", "R$ " + num(INVG / L_G), "média do ano", "ok"), 3, 14)
             + linhas(NOME_MES, [("Investimento", [num(m["invG"]) for m in MS], False), ("Leads", [str(int(m["ldG"])) for m in MS], False),
                                 ("Custo por lead", [num(m["invG"] / m["ldG"]) for m in MS], True)])
             + callout("O custo por lead do Google foi de R$ %s em agosto para R$ %s em novembro." % (num(MS[7]["invG"] / MS[7]["ldG"]), num(MS[10]["invG"] / MS[10]["ldG"]))), 14),
      fonte="Leads = conversões da plataforma (formulário e WhatsApp); por isso somam mais que os cliques únicos.")

# ---- Meta
slide("Meta: campanhas",
      head("02 · Campanhas · Meta Ads", "No Meta, o Institucional entrega metade dos leads", 44)
      + fill(print_card("meta-campanhas.png", "Gerenciador de Anúncios · 5 campanhas")
             + grid(card("Institucional", "79 leads · R$ XX", "52% dos 153 leads, com o custo por lead mais baixo entre as campanhas com volume.", "ok")
                    + card("Segmentos Técnicos", "27 leads · R$ XX", "Mesmo volume da Alta Rotatividade, com custo por lead 36% menor (R$ XX).")
                    + card("Criativos Ads | Produtos", "13 leads · R$ XX", "O custo por lead mais alto do conjunto, quase o dobro da média de R$ XX", "hi")
                    , 3, 14), 14),
      fonte="Print do Gerenciador de Anúncios do Meta. Total: 153 leads, R$ XX por lead. Quatro campanhas desativadas e uma com erro no pagamento.")
slide("Meta no ano",
      head("02 · Campanhas · Meta Ads", "Meta traz o lead mais barato: R$ %s contra R$ %s do Google" % (num(INVM / L_M), num(INVG / L_G)), 44)
      + fill(grid(kpi("Investimento", "R$ " + num(INVM), "%s da verba, jan–nov" % pct(INVM / T_INV))
                  + kpi("Leads", num(L_M), "conversões do Meta", "hi")
                  + kpi("Custo por lead", "R$ " + num(INVM / L_M), "média do ano", "ok"), 3, 14)
             + linhas(NOME_MES, [("Investimento", [num(m["invM"]) for m in MS], False), ("Leads", [str(int(m["ldM"])) for m in MS], False),
                                 ("Custo por lead", [num(m["invM"] / m["ldM"]) for m in MS], True)])
             + callout("Em setembro o Meta triplicou a verba (R$ %s em agosto, R$ %s em setembro) e voltou a R$ %s em novembro. Foi reestruturado em 30/11; é cedo para ler o efeito."
                       % (num(MS[7]["invM"]), num(MS[8]["invM"]), num(MS[10]["invM"]))), 14),
      fonte="Leads = conversões da plataforma (formulário e WhatsApp); por isso somam mais que os cliques únicos.")

# Parte 2 do check-in do ano: campanhas (campanhas, palavras, posicionamento) e embasamento do lead score (estado, e-mail, CNAE).
CL = DA["camp_lead"]
def cl(k): return CL.get(k, dict(n=0, q=0))
def qp(x): return x["q"] / x["n"] if x["n"] else 0
LINHA_CAMP = [("Google · Institucional", cl("Google|Institucional"), 5, 16100.00, True),
              ("Google · Topo de funil", cl("Google|Topo_de_funil"), 5, 6100.00, False),
              ("Google · Tratamento de água", cl("Google|tratamento de agua"), 1, 14000.00, False),
              ("Meta · Institucional (Alpha)", cl("Meta|Institucional"), 3, 54600.00, False),
              ("Meta · LP Alta Rotatividade", cl("Meta|Landing Page l Alta Rotatividade"), 0, 0, False),
              ("Instagram · link da bio", cl("Instagram (bio)|Link da bio"), 2, 2400.00, False)]
rows_ = []
for nome, x, v, f, ok in LINHA_CAMP:
    rows_.append([nome, '<span style="font:700 14px IBM Plex Mono,monospace;text-align:right">%d</span>' % x["n"], mini(qp(x), .6, "#c8102e" if qp(x) < .3 else "#13633a"),
                  '<span style="font:700 14px IBM Plex Mono,monospace;text-align:right">%d</span>' % v, '<span style="font:700 14px IBM Plex Mono,monospace;text-align:right">%s</span>' % ("R$ " + num(f / 1000, 1) + " mil" if f else "—")])
slide("Campanhas: leads e vendas",
      head("02 · Campanhas · qual vai melhor e qual vai pior", "Institucional é a campanha que mais qualifica (46%) e mais vende no Google; Topo de funil traz volume, mas qualifica só 25%", 36)
      + row('<div style="flex:1">' + tabela(["Campanha", "Leads", "Qualificam", "Vendas", "1ª compra"], rows_, "270px 80px 1fr 80px 130px", hi=(0,))
            + '<div style="font-size:13px;color:var(--ink-soft);margin-top:10px">Leads: só os que chegaram com UTM (41%% dos %s do ano). Vendas e valor: 40 primeiras vendas do ano.</div></div>' % num(DA["n_leads"])
            + '<div style="flex:0 0 420px;display:flex;flex-direction:column;gap:12px">'
            + card("Melhor", "Google Institucional", "46% de qualificação e 5 vendas: quem procura pelo nome da Cliente já conhece e compra.", "ok")
            + card("Maior pedido", "Meta Institucional (Alpha)", "Só 18% dos leads qualificam, mas 3 vendas somam R$ XX. Dois pedidos fazem quase tudo.")
            + card("Pior em qualificação", "Topo de funil, 165 leads", "Volume alto e 25% de qualificação; ainda assim rendeu 5 vendas e R$ XX.", "hi")
            + "</div>", 30, "center"),
      fonte="Leads: UTM dos leads (jan–nov), qualificação pelo critério único. Vendas: aba Venda. Meta: campos de UTM trocados, lidos pelo nome.")

TM = DA["term"]
def tm(k): return TM.get(k, dict(n=0, q=0))
TERMOS = [("nome da marca", "nome da marca", 5, 16100.00), ("industria quimica", "industria quimica", 2, 3600.00),
          ("distribuidora de produtos químicos", "distribuidora de produtos químicos", 0, 0), ("distribuidora química", "distribuidora química", 2, 1000.00),
          ("nome abreviado da marca", "nome abreviado da marca", 0, 0), ("empresa de produtos quimicos", "empresa de produtos quimicos", 0, 0)]
rt = []
for nome, k, v, f in TERMOS:
    x = tm(k)
    rt.append(["“%s”" % nome, '<span style="font:700 14px IBM Plex Mono,monospace">%d</span>' % x["n"], mini(qp(x), .6, "#c8102e" if qp(x) < .25 else "#13633a"),
               '<span style="font:700 14px IBM Plex Mono,monospace">%s</span>' % (v or "—"), '<span style="font:700 14px IBM Plex Mono,monospace">%s</span>' % ("R$ " + num(f / 1000, 1) + " mil" if f else "—")])
slide("Palavras-chave do Google",
      head("02 · Campanhas · palavras de busca", "A busca pelo nome da Cliente qualifica 48% e rendeu 5 vendas; os termos genéricos trazem volume, com 0% a 29% de qualificação", 38)
      + row('<div style="flex:1">' + tabela(["Termo de busca", "Leads", "Qualificam", "Vendas", "1ª compra"], rt, "330px 80px 1fr 80px 130px", hi=(0,))
            + '<div style="font-size:13px;color:var(--ink-soft);margin-top:10px">Leads do Google com termo na UTM (jan–nov). Vendas: termo identificado em 12 das 40 primeiras vendas.</div></div>'
            + '<div style="flex:0 0 420px;display:flex;flex-direction:column;gap:12px">'
            + card("Marca", "“nome da marca”", "Poucos leads (25), os mais qualificados e os que mais fecham. Proteger a verba dela.", "ok")
            + card("Confusão com a PG", "“nome abreviado da marca”: 19 leads, 0 vendas", "A marca abreviada atrai quem procura a uma empresa de nome parecido. Segue como ajuste pendente.", "hi")
            + card("Genéricos", "Volume com qualificação baixa", "“indústria química” (64 leads) e “distribuidora” (51 e 34) somam quase dois terços dos leads com termo, mas só 4 vendas.")
            + "</div>", 30, "center"),
      fonte="UTM de termo dos leads e aba Venda (Análise: termo de busca). Qualificação pelo critério único.")

PS = DA["pos"]; PB = DA["pub"]
POS = [(k.replace("_", " "), v["n"], v["q"]) for k, v in sorted(PS.items(), key=lambda a: -a[1]["n"]) if v["n"] >= 4]
PUB = [(k.replace("00- ", "").replace(" l NE - 30-60", ""), v["n"], v["q"]) for k, v in sorted(PB.items(), key=lambda a: -a[1]["n"]) if v["n"] >= 5]
def barrasq(items, mx=.6):
    return "".join(hbar(n_, q / n, mx, "#13633a" if q / n >= .3 else "#e06b2c", "%d leads" % n, pct(q / n), 220) for n_, n, q in items)
slide("Posicionamento e público do Meta",
      head("02 · Campanhas · posicionamento", "No Meta, Reels e Feed do Instagram qualificam mais (44% e 31%); Stories do Instagram e Reels do Facebook ficam em 14% a 17%", 38)
      + row('<div style="flex:1"><div style="font:700 12px IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.05em;margin-bottom:6px">POSICIONAMENTO · % QUE QUALIFICA</div>' + barrasq(POS)
            + '<div style="font:700 12px IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.05em;margin:16px 0 6px">PÚBLICO · % QUE QUALIFICA</div>' + barrasq(PUB) + "</div>"
            + '<div style="flex:0 0 400px;display:flex;flex-direction:column;gap:12px">'
            + card("Amostra pequena", "%d leads com posicionamento" % sum(p[1] for p in POS), "Só os leads do Meta que chegaram com a UTM completa. Leia como direção, não como regra.", "hi")
            + card("Público", "Visitantes do site 180 dias: 5 de 5", "Remarketing de quem já conhece a Cliente qualifica; interesses por “Empresas” fica em 14%.", "ok")
            + card("Sem venda por posicionamento", "A UTM das vendas só traz a campanha", "Das 3 vendas do Meta, nenhuma tem posicionamento ou público. Falta esse rastro para medir receita.")
            + "</div>", 30, "flex-start"),
      fonte="UTM do Meta nos leads (jan–nov). O Gerenciador de Anúncios não estava acessível; o posicionamento vem só da UTM.")

# ================================================================== 03 Embasamento do lead score
divisor(3, "Embasamento<br>do lead score", "Os dados que mostram onde a Cliente qualifica e onde ela vende: estado, e-mail e atividade (CNAE). Foi com eles que montamos a régua.",
        ["Estado", "E-mail da empresa", "Atividade (CNAE)"], "foto-escritorio.jpg", "70% center", EY)

FT = {k: v.get("fatorTicket", 1) for k, v in next(d for d in CFG["dimensoes"] if d["id"] == "uf")["niveis"].items()}
fcor = lambda f: "#13633a" if f >= 1.3 else "#8f8a8a" if f >= 1 else "#e06b2c" if f >= .5 else "#e50914"
UF = FU["uf"]; NU = sum(v["n"] for v in UF.values())
ORD = [("Estado-sede", "PE"), ("Rio Grande do Norte", "RN"), ("Paraíba", "PB"), ("Alagoas", "AL"), ("Sergipe", "SE"), ("Ceará", "CE"), ("Bahia", "BA"), ("Maranhão", "MA"), ("Piauí", "PI"), ("Pará", "PA"), ("Fora do Nordeste", "outros")]
ru = []
for nome, u in ORD:
    x = UF[u]; f = FT[u]
    ru.append([nome, mini(x["n"] / NU, .35, "#8f8a8a"), mini(x["q"] / x["n"], .65, "#c8102e"),
               '<span><b style="font:700 14px IBM Plex Mono,monospace">%d</b><small style="color:var(--ink-soft)"> · %s por 100</small></span>' % (x["cl"], num(100 * x["cl"] / x["n"], 1)),
               '<span style="font:700 13px IBM Plex Mono,monospace">%s</span>' % ("R$ " + num(x["fat"] / 1000, 1) + " mil" if x["fat"] else "—"),
               '<span style="font:700 15px IBM Plex Mono,monospace;color:#fff;background:%s;border-radius:8px;padding:4px 0;text-align:center">%s×</span>' % (fcor(f), ("%.2f" % f).rstrip("0").rstrip(".").replace(".", ","))])
slide("Estado: quem qualifica e quem compra",
      head("03 · Embasamento · estado", "Pará, Maranhão e Alagoas qualificam mais, mas é a Paraíba que mais vira cliente: 8 clientes em 57 leads. A Bahia qualifica 26% e fechou 1 em 108", 32)
      + row('<div style="flex:1">' + tabela(["Estado", "Fatia dos leads", "Qualificam", "Clientes novos", "1ª compra", "Fator"], ru, "170px 1fr 1fr 150px 100px 70px")
            + "</div>"
            + '<div style="flex:0 0 340px;display:flex;flex-direction:column;gap:12px">'
            + card("Sustenta o peso", "PE e PB", "Juntos têm 24 dos 40 clientes novos e as melhores taxas por lead. O 1,5× de PE e o 1,3× de PB estão alinhados.", "ok")
            + card("Pede revisão", "RN, CE, MA e fora do NE", "RN (1,4×) fechou 1 cliente em 53 leads. CE (0,5×) converte 5,1 por 100, quase como PE. MA (0,3×) fechou R$ XX em 3 clientes. Fora do NE (0,2×): R$ XX em 3, com um pedido de R$ XX.", "hi")
            + card("Bahia", "Qualifica, mas não vende", "26% de qualificação; frete e a PG ficam com a venda. O 0,2× segue, mas com 1 cliente a amostra é curta.")
            + "</div>", 24, "center"),
      fonte="Leads de abr–nov (951); UF da Receita ou DDD. Clientes novos: 40 primeiras compras de 2026, UF do cadastro. Amostra pequena. Fator: régua V2.")

EM = FU["email"]; TE = DA["ticket_email"]
def cel(t, s=""): return '<div style="padding:14px 16px;border-radius:14px;background:#fff;border:1px solid rgba(20,20,20,.12)"><div style="font:700 11px IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.05em;text-transform:uppercase">%s</div>%s</div>' % (t, s)
g_, c_ = EM["gratis"], EM["corporativo"]
def duo(a, b, fa, fb, sub=""):
    return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:8px">'
            '<div><div style="font:700 38px/1 IBM Plex Sans;letter-spacing:-.03em;color:#8f8a8a">%s</div><div style="font-size:13px;color:var(--ink-soft);margin-top:4px">Gmail, Hotmail…</div></div>'
            '<div><div style="font:700 38px/1 IBM Plex Sans;letter-spacing:-.03em;color:#13633a">%s</div><div style="font-size:13px;color:var(--ink-soft);margin-top:4px">E-mail da empresa</div></div></div>%s' % (fa, fb, sub))
slide("E-mail da empresa",
      head("03 · Embasamento · e-mail", "O e-mail da empresa não qualifica mais (21% contra 25%), mas a 1ª compra é maior: mediana de R$ XX contra R$ XX", 38)
      + fill(grid(cel("Leads", duo(0, 0, num(g_["n"]), num(c_["n"])))
                  + cel("Qualificam", duo(0, 0, pct(g_["q"] / g_["n"]), pct(c_["q"] / c_["n"])))
                  + cel("Clientes novos por 100 leads", duo(0, 0, num(100 * g_["cl"] / g_["n"], 1), num(100 * c_["cl"] / c_["n"], 1)))
                  + cel("1ª compra · mediana", duo(0, 0, "R$ " + num(TE["gratis"]["mediana"]), "R$ " + num(TE["corporativo"]["mediana"])))
                  + cel("1ª compra · média", duo(0, 0, "R$ " + num(TE["gratis"]["media"]), "R$ " + num(TE["corporativo"]["media"])))
                  + cel("Clientes novos", duo(0, 0, "%d" % TE["gratis"]["n"], "%d" % TE["corporativo"]["n"])), 3, 16)
             + callout("O time comercial já dizia: o e-mail da empresa indica empresa maior. Os dados confirmam o <b>valor</b> maior da 1ª compra (R$ XX de média, puxada pelos pedidos de R$ XX e R$ XX), mas não a chance de qualificar. Por isso o e-mail entra na régua no <b>ticket (1,3×)</b>, não na chance. Só 6 clientes novos usam e-mail da empresa: o fator é julgamento a validar."), 22),
      fonte="Leads de abr–nov (951). E-mail da empresa = domínio fora de Gmail, Hotmail, Outlook, Yahoo e similares. 1ª compra: 40 clientes novos de 2026.")

DESC = DA["cnae_desc"]
def d7(k, n=44):
    t = DESC.get(str(int(k))) or ""
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"
FX = FU["cnae"]; RC_ = FU["receita"]
FAIXAS = [("Faixa A", "faixa-a", "#13633a"), ("Faixa B", "faixa-b", "#2f9a5c"), ("Lista de 48 CNAEs", "lista", "#8f8a8a"), ("Fora das faixas", "fora", "#d9971a"), ("Faixa ruim", "ruim", "#e50914"), ("Sem CNAE (sem CNPJ ativo)", "sem-cnae", "#5f5a5a")]
rf = []
for nome, k, cor in FAIXAS:
    x = FX[k]
    rf.append([nome, '<span style="font:700 14px IBM Plex Mono,monospace">%d</span>' % x["n"], mini(x["q"] / x["n"], .7, cor),
               '<span style="font:700 14px IBM Plex Mono,monospace">%d · %s por 100</span>' % (x["cl"], num(100 * x["cl"] / x["n"], 1)),
               '<span style="font:700 13px IBM Plex Mono,monospace">%s</span>' % ("R$ " + num(x["fat"] / 1000, 1) + " mil" if x["fat"] else "—")])
sc, at = RC_["sem-cnpj"], RC_["ativa"]
slide("Atividade (CNAE) por faixa",
      head("03 · Embasamento · atividade", "Faixa A e B qualificam 62% e 39% e geram 26 dos 40 clientes; na faixa ruim, só 7% qualificam e nenhum cliente nasceu", 38)
      + row('<div style="flex:1">' + tabela(["Faixa de CNAE", "Leads", "Qualificam", "Clientes novos", "1ª compra"], rf, "230px 80px 1fr 190px 120px", hi=(0, 1))
            + '<div style="margin-top:14px">' + callout("<b>Faixa A</b> (3 CNAEs): quem revende ou presta serviço com produto de limpeza, como o varejo de saneantes (4789-0/05) e as empresas de limpeza (8121-4/00 e 8129-0/00). "
                       "<b>Faixa B</b> (25 CNAEs e mais 4 divisões): quem fabrica ou distribui produto químico e de limpeza, como a fabricação de sabões, detergentes e produtos de limpeza (2061-4/00, 2062-2/00) e o atacado de limpeza e de produtos químicos (4649-4/08, 4684-2/99), além da indústria de alimentos.") + "</div>"
            + "</div>"
            + '<div style="flex:0 0 380px;display:flex;flex-direction:column;gap:12px">'
            + card("CNPJ ativo", "%s contra %s" % (pct(at["q"] / at["n"]), pct(sc["q"] / sc["n"])), "Qualificam %d%% dos leads com CNPJ ativo e %d%% dos sem CNPJ: %s vezes mais. Sem CNPJ, nenhum cliente novo." % (round(100 * at["q"] / at["n"]), round(100 * sc["q"] / sc["n"]), num((at["q"] / at["n"]) / (sc["q"] / sc["n"]), 1)), "ok")
            + card("Faixa B vende mais", "R$ XX de 1ª compra", "19 clientes, 11 por 100 leads, incluindo os pedidos de R$ XX (4684) e R$ XX.")
            + card("Fora das faixas", "7 clientes, R$ XX", "23% de qualificação, mas ainda fecha: vale acompanhar antes de endurecer a régua.", "hi")
            + "</div>", 30, "center"),
      fonte="Leads de abr–nov (951) pela atividade principal na Receita, listas da régua V2. Clientes novos: 40 primeiras compras de 2026.")

rows_q = sorted([(k, v) for k, v in C7.items() if v["n"] >= 8], key=lambda a: -a[1]["q"] / a[1]["n"])
top_q = rows_q[:6]; bot_q = rows_q[-3:]
def cq(k, v, mx=.8):
    return hbar("%s<small style='display:block;font-size:12px;color:var(--ink-soft)'>%s · %d leads</small>" % (k[:4] + "-" + k[4] + "/" + k[5:], d7(k), v["n"]), v["q"] / v["n"], mx, "#13633a" if v["q"] / v["n"] >= .35 else "#e50914", "", None, 330)
top_c = sorted([(k, v) for k, v in C7.items() if v["cl"] >= 1], key=lambda a: -a[1]["fat"])[:7]
rc_rows = [[("%s-%s/%s" % (k[:4], k[4], k[5:])) + '<small style="display:block;font-size:12px;color:var(--ink-soft)">%s</small>' % d7(k, 50), '<span style="font:700 14px IBM Plex Mono,monospace">%d</span>' % v["cl"], '<span style="font:700 14px IBM Plex Mono,monospace">R$ %s mil</span>' % num(v["fat"] / 1000, 1)] for k, v in top_c]
rc_rows = [[r[0].replace("<small", "<br><small") if False else r[0], r[1], r[2]] for r in rc_rows]
slide("CNAE código a código",
      head("03 · Embasamento · atividade", "Varejo de saneantes (4789) e fabricação de limpeza (2062) reúnem os clientes; os maiores pedidos vieram de atacadistas (4649 e 4684)", 36)
      + row('<div style="flex:1"><div style="font:700 12px IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.05em;margin-bottom:6px">QUEM MAIS QUALIFICA (8 LEADS OU MAIS)</div>' + "".join(cq(k, v) for k, v in top_q)
            + '<div style="font:700 12px IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.05em;margin:12px 0 6px">QUEM MENOS QUALIFICA</div>' + "".join(cq(k, v) for k, v in bot_q) + "</div>"
            + '<div style="flex:0 0 560px"><div style="font:700 12px IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.05em;margin-bottom:6px">ONDE NASCERAM OS CLIENTES (1ª COMPRA)</div>'
            + '<div style="display:grid;grid-template-columns:1fr 70px 130px;gap:2px 12px;font:700 11px IBM Plex Mono,monospace;color:var(--ink-soft);text-transform:uppercase;padding-bottom:5px;border-bottom:1px solid rgba(20,20,20,.15)"><span>CNAE</span><span>Clientes</span><span>1ª compra</span></div>'
            + "".join('<div style="display:grid;grid-template-columns:1fr 70px 130px;gap:12px;padding:6px 0;border-bottom:1px solid rgba(20,20,20,.06);align-items:center"><span style="font-size:14px">%s</span>%s%s</div>' % tuple(r) for r in rc_rows)
            + "</div>", 36, "flex-start"),
      fonte="Leads de abr–nov com CNPJ ativo e 40 clientes novos de 2026, CNAE principal na Receita. Códigos com poucos leads variam muito.")


# ================================================================== 04 Plano de ação: lead score
# ------------------------------------------------------------------ números da régua (mesmo motor do n8n)
EX = [("🧴", "Revenda de saneantes", "CNAE 4789-0/05 · microempresa · Gmail · PE", ("ativa", "faixa-a", "micro", "gratis", "PE")),
      ("🧽", "Empresa de limpeza", "CNAE 8121-4/00 · porte maior · e-mail da empresa · BA", ("ativa", "faixa-a", "maior", "corporativo", "BA")),
      ("🏭", "Fábrica de produtos de limpeza", "CNAE 2062-2/00 · porte maior · e-mail da empresa · PB", ("ativa", "faixa-b", "maior", "corporativo", "PB")),
      ("🥫", "Indústria de alimentos", "Divisão 10 · microempresa · Gmail · AL", ("ativa", "faixa-b", "micro", "gratis", "AL")),
      ("🧱", "Loja de material de construção", "CNAE 4744-0/05 · microempresa · Gmail · PE", ("ativa", "ruim", "micro", "gratis", "PE")),
      ("👤", "Sem CNPJ no formulário", "Pessoa física ou CNPJ inválido", ("sem-cnpj", "sem-cnae", "sem-porte", "gratis", "sem-uf"))]
PASSOS = [("Referência", "CNPJ ativo · CNAE fora das faixas · porte maior", ("ativa", "fora", "maior", "gratis", "sem-uf")),
          ("CNAE da lista atual", "uma das 50 atividades", ("ativa", "lista", "maior", "gratis", "sem-uf")),
          ("CNAE faixa B", "indústria química, saneantes, alimentos", ("ativa", "faixa-b", "maior", "gratis", "sem-uf")),
          ("CNAE faixa A", "limpeza e varejo de saneantes", ("ativa", "faixa-a", "maior", "gratis", "sem-uf")),
          ("+ microempresa", "faixa A e micro", ("ativa", "faixa-a", "micro", "gratis", "sem-uf")),
          ("+ e-mail da empresa", "fator 1,3× no ticket", ("ativa", "faixa-a", "micro", "corporativo", "sem-uf")),
          ("+ Estado-sede", "fator 1,5× no ticket", ("ativa", "faixa-a", "micro", "corporativo", "PE"))]
js = """
import {scoreProfile,resolveLadder,tierFor} from %s;
const c=%s, ex=%s, ps=%s, cuts=resolveLadder(c);
const sc=(p)=>{const r=scoreProfile({receita:p[0],cnae:p[1],porte:p[2],email:p[3],uf:p[4]},c);return {chance:r.chance,valor:r.value,tier:tierFor(r.value,cuts)}};
console.log(JSON.stringify({ex:ex.map(e=>sc(e[3])),ps:ps.map(p=>sc(p[2]))}));
""" % (json.dumps(MOTOR), json.dumps(CFG), json.dumps(EX), json.dumps(PASSOS))
R = json.loads(subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True).stdout)
def pct(x, d=0): return (("%." + str(d) + "f") % (x * 100)).replace(".", ",") + "%"
BLOCOS = ["Indicadores Gerais", "Campanhas", "Embasamento do lead score", "Plano de ação", "Projeção 2027"]
def menu_capa(ativo, titulo, subs):
    """Capa de bloco igual à do check-in de quarter: menu escuro com o bloco ativo em vermelho e os tópicos dentro dele."""
    rows = ""
    for i, b in enumerate(BLOCOS, 1):
        on = " active" if i == ativo else ""
        sb = "".join("<div>%s</div>" % t for t in subs) if i == ativo else ""
        rows += ('<div class="menu-row"><div class="menu-num%s">%02d</div><div class="menu-card%s"><h3>%s</h3>%s</div></div>'
                 % (on, i, on, b, '<div class="subs">%s</div>' % sb if sb else ""))
    SL.append('<section class="slide dark" data-title="%s"><div class="topline"></div><div style="display:flex;height:100%%;align-items:flex-end;justify-content:space-between;gap:60px;padding-bottom:60px">'
              '<div style="flex:0 0 auto"><span class="menu-hero-eyebrow">Check-in 2026 · Cliente Exemplo</span><h1 class="menu-hero-title">%s</h1></div>'
              '<div style="flex:0 0 660px;display:flex;flex-direction:column;gap:13px">%s</div></div></section>' % (titulo, titulo, rows))

CUT = CFG["escada"]["cortes"]
menu_capa(4, "Plano de ação", ["Lead score", "Régua e simulador", "Google, Meta e próximos passos"])
slide("Plano de ação: lead score",
      head("04 · Plano de ação · lead score", "Lead score: a mídia passa a buscar o lead que vale mais, para a qualificação voltar ao patamar de 30%", 38)
      + fill(grid(card("Por que", '<span style="font-size:44px;letter-spacing:-.03em">42% → 18%</span>', "Qualificação de mai–jul para ago–nov. Lead → MQL: 50% em março, 19% em out–nov. O Google e o Meta contam todo lead igual e trazem volume.", "hi")
                  + card("O que fazemos", "Cada lead ganha um valor", "CNPJ, CNAE, porte, estado e e-mail viram uma chance de qualificar e um valor. Quanto vale mais, mais forte o sinal que vai para o Google e o Meta.")
                  + card("O que já está pronto", "Régua V2 no ar", "Calibrada em 905 leads e nos dados da o time comercial; resultado gravado na base de leads desde 03/12.", "ok"), 3, 16)
             + grid(card("Indicador de sucesso", "S e A qualificam 40% ou mais", "E a qualificação geral volta a 30% (proposta).") + card("Responsável", "João Pedro (Colli&Co) e o time comercial (Cliente)", "Régua e conversões; conferência dos tiers.")
                    + card("Quando", "Dezembro a janeiro", "Validar em dezembro; Lead MQL vira meta principal em janeiro (proposta)."), 3, 16)
             + callout("O que sustenta a escolha vem dos próprios dados do ano: onde a Cliente qualifica e onde ela vende (estado, e-mail e CNAE, slides anteriores). Os pesos de estado e e-mail são julgamento a validar; o deck mostra onde os números ainda não os sustentam."), 22),
      fonte="Metas de indicador, responsável e prazo são proposta, a confirmar no check-in.")
slide("Hoje x com o score",
      head("04 · Plano de ação · a lógica", "Hoje o Google e o Meta contam todo lead igual. Com o score, cada lead chega com o quanto vale")
      + fill(trilha("Hoje", "#5f5a5a", "alert", chev([("page", "Formulário", "site e WhatsApp"), ("database", "Base de leads", "um lead por linha"), ("users", "SDR", "confere um por um"), ("alert", "Google e Meta", "“chegou um lead”")],
                                                    ["#8f8a8a", "#7d7878", "#5f5a5a", "#141414"]),
                    ["5 formulários do site", "1.083 leads de janeiro a novembro", "Qualificação de 42% para 18% em 4 meses", "<b>A mídia otimiza para volume</b>, não para quem compra"])
             + trilha("Com o score", "var(--v4-red)", "check", chev([("page", "Formulário", "o mesmo de hoje"), ("search", "Receita", "CNPJ, CNAE e porte"), ("bolt", "Régua", "chance e valor"),
                                                                    ("filter", "Tier", "S · A · B · C"), ("trend", "Google e Meta", "conversão com valor")],
                                                                   ["#7f1d1d", "#a3131c", "#c8102e", "#2f9a5c", "#13633a"]),
                       ["Nada muda para o lead", "Consulta automática pelo CNPJ", "Chance de qualificar × ticket", "Prioridade para a SDR", "<b>O algoritmo aprende quem vale mais</b>"])
             + callout("Em agosto o volume de leads bateu a projeção, mas a qualificação caiu para <b>14%</b>: a mídia achava gente barata, não gente que compra. O score devolve ao Google e ao Meta o que a SDR vê."), 30))

steps = [("page", "Formulário", "5 formulários do site", "#7f1d1d"), ("database", "Base de leads", "linha e BotConversa", "#a3131c"),
         ("search", "Receita", "situação, porte e CNAE", "#c8102e"), ("bolt", "Régua", "chance × ticket = valor", "#e0301e"),
         ("filter", "Tier", "S, A, B ou C", "#e8562a"), ("swap", "Sem duplicar", "mesmo lead em 30 dias", "#2f9a5c"),
         ("search", "Google Ads", "conversão off-line", "#1e8a4c"), ("trend", "Meta", "API de conversões", "#13633a")]
fl = '<div class="chev">' + "".join('<div style="background:%s;min-height:150px">%s<small style="opacity:.7">%02d</small><b style="font-size:18px;margin-top:4px">%s</b><small>%s</small></div>'
                                    % (c, icon(i), k + 1, t, d) for k, (i, t, d, c) in enumerate(steps)) + "</div>"
slide("O caminho do lead",
      head("04 · Plano de ação · a lógica", "Oito passos do formulário ao Google e ao Meta, todos automáticos e em segundos")
      + fill(fl
             + '<div style="display:grid;grid-template-columns:2fr 4fr 2fr;gap:14px;margin-top:-4px">'
               '<div style="border-top:3px solid #8f8a8a;padding-top:8px;font:700 12px IBM Plex Mono,monospace;color:#666;text-align:center">COMO JÁ ERA</div>'
               '<div style="border-top:3px solid var(--v4-red);padding-top:8px;font:700 12px IBM Plex Mono,monospace;color:var(--v4-red);text-align:center">NOVO · LEAD SCORE</div>'
               '<div style="border-top:3px solid #13633a;padding-top:8px;font:700 12px IBM Plex Mono,monospace;color:#13633a;text-align:center">NOVO · SINAL PARA A MÍDIA</div></div>'
             + grid(card("", "Consulta, régua e envio para Google e Meta", tag("No ar") + "<br>Desde 30/11; régua V2 desde 03/12, com o resultado gravado na base de leads.", "ok")
                    + card("", "Valor de cada lead", tag("Hipótese", "pa") + "<br>Ticket de R$ XX até termos o ticket médio real do primeiro pedido.")
                    + card("", "Lead MQL como meta principal", tag("Em dezembro", "no") + "<br>Fica como conversão secundária até conferirmos os primeiros leads reais.", "hi"), 3), 26),
      fonte="Fluxo: formulários do site → base de leads e BotConversa (sem mudança) → n8n (consulta na Receita, régua, deduplicação) → Google Data Manager e Meta CAPI.")


ps = R["ps"]
TB = CFG["estimador"]["taxaBase"]
slide("Como o valor nasce",
      head("04 · Plano de ação · régua", "Valor do lead = chance de qualificar × ticket. O CNAE é o que mais empurra a conta para cima")
      + row('<div style="flex:1">' + escada_valor([(n, "%s · chance %s" % (l, pct(p["chance"])), p["valor"], p["tier"]) for (n, l, _), p in zip(PASSOS, ps)]) + "</div>"
            + '<div style="flex:0 0 380px;display:flex;flex-direction:column;gap:12px">'
            + card("A conta", "%s × R$ XX = %s" % (pct(TB, 1), brl(TB * 1000)), "É o <b>perfil de referência</b>: CNPJ ativo, CNAE fora das faixas, porte maior.")
            + card("O exemplo ao lado", "Mesmo CNPJ, atividade e porte melhores", "Revenda de saneantes e microempresa: o valor sai de %s para %s. Com e-mail da empresa e em Estado-sede, chega a <b>%s</b>, tier %s." % (brl(ps[0]["valor"]), brl(ps[4]["valor"]), brl(ps[-1]["valor"]), ps[-1]["tier"]), "hi")
            + card("Ticket em hipótese", "R$ XX por primeiro pedido", "Com o ticket médio real, trocamos o valor e os cortes; a ordem dos leads não muda.")
            + "</div>", 34, "flex-end"),
      fonte="Régua cliente-industria-quimica V2, o mesmo motor do n8n. Estado e e-mail multiplicam o ticket.")

EMO = {"receita": "🏢", "cnae": "🧪", "porte": "📏", "uf": "📍", "email": "✉️"}
ROT = {"ativa": "Ativa (referência)", "inativa": "Inativa ou baixada", "sem-cnpj": "Sem CNPJ", "faixa-a": "Faixa A", "faixa-b": "Faixa B", "lista": "Lista atual (50)",
       "fora": "Fora das faixas (ref.)", "ruim": "Faixa ruim", "sem-cnae": "Sem CNAE", "micro": "Microempresa", "maior": "Maior (referência)", "sem-porte": "Sem porte",
       "corporativo": "E-mail da empresa", "gratis": "Gmail, Hotmail… (ref.)", "SE": "SE (referência)", "outros": "Fora do Nordeste", "sem-uf": "Sem estado"}
grupos = {d["id"]: (EMO[d["id"]], d["rotulo"], [(ROT.get(k, k), n.get("razaoDeChances", 1), n.get("fatorTicket", 1)) for k, n in d["niveis"].items()]) for d in CFG["dimensoes"]}
import math
def coluna_valor(gs):
    # Uma coluna de barras divergentes pelo efeito no valor (chance × ticket); os números mostram de onde vem o efeito
    out = ""
    for em, nome, linhas in gs:
        h = '<div class="vs-dimh"><span>%s</span>%s</div>' % (em, nome)
        for lab, oc, tk in linhas:
            ef = oc * tk
            s = min(50, abs(math.log(ef)) / math.log(3.4) * 50)
            left, w = (50, s) if ef >= 1 else (50 - s, s)
            cor = "#2f9a5c" if ef > 1 else ("#e50914" if ef < 1 else "#bbb")
            fx = lambda v: ("%.1f" % v).replace(".", ",") + "×"
            h += ('<div class="vs-w" style="margin:1px 0"><div class="l">%s</div><div class="t"><i style="left:%.1f%%;width:%.1f%%;background:%s"></i></div><div class="v"%s>%s</div><div class="v m"%s>%s</div></div>'
                  % (lab, left, max(w, .8), cor, "" if oc != 1 else ' style="color:#bbb"', fx(oc), "" if tk != 1 else ' style="color:#bbb"', fx(tk)))
        out += h
    return "<div>" + out + "</div>"
slide("Pesos por dado",
      head("04 · Plano de ação · régua", "CNAE e estado são os dados que mais mexem no valor; e-mail da empresa soma 1,3× no ticket", 38)
      + '<div style="display:flex;justify-content:flex-end;gap:20px;margin-top:6px;font:700 11px/1 IBM Plex Mono,monospace;color:var(--ink-soft);letter-spacing:.05em;text-transform:uppercase"><span style="color:#2f9a5c">■ aumenta o valor</span><span style="color:#e50914">■ diminui</span><span>Chance · Ticket</span></div>'
      + '<div class="vs-grid c2" style="gap:0 50px">' + coluna_valor([grupos["cnae"], grupos["receita"], grupos["porte"]])
      + coluna_valor([grupos["uf"], grupos["email"]]) + "</div>",
      fonte="Barra = efeito no valor (chance × ticket). Chance calibrada em 891 leads; estado e e-mail movem o ticket (pesos da o time comercial, conferidos em 905 leads).")

slide("O que muda na V2",
      head("04 · Plano de ação · régua", "Da V1 para a V2: estado e e-mail passam a pesar no valor, entram CNAEs novos e os cortes se ajustam")
      + fill(grid(card("Estado", "Novo · move o ticket", "PE 1,5× · RN 1,4× · PB e AL 1,3× · SE 1,0× · CE 0,5× · MA, PI e PA 0,3× · BA e fora do Nordeste 0,2×.", "ok")
                  + card("E-mail", "Antes neutro · agora 1,3× no ticket", "E-mail da empresa multiplica o valor; Gmail e similares ficam em 1,0×. A chance de qualificar continua igual.")
                  + card("CNAE", "12 códigos novos na faixa B", "1931, 1340, 2341, 2342, 1071, 1052, 3600, 3701, 0321, 0322, 4399-1/05 e 2229-3/99. Transporte como atividade secundária deixa de contar.")
                  + card("Cortes", "S R$ %d · A R$ %d · B R$ %d" % (CUT["S"], CUT["A"], CUT["B"]), "Eram 600, 400 e 250. Recalibrados no histórico para que S e A sigam perto de um quarto dos leads.", "hi"), 2, 16)
             + callout("Na simulação com os 905 leads de abril a novembro, S e A continuam sendo 23% dos leads (eram 25%), mas agora <b>100% deles estão em estados que a Cliente atende</b>, contra 45% na V1. É esse o lead que o Google e o Meta passam a buscar."), 24),
      fonte="V1 em produção de 30/11 a 03/12/2026; V2 no n8n desde 03/12/2026, com os dados que a Cliente enviou em 01/12/2026.")

SIMV = {"S": (.114, .524, 1.0), "A": (.117, .387, 1.0), "B": (.057, .519, .519), "C": (.712, .165, .343)}  # fatia, qualificação, atendível (simulação V2, 905 leads)
pyr = piramide([("S", "R$ %d ou mais" % CUT["S"], "%s dos leads · %s qualificaram" % (pct(SIMV["S"][0]), pct(SIMV["S"][1])), "LEAD MQL"),
                ("A", "R$ %d a %d" % (CUT["A"], CUT["S"] - 1), "%s dos leads · %s qualificaram" % (pct(SIMV["A"][0]), pct(SIMV["A"][1])), "LEAD MQL"),
                ("B", "R$ %d a %d" % (CUT["B"], CUT["A"] - 1), "%s dos leads · %s qualificaram" % (pct(SIMV["B"][0]), pct(SIMV["B"][1])), "LEAD CNPJ"),
                ("C", "abaixo de R$ %d" % CUT["B"], "%s dos leads · %s qualificaram" % (pct(SIMV["C"][0]), pct(SIMV["C"][1])), "LEAD")])
slide("Tiers",
      head("04 · Plano de ação · tiers", "A escada tem quatro degraus: quanto mais alto o valor, mais cedo a SDR chama e mais a mídia aprende")
      + row('<div style="flex:1">' + pyr + "</div>"
            + '<div style="flex:0 0 380px;display:flex;flex-direction:column;gap:12px">'
            + card("S e A", "Todos em estados atendidos", "Qualificam 3 vezes mais que C e estão todos em PE, RN, PB, AL ou SE. Na V1, só 45% estavam.", "ok")
            + card("C ficou maior", "71% dos leads", "Leva sem CNPJ, atividade ruim e os estados em que a venda não sai pela Cliente: Bahia, Ceará, MA, PI e fora do Nordeste.")
            + card("Quem fica em C", "Continua sendo atendido", "Só deixa de ensinar o algoritmo a trazer mais do mesmo. A divisão real será medida com os leads de dezembro.", "hi")
            + "</div>", 34),
      fonte="Simulação da régua V2 nos 905 leads de abr–nov/2026 (desfecho = QUALIFICADO pela SDR). Atendidos = PE, RN, PB, AL e SE.")

ex = R["ex"]; mxv = max(r["valor"] for r in ex)
COR = {"S": "#13633a", "A": "#2f9a5c", "B": "#d9971a", "C": "#e06b2c"}
slide("Exemplos",
      head("04 · Plano de ação · exemplos", "Seis leads, seis valores: a revenda de saneantes em Estado-sede vale %d vezes o lead sem CNPJ" % round(R["ex"][0]["valor"] / R["ex"][5]["valor"]))
      + fill(grid("".join(persona(e, n, d, brl(r["valor"]), "chance de qualificar %s" % pct(r["chance"]), r["tier"], r["valor"] / mxv * 100, COR[r["tier"]])
                          for (e, n, d, _), r in zip(EX, ex)), 3, 16)
             + callout("O valor vai junto com a conversão: o Google e o Meta passam a buscar mais leads parecidos com a revenda de saneantes e menos parecidos com a loja de material de construção. Em estados com frete difícil, como a Bahia, o mesmo perfil de limpeza vale menos."), 22),
      fonte="Perfis ilustrativos, valores calculados pelo motor da régua V2 (ticket em hipótese de R$ XX).")

import lead_score_simulador_v02 as SIM
slide("Simulador de lead",
      head("04 · Plano de ação · simulador", "Teste qualquer lead e veja o valor, o tier e o que vai para o Google e o Meta", 36)
      + SIM.CSS + SIM.slide_html(CFG)
      + '<div style="font-size:13px;color:var(--ink-soft);margin-top:10px">Mesma conta do n8n: consulta ao vivo na Receita, mesmas listas de CNAE e pesos da régua V2. O simulador não envia nada para o Google nem para o Meta.</div>')


gcards = (card("S e A", "Cliente - Lead MQL", "Com o valor do lead. Secundária até a validação de dezembro.", "ok")
          + card("B", "Cliente - Lead CNPJ", "CNPJ ativo, mas atividade ou porte menos prováveis.")
          + card("C", "Cliente - Lead", "Todo o resto, para não perder o histórico de volume."))
mcards = (card("Todo lead", "LeadServidor", "Enviado pelo servidor, sem duplicar o “Lead” do pixel do site.")
          + card("S e A", "LeadMQL", "Com o valor do lead, para públicos e otimização por valor.", "ok")
          + card("B", "LeadCNPJ", "Para comparar campanhas pelo volume de empresas reais."))
slide("Google e Meta",
      head("04 · Plano de ação · conversões", "O Google e o Meta passam a saber quanto cada lead vale, não só que chegou um lead")
      + fill(duas_trilhas(("🔎", "Google Ads", [("Formulário", "#7f1d1d"), ("Régua", "#c8102e"), ("Conversão off-line", "#2f9a5c"), ("Lance por valor", "#13633a")], '<div style="display:flex;flex-direction:column;gap:10px">%s</div>' % gcards, "m"),
                          ("📱", "Meta Ads", [("Formulário", "#7f1d1d"), ("Régua", "#c8102e"), ("API de conversões", "#2f9a5c"), ("Público por valor", "#13633a")], '<div style="display:flex;flex-direction:column;gap:10px">%s</div>' % mcards, "g")), 18),
      fonte="Google: conversões off-line via Data Manager, com o gclid do formulário. Meta: API de conversões (pixel do site), com e-mail e telefone criptografados.")

slide("Linha do tempo",
      head("04 · Plano de ação · próximos passos", "Conferir os primeiros leads em dezembro e só então trocar a meta do Google para Lead MQL")
      + fill(linha_do_tempo([("on", "30/11", "No ar (V1)", "Consulta, régua e envio para Google e Meta ligados"),
                             ("on", "03/12", "No ar (V2)", "Estado, e-mail da empresa e CNAEs novos; nota e valor na base de leads"),
                             ("", "04/12", "Check-in", "Apresentar a V2 e combinar o ticket médio"),
                             ("", "dezembro", "Ticket médio real", "Troca o R$ XX e ajusta os cortes dos tiers"),
                             ("g", "fim de dezembro", "Validar com a SDR", "S e A precisam qualificar 40% ou mais"),
                             ("g", "janeiro", "Lead MQL principal", "Google otimiza por MQL; conversões antigas viram secundárias"),
                             ("g", "a cada 30 dias", "Recalibrar", "Ou a cada 100 leads classificados, e com dado de venda")])
             + grid(card("Do time da Cliente", "Ticket médio e filtro de porte", "O ticket médio do primeiro pedido troca o R$ XX e os cortes. O filtro de porte no Kap ajuda a pesar o tamanho da empresa.", "hi")
                    + card("No Google", "Pausar a palavra [nome abreviado da marca]", "Atrai quem procura a uma empresa de nome parecido: R$ XX sem MQL em agosto.")
                    + card("No site", "Formulário Contate-nos envia duas vezes", "Ajustar no Elementor para não perder nem duplicar lead."), 3), 22))



# ================================================================== 05 Projeção 2027
menu_capa(5, "Projeção 2027", ["Break-even 2027", "Qualificação por semestre", "Aquisição 2026 e 2027", "Plano de mídia", "Resultado por verba", "Novos canais"])
M27 = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
LEADS27 = round(sum(UNI[i] for i in range(11) if i != 2) / 10)                 # março de 2026 é aba parcial
GANHO = [min(12.0, 1.5 * (i + 1)) for i in range(12)]                          # ganho do lead score em p.p., chega a 12 em agosto
# Curva de lead → MQL de 2027 (leitura do usuário): janeiro em 24%, pico de 40% em junho, queda em julho (30%) e depois quase estável
V2Q = [.24, .28, .35, .36, .37, .40, .30, .29, .28, .28, .27, .27]
BASE = [max(.05, V2Q[i] - GANHO[i] / 100) for i in range(12)]                  # sem o lead score
MQL_SQL = tot_s / tot_m                                                         # funil de março a novembro
CONV = sum(NAQ) / sum(QH)                                                       # clientes novos por qualificado no ano
TICKET = (T_AQ - PEDIDO_GRANDE) / (sum(NAQ) - 1)                                          # 1ª compra média sem o pedido da Cliente A
RECOMPRA = 1700.00                                                               # R$ por recompra de cliente novo (equivale a R$ XX por mês)
FREQ = 3                                                                        # recompra a cada 3 meses: 3, 6 e 9 meses depois da 1ª compra
def recompra(cl):
    return [RECOMPRA * sum(cl[j] for j in (i - FREQ, i - 2 * FREQ, i - 3 * FREQ) if j >= 0) for i in range(12)]
MIDIA27 = T_INV / 11; SERV = 1800.00; MARG = .25
RC_BASE = RC[:] + [sum(RC) / 11]                                                # recorrência de 2026 mês a mês, dezembro = média

def cenario(q):
    mql = [LEADS27 * x for x in q]; cl = [m * CONV for m in mql]
    aq = [c * TICKET for c in cl]
    rn = recompra(cl)
    rc = [RC_BASE[i] + rn[i] for i in range(12)]
    tot = [aq[i] + rc[i] for i in range(12)]
    luc = [t * MARG - MIDIA27 - SERV for t in tot]
    return dict(q=q, mql=mql, cl=cl, aq=aq, rc=rc, tot=tot, luc=luc)
S0, S1 = cenario(BASE), cenario(V2Q)
h2 = lambda c, k: sum(c[k][6:]) / 6
qh2_0 = sum(S0["mql"][6:]) / (LEADS27 * 6); qh2_1 = sum(S1["mql"][6:]) / (LEADS27 * 6)
qh1_0 = sum(S0["mql"][:6]) / (LEADS27 * 6); qh1_1 = sum(S1["mql"][:6]) / (LEADS27 * 6)
qa_0 = sum(S0["mql"]) / (LEADS27 * 12); qa_1 = sum(S1["mql"]) / (LEADS27 * 12)
BE_MES = (MIDIA27 + SERV) / MARG

# ---- cenário de 2027 com melhorias em cada etapa do funil (alimenta a aba Breakeven 2027)
MIDIA_N = 1800.00                                                                # verba de mídia de 2027
_uni = [UNI[i] for i in range(11)]; _uni[2] = (UNI[1] + UNI[3]) / 2; _uni.append(UNI[10])   # março era aba parcial, dezembro = novembro
LEADS_M = [round(v * .92) for v in _uni]                                        # sazonalidade de 2026 × 0,92, perto da média dos últimos 3 meses
LEADS_N = sum(LEADS_M) / 12
R2_0, R3_0 = MQL_SQL, CONV / MQL_SQL                                            # MQL→SQL e SQL→venda de 2026
R2_N, R3_N = R2_0 + .02, R3_0 + .01                                             # médias de 2027: +2 p.p. e +1 p.p.
def sazon(num, den):
    """Índice mensal (jan–dez) de uma taxa de 2026: mar–nov suavizado em 3 meses, encolhido pela metade (n pequeno); jan/fev = mar, dez = nov."""
    raw = [num[i] / den[i] for i in range(2, 11)]; media = sum(num[2:11]) / sum(den[2:11])
    sm = [sum(raw[max(0, k - 1):k + 2]) / len(raw[max(0, k - 1):k + 2]) for k in range(9)]
    idx = [1 + .5 * (x / media - 1) for x in sm]
    return [idx[0], idx[0]] + idx + [idx[-1]]
_mql = [LEADS_M[i] * V2Q[i] for i in range(12)]
_i2 = sazon(GS, GM); _r2 = [R2_N * x for x in _i2]; _k2 = R2_N / (sum(m * r for m, r in zip(_mql, _r2)) / sum(_mql))
R2_L = [min(.95, r * _k2) for r in _r2]
_sql = [m * r for m, r in zip(_mql, R2_L)]
_i3 = sazon(NAQ, GS); _r3 = [R3_N * x for x in _i3]; _k3 = R3_N / (sum(m * r for m, r in zip(_sql, _r3)) / sum(_sql))
R3_L = [r * _k3 for r in _r3]
def cenario2(q, leads, r2, r3, midia=None):
    midia = midia or MIDIA_N
    mql = [l * x for l, x in zip(leads, q)]; sql = [m * r for m, r in zip(mql, r2)]; cl = [x * r for x, r in zip(sql, r3)]
    aq = [c * TICKET for c in cl]
    rn = recompra(cl)
    rc = [RC_BASE[i] + rn[i] for i in range(12)]
    tot = [aq[i] + rc[i] for i in range(12)]
    luc = [t * MARG - midia - SERV for t in tot]
    return dict(q=q, mql=mql, sql=sql, cl=cl, aq=aq, rn=rn, rc=rc, tot=tot, luc=luc)
S2 = cenario2(V2Q, LEADS_M, R2_L, R3_L)
json.dump(dict(leads=LEADS_M, q=V2Q, r2=R2_L, r3=R3_L, ticket=TICKET, recompra=RECOMPRA, rc_base=RC_BASE, midia=MIDIA_N, serv=SERV, marg=MARG,
               ref=dict(leads=LEADS27, r2=R2_0, r3=R3_0), tot=S2["tot"], luc=S2["luc"], cl=S2["cl"]),
          open(os.path.join(HERE, "checkin-ano-2026", "proj27.json"), "w"), indent=1)
N0, N1 = sum(S0["cl"]), sum(S1["cl"])
QA26 = sum(QH) / sum(UNI)
QS1_26 = sum(QH[:6]) / sum(UNI[:6]); QS2_26 = sum(QH[6:11]) / sum(UNI[6:11])
qa_2 = sum(S2["mql"]) / sum(LEADS_M)
qs1_2 = sum(S2["mql"][:6]) / sum(LEADS_M[:6]); qs2_2 = sum(S2["mql"][6:]) / sum(LEADS_M[6:])
_bp = os.path.join(HERE, "checkin-ano-2026", "prints", "breakeven-2027.png")
if os.path.exists(_bp): shutil.copy(_bp, os.path.join(A, "breakeven-2027.png"))

_g = os.path.join(HERE, "checkin-ano-2026", "proj27-gid.txt")
PLAN_URL = "https://docs.google.com/spreadsheets/d/<ID_DA_PLANILHA>/edit#gid=" + (open(_g).read().strip() if os.path.exists(_g) else "0")
slide("Break-even 2027",
      head("05 · Projeção 2027 · break-even", "Em 2027, a qualificação sobe até junho e depois cai", 44)
      + row('<div style="flex:0 0 290px;display:flex;flex-direction:column;gap:12px">'
            + card("Volume de leads, média", "%d %s" % (round(LEADS_N), "▲" if LEADS_N >= LEADS27 else "▼"), "%+d vs. 2026 (%d) · últimos 3 meses: %d · oscila de %d a %d" % (round(LEADS_N) - LEADS27, LEADS27, round(sum(GL[8:11]) / 3), min(LEADS_M), max(LEADS_M)), "ok" if LEADS_N >= LEADS27 else "")
            + card("Lead → MQL, pico (junho)", "%s ▲" % pct(max(V2Q), 0), "Nov/26: 14,8%% · jan/27: %s · média de 2027: %s" % (pct(V2Q[0], 0), pct(qa_2, 1)), "ok")
            + card("MQL → SQL, média", "%s ▲" % pct(R2_N, 1), "+2,0 p.p. vs. 2026 (%s) · oscila de %s a %s" % (pct(R2_0, 1), pct(min(R2_L), 0), pct(max(R2_L), 0)), "ok")
            + card("SQL → Venda, média", "%s ▲" % pct(R3_N, 1), "+1,0 p.p. vs. 2026 (%s) · oscila de %s a %s" % (pct(R3_0, 1), pct(min(R3_L), 0), pct(max(R3_L), 0)), "ok") + "</div>"
            + '<div style="flex:1;display:flex;align-items:center"><a href="%s" target="_blank" rel="noopener" title="Abrir a planilha de break-even" style="display:block;width:100%%"><img src="assets/breakeven-2027.png" style="display:block;width:100%%;border-radius:6px;box-shadow:0 6px 18px rgba(20,20,20,.12)" alt=""></a></div>' % PLAN_URL +'', 26, "center"),
      fonte="Break-even 2027, verba de mídia de R$ XX Volume (sazonalidade de 2026 × 0,92, perto dos últimos meses), MQL → SQL (+2 p.p.) e SQL → venda (+1 p.p.) são premissas nossas, com a oscilação mensal de 2026. 2026 = jan–nov.")

BAR = lambda v, cor, rot: ('<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%%"><div style="font:700 40px IBM Plex Mono,monospace;margin-bottom:8px;color:%s">%s</div>'
                           '<div style="width:70%%;height:%.1f%%;background:%s;border-radius:8px 8px 0 0"></div>'
                           '<div style="font:700 15px IBM Plex Mono,monospace;margin-top:10px;text-transform:uppercase;letter-spacing:.04em;color:var(--ink-soft)">%s</div></div>' % (cor, pct(v, 1), v / .45 * 78, cor, rot))
slide("Qualificação por semestre",
      head("05 · Projeção 2027 · lead → MQL", "A qualificação cai no 2º semestre, mas cai menos que em 2026", 40)
      + row('<div style="flex:1;display:flex;flex-direction:column;gap:16px"><div style="display:flex;gap:10px;align-items:flex-end;height:430px;border-bottom:2px solid rgba(20,20,20,.15)">'
            + BAR(QS1_26, "#8f8a8a", "1º sem. 2026") + BAR(QS2_26, "#8f8a8a", "2º sem. 2026")
            + '<div style="flex:0 0 40px"></div>' + BAR(qs1_2, "#c8102e", "1º sem. 2027") + BAR(qs2_2, "#c8102e", "2º sem. 2027") + "</div>"
            + callout("O 2º semestre sempre derruba a qualificação: em 2025 ela foi de 25,5%% no 1º para 10,8%% no 2º (jul–nov); em 2026, de %s para %s. No 1º semestre, 2027 (%s) fica abaixo de 2026 (%s): a projeção parte de %s em janeiro (novembro fechou em 14,8%%), e o 1º semestre de 2026 teve o pico de leads." % (pct(QS1_26, 1), pct(QS2_26, 1), pct(qs1_2, 1), pct(QS1_26, 1), pct(V2Q[0], 0))) + "</div>"
            + '<div style="flex:0 0 400px;display:flex;flex-direction:column;gap:12px">'
            + card("Queda em 2026", "%s p.p." % ("%.1f" % ((QS2_26 - QS1_26) * 100)).replace(".", ","), "Do 1º para o 2º semestre: de %s para %s." % (pct(QS1_26, 1), pct(QS2_26, 1)))
            + card("Queda projetada em 2027", "%s p.p." % ("%.1f" % ((qs2_2 - qs1_2) * 100)).replace(".", ","), "De %s para %s: o 2º semestre ainda é mais fraco." % (pct(qs1_2, 1), pct(qs2_2, 1)), "hi")
            + card("2º semestre, 2027 contra 2026", "+%s p.p." % ("%.1f" % ((qs2_2 - QS2_26) * 100)).replace(".", ","), "Com o lead score, o 2º semestre fica acima do de 2026.", "ok") + "</div>", 30, "flex-end"),
      fonte="2026: leads qualificados ÷ leads, por semestre (jan–jun e jul–nov). 2027: curva projetada com janeiro em 24%, pico de 40% em junho, queda em julho e 2º semestre quase estável.")

# ---- aquisição 2026 x 2027 e plano de mídia
AQ26 = AQ[:11]; AQ26[3] -= PEDIDO_GRANDE                                                  # 2026 sem o pedido da Cliente A (R$ XX em abril)
A26, A27 = sum(AQ26), sum(S2["aq"])
def grafico_aq(rot, vals, cor, total, n):
    return ('<div style="flex:1;min-width:0;background:#fff;border:1px solid rgba(20,20,20,.12);border-radius:14px;padding:16px 20px 12px;box-shadow:0 6px 18px rgba(20,20,20,.05)">'
            '<div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font:700 26px IBM Plex Mono,monospace;color:%s">%s</b><span style="font:600 12px IBM Plex Mono,monospace;color:var(--ink-soft);text-transform:uppercase;letter-spacing:.05em">%s · R$ mil por mês</span></div>' % (cor, rot, mil(total))
            + linha_graf(vals, 130000, cor, None, "", 190, fmt=lambda v: num(v / 1000), esq=0, ncols=n)
            + '<div style="display:grid;grid-template-columns:repeat(%d,1fr);margin-top:6px;font:700 11px IBM Plex Mono,monospace;color:var(--ink-soft);text-align:center;text-transform:uppercase">%s</div></div>' % (n, "".join("<span>%s</span>" % m for m in M27[:n])))
slide("Aquisição 2026 e 2027",
      head("05 · Projeção 2027 · aquisição", "A aquisição de 2027 fica na faixa de 2026", 44)
      + fill('<div style="display:flex;gap:18px">' + grafico_aq("2026", AQ26, "#8f8a8a", A26, 11) + grafico_aq("2027", S2["aq"], "#c8102e", A27, 12) + "</div>"
             + ('<div style="display:grid;grid-template-columns:1fr 520px;gap:18px;align-items:stretch"><div>' + callout("Nós não vamos conseguir crescer de forma abrupta o valor de venda na aquisição com a mesma estrutura atual: o mesmo volume de leads, as mesmas taxas e o mesmo ticket entregam uma faixa parecida com a de 2026.") + "</div>"
                   + '<div>' + card("Pergunta para o cliente", "Qual é a meta de vocês para 2027?", "Projeção atual: %s no ano, sendo %s de aquisição e %s de recorrência. Se a meta estiver muito acima, o próximo slide mostra o caminho pela mídia." % (mil(sum(S2["tot"])), mil(A27), mil(sum(S2["rc"]))), "hi") + "</div></div>"), 18),
      fonte="Aquisição = clientes novos × 1ª compra. 2026: jan–nov, sem o pedido da Cliente A (R$ XX, abril); os picos de 2026 vêm de poucos pedidos grandes. 2027: projeção do Break-even.")

# plano de mídia com verba maior, mesma estrutura de campanhas
G_HOJE, M_HOJE = MS[10]["invG"], MS[10]["invM"]
VERBA_G, VERBA_M = 6500, 1500
shutil.copy(os.path.join(HERE, "checkin-ano-2026", "prints", "plano-midia-2027.png"), os.path.join(A, "plano-midia-2027.png"))
FATOR = (VERBA_G + VERBA_M) / MIDIA_N
S3 = cenario2(V2Q, [l * FATOR for l in LEADS_M], R2_L, R3_L, VERBA_G + VERBA_M)
LUC3 = sum(S3["luc"])
slide("Plano de mídia",
      head("05 · Projeção 2027 · plano de mídia", "Para crescer a aquisição, a mídia precisa subir para R$ XX", 40)
      + row('<div style="flex:1.2;display:flex;flex-direction:column;gap:10px"><img src="assets/plano-midia-2027.png" style="display:block;width:100%;border-radius:6px;box-shadow:0 6px 18px rgba(20,20,20,.12)" alt="">'
            '<div style="font:600 11px IBM Plex Mono,monospace;letter-spacing:.05em;color:var(--ink-soft);text-transform:uppercase">Plano de mídia · hoje R$ XX por mês, proposto R$ XX</div></div>'
            + '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:14px;align-content:start">'
            + kpi("Verba por mês", "R$ XX", "R$ XX Google + R$ XX Meta", "hi")
            + kpi("Leads por mês", num(sum(LEADS_M) * FATOR / 12), "hoje: %d · CPL mantido" % round(LEADS_N))
            + kpi("Clientes novos", num(sum(S3["cl"])), "no ano · plano atual: %s" % num(sum(S2["cl"])), "ok")
            + kpi("Aquisição", mil(sum(S3["aq"])), "no ano · plano atual: %s" % mil(A27), "ok")
            + kpi("Faturamento", mil(sum(S3["tot"])), "aquisição + recorrência")
            + kpi("Lucro líquido", mil(LUC3), "com R$ XX de mídia")
            + "</div>", 28, "center"),
      fonte="Mesma estrutura do plano de mídia atual: Google com Core 40%, Institucional 40% e Remarketing 20%; Meta com Cadastro 80% e Remarketing 20%. Projeção com o mesmo CPL e as mesmas taxas: os leads sobem na proporção da verba.")

# ---- resultado de 2027 com seletor de verba (R$ XX plano atual x R$ XX)
def bloco_resultado(vid, sc, midia, base=None):
    mg = [v * MARG for v in sc["tot"]]
    ac = [sum(sc["luc"][:i + 1]) for i in range(12)]
    leg = ('<div style="display:flex;gap:22px;font:700 11px IBM Plex Mono,monospace;letter-spacing:.05em;color:var(--ink-soft);text-transform:uppercase"><span><b style="color:#c8102e">━</b> faturamento com R$ %s</span>%s</div>'
           % (num(midia), '<span><b style="color:#141414">╍</b> plano atual (R$ XX)</span>' if base else ""))
    return ('<div class="var" data-v="%s"%s><div style="display:flex;flex-direction:column;gap:10px">' % (vid, "" if vid == "v5" else ' style="display:none"')
            + leg + linha_graf(sc["tot"], 380000, "#c8102e", None, "", 110, serie2=base)
            + linhas(M27, [("Faturamento total", [num(v) for v in sc["tot"]], True), ("Aquisição", [num(v) for v in sc["aq"]], False),
                           ("Recorrência", [num(v) for v in sc["rc"]], False), ("Margem de contribuição 25%", [num(v) for v in mg], False),
                           ("Resultado líquido", [num(v) for v in sc["luc"]], True, "#13633a"),
                           ("Resultado líquido acumulado", [num(v) for v in ac], True, "#13633a")])
            + '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px">'
            + card("Faturamento", mil(sum(sc["tot"])), "aquisição + recorrência")
            + card("Margem de contribuição", mil(sum(mg)), "25% do faturamento")
            + card("Mídia + serviço", mil(12 * (midia + SERV)), "R$ %s + R$ XX por mês" % num(midia))
            + card("Resultado líquido", mil(sum(sc["luc"])), ("+%s sobre o plano atual" % mil(sum(sc["luc"]) - sum(S2["luc"]))) if base else "plano atual", "ok")
            + card("Clientes novos", num(sum(sc["cl"])), "%s leads por mês" % num(sum(LEADS_M) * (midia / MIDIA_N) / 12), "hi") + "</div></div></div>")
_css = ('<style>.tgs{display:flex;gap:12px;margin:2px 0 8px}.tg{display:flex;align-items:center;gap:10px;border:2px solid #c8102e;background:#fff;color:#c8102e;border-radius:999px;padding:9px 22px;font:700 14px IBM Plex Mono,monospace;cursor:pointer;letter-spacing:.04em}'
        '.tg i{width:14px;height:14px;border-radius:50%;border:2px solid #c8102e;background:#fff}.tg.on{background:#c8102e;color:#fff}.tg.on i{background:#fff;border-color:#fff}</style>')
_js = ('<script>function pqSel(v){document.querySelectorAll("#proj-res .var").forEach(function(e){e.style.display=e.dataset.v===v?"":"none"});'
       'document.querySelectorAll("#proj-res .tg").forEach(function(b){b.classList.toggle("on",b.dataset.v===v)})}</script>')
slide("Resultado 2027 por verba",
      head("05 · Projeção 2027 · resultado", "Qual a meta que o cliente almeja para 2027?", 44)
      + _css + '<div id="proj-res"><div class="tgs"><button class="tg on" data-v="v5" onclick="pqSel(\'v5\')"><i></i>R$ XX · plano atual</button>'
      '<button class="tg" data-v="v8" onclick="pqSel(\'v8\')"><i></i>R$ XX · plano ampliado</button></div>'
      + bloco_resultado("v5", S2, MIDIA_N) + bloco_resultado("v8", S3, VERBA_G + VERBA_M, base=S2["tot"]) + "</div>" + _js,
      fonte="Cada cliente novo recompra a cada 3 meses (R$ XX por compra, o equivalente a R$ XX por mês): o cliente de janeiro volta em abril, julho e outubro. Com R$ XX os leads sobem na proporção da verba, com o mesmo CPL e as mesmas taxas.")

# ---- novos canais de 2027, com ilustração de como o anúncio aparece
_mk = 'background:#fff;border:1px solid rgba(20,20,20,.12);border-radius:12px;padding:12px;font:13px/1.35 IBM Plex Sans,Arial,sans-serif;color:#202124;height:262px;overflow:hidden'
_pat = '<span style="font:700 11px Arial;color:#202124;margin-right:6px">Patrocinado</span>'
_g_mock = (
    '<div style="%s"><div style="border:1px solid #dfe1e5;border-radius:22px;padding:7px 14px;font-size:13px;color:#202124;margin-bottom:10px">🔎 soda cáustica líquida atacado</div>'
    '<div style="margin-bottom:12px">%s<span style="color:#5f6368">cliente-exemplo.com.br</span>'
    '<div style="color:#1a0dab;font-size:16px;margin:2px 0">Soda Cáustica Líquida para Indústria | Cliente Exemplo</div>'
    '<div style="color:#4d5156;font-size:12.5px">Entrega para todo o Nordeste, laudo técnico e suporte. Solicite sua cotação.</div></div>'
    '<div style="color:#5f6368;font-size:12px;border-top:1px solid #eee;padding-top:8px">Distribuidora de produtos químicos industriais<br><span style="color:#1a0dab">Soda em escama · Bicarbonato · PAC 18%%</span></div></div>' % (_mk, _pat))
_m_mock = (
    '<div style="%s;padding:0"><div style="display:flex;align-items:center;gap:8px;padding:10px 12px"><img src="assets/cliente-logo.png" style="width:30px;height:30px;border-radius:50%%;object-fit:contain;border:1px solid #eee" alt="">'
    '<div style="line-height:1.15"><b style="font-size:13px">clienteexemplo</b><br><span style="font-size:11px;color:#65676b">Patrocinado</span></div></div>'
    '<div style="height:116px;background:linear-gradient(135deg,#7f1d1d,#c8102e);display:flex;align-items:center;justify-content:center;color:#fff;font:700 21px/1.1 Arial;text-align:center;padding:0 16px">Soda cáustica em escama<br>direto do distribuidor</div>'
    '<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 12px;background:#f0f2f5"><span style="font-size:12px;color:#65676b">cliente-exemplo.com.br<br><b style="color:#202124;font-size:13px">Peça sua cotação</b></span>'
    '<span style="background:#e4e6eb;border-radius:6px;padding:6px 12px;font-weight:700;font-size:12px">Cadastre-se</span></div></div>' % _mk)
_c_mock = (
    '<div style="%s;background:#f7f7f8"><div style="background:#e8e8ea;border-radius:14px;padding:8px 12px;margin:0 0 10px 38px;font-size:12.5px">Onde comprar soda cáustica para a minha indústria em Estado-sede?</div>'
    '<div style="font-size:12.5px;margin-bottom:9px">Para uso industrial, vale comparar fornecedores que entregam laudo técnico e frete para a sua região. Algumas opções:</div>'
    '<div style="border:1px solid #d9d9e0;border-radius:12px;padding:9px 11px;background:#fff"><span style="font:700 10.5px Arial;color:#6b6b76">PATROCINADO</span>'
    '<div style="display:flex;gap:9px;align-items:center;margin-top:5px"><img src="assets/cliente-logo.png" style="width:34px;height:34px;object-fit:contain;border-radius:8px;border:1px solid #eee" alt="">'
    '<div style="line-height:1.25"><b style="font-size:13px">Cliente Exemplo</b><br><span style="font-size:12px;color:#4d5156">Soda cáustica, entrega no Nordeste e suporte técnico</span></div></div>'
    '<div style="margin-top:8px;text-align:center;background:#202123;color:#fff;border-radius:8px;padding:6px;font-weight:700;font-size:12px">Pedir cotação</div></div></div>' % _mk)
_l_mock = (
    '<div style="%s;padding:0"><div style="display:flex;align-items:center;gap:8px;padding:10px 12px"><img src="assets/cliente-logo.png" style="width:34px;height:34px;object-fit:contain;border:1px solid #eee" alt="">'
    '<div style="line-height:1.2"><b style="font-size:13px">Cliente Exemplo</b><br><span style="font-size:11px;color:#666">Distribuição de insumos químicos · Promovido</span></div></div>'
    '<div style="padding:0 12px 8px;font-size:12.5px">Compra de insumos sem ruptura: soda, bicarbonato e PAC 18%% com laudo e prazo de entrega.</div>'
    '<div style="height:84px;background:linear-gradient(135deg,#202020,#7f1d1d);display:flex;align-items:center;justify-content:center;color:#fff;font:700 18px/1.15 Arial;text-align:center;padding:0 14px">Fornecimento contínuo para a sua indústria</div>'
    '<div style="display:flex;justify-content:space-between;align-items:center;padding:9px 12px;background:#f3f2ef"><b style="font-size:12.5px">Solicite uma cotação</b><span style="border:1.5px solid #7f1d1d;color:#7f1d1d;border-radius:16px;padding:4px 14px;font-weight:700;font-size:12px">Saiba mais</span></div></div>' % _mk)
LOGO = {"Google Ads": "googleads", "Meta Ads": "meta", "ChatGPT Ads": "openai", "LinkedIn Ads": "linkedin"}
def canal(nome, tag_txt, tagcls, mock, papel):
    return ('<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:12px"><img src="assets/logo-%s.svg" style="width:34px;height:34px" alt=""><b style="font:700 22px IBM Plex Sans,Arial,sans-serif">%s</b></div>%s</div>%s'
            '<div style="font-size:14px;color:var(--ink-soft);line-height:1.35">%s</div></div>' % (LOGO[nome], nome, tag(tag_txt, tagcls), mock, papel))
slide("Novos canais 2027",
      head("05 · Projeção 2027 · novos canais", "Em 2027, o plano é explorar novos canais além do Google e do Meta", 40)
      + fill(grid(canal("Google Ads", "Já rodamos", "ok", _g_mock, "Quem já procura o produto: o anúncio aparece no topo da busca.")
                  + canal("Meta Ads", "Já rodamos", "ok", _m_mock, "Cadastro e remarketing no feed do Instagram e do Facebook.")
                  + canal("ChatGPT Ads", "Novo", "pa", _c_mock, "O anúncio aparece junto da resposta, quando o comprador pergunta onde comprar.")
                  + canal("LinkedIn Ads", "Novo", "pa", _l_mock, "Segmentação por cargo e setor: comprador, diretor industrial e técnico."), 4, 16)
             + callout('<b style="font-size:28px;line-height:1.25">Qual o planejamento de marketing para a Cliente Exemplo para 2027?</b>'), 12),
      fonte="Ilustrações: simulação de como o anúncio aparece em cada canal, com a marca da Cliente Exemplo. ChatGPT Ads: formato novo, a confirmar disponibilidade e formato no Brasil.")

def frente(ic, t, d):
    return ('<div class="deliver-card" style="flex-direction:column;align-items:flex-start;gap:14px;padding:26px 24px"><div class="icon-box safe"><svg class="icon"><use href="#i-%s"></use></svg></div>'
            '<div class="dc-text"><strong>%s</strong><span>%s</span></div></div>' % (ic, t, d))
_VG = ('<section class="slide white vfill" data-title="Plano de ação: visão geral" style="display:flex;flex-direction:column"><div class="topline"></div>'
          '<span class="eyebrow">04 · Plano de ação · visão geral</span><h2 style="margin-top:14px;font-size:44px">Quatro frentes para um 2027 melhor</h2>'
          '<div class="deliver-grid" style="margin-top:auto;margin-bottom:auto;grid-template-columns:repeat(4,1fr);max-width:1408px;gap:18px">'
          + frente("target", "Lead score V2 no Google e no Meta", "A mídia passa a buscar o lead que vale mais, com a régua V2 já no ar, para a qualificação do 2º semestre sair de %s para %s." % (pct(qh2_0), pct(qh2_1)))
          + frente("route", "Rastrear a origem de todas as vendas", "47% das vendas de 2026 não têm UTM. Com a origem registrada, dá para medir o retorno de cada canal e de cada campanha.")
          + frente("search", "Limpar a busca no Google", "Pausar a palavra [nome abreviado da marca], que atrai quem procura a uma empresa de nome parecido, e concentrar a verba na busca pelo nome da Cliente, que é a que mais vende.")
          + frente("page", "Corrigir o formulário do site", "O formulário Contate-nos envia duas vezes. Ajustar no Elementor para não perder nem duplicar lead.")
          + '</div></section>')
_k = next(n for n, x in enumerate(SL) if 'data-title="Plano de ação"' in x)
# visão geral dos planos tirada a pedido (slide 23)


# ================================================================== planos no formato do check-in de quarter
def plano_slide(k, tema, titulo, numero, rotulo, texto, fatos, passos, indicador, resp, quando, barra=None):
    why = '<span class="wl">Por que</span><div class="wn">%s <small>%s</small></div>' % (numero, rotulo)
    if barra:
        at, me, mx, ra, rm = barra
        why += ('<div class="pa-meter"><i style="width:%.1f%%"></i><b style="left:%.1f%%;margin-left:-3px"></b></div><div class="pa-meter-l"><span>%s</span><span>%s</span></div>' % (at / mx * 100, me / mx * 100, ra, rm))
    why += '<div class="wd">%s</div><div class="pa-facts">%s</div>' % (texto, "".join('<div class="pa-fact">%s<div>%s</div></div>' % (icon(i), t) for i, t in fatos))
    st = "".join('<div class="pa-step"><div class="n">%d</div><div><strong>%s</strong><span>%s</span></div></div>' % (n, a, b) for n, (a, b) in enumerate(passos, 1))
    right = ('<div class="pa-steps-t">Como vamos fazer</div><div class="pa-steps">%s</div>'
             '<div class="pa-meta"><div><span class="ml">Indicador de sucesso</span><span class="mv">%s</span></div><div><span class="ml">Responsável</span><span class="mv">%s</span></div><div><span class="ml">Quando</span><span class="mv">%s</span></div></div>' % (st, indicador, resp, quando))
    body = ('<span class="eyebrow">Plano de ação %02d · 2027 · %s</span><div class="pa-head"><div class="big">%02d</div><h2>%s</h2></div><div class="pa-body"><div class="pa-why">%s</div><div class="pa-right">%s</div></div>' % (k, tema, k, titulo, why, right))
    SL.append('<section class="slide white vfill" data-title="Plano %02d: %s"><div class="topline"></div>%s</section>' % (k, titulo, body))

plano_slide(1, "Lead score", "Lead score V2 no Google e no Meta", "%s → %s" % (pct(qh2_0), pct(qh2_1)), "qualificação do 2º semestre de 2027, sem e com o lead score",
            "Hoje o Google e o Meta tratam todo lead como igual e trazem volume, mas a qualificação cai pela metade no 2º semestre. Com a régua V2, <b>cada lead chega à mídia com um valor</b>.",
            [("users", "<b>41 clientes novos em 380 qualificados</b> em 2026 (jan–nov)."), ("trend", "<b>Projeção:</b> %d clientes novos em 2027 com o lead score, contra %d sem ajuste." % (round(N1), round(N0))), ("check", "<b>Régua V2 no ar</b> desde 03/12, calibrada em 905 leads.")],
            [("Conferir os primeiros leads", "Em dezembro, validar a nota e o valor que a régua V2 grava na base de leads."), ("Trocar o ticket de R$ XX pelo real", "A Cliente informa o ticket médio do primeiro pedido, e os cortes dos tiers se ajustam."),
             ("Enviar o valor ao Google e ao Meta", "Em janeiro, o Google passa a otimizar por Lead MQL e as conversões antigas viram secundárias."), ("Recalibrar todo mês", "A cada 30 dias, ou a cada 100 leads classificados, e com os dados de venda.")],
            "S e A qualificam 40% ou mais; qualificação geral volta a 30%", "João Pedro (Colli&Co) e o time comercial (Cliente)", "Dezembro a janeiro; recalibrar a cada 30 dias", barra=(qh2_0, qh2_1, .4, "sem ajuste %s" % pct(qh2_0), "com lead score %s" % pct(qh2_1)))
plano_slide(2, "Rastreamento", "Rastrear a origem de todas as vendas", "47%", "das vendas de 2026 sem origem identificada",
            "Sem UTM não dá para medir o retorno de cada canal nem para ensinar o lead score com o que realmente vende. <b>19 vendas, R$ XX</b>, ficaram sem rastreio.",
            [("alert", "<b>37% do valor</b> das primeiras vendas de 2026 não tem origem."), ("search", "<b>Google:</b> 16 vendas com origem. <b>Meta:</b> 3, que somam R$ XX."), ("link", "Sem origem, o ROI de cada campanha fica no escuro.")],
            [("Padronizar a UTM", "Garantir a UTM nos 5 formulários do site, no WhatsApp e nos links da bio."), ("Gravar a origem junto do lead", "Guardar a origem na base de leads e levá-la até o registro da venda."),
             ("Conferir todo mês", "Medir quantas vendas ficaram sem origem e corrigir o ponto que vazou.")],
            "Vendas com origem identificada: de 53% para 90%", "o time comercial (Cliente) e Colli&Co", "Janeiro; conferência mensal (proposta)")
plano_slide(3, "Google Ads", "Limpar a busca no Google", "R$ XX", "gastos sem MQL em agosto na palavra [nome abreviado da marca]",
            "A palavra [nome abreviado da marca] atrai quem procura a uma empresa de nome parecido. Já a busca pelo nome da Cliente <b>qualifica 48% e rendeu 5 vendas</b>: é onde a verba deve ficar.",
            [("search", "<b>Nome da Cliente:</b> 48% de qualificação e 5 vendas."), ("filter", "<b>Termos genéricos:</b> trazem volume, com 0% a 29% de qualificação."), ("trend", "<b>Topo de funil:</b> 83% das conversões, mas qualifica só 25%.")],
            [("Pausar a palavra [nome abreviado da marca]", "Tirar a palavra que atrai a uma empresa de nome parecido e acrescentá-la às negativas."), ("Reforçar a busca pelo nome da Cliente", "Manter a campanha Institucional e proteger o orçamento dela."),
             ("Revisar os termos genéricos", "Cortar o que não qualifica e ficar com os termos que viram MQL.")],
            "Custo por qualificado no Google", "Colli&Co", "Dezembro")
plano_slide(4, "Site", "Corrigir o formulário do site", "2×", "envios por preenchimento no formulário Contate-nos",
            "O formulário Contate-nos envia a mesma resposta duas vezes. Isso <b>duplica lead</b>, infla a contagem e atrapalha a qualificação.",
            [("alert", "<b>Duplicidade</b> conta lead em dobro e esconde a taxa real."), ("page", "<b>5 formulários</b> do site alimentam a base de leads."), ("check", "<b>A régua V2</b> já valida o lead antes do envio, mas não corrige o formulário.")],
            [("Reproduzir o envio duplo", "Testar o Contate-nos no Elementor e achar onde o envio dispara duas vezes."), ("Ajustar para um envio só", "Corrigir a ação do formulário sem perder nenhum lead."),
             ("Confirmar na base de leads", "Conferir que cada preenchimento vira uma linha só.")],
            "Leads duplicados por semana: zero", "Cliente (site) e Colli&Co", "Dezembro")
_P = SL[-4:]; del SL[-4:]
_k = next(n for n, x in enumerate(SL) if 'data-title="Plano de ação: lead score"' in x)
SL[_k] = _P[0]                                    # o plano 01 no formato do quarter substitui o slide antigo
SL[:] = [x for x in SL if 'data-title="Linha do tempo"' not in x and 'data-title="Sumário"' not in x]   # planos 2 a 4, linha do tempo e sumário tirados a pedido

# ================================================================== fechamento
import re
TPL = os.path.join(SKILL, "assets", "template")
shutil.copy(os.path.join(HERE, "checkin-ano-2026", "qr-pesquisa.png"), os.path.join(A, "qr-pesquisa.png"))
SL.append(open(os.path.join(TPL, "colli-conecta.html"), encoding="utf-8").read())
SL[:] = [x for x in SL if 'data-title="Vendas por canal"' not in x and 'data-title="Embasamento do lead score"' not in x]   # slide 11 tirado a pedido
ORDEM = ["Google: campanhas", "Google no ano", "Palavras-chave do Google",
         "Meta: campanhas", "Meta no ano", "Posicionamento e público do Meta", "Campanhas: leads e vendas"]
_idx = {t: next(i for i, x in enumerate(SL) if 'data-title="%s"' % t in x) for t in ORDEM}
_pos = sorted(_idx.values()); _blocos = [SL[_idx[t]] for t in ORDEM]
for p_, b_ in zip(_pos, _blocos): SL[p_] = b_
n = montar(OUT, "Cliente Exemplo | Check-in 2026")
print("ok", n, "slides")
