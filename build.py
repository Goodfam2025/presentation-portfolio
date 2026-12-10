#!/usr/bin/env python3
"""Build before/after slide pairs for the presentation portfolio.

Each sample is a single slide in two states:

    samples/<name>/before.pptx   the slide as it arrived
    samples/<name>/after.pptx    the reconstruction

Everything is generated, so the repository is reproducible. All example content
is synthetic. No employer, client, or public-sector data appears anywhere.

Run:  .venv/bin/python build.py
"""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parent

# ---------------------------------------------------------------- palette
INK = RGBColor(0x1A, 0x1A, 0x1A)
BODY = RGBColor(0x33, 0x38, 0x40)
MUTED = RGBColor(0x6B, 0x72, 0x7C)
ACCENT = RGBColor(0x1B, 0x5E, 0x8C)
ACCENT_SOFT = RGBColor(0xE8, 0xF0, 0xF6)
RULE = RGBColor(0xD5, 0xDA, 0xE0)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
# deliberately dated defaults, used only in the "before" decks
LEGACY_BLUE = RGBColor(0x44, 0x72, 0xC4)
LEGACY_BAND = RGBColor(0xD9, 0xE2, 0xF3)

BODY_FONT = "Arial"
W, H = Inches(13.333), Inches(7.5)


def new_deck() -> Presentation:
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    return prs


def blank(prs: Presentation):
    return prs.slides.add_slide(prs.slide_layouts[6])


def textbox(slide, left, top, width, height, *, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    return tf


def para(tf, text, *, size, bold=False, color=INK, font=BODY_FONT,
         space_after=0, space_before=0, line=1.0, caps=False, first=False,
         align=PP_ALIGN.LEFT):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    p.space_before = Pt(space_before)
    p.line_spacing = line
    run = p.add_run()
    run.text = text.upper() if caps else text
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.name = font
    f.color.rgb = color
    return p


def rule_line(slide, left, top, width, color=RULE, weight=Pt(0.75)):
    shape = slide.shapes.add_shape(1, left, top, width, Emu(int(weight)))
    shape.line.fill.background()
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    return shape


def filled_rect(slide, left, top, width, height, color):
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.line.fill.background()
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    return shape


# ---------------------------------------------------------------- tables
def table(slide, rows, left, top, width, col_widths, *, header_row=True,
          legacy=False, row_height=Inches(0.34), font_size=11):
    shape = slide.shapes.add_table(
        len(rows), len(rows[0]), left, top, width, row_height * len(rows)
    )
    tbl = shape.table
    for i, w in enumerate(col_widths):
        tbl.columns[i].width = w
    for r, row in enumerate(rows):
        tbl.rows[r].height = row_height
        for c, value in enumerate(row):
            cell = tbl.cell(r, c)
            cell.text = ""
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.02)
            cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if c > 0 else PP_ALIGN.LEFT
            run = p.add_run()
            run.text = str(value)
            f = run.font
            f.name = BODY_FONT
            f.size = Pt(font_size)
            cell.fill.solid()
            if legacy:
                if r == 0 and header_row:
                    f.bold = True
                    f.color.rgb = WHITE
                    cell.fill.fore_color.rgb = LEGACY_BLUE
                else:
                    f.color.rgb = INK
                    cell.fill.fore_color.rgb = (
                        LEGACY_BAND if (r % 2 == 1 and header_row) else WHITE
                    )
            else:
                if r == 0 and header_row:
                    f.bold = True
                    f.color.rgb = MUTED
                    f.size = Pt(font_size - 1)
                    cell.fill.fore_color.rgb = WHITE
                else:
                    f.color.rgb = INK
                    cell.fill.fore_color.rgb = WHITE
    return tbl


def style_chart(chart, *, accent=ACCENT, max_value=None, label_size=10):
    chart.has_legend = False
    chart.has_title = False
    plot = chart.plots[0]
    plot.gap_width = 55
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.font.size = Pt(label_size)
    dl.font.name = BODY_FONT
    dl.font.bold = True
    dl.font.color.rgb = INK
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    series = plot.series[0]
    series.format.fill.solid()
    series.format.fill.fore_color.rgb = accent
    chart.value_axis.has_major_gridlines = False
    chart.value_axis.visible = False
    if max_value:
        chart.value_axis.maximum_scale = max_value
    chart.value_axis.minimum_scale = 0
    chart.category_axis.format.line.color.rgb = RULE
    chart.category_axis.tick_labels.font.size = Pt(label_size)
    chart.category_axis.tick_labels.font.name = BODY_FONT
    chart.category_axis.tick_labels.font.color.rgb = BODY


