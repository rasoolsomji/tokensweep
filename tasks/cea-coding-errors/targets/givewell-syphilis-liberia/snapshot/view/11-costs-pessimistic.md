# Costs - pessimistic

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Changed from EvAc's budget"
[2] C="Unit costs"
    D  entered values: D=2020
    E:M  =D2+1   <- as written in E2
        values: E=2021, F=2022, G=2023, H=2024, I=2025, J=2026, K=2027, L=2028, M=2029
[3] A="Staff and Operations"
[4] B="Global Staff - Accelerator Senior Director" | I:M="-"
    C  entered values: C=190000  fmt "$"#,##0.00
    D  =$C$4*0.1*0.5   <- as written in D4  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: D=9500
    E  =$C$4*0.1   <- as written in E4  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: E=19000
    F  =$C$4*0.05   <- as written in F4  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: F=9500
    G:H  =$C$4*0.03   <- as written in G4  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: G=5700, H=5700
[5] B="Global Staff - Accelerator Manager, Program Implementation" | I:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D  =$C$5*0.5*0.5   <- as written in D5  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: D=23750
    E  =$C$5*0.5   <- as written in E5  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: E=47500
    F  =$C$5*0.25   <- as written in F5  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: F=23750
    G:H  =$C$5*0.17   <- as written in G5  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: G=16150, H=16150
[6] B="Global Staff - Accelerator Manager, Operations" | I:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D  =$C$6*0.15*0.5   <- as written in D6  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: D=7125
    E  =$C$6*0.15   <- as written in E6  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: E=14250
    F  =$C$6*0.075   <- as written in F6  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: F=7125
    G:H  =$C$6*0.05   <- as written in G6  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: G=4750, H=4750
[7] B="Global Staff - Senior Manager, Monitoring and Learning" | I:M="-"
    C  entered values: C=102000  fmt "$"#,##0.00
    D  =$C$7*0.3*0.5   <- as written in D7  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: D=15300
    E  =$C$7*0.3   <- as written in E7  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: E=30600
    F  =$C$7*0.15   <- as written in F7  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: F=15300
    G:H  =$C$7*0.1   <- as written in G7  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: G=10200, H=10200
[8] B="Global Staff - Senior Associate, Monitoring and Learning" | I:M="-"
    C  entered values: C=60000  fmt "$"#,##0.00
    D  =$C$8*0.3*0.5   <- as written in D8  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: D=9000
    E  =$C$8*0.3   <- as written in E8  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: E=18000
    F  =$C$8*0.15   <- as written in F8  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: F=9000
    G:H  =$C$7*0.1   <- as written in G8  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: G=10200, H=10200
[9] B="Global In-Country Staff - Country Program Lead (likely Senior Manager level)" | I:M="-"
    C  entered values: C=85800  fmt "$"#,##0.00
    D  =$C$9*0.5   <- as written in D9  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=42900
    E:H  =$C$9   <- as written in E9  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=85800, F=85800, G=85800, H=85800
[10] B="Local Staff - Manager, Program Implementation, Secondee to MOH" | D="-" | I:M="-"
    C  entered values: C=45000  fmt "$"#,##0.00
    E:H  =$C$10   <- as written in E10  fmt "$"#,##0.00
        values: E=45000, F=45000, G=45000, H=45000
[11] B="Local Staff - Senior Associate, Program Implementation" | D="-" | I:M="-"
    C  entered values: C=19500  fmt "$"#,##0.00
    E:H  =$C$11   <- as written in E11  fmt "$"#,##0.00
        values: E=19500, F=19500, G=19500, H=19500
[12] B="Local Staff - Senior Associate, Program Implementation" | D="-" | I:M="-"
    C  entered values: C=19500  fmt "$"#,##0.00
    E:H  =$C$12   <- as written in E12  fmt "$"#,##0.00
        values: E=19500, F=19500, G=19500, H=19500
[13] B="Employment contract fees (PEO)" | I:M="-"
    C  =850*12   <- as written in C13  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=10200
    D  =$C$13*1*0.5   <- as written in D13  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: D=5100
    E:H  =$C$13*4   <- as written in E13  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: E=40800, F=40800, G=40800, H=40800
