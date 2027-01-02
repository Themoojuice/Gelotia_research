"""Print drafts/v8.0/index.html to PDF and number the pages. usage: pdf_v8.0.py OUT.pdf [supplement.html]  (needs Chrome, pypdf, reportlab)"""
import io
import subprocess
import sys
import tempfile
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas

WHICH = sys.argv[2] if len(sys.argv) > 2 else ""
PAGE = Path(__file__).resolve().parent.parent / "drafts/v8.0"


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(PAGE)))
threading.Thread(target=server.serve_forever, daemon=True).start()
with tempfile.TemporaryDirectory() as tmp:
    raw = Path(tmp) / "raw.pdf"
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", f"--user-data-dir={tmp}/p", "--ignore-certificate-errors",
                    "--no-pdf-header-footer", "--virtual-time-budget=20000", f"--print-to-pdf={raw}", f"http://127.0.0.1:{server.server_port}/{WHICH}"],
                   check=True, capture_output=True, timeout=120)
    out = PdfWriter(clone_from=PdfReader(raw))
for n, page in enumerate(out.pages, 1):
    if n == 1:
        continue
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(float(page.mediabox.width), float(page.mediabox.height)))
    c.setFont("Helvetica", 8)
    c.setFillGray(0.5)
    c.drawCentredString(float(page.mediabox.width) / 2, 16, f"She stays put, {'supplement, ' if WHICH else ''}v8.0    {n}")
    c.save()
    page.merge_page(PdfReader(buf).pages[0])
out.add_metadata({"/Title": f"She stays put{', supplement' if WHICH else ''} (peckhamia_paper_v8.0)", "/Author": "Brendan Watts"})
out.write(sys.argv[1])
print(len(out.pages), "pages")
