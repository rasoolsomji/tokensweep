# CEA_simple

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Nigeria"
[2] D="SMS Reminders Program"
[3] A="Simple CEA"
[4] D="Best guess" | E="25th percentile" [note] | F="75th percentile" [note] | G="25th percentile cost-effectiveness" | H="75th percentile cost-effectiveness"
[5] B="Grant"
[6] C="Grant size"
    D:H  entered values: D=100000, E=100000, F=100000, G=100000, H=100000  fmt "$"#,##0
[8] B="Under-five mortality benefits"
[9] C="Cost per caregiver/child reached"
    D  ='CEA - Main'!B6   <- as written in D9  fmt "$"#,##0.00
        values: D=2.92
    E:F  entered values: E=1.5, F=3.5  fmt "$"#,##0.00
    G:H  entered values: G=23, H=10  fmt #,##0
[10] C="Number of children reached"
    D  =D6/D9   <- as written in D10  fmt #,##0
        values: D=34246.57534
[11] C="Proportion of reached children who would be vaccinated in the absence of the program"
    D  ='CEA - Main'!B14   <- as written in D11  fmt 0%
        values: D=0.6465920114
    E:F  entered values: E=0.54, F=0.76  fmt 0%
    G:H  entered values: G=15, H=8  fmt #,##0
[12] C="Estimated reduction in the number unvaccinated infants as a result of an SMS reminders program (%)"
    D  ='CEA - Main'!B16   <- as written in D12  fmt 0%
        values: D=0.1517272449
    E:F  entered values: E=0.05, F=0.25  fmt 0%
    G  entered values: G=4  fmt #,##0
    H  entered values: H=19
[13] C="Number of additional children vaccinated as a result of the program"
    D  =D10*(1-D11)*(D12)   <- as written in D13  fmt #,##0
        values: D=1836.356865
[14] C="Probability that an unvaccinated child will die of vaccine-preventable causes before age 5"
    D  ='CEA - Main'!B56   <- as written in D14  fmt 0.0%
        values: D=0.02728708573
    E:F  entered values: E=0.014, F=0.04  fmt 0.0%
    G:H  entered values: G=6, H=17  fmt #,##0
[15] C="Proportion of under-5 vaccine-preventable disease mortality averted by full vaccination"
    D  ='CEA - Main'!B49   <- as written in D15  fmt 0%
        values: D=0.5203494347
    E:F  entered values: E=0.38, F=0.68  fmt 0%
    G:H  entered values: G=8, H=17  fmt #,##0
[16] C="Number of deaths averted before age five"
    D  =D13*D14*D15   <- as written in D16  fmt #,##0
        values: D=26.0740999
[18] B="Initial cost-effectiveness estimate"
[19] C="Cost per under-five death averted (prior to final adjustments)"
    D  =D6/D16   <- as written in D19  fmt "$"#,##0
        values: D=3835.223474
[20] C="Moral weight of averting the death of a person under age five"
    D  ='CEA - Main'!B60   <- as written in D20
        values: D=116
[21] C="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program"
    D  =((D16*D20)/D6)/'CEA - Main'!B136   <- as written in D21  fmt #,##0.0
        values: D=9.016531788
[23] B="Adjustments for other benefits (as % U5 benefits)"
[24] C="Adjustment to account for mortalities averted after age 5"
    D  =SUM('CEA - Main'!B126:B128)/'CEA - Main'!B125   <- as written in D24  fmt 0%
        values: D=0.1525276692
[25] C="Adjustment to account for developmental benefits (long-term income increases)"
    D  ='CEA - Main'!B129/'CEA - Main'!B125   <- as written in D25  fmt 0%
        values: D=0.3329792481
[27] B="Percentage of program impact coming from different benefits (as % of modeled benefits)"
[28] C="Mortalities averted before age five"
    D  ='CEA - Main'!B125/'CEA - Main'!B133   <- as written in D28  fmt 0%
        values: D=0.6731708808
[29] C="Mortalities averted after age five"
    D  =SUM('CEA - Main'!B126:B128)/'CEA - Main'!B133   <- as written in D29  fmt 0%
        values: D=0.1026771855
[30] C="Developmental benefits (long-term income increases)"
    D  ='CEA - Main'!B129/'CEA - Main'!B133   <- as written in D30  fmt 0%
        values: D=0.2241519337
[32] B="Additional adjustments"
[33] C="Adjustment for additional program benefits and downsides"
    D  ='CEA - Main'!B186   <- as written in D33  fmt 0%
        values: D=0.198
[34] C="Adjustment for grantee-level factors"
    D  ='CEA - Main'!B162   <- as written in D34  fmt 0%
        values: D=-0.07
[35] C="Adjustment for funging"
    D  ='CEA - Main'!B255/'CEA - Main'!B254   <- as written in D35  fmt 0%
        values: D=-0.08981201219
[36] C="Adjustment for leverage"
    D  ='CEA - Main'!B256/'CEA - Main'!B254   <- as written in D36  fmt 0%
        values: D=-0.1239152043
[38] B="Final cost-effectiveness estimate"
[39] C="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program"
    D  =D21/D28*(1+D33)*(1+D34)*(1+SUM(D35,D36))   <- as written in D39  fmt #,##0.0
        values: D=11.73348996
[40] C="Final cost per life saved"
    D  ='CEA - Main'!B271   <- as written in D40  fmt "$"#,##0
        values: D=4689.330581
```
