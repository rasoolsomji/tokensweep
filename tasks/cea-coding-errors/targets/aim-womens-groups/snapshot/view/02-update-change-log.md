# Update change log

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="CHANGE LOG"
[3] A="Update August 2024"
[4] A="In August 2024 we noticed some errors in the data for stillbirths:"
[5] A="• Data for stillbirths appeared to be 10x what it should have been. This was corrected"
[6] A="The CEA was quickly reviewed including sense checking all key data and re-checking a few key data sources"
[7] A="• Data for maternal mortality appeared to differ with the source data too. It is unclear why. Best guess is that the source data had updated in the past year. This was corrected."
[8] A="• A number of cells in the 'Units' column read: "DALY per member of population reached" but should have read: "DALY per member of population reached / yr". This was corrected."
[9] A="No other errors or corrections were identified"
[11] A="CHANGES MADE" | B="Sierra Leone" | C="Nigeria" | D="Guinea"
[12] A="Raw baseline stillbirth rate – OLD"
    B:D  entered values: B=0.231, C=0.225, D=0.232
[13] A="Raw baseline stillbirth rate – NEW"
    B:D  entered values: B=0.0231, C=0.0225, D=0.0232
[14] A="Raw baseline maternal mortality – OLD"
    B  =1120/100000   <- as written in B14  (pattern 1 of 3 in this row)
        values: B=0.0112
    C  =917/100000   <- as written in C14  (pattern 2 of 3 in this row)
        values: C=0.00917
    D  =576/100000   <- as written in D14  (pattern 3 of 3 in this row)
        values: D=0.00576
[15] A="Raw baseline maternal mortality – NEW"
    B  ='Sierra Leone CEA'!B177   <- as written in B15  (pattern 1 of 3 in this row)
        values: B=0.00443
    C  ='Nigeria CEA'!B177   <- as written in C15  (pattern 2 of 3 in this row)
        values: C=0.01047
    D  ='Guinea CEA'!B177   <- as written in D15  (pattern 3 of 3 in this row)
        values: D=0.00553
[17] A="AFFECT ON HEADLINE RESULTS" | B="Sierra Leone" | D="Nigeria" | F="Guinea" | H="AVERAGE"
[18] A="Charity costs-effectiveness NPV" | B="inc <5" | C="w/o <5" | D="inc <5" | E="w/o <5" | F="inc <5" | G="w/o <5"
[19] A="Cost effectiveness ($/DALY) – OLD"
    B:G  entered values: B=37.62, C=52.95, D=21.46, E=30.65, F=48.9, G=70.13  fmt [$$]#,##0.00
    H  =AVERAGE(B19:G19)   <- as written in H19  fmt [$$]#,##0.00
        values: H=43.61833333
[20] A="Cost effectiveness ($/DALY) – NEW"
    B  ='Sierra Leone CEA'!B263   <- as written in B20  (pattern 1 of 7 in this row)  fmt [$$]#,##0.00
        values: B=56.11036581
    C  ='wo <5 Sierra Leone CEA'!B247   <- as written in C20  (pattern 2 of 7 in this row)  fmt [$$]#,##0.00
        values: C=98.71881948
    D  ='Nigeria CEA'!B263   <- as written in D20  (pattern 3 of 7 in this row)  fmt [$$]#,##0.00
        values: D=27.266983
    E  ='wo <5 Nigeria CEA'!B247   <- as written in E20  (pattern 4 of 7 in this row)  fmt [$$]#,##0.00
        values: E=45.67999248
    F  ='Guinea CEA'!B263   <- as written in F20  (pattern 5 of 7 in this row)  fmt [$$]#,##0.00
        values: F=66.31769567
    G  ='wo <5 Guinea CEA'!B247   <- as written in G20  (pattern 6 of 7 in this row)  fmt [$$]#,##0.00
        values: G=111.8552152
    H  =AVERAGE(B20:G20)   <- as written in H20  (pattern 7 of 7 in this row)  fmt [$$]#,##0.00
        values: H=67.6581786
[21] G="% change in $/DALY:"
    H  =(H20-H19)/H19   <- as written in H21  fmt + 0.00%;- 0.00%
        values: H=0.5511408491
```
