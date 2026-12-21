"""Re-render the AGP rating cards from the questionnaire definitions.

Inputs: scales.py (panel HTML of the ten scales and the two session
instruction boxes, as defined in the Jotform forms) and style.css (the
Session 2 form styling). Outputs, written to the folder given as the first
argument (default: rendered):
  card_A1.png ... card_G5.png       single cards, 1980 px wide
  Fig_S1_page1/2.png and .pdf        Supplementary Fig. S1, two pages
  Fig_S2_page1/2.png and .pdf        Supplementary Fig. S2, two pages
Requires: pip install playwright && python -m playwright install chromium
"""
import asyncio, sys
from pathlib import Path
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
ns = {}
exec((HERE / 'scales.py').read_text(encoding='utf-8'), ns)
S, INTRO1, INTRO2 = ns['S'], ns['INTRO1'], ns['INTRO2']
CSS = (HERE / 'style.css').read_text(encoding='utf-8')
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'rendered'); OUT.mkdir(parents=True, exist_ok=True)

def page(body, cols):
    return ('<html><head><meta charset="utf-8"><style>' + CSS +
            ' body{margin:0;padding:4px;background:#fff}'
            f' .grid{{display:inline-grid;grid-template-columns:repeat({cols},330px);gap:14px;align-items:start}}'
            ' .grid .agpm-intro{width:330px;box-sizing:border-box;margin:0}'
            '</style></head><body>' + body + '</body></html>')

def num(h, n):
    return h.replace('<div class="agpm-scale">', f'<div class="agpm-scale" data-n="{n}/5">', 1)

async def shot(pg, html, sel, png, pdf=None):
    await pg.set_content(html)
    el = await pg.query_selector(sel)
    await el.screenshot(path=str(png))
    if pdf:
        bb = await el.bounding_box()
        await pg.pdf(path=str(pdf), width=f'{int(bb["width"]) + 10}px',
                     height=f'{int(bb["height"]) + 10}px', print_background=True,
                     margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
    return await el.bounding_box()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': __import__('os').environ['AGP_CHROME']} if __import__('os').environ.get('AGP_CHROME') else {}))
        ctx = await b.new_context(device_scale_factor=6, viewport={'width': 1100, 'height': 1000})
        pg = await ctx.new_page()
        for c, h in S.items():
            await shot(pg, page(num(h, int(c[1])), 1), '.agpm-scale', OUT / f'card_{c}.png')
        for fig, keys, intro in [('S1', ['A1', 'A2', 'A3', 'A4', 'A5'], INTRO1),
                                 ('S2', ['G1', 'G2', 'G3', 'G4', 'G5'], INTRO2)]:
            cards = [num(S[k], i + 1) for i, k in enumerate(keys)]
            for n, items in [(1, cards[:4]), (2, [cards[4], intro])]:
                bb = await shot(pg, page('<div class="grid">' + ''.join(items) + '</div>', 2), '.grid',
                                OUT / f'Fig_{fig}_page{n}.png', OUT / f'Fig_{fig}_page{n}.pdf')
                print(f'Fig_{fig}_page{n}: {bb["width"]:.0f} x {bb["height"]:.0f} CSS px')
        await b.close()

asyncio.run(main())
