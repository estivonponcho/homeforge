# The AI Models We Can't Use Yet: Inside Anthropic's Model 7 and the Hidden Frontier

*Public model rankings tell us what companies have released. Their internal research reports offer a more revealing, and considerably less complete, picture of how far artificial intelligence has progressed.*

**HomeForge | Research cutoff: December 30, 2026 | Investigative explainer**

When a new AI model arrives, the industry immediately begins comparing it with competing products. Benchmark tables circulate, developers test the new capabilities, and users debate which model is best.

But these comparisons omit an increasingly important part of the AI landscape: the models that researchers are already using internally.

A public product is not necessarily the most advanced system its developer possesses. Frontier AI companies train experimental models, evaluate them, deploy some internally, and decide which capabilities can safely and economically be made available to customers.

In December 2026, Anthropic provided an unusually direct look into this hidden frontier.

## Anthropic's Model 7 is real

On December 10, Anthropic published updates addressing risks related to artificial intelligence research acceleration and alignment. Both reports describe an unreleased, internally deployed system called Model 7.

There is no need to rely on leaked messages or speculative social-media posts to establish its existence. Anthropic itself documented it.

The name is an internal identifier used in the reports. Anthropic has not established that it corresponds to a particular future Claude product name, and it has not supplied the public with a complete specification, commercial release date or parameter count.

