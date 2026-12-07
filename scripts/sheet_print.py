"""Print real de um intervalo do Google Sheets (PDF exportado pelo Google -> PNG recortado), com a formatação original da planilha.
Uso: python3 -I -W ignore sheet_print.py <spreadsheetId> <gid> <A1:N33> <saida.png>
Precisa da service account (~/.claude/credentials/google-sheets-service-account.json), com acesso à planilha, e do pdftoppm + Pillow."""
import sys, os, subprocess, tempfile, requests
from google.oauth2 import service_account
import google.auth.transport.requests as tr
from PIL import Image, ImageChops
sid, gid, rng, out = sys.argv[1:5]
c = service_account.Credentials.from_service_account_file(os.path.expanduser('~/.claude/credentials/google-sheets-service-account.json'), scopes=['https://www.googleapis.com/auth/drive.readonly'])
c.refresh(tr.Request())
u = f'https://docs.google.com/spreadsheets/d/{sid}/export?format=pdf&gid={gid}&portrait=false&fitw=true&size=A3&gridlines=false&range={rng}'
r = requests.get(u, headers={'Authorization': 'Bearer ' + c.token}); r.raise_for_status()
d = tempfile.mkdtemp(); open(d + '/s.pdf', 'wb').write(r.content)
subprocess.run(['pdftoppm', '-r', '200', '-png', '-f', '1', '-l', '1', d + '/s.pdf', d + '/p'], check=True)
im = Image.open(d + '/p-1.png').convert('RGB')
im.crop(ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).getbbox()).save(out)
print('ok', out)
