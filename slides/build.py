"""Build a standalone presentation from the deck's source files.

    python slides/build.py          # writes slides/index.html

source/ holds the deck as downloaded from claude.ai (deck.json, deck.css, slides/*.html);
assets/ holds a copy of each picture the deck uses.
index.html works offline (except the Google Fonts), in any browser:
    → / Space / click   next slide        ←   previous slide
    Home / End          first / last      N   show speaker notes
Printing it (or headless Chrome --print-to-pdf) gives one 16:9 page per slide.
"""
import html
import re
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "source"

deck = json.loads((SRC / "deck.json").read_text())
deck_css = (SRC / "deck.css").read_text()
# Pictures uploaded to the claude.ai deck live at /_blob/<id>; a copy of each is kept in assets/<id>.png
slides = [(SRC / "slides" / f"{sid}.html").read_text().strip().replace('src="/_blob/', 'src="assets/')
          for sid in deck["order"]]
slides = [re.sub(r'src="assets/([0-9a-f]+)"', r'src="assets/\1.png"', s) for s in slides]
fonts = "\n".join(
    f'<link rel="stylesheet" href="{html.escape(face["href"])}">'
    for face in deck.get("faces", {}).values() if "href" in face
)

VIEWER_CSS = """
html, body { margin: 0; height: 100%; background: #0B1017; overflow: hidden; }
#stage { position: absolute; left: 50%; top: 50%; width: 1920px; height: 1080px; transform-origin: 0 0; }
#stage > section { position: absolute; inset: 0; width: 1920px; height: 1080px; overflow: hidden; display: none; }
#stage > section.current { display: flex; }
section > aside { display: none; }
#bar { position: fixed; right: 16px; bottom: 12px; font: 14px Arial, sans-serif; color: #8A96A3; }
#notes { position: fixed; left: 0; right: 0; bottom: 0; max-height: 30%; overflow: auto; display: none;
         background: rgba(11,16,23,.94); color: #E6EDF3; font: 18px/1.5 Arial, sans-serif; padding: 16px 24px; }
body.show-notes #notes { display: block; }

/* the deck's custom shapes, drawn with plain CSS */
x-shape { display: block; flex: none; }
x-shape[kind="arrow-right"] { clip-path: polygon(0 30%, 60% 30%, 60% 0, 100% 50%, 60% 100%, 60% 70%, 0 70%); }
x-shape[kind="arrow-left"]  { clip-path: polygon(100% 30%, 40% 30%, 40% 0, 0 50%, 40% 100%, 40% 70%, 100% 70%); }
x-shape[kind="ellipse"] { border-radius: 50%; }

/* tables: claude.ai draws its own hairlines and cell padding, a browser doesn't */
table.t { border-collapse: collapse; }
table.t th, table.t td { padding: 0.35em 0.6em; text-align: left; border-bottom: 1px solid rgba(21, 32, 46, 0.15); }
.dark table.t th, .dark table.t td { border-bottom-color: rgba(247, 245, 239, 0.2); }

@page { size: 1920px 1080px; margin: 0; }
@media print {
  html, body { overflow: visible; height: auto; background: none; }
  #stage { position: static; transform: none !important; width: auto; height: auto; }
  #stage > section { position: relative; display: flex !important; break-after: page; }
  #bar, #notes { display: none !important; }
  * { animation: none !important; }
}
"""

VIEWER_JS = """
const slides = [...document.querySelectorAll('#stage > section')];
const stage = document.getElementById('stage'), bar = document.getElementById('bar'), notes = document.getElementById('notes');
let i = 0;
function fit() {
  const s = Math.min(innerWidth / 1920, innerHeight / 1080);
  stage.style.transform = `scale(${s}) translate(-50%, -50%)`;
}
function go(n) {
  i = Math.max(0, Math.min(slides.length - 1, n));
  slides.forEach((el, k) => el.classList.toggle('current', k === i));
  bar.textContent = `${i + 1} / ${slides.length}`;
  const aside = slides[i].querySelector('aside');
  notes.textContent = aside ? aside.textContent : '(no notes)';
  history.replaceState(null, '', '#' + (i + 1));
}
addEventListener('keydown', e => {
  if (['ArrowRight', 'PageDown', ' '].includes(e.key)) go(i + 1);
  else if (['ArrowLeft', 'PageUp'].includes(e.key)) go(i - 1);
  else if (e.key === 'Home') go(0);
  else if (e.key === 'End') go(slides.length - 1);
  else if (e.key.toLowerCase() === 'n') document.body.classList.toggle('show-notes');
});
addEventListener('click', e => go(e.clientX < innerWidth / 3 ? i - 1 : i + 1));
addEventListener('resize', fit);
fit();
go((parseInt(location.hash.slice(1), 10) || 1) - 1);
"""

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(deck.get("title", "Slides"))}</title>
{fonts}
<style>
{deck_css}
{VIEWER_CSS}
</style>
</head>
<body>
<div id="stage">
{chr(10).join(slides)}
</div>
<div id="bar"></div>
<div id="notes"></div>
<script>{VIEWER_JS}</script>
</body>
</html>
"""

(HERE / "index.html").write_text(page)
print(f"wrote {HERE / 'index.html'} ({len(slides)} slides)")
