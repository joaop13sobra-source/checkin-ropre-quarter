"""Cria a aba 'Breakeven 2027' na planilha de Break-even do cliente (mesmo layout da aba 'Breakeven 2026') e lê de volta os valores calculados."""
import json, os, datetime, sys
from google.oauth2 import service_account
from googleapiclient.discovery import build
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, "checkin-ano-2026", "proj27.json")))
c = service_account.Credentials.from_service_account_file(os.path.expanduser('~/.claude/credentials/google-sheets-service-account.json'), scopes=['https://www.googleapis.com/auth/spreadsheets'])
s = build('sheets', 'v4', credentials=c)
I = '<ID_DA_PLANILHA>'; NOME = 'Breakeven 2027'
meta = s.spreadsheets().get(spreadsheetId=I, fields='sheets.properties').execute()
ids = {x['properties']['title']: x['properties']['sheetId'] for x in meta['sheets']}
if NOME in ids:   # refaz do zero a partir da aba de 2026, para herdar a formatação
    s.spreadsheets().batchUpdate(spreadsheetId=I, body={"requests": [{"deleteSheet": {"sheetId": ids[NOME]}}]}).execute()
r = s.spreadsheets().batchUpdate(spreadsheetId=I, body={"requests": [{"duplicateSheet": {"sourceSheetId": ids['Breakeven 2026'], "insertSheetIndex": 2, "newSheetName": NOME}}]}).execute()
sid = r['replies'][0]['duplicateSheet']['properties']['sheetId']
# duas linhas novas depois da 23 (herdam o formato dela): valor de venda da aquisição e da recorrência
s.spreadsheets().batchUpdate(spreadsheetId=I, body={"requests": [{"insertDimension": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": 23, "endIndex": 25}, "inheritFromBefore": True}}]}).execute()
COL = "BCDEFGHIJKLM"
d0 = datetime.date(1899, 12, 30)
rows = {}
def put(r, label, f):
    rows[r] = [label] + [f(i, COL[i], COL[i - 1] if i else None) for i in range(12)]
put(1, "INDICADOR", lambda i, c_, p_: (datetime.date(2027, i + 1, 1) - d0).days)
put(2, "Custos Fixos V4 + Mídia", lambda i, c_, p_: f"={c_}3+{c_}4")
put(3, "Fee Mensal", lambda i, c_, p_: P["serv"])
put(4, "Verba de mídia", lambda i, c_, p_: P["midia"])
put(5, "Meta Leads / MQL", lambda i, c_, p_: 0.35)
put(6, "Leads por mês (conversão)", lambda i, c_, p_: P["leads"][i])
put(7, "Custo por Lead", lambda i, c_, p_: f"={c_}4/{c_}6")
put(8, "Taxa de Conversão Lead -> MQL", lambda i, c_, p_: round(P["q"][i], 4))
put(9, "Meta MQLs / SQLs", lambda i, c_, p_: 0.65)
put(10, "MQLs por mês (qualificado)", lambda i, c_, p_: f"={c_}6*{c_}8")
put(11, "Custo por MQL", lambda i, c_, p_: f"={c_}4/{c_}10")
put(12, "Taxa de Conversão MQL -> SQL", lambda i, c_, p_: round(P["r2"][i], 4))
put(13, "Meta SQLs / Venda", lambda i, c_, p_: 0.25)
put(14, "SQLs por mês (cotação)", lambda i, c_, p_: f"={c_}10*{c_}12")
put(15, "Custo por SQL", lambda i, c_, p_: f"={c_}4/{c_}14")
put(16, "Taxa de Conversão SQL -> Venda", lambda i, c_, p_: round(P["r3"][i], 4))
put(17, "Novos clientes no mês (cliente)", lambda i, c_, p_: f"={c_}14*{c_}16")
put(18, "CAC", lambda i, c_, p_: f"={c_}4/{c_}17")
put(19, "Taxa de Conversão do Funil", lambda i, c_, p_: f"={c_}17/{c_}6")
put(20, "Ticket médio", lambda i, c_, p_: f"={c_}23/{c_}17")
put(21, "Margem Contribuição (MC)", lambda i, c_, p_: P["marg"])
put(22, "Meta de Vendas no mês (2027)", lambda i, c_, p_: P.get('meta_vendas', 0))
put(23, "Valor de Venda no mês (2027)", lambda i, c_, p_: f"={c_}24+{c_}25")
put(24, "Valor de Venda: Aquisição", lambda i, c_, p_: f"={c_}17*{c_}36")
put(25, "Valor de Venda: Recorrência", lambda i, c_, p_: f"={c_}37+{c_}39")
put(26, "Resultado MC/mês", lambda i, c_, p_: f"={c_}23*{c_}21")
put(27, "Resultado MC/acumulado", lambda i, c_, p_: f"={c_}26" if i == 0 else f"={p_}27+{c_}26")
put(28, "Custo V4 + mídia/mês", lambda i, c_, p_: f"={c_}2")
put(29, "Custo V4 + mídia/acumulado", lambda i, c_, p_: f"={c_}28" if i == 0 else f"={c_}28+{p_}29")
put(30, "Resultado líquido Mês", lambda i, c_, p_: f"={c_}26-{c_}28")
put(31, "Resultado líquido Acumulado", lambda i, c_, p_: f"={c_}30" if i == 0 else f"={p_}31+{c_}30")
put(32, "ROI no mês", lambda i, c_, p_: f"=IFERROR({c_}26/{c_}28;0)")
put(33, "ROI Projetado", lambda i, c_, p_: f"=IFERROR({c_}27/{c_}29;0)")
put(35, "PREMISSAS DA AQUISIÇÃO E DA RECORRÊNCIA", lambda i, c_, p_: "")
put(36, "Ticket da 1ª compra (premissa)", lambda i, c_, p_: round(P["ticket"], 2))
put(37, "Recorrência da base de 2026", lambda i, c_, p_: round(P["rc_base"][i], 2))
put(38, "Ticket de recompra, a cada 3 meses (premissa)", lambda i, c_, p_: P["recompra"])
def _rec(i, c_, p_):
    refs = [f"{COL[j]}17" for j in (i - 3, i - 6, i - 9) if j >= 0]
    return f"={c_}38*({'+'.join(refs)})" if refs else "=0"
put(39, "Recompra dos clientes novos de 2027 (3, 6 e 9 meses depois)", _rec)
for r in (2, 3, 4, 6, 10, 14, 17, 23, 24, 25, 26, 28, 30, 37, 39):
    rows[r].append(f"=SUM(B{r}:M{r})")
rows[7].append("=N4/N6"); rows[8].append("=N10/N6"); rows[11].append("=N4/N10"); rows[12].append("=N14/N10"); rows[15].append("=N4/N14"); rows[16].append("=N17/N14")
rows[18].append("=N4/N17"); rows[19].append("=N17/N6"); rows[20].append("=N23/N17"); rows[21].append(P["marg"])
rows[27].append("=M27"); rows[29].append("=M29"); rows[31].append("=M31"); rows[32].append("=N26/N28"); rows[33].append("=N27/N29")
rows[1].append("TOTAL 2027")
data = [{"range": f"'{NOME}'!A{r}:N{r}", "values": [v]} for r, v in rows.items()]
s.spreadsheets().values().batchUpdate(spreadsheetId=I, body={"valueInputOption": "USER_ENTERED", "data": data}).execute()
# formatação: só copia o formato das linhas e da coluna de 2026 (nada é pintado à mão)
rng = lambda r0, r1, c0, c1: {"sheetId": sid, "startRowIndex": r0, "endRowIndex": r1, "startColumnIndex": c0, "endColumnIndex": c1}
paste = lambda src, dst: {"copyPaste": {"source": src, "destination": dst, "pasteType": "PASTE_FORMAT"}}
reqs = [paste(rng(0, 33, 12, 13), rng(0, 33, 13, 14)),      # coluna N com o formato da coluna M
        paste(rng(21, 22, 0, 14), rng(34, 35, 0, 14)),      # cabeçalho das premissas = linha 22
        paste(rng(2, 3, 0, 14), rng(35, 39, 0, 14)),        # premissas em moeda = linha 3
        {"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "COLUMNS", "startIndex": 13, "endIndex": 14}, "properties": {"pixelSize": 120}, "fields": "pixelSize"}}]
s.spreadsheets().batchUpdate(spreadsheetId=I, body={"requests": reqs}).execute()
reqs2 = [{"repeatCell": {"range": rng(r - 1, r, 1, 14), "cell": {"userEnteredFormat": {"numberFormat": {"type": "NUMBER", "pattern": "#,##0"}}}, "fields": "userEnteredFormat.numberFormat"}} for r in (6, 10, 14, 17)]
s.spreadsheets().batchUpdate(spreadsheetId=I, body={"requests": reqs2}).execute()
# gráfico herdado da aba de 2026: desce para depois das premissas
ch = s.spreadsheets().get(spreadsheetId=I, fields='sheets(properties.sheetId,charts)').execute()
for sh in ch['sheets']:
    if sh['properties']['sheetId'] == sid:
        for g in sh.get('charts', []):
            s.spreadsheets().batchUpdate(spreadsheetId=I, body={"requests": [{"updateEmbeddedObjectPosition": {"objectId": g['chartId'], "newPosition": {"overlayPosition": {"anchorCell": {"sheetId": sid, "rowIndex": 41, "columnIndex": 1}}}, "fields": "*"}}]}).execute()
out = s.spreadsheets().values().get(spreadsheetId=I, range=f"'{NOME}'!A1:N39", valueRenderOption='UNFORMATTED_VALUE').execute()['values']
json.dump(out, open(os.path.join(HERE, "checkin-ano-2026", "proj27-sheet.json"), "w"), ensure_ascii=False)
print("gid", sid, "| faturamento", round(out[22][13]), "(modelo", round(sum(P["tot"])), ") | líquido", round(out[29][13]), "(modelo", round(sum(P["luc"])), ")")
open(os.path.join(HERE, "checkin-ano-2026", "proj27-gid.txt"), "w").write(str(sid))
