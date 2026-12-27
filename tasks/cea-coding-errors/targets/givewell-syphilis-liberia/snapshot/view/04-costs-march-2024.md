# Costs (March 2024)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Sources:" | B="Evidence Action's budget (for Y1, Y2, Y3)"
[2] B="Evidence Action, Maternal Syphilis Liberia Y4-Y5 Top Up and Y6 Extension Proposal"
[3] B="Evidence Action, Maternal Syphilis: Liberia Y4-Y6 Budget Proposal, 2023"
[5] C="Unit costs"
    D  entered values: D=2021
    E:M  =D5+1   <- as written in E5
        values: E=2022, F=2023, G=2024, H=2025, I=2026, J=2027, K=2028, L=2029, M=2030
[6] A="Staff and Operations"
[7] A="Personnel costs"
[8] B="Global Staff - Accelerator Senior Director" | J:M="-"
    C  entered values: C=190000  fmt "$"#,##0.00
    D:E  =$C$8*0.1   <- as written in D8  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=19000, E=19000
    F  =$C$8*0.05   <- as written in F8  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=9500
[9] B="Global Staff - Accelerator Manager, Program Implementation" | J:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:E  =$C$9*0.5   <- as written in D9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=47500, E=47500
    F  =$C$9*0.25   <- as written in F9  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=23750
[10] B="Global Staff - Accelerator Manager, Operations" | J:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:E  =$C$10*0.15   <- as written in D10  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=14250, E=14250
    F  =$C$10*0.075   <- as written in F10  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=7125
[11] B="Global In-Country Staff - Country Program Lead (likely Senior Manager level)" | J:M="-"
    C  entered values: C=95000  fmt "$"#,##0.00
    D:F  =$C$11   <- as written in D11  fmt "$"#,##0
        values: D=95000, E=95000, F=95000
[12] B="Local Staff - Manager, Program Implementation, Secondee to MOH" | J:M="-"
    C  entered values: C=47000  fmt "$"#,##0.00
    D  =$C$12/2   <- as written in D12  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=23500
    E:F  =$C$12   <- as written in E12  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=47000, F=47000
[13] B="Local Staff - Senior Associate, Program Implementation" | J:M="-"
    C  entered values: C=22000  fmt "$"#,##0.00
    D  =$C$13/2   <- as written in D13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=11000
    E:F  =$C$13   <- as written in E13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=22000, F=22000
[14] B="Local Staff - Senior Associate, Program Implementation" | J:M="-"
    C  entered values: C=22000  fmt "$"#,##0.00
    D  =$C$14/2   <- as written in D14  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=11000
    E:F  =$C$14   <- as written in E14  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=22000, F=22000
[15] B="Employment Contract Fees (PEO)" | J:M="-"
    C  =850*12   <- as written in C15  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=10200
    D  =$C$15*1+$C$15/2*3   <- as written in D15  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=25500
    E:F  =$C$15*4   <- as written in E15  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=40800, F=40800
[16] B="Apartment Rental for Expat Staff" | J:M="-"
    C  entered values: C=1500  fmt "$"#,##0.00
    D  =$C$16*12   <- as written in D16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=18000
    E:F  =$C$16*1*12   <- as written in E16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=18000, F=18000
[17] B="Personnel sub-total"
    D:F,J:M  =sum(D8:D16)   <- as written in D17  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: D=264750, E=325550, F=285175, J=0, K=0, L=0, M=0
    G  =89508+325990+31960   <- as written in G17  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: G=447458
    H  =77792+334463+30780   <- as written in H17  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: H=443035
    I  =104146+355574+33006   <- as written in I17  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: I=492726
[19] A="Travel costs"
[20] B="US-based staff trips to Liberia" | I:M="-"
    C  entered values: C=6000  fmt "$"#,##0.00
    D:F  =$C$20*3   <- as written in D20  fmt "$"#,##0
        values: D=18000, E=18000, F=18000
[21] B="Local transport" | I:M="-"
    C  entered values: C=1300  fmt "$"#,##0.00
    D:F  =$C$21*12   <- as written in D21  fmt "$"#,##0
        values: D=15600, E=15600, F=15600
[22] B="Travel sub-total"
    D:F,J:M  =sum(D20:D21)   <- as written in D22  fmt "$"#,##0
        values: D=33600, E=33600, F=33600, J=0, K=0, L=0, M=0
    G:I  entered values: G=45668, H=47498, I=54712  fmt "$"#,##0
