# Base

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Unbiased conversative guess Anu" | C="Unbiased best guess Anu" | D="Unbiased conservative guess Johannes" | E="Unbiased best guess Johannes" | F="Dif as % of factor" | G="Dif as % of total dynamics" | H="Direction regarding timing" | I="Binary" | J="Comparison to investment to give later" | L="Comparison to giving later (with low return)"
[2] J="Conservative estimate" | K="Best guess estimate" | L="Conservative estimate" | M="Best guess estimate"
[3] A="Investment/behavioral variables"
[4] A="Yearly financial returns on investment" | H="Give later"
    I  entered values: I=1  fmt #,##0.00
    J:M  entered values: J=0.07, K=0.05, L=0, M=-0.02  fmt 0%
[5] A="Yearly loss rate" | H="Give earlier"
    I  entered values: I=-1  fmt #,##0.00
    J:M  entered values: J=0.001, K=0.002, L=0.001, M=0.002  fmt 0.0%
[6] A="Yearly value drift rate" | H="Give earlier"
    I  entered values: I=-1  fmt #,##0.00
    J:K  entered values: J=0.003, K=0.006  fmt 0.0%
    L:M  entered values: L=0.01, M=0.02  fmt 0%
[7] A="Sub-total"
    J:K  =SUMPRODUCT($I4:$I6,J4:J6)   <- as written in J7  fmt 0.00%
        values: J=0.066, K=0.042
[9] A="Cause area variables"
[10] A="Yearly rate of decreased cost-effectiveness due to carbon lock-in" | H="Give earlier"
    B:D  entered values: B=0.02, C=0.08, D=0.03  fmt 0%
    E  entered values: E=0.07  fmt 0.0%
    I  entered values: I=-1  fmt #,##0.00
    J:K  =(B10+D10)/2   <- as written in J10  (pattern 1 of 2 in this row)  fmt 0%
        values: J=0.025, K=0.075
    L:M  =J10   <- as written in L10  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.025, M=0.075
    F:G  EMPTY (no value, no formula)
[11] A="Yearly rate of decreased cost-effectiveness due to path-shaping and policy stickiness" | H="Give earlier"
    B:E  entered values: B=0.01, C=0.03, D=0, E=0.04  fmt 0%
    I  entered values: I=-1  fmt #,##0.00
    J:K  =(B11+D11)/2   <- as written in J11  (pattern 1 of 2 in this row)  fmt 0%
        values: J=0.005, K=0.035
    L:M  =J11   <- as written in L11  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.005, M=0.035
    F:G  EMPTY (no value, no formula)
[12] A="Yearly rate of increase in climate-related resources and attention (to be leveraged)" | H="Give later"
    B:E  entered values: B=0.05, C=0.02, D=0.12, E=0.08  fmt 0%
    I  entered values: I=1  fmt #,##0.00
    J:K  =(B12+D12)/2   <- as written in J12  (pattern 1 of 2 in this row)  fmt 0%
        values: J=0.085, K=0.05
    L:M  =J12   <- as written in L12  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.085, M=0.05
    F:G  EMPTY (no value, no formula)
[13] A="Yearly rate of decrease in cost-effectiveness over time due to improved societal resource allocation" | H="Give earlier"
    B:E  entered values: B=0.01, C=0.03, D=0.01, E=0.03  fmt 0%
    I  entered values: I=-1  fmt #,##0.00
    J:K  =(B13+D13)/2   <- as written in J13  (pattern 1 of 2 in this row)  fmt 0%
        values: J=0.01, K=0.03
    L:M  =J13   <- as written in L13  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.01, M=0.03
    F:G  EMPTY (no value, no formula)
[14] A="Yearly rate of increased cost-effectiveness due to exogenous learning about optimal philanthropy" | H="Give later"
    B:E  entered values: B=0.03, C=0, D=0.07, E=0.035  fmt 0%
    I  entered values: I=1  fmt #,##0.00
    J:K  =(B14+D14)/2   <- as written in J14  (pattern 1 of 2 in this row)  fmt 0%
        values: J=0.05, K=0.0175
    L:M  =J14   <- as written in L14  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.05, M=0.0175
    F:G  EMPTY (no value, no formula)
