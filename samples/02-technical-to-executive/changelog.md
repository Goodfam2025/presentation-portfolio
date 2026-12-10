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
| 1 | **Title** | "Reporting architecture: current state and target state" | "Reporting lag: 3 days today, 4 hours by Q3" | A title that names the topic tells you what the slide is about. This one should answer "how long do I wait for an answer," because that is the first question the reader has. |
| 2 | **Subtitle** | None | "The work is a plumbing change. The reason to fund it is that regulatory answers currently arrive after the deadline they exist to meet." | This statement explains the risk of not complying with the policy. 'Reporting lag' sounds benign but as described, it leaves the company open to compliance risks. |
| 3 | **Five-box architecture** | From source to ingestion to warehouse to serving, to consumption. Tooling should be annotated on each stage. | Replaced with three stages: today, Phase 1 and 2, Phase 3. | Five boxes would force them to work out the sequence and the timing themselves, which is work they should not have to do in a funding meeting. |
| 4 | **Tool names in the visible layer** | Kafka Connect, dbt, SCD2, idempotent upserts, schema registry | Removed from the body, retained in the appendix. | Although these items are crucial to understand the solution, for the committee making this decision, they are completely unnecessary. Removing them does not mean we don't care about them. |
| 5 | **Four dense bullets** | Mitigation list covering event-driven ingestion, idempotency, SCD2 and parity thresholds. | Compressed into the three stage descriptions. | Rewritten as three stages, the same content gives the committee something concrete to fund, in an order they can follow. |
| 6 | **Phase footer** | "Phase 1: Q1, Phase 2: Q2, Phase 3: Q3, dependent on engineering capacity" | Kept as a commitment, restated as the timeline in the title. | The sequence and the capacity dependency are real constraints, not softened. "By Q3" now sits in the title, where it will be quoted back. |
| 7 | **"What does not change" panel** | Not present | "Semantic model, access rules, and every published number..." | Addresses in advance the concern that people have in this type of situation 'will this change what is reported?' Answering this first saves time during the presentation. |
| 8 | **Decision block** | Implied by the bullet list. | "Fund Phases 1 and 2 this quarter." | Previously the slide was describing the work. This has been updated to request the approval the committee would need to grant. |
| 9 | **Visual weight** | Five outlined boxes with drop shadows, equal emphasis. | Three filled panels, muted final stage, one accent color. | Describing each of the five stages equally may distract from Phase 3 being conditional. The third panel being greyed out shows the dependency without a footnote. |

## Left deliberately unchanged

| Element | Why it stays |
|---|---|
| **The three-phase sequence and the quarter boundaries** | This is what the organization is committed to. If we redesigned this and re-phased it quietly, that would change things dramatically and go beyond layout change. |
| **The 99.5% row-level parity threshold over 20 business days** | These are the criteria for retiring the legacy extracts. Moved to the appendix. This answers "how do we know it is safe?" |
| **Snowflake and Power BI as the platform** | The purpose of this presentation is not to select a vendor, so discussing reasons for using specific software over another is not necessary. |
| **The architecture diagram, in full** | The engineering review needs it. Its problem was placement, not content, so it moved to the appendix. |

## The line I would not cross

Translating for executives is not the same as simplifying until it is untrue. If this deck said
"real-time reporting" it would be false. Four hours is not real time, and the regulatory obligation
is about deadlines, not immediacy. The 4-hour figure is kept exact because it is the number the
committee will hold the program to.

---

*Synthetic content. No client, employer, or public-sector data. See the repository README.*
