# The competition for intelligence: Anthropic's 2026 distillation allegations
**HomeForge | Deep dive | December 30, 2026**

One of 2026's biggest AI security stories did not involve someone breaking into a server. It involved the possibility that the output of one model could be used, at massive scale, to improve the models of competitors.

In February, Anthropic publicly accused three Chinese AI labs, DeepSeek, Moonshot AI and MiniMax, of running unauthorized campaigns to collect valuable Claude responses. The company said its attribution relied on request patterns, infrastructure data and information from partners, and identified reasoning, tool use and coding as important targets. [Anthropic's February disclosure](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks).

Distillation is the practice of learning from the outputs of other models. It is a normal part of legitimate AI development when authorized. The specific allegations here concern scaled extraction in violation of provider access terms, rather than the technique itself. That matters because calling any distillation “model theft” incorrectly places legitimate open-model research in the same category as unauthorized access.

## How the story evolved

Anthropic's September threat intelligence report expanded the picture. The company described campaigns it attributed to additional PRC-based labs, including Alibaba, and claimed to have observed more than 151 million exchanges attributable to Alibaba from May through July. In a separate allegation, Anthropic said Moonshot routed some customer prompts to Claude while presenting the results as Kimi output, and said it could not establish whether those customers had been notified. This introduces a privacy and data-governance concern beyond the competition for model capability. [September report](https://www.anthropic.com/threat-intelligence-report-september-2026).

These figures and organization-level attributions are claims by Anthropic based on its investigation. They are not evidence that model weights were stolen, a finding of criminal liability, or proof that every product released by the named companies was trained on illicitly collected responses. The exact contribution of any dataset to a downstream model is not established by these reports.

## Why it matters

AI safety and AI competition intersect here. An organization developing a powerful model may invest in access and cyber safeguards. If capabilities spread through unauthorized extraction, the originating provider has little influence over the safeguards applied by downstream systems. This is a concern Anthropic expressly raises, not proof that every distilled model is dangerous.

Customers also need to know who actually processes their data. A brand on the interface is not necessarily the model serving the request. For sensitive workflows, a company's security review should cover model routers, downstream providers, retention, jurisdictions and written contractual commitments.

The response should be proportionate: providers can use abuse monitoring, tightly controlled API access and account verification, while buyers can insist on transparent data flows. These measures must be balanced with legitimate access, open research and interoperability.

The central question is broader than which country wins the AI race. It is whether the industry can establish reliable, enforceable boundaries around how its products, capabilities and users' information are used.
