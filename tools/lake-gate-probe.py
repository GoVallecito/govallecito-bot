#!/usr/bin/env python3
"""Run tools/fixtures/lake-temp-cases.json through the PUBLISHING gate.

The lake-temperature twin of tools/road-gate-probe.py, for the same reason:
`npm test` is the only suite CI runs, so tools/draft-lint.test.mjs calls this
to check guardrails.lake_temp_mismatch() and draft-lint rule 10 against one
corpus. Stdlib only, guardrails.py loaded by path; exit 2 if it cannot load.

    python3 tools/lake-gate-probe.py [path/to/lake-temp-cases.json]

Prints {"results": [{"text": ..., "verdict": "match"|"mismatch", "why": ...}]}.
No network, no model, no API key.
"""

import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
GUARDRAILS = os.path.join(REPO, "scripts", "wx", "guardrails.py")


def main(argv):
    corpus = argv[1] if len(argv) > 1 else os.path.join(HERE, "fixtures",
                                                        "lake-temp-cases.json")
    try:
        spec = importlib.util.spec_from_file_location("_wx_guardrails", GUARDRAILS)
        guardrails = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(guardrails)
    except Exception as exc:  # noqa: BLE001 - the diagnostic is the point
        print(f"could not load {GUARDRAILS}: {type(exc).__name__}: {exc}",
              file=sys.stderr)
        return 2
    with open(corpus, encoding="utf-8") as fh:
        doc = json.load(fh)
    results = []
    for case in doc["cases"]:
        bad = guardrails.lake_temp_mismatch(doc["days"], case["text"], doc["forDate"])
        results.append({"text": case["text"],
                        "verdict": "mismatch" if bad else "match",
                        "why": bad and bad["site"]})
    json.dump({"results": results}, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
