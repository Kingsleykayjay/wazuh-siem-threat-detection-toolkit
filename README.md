# Wazuh SIEM Threat Detection Toolkit

An educational defensive-security project by Kingsley Nwosuagwu, based on a controlled SOC analysis capstone completed in March 2026.

## Purpose

Give SOC learners a small, reproducible starting point for detecting suspicious Linux process activity using Wazuh. The first use case is a narrow Netcat listener signature. A match is a triage signal, not proof of unauthorized access or compromise.

## Lab architecture

```mermaid
flowchart LR
  A[Ubuntu 22.04 endpoint] -->|Process monitoring telemetry| B[Wazuh manager]
  B -->|Rule evaluation and alerts| C[Wazuh dashboard]
  C --> D[Analyst triage]
```

The original lab also used a separate simulation VM on an isolated network. The recovered Wazuh virtual machine was confirmed to run version 4.14.1 on December 30, 2026.

## What's included

| File | Purpose |
| --- | --- |
| [rules/local_rules.xml](rules/local_rules.xml) | Original custom rule transcribed from the running manager console and cross-checked against the capstone |
| [docs/lab-guide.md](docs/lab-guide.md) | Defensive validation and setup guidance |
| [docs/capstone-evidence.md](docs/capstone-evidence.md) | Historical outcomes, fresh verification and evidence limitations |
| [docs/live-validation.md](docs/live-validation.md) | Fresh manager syntax and synthetic rule-engine validation |
| [docs/incident-response.md](docs/incident-response.md) | Proposed analyst workflow and safe response roadmap |
| [examples/process-events.json](examples/process-events.json) | Synthetic positive and negative log-text examples |
| [tests/test_rule.py](tests/test_rule.py) | Local XML and literal-signature smoke tests |

## Quick start: offline tests

Run from the root using Python 3 (standard library only):

```sh
python -m unittest discover -s tests -v
```

The smoke tests validate the XML structure and the intended narrow literal signature against synthetic data. They do not simulate the Wazuh rule engine, agent telemetry, or active response. See the lab guide for integration validation before deployment.

## What the capstone reported

- An Ubuntu 22.04 Wazuh agent was running and communicating with its manager.
- Rule 100500, severity 12, was created and passed a manager syntax check.
- The test produced an alert for the monitored process signature; the report records confirmation in the Wazuh dashboard and alert logs.

These are historical project-report statements, not new measurements.

## Live verification (December 30, 2026)

In the original Wazuh 4.14.1 VM with its virtual network cable disconnected, the existing rule was displayed from the manager configuration and transcribed into this package, including its trailing group-name comma. The manager syntax checker returned exit code 0. Wazuh Logtest matched a harmless synthetic event to rule 100500 at level 12 and reported that an alert would be generated. See [live validation evidence](docs/live-validation.md). This confirms positive rule-engine behavior on that sample, not end-to-end alert delivery, broad detection coverage or automated response. No users, external adoption, downloads, production effectiveness or response latency are asserted.

## Limitations

Netcat is a legitimate tool. The rule is intentionally narrow and may match benign administration or miss variant syntax, alternate tools, short-lived processes and absent telemetry. Review alert context, tune locally and verify rule-ID conflicts. Automated blocking is not implemented in this initial release.

## References

- [Wazuh command monitoring](https://documentation.wazuh.com/current/user-manual/capabilities/command-monitoring/index.html)
- [Wazuh process-detection proof of concept](https://documentation.wazuh.com/current/proof-of-concept-guide/detect-unauthorized-processes-netcat.html)
- [Wazuh documentation](https://documentation.wazuh.com/)

Wazuh is a third-party open-source platform. This independent educational toolkit is not endorsed by Wazuh or 10Alytics.

## Contributions and license

Contributions should be reproducible, defensive and documented. See [CONTRIBUTING.md](CONTRIBUTING.md).

The original toolkit code and documentation are available under the [MIT License](LICENSE). Third-party software and materials remain subject to their own licenses. See the [validation roadmap](docs/validation-roadmap.md) for planned work.
