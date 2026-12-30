# Live Wazuh validation

Date: December 30, 2026. Environment: Wazuh 4.14.1 original capstone virtual machine. Its virtual network cable was disconnected for offline validation. The operator ran the checks on the existing guest from its console; no Wazuh rule changes were made.

## 1. Existing configuration recovery

The existing manager rule was displayed from `/var/ossec/etc/rules/local_rules.xml`. The package transcribes the observed XML, including the trailing comma in the group name. This is a console transcription, not a byte-for-byte file transfer.

| Field | Observed |
| --- | --- |
| Group | process_monitoring, |
| Rule ID | 100500 |
| Level | 12 |
| Match | nc -lvp |
| Description | Netcat listener detected - possible backdoor |

## 2. Manager syntax validation

Command: `sudo /var/ossec/bin/wazuh-analysisd -t`.

Observed exit code: `0`. The console showed no reported errors. This validates the existing manager configuration at the time of testing, not every possible future deployment.

## 3. Positive synthetic rule-engine validation

Wazuh Logtest version 4.14.1 received synthetic text containing the literal rule signature. The console displayed the event as `test event: nc -lvp/n` (the literal trailing /n resulted from the typed format string). No Netcat process was executed and no network connection was made.

Observed outcome, transcribed from the console:

```text
Phase 1: Completed pre-decoding.
Phase 2: Completed decoding.
  No decoder matched.
Phase 3: Completed filtering (rules).
  id: '100500'
  level: '12'
  groups: ['process_monitoring']
  firedtimes: '1'
  mail: 'True'
Alert to be generated.
```

The rule engine matched the expected rule ID and severity; no decoder matched, as expected for the unstructured synthetic text. This test does not demonstrate that the email was sent, any actual indexed alert was delivered, a real endpoint process was executed, or automated containment occurred.

## Remaining validation

Run genuine negative and variant tests in Wazuh; independently verify fresh endpoint telemetry and dashboard alert delivery when the authorized lab is connected appropriately. The offline Python smoke tests cover the XML and literal-text behavior only.

No raw logs, screenshots, login details, IP addresses or other private system metadata are distributed here.
