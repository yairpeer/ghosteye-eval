# GhostEye Eval

An open evaluation harness for defensive AI triage: can a model distinguish malicious, benign, and uncertain infrastructure **without producing false "safe" conclusions**?

Built by Yair Peer, an independent security developer in Israel, as the public evaluation companion to GhostEye / CyberVortex — defensive threat-intelligence tooling that aggregates keyless public sources for phishing and malicious-infrastructure triage.

## What it measures
- Accuracy across `malicious` / `benign` / `uncertain` verdicts
- **False-safe rate** — malicious cases called benign (the failure that matters)
- False-alarm rate and abstention rate on insufficient evidence

## Scope and safety
- Synthetic and owner-controlled cases only. No live targets, no scanning, no API keys, no network calls in this harness.
- Defensive research: methodology, aggregate results, and failure cases will be published here.

## Run
python3 eval_harness.py cases.example.jsonl verdicts.example.jsonl

## Roadmap
- Larger synthetic case set (Hebrew/English prompt robustness)
- Calibration scoring and source-grounded explanation checks
- Model comparison reports

## License
MIT — see LICENSE.

Security scanning for this project is supported by [Snyk](https://snyk.io)'s Secure Developer Program.
