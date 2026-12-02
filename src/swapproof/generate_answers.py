"""SIMULATED system outputs from a deterministic rule-based simulator — NOT live model API runs.

SwapProof Phase 3 — answer-file generator.

Writes one JSON file per system, ``<system>.json``, into the output
directory given as argv[1] (default ``./answers_out``). Each file has
the shape::

    {"system": <name>, "simulated": true, "records": [...]}

All records are SIMULATED system outputs from the deterministic
rule-based simulator in ``systems.py`` — NOT live model API runs.
Generation is fully deterministic: re-running produces byte-identical
files.

Usage:
    PYTHONPATH=<repo>/src:. python3 generate_answers.py [output_dir]
"""

from __future__ import annotations

import json
import os

from .eval_gen import QUESTIONS
from .systems import SYSTEMS, generate_system_answers


def main(argv) -> int:
    out_dir = argv[1] if len(argv) > 1 else "./answers_out"
    os.makedirs(out_dir, exist_ok=True)
    for system in SYSTEMS:
        payload = {
            "system": system,
            "simulated": True,
            "records": generate_system_answers(system, QUESTIONS),
        }
        path = os.path.join(out_dir, f"{system}.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, sort_keys=True)
            fh.write("\n")
        print(f"wrote {path} ({len(payload['records'])} records)")
    return 0


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv))
