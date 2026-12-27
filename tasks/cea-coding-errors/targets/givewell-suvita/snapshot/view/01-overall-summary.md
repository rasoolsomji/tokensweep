# Overall summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cost-effectiveness estimates by state and program"
[2] B="Cost-effectiveness (in multiples of cash transfers)" | C="Total spending" [note]
[3] A="Maharashtra SMS reminders"
    B  ='Suvita - SMS'!D291   <- as written in B3  fmt #,##0.0
        values: B=26.40517863
    C  entered values: C=2013526.267  fmt "$"#,##0
[4] A="Bihar SMS reminders"
    B  ='Suvita - SMS'!B291   <- as written in B4  fmt #,##0.0
        values: B=9.23517186
    C  entered values: C=444482.1663  fmt "$"#,##0
[5] A="Immunization ambassadors"
    B  =average('Suvita - Ambassadors '!B290:C290)   <- as written in B5  fmt #,##0.0
        values: B=21.60483606
    C  entered values: C=847070.6421  fmt "$"#,##0
[6] A="Weighted average"
    B  =AVERAGE.WEIGHTED(B3:B5,C3:C5)   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  fmt 0.0
        values: B=22.86578039
[8] A="Bihar SMS reminders (scaled-up estimate)" [note]
    B  ='Suvita - SMS'!C291   <- as written in B8  fmt #,##0.0
        values: B=12.78014832
[11] A="Summary table (SMS reminders in Maharashtra)"
[12] B="Best guess" | C="25th percentile" [note] | D="75th percentile" [note] | E="25th percentile cost-effectiveness" [note] | F="75th percentile cost-effectiveness" [note]
[13] A="Grant size over three years"
    B  =$C$3   <- as written in B13  fmt "$"#,##0
        values: B=2013526.267
[14] A="Child mortality benefits"
[15] A="Suvita's cost per child enrolled"
    B  ='Suvita - SMS'!D22   <- as written in B15  fmt "$"#,##0.00
        values: B=0.39
    C:D  entered values: C=0.24, D=0.54  fmt "$"#,##0.00
    E:F  entered values: E=43, F=19
[16] A="Increase in vaccination rates from program (in percentage points)"
    B  ='Suvita - SMS'!D18   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02268143424
    C  =B16-0.015   <- as written in C16  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.007681434237
    D  =B16+0.015   <- as written in D16  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.03768143424
    E:F  entered values: E=13, F=52
[17] A="Under-5 mortality rate among unvaccinated children"
    B  ='Suvita - SMS'!$D$58   <- as written in B17  fmt 0.0%
        values: B=0.004386906657
[18] A="Reduction in mortality rate from increase in vaccination"
    B  ='Suvita - SMS'!D65   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.8997991265
    C  =B18-0.15   <- as written in C18  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.7497991265
    D  =B18+0.05   <- as written in D18  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.9497991265
    E:F  entered values: E=25, F=27
[19] A="Moral weight for each under-5 death averted"
    B:D  ='Moral weights and discount rate'!$C$11   <- as written in B19  fmt #,##0
        values: B=116.2526158, C=116.2526158, D=116.2526158
[20] A="Initial cost-effectiveness, under-5 deaths averted only, in multiples of cash transfers"
    B  =B13/B15*B16*B17*B18*B19/B13/GiveDirectly!$B$87   <- as written in B20  fmt 0.0
        values: B=7.955736868
[21] A="Initial cost per child death averted"
    B  =B13/(B13/B15*B16*B17*B18)   <- as written in B21  fmt "$"#,##0
        values: B=4356.022686
[22] A="Primary benefit streams (as % of total)"
[23] A="Under-5 deaths averted"
    B  ='Suvita - SMS'!D143   <- as written in B23  fmt 0%
        values: B=0.3747626787
[24] A="Over-5 deaths averted"
    B  ='Suvita - SMS'!D144   <- as written in B24  fmt 0%
        values: B=0.3167273115
[25] A="Development effects"
    B  ='Suvita - SMS'!D145   <- as written in B25  fmt 0%
        values: B=0.3085100098
[26] A="Additional adjustments"
[27] A="Supplemental charity-level adjustments"
    B  ='Suvita - SMS'!D166   <- as written in B27  fmt 0%
        values: B=0.93
[28] A="Supplemental intervention-level adjustments"
    B  ='Suvita - SMS'!D201   <- as written in B28  fmt 0%
        values: B=1.573
[29] A="Leverage and funging"
    B  ='Suvita - SMS'!D288/'Suvita - SMS'!D205   <- as written in B29  fmt 0%
        values: B=0.8502631604
[30] A="Final cost-effectiveness estimate, in multiples of cash transfers"
    B  =B20/B23*product(B27:B29)   <- as written in B30  fmt #,##0
        values: B=26.40517863
```
