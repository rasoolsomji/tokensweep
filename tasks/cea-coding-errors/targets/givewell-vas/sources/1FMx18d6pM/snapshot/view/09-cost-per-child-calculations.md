# Cost per child calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="State (Nigeria)" | B="Target population" [note] | C="Total costs for 2024"
[2] C="Assuming VAS is donated" | D="Assuming VAS is not donated"
[3] A="Bauchi"
    B  entered values: B=1995826  fmt #,##0
    C  =B3*($B$32-$B$33)   <- as written in C3  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=556835.454
    D  =B3*$B$32   <- as written in D3  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=598747.8
[4] A="Sokoto"
    B  entered values: B=1305008  fmt #,##0
    C  =B4*($B$32-$B$33)   <- as written in C4  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=364097.232
    D  =B4*$B$32   <- as written in D4  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=391502.4
[5] A="Kebbi"
    B  entered values: B=1311692  fmt #,##0
    C  =B5*($B$32-$B$33)   <- as written in C5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=365962.068
    D  =B5*$B$32   <- as written in D5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=393507.6
[6] A="Kaduna"
    B  entered values: B=1928273  fmt #,##0
    C  =B6*($B$32-$B$33)   <- as written in C6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=537988.167
    D  =B6*$B$32   <- as written in D6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=578481.9
[7] A="Niger"
    B  entered values: B=1400970  fmt #,##0
    C  =B7*($B$32-$B$33)   <- as written in C7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=390870.63
    D  =B7*$B$32   <- as written in D7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=420291
[8] A="Kano"
    B  entered values: B=3112621  fmt #,##0
    C  =B8*($B$32-$B$33)   <- as written in C8  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=868421.259
    D  =B8*$B$32   <- as written in D8  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=933786.3
[9] A="Jigawa"
    B  entered values: B=1420673  fmt #,##0
    C  =B9*($B$32-$B$33)   <- as written in C9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=396367.767
    D  =B9*$B$32   <- as written in D9  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=426201.9
[10] A="FCT"
    B  entered values: B=926228  fmt #,##0
    C  =B10*($B$32-$B$33)   <- as written in C10  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=258417.612
    D  =B10*$B$32   <- as written in D10  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=277868.4
[11] A="Kogi"
    B  entered values: B=1126051  fmt #,##0
    C  =B11*($B$32-$B$33)   <- as written in C11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=314168.229
    D  =B11*$B$32   <- as written in D11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=337815.3
[12] A="Oyo"
    B  entered values: B=294065  fmt #,##0
    C  =B12*($B$32-$B$33)   <- as written in C12  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=82044.135
    D  =B12*$B$32   <- as written in D12  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=88219.5
[13] A="Plateau"
    B  entered values: B=954178  fmt #,##0
    C  =B13*($B$32-$B$33)   <- as written in C13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=266215.662
    D  =B13*$B$32   <- as written in D13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=286253.4
[15] A="Other key parameters" | B="Value" | C="Notes / sources"
[16] A="Coverage"
[17] A="VAS coverage in Malaria Consortium's pilot in Sokoto, 2019" | C="Co-implementing vitamin A supplementation with seasonal malaria chemoprevention in Sokoto State, Nigeria: a feasibility and acceptability study" [note]
    B  entered values: B=0.59  fmt 0%
[18] A="VAS coverage in Malaria Consortium's pilot in Bauchi in 2021" | C="Integrating seasonal malaria chemoprevention and vitamin A supplementation: Lessons learnt from Nigeria" [note]
    B  entered values: B=0.823  fmt 0%
[19] A="Overall SMC coverage in Nigeria in Malaria Consortium-supported programs, 2018-2021" | C="GiveWell's analysis of Malaria Consortium's coverage surveys" [note]
    B  entered values: B=0.78  fmt 0%
[21] A="Weight assigned to Sokoto pilot (subjective)" | C="Reasoning in cell note" [note]
    B  entered values: B=0.3  fmt 0%
[22] A="Weight assigned to Bauchi pilot (subjective)" | C="Reasoning in cell note" [note]
    B  entered values: B=0.5  fmt 0%
[23] A="Weight assigned to SMC coverage surveys (subjective)" | C="Reasoning in cell note" [note]
    B  entered values: B=0.2  fmt 0%
[25] A="Adjustment for self-report bias" | C="Reasoning in cell note" [note]
    B  entered values: B=-0.1  fmt 0%
[26] A="Misappropriation without monitoring results" | C="Reasoning in cell note" [note]
    B  entered values: B=0  fmt 0%
[27] A="False monitoring results"
    B  entered values: B=0  fmt 0%
[29] A="VAS coverage rate, based on Malaria Consortium pilots" | C="Calculation"
    B  =average.weighted(B17:B19,B21:B23)*(1+B25)*(1+B26)*(1+B27)   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  fmt 0%
        values: B=0.67005
[31] A="Costs"
[32] A="Total cost per child targeted (Malaria Consortium estimate)" | C="Email from Malaria Consortium, 17 August 2023, unpublished"
    B  entered values: B=0.3  fmt "$"#,##0.00
[33] A="Cost per capsule" | C="Response from Malaria Consortium to GiveWell question, September 18 2023, unpublished"
    B  entered values: B=0.021  fmt "$"#,##0.00
[34] A="Total cost per child targeted (assuming VAS is donated)" | C="Calculation"
    B  =sum(B32-B33)   <- as written in B34  fmt "$"#,##0.00
        values: B=0.279
[35] A="Malaria Consortium's cost per child treated (assuming VAS is donated)" | C="Calculation"
    B  =sum(B34/B29)   <- as written in B35  fmt "$"#,##0.00
        values: B=0.4163868368
[36] A="Malaria Consortium's cost per child treated (assuming VAS is not donated)" | C="Calculation"
    B  =sum(B32/B29)   <- as written in B36  fmt "$"#,##0.00
        values: B=0.4477277815
[37] A="% in-kind government costs" | C="Standard assumption for SMC" [note]
    B  entered values: B=0.1  fmt 0%
[38] A="Total cost per child treated" | C="Calculation"
    B  =sum(B32/B29)/(1-B37)   <- as written in B38  fmt "$"#,##0.00
        values: B=0.4974753128
[40] A="Percent of costs covered (donated VAS)"
[41] A="Malaria Consortium"
    B  =sum(B35/B38)   <- as written in B41  fmt 0%
        values: B=0.837
[42] A="VAS donor (e.g., Vitamin Angels)"
    B  =sum(B33/B29/B38)   <- as written in B42  fmt 0%
        values: B=0.063
[43] A="Nigeria government"
    B  =B37   <- as written in B43  fmt 0%
        values: B=0.1
[44] A="Percent of costs covered (VAS not donated)"
[45] A="Malaria Consortium"
    B  =sum(B36/B38)   <- as written in B45  fmt 0%
        values: B=0.9
[46] A="VAS donor (e.g., Vitamin Angels)"
    B  entered values: B=0  fmt 0%
[47] A="Nigeria government"
    B  =B37   <- as written in B47  fmt 0%
        values: B=0.1
[49] A="Total grant costs" [note] | C="Calculation; assumes VAS will not be donated"
    B  =sum(D3, D7, D7)   <- as written in B49  fmt "$"#,##0
        values: B=1439329.8
[50] A="Total grant costs (2024 only)" [note] | C="Calculation; assumes VAS will not be donated"
    B  =sum(D3, D7)   <- as written in B50  fmt "$"#,##0
        values: B=1019038.8
```
