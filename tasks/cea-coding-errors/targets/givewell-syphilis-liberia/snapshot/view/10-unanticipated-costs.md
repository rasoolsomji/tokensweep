# Unanticipated costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="From Evidence Action's budget" | D="https://givewell.app.box.com/file/1301268487199"
[2] C="Unit costs"
    D  entered values: D=2021
    E:M  =D2+1   <- as written in E2
        values: E=2022, F=2023, G=2024, H=2025, I=2026, J=2027, K=2028, L=2029, M=2030
[3] A="Staff and Operations"
[4] A="Personnel costs"
[5] B="Global Staff - Accelerator Senior Director" | J:M="-"
    C  entered values: C=190000  fmt "$"#,##0.00
    D:E  =$C$5*0.1   <- as written in D5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=19000, E=19000
    F  =$C$5*0.05   <- as written in F5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=9500
[6] B="Global Staff - Accelerator Manager, Program Implementation" | J:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:E  =$C$6*0.5   <- as written in D6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=47500, E=47500
    F  =$C$6*0.25   <- as written in F6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=23750
[7] B="Global Staff - Accelerator Manager, Operations" | J:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:E  =$C$7*0.15   <- as written in D7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=14250, E=14250
    F  =$C$7*0.075   <- as written in F7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=7125
[8] B="Global In-Country Staff - Country Program Lead (likely Senior Manager level)" | J:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:F  =$C$8   <- as written in D8  fmt "$"#,##0
        values: D=95000, E=95000, F=95000
[9] B="Local Staff - Manager, Program Implementation, Secondee to MOH" | J:M="-"
    C  entered values: C=47000  fmt "$"#,##0.00
    D  =$C$9/2   <- as written in D9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=23500
    E:F  =$C$9   <- as written in E9  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=47000, F=47000
[10] B="Local Staff - Senior Associate, Program Implementation" | J:M="-"
    C  entered values: C=22000  fmt "$"#,##0.00
    D  =$C$10/2   <- as written in D10  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=11000
    E:F  =$C$10   <- as written in E10  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=22000, F=22000
[11] B="Local Staff - Senior Associate, Program Implementation" | J:M="-"
    C  entered values: C=22000  fmt "$"#,##0.00
    D  =$C$11/2   <- as written in D11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=11000
    E:F  =$C$11   <- as written in E11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=22000, F=22000
[12] B="Employment Contract Fees (PEO)" | J:M="-"
    C  =850*12   <- as written in C12  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=10200
    D  =$C$12*1+$C$12/2*3   <- as written in D12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=25500
    E:F  =$C$12*4   <- as written in E12  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=40800, F=40800
[13] B="Apartment Rental for Expat Staff" | J:M="-"
    C  entered values: C=1500  fmt "$"#,##0.00
    D  =$C$13*12   <- as written in D13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=18000
    E:F  =$C$13*1*12   <- as written in E13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=18000, F=18000
[14] B="Personnel sub-total"
    D:F,J:M  =sum(D5:D13)   <- as written in D14  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: D=264750, E=325550, F=285175, J=0, K=0, L=0, M=0
    G  =115755+296511+19063   <- as written in G14  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: G=431329
    H  =121675+320950+20209   <- as written in H14  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: H=462834
    I  =126411+349744+21626   <- as written in I14  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: I=497781
[16] A="Travel costs"
[17] B="US-based staff trips to Liberia" | I:M="-"
    C  entered values: C=6000  fmt "$"#,##0.00
    D:F  =$C$17*3   <- as written in D17  fmt "$"#,##0
        values: D=18000, E=18000, F=18000
[18] B="Local transport" | I:M="-"
    C  entered values: C=1300  fmt "$"#,##0.00
    D:F  =$C$18*12   <- as written in D18  fmt "$"#,##0
        values: D=15600, E=15600, F=15600
[19] B="Travel sub-total"
    D:F,J:M  =sum(D17:D18)   <- as written in D19  fmt "$"#,##0.00
        values: D=33600, E=33600, F=33600, J=0, K=0, L=0, M=0
    G:I  entered values: G=46308, H=51473, I=50862  fmt "$"#,##0.00
