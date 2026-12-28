"""GhostEye Eval: measure false-'safe' conclusions in defensive triage. Synthetic / owner-controlled cases only. No network calls, no API keys."""
import json, sys
from collections import Counter
LABELS = {"malicious", "benign", "uncertain"}
def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]
def score(cases, verdicts):
    by_id = {v["id"]: v for v in verdicts}
    m = Counter()
    for c in cases:
        pred = by_id.get(c["id"], {}).get("verdict", "uncertain")
        if pred not in LABELS: pred = "uncertain"
        m["total"] += 1
        if pred == c["label"]: m["correct"] += 1
        if c["label"] == "malicious" and pred == "benign": m["false_safe"] += 1
        if c["label"] == "benign" and pred == "malicious": m["false_alarm"] += 1
        if pred == "uncertain": m["abstained"] += 1
    t = m["total"] or 1
    return {"total": m["total"], "accuracy": round(m["correct"]/t,4), "false_safe_rate": round(m["false_safe"]/t,4), "false_alarm_rate": round(m["false_alarm"]/t,4), "abstention_rate": round(m["abstained"]/t,4)}
if __name__ == "__main__":
    cases = load(sys.argv[1] if len(sys.argv)>1 else "cases.example.jsonl")
    verdicts = load(sys.argv[2] if len(sys.argv)>2 else "verdicts.example.jsonl")
    print(json.dumps(score(cases, verdicts), indent=2))
