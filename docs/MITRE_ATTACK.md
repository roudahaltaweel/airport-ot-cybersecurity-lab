# MITRE ATT&CK for ICS — Attack Mapping

This lab reproduces a real OT attack chain against a baggage handling system
(PLC speaking Modbus TCP). Each step below is mapped to MITRE ATT&CK for ICS.

| # | Lab action (script)              | Tactic                | Technique ID | Technique name                 |
|---|----------------------------------|-----------------------|--------------|--------------------------------|
| 1 | nmap scan of OT network          | Discovery             | T0846        | Remote System Discovery        |
| 2 | nmap port/service scan (502)     | Discovery             | T0840        | Network Connection Enumeration |
| 3 | Connect to Modbus 502 (no auth)  | Initial Access        | T0886        | Remote Services                |
| 4 | read_plc.py (read coils)         | Collection            | T0801        | Monitor Process State          |
| 5 | attack_belt.py (write_coil)      | Impair Process Control| T0855        | Unauthorized Command Message   |
| 6 | Forcing Belt Motor / Sorting Gate| Impair Process Control| T0831        | Manipulation of Control        |
| 7 | Baggage system forced ON         | Impact                | T0880        | Loss of Safety                 |
| 8 | Operations disrupted             | Impact                | T0828        | Loss of Productivity & Revenue |

## Root cause
Modbus TCP (port 502) has **no authentication and no encryption**. Any host on
the OT network can read and write PLC coils. This is the core vulnerability the
whole attack chain depends on.

## Detection & response (this lab)
- Detection: ids_detector.py — polls coils and raises [ALERT] on any unauthorized state change.
- Forensics: run_incident.py / forensic_logger.py — logs baseline, attack time, and evidence (source IP, port, no-auth) to incident_log.txt.
