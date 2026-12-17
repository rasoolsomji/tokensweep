# NI spending vs. budgets

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Chad"
[2] B="Years" | G="Total" | H="% of total"
[3] A="Cost Categories" | B="Y1" | C="Y2" | D="Y3" | E="Y4" | F="Y5"
[4] A="Program Activities (PURE)"
    B:E  =SUM(B5:B7)   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2618990.711, C=2591031.553, D=2694356.457, E=2926794.279
    F  entered values: F=3073133.99  fmt "$"#,##0
    G  =SUM(B4:F4)   <- as written in G4  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=13904306.99
    H  =G4/$G$15   <- as written in H4  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.718131376
[5] A="Campaign activities"
    B  =1640000+219652.710776258   <- as written in B5  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=1859652.711
    C:E  entered values: C=1804000, D=1984400, E=2182840  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F  entered values: F=2291982  fmt "$"#,##0
    G  =SUM(B5:F5)   <- as written in G5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=10122874.71
[6] A="Post event coverage surveys"
    B:E  entered values: B=400000, C=430000, D=430000, E=450000  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F  entered values: F=472500  fmt "$"#,##0
    G  =SUM(B6:F6)   <- as written in G6  fmt "$"#,##0
        values: G=2182500
[7] A="VACs procurement"
    B:E  entered values: B=359338, C=357031.5533, D=279956.4566, E=293954.2794  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F  entered values: F=308652  fmt "$"#,##0
    G  =SUM(B7:F7)   <- as written in G7  fmt "$"#,##0
        values: G=1598932.289
[8] A="Program Management (ALLOCATED)"
    B:E  =SUM(B9:B11)   <- as written in B8  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=277195.3505, C=594220.3797, D=626185.0073, E=653357
    F  entered values: F=772519  fmt "$"#,##0
    G  =SUM(B8:F8)   <- as written in G8  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=2923476.737
    H  =G8/$G$15   <- as written in H8  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.15099209
[9] A="Country Program and Technical Support"
    B,E  entered values: B=167027.44, E=326033  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    C  =286156.946912015   <- as written in C9  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=286156.9469
    D  =305369.65652859   <- as written in D9  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=305369.6565
    F  entered values: F=428828  fmt "$"#,##0
    G  =SUM(B9:F9)   <- as written in G9  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: G=1513415.043
[10] A="Regional and Global Program and Technical Support"
    B:E  entered values: B=90167.91045, C=288063.4328, D=300815.3507, E=307324  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F  entered values: F=322690  fmt "$"#,##0
    G  =SUM(B10:F10)   <- as written in G10  fmt "$"#,##0
        values: G=1309060.694
[11] A="Travel"
    B:E  entered values: B=20000, C=20000, D=20000, E=20000  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    F  entered values: F=21000  fmt "$"#,##0
    G  =SUM(B11:F11)   <- as written in G11  fmt "$"#,##0
        values: G=101000
[12] A="Total direct cost"
    B:E  =SUM(B4,B8)   <- as written in B12  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=2896186.061, C=3185251.933, D=3320541.464, E=3580151.279
    F  entered values: F=3845653  fmt "$"#,##0
    G  =SUM(B12:F12)   <- as written in G12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=16827783.74
    H  =G13/G15   <- as written in H12  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1303685226
[13] A="Indirect 15%"
    B:E  =B12*0.15   <- as written in B13  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=434427.9092, C=477787.79, D=498081.2196, E=537022.6919
    F  entered values: F=576848  fmt "$"#,##0
    G  =SUM(B13:F13)   <- as written in G13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=2524167.611
[14] A="Interest earned as of Feb 2024"
    C  entered values: C=9836  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G  =SUM(B14:F14)   <- as written in G14  fmt "$"#,##0
        values: G=9836
[15] A="Grand Total"
    B  =SUM(B13,B12)   <- as written in B15  (pattern 1 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=3330613.97
    C:E  =SUM(C13,C12,C14)   <- as written in C15  (pattern 2 of 5 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=3672875.723, D=3818622.683, E=4117173.971
    F  =F12+F13   <- as written in F15  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: F=4422501
    G  =SUM(B15:F15)   <- as written in G15  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: G=19361787.35
    H  =SUM(H4,H8,H12)   <- as written in H15  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9994919885
[19] A="Source for Y1-4: Nutrition International, GiveWell Annual Financial Report v2, March 2024"
[20] A="Source for Y5: Nutrition International, VAS in Chad, Potential GiveWell Renewal Grant, Responses to GW Questions, May 2024 (unpublished)"
[22] A="Y1 actual vs. budget (revised)"
    B  =('NI spending'!B20)/B15   <- as written in B22  fmt 0%
        values: B=0.8212981223
[23] A="Y2 actual vs. budget (revised)"
    B  =('NI spending'!B21)/C15   <- as written in B23  fmt 0%
        values: B=0.7642847762
[24] A="Y1-Y2 actual vs. budget (revised)"
    B  =('NI spending'!B22)/SUM(B15+C15)   <- as written in B24  fmt 0%
        values: B=0.7913983232
```
