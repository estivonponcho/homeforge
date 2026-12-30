# Two Fireworks AI intrusions and the hidden risks of the inference supply chain
**HomeForge | Deep dive | December 30, 2026**

The companies hosting and serving AI models may be less visible than the model developers themselves. They occupy a critical position, however, between applications and the models those applications use.

Fireworks AI's October incident was initially described as unauthorized access to customer secrets stored for evaluation workflows. Its November 17 update established that the investigation concerned two different security incidents, not one. [Fireworks security bulletins](https://fireworks.ai/security-bulletins).

The first incident lasted from August 3 to October 7 and involved stolen Fireworks credentials and a vulnerability in one service. For a limited group of customers, the unauthorized party accessed model files, secrets and datasets. The second, from October 23 to October 30, involved access to development machines through a third-party cloud-provider incident, followed by unauthorized access to some production systems.

The later update said account and billing data for accounts created before October 30 had been accessed in the second incident, while models, secrets and datasets were affected for a smaller group. Fireworks said it did not store payment-card numbers, which were not included in the data. Both incidents were reported contained and remediated; separate forensic investigations addressed the activity.

## Follow the evidence, not the first headline

The initial October bulletin had not established model or dataset impact. Later disclosures expanded the known scope. That is not necessarily evidence of deliberate concealment; it is a reason to identify which version of an incident statement is being cited.

Fireworks attributed evidence from its investigation to financially motivated criminal activity associated with unauthorized model usage. It called this LLMjacking, a category that can involve access credentials being used to consume or resell model capacity. This is distinct from unauthorized model distillation and from a model independently attacking its surrounding infrastructure.

## Lessons for AI users and providers

AI infrastructure may host much more than requests and responses. Evaluation workflows can include credentials, customer model materials and test datasets. Even if one product's default policy is not to retain inference prompts, that does not automatically describe every adjacent service or stored resource.

Customers should review the exact retention and processing commitments of the products they use, keep secrets in appropriate systems, scope keys to the minimum needed, and rotate credentials promptly if a provider confirms exposure. Account-specific impact notices deserve attention even when the general headline initially seems minor.

The provider layer is part of the security perimeter. In 2027, organizations that build AI applications should review inference providers as carefully as they review cloud hosting and identity services.
