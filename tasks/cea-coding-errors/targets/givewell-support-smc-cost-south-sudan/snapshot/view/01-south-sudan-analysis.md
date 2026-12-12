# South Sudan analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="South Sudan, 2023-2025"
[3] A="Costs"
[4] E="Overall" | I="Total" | J="Notes"
    F:H  entered values: F=2023, G=2024, H=2025
[5] B="Total spending by Malaria Consortium (including research and overheads)" | J="See "Source: South Sudan Summary 2023-25""
    F:H  =sum('Source South Sudan Summary 2023'!B46,'Source South Sudan Summary 2023'!B48:B49)   <- as written in F5  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: F=1342354.297, G=1333058.346, H=1294956.477
    I  =sum(F5:H5)   <- as written in I5  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=3970369.12
[6] B="Total spending by other philanthropic actors" | J="See "Source: South Sudan Summary 2023-25""
    F:H  ='Source South Sudan Summary 2023'!B47   <- as written in F6  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: F=0, G=185370.14, H=0
    I  =sum(F6:H6)   <- as written in I6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=185370.14
[7] B="Total spending by governments" | J="See "Source: South Sudan Summary 2023-25""
    F:H  ='Source South Sudan Summary 2023'!B51   <- as written in F7  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: F=108961.7679, G=121886.3237, H=121849.8454
    I  =sum(F7:H7)   <- as written in I7  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=352697.937
[8] B="Total spending" | J="Calculation"
    F:H  =sum(F5:F7)   <- as written in F8  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: F=1451316.065, G=1640314.81, H=1416806.322
    I  =sum(F8:H8)   <- as written in I8  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=4508437.197
[9] B="Total reported target population" | J="See "Coverage projection" sheet"
    F:H  ='Coverage projection'!B2   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=61986, G=76457.24, H=77680
    I  =sum(F9:H9)   <- as written in I9  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=216123.24
[10] B="Cost per child targeted covered by Malaria Consortium" | J="Calculation"
    F:I  =F5/F$9   <- as written in F10  fmt "$"#,##0.00
        values: F=21.65576577, G=17.43534486, H=16.67039749, I=18.37085692
[11] B="Cost per child targeted covered by other philanthropic actors" | J="Calculation"
    F:I  =F6/F$9   <- as written in F11  fmt "$"#,##0.00
        values: F=0, G=2.424494266, H=0, I=0.8577057238
[12] B="Cost per child targeted covered by governments" | J="Calculation"
    F:I  =F7/F9   <- as written in F12  fmt "$"#,##0.00
        values: F=1.757844802, G=1.594176349, H=1.56861284, I=1.631929713
[13] B="Overall cost per child targeted" | J="Calculation"
    F:I  =sum(F10:F12)   <- as written in F13  fmt "$"#,##0.00
        values: F=23.41361057, G=21.45401547, H=18.23901033, I=20.86049236
[15] A="Coverage"
[17] B="Total person-months of coverage" | J="See "Coverage projection" sheet"
    F  entered values: F=221352  fmt #,##0
    G:H  ='Coverage projection'!C6   <- as written in G17  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=338896.7163, H=344316.6
    I  =sum(F17:H17)   <- as written in I17  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=904565.3163
[18] B="Adjustment for dose adherence" | J="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    E  entered values: E=0.939  fmt 0%
[19] B="Adjustment for self-report bias" | J="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology." [note]
    E  entered values: E=0.85  fmt 0%
[20] B="Adjusted total person-months of coverage" | J="Calculation"
    F:I  =F17*$E$18*$E$19   <- as written in F20  fmt #,##0
        values: F=176672.0988, G=270490.4141, H=274816.2943, I=721978.8072
[22] A="Cost per output"
[24] B="Cost per SMC cycle administered (total costs / total person-months of coverage)" | J="Calculation"
    F:I  =F8/F20   <- as written in F24  fmt "$"#,##0.00
        values: F=8.214744007, G=6.064225289, H=5.155466949, I=6.244556145
[25] B="Fraction of costs covered by Malaria Consortium" | J="Calculation"
    F:I  =F5/F8   <- as written in F25  fmt 0%
        values: F=0.9249220962, G=0.8126844543, H=0.9139968227, I=0.8806530837
[26] B="Fraction of costs covered by other philanthropic actors" | J="Calculation"
    F:I  =F6/F8   <- as written in F26  fmt 0%
        values: F=0, G=0.1130088803, H=0, I=0.0411162742
[27] B="Fraction of costs covered by governments" | J="Calculation"
    F:I  =F7/F8   <- as written in F27  fmt 0%
        values: F=0.0750779038, G=0.07430666539, H=0.08600317734, I=0.07823064215
[28] B="Number of SMC cycles per year" | J="Calculation"
    F:H  ='Coverage projection'!B5   <- as written in F28  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=4, G=5, H=5
    I  =average.weighted('Coverage projection'!B5,'Coverage projection'!B2*'Coverage projection'!B4,'Coverage projection'!C5,'Coverage projection'!C2*'Coverage projection'!C4,'Coverage projection'!D5,'Coverage projection'!D2*'Coverage projection'!D4)   <- Google-only formula recovered from the export wrapper, as in I28; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=4.713191418
```
