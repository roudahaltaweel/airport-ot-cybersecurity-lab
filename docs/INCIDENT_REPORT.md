# Security Incident Report

**Incident ID:** OT-2026-001
**Classification:** High — Unauthorized Control-System Manipulation
**Affected system:** Baggage Handling System (PLC over Modbus TCP)
**Prepared by:** Rawda Ali, Security Analyst
**Status:** Resolved — contained by automated protective controls

## 1. Executive Summary
An unauthorized actor on the OT network issued Modbus write commands to the baggage
handling PLC and forced the Belt Motor and Sorting Gate into an ON state without
authorization. The activity was detected by the IDS, blocked by a protocol-aware
Modbus firewall and an automated protective controller, and fully documented by the
forensic logger. The absence of authentication and encryption on the Modbus channel
was the root enabler.

## 2. Incident Timeline (UTC+4)
| Time     | Event                                                         |
|----------|---------------------------------------------------------------|
| 14:02:50 | Baseline established — Belt OFF, Gate OFF (normal operation)   |
| 14:02:52 | Unauthorized Modbus write detected from 172.20.20.1           |
| 14:02:52 | Belt Motor and Sorting Gate forced ON                         |
| 14:02:53 | Protective controller reverted actuators to SAFE (OFF)        |
| 14:02:53 | Forensic evidence recorded to incident_log.txt                |

## 3. Technical Analysis
- Target: PLC at 172.20.20.10, TCP port 502 (Modbus).
- Vector: the attacker connected to the open Modbus service and sent a Write Single
  Coil request (function code 5) to coil address 0.
- Why it worked: Modbus TCP provides no authentication and no encryption, so any host
  on the OT network can read or write PLC coils.
- Effect: the physical baggage process was placed under attacker control.

## 4. Indicators of Compromise (IOCs)
| Indicator       | Value                                       |
|-----------------|---------------------------------------------|
| Source host     | 172.20.20.1                                 |
| Target host     | 172.20.20.10                                |
| Protocol / port | Modbus TCP / 502                            |
| Function code   | 5 (Write Single Coil)                       |
| Affected assets | Belt Motor (coil 0), Sorting Gate (coil 1)  |

## 5. MITRE ATT&CK for ICS Mapping
| Tactic                 | Technique                        | ID    |
|------------------------|----------------------------------|-------|
| Discovery              | Remote System Discovery          | T0846 |
| Initial Access         | Remote Services                  | T0886 |
| Impair Process Control | Unauthorized Command Message     | T0855 |
| Impair Process Control | Manipulation of Control          | T0831 |
| Impact                 | Loss of Safety                   | T0880 |
| Impact                 | Loss of Productivity and Revenue | T0828 |

## 6. Impact Assessment
- Safety: a baggage system forced ON without control poses a physical hazard.
- Operational: sorting disruption, potential bag misrouting, and downtime.
- Severity: High — direct manipulation of a safety-critical physical process.

## 7. Detection and Response
- Detection: ids_detector.py raised an alert on the unauthorized state change.
- Containment: defense_monitor.py reverted the actuators to a safe state within one second.
- Prevention: modbus_firewall.py blocks write commands from non-allowlisted hosts.
- Evidence: run_incident.py captured baseline, attack time, source, and method.

## 8. Recommendations
1. Segment IT and OT networks with a firewall between them (Purdue model).
2. Restrict Modbus port 502 to authorized SCADA/HMI hosts via an allowlist.
3. Deploy a protocol-aware OT firewall in front of PLCs (demonstrated in this lab).
4. Use Modbus/TCP Security (TLS) or a secure gateway where supported.
5. Continuously monitor control-command changes with an OT-aware IDS.
6. Log all control events with timestamp and source for forensic readiness.

## 9. Conclusion
The incident confirmed that unauthenticated OT protocols allow trivial, high-impact
manipulation of physical systems. Layered detective, responsive, and preventive
controls contained the attack and preserved forensic evidence. The primary long-term
fix is network segmentation with authenticated, access-controlled communication to the PLC.

---
Prepared by Rawda Ali — Cybersecurity, Higher Colleges of Technology (HCT), UAE
