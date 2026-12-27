# Substitution Evidence

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Laterite Kenya RCT"
[2] B="Grevillea Trees" | C="Timber trees" | D="All trees" | E="Timber as % of grevillea" | F="All trees as a % of grevillea"
[3] A="ITT (diff-in-diff model)" [note]
    B  entered values: B=7.5  fmt 0%
    C:D  entered values: C=3.8, D=13.8
    E  =C3/B3   <- as written in E3  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.5066666667
    F  =D3/B3   <- as written in F3  (pattern 2 of 2 in this row)  fmt 0%
        values: F=1.84
[4] A="LATE (full compliers -seeds and seedlings)" [note]
    B:D  entered values: B=13.4, C=6.5, D=23.6
    E  =C4/B4   <- as written in E4  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.4850746269
    F  =D4/B4   <- as written in F4  (pattern 2 of 2 in this row)  fmt 0%
        values: F=1.76119403
[5] A="Average"
    E:F  =average(E3:E4)   <- as written in E5  fmt 0%
        values: E=0.4958706468, F=1.800597015
[7] A="1AF Routine M&E: Ethiopia Data" [note]
[8] B="Treatment" | C="Control" | D="Difference"
[9] A="All 1AF trees"
    B:D  entered values: B=104.48159, C=29.82047, D=74.66112  fmt 0.00
[10] A="All Non-1AF trees"
    B:D  entered values: B=102.446, C=124.86271, D=-22.41671  fmt 0.00
[11] A="Total Trees"
    B:D  entered values: B=206.92759, C=154.68318, D=52.24441  fmt 0.00
[12] A="All trees as % of 1AF trees"
    D  =D11/D9   <- as written in D12  fmt 0.0%
        values: D=0.6997539014
[14] A="Subjective Adjustments to Account for Spillovers on tree planting"
[15] A="Does 1AF cause positive spillovers on planting other trees overall?"
[16] A="Weight for evidence from Kenya RCT" [note]
    B  entered values: B=0.5  fmt 0%
[17] A="Weight for evidence from 1AF M&E in Ethiopia"
    B  =1-B16   <- as written in B17  fmt 0%
        values: B=0.5
[18] A="Total all trees estimate"
    B  =B16*F5+B17*D12   <- as written in B18  fmt 0%
        values: B=1.250175458
[19] A="Should we expect timber trees or total number of trees to be more important for income effects?"
[20] A="Weight for timber effect (from RCT)"
    B  entered values: B=0.45  fmt 0%
[21] A="Weight for all trees effect"
    B  =1-B20   <- as written in B21  fmt 0%
        values: B=0.55
[22] A="Total adjustment for substitution"
    B  =B20*E5+B21*B18   <- as written in B22  fmt 0%
        values: B=0.910738293
```
