# MITRE ATT&CK for ICS — Attack Mapping

This lab reproduces a realistic OT attack chain against a baggage handling system
(PLC speaking Modbus TCP). Each step below is mapped to MITRE ATT&CK for ICS.

| # | Lab action (script)                | Tactic                 | Technique ID | Technique name                 |
|---|------------------------------------|------------------------|--------------|--------------------------------|
| 1 | nmap scan of OT network            | Discovery              | T0846        | Remote System Discovery        |
| 2 | nmap port/service scan (502)       | Discovery              | T0840        | Network Connection Enumeration |
| 3 | Connect to Modbus 502 (no auth)    | Initial Access         | T0886        | Remote Services                |
| 4 | read_plc.py (read coils)           | Collection             | T0801        | Monitor Process State          |
| 5 | attack_belt.py (write_coil)        | Impair Process Control | T0855        | Unauthorized Command Message   |
| 6 | Forcing Belt Motor / Sorting Gate  | Impair Process Control | T0831        | Manipulation of Control        |
| 7 | stealth_attack.py (spoof HMI regs) | Impair Process Control | T0832        | Manipulation of View           |
| 8 | Baggage system forced ON           | Impact                 | T0880        | Loss of Safety                 |
| 9 | Operations disrupted               | Impact                 | T0828        | Loss of Productivity & Revenue |

## Root cause
Modbus TCP (port 502) has no authentication and no encryption. Any host on the OT
network can read and write PLC coils and registers. This is the core vulnerability
the whole attack chain depends on.

## Detection and response (this lab)
- Detection: ids_detector.py polls coils and raises an alert on any unauthorized state change.
- Defeating stealth: the Manipulation of View attack spoofs the HMI display registers, but
  detection reads the actual actuator coils (ground truth), so the attack is still exposed.
- Prevention: modbus_firewall.py blocks unauthorized write commands at the protocol level.
- Forensics: run_incident.py logs baseline, attack time, and evidence (source IP, port, no-auth).
