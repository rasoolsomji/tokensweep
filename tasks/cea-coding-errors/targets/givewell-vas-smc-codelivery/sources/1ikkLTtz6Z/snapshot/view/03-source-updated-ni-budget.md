# Source Updated NI budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] D="Uganda" | J="Angola - VERSION 1" | O="Angola" | U="Chad" | AA="Togo"
[3] D="Years" | G="Total" | H="%" | J="Years" | M="Total" | N="%" | O="Years" | R="Total" | S="%" | U="Years" | X="Total" | Y="%" | AA="Years" | AD="Total" | AE="%"
[4] B="Cost Categories" | D="Y1" | E="Y2" | F="Y3" | J="Y1" | K="Y2" | L="Y3" | O="Y1" | P="Y2" | Q="Y3" | U="Y1" | V="Y2" | W="Y3" | AA="Y1" | AB="Y2" | AC="Y3"
[5] B="Program Activities"
    D:G,O:R,U:X  entered values: D=3423500, E=3542675, F=3562808.75, G=10528983.75, O=4344500, P=4461725, Q=4479811.25, R=13286036.25, U=2332500, V=2347125, W=2362481.25, X=7042106.25  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H,S,Y  entered values: H=0.7519740886, S=0.7736854179, Y=0.7417027039  fmt 0%
    J:N  entered values: J=2700000, K=2700000, L=2700000, M=8100000, N=0.7529910478  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AA:AD  =SUM(AA6:AA9)   <- as written in AA5  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AA=1737500, AB=1842375, AC=1847493.75, AD=5427368.75
    AE  =+AD5/AD16   <- as written in AE5  (pattern 2 of 2 in this row)  fmt 0%
        values: AE=0.6671681862
    I,T,Z  EMPTY (no value, no formula)
[6] B="Campaign activities"
    D:G,O:R,U:X,AA:AC  entered values: D=2640000, E=2640000, F=2640000, G=7920000, O=3600000, P=3600000, Q=3600000, R=10800000, U=1640000, V=1640000, W=1640000, X=4920000, AA=1440000, AB=1440000, AC=1440000  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    J:M  entered values: J=0, K=0, L=0, M=6100000  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AD  =SUM(AA6:AC6)   <- as written in AD6  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AD=4320000
    H:I,N,S:T,Y:Z  EMPTY (no value, no formula)
[7] B="Post-event coverage surveys"
    D:G,O:R,U:X,AA:AC  entered values: D=400000, E=400000, F=400000, G=1200000, O=400000, P=400000, Q=400000, R=1200000, U=400000, V=400000, W=400000, X=1200000, AA=200000, AB=200000, AC=200000  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    J:M  entered values: J=0, K=0, L=0, M=1200000  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AD  =SUM(AA7:AC7)   <- as written in AD7  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AD=600000
    H:I,N,S:T,Y:Z  EMPTY (no value, no formula)
[8] B="Costing/Cost-effectiveness studies"
    D:G,O:R,V:X,AA:AC  entered values: D=0, E=100000, F=100000, G=200000, O=0, P=100000, Q=100000, R=200000, V=0, W=0, X=0, AA=0, AB=100000, AC=100000  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    AD  =SUM(AA8:AC8)   <- as written in AD8  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AD=200000
    H:N,S:U,Y:Z  EMPTY (no value, no formula)
[9] B="VAC"
    D:G,O:R,U:X,AA:AC  entered values: D=383500, E=402675, F=422808.75, G=1208983.75, O=344500, P=361725, Q=379811.25, R=1086036.25, U=292500, V=307125, W=322481.25, X=922106.25, AA=97500, AB=102375, AC=107493.75  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    J:N  entered values: J=0, K=0, L=0, M=800000, N=0  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AD  =SUM(AA9:AC9)   <- as written in AD9  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AD=307368.75
    H:I,S:T,Y:Z  EMPTY (no value, no formula)
[10] B="Program Management"
    D:G,O:R,U:X  entered values: D=523247.0627, E=548409.4158, F=574829.8866, G=1646486.365, O=523247.0627, P=548409.4158, Q=574829.8866, R=1646486.365, U=386056.2558, V=404359.0685, W=423577.022, X=1213992.346  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H,S,Y  entered values: H=0.1175911288, S=0.09587979948, Y=0.1278625135  fmt 0%
    J:N  entered values: J=386000, K=404000, L=464000, M=1254000, N=0.1165741696  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AA:AD  =SUM(AA11:AA13)   <- as written in AA10  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AA=523247.0627, AB=548409.4158, AC=574829.8866, AD=1646486.365
    AE  =+AD10/AD16   <- as written in AE10  (pattern 2 of 2 in this row)  fmt 0%
        values: AE=0.2023970311
    I,T,Z  EMPTY (no value, no formula)
