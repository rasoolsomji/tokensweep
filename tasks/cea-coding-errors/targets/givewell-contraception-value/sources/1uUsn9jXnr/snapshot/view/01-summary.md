# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This is a simplified version of the CEA. Explicit calculations are in the "CEA" tab."
[2] B="Afghanistan" | C="Central African Republic" | D="Côte d'Ivoire" | E="Guinea-Bissau" | F="Lesotho" | G="Liberia" | H="Nigeria" | I="Pakistan" | J="Sierra Leone" | K="South Sudan"
[3] A="Costs"
[5] A="Total cost (all contributors)"
    B:K  =CEA!B23   <- as written in B5  fmt "$"#,##0
        values: B=2137867.857, C=2137867.857, D=2137867.857, E=2137867.857, F=2137867.857, G=2137867.857, H=2137867.857, I=2137867.857, J=2137867.857, K=2137867.857
[7] A="Main benefits: averting fresh stillbirths and neonatal and maternal mortality"
[9] A="Number of live births"
    B:K  =CEA!B15   <- as written in B9  fmt #,##0
        values: B=97539.14818, C=97450.87383, D=97931.01911, E=97323.6436, F=97325.70005, G=97765.89693, H=98216.77402, I=97271.78261, J=97778.24352, K=97883.68155
[10] A="Number of fresh stillbirths"
    B:K  =CEA!B46*CEA!B14   <- as written in B10  fmt #,##0
        values: B=1205.817392, C=1249.071822, D=1013.800635, E=1311.414635, F=1310.406977, G=1094.710505, H=873.780731, I=1336.826519, J=1088.660674, K=1036.996038
[12] A="Baseline probability of death (no treatment)"
[13] A="Neonatal"
    B:K  =CEA!B29/1000*CEA!B36   <- as written in B13  fmt 0.00%
        values: B=0.02250018773, C=0.02498131109, D=0.02434691309, E=0.02424803648, F=0.03508585914, G=0.02267810095, H=0.02280453897, I=0.0288550023, J=0.02282611776, K=0.02287232439
[14] A="Maternal"
    B:K  =CEA!B59/100000   <- as written in B14  fmt 0.00%
        values: B=0.005532580153, C=0.007083508839, D=0.005492489782, E=0.005546355289, F=0.005214245214, G=0.006106195842, H=0.007350576919, I=0.001247176913, J=0.01048882792, K=0.008446697357
[16] A="Efficacy of treatment (% mortality reduction)"
[17] A="Neonatal"
    B:K  =CEA!B32   <- as written in B17  fmt 0%
        values: B=0.33, C=0.33, D=0.33, E=0.33, F=0.33, G=0.33, H=0.33, I=0.33, J=0.33, K=0.33
[18] A="Fresh stillbirth"
    B:K  =CEA!B45   <- as written in B18  fmt 0%
        values: B=0.35, C=0.35, D=0.35, E=0.35, F=0.35, G=0.35, H=0.35, I=0.35, J=0.35, K=0.35
[19] A="Maternal"
    B:K  =CEA!B62   <- as written in B19  fmt 0%
        values: B=0.32, C=0.32, D=0.32, E=0.32, F=0.32, G=0.32, H=0.32, I=0.32, J=0.32, K=0.32
[21] A="Adjustments (IV/EV)"
[22] A="Neonatal"
    B:K  =CEA!B33*CEA!B34   <- as written in B22  fmt #,##0.00
        values: B=0.616, C=0.616, D=0.616, E=0.616, F=0.616, G=0.616, H=0.616, I=0.616, J=0.616, K=0.616
[23] A="Fresh stillbirth"
    B:K  =CEA!B47*CEA!B48   <- as written in B23  fmt #,##0.00
        values: B=0.5775, C=0.5775, D=0.5775, E=0.5775, F=0.5775, G=0.5775, H=0.5775, I=0.5775, J=0.5775, K=0.5775
[24] A="Maternal"
    B:K  =CEA!B63*CEA!B64   <- as written in B24  fmt #,##0.00
        values: B=0.36, C=0.36, D=0.36, E=0.36, F=0.36, G=0.36, H=0.36, I=0.36, J=0.36, K=0.36
