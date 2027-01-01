# Grok 5 enters beta with a major jump in independent agent benchmarks

Grok 5 is entering 2027 as a restricted beta, but a direct evaluation from Artificial Analysis provides a more useful signal than launch-day comparisons alone. The evaluator's [December 31 results](https://artificialanalysis.ai/articles/grok-5) put the model at 60 on its Intelligence Index, up 25 points from the previous generation, Grok 4.7. In that particular assessment it is level with Gemini 4 Neon at its highest tested effort and behind the leading Anthropic and OpenAI models.

That is a large improvement. It is also not evidence that Grok wins across every category of work.

## Where the improvement shows up

Artificial Analysis recorded 68% on Terminal-Bench 4.1 for Grok 5 at maximum effort, compared with 25% for Grok 4.7 at its highest effort. Its scientific terminal benchmark rose from 13% to 79%. The evaluator also placed the new model first on AA-Briefcase, its test of agentic knowledge work, with an Elo score of 1,822. These are the evaluator's results, not our own tests. [See the full evaluation and comparisons](https://artificialanalysis.ai/articles/grok-5).

Terminal benchmarks help distinguish an assistant that generates a plausible answer from one that can take a sequence of actions in a working environment. In the latter case a model needs to keep track of changes, interpret tool output, and recover when an assumption proves wrong. That is increasingly important for coding and business workflows.

## A reason to compare effort levels

Artificial Analysis found the high-effort and maximum-effort settings attained the same rounded overall index score of 60, with estimated benchmark costs of $2.98 and $6.97 per task respectively. Its [model comparison page](https://artificialanalysis.ai/models/grok-5) also distinguishes performance across all four effort settings. This does not mean the high setting matches maximum on every individual task; it means the average tradeoff deserves attention.

When choosing a model for an automated workflow, higher reasoning effort may increase costs without a corresponding benefit on routine jobs. A sensible deployment policy would reserve expensive settings for cases where the extra reasoning demonstrably improves outcomes.

## Beta access changes what the results mean

The evaluator reports that access is currently available on request. That distinction matters for developers: an impressive benchmark is not the same as broad, stable availability with predictable service-level commitments. We have not independently verified general API access, long-running reliability, or the model's performance inside production workflows.

The notable development here is the pace of improvement in practical agent tasks and the renewed competition among frontier providers. The next test is whether that performance persists outside controlled benchmarks, at realistic cost, when users are allowed to adopt the model at scale.
