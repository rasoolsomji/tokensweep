# Simple version - Ambassadors

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Bihar" | C="Maharashtra"
[2] A="Donation to Suvita (arbitrary size)"
    B:C  ='Suvita - Ambassadors '!B27   <- as written in B2  fmt "$"#,##0
        values: B=423535.321, C=423535.321
[3] A="Suvita's cost per child enrolled"
    B:C  ='Suvita - Ambassadors '!B22   <- as written in B3  fmt "$"#,##0.00
        values: B=1.66, C=1.66
[4] A="Cohort of children"
    B:C  =B2/B3   <- as written in B4  fmt #,##0
        values: B=255141.7597, C=255141.7597
[5] A="Probability of death among unvaccinated"
    B:C  ='Suvita - Ambassadors '!B58   <- as written in B5  fmt 0.00%
        values: B=0.012087556, C=0.004386906657
[6] A="RR of vaccination on mortality"
    B:C  ='Suvita - Ambassadors '!B66   <- as written in B6  fmt #,##0.00
        values: B=0.1043113126, C=0.1002008735
[7] A="Increase in vaccination rate, pp"
    B:C  ='Suvita - Ambassadors '!B18   <- as written in B7  fmt #,##0.00
        values: B=0.07938501983, C=0.07938501983
[8] A="Deaths averted, children under 5"
    B:C  =B4*B5*(1-B6)*B7   <- as written in B8  fmt 0.0
        values: B=219.2884168, C=79.95103035
[9] A="Units of value per child death averted"
    B:C  ='Suvita - Ambassadors '!B73   <- as written in B9  fmt #,##0
        values: B=116.2526158, C=116.2526158
[10] A="Total units of value, child deaths averted"
    B:C  =B9*B8   <- as written in B10  fmt #,##0
        values: B=25492.85207, C=9294.516413
[11] A="Cost-effectiveness in multiples of cash transfers, child deaths averted only"
    B:C  =B10/B2/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B11  fmt #,##0.0
        values: B=17.94306379, C=6.541916159
[12] A="Percent of value from other benefits"
    B:C  ='Suvita - Ambassadors '!B144+'Suvita - Ambassadors '!B145   <- as written in B12  fmt 0%
        values: B=0.3873216858, C=0.6252373213
[13] A="Total units of value, before adjustments"
    B:C  =B10/(1-B12)   <- as written in B13  fmt #,##0
        values: B=41608.86958, C=24801.07263
[14] A="Total spending by governments and Gavi on additional vaccinations"
    B:C  =sum('Suvita - Ambassadors '!B31:B32)   <- as written in B14  fmt "$"#,##0
        values: B=371403.9533, C=371403.9533
[15] A="Units of value per dollar"
    B:C  =B13/sum(B2,B14)   <- as written in B15  fmt #,##0.0000
        values: B=0.05234219886, C=0.03119870086
[16] A="Cost-effectiveness before adjustments, multiples of cash transfers"
    B:C  =B15/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B16  fmt #,##0.0
        values: B=15.60341907, C=9.300457656
[17] A="Supplemental charity-level adjustments"
    B:C  ='Suvita - Ambassadors '!B166-1   <- as written in B17  fmt 0%
        values: B=-0.07, C=-0.07
[18] A="Supplemental intervention-level adjustments"
    B:C  ='Suvita - Ambassadors '!B200-1   <- as written in B18  fmt 0%
        values: B=0.168, C=0.168
[19] A="L/F adjustment"
    B:C  ='Suvita - Ambassadors '!B291   <- as written in B19  fmt 0%
        values: B=0.6158709847, C=0.5661604125
[20] A="Cost-effectiveness, multiples of cash transfers"
    B:C  =B16*(1+B17)*(1+B18)*(1+B19)   <- as written in B20  fmt 0.0
        values: B=27.38749093, C=15.82218118
```
