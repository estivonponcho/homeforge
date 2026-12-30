# Restricted does not mean unreachable: the Mythos Preview access incident
**HomeForge | Deep dive | December 30, 2026**

Anthropic introduced Project Glasswing on April 7 with an unusual premise: make a highly capable unreleased model available to a carefully selected set of partners for defensive security. The model, Claude Mythos Preview, demonstrated a meaningful improvement in its ability to identify weaknesses in software. Public release was not the initial plan. [Project Glasswing](https://www.anthropic.com/project/glasswing).

Yet the same month brought reports of unauthorized access. Anthropic's subsequent August risk report confirmed that a small number of contractors working for data-labeling vendors obtained unauthorized access to experimental models, including Mythos Preview. They had leveraged a weakness involving existing access to the development ecosystem and gained access to unsafeguarded model conversations. [Anthropic risk disclosure, section 4.5.8.2.1](https://assets.claude.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378.pdf#page=148).

The distinction between access and exfiltration is particularly important. This was unauthorized model access. Anthropic did not report theft of the model weights, a customer-data breach, compromise of its core systems or evidence of misuse involving capabilities of catastrophic concern. The company reported remediation.

## Why this was a meaningful warning

The reason to restrict models such as Mythos is not that every authorized use is harmful. The reason is that some capabilities can be put to work defensively or offensively. Their higher effectiveness means that unexpected access can create risk even if no harmful use is subsequently identified.

Models need to be governed not only at their advertised product interface, but also at the internal systems used for labeling, evaluation, research and operations. A privileged testing environment with safeguards removed is particularly sensitive. Access to one development function must not confer unrestricted authority elsewhere.

Providers can take reasonable protective measures without treating every employee or contractor as hostile: isolate sensitive model services, minimize privileges, ensure access is time-limited and monitor access independently of the model.

Security restricted releases are still important. The real lesson is that release policy and actual technical enforcement must match. An agreement limiting model access cannot substitute for a system that makes those limits effective.
