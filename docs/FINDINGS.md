# Findings & Defensive Recommendations

## Vulnerability
The baggage handling PLC communicates over **Modbus TCP (port 502)**, a protocol
with **no authentication and no encryption**. Any device on the OT network can
read and write PLC coils without credentials. In this lab, an attacker on the OT
network forced the Belt Motor and Sorting Gate ON without any authorization.

- Severity: **High** (direct manipulation of a physical safety-critical process)
- Affected asset: Baggage Handling System PLC (172.20.20.10)
- Attack vector: unauthenticated Modbus write from OT network host (172.20.20.1)

## Recommendations

| # | Control                      | What to do                                                        |
|---|------------------------------|-------------------------------------------------------------------|
| 1 | Network segmentation         | Separate IT and OT networks; firewall between them (Purdue model).|
| 2 | Restrict Modbus access       | Allow port 502 only from the authorized SCADA/HMI host (allowlist).|
| 3 | Protocol security            | Use Modbus/TCP Security (TLS) or a secure gateway where supported.|
| 4 | Continuous monitoring (IDS)  | Deploy OT-aware IDS to alert on unauthorized writes (as in this lab).|
| 5 | Logging & forensics          | Log all control-command changes with timestamp and source for investigation.|
| 6 | Least privilege              | Engineering workstations only; no general IT access to the OT VLAN.|
| 7 | Physical & change control    | Restrict who can issue control commands; review PLC program changes.|

## Why this matters for aviation
A baggage handling system is safety- and revenue-critical. An unauthorized write
can stop sorting, misroute bags, or create a safety hazard. The same weakness
(unauthenticated OT protocols) applies across aviation, oil & gas, and utilities,
which is why OT security is a priority for UAE critical-infrastructure operators.
