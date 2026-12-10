# Change log: Sample 02, technical architecture to executive decision

**Slide:** "Reporting architecture: current state and target state"
**Audience:** an executive committee that approves funding but does not administer the platform
**The ask:** fund Phases 1 and 2 this quarter
**Data:** synthetic

---

## The problem in one line

A correct, well-drawn architecture diagram answers a question the audience did not ask. The
committee cannot decide anything from tool names. They need the delay, the cost of the delay, and
what they are being asked to approve.

## Changes

| # | Element | Before | After | Why |
|---|---|---|---|---|
| 1 | **Title** | "Reporting architecture: current state and target state" | "Reporting lag: 3 days today, 4 hours by Q3" | A topic titles the subject; an action titles the decision. The audience's question is "how long do I wait for an answer," so that becomes the title. |
| 2 | **Subtitle** | none | "The work is a plumbing change. The reason to fund it is that regulatory answers currently arrive after the deadline they exist to meet." | Names the cost of inaction in one sentence. Without it, "reporting lag" sounds like an inconvenience rather than a compliance exposure. |
| 3 | **Five-box architecture** | source to ingestion to warehouse to serving to consumers, each annotated with tooling | replaced by a three-stage journey: today, Phase 1 and 2, Phase 3 | Topology is an implementation detail. The committee is choosing between two states of the world ("3 days" and "4 hours") and a sequence. Five boxes force them to reconstruct that themselves. |
| 4 | **Tool names in the visible layer** | Kafka Connect, dbt, SCD2, idempotent upserts, schema registry | removed from the body, retained in the appendix | Every one of these is load-bearing for the engineers and irrelevant to the decision. Removing them is a layout decision, not a claim that they do not matter. |
| 5 | **Four dense bullets** | mitigation list covering event-driven ingestion, idempotency, SCD2, and parity thresholds | compressed into the stage descriptions | Four bullets of equal weight give no sense of sequence. The same content as three stages gives the committee a funding decision. |
| 6 | **Phase footer** | "Phase 1: Q1, Phase 2: Q2, Phase 3: Q3, dependent on engineering capacity" | kept as a commitment, restated as the timeline in the title | The sequence and the capacity dependency are real constraints. They are not softened. "By Q3" now sits in the title where it will be quoted back. |
| 7 | **"What does not change" panel** | not present | "Semantic model, access rules, and every published number..." | Pre-empts the objection that actually stops this kind of funding: will my numbers change? Answering it before it is asked is cheaper than answering it in the meeting. |
| 8 | **Decision block** | implied by the bullet list | "Fund Phases 1 and 2 this quarter." | The slide previously described work. It now requests a specific approval, which is the only thing a committee can grant. |
| 9 | **Visual weight** | five outlined boxes with drop shadows, equal emphasis | three filled panels, muted final stage, one accent color | Equal emphasis on five stages hides that Phase 3 is contingent. The muted third panel makes the dependency visible without a footnote. |

## Left deliberately unchanged

| Element | Why it stays |
|---|---|
| **The three-phase sequence and the quarter boundaries** | This is the plan the organization has already committed to. A redesign that quietly re-phased it would be a substantive change disguised as a layout change. |
| **The 99.5% row-level parity threshold over 20 business days** | It is the specific, testable condition for retiring the legacy extracts. Moved to the appendix, not deleted. It is the answer when an engineer asks "how do we know it is safe?" |
| **Snowflake and Power BI as the platform** | The audience is not choosing a vendor. Re-litigating tool choice inside a funding slide would reopen a settled decision. |
| **The architecture diagram, in full** | It is correct and necessary for the engineering review. Its problem was placement, not content, so it is appended rather than discarded. |

## The line I would not cross

Translating for executives is not the same as simplifying until it is untrue. If this deck said
"real-time reporting" it would be false. Four hours is not real time, and the regulatory obligation
is about deadlines, not immediacy. The 4-hour figure is kept exact because it is the number the
committee will hold the program to.

---

*Synthetic content. No client, employer, or public-sector data. See the repository README.*
