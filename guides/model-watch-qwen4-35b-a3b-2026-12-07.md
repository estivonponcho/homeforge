# Qwen4-35B-A3B — what actually changed, and whether you should care

Alibaba's Qwen team shipped the first open-weight model in the Qwen4 line this week: a natively multimodal mixture-of-experts model with a 1M-token context window, Apache 2.0 weights, and day-one support across the usual local-inference stack.

**Released:** December 4, 2026 · **Maker:** Alibaba (Qwen team) · **Type:** open-weight, multimodal (MoE)

### The one-line take
> A genuinely interesting on-device/local-inference release — small enough to actually run, open enough to actually trust the license — but the benchmark story is mixed and still thin on independent verification.

### What's new
- First open-weight release in the Qwen4 line (Qwen4-Max, the closed flagship, shipped
  mid-November; this is the open-weight sibling). ([HPCwire](https://www.hpcwire.com/aiwire/2026/11/16/alibaba-releases-qwen4-max-with-2-4-trillion-parameters/))
- Natively multimodal mixture-of-experts architecture: accepts text, image, and video
  input in one backbone. ([Let's Data Science](https://letsdatascience.com/news/alibaba-qwen-releases-open-weight-qwen4-35b-a3b-under-apache-dfa38350))
- Reported size: ~35B parameters in the main network, with roughly 3–3.8B active per
  token (sources disagree on the exact figure — see below), plus a separate ~20B-parameter
  lookup table for common token sequences and a ~2B-parameter multi-token-prediction
  module. Artificial Analysis counts the full stack at closer to 57B parameters rather
  than the "35B" headline name suggests. ([Artificial Analysis](https://artificialanalysis.ai/models/qwen4-35b-a3b), [MarkTechPost](https://www.marktechpost.com/2026/12/04/alibaba-qwen4-35b-a3b-open-weight-moe-1m-context/))
- Context window: 1,048,576 tokens (1M), native, not extrapolated. ([Let's Data Science](https://letsdatascience.com/news/alibaba-qwen-releases-open-weight-qwen4-35b-a3b-under-apache-dfa38350))
- Licensed Apache 2.0 — a looser license than the Qwen Community License used on some
  other recent Qwen releases (e.g. Qwen3.8-Flash-Next). ([i10x News](https://i10x.ai/news/qwen4-35b-a3b-open-model-benchmarks-price-hardware))
- Day-zero support reported across transformers, vLLM, SGLang, MLX, and llama.cpp, with
  BF16, FP8, and community GGUF quantizations (Q4_K_M, Q6_K, Q8_0) available at launch.
  ([Let's Data Science](https://letsdatascience.com/news/alibaba-qwen-releases-open-weight-qwen4-35b-a3b-under-apache-dfa38350))
- Benchmarks are mixed depending on the source, and not flattering across the board:
  Artificial Analysis's own intelligence index reportedly puts it behind Qwen3.8-Flash-Next
  (24.7 vs. 28.5), even though it's the newer release. ([eesel.ai](https://www.eesel.ai/blog/qwen-4-35b-a3b-review))
  Treat any benchmark table here as unconfirmed until you've run your own eval — most of
  what's circulating is third-party aggregator reporting, not Alibaba's own technical
  report.

### Who it's for
- **Use it if…** you want a small, genuinely multimodal, long-context model to run
  locally or self-host, and the Apache 2.0 license matters to you more than winning
  benchmark leaderboards — this is a "runs on reasonable hardware" model, not a frontier
  chaser.
- **Skip it if…** you specifically need the strongest reasoning/coding model in the Qwen
  lineup. Early third-party scoring suggests the previous Qwen3.8-Flash-Next may still
  outscore it on general intelligence benchmarks, and Qwen4-35B-A3B is new enough that
  real-world reliability reports are thin.

### How it compares
| | Qwen4-35B-A3B | Previous / rival |
|---|---|---|
| Strength | Native multimodal, 1M context, Apache 2.0, day-0 llama.cpp/MLX support | Qwen3.8-Flash-Next: reportedly higher Artificial Analysis intelligence score |
| Weakness | Mixed early benchmarks; true active-parameter count is disputed across sources | — |
| Price | Open weights (self-host) — no vendor API pricing confirmed at time of writing | Varies by host provider |
| Context | 1,048,576 tokens | Qwen3.8-Flash-Next: unconfirmed here, check before comparing |

### Can you run it yourself?
Likely yes, and that's the actual point of this release. At ~35B total parameters (even
counting the larger ~57B full-stack figure some trackers use) with only a few billion
active per token, this sits in a range that fits the kind of single-GPU or Mac setups
covered in the [local-AI picks](../README.md#-ai--local-llms) — especially once the
community Q4_K_M/Q6_K GGUF quantizations are accounted for. Day-zero llama.cpp and MLX
support is a real signal that this was built with local inference in mind, not bolted on
after the fact. I haven't measured actual VRAM/RAM numbers on real hardware myself yet —
treat "fits a homelab GPU" as a reasonable expectation, not a confirmed spec, until
someone (possibly me) runs it.

### My hands-on notes
> [PLACEHOLDER — Mike to add hands-on notes before publishing]

### Bottom line
> [PLACEHOLDER — Mike to add hands-on notes before publishing]

---

*Gear & tools referenced: [AI & Local LLMs picks](../README.md#-ai--local-llms).*
*Part of [HomeForge](../README.md).*
