# Effect size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Effect sizes (percentage points)"
    C  ='Non-randomized Studies'!G1   <- as written in C1
        values: C=#REF!
[2] B="Weight"
    A  ='Non-randomized Studies'!B2   <- as written in A2  (pattern 1 of 4 in this row)
        values: A=#REF!
    C:E  ='Non-randomized Studies'!G2   <- as written in C2  (pattern 2 of 4 in this row)
        values: C=#REF!, D=#REF!, E=#REF!
    F  =#REF!   <- as written in F2  (pattern 3 of 4 in this row)
        values: F=#REF!
    G  ='Non-randomized Studies'!J2   <- as written in G2  (pattern 4 of 4 in this row)
        values: G=#REF!
[3]
    A  ='Non-randomized Studies'!B9   <- as written in A3  (pattern 1 of 2 in this row)
        values: A=#REF!
    C:G  ='Non-randomized Studies'!G9   <- as written in C3  (pattern 2 of 2 in this row)
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!
    B  EMPTY (no value, no formula)
[4] A="Nguyen et al. 2017"
    B  entered values: B=0.5  fmt 0.00%
    C:G  ='Non-randomized Studies'!G10   <- as written in C4
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!
[5] A="Uddin et al. 2015 [rural]"
    B  entered values: B=0.2  fmt 0.00%
    C:G  =#REF!   <- as written in C5
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!
[6] A="Uddin et al. 2015 [urban]"
    B  entered values: B=0.2  fmt 0.00%
    C:G  ='Non-randomized Studies'!G11   <- as written in C6
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!
[7] A="Chandir et al. 2018 [abstract only]"
    B  entered values: B=0.1  fmt 0%
    C:G  ='Non-randomized Studies'!G12   <- as written in C7
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!
[8]
    C:G  ='Non-randomized Studies'!G17   <- as written in C8
        values: C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!
[9] A="Average effect sizes"
    C  ='Non-randomized Studies'!G8   <- as written in C9  (pattern 1 of 3 in this row)
        values: C=#REF!
    D:F  =SUMPRODUCT($B4:$B6,D4:D6)/SUM($B4:$B6)   <- as written in D9  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: D=#REF!, E=#REF!, F=#REF!
    G  =SUMPRODUCT($B4:$B7,G4:G7)/SUM($B4:$B7)   <- as written in G9  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: G=#REF!
[11]
    D:G  entered values: D=0.27, E=0.3, F=0.32, G=0.02  fmt 0%
[13]
    D  =sumproduct(D9:H9,D11:H11)   <- as written in D13  fmt 0.000
        values: D=#REF!
```
