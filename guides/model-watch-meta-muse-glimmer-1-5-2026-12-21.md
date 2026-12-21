# Meta Muse Glimmer 1.5 — what actually changed, and whether you should care

**Released:** December 18, 2026 · **Maker:** Meta · **Type:** open-weight, agentic/coding

### The one-line take
> Meta's first real open-weights release since the Llama line stalled — a 30B model built to actually run on a single consumer GPU, under a genuinely permissive Apache 2.0 license.

### What's new
- **Muse Glimmer 1.5** is a 30B-parameter open-weight model, keeping the same size and
  design as the original Glimmer 1.0 (released August 2026) — this is a refresh, not a
  new architecture. ([Meta via search summary](https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model))
- Released under an **Apache 2.0 license**, usable commercially — notably more
  permissive than the licensing terms that have drawn criticism elsewhere in Meta's
  recent "Muse" family (which has otherwise moved away from the open Llama approach).
  ([Hugging Face listing via search](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4))
- Weights published in full precision plus two 4-bit quantizations (INT4 and NVFP4),
  alongside **muse-inference**, Meta's own open-source package for running it locally.
  ([Meta via search summary](https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model))
- Built to run on a single consumer GPU or a Mac — one source puts VRAM need at roughly
  23GB for the model. ([mindstudio.ai via search summary](https://www.mindstudio.ai/blog/meta-muse-glimmer-30b-open-weights))
- Independent benchmark: Artificial Analysis scores it 31 on its Intelligence Index
  v5.1, which it calls the highest score of any open-weights model under 40B
  parameters. Other write-ups cite a 34 figure from an earlier index version — the
  numbers vary by which version of the index is being quoted, so don't treat either as
  fixed. ([Artificial Analysis](https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5))
- Meta's own claim that it is "best-in-class" for agentic/coding performance at its
  size is self-reported marketing language, not an independent finding — treat it as
  Meta's framing, not a verified ranking. ([Meta developer page via search summary](https://dev.meta.ai/models/muse-glimmer))

### Who it's for
- **Use it if…** you want a genuinely open (Apache 2.0), commercially usable model
  that's actually sized to run locally on one GPU, for agentic or coding tasks.
- **Skip it if…** you need strong general knowledge/trivia performance — early
  commentary flags that it struggles outside its coding/agentic lane. Also worth
  remembering: open weights mean the model's built-in safety behavior can be weakened
  or removed through fine-tuning, so vet your deployment accordingly.

### How it compares
| | Muse Glimmer 1.5 | Previous / rival |
|---|---|---|
| Strength | Apache 2.0, runs on one consumer GPU (~23GB VRAM), highest Artificial Analysis score under 40B | Glimmer 1.0 (Aug. 2026): same size/design, this is the refreshed version |
| Weakness | Reportedly weak on general knowledge questions; benchmark figures vary by index version | — |
| Price | Free (open weights) | — |
| Context | Not confirmed in sources reviewed — check Meta's model card before relying on a figure | — |

### Can you run it yourself?
Yes — this is the point of the release. At 30B parameters with ~23GB VRAM reported for
the full-precision version (less for the INT4/NVFP4 quantized builds on Hugging Face),
it's a realistic fit for a single high-end consumer GPU, and squarely in range of the
[local-AI picks](../README.md#-ai--local-llms) aimed at single-GPU or Mac setups — unlike
most "open-weight flagship" releases that actually need multi-GPU rigs.

### My hands-on notes
> [PLACEHOLDER — Mike to add hands-on notes before publishing]

### Bottom line
> [PLACEHOLDER — Mike to add hands-on notes before publishing]

---

*Gear & tools referenced: [AI & Local LLMs picks](../README.md#-ai--local-llms).*
*Part of [HomeForge](../README.md).*
