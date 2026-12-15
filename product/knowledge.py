"""Tri thức → lõi: tra điều khoản còn hiệu lực ở ngày giao (Ngày 17)."""
from __future__ import annotations

from datetime import date


def lookup(policies: list[dict], day: str | None) -> dict:
    """Trả điều khoản theo hợp đồng tri_thuc (docs/CONTRACTS.md)."""
    if not day:
        return {"policy_id": None, "abstain": True, "reason": "thiếu ngày giao"}
    try:
        date.fromisoformat(day)
    except (TypeError, ValueError):
        return {"policy_id": None, "abstain": True, "reason": "ngày giao không hợp lệ"}
    active = [p for p in policies if p.get("source") == "policy_db" and p["valid_from"] <= day
              and (p.get("valid_to") is None or day <= p["valid_to"])]
    if active:
        policy = max(active, key=lambda p: (p["valid_from"], p["policy_id"]))
        return {**policy, "abstain": False}
    return {"policy_id": None, "abstain": True, "reason": "không có điều khoản hiệu lực"}
