# Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Assumptions"
[2]
    A:B  ='Budget inputs'!A2   <- as written in A2  fmt #,##0
        values: A=Number of students (standards 1-4), B=3446189
[3]
    A:B  ='Budget inputs'!A3   <- as written in A3  fmt #,##0
        values: A=Number of schools in country, B=5770
[5]
    A:B  ='Budget inputs'!A6   <- as written in A5  fmt #,##0
        values: A=% of schools first implemented in first …, B=0.1
[6]
    A:B  ='Budget inputs'!A7   <- as written in A6  fmt #,##0
        values: A=% of schools first implemented in second…, B=0.15
[7]
    A:B  ='Budget inputs'!A8   <- as written in A7  fmt #,##0
        values: A=% of schools first implemented in third …, B=0.2
[8]
    A:B  ='Budget inputs'!A9   <- as written in A8  fmt #,##0
        values: A=% of schools first implemented in fourth…, B=0.25
[9]
    A:B  ='Budget inputs'!A10   <- as written in A9  fmt #,##0
        values: A=% of schools first implemented in fifth …, B=0.2
[10]
    A:B  ='Budget inputs'!A11   <- as written in A10  fmt #,##0
        values: A=% of schools first implemented in sixth …, B=0.1
[12]
    A:B  ='Budget inputs'!A13   <- as written in A12  fmt #,##0
        values: A=Max class size/tablets per school, B=160
[13]
    A:B  ='Budget inputs'!A14   <- as written in A13  fmt #,##0
        values: A=Tablets, accessories, spare parts, logis…, B=84
[14]
    A:B  ='Budget inputs'!A17   <- as written in A14  fmt #,##0
        values: A=Solar costs per school, B=2400
[15]
    A:B  ='Budget inputs'!A18   <- as written in A15  fmt #,##0
        values: A=Solar maintenance, B=0.05
[16]
    A:B  ='Budget inputs'!A21   <- as written in A16  fmt #,##0
        values: A=Cages/storage production and installatio…, B=500
[17]
    A:B  ='Budget inputs'!A22   <- as written in A17  fmt #,##0
        values: A=Govt/Partner implementation cost per sch…, B=2500
[18]
    A:B  ='Budget inputs'!A25   <- as written in A18  fmt #,##0
        values: A=Number of year of govt/partner implement…, B=3
[19]
    A:B  ='Budget inputs'!A26   <- as written in A19  fmt #,##0
        values: A=Research costs per year, B=500000
[20]
    A:B  ='Budget inputs'!A27   <- as written in A20  fmt #,##0
        values: A=Pre-launch learning and convenings, B=500000
[21]
    A:B  ='Budget inputs'!A28   <- as written in A21  fmt 0.00%
        values: A=Contingency, B=0.1
[23] A="School Year Budget" | H="Gov takeover" | I="Notes"
    B  entered values: B=2023
    C:G  =B23+1   <- as written in C23
        values: C=2024, D=2025, E=2026, F=2027, G=2028
[24] A="Assumptions"
[25] A="Portion of schools launched" | I="Budget inputs tab"
    B  =B5   <- as written in B25  (pattern 1 of 6 in this row)  fmt 0.00%
        values: B=0.1
    C  =$B6   <- as written in C25  (pattern 2 of 6 in this row)  fmt 0.00%
        values: C=0.15
    D  =$B7   <- as written in D25  (pattern 3 of 6 in this row)  fmt 0.00%
        values: D=0.2
    E  =$B8   <- as written in E25  (pattern 4 of 6 in this row)  fmt 0.00%
        values: E=0.25
    F  =$B9   <- as written in F25  (pattern 5 of 6 in this row)  fmt 0.00%
        values: F=0.2
    G  =$B10   <- as written in G25  (pattern 6 of 6 in this row)  fmt 0.00%
        values: G=0.1
[26] A="Number of new schools" | I="Budget inputs tab"
    B:G  =$B3*B25   <- as written in B26  (pattern 1 of 2 in this row)
        values: B=577, C=865.5, D=1154, E=1442.5, F=1154, G=577
    H  =sum(B26:G26)/5   <- as written in H26  (pattern 2 of 2 in this row)
        values: H=1154
[27] A="Number of new students served" | I="Budget inputs tab"
    B:G  =$B$2*B25   <- as written in B27  fmt 0
        values: B=344618.9, C=516928.35, D=689237.8, E=861547.25, F=689237.8, G=344618.9
