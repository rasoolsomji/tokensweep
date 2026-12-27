# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source" | B="Program description and notes" | C="Total cost" | D="Total number of people screened" | E="Cost per person screened" | F="Year" | G="Inflation adjustment" [note] | H="Inflation-adjusted cost per person screened"
[2] A="Baik et al 2023" | B="Very intensive with universal sputum collection" [note]
    E  entered values: E=36  fmt "$"#,##0.00
    F:G  entered values: F=2021, G=1.12
    H  =E2*G2   <- as written in H2  fmt "$"#,##0.00
        values: H=40.32
[3] A="Jo et al 2021" | B="Combined facility and community-based active case-finding intervention: actual"
    C  entered values: C=433078  fmt "$"#,##0.00
    D  entered values: D=20386  fmt #,##0
    E  =C3/D3   <- as written in E3  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=21.24389287
    F:G  entered values: F=2018, G=1.21
    H  =E3*G3   <- as written in H3  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: H=25.70511037
[4] B="Combined facility and community-based active case-finding intervention: modeled"
    C  entered values: C=822000  fmt "$"#,##0.00
    D  entered values: D=100000  fmt #,##0
    E  =C4/D4   <- as written in E4  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=8.22
    F:G  entered values: F=2018, G=1.21
    H  =E4*G4   <- as written in H4  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: H=9.9462
[5] A="Yadav et al 2014" | B="Households of smear-positive case-patients registered for treatment in the previous two years were visited (along with their household contacts and neighbours)" [note]
    C  entered values: C=535000  fmt "$"#,##0.00
    D  entered values: D=35005  fmt #,##0
    E  =C5/D5   <- as written in E5  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=15.28353092
    F:G  entered values: F=2012, G=1.32
    H  =E5*G5   <- as written in H5  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: H=20.17426082
[6] A="Brümmer et al 2023" | B="Simulation of cost-effectiveness of different approaches for community-based TB case-finding: Method 2 - Point-of-care CRP screening"
    C  entered values: C=1800000  fmt "$"#,##0.00
    D  entered values: D=100000  fmt #,##0
    E  =C6/D6   <- as written in E6  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=18
    F:G  entered values: F=2023, G=1
    H  =E6*G6   <- as written in H6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: H=18
[7] B="Simulation of cost-effectiveness of different approaches for community-based TB case-finding: Method 4 - Xpert Ultra for all"
    C  entered values: C=4000000  fmt "$"#,##0.00
    D  entered values: D=100000  fmt #,##0
    E  =C7/D7   <- as written in E7  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=40
    F:G  entered values: F=2023, G=1
    H  =E7*G7   <- as written in H7  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: H=40
[8] A="ScreenTB" | B="Interactive tool created by WHO. See cell note for specifics." [note]
    C  =AVERAGE(732266508, 772921457)+6147107177   <- as written in C8  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: C=6899701160
    D  =1266807458+140756384   <- as written in D8  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=1407563842
    E  =C8/D8   <- as written in E8  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: E=4.901874397
    F:G  entered values: F=2022, G=1.04
    H  =E8*G8   <- as written in H8  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: H=5.097949373
[10] A="Average (with large subjective downward adjustment for universal sputum programs)" [note]
    H  =AVERAGE((H2*0.5), H3:H6,(H7*0.5), H8)   <- as written in H10  fmt "$"#,##0.00
        values: H=17.01193151
[11] A="Cost per person screened (with adjustment for costs at scale)" [note]
    H  =H10*0.75   <- as written in H11  fmt "$"#,##0.00
        values: H=12.75894863
[12] A="Share of >15 population screened"
    H  entered values: H=0.7  fmt 0%
[13] A="Share of population aged >15 years"
    H  =1-0.27   <- as written in H13  fmt 0%
        values: H=0.73
[14] A="Cost per person in population"
    H  =H11*H12*H13   <- as written in H14  fmt "$"#,##0.00
        values: H=6.519822751
```
