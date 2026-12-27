# Leverage P2

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Leverage" | B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone"
[3] A="Subtract GoT costs leveraged by the program"
[5] A="Scenario 1"
[6] A="Change in GoT costs of amox DT procurement under the program relative to counterfactual"
    B:L  ='Amoxicillin procurement P2'!B7-'Amoxicillin procurement P2'!B25   <- as written in B6  fmt "$"#,##0
        values: B=-1029844.297, C=-1029844.297, D=-1029844.297, E=-1029844.297, F=-1029844.297, G=-1029844.297, H=-1029844.297, I=-1029844.297, J=-1029844.297, K=-1029844.297, L=-1029844.297
[7] A="Change in GoT costs of storage and distribution under the program relative to counterfactual"
    B:L  ='Amoxicillin procurement P2'!B10-'Amoxicillin procurement P2'!B27   <- as written in B7  fmt "$"#,##0
        values: B=17197.6615, C=17197.6615, D=17197.6615, E=17197.6615, F=17197.6615, G=17197.6615, H=17197.6615, I=17197.6615, J=17197.6615, K=17197.6615, L=17197.6615
[8] A="Change in GoT costs of procurement support under the program relative to counterfactual"
    B:L  =-'Amoxicillin procurement P2'!B28   <- as written in B8  fmt "$"#,##0
        values: B=-66666.66667, C=-66666.66667, D=-66666.66667, E=-66666.66667, F=-66666.66667, G=-66666.66667, H=-66666.66667, I=-66666.66667, J=-66666.66667, K=-66666.66667, L=-66666.66667
[9] A="GoT funds leveraged by program"
    B:L  =SUM(B6:B8)   <- as written in B9  fmt "$"#,##0
        values: B=-1079313.303, C=-1079313.303, D=-1079313.303, E=-1079313.303, F=-1079313.303, G=-1079313.303, H=-1079313.303, I=-1079313.303, J=-1079313.303, K=-1079313.303, L=-1079313.303
[10] A="Total costs after subtracting GoT contribution"
    B:L  ='Amoxicillin procurement P2'!B31-B9   <- as written in B10  fmt "$"#,##0
        values: B=6258498, C=6258498, D=6258498, E=6258498, F=6258498, G=6258498, H=6258498, I=6258498, J=6258498, K=6258498, L=6258498
[12] A="Scenario 2"
[13] A="Change in GoT costs of amox DT procurement under the program relative to counterfactual"
    B:L  ='Amoxicillin procurement P2'!B16-'Amoxicillin procurement P2'!B25   <- as written in B13  fmt "$"#,##0
        values: B=-1850944.297, C=-1850944.297, D=-1850944.297, E=-1850944.297, F=-1850944.297, G=-1850944.297, H=-1850944.297, I=-1850944.297, J=-1850944.297, K=-1850944.297, L=-1850944.297
[14] A="Change in GoT costs of storage and distribution under the program relative to counterfactual"
    B:L  ='Amoxicillin procurement P2'!B19-'Amoxicillin procurement P2'!B27   <- as written in B14  fmt "$"#,##0
        values: B=-17149.9385, C=-17149.9385, D=-17149.9385, E=-17149.9385, F=-17149.9385, G=-17149.9385, H=-17149.9385, I=-17149.9385, J=-17149.9385, K=-17149.9385, L=-17149.9385
[15] A="Change in GoT costs of procurement support under the program relative to counterfactual"
    B:L  =-'Amoxicillin procurement P2'!B28   <- as written in B15  fmt "$"#,##0
        values: B=-66666.66667, C=-66666.66667, D=-66666.66667, E=-66666.66667, F=-66666.66667, G=-66666.66667, H=-66666.66667, I=-66666.66667, J=-66666.66667, K=-66666.66667, L=-66666.66667
[16] A="GoT funds leveraged by program"
    B:L  =SUM(B13:B15)   <- as written in B16  fmt "$"#,##0
        values: B=-1934760.903, C=-1934760.903, D=-1934760.903, E=-1934760.903, F=-1934760.903, G=-1934760.903, H=-1934760.903, I=-1934760.903, J=-1934760.903, K=-1934760.903, L=-1934760.903
[17] A="Total costs after subtracting GoT contribution"
    B:L  ='Amoxicillin procurement P2'!B32-B16   <- as written in B17  fmt "$"#,##0
        values: B=6783498, C=6783498, D=6783498, E=6783498, F=6783498, G=6783498, H=6783498, I=6783498, J=6783498, K=6783498, L=6783498
[19] A="Subtract benefits from GoT alternative use of funds"
[20] A="Value of GoT's alternative use of funds" [note]
    B:L  entered values: B=9221, C=19649, D=17602, E=17354, F=11478, G=9468, H=13218, I=17340, J=10883, K=14123, L=8448  fmt "$"#,##0
[22] A="Scenario 1"
[23] A="Under-5 death equivalents averted with GoT's alternative use of funds"
    B:L  =B9/B20   <- as written in B23  fmt #,##0.0
        values: B=-117.0494851, C=-54.92968103, D=-61.31765155, E=-62.19392086, F=-94.03322029, G=-113.9959128, H=-81.65481181, I=-62.24413509, J=-99.17424447, K=-76.42238211, L=-127.7596239
