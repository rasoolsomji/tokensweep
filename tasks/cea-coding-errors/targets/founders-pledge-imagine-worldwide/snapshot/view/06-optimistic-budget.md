# Optimistic Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Assumptions"
[2]
    A  ='Budget inputs'!A2   <- as written in A2  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Number of students (standards 1-4)
    C  ='Budget inputs'!B2   <- as written in C2  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3446189
[3]
    A  ='Budget inputs'!A3   <- as written in A3  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Number of schools in country
    C  ='Budget inputs'!B3   <- as written in C3  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5770
[5]
    A  ='Budget inputs'!A6   <- as written in A5  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=% of schools first implemented in first …
    C  ='Budget inputs'!B6   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1
[6]
    A  ='Budget inputs'!A7   <- as written in A6  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=% of schools first implemented in second…
    C  ='Budget inputs'!B7   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.15
[7]
    A  ='Budget inputs'!A8   <- as written in A7  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=% of schools first implemented in third …
    C  ='Budget inputs'!B8   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.2
[8]
    A  ='Budget inputs'!A9   <- as written in A8  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=% of schools first implemented in fourth…
    C  ='Budget inputs'!B9   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.25
[9]
    A  ='Budget inputs'!A10   <- as written in A9  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=% of schools first implemented in fifth …
    C  ='Budget inputs'!B10   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.2
[10]
    A  ='Budget inputs'!A11   <- as written in A10  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=% of schools first implemented in sixth …
    C  ='Budget inputs'!B11   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1
[12]
    A  ='Budget inputs'!A13   <- as written in A12  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Max class size/tablets per school
    C  ='Budget inputs'!B13   <- as written in C12  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=160
[13]
    A  ='Budget inputs'!A14   <- as written in A13  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Tablets, accessories, spare parts, logis…
    C  ='Budget inputs'!B14   <- as written in C13  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=84
[14]
    A  ='Budget inputs'!A17   <- as written in A14  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Solar costs per school
    C  ='Budget inputs'!B17   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=2400
[15]
    A  ='Budget inputs'!A18   <- as written in A15  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Solar maintenance
    C  ='Budget inputs'!B18   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.05
[16]
    A  ='Budget inputs'!A21   <- as written in A16  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Cages/storage production and installatio…
    C  ='Budget inputs'!B21   <- as written in C16  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=500
[17]
    A  ='Budget inputs'!A22   <- as written in A17  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Govt/Partner implementation cost per sch…
    C  ='Budget inputs'!B22   <- as written in C17  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=2500
[18]
    A  ='Budget inputs'!A25   <- as written in A18  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Number of year of govt/partner implement…
    C  ='Budget inputs'!B25   <- as written in C18  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3
[19]
    A  ='Budget inputs'!A26   <- as written in A19  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Research costs per year
    C  ='Budget inputs'!B26   <- as written in C19  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=500000
[20]
    A  ='Budget inputs'!A27   <- as written in A20  (pattern 1 of 2 in this row)  fmt #,##0
        values: A=Pre-launch learning and convenings
    C  ='Budget inputs'!B27   <- as written in C20  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=500000
[21]
    A  ='Budget inputs'!A28   <- as written in A21  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=Contingency
    C  ='Budget inputs'!B28   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1
[23] A="School Year Budget" | B="Notes" | I="Gov takeover"
    C  entered values: C=2023
    D:H  =C23+1   <- as written in D23
        values: D=2024, E=2025, F=2026, G=2027, H=2028
[24] A="Portion of schools launched" | B="Budget inputs tab"
    C  =C5   <- as written in C24  (pattern 1 of 6 in this row)  fmt 0.00%
        values: C=0.1
    D  =$C6   <- as written in D24  (pattern 2 of 6 in this row)  fmt 0.00%
        values: D=0.15
    E  =$C7   <- as written in E24  (pattern 3 of 6 in this row)  fmt 0.00%
        values: E=0.2
    F  =$C8   <- as written in F24  (pattern 4 of 6 in this row)  fmt 0.00%
        values: F=0.25
    G  =$C9   <- as written in G24  (pattern 5 of 6 in this row)  fmt 0.00%
        values: G=0.2
    H  =$C10   <- as written in H24  (pattern 6 of 6 in this row)  fmt 0.00%
        values: H=0.1
[25] A="Number of new schools" | B="Budget inputs tab"
    C:H  =$C3*C24   <- as written in C25  (pattern 1 of 2 in this row)
        values: C=577, D=865.5, E=1154, F=1442.5, G=1154, H=577
    I  =sum(C25:H25)/5   <- as written in I25  (pattern 2 of 2 in this row)
        values: I=1154
