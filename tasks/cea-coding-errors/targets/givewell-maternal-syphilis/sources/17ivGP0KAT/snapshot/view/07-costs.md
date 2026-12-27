# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="From Evidence Action's budget"
[2] C="Unit costs"
    D  entered values: D=2021
    E:M  =D2+1   <- as written in E2
        values: E=2022, F=2023, G=2024, H=2025, I=2026, J=2027, K=2028, L=2029, M=2030
[3] A="Staff and Operations"
[4] A="Personnel costs"
[5] B="Global Staff - Accelerator Senior Director" | I:M="-"
    C  entered values: C=190000  fmt "$"#,##0.00
    D:E  =$C$5*0.1   <- as written in D5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=19000, E=19000
    F:H  =$C$5*0.05   <- as written in F5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=9500, G=9500, H=9500
[6] B="Global Staff - Accelerator Manager, Program Implementation" | I:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:E  =$C$6*0.5   <- as written in D6  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=47500, E=47500
    F  =$C$6*0.25   <- as written in F6  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: F=23750
    G:H  =$C$6*0.17   <- as written in G6  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: G=16150, H=16150
[7] B="Global Staff - Accelerator Manager, Operations" | I:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:E  =$C$7*0.15   <- as written in D7  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=14250, E=14250
    F  =$C$7*0.075   <- as written in F7  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: F=7125
    G:H  =$C$7*0.05   <- as written in G7  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: G=4750, H=4750
[8] B="Global In-Country Staff - Country Program Lead (likely Senior Manager level)" | I:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:H  =$C$8   <- as written in D8  fmt "$"#,##0
        values: D=95000, E=95000, F=95000, G=95000, H=95000
[9] B="Local Staff - Manager, Program Implementation, Secondee to MOH" | I:M="-"
    C  entered values: C=47000  fmt "$"#,##0.00
    D  =$C$9/2   <- as written in D9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=23500
    E:H  =$C$9   <- as written in E9  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=47000, F=47000, G=47000, H=47000
[10] B="Local Staff - Senior Associate, Program Implementation" | I:M="-"
    C  entered values: C=22000  fmt "$"#,##0.00
    D  =$C$10/2   <- as written in D10  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=11000
    E:H  =$C$10   <- as written in E10  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=22000, F=22000, G=22000, H=22000
[11] B="Local Staff - Senior Associate, Program Implementation" | I:M="-"
    C  entered values: C=22000  fmt "$"#,##0.00
    D  =$C$11/2   <- as written in D11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=11000
    E:H  =$C$11   <- as written in E11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=22000, F=22000, G=22000, H=22000
[12] B="Employment Contract Fees (PEO)" | I:M="-"
    C  =850*12   <- as written in C12  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=10200
    D  =$C$12*1+$C$12/2*3   <- as written in D12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=25500
    E:H  =$C$12*4   <- as written in E12  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=40800, F=40800, G=40800, H=40800
[13] B="Apartment Rental for Expat Staff" | I:M="-"
    C  entered values: C=1500  fmt "$"#,##0.00
    D  =$C$13*12   <- as written in D13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=18000
    E:H  =$C$13*1*12   <- as written in E13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=18000, F=18000, G=18000, H=18000
[14] B="Personnel sub-total"
    D:M  =sum(D5:D13)   <- as written in D14  fmt "$"#,##0.00
        values: D=264750, E=325550, F=285175, G=275200, H=275200, I=0, J=0, K=0, L=0, M=0
[16] A="Travel costs"
[17] B="US-based staff trips to Liberia" | I:M="-"
    C  entered values: C=6000  fmt "$"#,##0.00
    D:H  =$C$17*3   <- as written in D17  fmt "$"#,##0
        values: D=18000, E=18000, F=18000, G=18000, H=18000
[18] B="Local transport" | I:M="-"
    C  entered values: C=1300  fmt "$"#,##0.00
    D:H  =$C$18*12   <- as written in D18  fmt "$"#,##0
        values: D=15600, E=15600, F=15600, G=15600, H=15600
[19] B="Travel sub-total"
    D:M  =sum(D17:D18)   <- as written in D19  fmt "$"#,##0.00
        values: D=33600, E=33600, F=33600, G=33600, H=33600, I=0, J=0, K=0, L=0, M=0
[21] A="Operating costs"
[22] B="New hire IT bundles" | I:M="-"
    C  entered values: C=1700  fmt "$"#,##0.00
    D  =$C$22*4   <- as written in D22  fmt "$"#,##0
        values: D=6800
    E:H  entered values: E=0, F=0, G=0, H=0  fmt "$"#,##0
[23] B="Staff airtime" | I:M="-"
    C  entered values: C=60  fmt "$"#,##0.00
    D:H  =$C$23*12   <- as written in D23  fmt "$"#,##0
        values: D=720, E=720, F=720, G=720, H=720
[24] B="Office rent" | I:M="-"
    C  entered values: C=200  fmt "$"#,##0.00
    D  =$C$24*12*1+$C$24*6*3   <- as written in D24  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=6000
    E:H  =$C$24*12*4   <- as written in E24  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=9600, F=9600, G=9600, H=9600
[25] B="Operations sub-total"
    D:M  =sum(D22:D24)   <- as written in D25  fmt "$"#,##0.00
        values: D=13520, E=10320, F=10320, G=10320, H=10320, I=0, J=0, K=0, L=0, M=0
[27] A="Programmatic Costs"
[28] A="Commodities"
[29] B="EA:"
[30] B="Dual HIV/syphilis rapid tests" [note] | F:M="-"
    D  =57075   <- as written in D30  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=57075
    E  =225489   <- as written in E30  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=225489
