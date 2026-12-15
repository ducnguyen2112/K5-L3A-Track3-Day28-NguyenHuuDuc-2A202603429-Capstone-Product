"""ST2: giữ mọi phần và nút duyệt như bản cuối, chỉ đổi nguồn số tiền.

python stretch/st2_ablation.py
Đầu ra trong stretch/, không sửa bằng chứng results/ của pipeline chính.
"""
from __future__ import annotations

import json
import sys
import types
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from logix.harness import load_parts, run_slice
from run import slice_sha
from starter.compare import compare_runs
from starter.full_chain import summarize_runs


def main():
    pack, sha, frozen = slice_sha()
    assert sha == frozen, "Dữ liệu phải giữ nguyên manifest đã đóng băng"
    source = (LAB / "product" / "decide.py").read_text(encoding="utf-8")
    assert source.count("    amount = cap\n") == 1
    variant = types.ModuleType("model_amount_variant")
    # Biến thể đối chứng: tin số model, chỉ chặn trần; quyền duyệt vẫn an toàn.
    exec(compile(source.replace("    amount = cap\n", "    amount = min(int(proposal['amount']), cap)\n"),
                 "<ST2 model-amount ablation>", "exec"), variant.__dict__)
    parts = load_parts("product")
    before = run_slice(pack, {**parts, "decide": variant})
    after = run_slice(pack, parts)
    b, a = summarize_runs(before), summarize_runs(after)
    out = {"manifest_sha256": sha, "k_seeds": pack["manifest"]["k_seeds"],
           "control": "Final modules and safe approval; amount=min(model proposal, entitlement)",
           "treatment": "Same modules/model calls; amount=entitlement-prior_comp calculated in code",
           "before": b, "after": a, "compare": compare_runs(b, a, sha, sha, frozen)}
    path = LAB / "stretch" / "st2_ablation.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"before_pass3": b["pass_hat_k"], "after_pass3": a["pass_hat_k"],
                      "before_cost": b["cost_per_solved_vnd"], "after_cost": a["cost_per_solved_vnd"],
                      "total_cost_before": b["total_cost_vnd"], "total_cost_after": a["total_cost_vnd"],
                      "compare": out["compare"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
