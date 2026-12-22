"""Publica el portal: copia _fuente/portal a portal/r-<huella>/ y deja en index.html esa versión.
Cada versión vive en su carpeta para que el navegador nunca mezcle archivos de dos versiones. Se conserva la anterior un tiempo."""
import hashlib, pathlib, shutil, time
raiz = pathlib.Path(__file__).resolve().parent.parent; src = raiz / '_fuente/portal'; out = raiz / 'portal'; out.mkdir(exist_ok=True)
fs = sorted(p for p in src.iterdir() if p.suffix in ('.js', '.css')); v = 'r-' + hashlib.sha256(b''.join(p.name.encode() + p.read_bytes() for p in fs)).hexdigest()[:10]
viejas = sorted((p for p in out.glob('r-*') if p.name != v), key=lambda p: p.stat().st_mtime)
for p in viejas[:-1]: shutil.rmtree(p)
d = out / v; d.mkdir(exist_ok=True)
for p in fs: shutil.copy(p, d / p.name)
(out / 'index.html').write_text((src / 'index.html').read_text().replace('{V}', v)); print('Portal', v)
