# Risk Assessment

Qualitative risk assessment for the airport baggage-handling OT system. Risk = Likelihood x Impact, rated Low / Medium / High / Critical.

## Assets
- Baggage-handling PLC (controls the belt motor and the sorting gate)
- Modbus TCP control network
- HMI / operator display

## Risk register
| ID | Threat                                   | Vulnerability                       | Likelihood | Impact | Risk     | Mitigation in lab |
|----|------------------------------------------|-------------------------------------|------------|--------|----------|-------------------|
| R1 | Unauthorized command to the PLC          | Modbus has no authentication        | High       | High   | Critical | Firewall allowlist + write-code blocking |
| R2 | Eavesdropping on control traffic         | Modbus is plaintext (no encryption) | Medium     | Medium | Medium   | Network segmentation (IT / OT zones) |
| R3 | Operator deceived by spoofed HMI (T0832) | HMI trusts PLC registers            | Medium     | High   | High     | Ground-truth coil reads; protective controller |
| R4 | Physical process sabotage (belt / gate)  | PLC accepts any write               | High       | High   | Critical | Protective controller auto-revert to SAFE |
| R5 | Attack goes unnoticed                    | No native OT monitoring             | High       | High   | Critical | IDS + SOC dashboard + forensic logging |

## Residual risk
After the lab's controls, R1, R4 and R5 drop from Critical to Low-Medium: writes from unknown hosts are blocked, unauthorized changes are reverted within one poll cycle, and every event is detected and logged. R2 is the hardest to remove fully, because Modbus cannot be encrypted without a gateway; segmentation keeps it acceptable.

## Priority recommendations
1. Keep the OT zone isolated behind the Modbus conduit (the highest-value control).
2. Add authentication at a protocol gateway where budget allows (closes the FR1 gap).
3. Forward IDS and firewall logs to a central SIEM for long-term correlation.
