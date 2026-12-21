"""Check that the text of the re-rendered cards equals the questionnaire text.

Compares, for each of the ten criteria, the definition, the five anchors and
the note under the scale in scales.py with instruments/AGP_questionnaire.md.
Run from the top folder of the package:
  python instruments/rating_cards/source/check_text.py
"""
import html, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = (HERE.parent.parent / 'AGP_questionnaire.md').read_text(encoding='utf-8')
ns = {}
exec((HERE / 'scales.py').read_text(encoding='utf-8'), ns)

def clean(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s).strip()

def questionnaire(code):
    sec = re.search(r'### %s [^\n]*\n(.*?)(?=\n### |\Z)' % code, Q, re.S).group(1)
    lines = [l.strip() for l in sec.strip().splitlines() if l.strip()]
    definition = lines[0]
    anchors = [re.sub(r'^- \d: ', '', l) for l in lines if re.match(r'^- \d: ', l)]
    note = [l.split(':', 1)[1].strip() for l in lines if l.startswith('Note shown to raters:')]
    return definition, anchors, note[0] if note else ''

bad = 0
for code, h in ns['S'].items():
    d, a, n = questionnaire(code)
    text = clean(h)
    items = [d] + a + [n]
    missing = [i for i in items if i and i not in text]
    print(f'{code}: {len(items) - len(missing)} of {len(items)} items match' + ('' if not missing else f', missing: {missing}'))
    bad += len(missing)
print('All items match' if bad == 0 else f'{bad} items do not match')
raise SystemExit(1 if bad else 0)
