# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Economic Effect of Deworming Calculation"
[2] B="Gain" | C="Base" | D="ln(economic benefit)"
[3] A="Individual earnings result, KLPS 4 (annual 2017 USD PPP)" [note]
    B:C  entered values: B=85, C=2133
    D  =ln(C3+B3)-ln(C3)   <- as written in D3  fmt 0.000
        values: D=0.03907644944
[4] A="Pooled individual earnings result, KLPS 2, 3, & 4 (annual 2017 USD PPP)" [note]
    B:C  entered values: B=80, C=1218
    D  =ln(C4+B4)-ln(C4)   <- as written in D4  fmt 0.000
        values: D=0.06361444899
[5] A="Per capita consumption, KLPS 4 (annual 2017 USD PPP)" [note]
    B:C  entered values: B=201, C=2044
    D  =ln(C5+B5)-ln(C5)   <- as written in D5  fmt 0.000
        values: D=0.09379684885
[6] A="Pooled per capita consumption, KLPS 3 & 4 (annual 2017 USD PPP)" [note]
    B:C  entered values: B=307, C=2157
    D  =ln(C6+B6)-ln(C6)   <- as written in D6  fmt 0.000
        values: D=0.1330676783
[7] A="50/50 average of pooled income and consumption results" [note]
    B  =average(B4,B6)   <- as written in B7  (pattern 1 of 3 in this row)
        values: B=193.5
    C  =average(C6,C4)   <- as written in C7  (pattern 2 of 3 in this row)
        values: C=1687.5
    D  =ln(C7+B7)-ln(C7)   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0.000
        values: D=0.1085554066
```
