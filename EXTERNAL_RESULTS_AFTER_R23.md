# External results after the R23 snapshot

[MASTER_TABLE_R23.csv](MASTER_TABLE_R23.csv) remains the November 23, 2026 snapshot. This note records later results reported by Jason Davies in [*Exact square and near-square Zarankiewicz numbers for K₃,₃ through order 23*, Theorem 1](https://hexagonmath.org/2611.01224v1), and in his accompanying proof notes. Both sources use the maximum number of ones in a binary matrix with no all-ones 3×3 submatrix.

| Dimensions | R23 bounds | Davies reports | Pinned proof notes |
| --- | ---: | ---: | --- |
| 18×19 | 156–158 | 156 | [Witnesses and exclusion of 157](https://github.com/jasondavies/zarankiewicz-numbers/blob/b33dcd207d62331adc02e1cb6ef0021094ebd40b/z18x19-k33/README.md) |
| 19×19 | 164–166 | 164 | [Witness and deletion bound](https://github.com/jasondavies/zarankiewicz-numbers/blob/b33dcd207d62331adc02e1cb6ef0021094ebd40b/z19-k33/README.md) |
| 19×20 | 170–174 | 171 | [Witness and exclusion of 172](https://github.com/jasondavies/zarankiewicz-numbers/blob/b33dcd207d62331adc02e1cb6ef0021094ebd40b/z19x20-k33/README.md) |
| 20×20 | 177–183 | 180 | [Witness and deletion bound](https://github.com/jasondavies/zarankiewicz-numbers/blob/b33dcd207d62331adc02e1cb6ef0021094ebd40b/z20-k33/README.md) |
| 18×20 | 162–166 | 162–163 | [Witness and partial upper-bound analysis](https://github.com/jasondavies/zarankiewicz-numbers/blob/b33dcd207d62331adc02e1cb6ef0021094ebd40b/z18x20-k33/README.md) |

**Check scope.** Both 156-one witnesses and the 164-, 171-, and 180-one witnesses were checked for dimensions, weight, and triple intersections in both orientations. Deleting two rows from the 180-one square gives the checked 162-one lower bound. For the square upper bounds, deleting one row and averaging gives `floor(19 × 156 / 18) = 164` and `floor(20 × 171 / 19) = 180`, conditional on the respective rectangular bounds. The rectangular upper-bound searches and the separate computational upper bound for 18×20 were not independently replayed for this note.

Counting the four reported exact values would reduce the number of intervals among the R23 dimensions from 29 to 25. The 18×20 entry remains an interval. These sources do not close R23's 11×26, 12×27, or 12×28 intervals. No R23 ledger entry or proof attribution is changed by this note.
