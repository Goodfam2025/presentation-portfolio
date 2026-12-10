# Presentation Reconstruction: Work Samples

Three slides, each shown as it arrived and after reconstruction, with the change log that
justifies every edit and every deliberate non-edit.

**Adam Goodman** · [LinkedIn](https://linkedin.com/in/a-goodman-ne)
· [Data portfolio](https://github.com/Goodfam2025/data-portfolio)
· [Technical writing](https://analytics.fixelsmith.com)

---

## What this is

Reconstructing an executive slide is not a styling exercise. It is an argument about what the
slide is for: who decides, what they are deciding, and what the data actually supports.

Most of the value is subtraction. Most of the risk is changing something that was already correct.
These samples show both.

Each sample folder contains:

| File | What it is |
|---|---|
| `before.pptx` | The slide as it was received, rebuilt here rather than copied from anyone's deck. |
| `after.pptx` | The reconstruction, saved as a real PowerPoint file so it can be opened and checked. |
| `before.png` / `after.png` | Renders of both slides, so the work can be reviewed without opening PowerPoint. |
| `changelog.md` | Reasons for the edits made and why some elements of the slide were left unchanged. |

---

## Sample 01: The ops readout table

The slide asserts a cause ("faster decisions **since triage**") from a three-month before/after
with no comparison group, then asks a Director to put that claim in a signed document.

| Before | After |
|---|---|
| ![before](samples/01-ops-readout-table/before.png) | ![after](samples/01-ops-readout-table/after.png) |

**What changed:** a topic title became an action title that states the measured change without
claiming a cause; three bullets that restated the table were removed; the recommendation became an
explicit decision block; the table lost its default Office styling.

**What did not:** every figure. Three months, six values, unchanged.

[Full change log](samples/01-ops-readout-table/changelog.md)

---

## Sample 02: Technical architecture to executive decision

A correct, well-drawn architecture diagram answering a question the committee did not ask. Tool
names where the audience needs a delay figure and a funding decision.

| Before | After |
|---|---|
| ![before](samples/02-technical-to-executive/before.png) | ![after](samples/02-technical-to-executive/after.png) |

**What changed:** the title became the outcome ("3 days today, 4 hours by Q3"); five topology
boxes became a three-stage journey; jargon moved to an appendix rather than being deleted; a
"what does not change" panel pre-empts the objection that usually stops funding.

**What did not:** the phase sequence, the quarter commitments, and the 99.5% parity threshold. The
technical claims are relocated, not softened.

[Full change log](samples/02-technical-to-executive/changelog.md)

---

## Sample 03: The case for restraint

The chart was already correct. The title was not, and the finding was buried in the second
sentence of a bullet.

| Before | After |
|---|---|
| ![before](samples/03-restraint-chart/before.png) | ![after](samples/03-restraint-chart/after.png) |

**What changed:** the title carries the finding; the gaps to the standard are quantified
("86.0% · 4.0 pts short"); a decision line resolves the slide.

**What did not:** the chart. Byte for byte. The change log lists six tempting redesigns and why
each would have made it worse, including re-sorting, a 90% reference line, and color-coding the
failures.

This is verifiable, not asserted:

```bash
.venv/bin/python samples/03-restraint-chart/verify_unchanged.py
# PASS: chart region is pixel-identical across 780x360 px
```

[Full change log](samples/03-restraint-chart/changelog.md)

---

## The method

Six questions, in this order, before touching anything:

1. **Who decides, and what are they deciding?** If the answer is not a specific approval, the
   slide is not finished.
2. **What is the one sentence they must leave with?** That sentence becomes the title.
3. **Does the title state a finding or a topic?** Topics get skimmed. Findings get acted on.
4. **What does the data support, and where does the claim exceed it?** This is the one that
   protects the person signing.
5. **What can go without losing the argument?** Usually a third of the slide.
6. **What must not change, and can I defend why?** The hardest question, and the one most decks
   skip.

## Rebuilding these files

Everything here is generated, so the samples are reproducible rather than screenshots of something
that no longer exists.

```bash
python3 -m venv .venv
.venv/bin/pip install python-pptx pillow
.venv/bin/python build.py

# optional: render previews
soffice --headless --convert-to png --outdir samples/01-ops-readout-table \
  samples/01-ops-readout-table/*.pptx
```

## A note on the content

Every slide here is synthetic and written for this repository. No client deck, employer file,
customer name, or figure from any real engagement appears anywhere in it. The examples are
realistic because they come from the ordinary failure modes of business decks, not because they
reproduce anyone's material: a causal claim standing on a before/after, a technical diagram
presented to the wrong audience, a correct chart with an invisible finding.

## Related

- [Data portfolio](https://github.com/Goodfam2025/data-portfolio): five analytics case studies with
  runnable SQL on synthetic data
- [Technical writing](https://analytics.fixelsmith.com): SQL, fraud detection, public-sector
  analytics
