# New York's RAISE Act takes effect, putting frontier AI safety incidents on a 72-hour reporting clock

New York's Responsible AI Safety and Education (RAISE) Act takes effect January 1, 2027. The new [article of the state's General Business Law](https://www.nysenate.gov/legislation/laws/GBS/A44-B) puts some of the world's largest AI developers under enforceable transparency and safety-reporting obligations. The change is particularly consequential as model providers contend with both attempts to compromise their own systems and increasingly capable AI agents.

The law has been in the works since 2025. [Reuters reported January 1](https://www.reuters.com/legal/litigation/new-yorks-ai-safety-law-takes-effect-requiring-developers-report-critical-2027-01-01/) that six companies, including Anthropic, Google, Meta, Microsoft, OpenAI and SpaceX, have registered with New York's authorities, citing the governor's office. Registration is not evidence that any company has reported a qualifying incident.

## What starts today

Under [section 1422](https://www.nysenate.gov/legislation/laws/GBS/1422), a covered frontier developer must notify the state within 72 hours after determining that a qualifying incident occurred or obtaining enough facts to form a reasonable belief that it occurred. If the incident presents an imminent danger of death or serious physical injury, the separate deadline for notifying the appropriate authority is 24 hours.

The reporting rule does not apply to every chatbot error or privacy incident. [Section 1420](https://www.nysenate.gov/legislation/laws/GBS/1420) defines qualifying events narrowly: examples include theft or alteration of model parameters that results in physical injury, a harmful loss of control, harm attributable to a catastrophic risk, and certain serious evasions of a developer's safeguards outside a deliberately designed evaluation. The state's threshold for covered foundation models is training computation above 10^26 operations. A developer with affiliated annual gross revenue above $500 million falls into the large-developer category.

Under [section 1421](https://www.nysenate.gov/legislation/laws/GBS/1421), covered model developers publish transparency reports when launching new or materially revised frontier models. Large developers have additional duties to document and follow their safety frameworks and assess catastrophic risks, including risks arising from internal use. The state's reporting office will publish aggregated findings annually beginning January 2028 rather than automatically release individual confidential filings.

## Why this changes the incentives

AI companies already publish model cards, maintain security teams and run evaluations. The change is the requirement to preserve and communicate evidence about certain serious events on a fixed timetable rather than treat disclosure entirely as a voluntary decision.

A deadline creates a practical problem for investigators: determining whether an anomaly is a qualifying event can take time. That makes the quality of logs, escalation procedures and ongoing monitoring important. It also means a public disclosure of an AI-related security problem is not, on its own, proof that it meets the statute's thresholds.

The international comparison is instructive. China's legislature has now released its own comprehensive draft for consultation, [as reported in our updated December 30 article](https://estivonponcho.github.io/homeforge/articles/china-comprehensive-ai-law-first-reading-2026-12-30.html). That proposal has a different scope and remains pending. The two jurisdictions are not imposing identical requirements, but both are confronting the question of what an AI provider must do when its systems exceed ordinary product-risk assumptions.

The next useful evidence will be how the reporting mechanisms operate in practice and whether filings reveal weaknesses that laboratories or users could not otherwise see. A legal clock matters only if developers can detect serious problems, and authorities can act on the resulting information.

**Reporting note:** This is a report on the law's effective date and published provisions, not legal advice. It does not establish whether a particular incident or developer is covered.
