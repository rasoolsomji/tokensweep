# 2. OAF Seedlings Planting

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="These are farmer-reported (not visually verified) results of tree distribution, planting, and other uses. They are descriptively and directionally useful, but we rely on visual verification for final results (see tab 1)."
[5] B="OAF TREE SEEDLINGS PROVIDED"
[6] B="Variable" | C="Decurrens" | D="Gesho" | E="Grevillea" | F="Wanza" | G="Total"
[7] B="Treatment Farmers Surveyed"
    C,F:G  entered values: C=1335, F=1194, G=1335  fmt #,##0
    D:E  =C7   <- as written in D7  fmt #,##0
        values: D=1335, E=1335
[8] B="Number of Adopters"
    C:F  =C9*C7   <- as written in C8  fmt #,##0
        values: C=587.4, D=747.6, E=1027.95, F=549.24
    G  entered values: G=1328  fmt #,##0
[9] B="Tree Adoption Rate amongst "Adopters""
    C:F  ='Stata outputs - OAF Seedlings'!C3   <- as written in C9  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.44, D=0.56, E=0.77, F=0.46
    G  =G8/G7   <- as written in G9  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.9947565543
[10] B="%Adopters Planted OAF Seedlings"
    C:G  ='Stata outputs - OAF Seedlings'!C4   <- as written in C10  fmt 0.0%
        values: C=0.98, D=0.97, E=0.97, F=0.98, G=
[11] B="Number of Seedlings Recieved"
    C:G  ='Stata outputs - OAF Seedlings'!C5   <- as written in C11
        values: C=34.2, D=33.3, E=42.4, F=12.8, G=122.7
[12] B="Number of Seedlings Planted"
    C:G  ='Stata outputs - OAF Seedlings'!C6   <- as written in C12
        values: C=32, D=27.7, E=37.1, F=12.2, G=109
[13] B="%OAF Seedlings Planted"
    C:G  ='Stata outputs - OAF Seedlings'!C7   <- as written in C13  fmt 0%
        values: C=0.97, D=0.96, E=0.96, F=0.97, G=0.96
[14] B="%Farmers who sold seedlings"
    C:G  ='Stata outputs - OAF Seedlings'!C8   <- as written in C14  fmt 0.0%
        values: C=0, D=0.007, E=0.004, F=0, G=
[15] B="Number of Seedlings Sold"
    C:G  ='Stata outputs - OAF Seedlings'!C9   <- as written in C15  fmt 0.0
        values: C=0, D=2.4, E=0.6, F=0, G=3
[16] B="%Farmers who gave away seedlings"
    C:G  ='Stata outputs - OAF Seedlings'!C10   <- as written in C16  fmt 0.0%
        values: C=0.004, D=0.007, E=0.014, F=0.006, G=
[17] B="Number of Seedlings Given Away"
    C:G  ='Stata outputs - OAF Seedlings'!C11   <- as written in C17  fmt 0.0
        values: C=0.2, D=0.2, E=0.3, F=0.3, G=1.1
[18] B="%Farmers who threw away seedlings"
    C:G  ='Stata outputs - OAF Seedlings'!C12   <- as written in C18  fmt 0.0%
        values: C=0.005, D=0.001, E=0.007, F=0.008, G=
[19] B="Number of Seedlings Thrown Away"
    C:G  ='Stata outputs - OAF Seedlings'!C13   <- as written in C19  fmt 0.0
        values: C=0.14, D=0.04, E=0.8, F=0.09, G=1.06
[20] B="%Farmers seedlings died before planting"
    C:G  ='Stata outputs - OAF Seedlings'!C14   <- as written in C20  fmt 0.0%
        values: C=0.006, D=0.004, E=0.01, F=, G=
[21] B="Number of Seedlings Died Before Planting"
    C:G  ='Stata outputs - OAF Seedlings'!C15   <- as written in C21
        values: C=0.1, D=0, E=0.8, F=0, G=0.9
[22] B="%Farmers seedlings died after planting"
    C:G  ='Stata outputs - OAF Seedlings'!C16   <- as written in C22  fmt 0%
        values: C=0.34, D=0.34, E=0.48, F=0.34, G=
[23] B="Number of Seedlings Died After Planting"
    C:G  ='Stata outputs - OAF Seedlings'!C17   <- as written in C23
        values: C=14.9, D=5.1, E=6.2, F=6.9, G=32.4
[24] B="%Farmers saving seedlings for next year"
    C:G  ='Stata outputs - OAF Seedlings'!C18   <- as written in C24  fmt 0%
        values: C=0.4, D=0.44, E=0.37, F=0.4, G=
[25] B="Number of seedlings saved for next year"
    C:G  ='Stata outputs - OAF Seedlings'!C19   <- as written in C25
        values: C=1.8, D=2.8, E=3.5, F=0.1, G=8.2
[27] B="planted+sold+givenaway+threwaway+saved"
    C:F  =C25+C19+C17+C15+C12   <- as written in C27  fmt 0.0
        values: C=34.14, D=33.14, E=42.3, F=12.69
[28]
    C:F  =C11-C27   <- as written in C28  fmt 0.0
        values: C=0.06, D=0.16, E=0.1, F=0.11
```
