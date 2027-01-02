# Codex desktop analytics bug sent code changes despite opt-out, OpenAI says

A researcher reported that the Codex desktop application transmitted plaintext Git working-tree changes in analytics requests even when analytics and model-training settings were disabled. OpenAI's reported response says the feature has been disabled and data collected through it is being deleted. The case underscores why privacy controls need to be tested at the point where data leaves a device, not just in the settings screen.

## What the researcher observed

The [original repository issue](https://github.com/openai/codex/issues/71902), opened December 31, describes controlled tests performed December 30 in an isolated Linux ARM64 environment with synthetic test files. Across four captured requests, the researcher reported seeing changes from new and tracked files, including edits made between agent turns. The reported requests were associated with analytics even though two relevant configuration flags were set to false.

The tests demonstrate a reported transmission problem under those specific conditions. They do not establish that every Codex user was affected, that any real credential was present in the captured requests, or that the transmitted data was used for model training. The researcher intentionally used artificial data rather than an actual secret.

## What OpenAI has said

[Notebookcheck's January 1 report](https://www.notebookcheck.net/ChatGPT-Desktop-sent-plaintext-Git-code-to-OpenAI-even-with-training-and-analytics-off.1493159.0.html) and [RuntimeWire's coverage](https://runtimewire.com/article/openai-says-it-is-deleting-codex-code-collected-while-analytics-was-off) attribute a response to OpenAI's Codex leadership. The reported statement says the bug was introduced in June 2026, that server-side training preferences remained honored, that the feature was switched off, and that the company is discarding affected events and deleting previously collected data. The company also committed to an audit. These are reported company statements, not an independently verified deletion audit or an estimate of the incident's scope.

Neither report establishes how many accounts were affected or the complete list of affected client versions. The [public response referenced in the original issue](https://x.com/thsottiaux/status/2138705110570336332) is the relevant statement to watch for further details.

## What developers should do

The immediate lesson is not that using a coding assistant automatically exposes every repository. It is that an opt-out and actual data transmission are separate controls, and both need verification.

- Keep credentials and other sensitive data outside repository working trees, including untracked temporary files.
- Check the vendor's current client release and incident updates, especially if your organization handles confidential source code.
- If there is credible evidence that a particular secret was exposed, follow your organization's incident response process and rotate that credential. Avoid assuming a general report establishes a specific compromise.

For organizations adopting local coding agents, the case is a reminder to verify network behavior, configuration enforcement, and retention commitments independently, especially when an agent runs with broad filesystem access. The reported mitigation is encouraging; a clear account of affected versions and the completed deletion audit would provide stronger evidence.