[26] A="Deaths averted"
[27] A="Neonatal"
    B:K  =B9*B13*B17*B22   <- as written in B27  fmt #,##0.0
        values: B=446.1282782, C=494.875117, D=484.6841652, E=479.721948, F=694.1515595, G=450.7012113, H=455.3041555, I=570.5617324, J=453.7001647, K=455.1088169
[28] A="Fresh stillbirth"
    B:K  =B10*B18*B23   <- as written in B28  fmt #,##0.0
        values: B=243.7258404, C=252.4686419, D=204.9144534, E=265.0696831, F=264.8660102, G=221.2683609, H=176.6129303, I=270.2060602, J=220.0455388, K=209.6028243
[29] A="Maternal"
    B:K  =B9*B14*B19*B24   <- as written in B29  fmt #,##0.0
        values: B=62.16689149, C=79.52188334, D=61.96436603, E=62.18398143, F=58.46170357, G=68.77183257, H=83.16863449, I=13.97550201, J=118.1467205, K=95.24664971
[30] A="Total"
    B:K  =SUM(B27:B29)   <- as written in B30  fmt #,##0.0
        values: B=752.0210101, C=826.8656422, D=751.5629846, E=806.9756125, F=1017.479273, G=740.7414048, H=715.0857203, I=854.7432946, J=791.892424, K=759.9582909
[32] A="Value per death averted"
[33] A="Neonatal"
    B:K  =CEA!B40   <- as written in B33  fmt 0.0
        values: B=84, C=84, D=84, E=84, F=84, G=84, H=84, I=84, J=84, K=84
[34] A="Fresh stillbirth"
    B:K  =CEA!B52   <- as written in B34  fmt 0.0
        values: B=84, C=84, D=84, E=84, F=84, G=84, H=84, I=84, J=84, K=84
[35] A="Maternal"
    B:K  =CEA!B68   <- as written in B35  fmt 0.0
        values: B=125, C=125, D=125, E=125, F=125, G=125, H=125, I=125, J=125, K=125
[37] A="Total units of value from deaths averted"
    B:K  =SUMPRODUCT(B27:B29,B33:B35)   <- as written in B37  fmt #,##0.0
        values: B=65718.6074, C=72717.11116, D=65671.82972, E=70335.49469, F=87865.1888, G=65041.92314, H=63477.11452, I=72371.43233, J=71362.97915, K=67741.60907
[39] A="Initial cost-effectiveness"
    B:K  =(B37/B5)/(335/100000)   <- as written in B39  fmt #,##0.00
        values: B=9.176196125, C=10.1533873, D=9.169664623, E=9.820845562, F=12.26849194, G=9.081711659, H=8.863219646, I=10.10512065, J=9.964311763, K=9.458664985
[41] A="Downside adjustment"
    B:K  =CEA!B84   <- as written in B41  fmt 0%
        values: B=0.89, C=0.89, D=0.89, E=0.89, F=0.89, G=0.89, H=0.89, I=0.89, J=0.89, K=0.89
[42] A="Inclusion/exclusion adjustment"
    B:K  =CEA!B94   <- as written in B42  fmt 0%
        values: B=1.25, C=1.25, D=1.25, E=1.25, F=1.25, G=1.25, H=1.25, I=1.25, J=1.25, K=1.25
[43] A="Leveraging/funging adjustment"
    B:K  =CEA!B121+1   <- as written in B43  fmt 0%
        values: B=1.180736842, C=1.17805362, D=1.180756701, E=1.178906793, F=1.173709713, G=1.181026897, H=1.181721325, I=1.178173969, J=1.17853173, K=1.179904257
[45] A="Cost-effectiveness after adjustments"
    B:K  =B39*B41*B42*B43   <- as written in B45  fmt 0.00
        values: B=12.05357353, C=13.30687356, D=12.04519653, E=12.88037097, F=16.01960857, G=11.93239214, H=11.65216443, I=13.244969, J=13.06437405, K=12.41585497
```
