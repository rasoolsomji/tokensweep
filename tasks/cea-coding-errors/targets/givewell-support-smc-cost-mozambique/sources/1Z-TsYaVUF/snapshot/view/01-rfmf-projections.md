# RFMF projections

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="RFMF projections: "&'Available and expected funding'!B5   <- as written in A1
        values: A=RFMF projections: Malaria Consortium's S…
[2] A="Total RFMF"
[4] E="Total"
    B:D  entered values: B=2024, C=2025, D=2026
[5] A="Total funding gap (millions USD)"
    B:D  =SUM(B10:B20)   <- as written in B5  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=22.70933402, C=30.82311294, D=86.85291488
    E  =sum(B5:D5)   <- as written in E5  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: E=140.3853618
[7] A="RFMF by project (millions USD)"
[9] A="Project" | E="Total" | G="Expansion or extension?" [note]
    B:D  entered values: B=2024, C=2025, D=2026
[10] A="Maintain 2023 scale in Burkina Faso" | G="Extension"
    B  ='Spending opportunities'!N3/10^6   <- as written in B10  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=0
    C  ='Spending opportunities'!N11/10^6   <- as written in C10  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=0
    D  ='Spending opportunities'!N19/10^6   <- as written in D10  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=11.50339151
    E  =sum(B10:D10)   <- as written in E10  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=11.50339151
[11] A="Exit funding in Chad" | G="Extension"
    B  ='Spending opportunities'!N4/10^6   <- as written in B11  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=0
    C  ='Spending opportunities'!N12/10^6   <- as written in C11  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=0
    D  ='Spending opportunities'!N20/10^6   <- as written in D11  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=0
    E  =sum(B11:D11)   <- as written in E11  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=0
[12] A="Maintain 2023 scale in Mozambique" [note] | G="Extension"
    B  ='Spending opportunities'!N5/10^6   <- as written in B12  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=14.57421053
    C  ='Spending opportunities'!N13/10^6   <- as written in C12  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=12.74760275
    D  ='Spending opportunities'!N21/10^6   <- as written in D12  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=5.899128883
    E  =sum(B12:D12)   <- as written in E12  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=33.22094216
[13] A="Maintain 2023 scale in Nigeria" | G="Extension"
    B  ='Spending opportunities'!N2/10^6   <- as written in B13  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=0
    C  ='Spending opportunities'!N10/10^6   <- as written in C13  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=0
    D  ='Spending opportunities'!N18/10^6   <- as written in D13  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=41.8686587
    E  =sum(B13:D13)   <- as written in E13  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=41.8686587
[14] A="Maintain 2023 scale in Togo" | G="Extension"
    B  ='Spending opportunities'!N6/10^6   <- as written in B14  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=0
    C  ='Spending opportunities'!N14/10^6   <- as written in C14  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=0
    D  ='Spending opportunities'!N22/10^6   <- as written in D14  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=2.04987807
    E  =sum(B14:D14)   <- as written in E14  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=2.04987807
[15] A="Maintain 2023 scale in Uganda" | G="Extension"
    B  ='Spending opportunities'!N7/10^6   <- as written in B15  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=1.710403962
    C  ='Spending opportunities'!N15/10^6   <- as written in C15  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=1.324772011
    D  ='Spending opportunities'!N23/10^6   <- as written in D15  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=1.43914841
    E  =sum(B15:D15)   <- as written in E15  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=4.474324383
[16] A="Maintain 2023 scale in South Sudan" | G="Extension"
    B  ='Spending opportunities'!N8/10^6   <- as written in B16  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=0
    C  ='Spending opportunities'!N16/10^6   <- as written in C16  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=0.7436103725
    D  ='Spending opportunities'!N24/10^6   <- as written in D16  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=0.5742205313
    E  =sum(B16:D16)   <- as written in E16  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=1.317830904
[17] A="2 LGAs in Bauchi, Nigeria" | G="Extension"
    B  ='Spending opportunities'!N9/10^6   <- as written in B17  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=0
    C  ='Spending opportunities'!N17/10^6   <- as written in C17  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=0
    D  ='Spending opportunities'!N25/10^6   <- as written in D17  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=1.732803036
    E  =sum(B17:D17)   <- as written in E17  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=1.732803036