[15] A="Sub-total"
    J:M  =SUMPRODUCT($I10:$I14,J10:J14)   <- as written in J15  fmt 0.0%
        values: J=0.095, K=-0.0725, L=0.095, M=-0.0725
[17] A="Expected yearly impact trajectory"
    J:M  =J15+J7   <- as written in J17  fmt 0.0%
        values: J=0.161, K=-0.0305, L=0.095, M=-0.0725
[19]
    D  =M10*I10   <- as written in D19  (pattern 1 of 7 in this row)  fmt 0.0%
        values: D=-0.075
    E  =M11*I11   <- as written in E19  (pattern 2 of 7 in this row)  fmt 0.0%
        values: E=-0.035
    F  =M12*I12   <- as written in F19  (pattern 3 of 7 in this row)  fmt 0.0%
        values: F=0.05
    G  =M13*I13   <- as written in G19  (pattern 4 of 7 in this row)  fmt 0.0%
        values: G=-0.03
    H  =M14*I14   <- as written in H19  (pattern 5 of 7 in this row)  fmt 0.0%
        values: H=0.0175
    I  =J19   <- as written in I19  (pattern 6 of 7 in this row)  fmt 0.0%
        values: I=-0.07495151266
    J  =(1+D19)*(1+E19)*(1+F19)*(1+G19)*(1+H19)-1   <- as written in J19  (pattern 7 of 7 in this row)  fmt 0.0%
        values: J=-0.07495151266
[20] C="Year" | D="Decreased effectiveness due to carbon lock-in" | E="Decreased effectiveness due to policy stickiness" | F="Increased effectiveness due to more resources to affect" | G="Decreased effectiveness due to better societal response" | H="Increased effectiveness due to learning about optimal philanthropy" | I="Overall trajectory"
[21] C="2020"
    D:I  entered values: D=1, E=1, F=1, G=1, H=1, I=1  fmt 0.0%
[22]
    C  entered values: C=2021
    D:I  =D21*(100%+D$19)   <- as written in D22  fmt 0.0%
        values: D=0.925, E=0.965, F=1.05, G=0.97, H=1.0175, I=0.9250484873
[23] C="2022"
    D:I  =D22*(100%+D$19)   <- as written in D23  fmt 0.0%
        values: D=0.855625, E=0.931225, F=1.1025, G=0.9409, H=1.03530625, I=0.8557147039
[24] C="2023"
    D:I  =D23*(100%+D$19)   <- as written in D24  fmt 0.0%
        values: D=0.791453125, E=0.898632125, F=1.157625, G=0.912673, H=1.053424109, I=0.7915775925
[25]
    C  entered values: C=2024
    D:I  =D24*(100%+D$19)   <- as written in D25  fmt 0.0%
        values: D=0.7320941406, E=0.8671800006, F=1.21550625, G=0.88529281, H=1.071859031, I=0.7322476545
[26] C="2025"
    D:I  =D25*(100%+D$19)   <- as written in D26  fmt 0.0%
        values: D=0.6771870801, E=0.8368287006, F=1.276281563, G=0.8587340257, H=1.090616564, I=0.6773645852
[27] C="2026"
    D:I  =D26*(100%+D$19)   <- as written in D27  fmt 0.0%
        values: D=0.6263980491, E=0.8075396961, F=1.340095641, G=0.8329720049, H=1.109702354, I=0.6265950849
[28]
    C  entered values: C=2027
    D:I  =D27*(100%+D$19)   <- as written in D28  fmt 0.0%
        values: D=0.5794181954, E=0.7792758067, F=1.407100423, G=0.8079828448, H=1.129122145, I=0.5796308355
[29] C="2028"
    D:I  =D28*(100%+D$19)   <- as written in D29  fmt 0.0%
        values: D=0.5359618307, E=0.7520011535, F=1.477455444, G=0.7837433594, H=1.148881783, I=0.5361866276
[30] C="2029"
    D:I  =D29*(100%+D$19)   <- as written in D30  fmt 0.0%
        values: D=0.4957646934, E=0.7256811131, F=1.551328216, G=0.7602310587, H=1.168987214, I=0.4959986288
