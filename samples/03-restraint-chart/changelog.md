# Change log: Sample 03, the case for restraint

**Slide:** "Quarter to date by office"
**Audience:** an operations leadership meeting
**The ask:** which offices need a corrective action plan
**Data:** synthetic

---

## The point of this sample

The other two samples show what I change. This one shows what I do not.

This chart was already correct. The bars are accurate, the scale is honest, the categories are in a
sensible order, and the labels are legible. A designer under pressure to demonstrate value reworks a
chart like this, re-sorting it, recoloring it, adding a target line, or switching it to a bar chart,
and makes it worse while claiming an improvement.

The chart is **byte-for-byte unchanged**. You can verify it:
[`verify_unchanged.py`](verify_unchanged.py) crops the chart region from both renders and asserts the
pixels are identical.

What was wrong was everything around the chart.

## Changes

| # | Element | Before | After | Why |
|---|---|---|---|---|
| 1 | **Title** | "Quarter to date by office" | "Two offices sit below the 90% standard and need a corrective plan" | The title currently used states the period of time, which is already known by the audience. The message of the finding must be on the title. |
| 2 | **The finding's location** | Second sentence of a body bullet. | The title. | This was already correct on the slide, but it was buried in the second sentence of a bullet, effectively invisible. |
| 3 | **Quantification** | "below 90 percent" | "86.0% · 4.0 pts short" and "83.6% · 6.4 pts short" | How large the gap is would determine the severity of the recovery action. Readers had to do the math to figure out how big the gaps were. |
| 4 | **Standard's scope** | Implied | "Standard applied to all five offices for the quarter." | Stops the argument that the standard was applied unfairly. It removes one line of argument they could use. |
| 5 | **Decision block** | None | "Issue corrective action plans for Riverside and Westbrook; no change for the other three." | The slide used to describe a situation. It now resolves it by naming the action being asked for. |
| 6 | **Body bullets** | Two sentences restating the chart. | Finding moved into the title. The gaps go in the annotation panel. | Having the finding as the title and then again as bullet points is redundant, so the bullets went. |
| 7 | **Annotation panel** | None | Right-hand panel with the two failing offices and their gaps. | Places the number beside the bar's name, so the reader does not have to match bar to label. |

## Left deliberately unchanged, and why each one was tempting

| Element | The temptation | Why it stays |
|---|---|---|
| **The chart itself** | Recreate with sample 01 and 02's style. | It's in that style now. Styling it further would be style for the sake of it, and the comparison above is there to show we did not change it. |
| **Bar chart, not horizontal bar** | Horizontal bars read better when the office names are long. | The names are brief, so a horizontal bar chart would waste space without making anything easier to read. |
| **Category order** | Sort it descending, with the failing offices first. | Reordering would destroy the only structure here, and the reader would have to hunt for each office by name. The failing two are called out in the panel. |
| **No axis labels or gridlines** | Add a y-axis so the scale is explicit. | Each bar already states its value, so an axis would be repetitive clutter. The scale starts at zero, so nothing is exaggerated. |
| **No 90% reference line** | Draw the standard so "below" is visible. | Stating the gap in percentage points is more explicit than drawing a line at 90 and asking the reader to measure against it. |
| **Same five offices, same quarter** | Trim it to the two that matter. | To show the other three comply, we have to show the standard was applied to all five. Leaving them off would prompt the question "what about the others?" and the slide already answers it. |
| **Color** | Color the two failing bars red. | Most business slides use color for emphasis. It does not help colorblind or visually impaired readers, and it makes the chart carry an argument the title should make. The annotation panel does the emphasis work. |

## What I would change if the audience changed

If this went to a working session with the two offices rather than to leadership, I would invert it:
drop the other three offices, add their monthly trend, and open with the gap rather than the
standard. Same data, different decision, different slide. Restraint is not "change less." It is
changing only what the decision requires.

---

*Synthetic content. No client, employer, or public-sector data. See the repository README.*
