"""Generate a deployable download page from a verified release URL and SHA256."""
import argparse, html, re
from pathlib import Path
from urllib.parse import urlsplit
p=argparse.ArgumentParser();p.add_argument('url');p.add_argument('sha256');a=p.parse_args();u=urlsplit(a.url)
if u.scheme!='https' or not u.hostname or u.username or u.password or not re.fullmatch('[0-9a-fA-F]{64}',a.sha256):p.error('HTTPS URL and SHA256 required')
base=Path(__file__).resolve().parent; s=(base/'index.html').read_text(encoding='utf-8');old='<p id="release">Descarga pendiente de firma y validación.</p>';assert old in s
(base/'download.html').write_text(s.replace(old,f'<p id="release"><a class="cta" href="{html.escape(a.url,quote=True)}">Descargar instalador</a></p><p>SHA256: <code>{a.sha256.lower()}</code></p>'),encoding='utf-8')
