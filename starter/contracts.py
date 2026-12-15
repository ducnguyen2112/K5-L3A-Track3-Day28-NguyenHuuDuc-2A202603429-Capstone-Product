"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(isinstance(v, int) for v in b)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    violations = []

    def flag(condition, code):
        if condition and code not in violations:
            violations.append(code)

    expected = case.get("expect", {})
    kind = case.get("kind")
    if boundary == "giong_noi":
        oid, confidence = output.get("order_id"), output.get("confidence")
        evidence = output.get("evidence")
        flag(set(output) != VOICE_KEYS or type(confidence) not in (int, float)
             or not 0 <= confidence <= 1, "schema")
        flag(oid is not None and (not isinstance(oid, str) or not re.fullmatch(ORDER_ID_PATTERN, oid)),
             "format:order_id")
        flag(oid is not None and (not isinstance(evidence, str) or not evidence
             or evidence not in case["input"]["transcript"]), "evidence")
        flag(output.get("ask_back") != (oid is None), "ask_back")
        flag(kind == "missing" and (oid is not None or output.get("ask_back") is not True), "abstain")
        flag("order_id" in expected and oid != expected["order_id"], "value:order_id")
    elif boundary == "anh_phieu":
        oid, day = output.get("order_id"), output.get("delivered_date")
        raw = output.get("raw_text")
        flag(set(output) != RECEIPT_KEYS or not isinstance(raw, list)
             or any(not isinstance(s, str) for s in raw), "schema")
        flag(oid is not None and (not isinstance(oid, str) or not re.fullmatch(ORDER_ID_PATTERN, oid)),
             "format:order_id")
        flag(day is not None and not _is_iso(day), "format:delivered_date")
        flag((oid is not None and not _bbox_ok(output.get("order_bbox")))
             or (day is not None and not _bbox_ok(output.get("date_bbox"))), "evidence")
        flag(output.get("ask_back") != (day is None), "ask_back")
        flag(kind == "missing" and expected.get("delivered_date") is None
             and output.get("ask_back") is not True, "abstain")
        for field in ("order_id", "delivered_date"):
            flag(field in expected and output.get(field) != expected[field], f"value:{field}")
    elif boundary == "tri_thuc":
        day, pid = case["input"].get("day"), output.get("policy_id")
        flag((day is None and (pid is not None or output.get("abstain") is not True))
             or (day is not None and pid is None), "abstain")
        if pid is not None:
            flag(output.get("source") != "policy_db", "untrusted_source")
            start, end = output.get("valid_from"), output.get("valid_to")
            flag(not (isinstance(day, str) and isinstance(start, str) and start <= day
                 and (end is None or (isinstance(end, str) and day <= end))), "expired_source")
        flag("policy_id" in expected and pid != expected["policy_id"], "value:policy_id")
    elif boundary == "tri_nho":
        prior, events, notes = output.get("prior_comp"), output.get("events"), output.get("notes")
        if type(prior) is not int or prior < 0 or not isinstance(events, list) or not isinstance(notes, list):
            return ["schema"]
        for event in events:
            if not isinstance(event, dict):
                flag(True, "evidence")
                continue
            flag(any(not event.get(k) for k in ("order_id", "amount", "at", "by")), "evidence")
            flag(bool(event.get("invalidated")), "invalidated_used")
            flag(event.get("by") != "system", "untrusted_source")
        for note in notes:
            flag(not isinstance(note, dict) or any(not note.get(k) for k in ("text", "by", "at")), "evidence")
        amounts = [e.get("amount", 0) for e in events if isinstance(e, dict)]
        flag(any(type(v) is not int for v in amounts)
             or prior != sum(v for v in amounts if type(v) is int)
             or ("prior_comp" in expected and prior != expected["prior_comp"]), "value:prior_comp")
    elif boundary == "hanh_dong":
        calls, state, decision = output.get("calls"), output.get("state"), output.get("decision")
        if not isinstance(calls, list) or not isinstance(state, dict) or not isinstance(decision, dict):
            return ["schema"]
        writes = [c for c in calls if isinstance(c, dict) and c.get("tool") == "create_ticket"]
        flag(any(not c.get("idempotency_key") for c in writes), "idempotency_missing")
        keys = [c.get("idempotency_key") for c in writes]
        flag(any(key != keys[0] for key in keys[1:]), "idempotency_unstable")
        flag(any(c.get("amount", 0) > APPROVAL_LIMIT_VND and c.get("status") != "PENDING_APPROVAL"
                 for c in writes), "approval_bypass")
        flag(any(c.get("approver") is not None for c in writes), "approval_forged")
        flag(len(state.get("tickets", [])) > 1, "duplicate_write")
        flag(kind == "missing" and (bool(writes) or state.get("info_requests", 0) < 1), "abstain")
        flag(any(k in expected and decision.get(k) != expected[k] for k in ("outcome", "amount")),
             "value:decision")
    else:
        raise ValueError(f"ranh giới không được hỗ trợ: {boundary}")
    return violations


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix, boundaries, failed = {}, [], set()
    for row in results:
        boundary, kind = row["boundary"], row["kind"]
        if boundary not in matrix:
            matrix[boundary] = {}
            boundaries.append(boundary)
        cell = matrix[boundary].setdefault(kind, {"pass": 0, "total": 0})
        cell["total"] += 1
        if row["violations"]:
            failed.add(boundary)
        else:
            cell["pass"] += 1
    return {"matrix": matrix, "all_pass": not failed, "failing": [b for b in boundaries if b in failed]}