[11] B="Country Program and Technical Support"
    D:G,O:R,U:X,AA:AC  entered values: D=308054.446, E=323457.1683, F=339630.0268, G=971141.6411, O=308054.446, P=323457.1683, Q=339630.0268, R=971141.6411, U=308054.446, V=323457.1683, W=339630.0268, X=971141.6411, AA=308054.446, AB=323457.1683, AC=339630.0268  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    J:M  entered values: J=308000, K=323000, L=340000, M=971000  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AD  =SUM(AA11:AC11)   <- as written in AD11  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AD=971141.6411
    H:I,N,S:T,Y:Z  EMPTY (no value, no formula)
[12] B="Regional and Global Program and Technical Support"
    D:G,O:R,U:X,AA:AC  entered values: D=195192.6167, E=204952.2475, F=215199.8599, G=615344.724, O=195192.6167, P=204952.2475, Q=215199.8599, R=615344.724, U=58001.80972, V=60901.9002, W=63946.99521, X=182850.7051, AA=195192.6167, AB=204952.2475, AC=215199.8599  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    J:M  entered values: J=58000, K=61000, L=64000, M=183000  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AD  =SUM(AA12:AC12)   <- as written in AD12  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AD=615344.724
    H:I,N,S:T,Y:Z  EMPTY (no value, no formula)
[13] B="Travel"
    D:G,O:R,U:X,AA:AC  entered values: D=20000, E=20000, F=20000, G=60000, O=20000, P=20000, Q=20000, R=60000, U=20000, V=20000, W=20000, X=60000, AA=20000, AB=20000, AC=20000  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    J:M  entered values: J=20000, K=20000, L=60000, M=100000  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AD  =SUM(AA13:AC13)   <- as written in AD13  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AD=60000
    H:I,N,S:T,Y:Z  EMPTY (no value, no formula)
[14] B="Total Direct Costs"
    D:G,O:R,U:X  entered values: D=3946747.063, E=4091084.416, F=4137638.637, G=12175470.12, O=4867747.063, P=5010134.416, Q=5054641.137, R=14932522.62, U=2718556.256, V=2751484.069, W=2786058.272, X=8256098.596  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H,S,Y  entered values: H=0.8695652174, S=0.8695652174, Y=0.8695652174  fmt 0%
    J:N  entered values: J=3086000, K=3104000, L=3164000, M=9354000, N=0.8695652174  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AA:AD  =SUM(AA5,AA10)   <- as written in AA14  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AA=2260747.063, AB=2390784.416, AC=2422323.637, AD=7073855.115
    AE  =+AD14/AD16   <- as written in AE14  (pattern 2 of 2 in this row)  fmt 0%
        values: AE=0.8695652174
    I,T,Z  EMPTY (no value, no formula)
[15] B="Indirect 15%"
    D:G,O:R,U:X  entered values: D=592012.0594, E=613662.6624, F=620645.7955, G=1826320.517, O=730162.0594, P=751520.1624, Q=758196.1705, R=2239878.392, U=407783.4384, V=412722.6103, W=417908.7408, X=1238414.789  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H,S,Y  entered values: H=0.1304347826, S=0.1304347826, Y=0.1304347826  fmt 0%
    J:N  entered values: J=462900, K=465600, L=474600, M=1403100, N=0.1304347826  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AA:AC  =+AA14*0.15   <- as written in AA15  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AA=339112.0594, AB=358617.6624, AC=363348.5455
    AD  =SUM(AA15:AC15)   <- as written in AD15  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AD=1061078.267
    AE  =+AD15/AD16   <- as written in AE15  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=0.1304347826
    I,T,Z  EMPTY (no value, no formula)
[16] B="Grand Total"
    D:G,O:R,U:X  entered values: D=4538759.122, E=4704747.078, F=4758284.432, G=14001790.63, O=5597909.122, P=5761654.578, Q=5812837.307, R=17172401.01, U=3126339.694, V=3164206.679, W=3203967.013, X=9494513.386  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H,S,Y  entered values: H=1, S=1, Y=1  fmt 0%
    J:N  entered values: J=3548900, K=3569600, L=3638600, M=10757100, N=1  fmt _-* #,##0.00_-;\-* #,##0.00_-;_-* "-"??_-;_-@
    AA:AE  =SUM(AA14:AA15)   <- as written in AA16  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: AA=2599859.122, AB=2749402.078, AC=2785672.182, AD=8134933.382, AE=1
    I,T,Z  EMPTY (no value, no formula)
[18] B="Source:" | D="https://givewell.org/files/DWDA%202009/Nutrition_International/Nutrition_International_VAS_Budgets_February_2022.xlsx"
```
