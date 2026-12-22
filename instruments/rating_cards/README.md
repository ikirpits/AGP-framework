# Rating cards

Re-rendered images of the ten AGP rating scales and the two session instruction boxes. They are used as Supplementary Figures S1 and S2.

## What these files are

The cards are re-renderings from the questionnaire definitions, not screenshots of a participant session. In the forms, each rating scale was an HTML panel styled by the form, so no original image files exist. The render script takes the panel HTML and the form styling and draws them in a browser at six times screen resolution.

| Item | Status |
|---|---|
| Text of definitions, anchors, notes and instructions | Verified. Identical to [AGP_questionnaire.md](../AGP_questionnaire.md) for all ten criteria (run [check_text.py](source/check_text.py)), and identical for Groups A and B |
| Session 2 styling (colours, layout, counter) | Verified from the Session 2 forms |
| Session 1 styling | Inferred from the available form definitions and the retained card graphics (the agility card deck shows this design). The Session 1 pages could not be displayed, so the agility cards use the Session 2 styling |
| Font | The forms used Arial. These renders use Liberation Sans, which has the same letter widths |
| Historical presentation | Not established day by day. No version history of the forms was available |

Both governance cap rules are kept as administered: the Session 2 instruction box says that an optional element rates 2 at most, and the notes under G2 to G5 say 3 at most, or 4 at most if the element can be tailored away. The manuscript discusses this difference.

## Files

| Folder | Content |
|---|---|
| [cards/](cards/) | One PNG per criterion (card_A1.png to card_G5.png), 1,980 pixels wide |
| [figures/](figures/) | Supplementary Figures S1 and S2 as PNG and PDF (Fig_S1, Fig_S2): three cards on top, two cards and the session's instruction box below |
| [source/](source/) | [scales.py](source/scales.py) (panel HTML), [style.css](source/style.css) (form styling), [render.py](source/render.py) (render script), [check_text.py](source/check_text.py) (text check), [requirements.txt](source/requirements.txt) |

## Regenerating the cards

Run from the top folder of the package:

```
pip install -r instruments/rating_cards/source/requirements.txt
python -m playwright install chromium
python instruments/rating_cards/source/check_text.py
python instruments/rating_cards/source/render.py reproduced/rating_cards
```

The render script writes the ten cards and the two figures to the folder given. To use an installed Chrome instead of the Playwright browser, set the environment variable AGP_CHROME to its path. Small pixel differences can arise from the installed fonts.
