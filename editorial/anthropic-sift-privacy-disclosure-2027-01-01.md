# Anthropic discloses Claude chat titles and some location data were shared with a fraud-prevention vendor

Anthropic has disclosed a second privacy problem involving its efforts to detect fraud on Claude. This time, the issue was an unintended transfer of information about users' interactions to Sift, a third-party service that helps identify fraudulent accounts. It is distinct from the recently withdrawn device-fingerprinting experiment.

In its [updated Help Center notice](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider), Anthropic confirmed that titles associated with chats, projects and artifacts were transmitted unnecessarily. The company also identified certain page URLs and restricted instances of mobile location data. The revised notice specifically says complete chat conversations and API request and response bodies were not transmitted as part of this problem. That distinction matters, but it does not make the information harmless.

## A title is not necessarily just metadata

A conversation's title may identify what someone is working on long before a reader opens the conversation itself. A title generated from a sensitive question can even reproduce the user's language. Similarly, a page address can carry more information than the website's domain. Anthropic's notice says URLs with pre-populated prompts and some Console query information could have been included.

The provider lists affected surfaces separately: the main web and desktop applications across all plans from June 2024 through December 2026, Claude Code's web application from January through May 2026, its desktop integration throughout 2026, and Claude Duet on web and desktop from September through December 2026. It excludes title sharing via the Claude API, several managed cloud platforms, terminal Claude Code, Desktop's third-party mode and Claude for Government. The location issue concerns certain mobile versions released between September 2025 and July 2026 where a user had enabled location access. These are company-disclosed windows, not a count of affected people.

Anthropic says Sift is cooperating with deletion and has said it did not train on the title data. We have not independently verified those assurances or the completion of deletion.

## A broader review after two incidents

This incident follows Anthropic's December 29 acknowledgment of an overbroad anti-abuse device check, covered separately in [HomeForge's report on the withdrawn experiment](https://estivonponcho.github.io/homeforge/articles/anthropic-claude-device-fingerprinting-withdrawn-2026-12-29.html). The two events should not be conflated: the earlier check collected information about devices for the provider, while the new disclosure concerns information sent to an outside vendor.

[Reuters reported](https://www.reuters.com/business/anthropic-audit-data-practices-vendor-ties-after-privacy-incidents-2027-01-01/) that Chief Technology Officer Rahul Patil announced a review of vendors and data collection, with plans to publish privacy principles and invest in remediation. These are commitments rather than evidence that the reviews are finished.

The more general issue is the difference between the data a security integration can receive and the data it actually needs. Fraud controls can protect legitimate users from abuse without collecting every application field. A useful review would inventory each outbound field and receiving service, document its purpose and retention, test whether sensitive values are excluded, and verify deletion beyond the issuing application.

## What users and organizations can do

Anthropic's notice advises mobile customers to update to version 1.260709 or newer, and web and desktop customers to refresh tabs or restart the application. Customers with questions about their organization's exposure can consult the official notice and their account team. Those actions address current application behavior; they cannot by themselves prove what was previously collected or deleted.

For organizations adopting AI products, the lesson is broader than Claude: evaluate telemetry and fraud services alongside model privacy promises. While keeping full conversations private is important, the surrounding information can be sensitive in its own right.

**Reporting note:** The newly disclosed transfer is based on Anthropic's account and independent reporting of its response. It is not evidence of a wider external compromise or the use of the affected data for training.