[29] A="Item Costs" | I="Costs incurred during during each year of program"
[30] A="Pre-launch learning and convenings" | I="Budget inputs tab"
    B  =B20   <- as written in B30  fmt "$"#,##0
        values: B=500000
[31] A="Solution costs" | I="Cost of tablets assuming 160 tablets bought for each school implemented in a given year. Year 6 replaces additionally replaces all tablets bought in year 1. Government takeover phase assumes that tablets are bought once every 5 years."
    B:F,H  =$B13*$B12*B26   <- as written in B31  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=7754880, C=11632320, D=15509760, E=19387200, F=15509760, H=15509760
    G  =$B13*$B12*G26+B31   <- as written in G31  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=15509760
[32] A="Solar Setup" | I="Cost of setting up solar in new schools implemented"
    B:H  =B26*$B14   <- as written in B32  fmt "$"#,##0
        values: B=1384800, C=2077200, D=2769600, E=3462000, F=2769600, G=1384800, H=2769600
[33] A="Solar maintenance" | I="maintenance cost for all solar installed to date. For government takeover phase, this is rolled into the solar-setup cost."
    C:G  =sum($B32:B32)*$B$15   <- as written in C33  fmt "$"#,##0
        values: C=69240, D=173100, E=311580, F=484680, G=623160
[34] A="Cages/Storage" | I="Cost of setting storage in new schools implemented"
    B:G  =$B16*B26   <- as written in B34  fmt "$"#,##0
        values: B=288500, C=432750, D=577000, E=721250, F=577000, G=288500
[35] A="Implementation costs" | I="Cost of 3 years of implementation paid upfront for each new school set-up. During government takeover phase, we assume that this cost continues for all implemented schools."
    B:G  =$B17*B26*$B$18   <- as written in B35  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4327500, C=6491250, D=8655000, E=10818750, F=8655000, G=4327500
    H  =$B17*H26*5   <- as written in H35  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=14425000
[36] A="Research" | I="Budget inputs tab"
    B  =B19   <- as written in B36  fmt "$"#,##0
        values: B=500000
[37] A="Contingency" | I="Additional percent on top of costs"
    B:H  =$B$21*sum(B31:B35)   <- as written in B37  fmt "$"#,##0
        values: B=1375568, C=2070276, D=2768446, E=3470078, F=2799604, G=2213372, H=3270436
[38] A="Additional Imagine Worldwide staff costs" | I="Includes $1 million each for Malawi and Central office costs, based on conversation with IW."
    B  entered values: B=2000000  fmt "$"#,##0
    C:G  =B38   <- as written in C38  fmt "$"#,##0
        values: C=2000000, D=2000000, E=2000000, F=2000000, G=2000000
[39] A="TOTAL"
    B:G  =sum(B30:B38)   <- as written in B39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=18131248, C=24773036, D=32452906, E=40170858, F=32795644, G=26347092
    H  =sum(H31:H37)   <- as written in H39  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=35974796
[41] A="cumulative students"
    B  =B2*0.1   <- as written in B41  (pattern 1 of 3 in this row)  fmt 0
        values: B=344618.9
    C:G  =B41+$B2*C25   <- as written in C41  (pattern 2 of 3 in this row)  fmt 0
        values: C=861547.25, D=1550785.05, E=2412332.3, F=3101570.1, G=3446189
    H  =G41   <- as written in H41  (pattern 3 of 3 in this row)  fmt 0
        values: H=3446189
[42] A="per student cost"
    B:H  =B39/B41   <- as written in B42  fmt "$"#,##0.0
        values: B=52.61245973, C=28.75412347, D=20.92675964, E=16.6522904, F=10.5738845, G=7.645283529, H=10.43900842
[44] B="total"
[45] A="Total Cost During IW phase"
    B  =sum(B39:G39)   <- as written in B45  fmt "$"#,##0
        values: B=174670784
[46] A="total student-years"
    B  =sum(B41:G41)   <- as written in B46  fmt 0
        values: B=11717042.6
[47] A="cost/student-year"
    B  =B45/B46   <- as written in B47  fmt "$"#,##0.00
        values: B=14.90741222
[49] A="cost/student-year after government takeover"
    B  =H42   <- as written in B49  fmt "$"#,##0.00
        values: B=10.43900842
```
