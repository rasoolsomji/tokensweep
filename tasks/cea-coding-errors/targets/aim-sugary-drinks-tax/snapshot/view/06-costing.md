# Costing

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costing"
[2] A="Fixed costs" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall"
    G:P  =Results!G2   <- as written in G2
        values: G=Senegal, H=Cuba, I=Germany, J=Trinidad and Tobago, K=Japan, L=Kuwait, M=Jordan, N=Uruguay, O=Algeria, P=Costa Rica
[3] A="Total Year 1 fixed costs" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G3:P3)   <- as written in F3  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=278611.7157
    G:P  =$F$4+G7   <- as written in G3  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=206160, H=222480, I=468300, J=256020, K=336780, L=332340, M=221280, N=257537.1569, O=238980, P=246240
[4] A="Year 1 fixed costs" | C="Subjective estimation" | E="2023 USD"
    F  entered values: F=145000  fmt [$$]#,##0
[5] A="Total fixed costs at scale" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G5:P5)   <- as written in F5  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=413611.7157
    G:P  =$F$6+G7   <- as written in G5  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=341160, H=357480, I=603300, J=391020, K=471780, L=467340, M=356280, N=392537.1569, O=373980, P=381240
[6] A="Annual fixed costs - at scale" | C="Subjective estimation" | E="2023 USD"
    F  entered values: F=280000  fmt [$$]#,##0
[7] A="Additional fixed costs" | C="Subjective estimation" | E="2023 USD"
    F  =AVERAGE(G7:P7)   <- as written in F7  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=133611.7157
    G:P  =$F$10+G9   <- as written in G7  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=61160, H=77480, I=323300, J=111020, K=191780, L=187340, M=76280, N=112537.1569, O=93980, P=101240
[8] A="Salary for medium-skilled occupation in host country" | C="Data input" | D="https://docs.google.com/spreadsheets/d/1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60/edit?gid=471385026#gid=471385026" | E="2023 USD"
    F  =AVERAGE(G8:P8)   <- as written in F8  (pattern 1 of 11 in this row)  fmt [$$]#,##0
        values: F=16722.34314
    G  =186*12   <- as written in G8  (pattern 2 of 11 in this row)  fmt [$$]#,##0
        values: G=2232
    H  =458*12   <- as written in H8  (pattern 3 of 11 in this row)  fmt [$$]#,##0
        values: H=5496
    I  =4555*12   <- as written in I8  (pattern 4 of 11 in this row)  fmt [$$]#,##0
        values: I=54660
    J  =1017*12   <- as written in J8  (pattern 5 of 11 in this row)  fmt [$$]#,##0
        values: J=12204
    K  =2363*12   <- as written in K8  (pattern 6 of 11 in this row)  fmt [$$]#,##0
        values: K=28356
    L  =2289*12   <- as written in L8  (pattern 7 of 11 in this row)  fmt [$$]#,##0
        values: L=27468
    M  =438*12   <- as written in M8  (pattern 8 of 11 in this row)  fmt [$$]#,##0
        values: M=5256
    N  =(1067.5*12*'Assumptions & Guidance'!B79)   <- as written in N8  (pattern 9 of 11 in this row)  fmt [$$]#,##0
        values: N=12507.43138
    O  =733*12   <- as written in O8  (pattern 10 of 11 in this row)  fmt [$$]#,##0
        values: O=8796
    P  =854*12   <- as written in P8  (pattern 11 of 11 in this row)  fmt [$$]#,##0
        values: P=10248
[9] A="Salary for 5 people [standard policy intervention assumption]" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G9:P9)   <- as written in F9  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=83611.71569
    G:P  =G8*5   <- as written in G9  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=11160, H=27480, I=273300, J=61020, K=141780, L=137340, M=26280, N=62537.15689, O=43980, P=51240
[10] A="Overheads for 5 people" | C="Subjective estimation"
    F  entered values: F=50000  fmt [$$]#,##0
[12] A="Total costs - at scale"
[13] A="Total" | B="Sum above" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G13:P13)   <- as written in F13  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=460245.8963
    G:P  =SUM(G14,G16)   <- as written in G13  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=371939.3014, H=391830.6679, I=691444.3756, J=432710.3512, K=531143.3633, L=525731.7416, M=390368.0674, N=434559.5132, O=411941.4244, P=420790.1573
[14] A="Total fixed costs - at scale" | B="To add delay -> * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G14:P14)   <- as written in F14  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=460245.8963
    G:P  =(G5+G15)*(1-'Assumptions & Guidance'!$B$13)^'Tractability & Counterfactuals'!$F$7   <- as written in G14  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=371939.3014, H=391830.6679, I=691444.3756, J=432710.3512, K=531143.3633, L=525731.7416, M=390368.0674, N=434559.5132, O=411941.4244, P=420790.1573
[15] A="Annualized initial fixed costs" | B="Year 1 - no delay" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G15:P15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=101313.3512
    G:P  =G3/'Tractability & Counterfactuals'!$F$7   <- as written in G15  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=74967.27273, H=80901.81818, I=170290.9091, J=93098.18182, K=122465.4545, L=120850.9091, M=80465.45455, N=93649.87523, O=86901.81818, P=89541.81818
[16] A="Total variable cost" | B="= variable cost * reach (from reach) * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G16:P16)   <- as written in F16  fmt [$$]#,##0
        values: F=0
    G:P  entered values: G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt [$$]#,##0
```
