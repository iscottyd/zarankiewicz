# Zarankiewicz solution chain

Aaron Dunbar, with ChatGPT assistance.

Here `z(m,n;3,3)` is the maximum number of ones in an `m×n` binary matrix with no all-one `3×3` submatrix.

## Current continuation through R23 (November 23, 2026)

- [Continuation and proof status](CONTINUATION_R23.md)
- [281-entry current ledger](MASTER_TABLE_R23.csv): 143 finite exact entries, 109 exact eventual-family samples, and 29 open intervals.
- [63 numerical changes from November 20](CHANGES_FROM_NOV20.csv), including 43 intervals closed.
- [147 lower-bound matrices](WITNESSES_R23.json) and a [standalone checker](verify_witnesses.py).

The ledger records `16×18 = 137` on the restored R6 proof scope. The included checker verifies the 137-one construction, not the inherited exhaustive upper search. The R23 structural exclusions did not close the remaining numerical endpoints.

## Archived November 20 snapshot

- [Start here: reviewed chain (PDF)](Zarankiewicz_Chain_Review_20261120.pdf)
- [Proof-chain narrative](CHAIN.md)
- [281-entry snapshot: values, bounds, and proof status](MASTER_TABLE_20261120.csv)
- [Compact evidence companion: proof components, dependency graph, receipts and attaining matrices](Zarankiewicz_Chain_Companion_20261120.zip)

### Main proof dependencies (archived)

The project’s internally checked computer-assisted chain starts with **16×17 = 132**, then **17×17 = 138**, then **17×18 = 143**. The 143 bound implies the upper bound at **17×19 = 150** by deletion averaging. The **18×18 = 150** result also uses a separate minimum-degree-eight sector exclusion. The recorded **13×19 = 120** result has a separate source chain with published premises, exact certificates and a 120-one witness. The **16×18** entry is the supported interval **137–139 in this archived chain**, not a premise of the repaired 17×18 result.

This is the November 20 chain cleanup, not a claim that all Zarankiewicz numbers are solved or a table of the latest continuation results. Check the status column rather than treating every row as an equality. The review record is internal, not external peer review.

### Full replay (archived)

The companion ZIP is a small subset, not a stand-alone replay of the upper bounds. The unchanged full evidence archive remains separately in the author’s Library: `Zarankiewicz_Chain_Cleanup_20261120.zip` (64,777,296 bytes), SHA-256 `675c8cf1ebaa55d298d005fc4dcd5d2564ca01668a748d3fc7ce82485d1951f9`. From a fresh extraction of that full archive:

```sh
python3 -I -B verify_chain_cleanup.py --output /tmp/z_chain_cleanup_fresh.json
```

The integrated checks bind separately saved historical evidence and do not rerun every historical exhaustive computation. The CSV is a compact export; the original workbook remains in the full archive.

### Archived GitHub file checksums

```
f01f8da4b56b73078d564c08d38cdd16ab94844f9e963cbfafc4eb327bff3868  CHAIN.md
0e88a38d8d6bb5687552d06f000e53bc4b8f322ddfb6ec5392151aa5e2815b6a  Zarankiewicz_Chain_Review_20261120.pdf
44a685335723d47c52dd4e57e9cdf516d3b47478a2488f1ba3825469228e4946  MASTER_TABLE_20261120.csv
12de0cfc25cd97a0caa92abb0a41249339363568808ac0b2fb18346df8e68326  Zarankiewicz_Chain_Companion_20261120.zip
```