[24] A="Operating costs"
[25] B="New hire IT bundles" | J:M="-"
    C  entered values: C=1700  fmt "$"#,##0.00
    D  =$C$25*4   <- as written in D25  fmt "$"#,##0
        values: D=6800
    E:F  entered values: E=0, F=0  fmt "$"#,##0
[26] B="Staff airtime" | J:M="-"
    C  entered values: C=60  fmt "$"#,##0.00
    D:F  =$C$26*12   <- as written in D26  fmt "$"#,##0
        values: D=720, E=720, F=720
[27] B="Office rent" | J:M="-"
    C  entered values: C=200  fmt "$"#,##0.00
    D  =$C$27*12*1+$C$27*6*3   <- as written in D27  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=6000
    E:F  =$C$27*12*4   <- as written in E27  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=9600, F=9600
[28] B="Operations sub-total"
    D:F,J:M  =sum(D25:D27)   <- as written in D28  fmt "$"#,##0
        values: D=13520, E=10320, F=10320, J=0, K=0, L=0, M=0
    G:I  entered values: G=97879, H=86961, I=92187  fmt "$"#,##0
[30] A="Programmatic Costs"
[31] A="Commodities"
[32] B="EA:"
[33] B="Dual HIV/syphilis rapid tests" [note] | F="-" | J:M="-"
    D  =57075   <- as written in D33  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=57075
    E  =225489   <- as written in E33  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=225489
    G:I  entered values: G=0, H=0, I=0  fmt "$"#,##0
[34] B="Benzathine penicillin procurement" [note] | J:M="-"
    C  entered values: C=11220  fmt "$"#,##0.00
    D  =3080   <- as written in D34  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=3080
    E  =8255   <- as written in E34  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: E=8255
    F  =$C$34   <- as written in F34  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=11220
    G:I  entered values: G=0, H=0, I=0  fmt "$"#,##0
[35] B="Costs from procurement, supply management, and wastage"
    D:M  =sum(D33:D34)*Assumptions!$C$65   <- as written in D35  fmt "$"#,##0
        values: D=18046.5, E=70123.2, F=3366, G=0, H=0, I=0, J=0, K=0, L=0, M=0
[37] B="Global Fund:"
[38] B="Dual HIV/syphilis rapid tests"
    D:H  =Benefits!C$11 * Assumptions!$C$62   <- as written in D38  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=36752.39867, E=65401.37276, F=116382.5958, G=118826.6303, H=121321.9895
    I:M  =Benefits!H$13 * Assumptions!$C$62   <- as written in I38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=83092.83318, J=53907.95846, K=0, L=0, M=0
[39] B="Costs from procurement, supply management, and wastage"
    D:M  =D38*Assumptions!$C$65   <- as written in D39  fmt "$"#,##0
        values: D=11025.7196, E=19620.41183, F=34914.77874, G=35647.98909, H=36396.59686, I=24927.84995, J=16172.38754, K=0, L=0, M=0
[41] A="Training and other"
[42] B="Printing (training materials, job aides, reporting tools)" [note] | J:M="-"
    C  entered values: C=10000  fmt "$"#,##0.00
    D:I  entered values: D=10000, E=10000, F=10000, G=8684, H=6616, I=2400  fmt "$"#,##0
[43] B="Health provider training and mentorship" [note] | J:M="-"
    D:I  entered values: D=110000, E=110000, F=110000, G=126653, H=100049, I=90737  fmt "$"#,##0
[44] B="Stakeholder meetings" [note] | J:M="-"
    C  entered values: C=5000  fmt "$"#,##0.00
    D:F  =$C$44   <- as written in D44  fmt "$"#,##0
        values: D=5000, E=5000, F=5000
    G:I  entered values: G=1630, H=1654, I=4904  fmt "$"#,##0
[46] A="M&E"
[47] B="Senior Manager, Monitoring and Learning (Global Staff)" | G:M="-"
    C  entered values: C=102000  fmt "$"#,##0.00
    D:E  =$C$47*0.3   <- as written in D47  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=30600, E=30600
    F  =$C$47*0.3/2+$C$47*0.15/2   <- as written in F47  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=22950
