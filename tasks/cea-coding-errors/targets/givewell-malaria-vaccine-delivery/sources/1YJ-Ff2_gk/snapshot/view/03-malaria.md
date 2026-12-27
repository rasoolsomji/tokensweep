# Malaria

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="% of deaths occuring at each age"
[2] C="Status quo assumptions" | D="Carneiro et al." | E="IHME"
[3] B="0-1 years"
    C  entered values: C=0.2  fmt 0%
    D  =SUM(Carneiro!$F$4:$F$15)/SUM(Carneiro!$F$4:$F$63)   <- as written in D3  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: D=0.4522915101
    E  =SUM('u5 IHME'!$H$3:$H$4)/(SUM('u5 IHME'!$H$3:$H$6)+('u5 IHME'!$H$7*0.2))   <- as written in E3  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2983047227
[4] B="1-2 years"
    C  entered values: C=0.2  fmt 0%
    D  =SUM(Carneiro!$F$16:$F$27)/SUM(Carneiro!$F$4:$F$63)   <- as written in D4  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: D=0.2947300633
    E  ='u5 IHME'!H5/(SUM('u5 IHME'!$H$3:$H$6)+('u5 IHME'!$H$7*0.2))   <- as written in E4  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2196115503
[5] B="2-3 years"
    C  entered values: C=0.2  fmt 0%
    D  =SUM(Carneiro!$F$28:$F$39)/SUM(Carneiro!$F$4:$F$63)   <- as written in D5  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: D=0.1387785768
    E  =('u5 IHME'!$H$6*0.6)/(SUM('u5 IHME'!$H$3:$H$6)+('u5 IHME'!$H$7*0.2))   <- as written in E5  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2800425371
[6] B="3-4 years"
    C  entered values: C=0.2  fmt 0%
    D  =SUM(Carneiro!$F$40:$F$51)/SUM(Carneiro!$F$4:$F$63)   <- as written in D6  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: D=0.07223355157
    E  =('u5 IHME'!$H$6*0.4)/(SUM('u5 IHME'!$H$3:$H$6)+('u5 IHME'!$H$7*0.2))   <- as written in E6  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1866950247
[7] B="4-5 years"
    C  entered values: C=0.2  fmt 0%
    D  =SUM(Carneiro!$F$52:$F$63)/SUM(Carneiro!$F$4:$F$63)   <- as written in D7  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: D=0.04196629816
    E  =('u5 IHME'!H7*0.2)/(SUM('u5 IHME'!$H$3:$H$6)+('u5 IHME'!$H$7*0.2))   <- as written in E7  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.01534616514
[8] B="Total"
    C:E  =SUM(C3:C7)   <- as written in C8  fmt 0%
        values: C=1, D=1, E=1
[10] A="Probability of dying from malaria at each age"
[11] C="Status quo assumptions" | D="Carneiro et al." | E="IHME"
[12] B="0-1 years"
    C  entered values: C=0.005  fmt 0.0%
    D:E  =$C$17*D3   <- as written in D12  fmt 0.00%
        values: D=0.01130728775, E=0.007457618068
[13] B="1-2 years"
    C  entered values: C=0.005  fmt 0.0%
    D:E  =$C$17*D4   <- as written in D13  fmt 0.00%
        values: D=0.007368251583, E=0.005490288758
[14] B="2-3 years"
    C  entered values: C=0.005  fmt 0.0%
    D:E  =$C$17*D5   <- as written in D14  fmt 0.00%
        values: D=0.00346946442, E=0.007001063427
[15] B="3-4 years"
    C  entered values: C=0.005  fmt 0.0%
    D:E  =$C$17*D6   <- as written in D15  fmt 0.00%
        values: D=0.001805838789, E=0.004667375618
[16] B="4-5 years"
    C  entered values: C=0.005  fmt 0.0%
    D:E  =$C$17*D7   <- as written in D16  fmt 0.00%
        values: D=0.001049157454, E=0.0003836541286
[17] B="Total"
    C:E  =SUM(C12:C16)   <- as written in C17  fmt 0.0%
        values: C=0.025, D=0.025, E=0.025
```