# ================================================================ sample 01
def sample_01_before(path: Path) -> None:
    prs = new_deck()
    s = blank(prs)
    tf = textbox(s, Inches(0.5), Inches(0.35), Inches(12.3), Inches(0.9))
    para(tf, "September: faster decisions since triage", size=22, bold=True, first=True)

    rows = [
        ["Month of filing", "Median days, filing to decision", "Decided within standard"],
        ["July", "17", "89.1%"],
        ["August", "18", "88.5%"],
        ["September", "14", "92.2%"],
    ]
    table(s, rows, Inches(0.5), Inches(1.45), Inches(9.4),
          [Inches(2.4), Inches(3.6), Inches(3.4)], legacy=True,
          row_height=Inches(0.42))

    tf = textbox(s, Inches(0.5), Inches(3.9), Inches(12.2), Inches(2.6))
    para(tf, "Triage went live in all five offices on 2 September.", size=12, first=True, space_after=6)
    para(tf, "Median time to decision is down 4 days on August.", size=12, space_after=6)
    para(tf, "September has the best share decided within standard this quarter.", size=12, space_after=6)
    para(tf, "We suggest the Q3 return cover note credits the intake triage team.",
         size=12, space_after=6)

    tf = textbox(s, Inches(0.5), Inches(6.9), Inches(12.2), Inches(0.4))
    para(tf, "Source: eligibility system decisions report, 15 October 2025; applications "
             "received by office.", size=8, color=MUTED, first=True)
    prs.save(path)


def sample_01_after(path: Path) -> None:
    prs = new_deck()
    s = blank(prs)

    tf = textbox(s, Inches(0.75), Inches(0.55), Inches(11.8), Inches(0.3))
    para(tf, "Operations update  ·  September 2025", size=10, color=MUTED, caps=True, first=True)

    tf = textbox(s, Inches(0.75), Inches(0.95), Inches(11.2), Inches(1.5))
    para(tf, "Decisions are 4 days faster than August", size=34, bold=True, line=0.95, first=True)
    para(tf, "September also has the quarter's best on-time share. Whether triage caused "
             "either is not yet established.", size=14, color=BODY, space_before=10, line=1.2)

    # left: the table, stripped to what carries the argument
    rows = [
        ["Month", "Median days", "Within standard"],
        ["July", "17", "89.1%"],
        ["August", "18", "88.5%"],
        ["September", "14", "92.2%"],
    ]
    table(s, rows, Inches(0.75), Inches(2.9), Inches(6.2),
          [Inches(1.8), Inches(2.2), Inches(2.2)], row_height=Inches(0.42))
    rule_line(s, Inches(0.75), Inches(2.9), Inches(6.2), color=INK, weight=Pt(1.25))

    # right: the claim we can and cannot make
    filled_rect(s, Inches(7.4), Inches(2.9), Inches(0.05), Inches(1.75), ACCENT)
    tf = textbox(s, Inches(7.75), Inches(2.9), Inches(4.8), Inches(1.8))
    para(tf, "What this supports", size=10, color=MUTED, caps=True, first=True, space_after=6)
    para(tf, "A description of the change, not a cause.", size=13, color=INK, line=1.2, space_after=8)
    para(tf, "Three months, one launch date, no comparison group. Credit triage once "
             "October shows the gain holding without a similar step elsewhere.",
         size=11, color=BODY, line=1.25)

    # bottom: the decision being asked for
    rule_line(s, Inches(0.75), Inches(5.15), Inches(11.83))
    tf = textbox(s, Inches(0.75), Inches(5.35), Inches(11.8), Inches(1.0))
    para(tf, "Decision requested", size=10, color=MUTED, caps=True, first=True, space_after=5)
    para(tf, "Approve a descriptive cover note for the Q3 return. Hold the attribution "
             "claim until the October extract.", size=15, color=INK, line=1.15)

    tf = textbox(s, Inches(0.75), Inches(6.85), Inches(11.8), Inches(0.4))
    para(tf, "Source: eligibility system decisions report, 15 October 2025. Synthetic data.",
         size=8, color=MUTED, first=True)
    prs.save(path)


