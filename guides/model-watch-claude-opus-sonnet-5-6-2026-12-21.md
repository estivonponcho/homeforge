# Claude Opus 5.6 & Claude Sonnet 5.6 — what actually changed, and whether you should care

**Released:** December 21, 2026 · **Maker:** Anthropic · **Type:** closed/proprietary, chat / reasoning / coding

### The one-line take
> Same prices, same context window, real agentic-coding gains on Anthropic's own benchmarks — plus a 3D-printable artifact type nobody asked for but might actually use.

### What's new
- Two models shipped together: **Claude Opus 5.6** (flagship, pitched at long-running agentic coding and knowledge work) and **Claude Sonnet 5.6** (the speed/intelligence default). Model IDs are `claude-opus-5-6` and `claude-sonnet-5-6`. ([Anthropic](https://www.anthropic.com/news/claude-opus-5-6), [Claude changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6))
- Pricing is unchanged from the 5.5 generation: Opus 5.6 is $4 input / $20 output per million tokens, Sonnet 5.6 is $2 / $10. Both keep a 1M-token context window and 128K max output, and both move the training/knowledge cutoff to October 2026, up from June 2026 on the 5.5 models. ([Anthropic model overview](https://platform.claude.com/docs/en/models/overview))
- Anthropic's own benchmark tables show real jumps on agentic and coding tasks, not marginal bumps: Opus 5.6 went from 27.0% to 63.0% on AutomationBench 1.5, from 58.7% to 79.3% on Terminal-Bench-Science 0.1, and from 65.3% to 91.4% on BenchCAD 2.1 (vs. Opus 5.5). Sonnet 5.6 posted similarly sized jumps on the same suites versus Sonnet 5.5. One number moved the wrong way: Sonnet 5.6 scored slightly *lower* than Sonnet 5.5 on plain Terminal-Bench 4.1 (67.9% vs. 68.8%). These are all vendor-reported figures — treat them as Anthropic's own numbers until an independent eval reproduces them. ([Anthropic](https://www.anthropic.com/news/claude-opus-5-6))
- New artifact type: **Claude 3D Builds** — Claude can now build, refine, and export 3D models, including files meant to be 3D-printed. ([Claude changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6))
- Opus 5.6 gets the bigger jump in vision/spatial work — dense chart and document reading, front-end layout, and it now makes images and video by writing code rather than calling a separate image model. ([Anthropic](https://www.anthropic.com/news/claude-opus-5-6))
- A new Opus 5.6 "Fast mode" runs up to 2.5x faster at roughly double the price ($8 / $40 per million tokens) — live on Google Cloud now, with the native Claude Platform listed as "coming soon." ([Anthropic](https://www.anthropic.com/news/claude-opus-5-6))
- Safety note straight from Anthropic's own release: Opus 5.6 is the first model in this line to cross Anthropic's "CB-2" biological-risk threshold without extra safeguards, so flagged bio-related requests are now routed to the older Opus 5 instead of being refused outright (Sonnet 5.6 gets the same routing as a precaution, even though it doesn't cross the threshold itself). Several outlets reported that this safety review is what pushed the launch back; that specific claim is secondary reporting, not something Anthropic's own page states outright. ([Anthropic](https://www.anthropic.com/news/claude-opus-5-6); delay claim per [TestingCatalog](https://www.testingcatalog.com/anthropic-launches-claude-opus-5-6-and-sonnet-5-6/) and other secondary coverage, unconfirmed)
- Anthropic is also running a holiday usage bump — up to 2x usage for eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from December 21 through January 3. ([Claude changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6))

### Who it's for
- **Use Opus 5.6 if…** you're running long, low-supervision agentic jobs (auditing a codebase, chasing a production outage to its root cause) or leaning on vision/CAD-style work — that's where the benchmark deltas above are largest.
- **Use Sonnet 5.6 if…** you're doing everyday coding, bug-fixing, or high-volume professional work and want the cheaper, faster option — it's also now the default for free claude.ai users.
- **Skip either for now if…** you're mid-project on Opus 5.5 or Sonnet 5.5 and it's already doing the job. Pricing didn't change, so there's no cost pressure to migrate immediately, and the one regression (Sonnet's plain Terminal-Bench score) means this isn't a strict upgrade on every workload.

### How it compares
| | Opus 5.6 | Sonnet 5.6 | 5.5 generation |
|---|---|---|---|
| Price (in / out per MTok) | $4 / $20 | $2 / $10 | Same as each respective 5.5 model |
| Context / max output | 1M tokens / 128K out | 1M tokens / 128K out | Same |
| Knowledge cutoff | Oct 2026 | Oct 2026 | Jun 2026 |
| Biggest reported gain (AutomationBench 1.5) | 27.0% → 63.0% | 35.0% → 50.0% | — |
| Known regression | — | Terminal-Bench 4.1: 68.8% → 67.9% | — |

### Can you run it yourself?
No — these are closed, subscription/API-only models, not open-weight. Access is through claude.ai (paid plans for Opus 5.6; free tier now defaults to Sonnet 5.6), the Claude API/Platform, or AWS Bedrock, Google Cloud, and Microsoft Foundry. If you actually want something you can self-host, that's still the open-weight lane covered in the [AI & Local LLMs picks](../README.md#-ai--local-llms) and the [local-model guides](how-2026-open-weight-models-actually-work.md).

### My hands-on notes
> [PLACEHOLDER — Mike to add hands-on notes before publishing]

### Bottom line
> [PLACEHOLDER — Mike to add hands-on notes before publishing]

---

*Gear & tools referenced: [AI & Local LLMs picks](../README.md#-ai--local-llms).*
*Part of [HomeForge](../README.md).*
