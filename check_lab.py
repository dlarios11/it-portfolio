"""Compare recorded observations to the four-workstation lab plan. Offline only."""
import argparse
import csv
from pathlib import Path

EXPECTED = {
    "before_A_B": "unreachable",
    "after_A_B": "reachable",
    "after_A_C": "reachable",
    "after_A_D": "unreachable",
}


def check(path):
    seen = set()
    failures = 0
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        if next(rows, None) != ["test", "observed"]:
            raise ValueError("Expected columns: test,observed")
        for name, result in rows:
            if name not in EXPECTED or name in seen:
                raise ValueError(f"Unknown or duplicate test: {name}")
            if result not in {"reachable", "unreachable"}:
                raise ValueError(f"Invalid observation: {result}")
            seen.add(name)
            ok = result == EXPECTED[name]
            failures += int(not ok)
            print("PASS" if ok else "FAIL", name, "expected", EXPECTED[name], "got", result)
    missing = EXPECTED.keys() - seen
    if missing:
        raise ValueError("Missing tests: " + ", ".join(sorted(missing)))
    return int(failures > 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path,
                        default=Path(__file__).with_name("results.csv"))
    try:
        raise SystemExit(check(parser.parse_args().csv))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