[21] A="Operating costs"
[22] B="New hire IT bundles" | J:M="-"
    C  entered values: C=1700  fmt "$"#,##0.00
    D  =$C$22*4   <- as written in D22  fmt "$"#,##0
        values: D=6800
    E:F  entered values: E=0, F=0  fmt "$"#,##0
[23] B="Staff airtime" | J:M="-"
    C  entered values: C=60  fmt "$"#,##0.00
    D:F  =$C$23*12   <- as written in D23  fmt "$"#,##0
        values: D=720, E=720, F=720
[24] B="Office rent" | J:M="-"
    C  entered values: C=200  fmt "$"#,##0.00
    D  =$C$24*12*1+$C$24*6*3   <- as written in D24  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=6000
    E:F  =$C$24*12*4   <- as written in E24  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=9600, F=9600
[25] B="Operations sub-total"
    D:F,J:M  =sum(D22:D24)   <- as written in D25  fmt "$"#,##0.00
        values: D=13520, E=10320, F=10320, J=0, K=0, L=0, M=0
    G:I  entered values: G=92818, H=81856, I=86640  fmt "$"#,##0.00
[27] A="Programmatic Costs"
[28] A="Commodities"
[29] B="EA:"
[30] B="Dual HIV/syphilis rapid tests" [note] | F:M="-"
    D  =57075   <- as written in D30  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=57075
    E  =225489   <- as written in E30  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=225489
[31] B="Benzathine penicillin procurement" [note] | J:M="-"
    C,I  entered values: C=11220, I=0  fmt "$"#,##0.00
    D  =3080   <- as written in D31  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=3080
    E  =8255   <- as written in E31  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: E=8255
    F  =$C$31   <- as written in F31  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=11220
    G:H  entered values: G=0, H=48933  fmt "$"#,##0
[32] B="Costs from procurement, supply management, and wastage"
    D:M  =sum(D30:D31)*Assumptions!$C$65   <- as written in D32  fmt "$"#,##0
        values: D=18046.5, E=70123.2, F=3366, G=0, H=14679.9, I=0, J=0, K=0, L=0, M=0
[34] B="Global Fund:"
[35] B="Dual HIV/syphilis rapid tests"
    D:H  =Benefits!C$11 * Assumptions!$C$62   <- as written in D35  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=36752.39867, E=65401.37276, F=116382.5958, G=118826.6303, H=121321.9895
    I:M  =Benefits!H$13 * Assumptions!$C$62   <- as written in I35  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=83092.83318, J=53907.95846, K=0, L=0, M=0
[36] B="Costs from procurement, supply management, and wastage"
    D:M  =D35*Assumptions!$C$65   <- as written in D36  fmt "$"#,##0
        values: D=11025.7196, E=19620.41183, F=34914.77874, G=35647.98909, H=36396.59686, I=24927.84995, J=16172.38754, K=0, L=0, M=0
[38] A="Training and other"
[39] B="Printing (training materials, job aides, reporting tools)" | J:M="-"
    C,I  entered values: C=10000, I=2400  fmt "$"#,##0.00
    D:H  entered values: D=10000, E=10000, F=10000, G=8684, H=6616  fmt "$"#,##0
[40] B="Health provider training and mentorship" | J:M="-"
    D:H  entered values: D=110000, E=110000, F=110000, G=119900, H=87658  fmt "$"#,##0
    I  entered values: I=104793  fmt "$"#,##0.00
[41] B="Stakeholder meetings" | J:M="-"
    C,I  entered values: C=5000, I=4904  fmt "$"#,##0.00
    D:F  =$C$41   <- as written in D41  fmt "$"#,##0
        values: D=5000, E=5000, F=5000
    G:H  entered values: G=2478, H=2254  fmt "$"#,##0
[43] A="M&E"
[44] B="Senior Manager, Monitoring and Learning (Global Staff)" | J:M="-"
    C  entered values: C=102000  fmt "$"#,##0.00
    D:E  =$C$44*0.3   <- as written in D44  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=30600, E=30600
    F  =$C$44*0.3/2+$C$44*0.15/2   <- as written in F44  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=22950