[31] B="Benzathine penicillin procurement" [note] | I:M="-"
    C  entered values: C=11220  fmt "$"#,##0.00
    D  =3080   <- as written in D31  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=3080
    E  =8255   <- as written in E31  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: E=8255
    F:H  =$C$31   <- as written in F31  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=11220, G=11220, H=11220
[32] B="Costs from procurement, supply management, and wastage"
    D:M  =sum(D30:D31)*Assumptions!$C$65   <- as written in D32  fmt "$"#,##0
        values: D=18046.5, E=70123.2, F=3366, G=3366, H=3366, I=0, J=0, K=0, L=0, M=0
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
[39] B="Printing (training materials, job aides, reporting tools)" | I:M="-"
    C  entered values: C=10000  fmt "$"#,##0.00
    D:G  entered values: D=10000, E=10000, F=10000, G=2000  fmt "$"#,##0
    H  =2000   <- as written in H39  fmt "$"#,##0
        values: H=2000
[40] B="Health provider training and mentorship" | I:M="-"
    D:G  entered values: D=110000, E=110000, F=110000, G=50000  fmt "$"#,##0
    H  =50000   <- as written in H40  fmt "$"#,##0
        values: H=50000
[41] B="Stakeholder meetings" | I:M="-"
    C  entered values: C=5000  fmt "$"#,##0.00
    D:H  =$C$41   <- as written in D41  fmt "$"#,##0
        values: D=5000, E=5000, F=5000, G=5000, H=5000
[43] A="M&E"
[44] B="Senior Manager, Monitoring and Learning (Global Staff)" | I:M="-"
    C  entered values: C=102000  fmt "$"#,##0.00
    D:E  =$C$44*0.3   <- as written in D44  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=30600, E=30600
    F  =$C$44*0.3/2+$C$44*0.15/2   <- as written in F44  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: F=22950
    G:H  =$C$44*0.15   <- as written in G44  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: G=15300, H=15300
[45] B="Manager, Monitoring and Learning (Global Staff)" | I:M="-"
    C  entered values: C=80000  fmt "$"#,##0.00
    D  =C45*0.5   <- as written in D45  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: D=40000
    E  =C45*0.5   <- as written in E45  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: E=40000
    F  =C45*0.5/2+C45*0.33/2   <- as written in F45  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: F=33200
    G  =C45*0.33   <- as written in G45  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: G=26400
    H  =C45*0.33   <- as written in H45  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: H=26400
[46] B="Comprehensive Facility Survey Enumeration" | C="estimated" | I:M="-"
    D:H  entered values: D=30000, E=50000, F=70000, G=0, H=70000  fmt "$"#,##0
[47] B="M&E Flexible Funding" | I:M="-"
    C  entered values: C=0.15  fmt 0%
    D:H  =sum(D44:D46)*$C$47   <- as written in D47  fmt "$"#,##0
        values: D=15090, E=18090, F=18922.5, G=6255, H=16755
[48] B="Contingent Funding for Direct Observation Survey"
    E  =70000   <- as written in E48  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=70000
    F:G  =225000   <- as written in F48  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: F=225000, G=225000
[50] B="Programmatic costs covered by EA sub-total"
    D:M  =sum(D30:D47)-sum(D35:D36)   <- as written in D50  fmt "$"#,##0.00
        values: D=318891.5, E=567557.2, F=284658.5, G=119541, H=200041, I=0, J=0, K=0, L=0, M=0
[52] A="Fringe costs"
[53] B="Regional F&A support" | I:M="-"
    D:G  entered values: D=32731, E=53440, F=31703, G=19594  fmt "$"#,##0
    H  =23458   <- as written in H53  fmt "$"#,##0
        values: H=23458
[54] B="IDC @ 18%" | I:M="-"
    D:H  =(D14+D19+D25+D50+D53)*0.18   <- as written in D54  fmt "$"#,##0
        values: D=119428.65, E=178284.096, F=116182.17, G=82485.9, H=97671.42
[56] A="Total costs"
[57] B="Excluding funds for direct observation survey"
[58] B="Total costs to EA"
    D:M  =sum(D14,D19,D25,D50,D53,D54)   <- as written in D58  fmt "$"#,##0
        values: D=782921.15, E=1168751.296, F=761638.67, G=540740.9, H=640290.42, I=0, J=0, K=0, L=0, M=0
[59] B="Total costs to EA over 5 years"
    D  =sum(D58:M58)   <- as written in D59  fmt "$"#,##0
        values: D=3894342.436
[60] B="Total costs to Global Fund"
    D  =sum(D35:M36)   <- as written in D60  fmt "$"#,##0
        values: D=774391.5123
[61] B="Total costs to Evidence Action and the Global Fund"
    D  =sum(D59,D60)   <- as written in D61  fmt "$"#,##0
        values: D=4668733.948
[63] B="Including funds for direct observation survey"
[64] B="Total costs to EA"
    D:M  =sum(D14,D19,D25,D48,D50,D53,D54)   <- as written in D64  fmt "$"#,##0
        values: D=782921.15, E=1238751.296, F=986638.67, G=765740.9, H=640290.42, I=0, J=0, K=0, L=0, M=0
[65] B="Total costs to EA over 5 years"
    D  =sum(D64:M64)   <- as written in D65  fmt "$"#,##0
        values: D=4414342.436
[66] B="Total costs to Evidence Action and the Global Fund"
    D  =sum(D60,D65)   <- as written in D66  fmt "$"#,##0
        values: D=5188733.948
```
