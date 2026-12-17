# 2020-2023 per-year analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-year analysis"
[2] B="March - December 2020" [note] | C="2021 (Jan - December)" | D="2022 (Jan - December)" | E="2023 (Jan - December)" | F="Overall (March 2020 - Dec 2023)" | G="Source" | H="Notes"
[3] A="Number of infants enrolled"
[4] A="Number of infants enrolled in New Incentives program" | G="New Incentives monitoring results [January 2024]"
    B:E  entered values: B=58178, C=171910, D=630119, E=1518511  fmt #,##0
    F  =SUM(B4:E4)   <- as written in F4  fmt #,##0
        values: F=2378718
[6] A="Estimate of repeat enrollments" [note]
[7] A="Expected scarring rate from BCG vaccination" | G="BCG vaccines: WHO position paper – February 2018" [note]
    B:F  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9  fmt 0%
[8] A="% of infants with only one BCG scar" | G="New Incentives monitoring results [January 2024]"
    B:E  entered values: B=0.9401, C=0.9789, D=0.9895, E=0.9964  fmt 0%
    F  =AVERAGE.WEIGHTED(B8:E8,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  fmt 0%
        values: F=0.9919305053
[9] A="% of infants with two or more BCG scars" | G="New Incentives monitoring results [January 2024]"
    B:E  entered values: B=0.0044, C=0.0009, D=0.0003, E=0.0001  fmt 0.0%
    F  =AVERAGE.WEIGHTED(B9:E9,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  fmt 0.00%
        values: F=0.0003159638932
[10] A="Difference between expected scarring rate and actual scarring rate" | G="Calculation"
    B:E  =B8-B7   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.0401, C=0.0789, D=0.0895, E=0.0964
    F  =AVERAGE.WEIGHTED(B10:E10,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.0919305053
[11] A="Repeat enrollments as a % of total enrollments, best guess based on BCG scar data" | G="Calculation"
    B:E  =B10/B7+B9   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.04895555556, C=0.08856666667, D=0.09974444444, E=0.1072111111
    F  =AVERAGE.WEIGHTED(B11:E11,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.1024609698
[13] A="Total infants enrolled, adjusted for repeat enrollments" | G="Calculation"
    B:E  =B4*(1-B11)   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=55329.86369, C=156684.5043, D=567268.1304, E=1355709.748
    F  =SUM(B13:E13)   <- as written in F13  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=2134992.247
[15] A="Costs"
[16] A="Total costs to New Incentives" | G="Calculation"
    B  =sum('Source NI Nov 2017 - Dec 2023 m'!AD93:AM93)   <- as written in B16  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: B=2152757
    C  =sum('Source NI Nov 2017 - Dec 2023 m'!AN93:AY93)   <- as written in C16  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: C=3634603.53
    D  =sum('Source NI Nov 2017 - Dec 2023 m'!AZ93:BK93)   <- as written in D16  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: D=11355940.06
    E  =sum('Source NI Nov 2017 - Dec 2023 m'!BL93:BW93)   <- as written in E16  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: E=23399096.75
    F  =sum(B16:E16)   <- as written in F16  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: F=40542397.34
[17] A="New Incentives' cost per enrolled infant (not adjusted for repeat enrollments)" | G="Calculation"
    B:F  =B16/B4   <- as written in B17  fmt "$"#,##0.00
        values: B=37.00293926, C=21.1424788, D=18.02189755, E=15.40923757, F=17.04380147
[18] A="New Incentives' cost per enrolled infant (adjusted for repeat enrollments)" | G="Calculation"
    B:F  =B16/B13   <- as written in B18  fmt "$"#,##0.00
        values: B=38.90768667, C=23.19695585, D=20.0186463, E=17.25966548, F=18.98948223
[19] A="Government cost per (counterfactual) full immunization" | G="Calculation"
    B:F  ='Government and Gavi costs'!$C$36   <- as written in B19  fmt "$"#,##0.00
        values: B=34.28597591, C=34.28597591, D=34.28597591, E=34.28597591, F=34.28597591
[20] A="Gavi cost per (counterfactual) full immunization" | G="Calculation"
    B:F  ='Government and Gavi costs'!$C$37   <- as written in B20  fmt "$"#,##0.00
        values: B=28.63798472, C=28.63798472, D=28.63798472, E=28.63798472, F=28.63798472
```
