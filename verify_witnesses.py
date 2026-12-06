"""Check the lower-bound matrices in the public R23 snapshot (Python 3.10+)."""
import csv
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    with (ROOT / "MASTER_TABLE_R23.csv").open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    idx = {}
    for row in rows:
        m, n, lo, hi, gap = (int(row[k]) for k in ("m", "n", "lower", "upper", "gap"))
        require(1 <= m <= n and 0 <= lo <= hi <= m * n and gap == hi-lo,
                f"Invalid ledger row: {(m, n)}")
        require((m, n) not in idx, f"Duplicate ledger row: {(m, n)}")
        idx[m, n] = (lo, row["witness_in_release"] == "True")
    records = json.loads((ROOT / "WITNESSES_R23.json").read_text(encoding="utf-8"))
    seen = set()
    row_tests = col_tests = 0
    for m, n, weight, columns, _ in records:
        loc = (m, n)
        require(loc not in seen and idx.get(loc) == (weight, True), f"Unbound witness: {loc}")
        seen.add(loc)
        require(len(columns) == n and all(type(c) is int and 0 <= c < 1 << m for c in columns),
                f"Malformed column masks: {loc}")
        require(sum(c.bit_count() for c in columns) == weight, f"Wrong matrix weight: {loc}")
        for a, b, c in combinations(range(m), 3):
            mask = (1 << a) | (1 << b) | (1 << c)
            require(sum((v & mask) == mask for v in columns) <= 2, f"Forbidden row triple: {loc}")
            row_tests += 1
        for a, b, c in combinations(columns, 3):
            require((a & b & c).bit_count() <= 2, f"Forbidden column triple: {loc}")
            col_tests += 1
    require(seen == {key for key, (_, present) in idx.items() if present}, "Witness coverage mismatch")
    print(f"PASS: {len(rows)} ledger rows; {len(seen)} lower-bound matrices; "
          f"{row_tests} row triples and {col_tests} column triples")


if __name__ == "__main__":
    main()
