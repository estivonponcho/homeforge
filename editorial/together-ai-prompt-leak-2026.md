# Together AI's prompt leak: A public commit exposed private test data
**HomeForge | Deep dive | December 30, 2026**

A prompt may look like a temporary message to an AI model. In practice, it can have a much longer life depending on how a service retains information, stores authorized testing samples and manages access.

On November 21, Together AI disclosed that an unauthorized party had retrieved privately stored prompt samples originating from serverless inference requests in June and July. The samples involved MiniMax M3, GLM-5.2 and Kimi K2.6 and were principally collected on June 24, July 4, July 8 and July 14. Together said the collection had been authorized for testing. [Together AI's disclosure](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026).

An AI coding agent inadvertently included a credential in a public GitHub repository. Automated scanning caught it, and the commit was reverted. Nevertheless, someone obtained the exposed credential and downloaded the stored samples. Together said the party then examined the samples for credentials and tested some of them.

The company worked with external investigators and law enforcement. At disclosure, it had not established additional prompt leakage beyond the incident, and its review of potentially sensitive information was ongoing. It committed to notifying affected customers as necessary.

## Why reverting the change was not enough

Public source control is a distribution surface. A credential that is briefly published may be copied before a correction removes it from ordinary view. Reversion does not change whether the credential remains usable.

The credential exposure was inadvertent. The subsequent unauthorized collection of prompt samples was a separate human threat action. The two events are connected, but the coding assistant should not be described as intentionally stealing the data.

Together reported moving toward narrower or shorter-lived access, more credential scanning, stronger coding-agent development controls and zero data retention by default for new accounts. Customers handling sensitive information were advised to enable that setting.

## A broader privacy lesson

Businesses adopting AI should review what is retained, for how long and for what purpose. They should avoid including live credentials in prompts wherever possible, and ensure any sensitive testing samples are protected as carefully as the underlying production information.

The incident is a reminder that prompt privacy is not merely a model feature. It depends on the entire data lifecycle, including the systems used to improve and operate AI applications.
