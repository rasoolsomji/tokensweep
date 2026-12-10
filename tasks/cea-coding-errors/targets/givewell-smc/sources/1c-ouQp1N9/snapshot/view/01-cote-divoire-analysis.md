# Cote DIvoire analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Cote D'Ivoire, 2025-2027"
[3] A="Costs"
[4] E="Overall" | I="Total" | J="Notes"
    F:H  entered values: F=2025, G=2026, H=2027
[5] B="Total spending by Malaria Consortium (including research and overheads)" | J="See "Source: Summary 2025-27" sheet"
    F:I  ='Source Summary 2025-27'!B36   <- as written in F5  fmt "$"#,##0.00
        values: F=1278693.492, G=1682916.959, H=1711635.248, I=4673245.699
[6] B="Total spending by other philanthropic actors" | J="See "Source: Summary 2025-27" sheet"
    F:I  ='Source Summary 2025-27'!B42   <- as written in F6  fmt "$"#,##0.00
        values: F=304358.9005, G=0, H=0, I=304358.9005
[7] B="Total spending by governments" | J="See "Source: Summary 2025-27" sheet"
    F:I  ='Source Summary 2025-27'!B46   <- as written in F7  fmt "$"#,##0.00
        values: F=180428.6048, G=173104.0546, H=176212.6818, I=529745.3412
[8] B="Total spending" | J="Calculation"
    F:I  =sum(F5:F7)   <- as written in F8  fmt "$"#,##0.00
        values: F=1763480.998, G=1856021.013, H=1887847.93, I=5507349.941
[9] B="Total reported target population" | J="See "Coverage projection" sheet"
    F:H  ='Coverage projection'!B2   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=199000, G=204771, H=210709.359
    I  =sum('Coverage projection'!B2:D2)   <- as written in I9  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=614480.359
[10] B="Cost per child targeted covered by Malaria Consortium" | J="Calculation"
    F:I  =F5/F$9   <- as written in F10  fmt "$"#,##0.00
        values: F=6.425595439, G=8.218531719, H=8.123204664, I=7.605199467
[11] B="Cost per child targeted covered by other philanthropic actors" | J="Calculation"
    F:I  =F6/F$9   <- as written in F11  fmt "$"#,##0.00
        values: F=1.529441711, G=0, H=0, I=0.4953110316
[12] B="Cost per child targeted covered by governments" | J="Calculation"
    F:I  =F7/F9   <- as written in F12  fmt "$"#,##0.00
        values: F=0.9066764061, G=0.8453543452, H=0.8362831278, I=0.8621029679
[13] B="Overall cost per child targeted" | J="Calculation"
    F:I  =sum(F10:F12)   <- as written in F13  fmt "$"#,##0.00
        values: F=8.861713556, G=9.063886065, H=8.959487792, I=8.962613467
[15] A="Coverage"
[17] B="Total person-months of coverage" | J="See "Coverage projection" sheet"
    F:H  ='Coverage projection'!B6   <- as written in F17  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=557200, G=767891.25, H=842837.436
    I  =sum('Coverage projection'!B6:D6)   <- as written in I17  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=2167928.686
[18] B="Adjustment for dose adherence" | J="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    E  entered values: E=0.939  fmt 0%
[19] B="Adjustment for self-report bias" | J="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology." [note]
    E  entered values: E=0.85  fmt 0%
[20] B="Adjusted total person-months of coverage" | J="Calculation"
    F:I  =$E$18*$E$19*F17   <- as written in F20  fmt #,##0
        values: F=444729.18, G=612892.4012, H=672710.6995, I=1730332.281
[22] A="Cost per output"
[24] B="Cost per SMC cycle administered (total costs / total person-months of coverage)" | J="Calculation"
    F:I  =F8/F20   <- as written in F24  fmt "$"#,##0.00
        values: F=3.965291861, G=3.028298295, H=2.806329572, I=3.182827947
[25] B="Fraction of costs covered by Malaria Consortium" | J="Calculation"
    F:I  =F5/F$8   <- as written in F25  fmt 0%
        values: F=0.7250962693, G=0.9067337851, H=0.9066594936, I=0.8485470779
[26] B="Fraction of costs covered by other philanthropic actors" | J="Calculation"
    F:I  =F6/F$8   <- as written in F26  fmt 0%
        values: F=0.1725898384, G=0, H=0, I=0.05526412953
[27] B="Fraction of costs covered by governments" | J="Calculation"
    F:I  =F7/F$8   <- as written in F27  fmt 0%
        values: F=0.1023138923, G=0.09326621486, H=0.09334050642, I=0.0961887926
[28] B="Number of SMC cycles per year" | J="Calculation"
    F:H  ='Coverage projection'!B5   <- as written in F28  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=4, G=5, H=5
    I  =average.weighted('Coverage projection'!B5,'Coverage projection'!B2*'Coverage projection'!B4,'Coverage projection'!C5,'Coverage projection'!C2*'Coverage projection'!C4,'Coverage projection'!D5,'Coverage projection'!D2*'Coverage projection'!D4)   <- Google-only formula recovered from the export wrapper, as in I28; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=4.698122685
```
