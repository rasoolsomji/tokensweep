# SMC CEA w reduced resources

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter" | B="Original" | C="Sensitivity check: Averting death reduces resources for other children" [note] | D="Source" | E="Notes"
[2] A="Costs and reach of seasonal malaria chemoprevention (SMC) [from our CEA of SMC]"
[3] A="Donation" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=1000000, C=1000000  fmt #,##0.00
[4] A="Cost per person under age five reached" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=5.69, C=5.69  fmt #,##0.00
[5] A="Number of people under age five reached" | D="From simple CEA of SMC (2024)"
    B:C  =B3/B4   <- as written in B5  fmt #,##0.00
        values: B=175746.9244, C=175746.9244
[6] A="Under-five mortality benefits of seasonal malaria chemoprevention (SMC) [from our CEA of SMC]"
[7] A="Malaria-attributable mortality rate among people under age five" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=0.0067, C=0.0067  fmt #,##0.0000
[8] A="Proportion of malaria mortality occurring during the SMC season" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=0.7, C=0.7  fmt #,##0.00
[9] A="Effect of SMC on under-five deaths related to malaria" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=0.79, C=0.79  fmt #,##0.00
[10] A="Number of deaths averted among people under age five" | D="From simple CEA of SMC (2024)"
    B:C  =B5*B7*B8*B9   <- as written in B10  fmt #,##0.00
        values: B=651.1599297, C=651.1599297
[11] A="Value of preventing one under-5 death from malaria" | D="From simple CEA of SMC (2024)" | E="Original source: GiveWell moral weights"
    B:C  entered values: B=116.9, C=116.9  fmt #,##0.00
[12] A="Total units of value from hypothetical donation (unadjusted)" | D="Calculation"
    B:C  =(B10)*B11   <- as written in B12  fmt #,##0.00
        values: B=76120.59578, C=76120.59578
[13] A="Percentage of primary benefits form reduced child mortality" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=0.8, C=0.8  fmt #,##0.00
[14] A="Total units of value from hypothetical donation (adjusted for primary benefits)" | D="Calculation"
    B  =B12/B13   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=95150.74473
    C  =C12/0.8   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=95150.74473
[15] A="Adjustment for additional program benefits and downsides" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=1.19, C=1.19  fmt #,##0.00
[16] A="Adjustment for grantee-level factors" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=0.92, C=0.92  fmt #,##0.00
[17] A="Adjustment for leverage" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=0.997, C=0.997  fmt #,##0.000
[18] A="Adjustment for funging" | D="From simple CEA of SMC (2024)"
    B:C  entered values: B=0.57, C=0.57  fmt #,##0.00
[19] A="Total units of value from hypothetical donation (including all adjustments)" | D="Calculation"
    B:C  =B14*B15*B16*B17*B18   <- as written in B19  fmt #,##0.00
        values: B=59199.35767, C=59199.35767
[21] A="Adjustment to account for existing children having less resources due to averted deaths"
[22] B="-" | D="See 'Model' sheet. Multiplied by -1 to account for negative value."
    A,E  =Model!A17   <- as written in A22  (pattern 1 of 2 in this row)
        values: A=Effect of averting an unwanted birth on …, E=
    C  =Model!B17*-1   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=-0.534
[23] B="-" | D="See 'Model' sheet"
    A,E  =Model!A18   <- as written in A23  (pattern 1 of 2 in this row)
        values: A=Effect of years of schooling on income, E=
    C  =Model!B18   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.04824031141
[24] B="-" | D="Calculation"
    A  =Model!A19   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=Effect of averting an unwanted birth on …
    C  =C22*C23   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=-0.02576032629
[25] B="-" | D="See 'Model' sheet"
    A,E  =Model!A20   <- as written in A25  (pattern 1 of 2 in this row)
        values: A=Duration of benefit, E=
    C  =Model!B20   <- as written in C25  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=40
[26] B="-" | D="See 'Model' sheet"
    A,E  =Model!A21   <- as written in A26  (pattern 1 of 2 in this row)
        values: A=Average number of years between interven…, E=
    C  =Model!B21   <- as written in C26  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=13
[27] B="-" | D="See 'Model' sheet"
    A,E  =Model!A22   <- as written in A27  (pattern 1 of 2 in this row)
        values: A=Discount rate, E=
    C  =Model!B22   <- as written in C27  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04
