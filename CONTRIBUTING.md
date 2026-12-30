# Contributing

After public release, propose defensive detection improvements, test cases or documentation corrections through issues and pull requests.

- Explain the problem, intended behavior and known limitations.
- Include synthetic or properly redacted samples only.
- Provide repeatable testing steps and state whether Wazuh integration tests were performed.
- Do not submit secrets, live customer logs, third-party course files or material you lack permission to publish.
- Do not include offensive tooling, unauthorized-access procedures or destructive automation.
- A maintainer should review the change and verify that it does not introduce unsafe operational behavior.

Run `python -m unittest discover -s tests -v` before proposing changes.
