# Anthropic withdraws Claude's device-check test after privacy backlash

Anthropic has disabled a device-checking experiment in its Claude applications after users raised concerns about the breadth of information the software could inspect. The December 29 response is significant for an industry increasingly asking users to install AI assistants on machines that contain their most sensitive work.

In its [December 29 support notice](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), Anthropic said it was testing a way to identify mass-created accounts and unauthorized resellers. It acknowledged that the code exceeded what it needed for the experiment, ended collection, and said it was deleting the resulting data. [The Verge](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner) and [CyberScoop](https://cyberscoop.com/anthropic-removes-system-fingerprinting-check-claude-apps-apology/) separately reported the discovery and subsequent response.

## What Anthropic says happened

According to the company, the desktop experiment ran December 15–27 and involved fewer than 10% of eligible consumer accounts using Claude Desktop, including Free, Pro, Max and Ultra. Team, Enterprise, API and terminal-based Claude Code accounts were excluded. A consumer account used on a workplace machine could still have been selected.

The company describes collecting hardware characteristics, hashed device identifiers, security and network configuration, region information and indications of remote access or device management. Anthropic says it did not access chat contents, documents or typed material, and that the check could not operate the computer. It also disclosed a similar disabled experiment in its iOS and Android apps; the mobile scope is not specified in the notice.

Anthropic says updating the desktop app removes the inactive code, and forthcoming mobile updates will remove its equivalent. The company says it is deleting information collected in the experiment, subject to legal retention requirements. Its statement is not an independent audit of the collected records.

## Why the distinction matters

This should not be confused with a confirmed external data breach. The problem is different: a trusted application collected device information for its provider's own security purposes.

Fraud prevention is a legitimate objective. When providers cannot identify abusive account farms, legitimate users may face additional friction and service restrictions. But a tool that can fingerprint its host creates a separate privacy concern even if identifiers are obscured. A device's configuration can reveal patterns about how and where people work without disclosing the documents they have written.

The question is therefore not only whether the data was used maliciously. It is whether the scope was justified and intelligible to the people using the product. A provider could design a test with narrowly scoped collection, retention limits, documented eligibility and a way for customers to understand what has changed. Those are design questions, rather than proof that Anthropic had malicious intent.

## What to watch

Anthropic has promised greater transparency about similar tests. Its response will be easier to assess if it explains data minimization, how personal and managed devices are handled, retention, and the extent of mobile collection. Independent validation of the removal and disposal process would strengthen confidence in its remediation.

For now, Claude Desktop users can follow the [official update instructions](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) to remove the inactive code. Organizations should treat this episode as a reminder to evaluate desktop AI assistants as installed software, not merely as websites. Local applications can change what is possible to collect. That power needs a clear explanation before it is used.

**Reporting note:** Anthropic's description of the experiment and data handling is the company's account; the reported discovery and backlash are independently reported, but the deletion process has not been independently verified here.
