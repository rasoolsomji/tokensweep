# Scratch Difference in RFMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Difference in RFMF, 3/31/20 to 12/31/20"
[2] A="All figures are $M"
[4] D="Difference"
    B:C  entered values: B=43921, C=44196  fmt m/d/yy
[5] A="Overall RFMF, post January Open Phil recommendation"
    B  entered values: B=44.7
    C  ='RFMF projections'!E5   <- as written in C5  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: C=109.5581683
    D  =B5-C5   <- as written in D5  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=-64.8581683
[6] A="RFMF excluding Chad"
    B  entered values: B=36.3
    C  =sum('RFMF projections'!E12+'RFMF projections'!E15)   <- as written in C6  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: C=67.50610177
    D  =B6-C6   <- as written in D6  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=-31.20610177
[8] D="Actual (3/31/20 to 12/31/20)" | E="Projected (3/31/20 to 12/31/20)" | F="Difference"
    B:C  entered values: B=43921, C=44196  fmt m/d/yy
[9] A="Total program revenue"
    B  =-('[OLD] Source: Funds in bank & committed funds'!B2+'[OLD] Source: Funds in bank & committed funds'!B3+'[OLD] Source: Funds in bank & committed funds'!B4)/10^6   <- as written in B9  (pattern 1 of 5 in this row)  fmt 0.0
        values: B=#REF!
    C  =-('Source: Funds in bank & committed funds'!B2+'Source: Funds in bank & committed funds'!B3+'Source: Funds in bank & committed funds'!B4+'Source: Funds in bank & committed funds'!B13)/10^6   <- as written in C9  (pattern 2 of 5 in this row)  fmt 0.0
        values: C=#REF!
    D  =C9-B9+('Available and expected funding'!B23/10^6)   <- as written in D9  (pattern 3 of 5 in this row)  fmt 0.0
        values: D=#REF!
    E  =42981912/10^6   <- as written in E9  (pattern 4 of 5 in this row)  fmt 0.0
        values: E=42.981912
    F  =D9-E9   <- as written in F9  (pattern 5 of 5 in this row)
        values: F=#REF!
[10] A="Total program expenditure"
    B  =('[OLD] Source: Funds in bank & committed funds'!B5+'[OLD] Source: Funds in bank & committed funds'!B6+'[OLD] Source: Funds in bank & committed funds'!B7)/10^6   <- as written in B10  (pattern 1 of 4 in this row)  fmt 0.0
        values: B=#REF!
    C  =('Source: Funds in bank & committed funds'!B5+'Source: Funds in bank & committed funds'!B6+'Source: Funds in bank & committed funds'!B7)/10^6   <- as written in C10  (pattern 2 of 4 in this row)  fmt 0.0
        values: C=#REF!
    D,F  =C10-B10   <- as written in D10  (pattern 3 of 4 in this row)  fmt 0.0
        values: D=#REF!, F=#REF!
    E  ='Source: 2020-23 Projections'!D14/10^6   <- as written in E10  (pattern 4 of 4 in this row)  fmt 0.0
        values: E=#REF!
[12] A="Actual and projected revenue 2021"
    B  =('Available and expected funding'!B19+'Available and expected funding'!B20+#REF!)/10^6   <- as written in B12  fmt 0.0
        values: B=#REF!
[14] A="Check"
    B  =D6-F9-F10-B12   <- as written in B14
        values: B=#REF!
```