[48] B="Manager, Monitoring and Learning (Global Staff)" | G:M="-"
    C  entered values: C=80000  fmt "$"#,##0.00
    D  =C48*0.5   <- as written in D48  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: D=40000
    E  =C48*0.5   <- as written in E48  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: E=40000
    F  =C48*0.5/2+C48*0.33/2   <- as written in F48  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=33200
[49] B="Comprehensive Facility Survey Enumeration" | C="estimated" | J:M="-"
    D:I  entered values: D=30000, E=50000, F=70000, G=87839, H=7738, I=79089  fmt "$"#,##0
[50] B="M&E Flexible Funding" | J:M="-"
    C  entered values: C=0.15  fmt 0%
    D:F  =sum(D47:D49)*$C$50   <- as written in D50  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: D=15090, E=18090, F=18922.5
    G  =16707+9939   <- as written in G50  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: G=26646
    H  =23575+11251   <- as written in H50  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: H=34826
    I  =23482+8075   <- as written in I50  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: I=31557
[51] B="Quarterly Monitoring"
    G:I  entered values: G=31878, H=50135, I=52229  fmt "$"#,##0
[52] B="Contingent Funding for Direct Observation Survey" [note]
    E  =70000   <- as written in E52  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: E=70000
    F:G  =225000   <- as written in F52  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=225000, G=225000
[54] B="Programmatic costs covered by EA sub-total"
    D:F,J:M  =sum(D33:D50)-sum(D38:D39)   <- as written in D54  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=318891.5, E=567557.2, F=284658.5, J=0, K=0, L=0, M=0
    G:I  =sum(G33:G51)-sum(G38:G39)   <- as written in G54  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: G=283330, H=201018, I=260916
[56] A="Fringe costs"
[57] B="Regional F&A support" | J:M="-"
    D:I  entered values: D=32731, E=53440, F=31703, G=82952, H=108071, I=112305  fmt "$"#,##0
[58] B="IDC (@ 18% for Y1-3, @ 20% for Y4-6)" [note] | J:M="-"
    D:F  =(D17+D22+D28+D54+D57)*0.18   <- as written in D58  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=119428.65, E=178284.096, F=116182.17
    G:I  =(G17+G22+G28+G54+G57)*0.2   <- as written in G58  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=191457.4, H=177316.6, I=202569.2
[60] A="Total costs"
[61] B="Excluding funds for direct observation survey"
[62] B="Total costs to EA"
    D:F  entered values: D=429925, E=848407, F=795505  fmt "$"#,##0
    G  =sum(G17,G22,G28,G54,G57,G58)+51861   <- as written in G62  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=1200605.4
    H:M  =sum(H17,H22,H28,H54,H57,H58)   <- as written in H62  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=1063899.6, I=1215415.2, J=0, K=0, L=0, M=0
[63] B="Total costs to EA over 5 years, excluding contingency fund"
    D  =sum(D62:M62)   <- as written in D63  fmt "$"#,##0
        values: D=5553757.2
[64] B="Total costs to EA over 5 years, including contingency fund" [note]
    D  =D63+387408   <- as written in D64  fmt "$"#,##0
        values: D=5941165.2
[65] B="Total costs to Global Fund"
    D  =sum(D38:M39)   <- as written in D65  fmt "$"#,##0
        values: D=774391.5123
[66] B="Total costs to Evidence Action and the Global Fund"
    D  =sum(D64,D65)   <- as written in D66  fmt "$"#,##0
        values: D=6715556.712
[68] B="Including funds for direct observation survey"
[69] B="Total costs to EA"
    D:M  =sum(D17,D22,D28,D52,D54,D57,D58)   <- as written in D69  fmt "$"#,##0
        values: D=782921.15, E=1238751.296, F=986638.67, G=1373744.4, H=1063899.6, I=1215415.2, J=0, K=0, L=0, M=0
[70] B="Total costs to EA over 5 years, excluding contingency fund"
    D  =sum(D69:M69)   <- as written in D70  fmt "$"#,##0
        values: D=6661370.316
[71] B="Total costs to EA over 5 years, including contingency fund" [note]
    D  =D70+387408   <- as written in D71  fmt "$"#,##0
        values: D=7048778.316
[72] B="Total costs to Evidence Action and the Global Fund"
    D  =sum(D65,D71)   <- as written in D72  fmt "$"#,##0
        values: D=7823169.828
```
