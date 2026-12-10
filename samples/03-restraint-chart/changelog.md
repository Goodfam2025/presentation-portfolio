# Change log — Sample 03: the case for restraint

**Slide:** "Quarter to date by office"
**Audience:** an operations leadership meeting
**The ask:** which offices need a corrective action plan
**Data:** synthetic

---

## The point of this sample

The other two samples show what I change. This one shows what I **don't**.

This chart was already correct. The bars are accurate, the scale is honest, the categories are
in a sensible order, and the labels are legible. A designer under pressure to demonstrate value
reworks a chart like this — re-sorts it, re-colours it, adds a target line, switches it to a
bar chart — and makes it worse while claiming an improvement.

The chart is **byte-for-byte unchanged**. You can verify it:
[`verify_unchanged.py`](verify_unchanged.py) crops the chart region from both renders and
asserts the pixels are identical.

What was wrong was everything *around* the chart.

## Changes

| # | Element | Before | After | Why |
|---|---|---|---|---|
| 1 | **Title** | "Quarter to date by office" | "Two offices sit below the 90% standard and need a corrective plan" | The original title names the category of information. The audience already knows what quarter it is. The title has to carry the finding, because that is what gets read, quoted, and forwarded. |
| 2 | **The finding's location** | second sentence of a body bullet | the title | The actual message was the least prominent thing on the slide. It was correct and it was invisible. |
| 3 | **Quantification** | "below 90 percent" | "86.0% · 4.0 pts short" and "83.6% · 6.4 pts short" | How far below determines how hard the corrective plan has to be. The gaps were computable but not computed, so the reader had to do arithmetic to size the problem. |
| 4 | **Standard's scope** | implied | "Standard applied to all five offices for the quarter." | Pre-empts the predictable objection that the standard was applied selectively. One line removes a whole line of argument. |
| 5 | **Decision block** | none | "Issue corrective action plans for Riverside and Westbrook; no change for the other three." | The slide described a situation. It now resolves one. |
| 6 | **Body bullets** | two sentences restating the chart | removed; the finding moved to the title, the gaps to the annotation | Once the finding is the title, the bullets are a second copy of it. |
| 7 | **Annotation panel** | none | right-hand panel with the two failing offices and their gaps | Puts the number next to the name so the reader does not have to match bar to label. |

## Left deliberately unchanged — and why each one was tempting

| Element | The temptation | Why it stays |
|---|---|---|
| **The chart itself** | Rebuild it in the "good" style used in samples 01 and 02 | It is already using that style. Changing it would be styling for its own sake, and the diff test above exists to prove it was not touched. |
| **Bar chart, not horizontal bar** | Horizontal bars read better with long office names | These names are one word each. Horizontal would waste horizontal space for no gain. |
| **Category order** | Sort descending — failing offices first | Sorting destroys the only structure in the data: these are offices, and the reader knows them by name. Reordering forces them to re-find each office. The failing two are called out in the panel instead. |
| **No axis labels or gridlines** | Add a y-axis so the scale is explicit | Values are labelled on every bar. An axis would be a second, coarser copy of the same information. The scale starts at zero, so nothing is exaggerated. |
| **No 90% reference line** | Draw the standard so "below" is visible | With values spanning 83.6–96, a line at 90 sits among the bars and adds clutter to make one comparison. The gap in percentage points states it numerically, which is more precise than a line. |
| **Same five offices, same quarter** | Trim to the two that matter | The reader needs to know the other three are fine, and that the standard was applied to all five. Removing them causes the question "what about the others?" and the slide has already answered it. |
| **Colour** | Colour the two failing bars red | Emphasis by hue is the most over-used device in business slides, it fails in greyscale and for colour-blind readers, and it makes the *chart* carry an argument that the title already makes. The annotation panel does the emphasis work. |

## What I would change if the audience changed

If this went to a working session with the two offices rather than to leadership, I would invert
it: drop the other three offices, add their monthly trend, and open with the gap rather than the
standard. Same data, different decision, different slide. Restraint is not "change less" — it is
changing only what the decision requires.

---

*Synthetic content. No client, employer, or public-sector data. See the repository README.*