[31] C="2030"
    D:I  =D30*(100%+D$19)   <- as written in D31  fmt 0.0%
        values: D=0.4585823414, E=0.7002822742, F=1.628894627, G=0.7374241269, H=1.18944449, I=0.4588227813
[76]
    E  =L10*I10   <- as written in E76  (pattern 1 of 7 in this row)  fmt 0.0%
        values: E=-0.025
    F  =L11*I11   <- as written in F76  (pattern 2 of 7 in this row)  fmt 0.0%
        values: F=-0.005
    G  =L12*I12   <- as written in G76  (pattern 3 of 7 in this row)  fmt 0.0%
        values: G=0.085
    H  =L13*I13   <- as written in H76  (pattern 4 of 7 in this row)  fmt 0.0%
        values: H=-0.01
    I  =L14*I14   <- as written in I76  (pattern 5 of 7 in this row)  fmt 0.0%
        values: I=0.05
    J  =K76   <- as written in J76  (pattern 6 of 7 in this row)  fmt 0.0%
        values: J=0.09416275719
    K  =(1+E76)*(1+F76)*(1+G76)*(1+H76)*(1+I76)-1   <- as written in K76  (pattern 7 of 7 in this row)  fmt 0.0%
        values: K=0.09416275719
[77] D="Year" | E="Decreased effectiveness due to carbon lock-in" | F="Decreased effectiveness due to policy stickiness" | G="Increased effectiveness due to more resources to affect" | H="Decreased effectiveness due to better societal response" | I="Increased effectiveness due to learning about optimal philanthropy" | J="Overall trajectory"
[78] D="2020"
    E:J  entered values: E=1, F=1, G=1, H=1, I=1, J=1  fmt 0.0%
[79]
    D  entered values: D=2021
    E:J  =E78*(100%+E$76)   <- as written in E79  fmt 0.0%
        values: E=0.975, F=0.995, G=1.085, H=0.99, I=1.05, J=1.094162757
[80] D="2022"
    E:J  =E79*(100%+E$76)   <- as written in E80  fmt 0.0%
        values: E=0.950625, F=0.990025, G=1.177225, H=0.9801, I=1.1025, J=1.197192139
[81] D="2023"
    E:J  =E80*(100%+E$76)   <- as written in E81  fmt 0.0%
        values: E=0.926859375, F=0.985074875, G=1.277289125, H=0.970299, I=1.157625, J=1.309923052
[82]
    D  entered values: D=2024
    E:J  =E81*(100%+E$76)   <- as written in E82  fmt 0.0%
        values: E=0.9036878906, F=0.9801495006, G=1.385858701, H=0.96059601, I=1.21550625, J=1.433269018
[83] D="2025"
    E:J  =E82*(100%+E$76)   <- as written in E83  fmt 0.0%
        values: E=0.8810956934, F=0.9752487531, G=1.50365669, H=0.9509900499, I=1.276281563, J=1.568229581
[84] D="2026"
    E:J  =E83*(100%+E$76)   <- as written in E84  fmt 0.0%
        values: E=0.859068301, F=0.9703725094, G=1.631467509, H=0.9414801494, I=1.340095641, J=1.715898402
[85]
    D  entered values: D=2027
    E:J  =E84*(100%+E$76)   <- as written in E85  fmt 0.0%
        values: E=0.8375915935, F=0.9655206468, G=1.770142247, H=0.9320653479, I=1.407100423, J=1.877472127
[86] D="2028"
    E:J  =E85*(100%+E$76)   <- as written in E86  fmt 0.0%
        values: E=0.8166518037, F=0.9606930436, G=1.920604338, H=0.9227446944, I=1.477455444, J=2.054260079
[87] D="2029"
    E:J  =E86*(100%+E$76)   <- as written in E87  fmt 0.0%
        values: E=0.7962355086, F=0.9558895784, G=2.083855707, H=0.9135172475, I=1.551328216, J=2.247694872
[88] D="2030"
    E:J  =E87*(100%+E$76)   <- as written in E88  fmt 0.0%
        values: E=0.7763296209, F=0.9511101305, G=2.260983442, H=0.904382075, I=1.628894627, J=2.459344018
```
