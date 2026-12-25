#!/usr/bin/env python3
"""Safety-Aware Incident Response Engine with Human-in-the-Loop approval.

Policy:
  - SAFETY actions (return the physical process to a safe state) run AUTOMATICALLY - fail-safe.
  - SECURITY actions (block a source, isolate a host) WAIT for operator approval - alert-only.

Protect the physical process first, but never take a disruptive security action on the
control network without a human in the loop.
Run with --interactive to type the approvals yourself; otherwise a scripted demo runs.
"""
import sys

def classify(event):
    if event["unsafe_state"]:
        return "CRITICAL"
    if event["type"] in ("write", "flood"):
        return "HIGH"
    return "MEDIUM"

def operator_approval(prompt, auto=None):
    if auto is not None:
        print(f"    OPERATOR> {prompt} [y/n]: {auto}"); ans = auto
    else:
        ans = input(f"    OPERATOR> {prompt} [y/n]: ").strip().lower()
    return ans.startswith("y")

def handle(event, auto=None):
    sev = classify(event)
    print(f"\n[ALERT] {event['type']} detected  (severity {sev})  src={event['src']}")
    if sev == "CRITICAL":
        print("    SAFETY ACTION (automatic, fail-safe): revert belt + gate to SAFE state  [DONE]")
        print("    Operator notified for post-incident review.")
        return "auto_safe_state"
    action = {"HIGH": "block source + isolate", "MEDIUM": "block source"}[sev]
    if operator_approval(f"Approve security response: {action}?", auto):
        print(f"    RESPONSE (operator approved): {action}  [DONE]"); return "approved"
    print("    RESPONSE HELD: no action taken, logged for review."); return "denied"

DEMO = [
    ({"type": "stealth", "unsafe_state": True,  "src": "172.20.20.1"}, None),
    ({"type": "recon",   "unsafe_state": False, "src": "172.20.20.1"}, "y"),
    ({"type": "anomaly", "unsafe_state": False, "src": "10.0.0.50"},   "n"),
]

if __name__ == "__main__":
    interactive = "--interactive" in sys.argv
    print("=== Safety-Aware Incident Response Engine (Human-in-the-Loop) ===")
    for ev, auto in DEMO:
        handle(ev, None if interactive else auto)
    print("\nSummary: safety actions are automatic (fail-safe); security actions wait for operator approval.")
