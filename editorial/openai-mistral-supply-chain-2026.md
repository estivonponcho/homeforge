# The May supply-chain attack that reached OpenAI and Mistral
**HomeForge | Deep dive | December 30, 2026**

The software used to build AI systems is often ordinary software: package managers, continuous integration services and open-source libraries. That shared foundation is valuable. It also means an incident in one development dependency can impact companies that have little else in common.

On May 11, a compromised version of the popular TanStack npm dependency was part of a larger campaign called Mini Shai-Hulud. OpenAI subsequently confirmed two employee devices were affected. It detected credential-focused unauthorized activity involving a limited subset of repositories that the employees could access. OpenAI said its investigation did not establish customer-data impact, theft of its intellectual property or subsequent misuse of the affected credentials. [OpenAI's disclosure](https://openai.com/index/our-response-to-the-tanstack-npm-supply-chain-attack/).

Mistral disclosed that on May 12 one of its code-management systems was temporarily compromised through the same broader campaign. It said the attackers reached certain non-core repositories only. The company reported no compromise of hosted services, managed customer data, research or test environments and said it had closed its investigation. [Mistral's Trust Center](https://trust.mistral.ai/updates).

## Why the story belongs in an AI security review

Neither company needed to be tricked by a complicated model prompt. The affected path was a software dependency that human developers and AI-assisted development had reason to trust.

The broader wave also involved malicious changes targeting developer environments and AI coding workflows, as described in [OWASP's Q3 incident roundup](https://genai.owasp.org/2026/10/08/genai-and-agentic-ai-exploit-roundup-q3-2026/). Developer tooling increasingly does more than display source code. It can execute tasks and interact with services. That makes trust in the environment itself a critical security boundary.

## How organizations should respond

Review software dependency updates through controlled pipelines. Keep production credentials out of routine developer and test environments. Use scoped credentials, inspect third-party packages before adopting them, and require review for changes that alter automatic development workflows. If an incident is suspected, preserve evidence and investigate before rebuilding affected systems and replacing exposed credentials.

There is an important reporting caution here. These were two affected organizations within a broader campaign, not proof that all products from either company had been compromised. No customer data breach was established by either of these disclosures.

As AI development accelerates, the industry's old software dependencies do not cease to matter. If anything, automated development makes designing reliable software supply chains more urgent.
