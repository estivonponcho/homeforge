# River AI releases a 2.66-trillion-parameter base model, but the real story is sparse compute

River AI ended 2026 with an unusually big open-weight release: River-1-Base. The US startup's [December 31 announcement](https://river.ai/river-1-base) describes a 2.66-trillion-parameter model, with roughly 52.8 billion parameters participating in the main computation for an individual token. Its [Hugging Face model card](https://huggingface.co/riverai-org/River-1-Base) documents the checkpoint and its architecture.

The important distinction is between how much a model can store and how much computation it needs to produce a token. River is trying to make those two numbers increasingly independent.

## A different approach to the cost of training

Like other mixtures of experts, River-1-Base uses a router to select a small fraction of its learned components. This enables a large set of weights without running all of them for every prediction. River says it trained the model on approximately 15.4 trillion tokens, reporting 57% model FLOP utilization and roughly 1.38 million GPU-hours on NVIDIA GB300 systems. It puts the training compute bill at about $7.5 million using an assumed rental price, not an independently audited total development budget. The company says a four-person team completed the project in about two months. These are [River's own measurements and estimates](https://river.ai/river-1-base).

That last caveat matters. A compact team does not eliminate the need for expensive accelerator infrastructure, training data, experiments, and engineering. Nor does a compute-only estimate establish that a competing lab could reproduce the same model for that price.

## Weights are available; an assistant is not

The public checkpoint is a pretrained base model, rather than a finished chat assistant. Additional training is necessary to make a model predictably follow instructions and use tools. River reports favorable results against DeepSeek-V4-Pro-Base in several internal coding evaluations; those experiments are interesting, but they are not equivalent to an independent head-to-head agent leaderboard. Its published comparisons also include estimates for models whose actual compute budgets are unknown.

The [model card](https://huggingface.co/riverai-org/River-1-Base) lists a native million-token context and a 5.32-terabyte weight download. Sparse computation does not mean the checkpoint fits on a typical personal computer. River uses its own Open Model License Agreement; anyone distributing adaptations should review the actual terms instead of assuming an Apache-style license.

## Why this matters entering 2027

The open-weight ecosystem could benefit from more US-developed alternatives to the large releases from Chinese labs. More importantly, a model with relatively low active computation might let researchers and enterprises specialize a large foundation model without retraining it from the beginning.

But the economics of serving a sparse model depend on memory bandwidth, latency, utilization and the hardware required to hold its weights. The next evidence to watch is independent testing of the checkpoint, reliable instruction-tuned derivatives, and actual deployment costs. River has made an ambitious engineering result inspectable. It has not yet proved that a small lab can match the best production assistants for a small fraction of the cost.
