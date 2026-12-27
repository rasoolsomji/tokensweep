# Budget inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Assumptions" | B="Value" | C="Source" | D="notes"
[2] A="Number of students (standards 1-4)" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=3446189  fmt #,##0
[3] A="Number of schools in country" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=5770
[4] A="students per school" | C="calculation"
    B  =B2/B3   <- as written in B4  fmt 0
        values: B=597.259792
[6] A="% of schools first implemented in first academic year" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=0.1  fmt 0.00%
[7] A="% of schools first implemented in second academic year" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=0.15  fmt 0.00%
[8] A="% of schools first implemented in third academic year" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=0.2  fmt 0.00%
[9] A="% of schools first implemented in fourth academic year" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=0.25  fmt 0.00%
[10] A="% of schools first implemented in fifth academic year" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=0.2  fmt 0.00%
[11] A="% of schools first implemented in sixth academic year" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=0.1  fmt 0.00%
[13] A="Max class size/tablets per school" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=160
[14] A="Tablets, accessories, spare parts, logistics" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=84  fmt "$"#,##0.00
[15] A="per student-year tablet costs" | C="calculation" | D="amortizing tablet costs over conservative 5-year life span"
    B  =(B14*B13/B4)/5   <- as written in B15  fmt "$"#,##0.00
        values: B=4.50055409
[17] A="Solar costs per school" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=2400  fmt "$"#,##0.00
[18] A="Solar maintenance" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=0.05  fmt 0.00%
[19] A="per student-year solar costs" | C="calculation" | D="amortizing solar costs over conservative 10-year life span, and assuming conservative 10% upkeep costs"
    B  =(B17/10)/B4+B18*(B17)/B4   <- as written in B19  fmt "$"#,##0.00
        values: B=0.60275278
[21] A="Cages/storage production and installation per school" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=500  fmt "$"#,##0.00
[22] A="Govt/Partner implementation cost per school" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  entered values: B=2500  fmt "$"#,##0.00
[23] A="per student-year implementation costs" | C="calculation"
    B  =B22/B4   <- as written in B23  fmt "$"#,##0.00
        values: B=4.185783194
[25] A="Number of year of govt/partner implementation support"
    B  entered values: B=3
[26] A="Research costs per year"
    B  entered values: B=500000  fmt "$"#,##0
[27] A="Pre-launch learning and convenings"
    B  entered values: B=500000  fmt "$"#,##0
[28] A="Contingency"
    B  entered values: B=0.1  fmt 0%
[30] A="Sanity check for government costs after they take over" | C="calculation"
    B  =B23+B19+B15   <- as written in B30  fmt "$"#,##0.00
        values: B=9.289090064
[33] A="School Year Budget" | H="Gov takeover"
    B  entered values: B=2023
    C:G  =B33+1   <- as written in C33
        values: C=2024, D=2025, E=2026, F=2027, G=2028
[34] A="Portion of schools launched"
    B:G  entered values: B=0.1, C=0.15, D=0.2, E=0.25, F=0.2, G=0.1
[35] A="Number of new schools"
    B:G  =$B3*B34   <- as written in B35  (pattern 1 of 2 in this row)
        values: B=577, C=865.5, D=1154, E=1442.5, F=1154, G=577
    H  =sum(B35:G35)/5   <- as written in H35  (pattern 2 of 2 in this row)
        values: H=1154
[36] A="Number of new students served"
    B:G  =$B$2*B34   <- as written in B36  fmt 0
        values: B=344618.9, C=516928.35, D=689237.8, E=861547.25, F=689237.8, G=344618.9
[37] A="Item Cost"
[38] A="Pre-launch learning and convenings"
    B  entered values: B=500000  fmt "$"#,##0
[39] A="Solution costs"
    B  entered values: B=7773344  fmt "$"#,##0
    C:F,H  =$B14*$B13*C35   <- as written in C39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=11632320, D=15509760, E=19387200, F=15509760, H=15509760
    G  =$B14*$B13*G35+B39   <- as written in G39  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=15528224
[40] A="Solar"
    B  entered values: B=1523280  fmt "$"#,##0
    C:H  =C35*$B17   <- as written in C40  fmt "$"#,##0
        values: C=2077200, D=2769600, E=3462000, F=2769600, G=1384800, H=2769600
[41] A="Cages/Storage"
    B  entered values: B=288500  fmt "$"#,##0
    C:G  =$B21*C35   <- as written in C41  fmt "$"#,##0
        values: C=432750, D=577000, E=721250, F=577000, G=288500
[42] A="Implementation costs"
    B  entered values: B=4327500  fmt "$"#,##0
    C:G  =$B22*C35*3   <- as written in C42  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=6491250, D=8655000, E=10818750, F=8655000, G=4327500
    H  =$B22*H35*5   <- as written in H42  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=14425000
[43] A="Research $500,000"
    B  entered values: B=500000  fmt "$"#,##0
[44] A="Contingency"
    B  entered values: B=1441262  fmt "$"#,##0
    C:H  =0.1*(sum(C39:C42))   <- as written in C44  fmt "$"#,##0
        values: C=2063352, D=2751136, E=3438920, F=2751136, G=2152902.4, H=3270436
[45] A="Additional Imagine Worldwide staff costs"
    B  entered values: B=2000000  fmt "$"#,##0
    C:G  =B45   <- as written in C45  fmt "$"#,##0
        values: C=2000000, D=2000000, E=2000000, F=2000000, G=2000000
[46] A="TOTAL"
    B:G  =sum(B38:B45)   <- as written in B46  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=18353886, C=24696872, D=32262496, E=39828120, F=32262496, G=25681926.4
    H  =sum(H39:H44)   <- as written in H46  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=35974796
[48] A="cumulative students"
    B  =B2*0.1   <- as written in B48  (pattern 1 of 3 in this row)  fmt 0
        values: B=344618.9
    C:G  =B48+$B2*C34   <- as written in C48  (pattern 2 of 3 in this row)  fmt 0
        values: C=861547.25, D=1550785.05, E=2412332.3, F=3101570.1, G=3446189
    H  =G48   <- as written in H48  (pattern 3 of 3 in this row)  fmt 0
        values: H=3446189
[49] A="per student"
    B:H  =B46/B48   <- as written in B49  fmt "$"#,##0.0
        values: B=53.25850091, C=28.66571973, D=20.80397667, E=16.51021296, F=10.40198833, G=7.452268694, H=10.43900842
[51] B="total"
[52]
    B  =sum(B46:G46)   <- as written in B52  fmt "$"#,##0
        values: B=173085796.4
[53]
    B  =sum(B48:G48)   <- as written in B53  fmt 0
        values: B=11717042.6
[54]
    B  =B52/B53   <- as written in B54  fmt "$"#,##0.0
        values: B=14.77214023
```
