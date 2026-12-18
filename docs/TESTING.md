# Automated Security Tests

security_tests.py runs four automated checks against the running lab and prints a numeric pass/fail result. It is repeatable: anyone who clones the repo and starts the lab can re-run it and get the same verdicts.

## What each test checks
| ID | Test                          | Expected | Why it matters |
|----|-------------------------------|----------|----------------|
| T1 | PLC baseline read             | PASS     | Confirms the PLC is reachable and returns coil state |
| T2 | Unauthenticated write accepted| PASS     | Proves the core vulnerability: Modbus accepts any write, no auth |
| T3 | Read allowed via firewall     | PASS     | Confirms legitimate monitoring traffic still passes |
| T4 | Write blocked via firewall    | PASS     | Confirms the firewall rejects writes from unauthorized sources |

## Latest run (results with numbers)
    [PASS] T1 PLC baseline read            coils=[False, False]
    [PASS] T2 Unauthenticated write accepted   attacker forced coil 0 ON (no auth)
    [PASS] T3 Read allowed via firewall    latency = 5.8 ms
    [PASS] T4 Write blocked via firewall   unauthorized source rejected

    RESULT: 4 / 4 tests passed

## How to run
    python3 security_tests.py

## Reading the results
T2 passing is the attacker's success (the vulnerability is real); T3 and T4 passing are the defender's success (reads pass, unauthorized writes are blocked at about 6 ms added latency). Together they show both sides of the lab working as designed.
