# Analyst response and improvement roadmap

A process-signature alert indicates a need to investigate, not an established compromise.

1. Confirm event source, agent health, process context and timestamps.
2. Determine if the tool use is approved and verify the system owner's expected activity.
3. Review relevant endpoint and network telemetry under the organization's incident policy.
4. Preserve necessary evidence securely and record the triage outcome.
5. Escalate suspicious activity to the authorized incident owner; contain only after appropriate approval and verification.
6. Tune the rule based on observed false positives and document detection gaps.

## Planned enhancements

- Improve process identification and precision without claiming broad coverage.
- Expand the documented Wazuh 4.14.1 positive rule-engine test with negative and variant cases.
- Assess safe active-response options in a disposable lab, including allowlists, false positives, rollback and manual review. Do not blindly block systems or network addresses based on a text match.
- Document validated changes and publish reproducible releases.
