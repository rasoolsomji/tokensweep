# Development

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? Sense check of how development effects might contribute to CE given different treatment effects"
[2] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda" | G="Notes"
[3] A="Size of transfer"
[4] A="Arbitrary donation (nominal USD)"
    B:F  ='New CEA'!$B$4   <- as written in B4  fmt "$"#,##0
        values: B=1000000, C=1000000, D=1000000, E=1000000, F=1000000
[5] A="Number of households receiving transfer"
    B:F  ='New CEA'!B$7   <- as written in B5  fmt #,##0
        values: B=971.0982659, C=840, D=750, E=772.7272727, F=743.4554974
[6] A="Average household size"
    B:F  ='New CEA'!B10   <- as written in B6  fmt #,##0.0
        values: B=4.2, C=4.5, D=4.4, E=4.3, F=4.8
[7] A="Number of people directly targeted"
    B:F  =B6*B5   <- as written in B7  fmt #,##0
        values: B=4078.612717, C=3780, D=3300, E=3322.727273, F=3568.586387
[8] A="u15 share of people targeted"
    B:F  =SUM(Equivalence!B20:B22)/Equivalence!B41   <- as written in B8  fmt 0%
        values: B=0.3781143946, C=0.4259267663, D=0.4329106306, E=0.3806647107, F=0.447813921
[9] A="Number of u15 children targeted"
    B:F  =B8*B7   <- as written in B9  fmt #,##0
        values: B=1542.182178, C=1610.003177, D=1428.605081, E=1264.845016, F=1598.062663
[10] A="Baseline annual consumption per capita (PPP 2017)"
    B:F  ='New CEA'!B14   <- as written in B10  fmt "$"#,##0
        values: B=651.9660358, C=469.9848552, D=449.7814891, E=532.6413912, F=625.5532756
[11] A="Effect of exposure to GD program in childhood on adult earnings"
    B:F  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02  fmt 0%
[12] A="Annual increase in ln consumption in adulthood"
    B:F  =ln(B10*(1+B11))-ln(B10)   <- as written in B12  fmt 0.00
        values: B=0.0198026273, C=0.0198026273, D=0.0198026273, E=0.0198026273, F=0.0198026273
[13] A="Years until benefits start to materialize"
    B:F  entered values: B=10, C=10, D=10, E=10, F=10
[14] A="Discount rate"
    B:F  entered values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04  fmt 0%
[15] A="Benefit on one year's income, discounted"
    B:F  =B12/(1+B14)^B13   <- as written in B15  fmt 0.00
        values: B=0.01337794545, C=0.01337794545, D=0.01337794545, E=0.01337794545, F=0.01337794545
[16] A="Years of working life"
    B:F  entered values: B=40, C=40, D=40, E=40, F=40
[17] A="Present value of increase in adult ln consumption"
    B:F  =pv(B14,B16,-B15)   <- as written in B17  fmt #,##0.0
        values: B=0.2647866493, C=0.2647866493, D=0.2647866493, E=0.2647866493, F=0.2647866493
[18] A="Multiplier for resource sharing within household"
    B:F  entered values: B=2, C=2, D=2, E=2, F=2
[19] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:F  entered values: B=1.44, C=1.44, D=1.44, E=1.44, F=1.44
[20] A="Units of value from development benefits"
    B:F  =B17*B18*B19*B9   <- as written in B20  fmt 0
        values: B=1176.045845, C=1227.765158, D=1089.433591, E=964.5525321, F=1218.659495
[21] A="Units of value per $"
    B:F  =B20/B4   <- as written in B21  fmt #,##0.0
        values: B=0.001176045845, C=0.001227765158, D=0.001089433591, E=0.0009645525321, F=0.001218659495
[22] A="Cost-effectiveness (x cash)"
    B:F  =B21/0.003355   <- as written in B22  fmt 0.0
        values: B=0.3505352741, C=0.3659508668, D=0.3247194013, E=0.2874970289, F=0.3632368091
```