[18] A="Scale up in Uganda" | G="Expansion"
    B  ='Spending opportunities'!N26/10^6   <- as written in B18  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=1.137684109
    C  ='Spending opportunities'!N27/10^6   <- as written in C18  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=4.698258838
    D  ='Spending opportunities'!N29/10^6   <- as written in D18  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=5.103890846
    E  =sum(B18:D18)   <- as written in E18  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=10.93983379
[19] A="Scale up in South Sudan" | G="Expansion"
    B  entered values: B=0  fmt "$"#,##0.0
    C  ='Spending opportunities'!N28/10^6   <- as written in C19  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: C=4.733406839
    D  ='Spending opportunities'!N30/10^6   <- as written in D19  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: D=7.638180604
    E  =sum(B19:D19)   <- as written in E19  (pattern 3 of 3 in this row)  fmt "$"#,##0.0
        values: E=12.37158744
[20] A="Scale up in two new countries" | G="Expansion"
    B  ='Spending opportunities'!N31/10^6   <- as written in B20  (pattern 1 of 4 in this row)  fmt "$"#,##0.0
        values: B=5.28703542
    C  ='Spending opportunities'!N32/10^6   <- as written in C20  (pattern 2 of 4 in this row)  fmt "$"#,##0.0
        values: C=6.575462132
    D  ='Spending opportunities'!N33/10^6   <- as written in D20  (pattern 3 of 4 in this row)  fmt "$"#,##0.0
        values: D=9.043614293
    E  =sum(B20:D20)   <- as written in E20  (pattern 4 of 4 in this row)  fmt "$"#,##0.0
        values: E=20.90611185
[21] A="Maintain 2023 scale in Borno State, Nigeria" [note] | G="Extension"
    B:C  ='Source Borno State, Nigeria'!B10/10^6   <- as written in B21  (pattern 1 of 3 in this row)  fmt "$"#,##0.0
        values: B=3.236612, C=6.667797
    D  =0   <- as written in D21  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: D=0
    E  =sum(B21:D21)   <- as written in E21  (pattern 3 of 3 in this row)  fmt "$"#,##0.0
        values: E=9.904409
[91] A="Source: 2023-26 projections (2023): E7: This estimate deviates from the estimate in Malaria Consortium's room for more funding analysis due to a sharp decline in the value of the Nigerian Naira in 2023. "the Nigerian naira experienced a sharp decline in value on the foreign exchange market In July 2023. In response, the exchange rate Malaria Consortium uses for accounting and forecasting purposes …"
[92] A="Source: Room for funding (2023): B4: Projected expenditures deviate from estimates in Malaria Consortium's room for more funding analysis beginning in 2024 due to a sharp decline in the value of the Nigerian Naira in 2023. "the Nigerian Naira experienced a sharp decline in value on the foreign exchange market In July 2023. In response, the exchange rate Malaria Consortium uses for accounting and f…"
[93] A="Source: Country budgets (2023): E15: "the Nigerian Naira experienced a sharp decline in value on the foreign exchange market In July 2023. In response, the exchange rate Malaria Consortium uses for accounting and forecasting purposes dropped by around 75%, which has resulted in substantially reduced expenditure in USD terms." "It is difficult to predict the longer-term impact of the exchange rate …"
[94] A="Scratch: D8: https://docs.google.com/spreadsheets/d/1AlYVzcltpCHql50OyIclxolvDa0WLYUqREYx5dtn39A/edit#gid=0&range=B32"
[95] A="Source: 2023 spending: B3: Note, we are not including 2022 spending opportunities here, but rather including them in our "Funding Commitments" tab: https://docs.google.com/spreadsheets/d/1ifLoBUZNRJRH0CoZMrl3pvHwHd5LvPI2GIzi8TJADSQ/edit#gid=1629586256"
[96] A="Source: 2023 spending: C3: 1 = highest priority 4 = lowest priority This is based on our interpretation of Malaria Consortium, Ranking of spending opportunities, 2022 (unpublished)."
[97] A="Source: 2023 spending: E3: This assumes that Malaria Consortium scales up to its full above-country budget in proportion to the size of its implementation scale. This is a rough guess."
[98] A="Source: 2023 spending: F3: This assumes that Malaria Consortium scales up to its full research budget in proportion to the size of its implementation scale. This is a rough guess."
[99] A="Source: 2023 spending: G3: This assumes that Malaria Consortium scales up to its full external relations budget in proportion to the size of its implementation scale. This is a rough guess."
```