[26] A="Number of new students served" | B="Budget inputs tab"
    C:H  =$C$2*C24   <- as written in C26  fmt 0
        values: C=344618.9, D=516928.35, E=689237.8, F=861547.25, G=689237.8, H=344618.9
[28] A="Item Cost" | B="This budget amortizes all tablet and solar costs over their five year life, rather than recognizing them in the year of spending."
[29] A="Pre-launch learning and convenings" | B="Budget inputs tab"
    C  =C20   <- as written in C29  fmt "$"#,##0
        values: C=500000
[30] A="Solution costs" | B="Cost of tablets assuming 160 tablets bought for each school implemented in a given year. Year 6 replaces additionally replaces all tablets bought in year 1. Government takeover phase assumes that tablets are bought once every 5 years."
    C  =$C13*$C12*C25/5   <- as written in C30  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=1550976
    D:H  =C30+$C13*$C12*D25/5   <- as written in D30  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=3877440, E=6979392, F=10856832, G=13958784, H=15509760
    I  =$C13*$C12*I25   <- as written in I30  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: I=15509760
[31] A="Solar Setup" | B="Cost of setting up solar in new schools implemented"
    C  =C25*$C14/5   <- as written in C31  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=276960
    D:H  =C31+D25*$C14/5   <- as written in D31  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=692400, E=1246320, F=1938720, G=2492640, H=2769600
    I  =I25*$C14   <- as written in I31  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: I=2769600
[32] A="Cages/Storage" | B="Cost of setting storage in new schools implemented"
    C:H  =$C16*C25   <- as written in C32  fmt "$"#,##0
        values: C=288500, D=432750, E=577000, F=721250, G=577000, H=288500
[33] A="Implementation costs" | B="Cost of 3 years of implementation paid upfront for each new school set-up. During government takeover phase, we assume that this cost continues for all implemented schools."
    C:H  =$C17*C25*$C$18   <- as written in C33  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=4327500, D=6491250, E=8655000, F=10818750, G=8655000, H=4327500
    I  =$C17*I25*5   <- as written in I33  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=14425000
[34] A="Research" | B="Budget inputs tab"
    C  =C19   <- as written in C34  fmt "$"#,##0
        values: C=500000
[35] A="Contingency" | B="Additional percent on top of costs"
    C:I  =$C$21*sum(C30:C33)   <- as written in C35  fmt "$"#,##0
        values: C=644393.6, D=1149384, E=1745771.2, F=2433555.2, G=2568342.4, H=2289536, I=3270436
[36] A="Additional Imagine Worldwide staff costs" | B="Includes $1 million each for Malawi and Central office costs, based on conversation with IW."
    C  entered values: C=2000000  fmt "$"#,##0
    D:H  =C36   <- as written in D36  fmt "$"#,##0
        values: D=2000000, E=2000000, F=2000000, G=2000000, H=2000000
[37] A="TOTAL"
    C:H  =sum(C29:C36)   <- as written in C37  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=10088329.6, D=14643224, E=21203483.2, F=28769107.2, G=30251766.4, H=27184896
    I  =sum(I30:I35)   <- as written in I37  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=35974796
[39] A="cumulative students"
    C  =C2*0.1   <- as written in C39  (pattern 1 of 3 in this row)  fmt 0
        values: C=344618.9
    D:H  =C39+$C2*D24   <- as written in D39  (pattern 2 of 3 in this row)  fmt 0
        values: D=861547.25, E=1550785.05, F=2412332.3, G=3101570.1, H=3446189
    I  =H39   <- as written in I39  (pattern 3 of 3 in this row)  fmt 0
        values: I=3446189
[40] A="per student cost"
    C:I  =C37/C39   <- as written in C40  fmt "$"#,##0.0
        values: C=29.27387209, D=16.99642591, E=13.67274156, F=11.92584753, G=9.753694234, H=7.888393817, I=10.43900842
[42] C="total"
[43] A="Total Cost During IW phase"
    C  =sum(C37:H37)   <- as written in C43  fmt "$"#,##0
        values: C=132140806.4
[44] A="total student-years"
    C  =sum(C39:H39)   <- as written in C44  fmt 0
        values: C=11717042.6
[45] A="cost/student-year"
    C  =C43/C44   <- as written in C45  fmt "$"#,##0.0
        values: C=11.27765861
[47] A="cost/student-year after government takeover"
    C  =I40   <- as written in C47  fmt "$"#,##0.0
        values: C=10.43900842
```
