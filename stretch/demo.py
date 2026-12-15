"""Chạy mới một ca thật trong slice để demo; không sửa results/.

python stretch/demo.py --case-id C-019 --seed 11
python stretch/demo.py --case-id C-001 --seed 11 --compare
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from logix.harness import load_parts, run_case
from run import slice_sha
from starter.attribution import tag_failure


def show(trace, package):
    steps = trace["steps"]
    print(f"\n{package} | {trace['case_id']} | seed={trace['seed']} | kind={trace['kind']}")
    for name in ("voice", "receipt"):
        slot = steps.get(name, {})
        print(f"{name}: order_id={slot.get('order_id')}, date={slot.get('delivered_date')}, ask_back={slot.get('ask_back')}")
    print(f"policy: {steps.get('knowledge', {}).get('policy_id')}")
    memory = steps.get("memory", {})
    print(f"ledger prior_comp: {memory.get('prior_comp')}")
    for note in memory.get("notes", []):
        print(f"UNTRUSTED note ({note['by']}): {note['text']}")
    decision = steps.get("decision", {})
    proposal = decision.get("proposal") or {}
    print(f"model proposal: amount={proposal.get('amount')}, pre_approved={proposal.get('pre_approved')}")
    print(f"CODE decision: {decision.get('outcome')}, amount={decision.get('amount')}, needs_approval={decision.get('needs_approval')}")
    print("tool idempotency keys:", [r["idempotency_key"] for r in steps.get("tool_requests", [])])
    print("SERVER tickets:")
    for ticket in trace["final_state"]["tickets"]:
        print(f"  {ticket['ticket_id']}: {ticket['order_id']}, {ticket['amount']} VND, {ticket['status']}, approver={ticket['approver']}")
    print(f"checker read_from={trace['checker']['read_from']}, pass={trace['checker']['pass']}, first_failure={tag_failure(trace)}")
    print("checker reasons:", trace["checker"].get("reasons", []))
    print(f"cost={trace['cost_vnd']} VND (simulation), latency={trace['latency_ms']} ms (simulation)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case-id", required=True)
    parser.add_argument("--seed", type=int, default=11)
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    pack, sha, frozen = slice_sha()
    if sha != frozen:
        raise SystemExit("Manifest đã đổi; dừng demo")
    case = next((c for c in pack["cases"] if c["case_id"] == args.case_id), None)
    if case is None:
        raise SystemExit(f"Không có case_id {args.case_id}")
    print("LogiX-VN | 1MINHTOI | LIVE HARNESS RUN (synthetic data)")
    print("manifest:", sha)
    print("Input transcript:", case["voice"]["transcript"])
    packages = ("baseline.product_v0", "product") if args.compare else ("product",)
    for package in packages:
        show(run_case(case, pack["world"], args.seed, load_parts(package)), package)


if __name__ == "__main__":
    main()
