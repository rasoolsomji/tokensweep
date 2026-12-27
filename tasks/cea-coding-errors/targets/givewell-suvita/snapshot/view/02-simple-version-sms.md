# Simple version - SMS

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Bihar" | C="Bihar (scaled-up estimate)" | D="Maharashtra"
[2] A="Donation to Suvita"
    B:D  ='Suvita - SMS'!B27   <- as written in B2  fmt "$"#,##0
        values: B=444482.1663, C=100000, D=2013526.267
[3] A="Suvita's cost per child enrolled"
    B:D  ='Suvita - SMS'!B22   <- as written in B3  fmt "$"#,##0.00
        values: B=1.71, C=1.23, D=0.39
[4] A="Cohort of children"
    B:D  =B2/B3   <- as written in B4  fmt #,##0
        values: B=259931.0914, C=81300.81301, D=5162887.864
[5] A="Probability of death among unvaccinated"
    B:D  ='Suvita - SMS'!B58   <- as written in B5  fmt 0.00%
        values: B=0.012087556, C=0.012087556, D=0.004386906657
[6] A="RR of vaccination on mortality"
    B:D  ='Suvita - SMS'!B66   <- as written in B6  fmt #,##0.00
        values: B=0.1043113126, C=0.1043113126, D=0.1002008735
[7] A="Increase in vaccination rate, pp"
    B:D  ='Suvita - SMS'!B18   <- as written in B7  fmt #,##0.00
        values: B=0.02268143424, C=0.02268143424, D=0.02268143424
[8] A="Deaths averted, children under 5"
    B:D  =B4*B5*(1-B6)*B7   <- as written in B8  fmt 0.0
        values: B=63.82992464, C=19.96461731, D=462.2396191
[9] A="Units of value per child death averted"
    B:D  ='Suvita - SMS'!B73   <- as written in B9  fmt #,##0
        values: B=116.2526158, C=116.2526158, D=116.2526158
[10] A="Total units of value, child deaths averted"
    B:D  =B9*B8   <- as written in B10  fmt #,##0
        values: B=7420.395705, C=2320.938986, D=53736.56484
[11] A="Cost-effectiveness in multiples of cash transfers, child deaths averted only"
    B:D  =B10/B2/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B11  fmt #,##0.0
        values: B=4.976689372, C=6.918812053, D=7.955736868
[12] A="Percent of value from other benefits"
    B:D  ='Suvita - SMS'!B144+'Suvita - SMS'!B145   <- as written in B12  fmt 0%
        values: B=0.3873216858, C=0.3873216858, D=0.6252373213
[13] A="Total units of value, before adjustments"
    B:D  =B10/(1-B12)   <- as written in B13  fmt #,##0
        values: B=12111.40583, C=3788.185304, D=143388.2505
[14] A="Total spending by governments and Gavi on additional vaccinations"
    B:D  =sum('Suvita - SMS'!B31:B32)   <- as written in B14  fmt "$"#,##0
        values: B=108107.3351, C=33813.63185, D=2147284.671
[15] A="Units of value per dollar"
    B:D  =B13/sum(B2,B14)   <- as written in B15  fmt #,##0.0000
        values: B=0.02191754602, C=0.02830941251, D=0.03446161159
[16] A="Cost-effectiveness before adjustments, multiples of cash transfers"
    B:D  =B15/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B16  fmt #,##0.0
        values: B=6.533708233, C=8.439149229, D=10.27314441
[17] A="Supplemental charity-level adjustments"
    B:D  ='Suvita - SMS'!B166-1   <- as written in B17  fmt 0%
        values: B=-0.07, C=-0.07, D=-0.07
[18] A="Supplemental intervention-level adjustments"
    B:D  ='Suvita - SMS'!B201-1   <- as written in B18  fmt 0%
        values: B=0.393, C=0.393, D=0.573
[19] A="L/F adjustment"
    B:D  ='Suvita - SMS'!B292   <- as written in B19  fmt 0%
        values: B=0.09106639565, C=0.1689694528, D=0.757009241
[20] A="Cost-effectiveness, multiples of cash transfers"
    B:D  =B16*(1+B17)*(1+B18)*(1+B19)   <- as written in B20  fmt 0.0
        values: B=9.23517186, C=12.78014832, D=26.40517863
[21] A="Cost per life saved, after all adjustments"
    B:D  ='Suvita - SMS'!B298   <- as written in B21  fmt "$"#,##0
        values: B=8673.522777, C=7351.250867, D=9303.306118
```
