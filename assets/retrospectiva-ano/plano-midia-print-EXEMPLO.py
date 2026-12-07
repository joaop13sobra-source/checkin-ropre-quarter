"""Imagem do plano de mídia de 2027, no mesmo formato da aba '2.0 Plano de Mídia [Mês]' do Growth Pack (mesma estrutura, verba maior)."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SP = os.environ.get("TMPDIR", "/tmp")
G, M = 2400.0, 600.0; T = G + M
brl = lambda v: "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
pc = lambda v: f"{v*100:.2f}".replace(".", ",").replace(",00", "") + "%"
def lin(nome, share, base, cls="", canal=None, rows=1):
    v = base * share
    c = f'<td class="c can" rowspan="{rows}">{canal}</td>' if canal else ""
    return f'<tr class="{cls}">{c}<td class="c">{nome}</td><td>{pc(share) if cls != "sub" else pc(base / T)}</td><td>{brl(v) if cls != "sub" else brl(base)}</td><td>{brl((v if cls != "sub" else base) / 30)}</td></tr>'
rows = (lin("Subtotal", 1, G, "sub", "Google Ads", 4) + lin("Rede de Pesquisa Core", .4, G) + lin("Rede de Pesquisa Institucional", .4, G) + lin("Remarketing", .2, G)
        + lin("Subtotal", 1, M, "sub", "Facebook Ads", 3) + lin("Cadastro", .8, M) + lin("Remarketing", .2, M))
html = f'''<html><head><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700&display=swap" rel="stylesheet"></head><body style="margin:0;background:#fff">
<style>table{{border-collapse:collapse;width:1368px;font:400 25px Montserrat,sans-serif;color:#000}}td,th{{border:2px solid #000;padding:0 12px;height:44px;text-align:center}}th{{background:#f00;font-weight:700}}
td.c{{}}tr.sub td.can,.can{{font-weight:700;width:244px;background:#fff}}tr.sub td{{background:#ccc;font-weight:700}}td:first-child{{}}tr.tot td{{background:#f00;font-weight:700}}.bm td{{font-weight:700}}</style>
<table id=t><tr class="bm"><td style="text-align:left">Budget Mensal:</td><td colspan="4">{brl(T)}</td></tr>
<tr><th>Canal</th><th>Campanhas</th><th>% Budget</th><th>R$ Budget</th><th>Budget / dia</th></tr>{rows}
<tr class="tot"><td colspan="2">TOTAL</td><td>100,00%</td><td>{brl(T)}</td><td>{brl(T / 30)}</td></tr></table></body></html>'''
open(SP + "/plano.html", "w").write(html)
js = SP + "/planoshot.js"
open(js, "w").write("""const puppeteer = require('module').createRequire(process.cwd() + '/')('puppeteer');
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});const p=await b.newPage();await p.setViewport({width:1500,height:700,deviceScaleFactor:2});
await p.goto('file://'+process.argv[2],{waitUntil:'networkidle0'});const e=await p.$('#t');await e.screenshot({path:process.argv[3]});await b.close();})();""")
subprocess.run(["node", js, SP + "/plano.html", os.path.join(HERE, "checkin-ano-2026", "prints", "plano-midia-2027.png")], cwd=SP, check=True)
print("ok")
