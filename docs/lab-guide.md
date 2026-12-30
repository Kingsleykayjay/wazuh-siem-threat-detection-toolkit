# Defensive lab guide

## Prerequisites

Use a disposable, authorized Linux endpoint and an isolated Wazuh lab. Do not run simulations on production or third-party systems. Choose instructions for your installed Wazuh version: the capstone used legacy XML-style detection configuration, and newer Wazuh versions may use different interfaces.

## Validate the telemetry path first

1. Confirm the Wazuh agent is enrolled, active and reporting. On a system using systemd the agent service status can be checked with `sudo systemctl status wazuh-agent`.
2. Configure process telemetry using the official documentation for your Wazuh version. Verify that process command output reaches the manager before testing a detection. Polling is not the same as monitoring every process execution.
3. Preserve your existing manager configuration and inspect custom rule IDs for conflicts. The included XML is a fragment: merge it into the local rule collection rather than overwriting existing rules. Do not assume that version support, paths or service controls match your installation.
4. Validate the rule using the installed manager's supported syntax checker. The historical capstone report described `sudo /var/ossec/bin/wazuh-analysisd -t` on its manager. Check the current version's documentation before repeating this step.
5. Use the installed version's log-test facility with a synthetic process log containing the signature in the XML; compare with a benign negative example. Record the decoded source, rule ID, severity, timestamp and whether the expected rule or another rule matched.
6. In a disposable lab only, apply the validated change following the installed version's documented rule deployment procedure. Confirm that agent health and ordinary alerts still work.
7. Inspect the resulting alert in the dashboard or logs. The historical capstone filtered its dashboard by `rule.id:100500`. New schema versions may use different field names.
8. Roll back the change if alerts, parsing or service health are affected.

## Integration test matrix

| Case | Expected outcome | Current status |
| --- | --- | --- |
| XML parses | Well-formed configuration | Offline tested |
| Synthetic positive and negative text | Matches intended literal substring | Offline tested |
| Manager validation | No configuration errors | Passed on Wazuh 4.14.1, December 30, 2026 |
| Wazuh rule-engine positive test | Expected rule ID and severity | Passed on one synthetic sample, December 30, 2026 |
| Wazuh rule-engine negative and variant tests | No inappropriate matches; characterize gaps | Pending in Wazuh (offline text fixtures tested) |
| Agent-to-manager telemetry | Endpoint process signal arrives | Historical result reported; rerun required |
| Dashboard alert review | Alert can be found and triaged | Historical result reported; rerun required |
| Automated response | Safe behavior, rollback and no unintended disruption | Out of scope / not verified |

Use only non-sensitive synthetic samples in the repository. Record your Wazuh version, test date, configuration differences, expected and actual results and reviewer.
