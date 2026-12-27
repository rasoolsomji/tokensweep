# Symptom-based screening

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Symptom-based screening conditional probabilities" | B="Value" | C="Source"
[2] A="% screening positive" | C="Input"
    B  ='Full CEA'!B86   <- as written in B2  fmt 0%
        values: B=0.051
[3] A="% screening negative" | C="Implied"
    B  =1-B2   <- as written in B3  fmt 0%
        values: B=0.949
[5] A="% with TB disease at time of screening" | C="Input" | E="Contingency table"
    B  ='Full CEA'!B75   <- as written in B5  fmt 0.0%
        values: B=0.02
[6] A="% without TB disease at time of screening" | C="Implied" | F="Has TB disease" | G="Doesn't have TB disease" | I="Has TB infection"
    B  =1-B5   <- as written in B6  fmt 0.0%
        values: B=0.98
[7] A="% with (non-active) TB infection at time of screening" | C="Input" | E="Screen positive"
    B  ='Full CEA'!B78   <- as written in B7  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.3
    F  =F9*B9   <- as written in F7  (pattern 2 of 5 in this row)  fmt 0.0%
        values: F=0.016
    G  =H7-F7   <- as written in G7  (pattern 3 of 5 in this row)  fmt 0.0%
        values: G=0.035
    H  =B2   <- as written in H7  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.051
    I  =I9-I8   <- as written in I7  (pattern 5 of 5 in this row)  fmt 0%
        values: I=0.01071428571
    D  EMPTY (no value, no formula)
[8] E="Screen negative"
    F  =F9-F7   <- as written in F8  (pattern 1 of 4 in this row)  fmt 0.0%
        values: F=0.004
    G  =H8-F8   <- as written in G8  (pattern 2 of 4 in this row)  fmt 0.0%
        values: G=0.945
    H  =1-H7   <- as written in H8  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.949
    I  =I9/G9*G8   <- as written in I8  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.2892857143
[9] A="Sensitivity (for TB disease)" [note] | C="Guess - see note" [note]
    B  entered values: B=0.8  fmt 0%
    F  =B5   <- as written in F9  (pattern 1 of 4 in this row)  fmt 0.0%
        values: F=0.02
    G  =1-F9   <- as written in G9  (pattern 2 of 4 in this row)  fmt 0.0%
        values: G=0.98
    H  =average(F9+G9,H7+H8)   <- as written in H9  (pattern 3 of 4 in this row)  fmt 0.0%
        values: H=1
    I  =B7   <- as written in I9  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.3
    D:E  EMPTY (no value, no formula)
[10] A="Specificity (for TB disease)" [note] | C="Implied via contigency table"
    B  =G8/G9   <- as written in B10  fmt 0.0%
        values: B=0.9642857143
[12] A="% of <5 HHCs with TB disease, among those screening negative" | C="Calc"
    B  =F8/H8   <- as written in B12  fmt 0%
        values: B=0.004214963119
[13] A="% of <5 HHCs with TB disease, among those screening positive" | C="Calc"
    B  =F7/H7   <- as written in B13  fmt 0%
        values: B=0.3137254902
[14] A="% of <5 HHCs with (non-active) TB infection, among those screening negative" | C="Calc"
    B  =I8/H8   <- as written in B14  fmt 0%
        values: B=0.3048321541
[15] A="% of <5 HHCs with (non-active) TB infection, among those screening positive" | C="Calc"
    B  =I7/H7   <- as written in B15  fmt 0%
        values: B=0.2100840336
```