[28] B="-" | D="Calculation"
    A  =Model!A23   <- as written in A28  (pattern 1 of 2 in this row)
        values: A=Benefit on one year's income (discounted…
    C  =(C23*C22)/(1+C27)^C26   <- as written in C28  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=-0.01547098442
[29] B="-" | D="Calculation"
    A  =Model!A24   <- as written in A29  (pattern 1 of 2 in this row)
        values: A=Present value of income per affected chi…
    C  =pv(C27,C25,-C28,,1)   <- as written in C29  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=-0.3184622443
[30] B="-" | D="See 'Model' sheet"
    A,E  =Model!A25   <- as written in A30  (pattern 1 of 2 in this row)
        values: A=Multiplier for resource sharing within h…, E=
    C  =Model!B25   <- as written in C30  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=2
[31] B="-" | D="See 'Model' sheet"
    A,E  =Model!A26   <- as written in A31  (pattern 1 of 2 in this row)
        values: A=Value assigned to increasing ln(consumpt…, E=
    C  =Model!B26   <- as written in C31  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.442695041
[32] B="-" | D="See 'Model' sheet"
    A,E  =Model!A27   <- as written in A32  (pattern 1 of 2 in this row)
        values: A=Total fertility rate in low-income count…, E=
    C  =Model!B27   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=4.550631304
[33] B="-" | D="See 'Model' sheet"
    A  =Model!A28   <- as written in A33  (pattern 1 of 2 in this row)
        values: A=Annual under-20 mortality rate in low-in…
    C  =Model!B28   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=0.9002
[34] B="-" | D="See 'Model' sheet"
    A  =Model!A30   <- as written in A34  (pattern 1 of 2 in this row)
        values: A=Number of children surviving to adulthoo…
    C  =Model!B30   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=3.380955821
[35] B="-" | D="See 'Model' sheet"
    A  =Model!A31   <- as written in A35  (pattern 1 of 2 in this row)
        values: A=Additional benefits for existing childre…
    C  =Model!B31   <- as written in C35  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.25
[36] A="Units of value from more resources for existing children due to fewer unwanted births (hypothetical grant)" | D="Calculation"
    B  entered values: B=0
    C  =B10*C34*C29*C30*C31*(1+C35)   <- as written in C36  fmt #,##0.00
        values: C=-2528.713706
[38] A="Additional adjustment for SMC"
[39] A="Adjustment for grantee-level factors" | D="From simple CEA of SMC (2024)" | E="Included because if grantee factors affect mortalities averted then this changes the effect on resources"
    B:C  entered values: B=0.92, C=0.92  fmt #,##0.00
[40] A="Adjustment for leverage" | D="From simple CEA of SMC (2024)" | E="Included because if leverage affects mortalities averted then this changes the effect on resources"
    B:C  entered values: B=0.997, C=0.997  fmt #,##0.000
[41] A="Adjustment for funging" | D="From simple CEA of SMC (2024)" | E="Included because if funging affects mortalities averted then this changes the effect on resources"
    B:C  entered values: B=0.57, C=0.57  fmt #,##0.00
[42] A="Units of value from less resources for existing children due to fewer unwanted births (adjusted)" | D="Calculation"
    B:C  =B36*B39*B40*B41   <- as written in B42
        values: B=0, C=-1322.079295
[44] A="Calculating the impact of the adjustment"
[45] A="Total units of value from hypothetical donation" | D="Calculation"
    B:C  =sum(B19,B42)   <- as written in B45  fmt #,##0.00
        values: B=59199.35767, C=57877.27837
[46] A="% Reduction in units of value due to less resources for existing children due to averted deaths" | D="Calculation"
    C  =1-C45/B45   <- as written in C46  fmt 0%
        values: C=0.02233266284
[47] A="Value generated per philanthropic dollar spent on SMC" | D="Calculation"
    B:C  =B45/B3   <- as written in B47  fmt #,##0.00
        values: B=0.05919935767, C=0.05787727837
[48] A="Value generated per dollar donated, our benchmark" | D="Our benchmark"
    B:C  entered values: B=0.00333, C=0.00333  fmt #,##0.000
[49] A="Overall cost-effectiveness (multiples of our benchmark)" | D="Calculation"
    B:C  =B47/B48   <- as written in B49  fmt #,##0.00
        values: B=17.77758488, C=17.38056408
```