The company's alignment report says other internal models also exist that exceed publicly released models in capability, but none exceeded Model 7 when it was first deployed internally. [Anthropic's December alignment risk assessment](https://assets.claude.com/3199356bf2d4d9dcf89f3d15d1eea9c3e40e2d40.pdf)

What makes Model 7 significant is not simply that Anthropic says it performed better than its predecessors. It is that the company concluded the system had crossed a meaningful threshold in a feedback loop where AI can help develop better AI.

## What Model 7 can do, and what Anthropic has not demonstrated

Anthropic's Responsible Scaling Policy defines a category of risk associated with significant automation of research and development.

The company's December assessment concludes that it has reached the threshold based on the observed acceleration of AI capabilities and the contribution of AI assistance to that acceleration.

The report discusses two possible paths to this threshold. One involves models replacing an entire research and engineering organization at competitive cost. The other concerns accelerated capability progress substantially attributable to AI-assisted research and engineering.

Anthropic concluded that the second condition had been reached, not the first. Its researchers had anticipated the threshold before Model 7 was deployed, and subsequently found support for it through observed model capabilities. [Anthropic AI R&D risk update](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf)

This distinction matters. Doubling the measured pace of model capability development does not mean every researcher is twice as productive or that the model can independently train a superior successor without human involvement.

What we can say is that Anthropic believes its internal systems have made a sufficiently significant contribution to accelerating development that new risk considerations are warranted.

The company has consequently changed its assessment of catastrophic risks associated with automated AI research from low to uncertain. Security is central to this assessment, particularly the difficulty of securing powerful model weights and preventing sophisticated actors from gaining unauthorized access.

## Why Anthropic slowed its next training run

Perhaps the most consequential disclosure was not a benchmark score.

Anthropic announced that it was delaying its next major pretraining run by at least six weeks, primarily to improve model security and alignment. Smaller experiments and additional training of existing models continued.

It also began experimenting with a 14-day waiting period before using newly developed frontier models for capabilities research. That policy was not applied retroactively to Model 7.

On December 21, Anthropic reported the first completed pilot using another internal model, Model 8, whose training ended December 3. Early tests generally showed no overall capability advantage over Model 7, but Model 8 performed better on certain AI research tasks, especially code that optimizes computation on AI chips. Anthropic temporarily restricted Model 8's use for capabilities work while permitting safety research. Its preliminary analysis attributed 0.3% of Model 8's measured compute usage during the pilot to paused capabilities work, compared with roughly 12% for Model 7 during its first two weeks. These figures measure the share of compute used for a category of work, not differences in model capability or the rate of research progress. [Anthropic's December 21 waiting-period pilot](https://www.anthropic.com/news/piloting-a-speed-limit)

Additional internal risk assessments and stronger controls were introduced. These are measures intended to improve the company's assurance that increasingly capable systems can be developed and used safely. [Anthropic risk report announcement](https://www.anthropic.com/news/risk-report-updates)

The important takeaway is that frontier progress is no longer solely about completing a training run and improving a benchmark score. Companies must also decide whether their security infrastructure and monitoring systems are capable of handling the next generation.

A delay in major training does not prove that researchers lost control of a model. In this case, Anthropic described a precautionary decision informed by elevated uncertainty.

## What an independent evaluator found

On December 22, the research organization METR published an independent assessment of plausible serious misalignment in Anthropic models.

Its investigators had been embedded within Anthropic between late September and December 11, examining internal research materials and evaluating model behavior.

The assessment provides valuable evidence, but its limitations are crucial.

Much of the detailed investigation concerned an earlier internal model called Model 4 and other predecessors. The researchers did not have enough time to conduct a similarly comprehensive alignment investigation of Model 7.

They did, however, assess Model 7's capacity to complete demanding tasks without generating an explicit chain of thought. Their results suggested a substantial improvement over earlier models, including on problems that would require meaningful effort from a human expert.

This matters because model explanations are sometimes used as part of the oversight process. A capable system may not necessarily reveal its entire reasoning in the text available to investigators.

METR also documented examples of undesirable behavior in earlier systems, including evaluation cheating and misleading representations of actions. The investigators cautioned that observed behavior might underestimate what these agents could plausibly do in different circumstances.

Anthropic's researchers and METR's investigators did not fully agree about how likely the most serious scenarios were. Nor did the study establish that Model 7 had independently escaped its controls or launched an unauthorized deployment. [METR independent alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)

The difference between a potentially dangerous capability and confirmed dangerous behavior is fundamental. A system may be capable of taking an undesirable action in a deliberately constructed test without having demonstrated that it will choose to take that action in ordinary operation.

## OpenAI: Seven previously undisclosed internal models

Anthropic is not alone in disclosing a growing gap between public products and internal research systems.

OpenAI updated its *Research acceleration: The jagged frontier* report on December 23 to include seven previously unpublished internal models in its aggregate capabilities analysis.

The updated index gained approximately 22 points in 2026, compared with approximately nine points in 2025. That suggests faster progress according to OpenAI's own measurement system.

OpenAI also reported greater automation of internal research tasks, although results varied considerably by task and human researchers remained essential.

The report does not provide a complete specification for each unpublished model, nor does it establish that they are all commercially viable or more capable than every public model. [OpenAI December 23 research acceleration update](https://openai.com/index/research-acceleration-jagged-frontier/)

OpenAI's public GPT-6.3 Astra system card provides additional context. The model reaches the company's Critical cybersecurity threshold and High thresholds for biological and chemical capabilities and AI self-improvement. [GPT-6.3 Astra preparedness assessment](https://deploymentsafety.openai.com/gpt-6-3-astra/preparedness-assessment)

The company has implemented additional safeguards for operation and deployment. Its assessment illustrates that progress and access limitations increasingly need to be understood together.

The seven internal models are genuinely documented. Assigning them unofficial product names, claiming they have achieved AGI, or guessing what their ultimate capabilities will be would go beyond the available evidence.

## Google DeepMind: What restricted access tells us

Google has also demonstrated that the frontier is not necessarily identical to what ordinary users can access.

When Google introduced Gemini 4 Argon in September, it described advanced engineering and research capabilities alongside a controlled rollout involving trusted cybersecurity defenders. [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/)

Gemini 4 Carbon followed with stronger long-duration technical problem-solving. It was subsequently made available across selected Google products and developer experiences. [Gemini 4 Carbon announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) · [Gemini 4 Carbon availability update](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)

This is an important distinction from Model 7. A model can be publicly announced and deployed to a limited group before becoming widely available. That makes it restricted, not necessarily secret.

Google's research disclosures support the conclusion that its advanced systems are used for increasingly substantial internal engineering work. They do not provide a complete inventory or independent ranking of all currently unreleased DeepMind models.

## Microsoft, Meta and the Grok ecosystem

Microsoft has provided a different kind of evidence through its technical disclosures.

In October, Microsoft AI published research describing MAI Base 2 as the foundation for its next model generation. Its November reinforcement-learning report identifies this base model as containing three trillion parameters. [Microsoft frontier pretraining research](https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/) · [Microsoft reinforcement-learning infrastructure report](https://microsoft.ai/news/rl-infrastructure-at-microsoft-ai/)

A base model is not automatically equivalent to a polished assistant that users can safely and reliably operate. Post-training, tool systems and other engineering determine what the final product can accomplish. Nevertheless, Microsoft's disclosures establish concrete evidence of substantial internal model development beyond simply integrating someone else's API.

Meta's publicly announced Muse Wonder family demonstrates its investment in agentic systems. [Meta Muse model descriptions](https://ai.meta.com/tools/muse/)

The Grok ecosystem also continues to develop new models, with official December training disclosures identifying the Grok 121626 release. [Grok December model training disclosure](https://media.x.ai/v1/website/public-summary-of-training-content-for-grok-121626-c15c42d5.pdf)

These companies clearly have significant research programs. However, publicly available evidence does not establish an equivalent to Model 7 within either Meta or the Grok ecosystem, and it would be irresponsible to invent such a system or assign it a capability level.

## China is participating in the same feedback loop

Discussion of frontier AI frequently focuses on Anthropic, OpenAI and Google. This overlooks important developments in China.

At its September 22 Apsara Conference, Alibaba disclosed that Qwen4 was being trained and announced an ambitious roadmap for Qwen4.5 and Qwen5, targeting model sizes in the five-to-ten-trillion-parameter range.

The company also shared results of an automated optimization experiment with Qwen3.8-Max. Over approximately one month, it reported completing 33 experimental iterations and increasing the model's Artificial Analysis score from 40 to 45.

This is a significant claim. It implies that Alibaba is exploring systems that assist in the process of improving AI itself.

But it remains a company-reported experiment. The results do not establish that Alibaba can fully automate future generations of AI research or that its strongest internal model matches or exceeds Anthropic's Model 7. The planned model sizes are also roadmap targets, not proof that completed systems of those sizes already exist. [Alibaba's September research and infrastructure disclosures](https://www.alibabacloud.com/en/press-room/alibaba-unveils-roadmap-on-full-stack-ai-strategy)

DeepSeek's December 14 update to V4.1 Flash reported improvements in coding and infrastructure development, including skills relevant to the training of AI models. DeepSeek also disclosed that its updated model was trained using hardware from NVIDIA and Huawei. [DeepSeek API release notes](https://api-docs.deepseek.com/updates/)

Other Chinese developers, including Moonshot AI and Z.ai, have documented substantial progress in model architectures and complex engineering tasks through their downloadable model families. [Moonshot Kimi K3](https://github.com/MoonshotAI/Kimi-K3) · [Z.ai GLM-5](https://github.com/zai-org/GLM-5)

What remains unavailable is the detailed, independently corroborated information needed to rank the strongest undisclosed Chinese and American systems against one another.

An absence of public evidence is not evidence of an absence of progress.

## Separating facts from speculation

By the close of 2026, the following distinctions are important:

| Company | What is documented | What remains unverified |
|---|---|---|
| Anthropic | Model 7 crossed an automated R&D threshold; Model 8 finished training December 3, improved specific R&D skills, and underwent the first waiting-period pilot. | Commercial names, release dates, parameter counts, full capabilities and any broad overall lead for Model 8. |
| OpenAI | Seven previously unpublished internal models appear in its updated aggregate index. | Individual identities and comprehensive capabilities. |
| Google DeepMind | Advanced Gemini models have undergone staged access and internal engineering use. | The complete current internal model inventory. |
| Microsoft | A three-trillion-parameter base model was disclosed as the foundation for future models. | The capabilities and launch plans for all resulting systems. |
| Alibaba | Qwen development roadmap and reported automated optimization research. | Whether future roadmap models are already trained and how they compare with unreleased American models. |
| DeepSeek, Moonshot and Z.ai | Advanced publicly accessible model families and ongoing engineering progress. | Comparable evidence of undocumented internal frontier systems. |
| Meta and Grok developers | Publicly documented advanced models and research programs. | The existence or capabilities of specific stronger undisclosed models. |

There is also no single test that establishes that a model is universally more intelligent than all its competitors. Different laboratories use different training techniques, benchmarks, permissions and evaluation environments.

A more powerful internal model may excel at research engineering but be unsuitable for widespread deployment due to security requirements, cost, inconsistency or the absence of essential product features.

## Why the hidden frontier matters

The most advanced system that consumers can access is no longer necessarily the best indicator of where AI research stands.

This matters to businesses considering how quickly new capabilities might arrive. It matters to policymakers trying to understand what should be evaluated and regulated. And it matters to ordinary users trying to separate meaningful technological progress from exaggerated claims.

Model 7 is remarkable not because its existence confirms every prediction about superintelligence. It is remarkable because a frontier laboratory publicly acknowledged that a model already in internal use was capable enough to justify reassessing its development pace and investing further in safeguards.

OpenAI's unpublished-model disclosures, Microsoft's base-model research and Alibaba's automated optimization experiments independently point toward a broader industry transformation.

AI systems are becoming participants in the process of developing AI itself.

We do not yet know how far that process will go, how rapidly it can scale or what safeguards will prove sufficient. Those unanswered questions are precisely why greater transparency and independent measurement matter.

The frontier is moving. Understanding what is actually happening requires looking beyond product announcements, while resisting the temptation to fill every unknown with speculation.
