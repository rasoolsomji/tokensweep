# Vadims methodology Deworming vs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] C="Quality of body of evidence (IV)" | D="Relevance of evidence (EV)" | E="Quantity of body of evidence" | F="Consistency of evidence" | G="Plausibility based on country level analysis (spill-overs)" | H="Plausibility based on mechanism" | I="Weighted average"
[4] B="Weight"
    C:H  entered values: C=0.3, D=0.25, E=0.15, F=0.1, G=0.1, H=0.1  fmt 0%
[5] B="Deworming"
    C:H  entered values: C=3, D=3, E=0, F=0, G=0, H=0
    I  =SUMPRODUCT(C5:H5,$C$4:$H$4)   <- as written in I5  fmt 0.0
        values: I=1.65
[6] B="Education"
    C:H  entered values: C=2, D=1, E=3, F=3, G=3, H=3
    I  =SUMPRODUCT(C6:H6,$C$4:$H$4)   <- as written in I6  fmt 0.0
        values: I=2.2
[8] B="Deworming Replicability adjustment from Givewell"
    F  entered values: F=0.13  fmt 0.00%
[10] B="Education vs Deworming ratio from Vadim's methodology"
    F  =I6/I5   <- as written in F10  fmt 0.00
        values: F=1.333333333
[11] B="Education vs Deworming ratio from GW's methodology"
    F  ='GWs methodology combining all i'!J9/'GWs methodology combining all i'!J8   <- as written in F11  fmt 0.00
        values: F=1.355555556
[13] B="Education discount using Vadim's methodology"
    F  =F10*F8   <- as written in F13  fmt 0%
        values: F=0.1733333333
[14] B="Education discount using GW's methodology"
    F  =F8*F11   <- as written in F14  fmt 0%
        values: F=0.1762222222
[16] B="Implied Education Replicability Adjustment"
    F  =average(F13:F14)   <- as written in F16  fmt 0.0%
        values: F=0.1747777778
```
