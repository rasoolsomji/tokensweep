# 2019-2022 per-year analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-year analysis"
[2] B="Year 1 (June 2019 - May 2020)" | C="Year 2 (June 2020 - May 2021)" | D="Year 3 (June 2021 - May 2022)" | E="Year 4 to date (June 2022 - December 2022)" | F="Overall (Years 1-4)" | G="Calendar Year 2022 (Jan - Dec 2022)" | H="Source" | I="Notes"
[3] A="Number of infants enrolled"
[4] A="Years 2-4: Total infants enrolled; Year 1: BCG vaccine disbursements" [note] | H="Year 1: New Incentives monitoring and evaluation 2017-2020 and plans for future evaluation (September 2020); Years 2-4: New Incentives monitoring results [December 2022]"
    B:E,G  entered values: B=80372, C=98064, D=289590, E=452460, G=627845  fmt #,##0
    F  =SUM(B4:E4)   <- as written in F4  fmt #,##0
        values: F=920486
[6] A="Estimate of repeat enrollments" [note]
[7] A="Expected scarring rate from BCG vaccination" | H="BCG vaccines: WHO position paper – February 2018" [note]
    B:E,G  entered values: B=0.9, C=0.9, D=0.9, E=0.9, G=0.9  fmt 0%
    F  =AVERAGE.WEIGHTED(B7:E7,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F7; the stored result is all the export keeps  fmt 0%
        values: F=0.9
[8] A="% of infants with only one BCG scar" | H="Year 1: New Incentives monitoring and evaluation 2017-2020 and plans for future evaluation (September 2020); Years 2-4: New Incentives monitoring results [December 2022]" | I="Data we use for Year 1 covers the period from June 1, 2019 to 8th October, 2020"
    B:E,G  entered values: B=0.9737, C=0.972316, D=0.985474, E=0.990277, G=0.989521  fmt 0%
    F  =AVERAGE.WEIGHTED(B8:E8,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  fmt 0%
        values: F=0.9854050574
[9] A="% of infants with two or more BCG scars" | H="Year 1: New Incentives monitoring and evaluation 2017-2020 and plans for future evaluation (September 2020); Years 2-4: New Incentives monitoring results [December 2022]" | I="Data we use for Year 1 covers the period from June 1, 2019 to 8th October, 2020"
    B:E,G  entered values: B=0.0004, C=0.000397, D=0.0006, E=0.000272, G=0.000256  fmt 0.00%
    F  =AVERAGE.WEIGHTED(B9:E9,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  fmt 0.00%
        values: F=0.0003996837844
[10] A="Difference between expected scarring rate and actual scarring rate" | H="Calculation"
    B:E,G  =B8-B7   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.0737, C=0.072316, D=0.085474, E=0.090277, G=0.089521
    F  =AVERAGE.WEIGHTED(B10:E10,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.08540505744
[11] A="Repeat enrollments as a % of total enrollments, best guess based on BCG scar data" | H="Calculation"
    B:E,G  =B10/B7+B9   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.08228888889, C=0.08074811111, D=0.09557111111, E=0.1005797778, G=0.09972377778
    F  =AVERAGE.WEIGHTED(B11:E11,$B$4:$E$4)   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.09529419205
[13] A="Total infants enrolled, adjusted for repeat enrollments" [note] | H="Calculation"
    B:E,G  =B4*(1-B11)   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=73758.27742, C=90145.51723, D=261913.5619, E=406951.6737, G=565233.9247
    F  =SUM(B13:E13)   <- as written in F13  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=832769.0303
[15] A="Costs"
[16] A="Total costs to New Incentives" | H="Calculation"
    B  =sum('Source NI Nov 2017 - Dec 2022 m'!U91:AF91)   <- as written in B16  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=2611333
    C  =sum('Source NI Nov 2017 - Dec 2022 m'!AG91:AR91)   <- as written in C16  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=2847460.9
    D  =sum('Source NI Nov 2017 - Dec 2022 m'!AS91:BD91)   <- as written in D16  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=5312909.94
    E  =SUM('Source NI Nov 2017 - Dec 2022 m'!BE91:BK91)   <- as written in E16  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: E=8436710.75
    F  =sum(B16:E16)   <- as written in F16  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: F=19208414.59
    G  =SUM('Source NI Nov 2017 - Dec 2022 m'!AZ91:BK91)   <- as written in G16  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: G=11275557.06
[17] A="New Incentives' cost per enrolled infant (not adjusted for repeat enrollments)" | H="Calculation"
    B:G  =B16/B4   <- as written in B17  fmt "$"#,##0.00
        values: B=32.4905813, C=29.03676069, D=18.346317, E=18.64631293, F=20.86768793, G=17.95914128
[18] A="New Incentives' cost per enrolled infant (adjusted for repeat enrollments)" | H="Calculation"
    B:G  =B16/B13   <- as written in B18  fmt "$"#,##0.00
        values: B=35.40393148, C=31.58738213, D=20.28497456, E=20.73148065, F=23.06571677, G=19.94847897
[19] A="Government cost per (counterfactual) full immunization" | H="Calculation"
    B:G  ='Government and Gavi costs'!$C$36   <- as written in B19  fmt "$"#,##0.00
        values: B=34.28597591, C=34.28597591, D=34.28597591, E=34.28597591, F=34.28597591, G=34.28597591
[20] A="Gavi cost per (counterfactual) full immunization" | H="Calculation"
    B:G  ='Government and Gavi costs'!$C$37   <- as written in B20  fmt "$"#,##0.00
        values: B=28.63798472, C=28.63798472, D=28.63798472, E=28.63798472, F=28.63798472, G=28.63798472
```