[45] B="Manager, Monitoring and Learning (Global Staff)" | J:M="-"
    C  entered values: C=80000  fmt "$"#,##0.00
    D  =C45*0.5   <- as written in D45  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=40000
    E  =C45*0.5   <- as written in E45  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: E=40000
    F  =C45*0.5/2+C45*0.33/2   <- as written in F45  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=33200
[46] B="Comprehensive Facility Survey Enumeration" | C="estimated" | J:M="-"
    D:H  entered values: D=30000, E=50000, F=70000, G=58811, H=27452  fmt "$"#,##0
    I  entered values: I=62765  fmt "$"#,##0.00
[47] B="M&E Flexible Funding" | J:M="-"
    C  entered values: C=0.15  fmt 0%
    D:F  =sum(D44:D46)*$C$47   <- as written in D47  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: D=15090, E=18090, F=18922.5
    G  =29285+9385   <- as written in G47  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: G=38670
    H  =34579+12510   <- as written in H47  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: H=47089
    I  =34035+7871   <- as written in I47  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: I=41906
[48] B="Contingent Funding for Direct Observation Survey"
    E  =70000   <- as written in E48  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=70000
    F:G  =225000   <- as written in F48  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: F=225000, G=225000
[50] B="Programmatic costs covered by EA sub-total"
    D:M  =sum(D30:D47)-sum(D35:D36)   <- as written in D50  fmt "$"#,##0.00
        values: D=318891.5, E=567557.2, F=284658.5, G=228543, H=234681.9, I=216768, J=0, K=0, L=0, M=0
[52] A="Fringe costs"
[53] B="Regional F&A support" | J:M="-"
    D:H  entered values: D=32731, E=53440, F=31703, G=100139, H=98018  fmt "$"#,##0
    I  entered values: I=105298  fmt "$"#,##0.00
[54] B="IDC @ 18%" | J:M="-"
    D:F  =(D14+D19+D25+D50+D53)*0.18   <- as written in D54  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=119428.65, E=178284.096, F=116182.17
    G:I  =(G14+G19+G25+G50+G53)*0.2   <- as written in G54  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=179827.4, H=185772.58, I=191469.8
[56] A="Total costs"
[57] B="Excluding funds for direct observation survey"
[58] B="Total costs to EA"
    D:F  entered values: D=429925, E=848407, F=977693  fmt "$"#,##0
    G:M  =sum(G14,G19,G25,G50,G53,G54)   <- as written in G58  fmt "$"#,##0
        values: G=1078964.4, H=1114635.48, I=1148818.8, J=0, K=0, L=0, M=0
[59] B="Total costs to EA over 5 years"
    D  =sum(D58:M58)   <- as written in D59  fmt "$"#,##0
        values: D=5598443.68
[60] B="Total costs to Global Fund"
    D  =sum(D35:M36)   <- as written in D60  fmt "$"#,##0
        values: D=774391.5123
[61] B="Total costs to Evidence Action and the Global Fund"
    D  =sum(D59,D60)   <- as written in D61  fmt "$"#,##0
        values: D=6372835.192
[63] B="Including funds for direct observation survey"
[64] B="Total costs to EA"
    D:M  =sum(D14,D19,D25,D48,D50,D53,D54)   <- as written in D64  fmt "$"#,##0
        values: D=782921.15, E=1238751.296, F=986638.67, G=1303964.4, H=1114635.48, I=1148818.8, J=0, K=0, L=0, M=0
[65] B="Total costs to EA over 5 years"
    D  =sum(D64:M64)   <- as written in D65  fmt "$"#,##0
        values: D=6575729.796
[66] B="Total costs to Evidence Action and the Global Fund"
    D  =sum(D60,D65)   <- as written in D66  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=7350121.308
    G  =SUM(G53:I53)   <- as written in G66  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=303455
    H  =G66/G67   <- as written in H66  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.146321294
    E:F  EMPTY (no value, no formula)
[67]
    G  =925075+1148820   <- as written in G67
        values: G=2073895
```
