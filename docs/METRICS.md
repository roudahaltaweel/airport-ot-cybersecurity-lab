# Security Performance Metrics

Consolidated metrics for the lab. Detection figures are recomputed from the generated dataset (reproducible); response-time figures are derived from the lab's measured firewall latency and poll cycle.

| Metric | Value | Source |
|--------|-------|--------|
| Attack Detection Rate (rule + AI) | 95.2% | compare.py on held-out test set |
| False Positive Rate | 2.2% | compare.py |
| Attack Prevention Rate (unauthorized writes) | 100% | firewall blocks every unauthorized write (security_tests.py) |
| Recovery Success Rate | 100% | protective controller reverts to safe state |
| MTTD - firewall (inline) | 5.8 ms | measured firewall latency |
| MTTD - IDS / AI (polling) | 0.5 s | half the 1 s poll cycle on average |
| MTTR - auto safe-state revert | 1.05 s | one poll cycle plus revert |

## Before vs after controls
|                    | Before   | After     |
|--------------------|----------|-----------|
| Unauthorized write | succeeds | blocked   |
| Attack detection   | 0%       | 95%       |
| Process recovery   | manual   | automatic |

## How to run
    cd ai
    python3 metrics.py

## Note
Response-time metrics depend on the defense_monitor poll interval (1 s here); a shorter interval lowers MTTD and MTTR at the cost of more polling.
