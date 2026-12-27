# Population level BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Best Guess" | C="Pessimistic scenario (25% CI)" | D="Optimistic scenario (75% CI)" | E="Source" | F="Notes"
[2] A="Under-5 mortality"
[3] A="Size of the grant" | E="Confirmed in conversations with ALIMA (unpublished)"
    B:D  entered values: B=1900000, C=1900000, D=1900000  fmt 0.00
[5] A="Under-5 benefits"
[6] A="Total population served under-5" | E="ALIMA program data (unpublished)"
    B  =63905+15570   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=79475
    C  =(63905+15570)*0.8   <- as written in C6  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=63580
    D  =B6*1.2   <- as written in D6  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=95370
[7] A="Counterfactual mortality, all under-5 population (annual risk of death)" | E="Calc" | F="This is based on: 25% weight: 2021 IGME data from these regions of Cameroon: the under-5 mortality rate across these areas was ~2%. Makary is in the Logone and Chari administrative unit, see 2021 data here (97.5 deaths before age 5, per 1000 live births); Mokolo is in the Mayo Tsanaga administrative unit, see 2021 data here (91 deaths before age 5, per 1000 live births) 25% weight: 2018 DHS data (…"
    B  entered values: B=0.027  fmt 0.00%
    C  entered values: C=0.02  fmt 0%
    D  =Data!B83   <- as written in D7  fmt 0.00%
        values: D=0.03638273936
[8] A="Percent decrease in under-5 mortality due to ALIMA's program" | E="GiveWell guesstimate" | F="This is a rough, best guess estimate based on the mortality effects we've seen for programs that also treat low coverage popn's with treatments for common health conditions (e.g, iCCM and CHW programs), adjusted for program intensity and types of condition treated"
    B  entered values: B=0.145  fmt 0.0%
    C:D  entered values: C=0.09, D=0.3  fmt 0%
[9] A="Estimated deaths of children under-5 in population in counterfactual scenario (without ALIMA's programming)" | E="Calc"
    B:D  =B7*B6   <- as written in B9  fmt 0.00
        values: B=2145.825, C=1271.6, D=3469.821853
[10] A="Estimated deaths of children under-5 averted due to ALIMA's programming" | E="Calc"
    B:D  =B8*B9   <- as written in B10  fmt 0.00
        values: B=311.144625, C=114.444, D=1040.946556
[11] A="Value of averting the death of a child under 5" | E="GiveWell's moral weights"
    B:D  entered values: B=116, C=116, D=116  fmt 0.00
[12] A="Totals units of value from averting under-5 mortality" | E="Calc"
    B:D  =B11*B10   <- as written in B12  fmt 0.00
        values: B=36092.7765, C=13275.504, D=120749.8005
[13] A="Units of value from development effects, as a proportion of value from under-5 mortality effects" | E="Development effects tab" | F="Our development effects calculation works by looking across developent effects impact (as proportion of under-5 mortlaity impact) for interventions that we've previously modeled and are similar to treatments here."
    B  ='Development effects estimate'!B24   <- as written in B13  fmt 0%
        values: B=0.189666418
    C:D  entered values: C=0.05, D=0.3  fmt 0%
[14] A="Total units of value with development effects" | E="Calc"
    B:D  =B12*(100%+B13)   <- as written in B14  fmt 0.00
        values: B=42938.36414, C=13939.2792, D=156974.7406
[16] A="Over-5 benefits"
[17] A="Total population served for people over 5" | E="ALIMA program data (unpublished)" | F="Total population served minus the under-5's that are already counted"
    B:D  =(280000+114540)-B6   <- as written in B17  fmt 0.00
        values: B=315065, C=330960, D=299170
[18] A="Counterfactual mortality, over-5 population (annual risk of death)" | E="WHO" | F="Global health observatory data suggests adult mortality rate is 0.6%, suspect higher in this pop'n"
    B:D  entered values: B=0.0072, C=0.004, D=0.012  fmt 0.00%
[19] A="Percent decrease in over-5 mortality due to ALIMA's program" | E="GiveWell guesstimate" | F="We assume impact is half for over-5s"
    B:D  entered values: B=0.07, C=0.04, D=0.2  fmt 0%
[20] A="Estimated deaths of children over-5 in population in counterfactual scenario (without ALIMA's programming)" | E="Calc"
    B:D  =B17*B18   <- as written in B20  fmt 0.0
        values: B=2268.468, C=1323.84, D=3590.04
[21] A="Estimated deaths of over-5s averted due to ALIMA's programming" | E="Calc"
    B:D  =B20*B19   <- as written in B21
        values: B=158.79276, C=52.9536, D=718.008
[22] A="Value of averting the death of a child over 5" | E="GW standard"
    B:D  entered values: B=73, C=73, D=73
[23] A="Totals units of value from averting over-5 mortality" | E="Calc"
    B:D  =B22*B21   <- as written in B23  fmt 0.0
        values: B=11591.87148, C=3865.6128, D=52414.584
[25] A="Units of value per dollar spent on ALIMA's program" | E="Calc"
    B:D  =(B23+B14)/B3   <- as written in B25  fmt 0.000
        values: B=0.02870012401, C=0.009370995789, D=0.1102049077
[26] A="Units of value per dollar donated to GiveWell's benchmark" | E="GiveWell's cost-effectiveness benchmark"
    B:D  entered values: B=0.003, C=0.003, D=0.003  fmt 0.000
[27] A="Cost-effectiveness of ALIMA's program in multiples of GiveWell's benchmark" | E="Calc"
    B:D  =B25/B26   <- as written in B27  fmt 0.00
        values: B=9.566708003, C=3.123665263, D=36.73496923
```
