# Counterfactual VAS coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Region" [note] | B="VAS coverage" [note] | C="Children 6-59 months" [note]
[2] A="Ihorombe"
    B  entered values: B=0.149  fmt 0.0%
    C  entered values: C=85154  fmt #,##0
[3] A="Boeny"
    B  entered values: B=0.382  fmt 0.0%
    C  entered values: C=180047  fmt #,##0
[4] A="Sofia"
    B  entered values: B=0.267  fmt 0.0%
    C  entered values: C=286472  fmt #,##0
[5] A="Betsiboka"
    B  entered values: B=0.282  fmt 0.0%
    C  entered values: C=75234  fmt #,##0
[6] A="Melaky"
    B  entered values: B=0.293  fmt 0.0%
    C  entered values: C=61701  fmt #,##0
[7] A="Menabe"
    B  entered values: B=0.456  fmt 0.0%
    C  entered values: C=130593  fmt #,##0
[8] A="Diana"
    B  entered values: B=0.441  fmt 0.0%
    C  entered values: C=175073  fmt #,##0
[9] A="Sava"
    B  entered values: B=0.303  fmt 0.0%
    C  entered values: C=220270  fmt #,##0
[11] A="Weighted average"
    B  =SUMPRODUCT(B2:B9,C2:C9)/sum(C2:C9)   <- as written in B11  fmt 0.0%
        values: B=0.329957347
[13] A="Regions where UNICEF focused in 2022, for comparison:"
[15] A="Region" [note] | B="VAS coverage" [note] | C="Estimated 2022 total population <5" [note]
[16] A="Analamanga"
    B  entered values: B=0.496  fmt 0%
    C  entered values: C=703552  fmt #,##0
[17] A="Ihorombe"
    B  entered values: B=0.149  fmt 0%
    C  entered values: C=65613  fmt #,##0
[18] A="Menabe"
    B  entered values: B=0.456  fmt 0%
    C  entered values: C=124398  fmt #,##0
[19] A="Atsimo-Andrefana"
    B  entered values: B=0.33  fmt 0%
    C  entered values: C=276639  fmt #,##0
[20] A="Androy"
    B  entered values: B=0.181  fmt 0%
    C  entered values: C=154193  fmt #,##0
[21] A="Anôsy"
    B  entered values: B=0.198  fmt 0%
    C  entered values: C=141140  fmt #,##0
[23] A="Weighted average"
    B  =SUMPRODUCT(B16:B21,C16:C21)/sum(C16:C21)   <- as written in B23  fmt 0%
        values: B=0.3838933495
```
