"""Builds index.html from src/template.html and the bundled sample history."""
from pathlib import Path
root = Path(__file__).resolve().parent.parent
t = (root / "src" / "template.html").read_text(encoding="utf-8")
s = (root / "src" / "sample-expressjs-cors.txt").read_text(encoding="utf-8")
(root / "index.html").write_text(t.replace("__SAMPLE__", s), encoding="utf-8")
print("Wrote index.html")
