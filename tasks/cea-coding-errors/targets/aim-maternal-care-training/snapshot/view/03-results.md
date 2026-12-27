# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results"
[2] A="Estimate" | B="Description" | C="Source" | D="Unit" | E="Average / Overall"
    F:O  =Reach!F2   <- as written in F2
        values: F=Ghana, G=Nigeria, H=Pakistan, I=Ethiopia, J=India, K=Chad, L=Guinea-Bissau, M=Sierra Leone, N=Angola, O=Côte d'Ivoire
[4] A="Results - at scale, adjusted for probability of success"
[5] A="Estimate 1: Excluding costs for provision of non-training commodities (Oxytocin, TXA, misoprostol, magnesium sulfate)"
[6] D="USD 2023/DALY"
    A  ="Cost-effectiveness at scale - adjusted"   <- as written in A6  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - adjusted
    F:O  =F17*1/('Tractability & Counterfactuals'!$E$4)   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0
        values: F=33.29315659, G=28.47675261, H=15.62602382, I=35.95815399, J=76.42146616, K=98.72624156, L=156.4408954, M=50.34784211, N=36.4096314, O=53.92051741
    B:C,E  EMPTY (no value, no formula)
[7] D="USD 2023/DALY"
    A  ="Cost-effectiveness at scale - adjusted"   <- as written in A7  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - adjusted
    F:O  =1000*(1/F6)   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0
        values: F=30.03620271, G=35.11636364, H=63.9958067, I=27.81010394, J=13.08532864, K=10.12901924, L=6.392190467, M=19.86182442, N=27.4652602, O=18.5458161
    B:C,E  EMPTY (no value, no formula)
[9] A="Estimate 2: Including costs for provision of non-training commodities (Oxytocin, TXA, misoprostol, magnesium sulfate)"
[10] D="USD 2023/DALY"
    A  ="Cost-effectiveness at scale - adjusted"   <- as written in A10  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - adjusted
    F:O  =F23*1/('Tractability & Counterfactuals'!$E$4)   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0
        values: F=44.72896123, G=37.15880845, H=24.55277378, I=44.70927526, J=99.13265299, K=105.7725285, L=163.8398877, M=59.3385635, N=46.88845198, O=62.83580621
    B:C,E  EMPTY (no value, no formula)
[11] D="USD 2023/DALY"
    A  ="Cost-effectiveness at scale - adjusted"   <- as written in A11  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - adjusted
    F:O  =1000*(1/F10)   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0
        values: F=22.35687958, G=26.91151955, H=40.72859583, I=22.36672355, J=10.08749357, K=9.454250685, L=6.10351981, M=16.85244706, N=21.32721294, O=15.91449303
    B:C,E  EMPTY (no value, no formula)
[13] A="Results - at scale, unadjusted for tractability or counterfactuals"
[14] A="Estimate 1: Excluding costs for provision of non-training commodities (Oxytocin, TXA, misoprostol, magnesium sulfate)"
[15] A="Total Cost at scale - unadjusted" | D="USD 2023"
    F:O  =Costing!F5   <- as written in F15  fmt [>999999]0.0,,"M";[>999]0.0,"K";0.0
        values: F=1312152.324, G=4531730.503, H=3659599.655, I=4431895.097, J=19556261.23, K=1988573.406, L=535382.1618, M=772315.1338, N=1909847.258, O=3250772.39
[16] A="Benefits at scale - unadjusted" | D="DALYs"
    F:O  =Effects!F4   <- as written in F16  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=39412.07318, G=159137.8963, H=234199.0321, I=123251.4633, J=255900.1052, K=20142.29829, L=3422.264751, M=15339.58759, N=52454.45187, O=60288.22694
[17] D="USD 2023/DALY"
    A  ="Cost-effectiveness at scale - unadjusted"   <- as written in A17  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - unadjusted
    F:O  =F15/F16   <- as written in F17  (pattern 2 of 2 in this row)  fmt 0
        values: F=33.29315659, G=28.47675261, H=15.62602382, I=35.95815399, J=76.42146616, K=98.72624156, L=156.4408954, M=50.34784211, N=36.4096314, O=53.92051741
    B:C,E  EMPTY (no value, no formula)
[18] D="USD 2023/DALY"
    A  ="Cost-effectiveness at scale - unadjusted"   <- as written in A18  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - unadjusted
    F:O  =1000*(1/F17)   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0
        values: F=30.03620271, G=35.11636364, H=63.9958067, I=27.81010394, J=13.08532864, K=10.12901924, L=6.392190467, M=19.86182442, N=27.4652602, O=18.5458161
    B:C,E  EMPTY (no value, no formula)
[20] A="Estimate 2: Including costs for provision of non-training commodities (Oxytocin, TXA, misoprostol, magnesium sulfate)"
[21] A="Total Cost at scale - unadjusted" | D="USD 2023"
    F:O  =Costing!F4   <- as written in F21  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=1762861.093, G=5913374.603, H=5750235.856, I=5510483.599, J=25368056.33, K=2130501.82, L=560703.4724, M=910229.0921, N=2459508.048, O=3788259.345
[22] A="Benefits at scale - unadjusted" | D="DALYs"
    F:O  =Effects!F4   <- as written in F22  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=39412.07318, G=159137.8963, H=234199.0321, I=123251.4633, J=255900.1052, K=20142.29829, L=3422.264751, M=15339.58759, N=52454.45187, O=60288.22694
[23] D="USD 2023/DALY"
    A  ="Cost-effectiveness at scale - unadjusted"   <- as written in A23  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - unadjusted
    F:O  =F21/F22   <- as written in F23  (pattern 2 of 2 in this row)  fmt 0
        values: F=44.72896123, G=37.15880845, H=24.55277378, I=44.70927526, J=99.13265299, K=105.7725285, L=163.8398877, M=59.3385635, N=46.88845198, O=62.83580621
    B:C,E  EMPTY (no value, no formula)
[24] D="USD 2023/DALY"
    A  ="Cost-effectiveness at scale - unadjusted"   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - unadjusted
    F:O  =1000*(1/F23)   <- as written in F24  (pattern 2 of 2 in this row)  fmt 0
        values: F=22.35687958, G=26.91151955, H=40.72859583, I=22.36672355, J=10.08749357, K=9.454250685, L=6.10351981, M=16.85244706, N=21.32721294, O=15.91449303
    B:C,E  EMPTY (no value, no formula)
[26] A="Total impact per year"
[27] A="Impact at scale - adjusted" | D="DALYs/Year"
    F:O  =F22*('Tractability & Counterfactuals'!$E$4)   <- as written in F27  fmt [>999999]0,,"M";[>999]0,"K";0
        values: F=39412.07318, G=159137.8963, H=234199.0321, I=123251.4633, J=255900.1052, K=20142.29829, L=3422.264751, M=15339.58759, N=52454.45187, O=60288.22694
```
