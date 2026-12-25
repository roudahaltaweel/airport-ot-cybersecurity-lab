# Safety-Aware Incident Response Engine (Human-in-the-Loop)

response_engine.py decides how to respond to a detected event, keeping a human in the loop for security actions.

## Policy
| Severity | Trigger                                   | Action |
|----------|-------------------------------------------|--------|
| CRITICAL | process is physically unsafe (belt/gate forced on) | Automatic fail-safe: revert to SAFE state at once, then notify the operator |
| HIGH     | overt attack (write, flood)               | Recommend block + isolate; wait for operator approval |
| MEDIUM   | recon or AI anomaly                       | Recommend block; wait for operator approval |

## Why human-in-the-loop
Safety actions must be instant and automatic - a running belt cannot wait for a click. But security actions (blocking, isolating) can disrupt operations or act on a false positive, so an operator confirms them. This matches the SOC course conclusion that analysts, not tools, make the containment decision, and standard OT guidance that control-network actions need an engineer.

## Example run
    [ALERT] stealth detected (severity CRITICAL)
        SAFETY ACTION (automatic, fail-safe): revert belt + gate to SAFE state [DONE]
    [ALERT] recon detected (severity MEDIUM)
        OPERATOR> Approve security response: block source? y -> [DONE]
    [ALERT] anomaly detected (severity MEDIUM)
        OPERATOR> Approve security response: block source? n -> HELD (false positive caught by the human)

## How to run
    python3 response_engine.py               # scripted demo
    python3 response_engine.py --interactive  # type the approvals yourself