# ================================================================ sample 02
def sample_02_before(path: Path) -> None:
    prs = new_deck()
    s = blank(prs)
    tf = textbox(s, Inches(0.5), Inches(0.35), Inches(12.3), Inches(0.8))
    para(tf, "Reporting architecture: current state and target state",
         size=20, bold=True, first=True)

    boxes = [
        ("Source systems (6)", 0.5, "Batch extracts, nightly T+1,\nSFTP + flat files"),
        ("Ingestion layer", 3.05, "Kafka Connect, idempotent\nupserts, schema registry"),
        ("Warehouse", 5.6, "Snowflake, ELT via dbt,\nSCD2 dimensions"),
        ("Serving layer", 8.15, "Power BI semantic model,\nrow-level security"),
        ("Consumers", 10.7, "Exec dashboards,\nregulatory returns"),
    ]
    for title, left_in, detail in boxes:
        left = Inches(left_in)
        shape = s.shapes.add_shape(1, left, Inches(1.6), Inches(2.15), Inches(1.1))
        shape.line.color.rgb = LEGACY_BLUE
        shape.line.width = Pt(1)
        shape.fill.solid()
        shape.fill.fore_color.rgb = WHITE
        tf = shape.text_frame
        tf.word_wrap = True
        para(tf, title, size=10, bold=True, color=LEGACY_BLUE, first=True, align=PP_ALIGN.CENTER)
        tf2 = textbox(s, left, Inches(2.8), Inches(2.15), Inches(0.9))
        para(tf2, detail, size=8, color=MUTED, first=True, align=PP_ALIGN.CENTER)

    tf = textbox(s, Inches(0.6), Inches(3.9), Inches(12.2), Inches(2.2))
    para(tf, "•  Move from nightly batch to event-driven ingestion to reduce T+1 latency",
         size=11, first=True, space_after=4)
    para(tf, "•  Introduce idempotent upserts and a schema registry to decouple producer "
             "and consumer contracts", size=11, space_after=4)
    para(tf, "•  Implement SCD2 on dimensions to preserve point-in-time regulatory "
             "reproducibility", size=11, space_after=4)
    para(tf, "•  Retire legacy SFTP extracts once dual-run parity thresholds are met "
             "(≥99.5% row-level match over 20 business days)", size=11, space_after=4)

    tf = textbox(s, Inches(0.6), Inches(6.4), Inches(12.2), Inches(0.6))
    para(tf, "Phase 1: Q1  ·  Phase 2: Q2  ·  Phase 3: Q3, dependent on platform "
             "engineering capacity allocation.", size=9, color=MUTED, first=True)
    prs.save(path)


def sample_02_after(path: Path) -> None:
    prs = new_deck()
    s = blank(prs)

    tf = textbox(s, Inches(0.75), Inches(0.55), Inches(11.8), Inches(0.3))
    para(tf, "Data platform  ·  decision paper", size=10, color=MUTED, caps=True, first=True)

    tf = textbox(s, Inches(0.75), Inches(0.95), Inches(11.4), Inches(1.6))
    para(tf, "Reporting lag: 3 days today, 4 hours by Q3", size=34, bold=True,
         line=0.95, first=True)
    para(tf, "The work is a plumbing change. The reason to fund it is that regulatory "
             "answers currently arrive after the deadline they exist to meet.",
         size=14, color=BODY, space_before=10, line=1.2)

    # three-stage plain-language flow
    stages = [
        ("Today", "Nightly file drop", "Answers arrive 3 days late"),
        ("Phase 1 and 2", "Live feed, one source of truth", "Same-day answers, audit trail kept"),
        ("Phase 3", "Old file drops retired", "One system, no double entry"),
    ]
    left = Inches(0.75)
    for i, (kicker, headline, detail) in enumerate(stages):
        x = left + Inches(i * 4.05)
        fill = ACCENT_SOFT if i < 2 else RGBColor(0xF6, 0xF7, 0xF9)
        filled_rect(s, x, Inches(2.95), Inches(3.7), Inches(1.85), fill)
        tf = textbox(s, x + Inches(0.28), Inches(3.15), Inches(3.15), Inches(1.5))
        para(tf, kicker, size=10, color=ACCENT if i < 2 else MUTED, caps=True,
             first=True, space_after=7)
        para(tf, headline, size=14, bold=True, color=INK, line=1.1, space_after=7)
        para(tf, detail, size=11, color=BODY, line=1.2)

    rule_line(s, Inches(0.75), Inches(5.2), Inches(11.83))
    tf = textbox(s, Inches(0.75), Inches(5.4), Inches(5.6), Inches(1.3))
    para(tf, "Decision requested", size=10, color=MUTED, caps=True, first=True, space_after=5)
    para(tf, "Fund Phases 1 and 2 this quarter.", size=15, color=INK, line=1.15)

    tf = textbox(s, Inches(6.6), Inches(5.4), Inches(5.9), Inches(1.3))
    para(tf, "What does not change", size=10, color=MUTED, caps=True, first=True, space_after=5)
    para(tf, "Semantic model, access rules, and every published number. Outputs are "
             "identical; only their arrival time moves.", size=12, color=BODY, line=1.2)

    tf = textbox(s, Inches(0.75), Inches(6.85), Inches(11.8), Inches(0.4))
    para(tf, "Synthetic example. Technical detail held in the appendix.", size=8,
         color=MUTED, first=True)
    prs.save(path)


