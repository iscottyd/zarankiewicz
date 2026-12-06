# Zarankiewicz continuation through R23

Aaron Dunbar, with ChatGPT assistance. Numerical ledger from the November 23, 2026 checkpoint. Here every entry is for forbidding an all-one 3×3 submatrix.

## Results and scope

The [current ledger](MASTER_TABLE_R23.csv) tracks the same 281 dimension pairs as the [November 20 snapshot](MASTER_TABLE_20261120.csv). It records **143 finite exact entries**, **109 samples from exact eventual families**, and **29 open intervals**. The [numerical diff](CHANGES_FROM_NOV20.csv) shows all **63** changed pairs, including **43** intervals that became equalities. It does not treat an interval or a ruling on an individual column profile as an exact value.

| Dimensions | Value or supported interval | Source in the solution chain |
|---|---:|---|
| 9×24 through 9×27 | 106, 109, 112, 116 | November 20 continuation R2–R3: link and profile certificates, then deletion |
| 10×25 through 10×31 | 119, 123, 126, 130, 133, 137, 141 | R7, R9–R11 and deletion from 10×25 |
| 10×38 through 10×41 | 165, 168, 172, 175 | R12 and R17 endpoint exclusions, ten-row bounds and the R5 bridge |
| 11×25 | 130 | Row deletion from 10×25 |
| 11×26 | 133–134 | R18 upper exclusion at 135 and a 133-one witness |
| 11×27, 11×28 | 137, 141 | R15 and R16 endpoint exclusions |
| 12×25 | 141 | Row deletion from 11×25 |
| 12×27, 12×28 | 148–149, 152–153 | Row averaging and checked lower witnesses |
| 13×19, 13×20, 13×21 | 120, 125, 131 | Original 120 chain; R2 endpoint and submatrix averaging |
| 14×19 | 128 | R5 local packing and no-eight endpoint proof |
| 16×18 | 137 | Original upper proof restored at R6; 137-one matrix rechecked |

For the 16×18 line, the scope is an **inherited upper-proof record** and a directly checkable lower witness; the original large upper search was not run afresh for this release. The archived [proof narrative](CHAIN.md) remains intact and uses the older 137–139 interval. The restored equality is not a premise of the archived 17×18 proof.

## How parts of the proof chain compose

* Deleting each column of a 9×27 matrix counts each original one 26 times. The 9×26 upper bound of 112 yields at most ⌊27·112/26⌋ = 116. The included matrix reaches 116.
* From the R7 upper bound of 119 for 10×25, column averaging gives at most ⌊26·119/25⌋ = 123 for 10×26. Row averaging gives at most ⌊11·119/10⌋ = 130 for 11×25, then ⌊12·130/11⌋ = 141 for 12×25.
* The 11×27 upper bound of 137 gives at most ⌊12·137/11⌋ = 149 for 12×27. The 11×28 upper bound of 141 gives at most ⌊12·141/11⌋ = 153 for 12×28. Neither averaging step excludes the indicated endpoint.

At 12×27 and 149 ones, R23 excluded six three-column incidence types up to row relabeling. With P denoting a size-five column, S a size-six column and Q a size-four column, it excludes root 5 in P¹³S¹⁴ and roots 3, 18, 19, 24 and 25 in QP¹¹S¹⁵ (root IDs local to each profile). Those two profiles retain 23 and 12 subsystem roots respectively. The new proof components use complete five-anchor classification, exact integer price certificates and compatibility graph exclusions. No numerical endpoint changes at R23. Separately, R20 established that those two profiles are the only remaining 149-one profiles.

## What can be replayed from this repository

Run `python3 -I -B verify_witnesses.py` to check the matrices in [WITNESSES_R23.json](WITNESSES_R23.json) in both orientations: a column mask uses bit i for row i (zero-based). An entry is `[m,n,weight,column_masks,source_checkpoint]`. Repeated column masks are allowed, and each occurrence is counted. The selected bank contains only matrices with weight matching the corresponding lower bound in the ledger. An absent witness here means it was not included in this public export, not that the lower bound failed.

The ledger retains the source's proof grade, stated scope, method, immediate numerical predecessor when present, and named upper-proof dependencies. Its grade alone is not a verdict; check the interval and status. The verifier proves the stated **lower bounds** for the matrices it reads. It does not verify the historical upper-bound computations. The original [compact companion](Zarankiewicz_Chain_Companion_20261120.zip) remains available for the November 20 proof dependencies.

The full R23 research packet is not included: it contains unrelated project material as well as earlier archives. The recorded R23 replay checked its new extremal components, not every inherited exhaustive upper search. Checks by a separate implementation are internal verification, not external peer review.