[24] A="Number of under 5 deaths averted by the program (after adjusting for GoT alternative use of funds)"
    B:L  ='Amoxicillin procurement P2'!B80-B23   <- as written in B24  fmt #,##0
        values: B=3004.83994, C=2942.720136, D=3007.797516, E=3028.858009, F=3102.038013, G=3122.000705, H=3028.134676, I=2950.03459, J=3065.838332, K=3043.08647, L=3015.550079
[26] A="Scenario 2"
[27] A="Under-5 death equivalents averted with GoT's alternative use of funds"
    B:L  =B16/B20   <- as written in B27  fmt #,##0.0
        values: B=-209.8211585, C=-98.46612563, D=-109.9171062, E=-111.4878934, F=-168.562546, G=-204.3473704, H=-146.3731958, I=-111.5779067, J=-177.7782691, K=-136.9936205, L=-229.0199932
[28] A="Number of under 5 deaths averted by the program (after adjusting for GoT alternative use of funds)"
    B:L  ='Amoxicillin procurement P2'!B91-B27   <- as written in B28  fmt #,##0
        values: B=2313.446395, C=2202.091362, D=2256.015516, E=2272.193266, F=2359.185077, G=2394.969902, H=2292.471605, I=2215.203143, J=2338.483642, K=2297.698993, L=2332.645229
[30] A="Results"
[32] A="Scenario 1"
[33]
    A:L  ='Moral weights'!A19   <- as written in A33  fmt 0
        values: A=Value assigned to averting a death of an…, B=8, C=40, D=80, E=50, F=15, G=10, H=36, I=30.52, J=10, K=50, L=0.1428571429
[34] A="S1: Total units of value from instances of under-5 death averted (after leverage)"
    B:L  =B24*B33   <- as written in B34  fmt #,##0
        values: B=24038.71952, C=117708.8054, D=240623.8012, E=151442.9004, F=46530.57019, G=31220.00705, H=109012.8483, I=90035.05569, J=30658.38332, K=152154.3235, L=430.7928684
[35] A="S1: Units of value per dollar donated (after leverage)"
    B:L  =B34/B10   <- as written in B35  fmt #,##0.00
        values: B=0.00384097263, C=0.01880783623, D=0.03844753186, E=0.02419796258, F=0.007434782306, G=0.004988418476, H=0.01741837232, I=0.01438604849, J=0.004898680694, K=0.02431163572, L=6.883326773e-05
[36] A="S1: Units of value per $10,000 donated (after leverage)"
    B:L  =B35*10000   <- as written in B36  fmt #,##0.0
        values: B=38.4097263, C=188.0783623, D=384.4753186, E=241.9796258, F=74.34782306, G=49.88418476, H=174.1837232, I=143.8604849, J=48.98680694, K=243.1163572, L=0.6883326773
[38] A="Scenario 2"
[39]
    A:L  ='Moral weights'!A19   <- as written in A39  fmt 0
        values: A=Value assigned to averting a death of an…, B=8, C=40, D=80, E=50, F=15, G=10, H=36, I=30.52, J=10, K=50, L=0.1428571429
[40] A="S2: Total units of value from instances of under-5 death averted (after leverage)"
    B:L  =B28*B39   <- as written in B40  fmt #,##0
        values: B=18507.57116, C=88083.65447, D=180481.2413, E=113609.6633, F=35387.77616, G=23949.69902, H=82528.9778, I=67607.99992, J=23384.83642, K=114884.9497, L=333.2350328
[41] A="S2: Units of value per dollar donated (after leverage)"
    B:L  =B40/B17   <- as written in B41  fmt #,##0.00
        values: B=0.002728322638, C=0.01298499011, D=0.02660592533, E=0.01674794675, F=0.005216744541, G=0.003530582454, H=0.01216613874, I=0.009966539375, J=0.003447312348, K=0.01693594509, L=4.912436515e-05
[42] A="S2: Units of value per $10,000 donated (after leverage)"
    B:L  =B41*10000   <- as written in B42  fmt #,##0.0
        values: B=27.28322638, C=129.8499011, D=266.0592533, E=167.4794675, F=52.16744541, G=35.30582454, H=121.6613874, I=99.66539375, J=34.47312348, K=169.3594509, L=0.4912436515
[44] A="Expected value"
[45] A="Probability of scenario 1"
    B:L  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5  fmt 0%
[46] A="Expected units of value per dollar donated (after leverage)"
    B:L  =(B45*B35)+((1-B45)*B41)   <- as written in B46  fmt #,##0.00
        values: B=0.003284647634, C=0.01589641317, D=0.03252672859, E=0.02047295467, F=0.006325763423, G=0.004259500465, H=0.01479225553, I=0.01217629393, J=0.004172996521, K=0.0206237904, L=5.897881644e-05
[47] A="Expected units of value per $10,000 donated (after leverage)"
    B:L  =(B45*B36)+((1-B45)*B42)   <- as written in B47  fmt #,##0.0
        values: B=32.84647634, C=158.9641317, D=325.2672859, E=204.7295467, F=63.25763423, G=42.59500465, H=147.9225553, I=121.7629393, J=41.72996521, K=206.237904, L=0.5897881644
```