[14] B="Apartment rental for expat staff" | I:M="-"
    C  entered values: C=1500  fmt "$"#,##0.00
    D  =$C$14*1*6   <- as written in D14  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=9000
    E:H  =$C$14*1*12   <- as written in E14  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=18000, F=18000, G=18000, H=18000
[15] B="Personnel sub-total"
    D:M  =sum(D4:D14)   <- as written in D15  fmt "$"#,##0.00
        values: D=121675, E=357950, F=293275, G=275600, H=275600, I=0, J=0, K=0, L=0, M=0
[17] B="US-based staff trips to Liberia"
    C,I:M  entered values: C=6000, I=0, J=0, K=0, L=0, M=0  fmt "$"#,##0.00
    D,F:H  =$C$17*3   <- as written in D17  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=18000, F=18000, G=18000, H=18000
    E  =$C$17*5   <- as written in E17  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=30000
[18] B="Local transport"
    C,I:M  entered values: C=1300, I=0, J=0, K=0, L=0, M=0  fmt "$"#,##0.00
    D  =$C$18*6   <- as written in D18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=7800
    E:H  =$C$18*12   <- as written in E18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=15600, F=15600, G=15600, H=15600
[19] B="Travel sub-total"
    D:M  =sum(D17:D18)   <- as written in D19  fmt "$"#,##0.00
        values: D=25800, E=45600, F=33600, G=33600, H=33600, I=0, J=0, K=0, L=0, M=0
[21] B="New hire IT bundles" | F:M="-"
    C  entered values: C=1700  fmt "$"#,##0.00
    D  =$C$21*1   <- as written in D21  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=1700
    E  =$C$21*3   <- as written in E21  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=5100
[22] B="Staff airtime" | I:M="-"
    C  entered values: C=60  fmt "$"#,##0.00
    D  =$C$22*6   <- as written in D22  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=360
    E:H  =$C$22*12   <- as written in E22  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=720, F=720, G=720, H=720
[23] B="Office rent" | I:M="-"
    C  entered values: C=200  fmt "$"#,##0.00
    D  =$C$23*6*1   <- as written in D23  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=1200
    E:H  =$C$23*12*4   <- as written in E23  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=9600, F=9600, G=9600, H=9600
[24] B="Operations sub-total"
    D:M  =sum(D21:D23)   <- as written in D24  fmt "$"#,##0.00
        values: D=3260, E=15420, F=10320, G=10320, H=10320, I=0, J=0, K=0, L=0, M=0
[26] A="Programmatic Costs"
[27] A="Commodities"
[28] B="EA:"
[29] B="Dual HIV/syphilis rapid tests"
    D:M  =Assumptions!$B$61 * 'Benefits - pessimistic'!C$10 * IF(D2-2019>Assumptions!$B$68,0,1)   <- as written in D29  fmt "$"#,##0
        values: D=77135.29873, E=137263.2701, F=244261.7793, G=249391.2767, H=254628.4935, I=259975.6919, J=265435.1814, K=271009.3202, L=276700.5159, M=282511.2268
[30] B="Benzathine penicillin procurement" | C="calculated"
    D  =11220/3   <- as written in D30  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=3740
    E  =11220/3*2   <- as written in E30  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=7480
    F:M  =11220   <- as written in F30  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: F=11220, G=11220, H=11220, I=11220, J=11220, K=11220, L=11220, M=11220
[31] B="Costs from PSM and wastage"
    D:M  =sum(D29:D30)*Assumptions!$B$65   <- as written in D31  fmt "$"#,##0
        values: D=24262.58962, E=43422.98103, F=76644.5338, G=78183.38301, H=79754.54805, I=81358.70756, J=82996.55442, K=84668.79606, L=86376.15478, M=88119.36803
