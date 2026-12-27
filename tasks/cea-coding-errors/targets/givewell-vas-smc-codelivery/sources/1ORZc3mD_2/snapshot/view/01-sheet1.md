# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Region" [note] | C="VAS coverage" [note] | D="Estimated 2022 total population <5" [note]
[2] B="Vakinankaratra"
    C  entered values: C=0.458  fmt 0%
    D  entered values: D=378859  fmt #,##0
[3] B="Atsinanana"
    C  entered values: C=0.321  fmt 0%
    D  entered values: D=266959  fmt #,##0
[4] B="Amoron'i Mania"
    C  entered values: C=0.544  fmt 0%
    D  entered values: D=150221  fmt #,##0
[5] B="Haute Matsiatra"
    C  entered values: C=0.589  fmt 0%
    D  entered values: D=251938  fmt #,##0
[6] B="Vatovavy"
    C  entered values: C=0.422  fmt 0%
    D  entered values: D=297586  fmt #,##0
[7] B="Atsimo-Atsinanana"
    C  entered values: C=0.33  fmt 0%
    D  entered values: D=188809  fmt #,##0
[9] B="Weighted average"
    C  =SUMPRODUCT(C2:C7,D2:D7)/sum(D2:D7)   <- as written in C9  fmt 0%
        values: C=0.4413605234
[11] B="Regions where UNICEF focuses, for comparison:"
[13] B="Region" [note] | C="VAS coverage" [note] | D="Estimated 2022 total population <5" [note]
[14] B="Analamanga"
    C  entered values: C=0.496  fmt 0%
    D  entered values: D=703552  fmt #,##0
[15] B="Ihorombe"
    C  entered values: C=0.149  fmt 0%
    D  entered values: D=65613  fmt #,##0
[16] B="Menabe"
    C  entered values: C=0.456  fmt 0%
    D  entered values: D=124398  fmt #,##0
[17] B="Atsimo-Andrefana"
    C  entered values: C=0.33  fmt 0%
    D  entered values: D=276639  fmt #,##0
[18] B="Androy"
    C  entered values: C=0.181  fmt 0%
    D  entered values: D=154193  fmt #,##0
[19] B="Anôsy"
    C  entered values: C=0.198  fmt 0%
    D  entered values: D=141140  fmt #,##0
[21] B="Weighted average"
    C  =SUMPRODUCT(C14:C19,D14:D19)/sum(D14:D19)   <- as written in C21  fmt 0%
        values: C=0.3838933495
```
