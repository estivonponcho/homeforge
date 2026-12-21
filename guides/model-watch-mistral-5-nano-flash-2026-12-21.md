# Mistral 5 Nano & Flash — what actually changed, and whether you should care

**Released:** December 17, 2026 (public preview) · **Maker:** Mistral AI · **Type:** open-weight, agentic/coding (MoE)

### The one-line take
> Mistral skipped past its own flagship with two smaller open-weight previews — genuinely strong for their size, but "public preview" and a revenue-gated license mean this isn't a finished product yet.

### What's new
- Two new models, not one: **Mistral 5 Flash** (422B total parameters, ~24B active) and
  **Mistral 5 Nano** (95B total parameters, ~6.7–7B active, depending on source), both
  Mixture-of-Experts. ([Mistral release notes](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview))
- Both ship as **public previews**, not general availability — Mistral's own naming, so
  treat behavior and pricing as subject to change. ([Mistral release notes](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview))
- 1,048,576-token (1M) context window on both models, with up to 256K tokens of output,
  text and image input. ([Mistral release notes](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview))
- On Artificial Analysis's Intelligence Index, Flash (max reasoning effort) scored 40 and
  Nano (max) scored 36 — both ahead of Mistral's current flagship, Mistral Large 4, which
  scored 26 on the same index. For context, Kimi K3.1 Pro reportedly scored 47 on the same
  benchmark, so these are strong for open weights but not state-of-the-art overall.
  ([Artificial Analysis via search summary](https://artificialanalysis.ai/providers/mistral))
- API pricing (Flash): $0.21 per million input tokens ($0.025 on a cache hit), $0.60 per
  million output tokens. Nano pricing (~$0.105 input / $0.30 output) appears only in
  third-party reporting, not in the official release notes — treat it as unconfirmed.
  ([Mistral release notes](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview), [DataCamp via search summary](https://www.datacamp.com/blog/mistral-5-nano-and-flash))
- Open weights are available, but InfoWorld reports the license includes a revenue
  threshold: companies earning over roughly $1B/year annually need a separate commercial
  agreement rather than using the open license as-is. Unconfirmed from Mistral's own
  license text in what I could access — verify before building a company's infrastructure
  on it. ([InfoWorld via search summary](https://www.infoworld.com/article/4263203/mistral-5-open-weight-models-put-a-1b-revenue-gate-on-enterprise-use.html))

### Who it's for
- **Use it if…** you want an open-weight, large-context model for agentic/coding
  workloads and don't mind "public preview" stability caveats, or you're under the
  revenue threshold and want to self-host without the licensing friction that's hit
  other open-weight releases.
- **Skip it if…** you need a finished, GA product with locked-in pricing, or your
  organization is large enough that the reported revenue gate would apply — confirm the
  license terms directly with Mistral before committing.

### How it compares
| | Mistral 5 Flash / Nano | Previous / rival |
|---|---|---|
| Strength | Beats Mistral's own flagship (Large 4) on Artificial Analysis's Index despite being smaller; 1M context | Mistral Large 4: previous flagship, now outscored by these smaller models |
| Weakness | Public preview, not GA; license revenue gate reported for large companies | Kimi K3.1 Pro reportedly scores higher (47 vs. Flash's 40) on the same index |
| Price | Flash: $0.21/M input ($0.025 cached), $0.60/M output | Varies by rival; generally in the same low-cost open-weight tier |
| Context | 1M tokens in, 256K tokens out | Varies by model |

### Can you run it yourself?
Yes — both ship as open weights. Flash's ~422B total parameters (MoE, ~24B active) is
still a multi-GPU or cloud-rental job, not a single-GPU homelab build, even with MoE
sparsity. Nano, at ~95B total with ~7B active, is the more realistic candidate for
serious local hardware, though it's still bigger than what fits the
[local-AI picks](../README.md#-ai--local-llms) built around single-GPU or Mac mini
setups. Check Hugging Face for quantized builds before assuming either fits your rig.

### My hands-on notes
> [PLACEHOLDER — Mike to add hands-on notes before publishing]

### Bottom line
> [PLACEHOLDER — Mike to add hands-on notes before publishing]

---

*Gear & tools referenced: [AI & Local LLMs picks](../README.md#-ai--local-llms).*
*Part of [HomeForge](../README.md).*
