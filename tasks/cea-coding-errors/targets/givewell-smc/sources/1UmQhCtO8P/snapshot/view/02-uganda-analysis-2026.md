# Uganda analysis (2026)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Uganda analysis, 2026"
[3] A="Costs"
[4] E="Overall" | F="Uganda" | G="Notes"
[5] B="Total spending by Malaria Consortium (including research and overheads)" | G="See "UGANDA 2026 costs" sheet"
    F  ='Source Uganda 2026 costs'!H95   <- as written in F5  fmt "$"#,##0
        values: F=1297171.358
[6] B="Total spending by other philanthropic actors" | G="See "UGANDA 2026 costs" sheet"
    F  ='Source Uganda 2026 costs'!H96   <- as written in F6  fmt "$"#,##0
        values: F=0
[7] B="Total spending by governments" | G="See "UGANDA 2026 costs" sheet"
    F  ='Source Uganda 2026 costs'!H97   <- as written in F7  fmt "$"#,##0
        values: F=154835.1968
[8] B="Total spending" | G="Calculation"
    F  =sum(F5:F7)   <- as written in F8  fmt "$"#,##0
        values: F=1452006.555
[9] B="Total reported target population" | G="Malaria Consortium, 2023 SMC Philanthropy Report, Table 3"
    F  ='Source 2023 Coverage'!D25   <- as written in F9  fmt #,##0
        values: F=153995
[10] B="Cost per child targeted covered by Malaria Consortium" | G="Calculation"
    F  =F5/F$9   <- as written in F10  fmt "$"#,##0.00
        values: F=8.423464128
[11] B="Cost per child targeted covered by other philanthropic actors" | G="Calculation"
    F  =F6/F$9   <- as written in F11  fmt "$"#,##0.00
        values: F=0
[12] B="Cost per child targeted covered by governments" | G="Calculation"
    F  =F7/F9   <- as written in F12  fmt "$"#,##0.00
        values: F=1.005456001
[13] B="Overall cost per child targeted" | G="Calculation"
    F  =sum(F10:F12)   <- as written in F13  fmt "$"#,##0.00
        values: F=9.428920129
[15] A="Coverage"
[17] B="Average coverage across cycles"
    F  ='Coverage Analysis'!J9   <- as written in F17  fmt 0.0%
        values: F=0.941
[18] B="Total person-months of coverage"
    F  ='Coverage Analysis'!J17   <- as written in F18  fmt #,##0
        values: F=736096.1
[19] B="Adjustment for dose adherence" | G="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    E  entered values: E=0.939  fmt 0%
[20] B="Adjustment for self-report bias" | G="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology." [note]
    E  entered values: E=0.85  fmt 0%
[21] B="Adjusted coverage across cycles"
    F  =F17*$E$19*$E$20   <- as written in F21  fmt 0.0%
        values: F=0.75105915
[22] B="Adjusted total person-months of coverage"
    F  =$E$19*$E$20*F18   <- as written in F22  fmt #,##0
        values: F=587515.1022
[24] A="Cost per output"
[26] B="Number of cycles"
    F  entered values: F=5  fmt #,##0.0
[27] B="Cost per SMC cycle administered (total costs / adjusted average coverage across cycles)"
    F  =(F13/F26)/F21   <- as written in F27  fmt "$"#,##0.00
        values: F=2.510832903
[28] B="Cost per SMC cycle administered (total costs / total person-months of coverage)"
    F  =F8/F22   <- as written in F28  fmt "$"#,##0.00
        values: F=2.471436989
[29] B="Cost per SMC cycle administered"
    F  =AVERAGE(F27:F28)   <- as written in F29  fmt "$"#,##0.00
        values: F=2.491134946
[30] D="% difference"
    F  =(ABS(F28-F27))/((F27+F28)/2)   <- as written in F30  fmt 0.0%
        values: F=0.01581444386
[31] B="Fraction of costs covered by Malaria Consortium"
    F  =F5/$F$8   <- as written in F31  fmt 0%
        values: F=0.8933646709
[32] B="Fraction of costs covered by other philanthropic actors"
    F  =F6/$F$8   <- as written in F32  fmt 0%
        values: F=0
[33] B="Fraction of costs covered by governments"
    F  =F7/$F$8   <- as written in F33  fmt 0%
        values: F=0.1066353291
```
