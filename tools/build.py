#!/usr/bin/env python3
"""Build a draft: concatenate src/<version>/*.md -> drafts/<version>/index.html (+ PDF).

Usage: python3 tools/build.py v5.0 "6 December 2026" [--no-pdf]
"""
import glob, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ver, date = sys.argv[1], sys.argv[2]
src = os.path.join(ROOT, 'src', ver)
out = os.path.join(ROOT, 'drafts', ver)
os.makedirs(out, exist_ok=True)
pdfname = f'Gelotia_draft_{ver}.pdf'

md = '\n\n'.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(src, '*.md'))))
tmp = os.path.join(out, '_all.md')
open(tmp, 'w', encoding='utf-8').write(md)
html_path = os.path.join(out, 'index.html')
subprocess.run(['pandoc', tmp, '-f', 'markdown+pipe_tables+raw_html+fenced_divs', '-t', 'html5',
                '--template', os.path.join(ROOT, 'src', 'assets', 'template.html'),
                '--toc', '--toc-depth=3', '--wrap=none',
                '-V', f'version={ver}', '-V', f'date={date}', '-V', f'pdf={pdfname}',
                '-V', f'pagetitle=Gelotia draft {ver}', '-o', html_path], check=True)
os.remove(tmp)
shutil.copy(os.path.join(ROOT, 'src', 'assets', 'draft.css'), out)

# Wrap any remaining literal [bracketed] text in an amber span (placeholders inside tables etc.)
h = open(html_path, encoding='utf-8').read()
def wrap_text(m):
    t = m.group(0)
    return re.sub(r'(?<!<span class="todo">)\[([^\[\]<>]{1,600})\]', r'<span class="todo">[\1]</span>', t)
parts = re.split(r'(<[^>]+>)', h)
in_skip = 0; prev = ''
for i, p in enumerate(parts):
    if p.startswith('<'):
        if re.match(r'<(script|style|title|head)\b', p): in_skip += 1
        elif re.match(r'</(script|style|title|head)>', p): in_skip = max(0, in_skip - 1)
        prev = p; continue
    if in_skip or not p: continue
    if prev == '<span class="todo">':
        continue
    parts[i] = re.sub(r'\[([^\[\]]{1,600})\]', r'<span class="todo">[\1]</span>', p)
h = ''.join(parts)
h = re.sub(r'<colgroup>.*?</colgroup>', '', h, flags=re.S)
open(html_path, 'w', encoding='utf-8').write(h)
print('html', html_path, len(h))

if '--no-pdf' not in sys.argv:
    js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://{html_path}', {{ waitUntil: 'load', timeout: 60000 }});
  await p.waitForTimeout(1500);
  await p.pdf({{ path: '{os.path.join(out, pdfname)}', format: 'A4', printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7pt;color:#777;width:100%;text-align:center;font-family:sans-serif">Watts · Gelotia natural history · working draft {ver}, {date}</div>',
    footerTemplate: '<div style="font-size:7pt;color:#777;width:100%;text-align:center;font-family:sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin: {{ top: '18mm', bottom: '16mm', left: '15mm', right: '15mm' }} }});
  await b.close();
}})();
"""
    jsf = os.path.join(out, '_pdf.js'); open(jsf, 'w').write(js)
    subprocess.run(['node', jsf], check=True, cwd='/tmp')
    os.remove(jsf)
    print('pdf', os.path.join(out, pdfname))
