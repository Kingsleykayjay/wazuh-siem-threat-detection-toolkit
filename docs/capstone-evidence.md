# Capstone evidence and provenance

Source: Kingsley Nwosuagwu, *SOC Analysis Capstone Project Report: Detection of Unauthorized Netcat Activity Using Wazuh SIEM*, dated March 14, 2026.

This initial release independently summarizes the capstone and transcribes its short custom detection rule as observed in the running manager on December 30, 2026. It does not distribute course slides, reports, screenshots or raw logs.

The report describes an Ubuntu 22.04 endpoint, Wazuh manager/dashboard and a separate simulation VM. It reports rule 100500, level 12, a successful manager configuration check, and indexed alerts containing the expected process signature. The report also lists automated response as a future enhancement. Therefore this package does not claim an automated response feature was successfully tested.

The report alone does not establish the historical version or independently reproduce every historical finding. The original VM was subsequently confirmed to be Wazuh 4.14.1, and the rule was validated through the live syntax checker and a positive synthetic Logtest event. See [live validation](live-validation.md). A basic listener and a TCP connection alone do not establish remote shell access; evidence of command execution would be needed for that stronger claim.

Real alert screenshots and original configuration files may be added only after obtaining permission and redacting identifying host details, IPs, account names, keys, tokens, internal paths and other sensitive material. Preserve copies privately.

The example records in this package are newly authored synthetic test data, not original alert logs. No external usage metrics or community impact are represented.
