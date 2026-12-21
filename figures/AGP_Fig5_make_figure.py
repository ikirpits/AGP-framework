"""Draws manuscript Fig. 5 (GABS rankings) from AGP_Fig5_GABS.xlsx, sheet "Fig5 data".

Usage:
    python figures/AGP_Fig5_make_figure.py figures/AGP_Fig5_GABS.xlsx reproduced/AGP_Fig5_GABS [--strict]

Writes AGP_Fig5_GABS.png (600 dpi), AGP_Fig5_GABS.pdf (fonts embedded) and AGP_Fig5_GABS.svg
(text as vector outlines, so it looks the same without the font installed),
all at 7.4 x 6.4 inches, the physical size of the original figure (1480 x 1280 px at 200 dpi).
The script prints the font files that Matplotlib actually used for regular and bold text.
With --strict it stops with an error unless both are Times New Roman.
Requires openpyxl and matplotlib (see requirements.txt).
"""
import sys
import openpyxl
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

args = [a for a in sys.argv[1:] if not a.startswith('--')]
strict = '--strict' in sys.argv
src, base = args[0], args[1]
for suffix in ('.png', '.pdf', '.svg'):
    if base.lower().endswith(suffix):
        base = base[:-len(suffix)]

plt.rcParams.update({'font.family': 'serif',
                     'font.serif': ['Times New Roman', 'Liberation Serif'],
                     'svg.fonttype': 'path', 'pdf.fonttype': 42})
bad = []
for weight in ('normal', 'bold'):
    used = fm.findfont(fm.FontProperties(family='serif', weight=weight))
    used_name = fm.FontProperties(fname=used).get_name()
    print('Font used (' + weight + '):', used_name, '(' + used + ')')
    if used_name != 'Times New Roman':
        bad.append(weight)
if bad:
    msg = 'Times New Roman (' + ' and '.join(bad) + ') is not installed here, so a substitute was used.'
    if strict:
        sys.exit('ERROR: ' + msg)
    print('WARNING:', msg)

ws = openpyxl.load_workbook(src, data_only=True)['Fig5 data']
rows = [r[:14] for r in ws.iter_rows(min_row=2, max_row=21, values_only=True)]
C = {'Plan-driven': ('#2776d8', '#93bbec', 's'),
     'Agile': ('#ee6a33', '#f7b599', 'o'),
     'Hybrid': ('#1faf7a', '#8fd7bd', 'D')}
W, H, DPI = 1480, 1280, 200          # layout grid of the original figure
fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
ax = fig.add_axes([240 / W, (H - 1145) / H, 1190 / W, (1145 - 30) / H])
ax.set_xlim(1, 5)
ax.set_ylim(-0.582, 19.69)
for x in [1.5, 2, 2.5, 3.5, 4, 4.5, 5]:
    ax.axvline(x, color='#e8e8e8', lw=0.8, zorder=0)
ax.axvline(3.0, color='#bbbbbb', lw=0.9, ls=(0, (4, 3)), zorder=1)
for (m, fam, X, Y, g, rank, lo, hi, rlo, rhi, em, ep, pos, lab) in rows:
    dark, light, mk = C[fam]
    ax.plot([lo, hi], [pos, pos], color=light, lw=3.6, solid_capstyle='butt', zorder=2)
    ax.plot([g], [pos], marker=mk, color=dark, ms=7 if mk != 'D' else 7.5,
            mec='white', mew=0.8, ls='none', zorder=3)
    ax.text(lo - 0.025, pos, f'{lo:.2f}', color=dark, fontsize=10.0, ha='right', va='center')
    ax.text(hi + 0.025, pos, f'{hi:.2f}', color=dark, fontsize=10.0, ha='left', va='center')
    ax.text(hi + 0.242, pos, lab, color='#555555', fontsize=10.6, ha='left', va='center')
ax.set_yticks([r[12] for r in rows])
ax.set_yticklabels([r[0] for r in rows], fontsize=11.8)
ax.set_xticks([1 + 0.5 * i for i in range(9)])
ax.set_xticklabels([f'{1 + 0.5 * i:.1f}' for i in range(9)], fontsize=11.8)
for s in ['top', 'right']:
    ax.spines[s].set_visible(False)
ax.tick_params(length=4, width=0.8)
h = [plt.Line2D([], [], marker=C[k][2], color=C[k][0], ls='none', ms=7.5, mec='white',
                mew=0.8, label=k) for k in ['Plan-driven', 'Agile', 'Hybrid']]
ax.legend(handles=h, loc='lower right', frameon=False, fontsize=11.8, handletextpad=1.2,
          borderaxespad=0.3, labelspacing=0.75)
r = fig.canvas.get_renderer()
t1 = fig.text(0, 0, 'GABS (Governance-Agility Balance Score):', fontsize=10.0, fontweight='bold')
t2 = fig.text(0, 0, ' Harmonic mean of Agility (X) and Governance (Y).', fontsize=10.0)
w1 = t1.get_window_extent(r).width / W
w2 = t2.get_window_extent(r).width / W
cx = (240 + 1190 / 2) / W
y = (H - 1238) / H
x0 = cx - (w1 + w2) / 2
t1.set_position((x0, y)); t2.set_position((x0 + w1, y))
t1.set_va('center'); t2.set_va('center')
import os
os.makedirs(os.path.dirname(base) or '.', exist_ok=True)
fig.savefig(base + '.png', dpi=600)
fig.savefig(base + '.pdf')
fig.savefig(base + '.svg')
print('Written', base + '.png (600 dpi),', base + '.pdf,', base + '.svg')
