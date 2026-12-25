"""Re-embed shared design in the website, standalone games and SCORM ZIP.
Run from any directory: python tools/sync_design.py
The deployed HTML remains offline-capable without imports or a web server.
"""
from pathlib import Path
import re, zipfile, io
ROOT=Path(__file__).resolve().parent.parent
def sync(html):
    for name,tag in [('themes.css','style'),('themes.js','script')]:
        content=(ROOT/'design'/name).read_text()
        pattern=rf'<{tag} data-shared-design="{name}">.*?</{tag}>'
        html,n=re.subn(pattern,lambda m:f'<{tag} data-shared-design="{name}">\n{content}</{tag}>',html,flags=re.S)
        if n!=1: raise ValueError(f'Missing shared design marker: {name}')
    return html
def main():
    for path in [ROOT/'index.html',*ROOT.glob('games/*.html')]:
        path.write_text(sync(path.read_text()),encoding='utf-8')
    for path in ROOT.glob('scorm/*.zip'):
        with zipfile.ZipFile(path) as src:
            entries=[(i,src.read(i)) for i in src.infolist()]
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as out:
            for info,bytes_ in entries:
                if info.filename=='index.html':bytes_=sync(bytes_.decode()).encode()
                out.writestr(info,bytes_)
        path.write_bytes(buf.getvalue())
if __name__=='__main__': main()
