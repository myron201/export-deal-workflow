#!/usr/bin/env python3
"""外贸成交流程状态检查：阶段轨迹、必填项、人工拍板门槛。"""
import json, sys, pathlib

STAGES = ["inquiry","qualification","quotation","sample_pi","negotiation","closed_review"]
REQUIRED = {
 "inquiry": ["buyer_country","product_interest","grade","first_reply_hours"],
 "qualification": ["spec_confirmed","quantity","target_price","delivery_term"],
 "quotation": ["cost_breakdown_done","quote_valid_days","tier_pricing","quote_approved_by_human"],
 "sample_pi": ["sample_status","pi_payment_terms","pi_delivery_date"],
 "negotiation": ["objections","concession_log"],
 "closed_review": ["outcome","review_notes"],
}
def main(path):
    d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    issues, done, total = [], 0, 0
    stage = d.get("current_stage")
    if stage not in STAGES + ["lost"]:
        print(f"✗ 未知阶段: {stage}"); return 1
    hist = d.get("history", [])
    expect = STAGES[:STAGES.index(stage)+1] if stage != "lost" else None
    if expect and hist != expect:
        issues.append(f"历史轨迹跳步或不一致: {hist} != {expect}")
    upto = STAGES.index(stage) if stage != "lost" else len(hist)-1
    for s in STAGES[:upto+1]:
        for f in REQUIRED[s]:
            total += 1
            v = d.get("fields", {}).get(f)
            if v is None or v == "" or v == []:
                issues.append(f"[{s}] 缺必填项: {f}")
            else:
                done += 1
    if stage != "lost" and STAGES.index(stage) >= 2:
        if d.get("fields", {}).get("quote_approved_by_human") is not True:
            issues.append("[quotation] 报价未人工拍板，不许推进")
    for ob in d.get("fields", {}).get("objections", []) or []:
        if not ob.get("response_strategy"):
            issues.append(f"[negotiation] 异议缺应答策略: {ob.get('type','?')}")
    for f in ["next_action","next_action_due"]:
        if not d.get(f): issues.append(f"缺通用必填: {f}")
    pct = round(done/total*100) if total else 100
    print(f"阶段: {stage}（第{upto+1}/6阶段） 完整度: {pct}%")
    if issues:
        for i in issues: print("✗", i)
        print("结果: FAIL"); return 1
    print("✓ 历史轨迹无跳步"); print("✓ 各阶段必填项齐全"); print("✓ 报价已经人工拍板")
    print("结果: PASS"); return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