[33] B="Global Fund:"
[34] B="Dual HIV/syphilis rapid tests"
    D:M  ='Benefits - pessimistic'!C$10 * IF(D2-2019<=Assumptions!$B$68, -Assumptions!$B$63*Assumptions!$B$60, Assumptions!$B$62)   <- as written in D34  fmt "$"#,##0
        values: D=-20569.413, E=-36603.53869, F=-65136.47449, G=-66504.34045, H=-67900.9316, I=-69326.85116, J=-70782.71504, K=-72269.15205, L=-73786.80425, M=-75336.32714
[35] B="Costs from PSM and wastage"
    D:M  =D34*Assumptions!$C$65   <- as written in D35  fmt "$"#,##0
        values: D=-6170.823899, E=-10981.06161, F=-19540.94235, G=-19951.30214, H=-20370.27948, I=-20798.05535, J=-21234.81451, K=-21680.74562, L=-22136.04127, M=-22600.89814
[37] A="Training and other"
[38] B="Printing (training materials, job aides, reporting tools)" | I:M="-"
    C  entered values: C=10000  fmt "$"#,##0.00
    D:F  =$C$38   <- as written in D38  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=10000, E=10000, F=10000
    G:H  =$C$38*0.2   <- as written in G38  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: G=2000, H=2000
[39] B="Health provider training and mentorship" | C="calculated" | I:M="-"
    D:H  entered values: D=50000, E=130000, F=130000, G=50000, H=50000  fmt "$"#,##0.00
[40] B="Stakeholder meetings" | I:M="-"
    C  entered values: C=5000  fmt "$"#,##0.00
    D:H  =$C$40   <- as written in D40  fmt "$"#,##0.00
        values: D=5000, E=5000, F=5000, G=5000, H=5000
[42] A="M&E"
[43] B="Monitoring and evaluation" | D="-" | I:M="-"
    C  entered values: C=90000  fmt "$"#,##0.00
    E:H  =$C$43   <- as written in E43  fmt "$"#,##0.00
        values: E=90000, F=90000, G=90000, H=90000
[44] B="Additional cost of improved M&E"
    C:M  entered values: C=300000, D=100000, E=100000, F=100000, G=100000, H=100000, I=75000, J=75000, K=75000, L=75000, M=75000  fmt "$"#,##0.00
[46] B="Programmatic costs covered by EA sub-total"
    D:M  =sum(D29:D45)-sum(D34:D35)   <- as written in D46  fmt "$"#,##0.00
        values: D=270137.8884, E=523166.2511, F=667126.3131, G=585794.6597, H=592603.0416, I=427554.3994, J=434651.7358, K=441898.1163, L=449296.6707, M=456850.5948
[48] A="Fringe costs"
[49] B="Regional F&A support @ 12%"
    D:M  =(D19-D17/$C17*2000+D24+D46)*12%   <- as written in D49  fmt "$"#,##0.00
        values: D=35183.7466, E=68902.35014, F=84605.55758, G=74845.75916, H=75662.76499, I=51306.52793, J=52158.2083, K=53027.77395, L=53915.60049, M=54822.07138
[50] B="IDC @ 18%"
    D:M  =(D15+D19+D24+D46+D49)*0.18   <- as written in D50  fmt "$"#,##0
        values: D=82090.19429, E=181986.9482, F=196006.8367, G=176428.8754, H=177801.4452, I=86194.96692, J=87625.78994, K=89086.66024, L=90578.20881, M=92101.07991
[52] A="Total costs to EA"
    D:M  =sum(D15,D19,D24,D46,D49,D50)   <- as written in D52  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=538146.8293, E=1193025.549, F=1284933.707, G=1156589.294, H=1165587.252, I=565055.8943, J=574435.7341, K=584012.5505, L=593790.48, M=603773.7461
    N  =sum(D52:M52)   <- as written in N52  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: N=8259351.037
[53] A="Total costs to Global Fund"
    D  =sum(D34:M35)   <- as written in D53  fmt "$"#,##0
        values: D=-803681.5122
[54] A="Total costs"
    D  =sum(N52,D53)   <- as written in D54  fmt "$"#,##0
        values: D=7455669.525
```