# ================================================================ sample 03
def _office_chart(slide):
    data = CategoryChartData()
    data.categories = ["Northgate", "Riverside", "Millbrook", "Eastfield", "Westbrook"]
    data.add_series("Decided within standard", (92.8, 86.0, 90.2, 96.0, 83.6))
    gf = slide.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.75), Inches(2.0),
        Inches(8.0), Inches(3.7), data
    )
    style_chart(gf.chart, max_value=100)
    return gf.chart


def sample_03_before(path: Path) -> None:
    prs = new_deck()
    s = blank(prs)
    tf = textbox(s, Inches(0.5), Inches(0.35), Inches(12.3), Inches(0.8))
    para(tf, "Quarter to date by office", size=22, bold=True, first=True)

    chart = _office_chart(s)
    # the "before" chart is unchanged on purpose: values, geometry, labels, color.
    # Only the title and the annotation around it are wrong.

    tf = textbox(s, Inches(0.5), Inches(5.7), Inches(12.2), Inches(1.5))
    para(tf, "Riverside and Westbrook remain below 90 percent and will need corrective "
             "action plans.", size=12, first=True, space_after=6)
    para(tf, "The other offices are clear of the standard.", size=12, space_after=6)
    para(tf, "Source: eligibility system decisions report, 15 October 2025.",
         size=9, color=MUTED, space_after=6)
    prs.save(path)


def sample_03_after(path: Path) -> None:
    prs = new_deck()
    s = blank(prs)

    tf = textbox(s, Inches(0.75), Inches(0.55), Inches(11.8), Inches(0.3))
    para(tf, "Operations update  ·  Q3 2025", size=10, color=MUTED, caps=True, first=True)

    tf = textbox(s, Inches(0.75), Inches(0.95), Inches(11.4), Inches(0.9))
    para(tf, "Two offices sit below the 90% standard and need a corrective plan",
         size=28, bold=True, line=0.95, first=True)

    # identical chart geometry and identical values, deliberately unchanged
    _office_chart(s)

    tf = textbox(s, Inches(9.1), Inches(2.1), Inches(3.4), Inches(3.4))
    para(tf, "Riverside", size=11, color=MUTED, caps=True, first=True, space_after=2)
    para(tf, "86.0%  ·  4.0 pts short", size=15, bold=True, color=INK, space_after=16)
    para(tf, "Westbrook", size=11, color=MUTED, caps=True, space_after=2)
    para(tf, "83.6%  ·  6.4 pts short", size=15, bold=True, color=INK, space_after=16)
    para(tf, "Standard applied to all five offices for the quarter.",
         size=11, color=BODY, line=1.2)

    rule_line(s, Inches(0.75), Inches(6.0), Inches(11.83))
    tf = textbox(s, Inches(0.75), Inches(6.2), Inches(11.8), Inches(0.9))
    para(tf, "Decision requested", size=10, color=MUTED, caps=True, first=True, space_after=4)
    para(tf, "Issue corrective action plans for Riverside and Westbrook; no change for the "
             "other three.", size=14, color=INK, line=1.15)

    tf = textbox(s, Inches(0.75), Inches(7.05), Inches(11.8), Inches(0.3))
    para(tf, "Source: eligibility system decisions report, 15 October 2025. Synthetic data.",
         size=8, color=MUTED, first=True)
    prs.save(path)


# ================================================================ main
SAMPLES = {
    "01-ops-readout-table": (sample_01_before, sample_01_after),
    "02-technical-to-executive": (sample_02_before, sample_02_after),
    "03-restraint-chart": (sample_03_before, sample_03_after),
}


def stamp(path, title: str) -> None:
    """Replace the template's document properties with the author's own."""
    prs = Presentation(path)
    cp = prs.core_properties
    cp.author = "Adam Goodman"
    cp.last_modified_by = "Adam Goodman"
    cp.title = title
    cp.subject = ""
    cp.comments = ""
    cp.category = ""
    cp.keywords = ""
    cp.revision = 1
    prs.save(path)


def main() -> int:
    for name, (before, after) in SAMPLES.items():
        out = ROOT / "samples" / name
        out.mkdir(parents=True, exist_ok=True)
        before(out / "before.pptx")
        after(out / "after.pptx")
        stamp(out / "before.pptx", f"{name} - before")
        stamp(out / "after.pptx", f"{name} - after")
        print(f"built {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
