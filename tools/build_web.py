"""Zet data.json in app.html en maakt index.html (zelfstandige webpagina)."""
import json
from pathlib import Path
here = Path(__file__).parent
d = json.loads((here / "data.json").read_text(encoding="utf-8"))
uitleg = json.loads((here / "uitleg.json").read_text(encoding="utf-8"))
for q, tekst in zip(d["quiz"], uitleg):
    q["uitleg"] = tekst
data = ("const QUIZ = " + json.dumps(d["quiz"], ensure_ascii=False) + ";\n"
        "const VERHAAL = " + json.dumps(d["verhaal"], ensure_ascii=False) + ";")
data = data.replace("</", "<\\/")
html = (here / "app.html").read_text(encoding="utf-8").replace("/*__DATA__*/", data)
(here / "index.html").write_text(html, encoding="utf-8")
print("index.html", len(html), "bytes")
