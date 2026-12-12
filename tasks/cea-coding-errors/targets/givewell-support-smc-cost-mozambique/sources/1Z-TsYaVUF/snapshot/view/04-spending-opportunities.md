# Spending opportunities

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Description" [note] | B="Location" | C="Year" [note] | D="Priority level" [note] | E="Line item cost" | F="Allocation of above-country costs" [note] | G="Allocation of research costs" [note] | H="Allocation of external relations costs" [note] | I="Allocation of digital costs" [note] | J="Overheads" | K="Total cost" | L="Expected allocation of funding" | M="Remaining funding" | N="Funding gap"
[2] A="Maintain 2023 scale" | B="Nigeria" | P="Inputs"
    C:D  entered values: C=2024, D=1
    E  =Maintenance!E20   <- as written in E2  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=34336013.62
    F  =$E2/sumif($C$2:$C$33,$C2,$E$2:$E$33)*index($R$4:$R$6,match($C2,$Q$4:$Q$6))   <- as written in F2  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=605520.375
    G  =$E2/sumif($C$2:$C$33,$C2,$E$2:$E$33)*index($R$7:$R$9,match($C2,$Q$7:$Q$9))   <- as written in G2  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=2087287.616
    H  =$E2/sumif($C$2:$C$33,$C2,$E$2:$E$33)*index($R$10:$R$12,match($C2,$Q$10:$Q$12))   <- as written in H2  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=173005.8214
    I  =$E2/sumif($C$2:$C$33,$C2,$E$2:$E$33)*index($R$13:$R$15,match($C2,$Q$13:$Q$15))   <- as written in I2  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=255163.8583
    J  =sum(E2:I2)*$R$3   <- as written in J2  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=4494838.955
    K  =sum(E2:J2)   <- as written in K2  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=41951830.25
    L  =if(K2<'Available and expected funding'!B30,K2,'Available and expected funding'!B30)   <- as written in L2  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=41951830.25
    M  ='Available and expected funding'!B30-L2   <- as written in M2  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=84608215.58
    N  =K2-L2   <- as written in N2  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: N=0
[3] B="Burkina Faso" | P="Overhead rate"
    C:D  entered values: C=2024, D=1
    E  =Maintenance!E17   <- as written in E3  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=9162223.13
    F  =$E3/sumif($C$2:$C$33,$C3,$E$2:$E$33)*index($R$4:$R$6,match($C3,$Q$4:$Q$6))   <- as written in F3  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=161577.079
    G  =$E3/sumif($C$2:$C$33,$C3,$E$2:$E$33)*index($R$7:$R$9,match($C3,$Q$7:$Q$9))   <- as written in G3  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=556971.9038
    H  =$E3/sumif($C$2:$C$33,$C3,$E$2:$E$33)*index($R$10:$R$12,match($C3,$Q$10:$Q$12))   <- as written in H3  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=46164.87972
    I  =$E3/sumif($C$2:$C$33,$C3,$E$2:$E$33)*index($R$13:$R$15,match($C3,$Q$13:$Q$15))   <- as written in I3  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=68087.93328
    J  =sum(E3:I3)*$R$3   <- as written in J3  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=1199402.991
    K  =sum(E3:J3)   <- as written in K3  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=11194427.92
    L  =if(K3<M2,K3,M2)   <- as written in L3  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=11194427.92
    M  =M2-L3   <- as written in M3  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=73413787.66
    N  =K3-L3   <- as written in N3  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: N=0
    R  entered values: R=0.12  fmt 0.0%
    O,Q  EMPTY (no value, no formula)
[4] B="Chad" | P="Above-country costs"
    C:D,Q  entered values: C=2024, D=1, Q=2024
    E  =Maintenance!E18   <- as written in E4  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=2794385.632
    F  =$E4/sumif($C$2:$C$33,$C4,$E$2:$E$33)*index($R$4:$R$6,match($C4,$Q$4:$Q$6))   <- as written in F4  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=49279.3792
    G  =$E4/sumif($C$2:$C$33,$C4,$E$2:$E$33)*index($R$7:$R$9,match($C4,$Q$7:$Q$9))   <- as written in G4  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=169870.8122
    H  =$E4/sumif($C$2:$C$33,$C4,$E$2:$E$33)*index($R$10:$R$12,match($C4,$Q$10:$Q$12))   <- as written in H4  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=14079.82263
    I  =$E4/sumif($C$2:$C$33,$C4,$E$2:$E$33)*index($R$13:$R$15,match($C4,$Q$13:$Q$15))   <- as written in I4  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=20766.13282
    J  =sum(E4:I4)*$R$3   <- as written in J4  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=365805.8134
    K  =sum(E4:J4)   <- as written in K4  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=3414187.592
    L  =if(K4<M3,K4,M3)   <- as written in L4  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: L=3414187.592
    M  =M3-L4   <- as written in M4  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: M=69999600.07
    N  =K4-L4   <- as written in N4  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: N=0
    R  ='Source 2023-26 projections (202'!G$13   <- as written in R4  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=1186532.409
    O  EMPTY (no value, no formula)
[5] B="Mozambique"
    C:D,Q  entered values: C=2024, D=1, Q=2025
    E  =Maintenance!E19   <- as written in E5  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=11928449.56
    F  =$E5/sumif($C$2:$C$33,$C5,$E$2:$E$33)*index($R$4:$R$6,match($C5,$Q$4:$Q$6))   <- as written in F5  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=210359.8668
    G  =$E5/sumif($C$2:$C$33,$C5,$E$2:$E$33)*index($R$7:$R$9,match($C5,$Q$7:$Q$9))   <- as written in G5  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=725130.9171
    H  =$E5/sumif($C$2:$C$33,$C5,$E$2:$E$33)*index($R$10:$R$12,match($C5,$Q$10:$Q$12))   <- as written in H5  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=60102.81909
    I  =$E5/sumif($C$2:$C$33,$C5,$E$2:$E$33)*index($R$13:$R$15,match($C5,$Q$13:$Q$15))   <- as written in I5  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=88644.80446
    J  =sum(E5:I5)*$R$3   <- as written in J5  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=1561522.556
    K  =sum(E5:J5)   <- as written in K5  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=14574210.53
    L  entered values: L=0  fmt "$"#,##0
    M  =M4-L5   <- as written in M5  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: M=69999600.07
    N  =K5-L5   <- as written in N5  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: N=14574210.53
    R  ='Source 2023-26 projections (202'!I$13   <- as written in R5  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: R=1377585.904
    O:P  EMPTY (no value, no formula)
[6] B="Togo"
    C:D,Q  entered values: C=2024, D=1, Q=2026
    E  =Maintenance!E21   <- as written in E6  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=1415919.124
    F  =$E6/sumif($C$2:$C$33,$C6,$E$2:$E$33)*index($R$4:$R$6,match($C6,$Q$4:$Q$6))   <- as written in F6  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=24969.93064
    G  =$E6/sumif($C$2:$C$33,$C6,$E$2:$E$33)*index($R$7:$R$9,match($C6,$Q$7:$Q$9))   <- as written in G6  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=86073.77911
    H  =$E6/sumif($C$2:$C$33,$C6,$E$2:$E$33)*index($R$10:$R$12,match($C6,$Q$10:$Q$12))   <- as written in H6  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=7134.265898
    I  =$E6/sumif($C$2:$C$33,$C6,$E$2:$E$33)*index($R$13:$R$15,match($C6,$Q$13:$Q$15))   <- as written in I6  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=10522.22866
    J  =sum(E6:I6)*$R$3   <- as written in J6  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=185354.3193
    K  =sum(E6:J6)   <- as written in K6  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=1729973.647
    L  =if(K6<M5,K6,M5)   <- as written in L6  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: L=1729973.647
    M  =M5-L6   <- as written in M6  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: M=68269626.42
    N  =K6-L6   <- as written in N6  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: N=0
    R  ='Source 2023-26 projections (202'!K$13   <- as written in R6  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=1484581.738
    O:P  EMPTY (no value, no formula)
[7] B="Uganda" | P="Research costs" [note]
    C:D,Q  entered values: C=2024, D=1, Q=2024
    E  =Maintenance!E22   <- as written in E7  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=1399902.064
    F  =$E7/sumif($C$2:$C$33,$C7,$E$2:$E$33)*index($R$4:$R$6,match($C7,$Q$4:$Q$6))   <- as written in F7  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=24687.46757
    G  =$E7/sumif($C$2:$C$33,$C7,$E$2:$E$33)*index($R$7:$R$9,match($C7,$Q$7:$Q$9))   <- as written in G7  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=85100.10142
    H  =$E7/sumif($C$2:$C$33,$C7,$E$2:$E$33)*index($R$10:$R$12,match($C7,$Q$10:$Q$12))   <- as written in H7  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=7053.562162
    I  =$E7/sumif($C$2:$C$33,$C7,$E$2:$E$33)*index($R$13:$R$15,match($C7,$Q$13:$Q$15))   <- as written in I7  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=10403.19985
    J  =sum(E7:I7)*$R$3   <- as written in J7  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=183257.5674
    K  =sum(E7:J7)   <- as written in K7  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=1710403.962
    L  entered values: L=0  fmt "$"#,##0
    M  =M6-L7   <- as written in M7  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: M=68269626.42
    N  =K7-L7   <- as written in N7  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: N=1710403.962
    R  ='Source 2023-26 projections (202'!G15+'Source 2023-26 projections (202'!G11   <- as written in R7  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: R=4090092.598
    O  EMPTY (no value, no formula)
[8] B="South Sudan"
    C:D,Q  entered values: C=2024, D=1, Q=2025
    E  =Maintenance!E23   <- as written in E8  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=986995.3056
    F  =$E8/sumif($C$2:$C$33,$C8,$E$2:$E$33)*index($R$4:$R$6,match($C8,$Q$4:$Q$6))   <- as written in F8  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=17405.79947
    G  =$E8/sumif($C$2:$C$33,$C8,$E$2:$E$33)*index($R$7:$R$9,match($C8,$Q$7:$Q$9))   <- as written in G8  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=59999.48337
    H  =$E8/sumif($C$2:$C$33,$C8,$E$2:$E$33)*index($R$10:$R$12,match($C8,$Q$10:$Q$12))   <- as written in H8  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=4973.085562
    I  =$E8/sumif($C$2:$C$33,$C8,$E$2:$E$33)*index($R$13:$R$15,match($C8,$Q$13:$Q$15))   <- as written in I8  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=7334.73411
    J  =sum(E8:I8)*$R$3   <- as written in J8  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=129205.009
    K  =sum(E8:J8)   <- as written in K8  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=1205913.417
    L  =if(K8<M7,K8,M7)   <- as written in L8  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: L=1205913.417
    M  =M7-L8   <- as written in M8  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: M=67063713
    N  =K8-L8   <- as written in N8  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: N=0
    R  ='Source 2023-26 projections (202'!I15+'Source 2023-26 projections (202'!I11   <- as written in R8  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=4285959.725
    O:P  EMPTY (no value, no formula)
[9] B="Nigeria - 2 LGAs in Bauchi"
    C:D,Q  entered values: C=2024, D=1, Q=2026
    E  =Maintenance!E24   <- as written in E9  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=0
    F  =$E9/sumif($C$2:$C$33,$C9,$E$2:$E$33)*index($R$4:$R$6,match($C9,$Q$4:$Q$6))   <- as written in F9  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=0
    G  =$E9/sumif($C$2:$C$33,$C9,$E$2:$E$33)*index($R$7:$R$9,match($C9,$Q$7:$Q$9))   <- as written in G9  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=0
    H  =$E9/sumif($C$2:$C$33,$C9,$E$2:$E$33)*index($R$10:$R$12,match($C9,$Q$10:$Q$12))   <- as written in H9  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=0
    I  =$E9/sumif($C$2:$C$33,$C9,$E$2:$E$33)*index($R$13:$R$15,match($C9,$Q$13:$Q$15))   <- as written in I9  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=0
    J  =sum(E9:I9)*$R$3   <- as written in J9  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=0
    K  =sum(E9:J9)   <- as written in K9  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=0
    L  entered values: L=0  fmt "$"#,##0
    M  =M8-L9   <- as written in M9  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: M=67063713
    N  =K9-L9   <- as written in N9  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: N=0
    R  ='Source 2023-26 projections (202'!K15   <- as written in R9  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: R=4241662.108
    O:P  EMPTY (no value, no formula)
[10] B="Nigeria" | P="External relations costs"
    C:D,Q  entered values: C=2025, D=1, Q=2024
    E  =Maintenance!F20   <- as written in E10  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=37948402.86
    F  =$E10/sumif($C$2:$C$33,$C10,$E$2:$E$33)*index($R$4:$R$6,match($C10,$Q$4:$Q$6))   <- as written in F10  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=675877.4747
    G  =$E10/sumif($C$2:$C$33,$C10,$E$2:$E$33)*index($R$7:$R$9,match($C10,$Q$7:$Q$9))   <- as written in G10  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=2102797.094
    H  =$E10/sumif($C$2:$C$33,$C10,$E$2:$E$33)*index($R$10:$R$12,match($C10,$Q$10:$Q$12))   <- as written in H10  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=193107.8499
    I  =$E10/sumif($C$2:$C$33,$C10,$E$2:$E$33)*index($R$13:$R$15,match($C10,$Q$13:$Q$15))   <- as written in I10  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=386215.6998
    J  =sum(E10:I10)*$R$3   <- as written in J10  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=4956768.118
    K  =sum(E10:J10)   <- as written in K10  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=46263169.1
    L  =if(K10<M8,K10,M8)   <- as written in L10  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: L=46263169.1
    M  =M9-L10   <- as written in M10  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: M=20800543.9
    N  =K10-L10   <- as written in N10  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: N=0
    R  ='Source 2023-26 projections (202'!G16   <- as written in R10  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=339009.2598
    O  EMPTY (no value, no formula)
[11] B="Burkina Faso"
    C:D,Q  entered values: C=2025, D=1, Q=2025
    E  =Maintenance!F17   <- as written in E11  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=9262377.795
    F  =$E11/sumif($C$2:$C$33,$C11,$E$2:$E$33)*index($R$4:$R$6,match($C11,$Q$4:$Q$6))   <- as written in F11  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=164966.9562
    G  =$E11/sumif($C$2:$C$33,$C11,$E$2:$E$33)*index($R$7:$R$9,match($C11,$Q$7:$Q$9))   <- as written in G11  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=513246.9259
    H  =$E11/sumif($C$2:$C$33,$C11,$E$2:$E$33)*index($R$10:$R$12,match($C11,$Q$10:$Q$12))   <- as written in H11  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=47133.41606
    I  =$E11/sumif($C$2:$C$33,$C11,$E$2:$E$33)*index($R$13:$R$15,match($C11,$Q$13:$Q$15))   <- as written in I11  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=94266.83212
    J  =sum(E11:I11)*$R$3   <- as written in J11  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=1209839.031
    K  =sum(E11:J11)   <- as written in K11  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=11291830.96
    L  =if(K11<M10,K11,M10)   <- as written in L11  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: L=11291830.96
    M  =M10-L11   <- as written in M11  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: M=9508712.944
    N  =K11-L11   <- as written in N11  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: N=0
    R  ='Source 2023-26 projections (202'!I16   <- as written in R11  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=393595.9725
    O:P  EMPTY (no value, no formula)
[12] B="Chad"
    C:D,Q  entered values: C=2025, D=1, Q=2026
    E  =Maintenance!F18   <- as written in E12  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=1862923.754
    F  =$E12/sumif($C$2:$C$33,$C12,$E$2:$E$33)*index($R$4:$R$6,match($C12,$Q$4:$Q$6))   <- as written in F12  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=33179.47812
    G  =$E12/sumif($C$2:$C$33,$C12,$E$2:$E$33)*index($R$7:$R$9,match($C12,$Q$7:$Q$9))   <- as written in G12  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=103228.3406
    H  =$E12/sumif($C$2:$C$33,$C12,$E$2:$E$33)*index($R$10:$R$12,match($C12,$Q$10:$Q$12))   <- as written in H12  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=9479.850892
    I  =$E12/sumif($C$2:$C$33,$C12,$E$2:$E$33)*index($R$13:$R$15,match($C12,$Q$13:$Q$15))   <- as written in I12  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=18959.70178
    J  =sum(E12:I12)*$R$3   <- as written in J12  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=243332.5351
    K  =sum(E12:J12)   <- as written in K12  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=2271103.661
    L  =if(K12<M11,K12,M11)   <- as written in L12  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: L=2271103.661
    M  =M11-L12   <- as written in M12  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: M=7237609.283
    N  =K12-L12   <- as written in N12  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: N=0
    R  ='Source 2023-26 projections (202'!K16   <- as written in R12  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=424166.2108
    O:P  EMPTY (no value, no formula)
[13] B="Mozambique" | P="Digital"
    C:D,Q  entered values: C=2025, D=1, Q=2024
    E  =Maintenance!F19   <- as written in E13  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=10456507.29
    F  =$E13/sumif($C$2:$C$33,$C13,$E$2:$E$33)*index($R$4:$R$6,match($C13,$Q$4:$Q$6))   <- as written in F13  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=186234.9191
    G  =$E13/sumif($C$2:$C$33,$C13,$E$2:$E$33)*index($R$7:$R$9,match($C13,$Q$7:$Q$9))   <- as written in G13  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=579416.0354
    H  =$E13/sumif($C$2:$C$33,$C13,$E$2:$E$33)*index($R$10:$R$12,match($C13,$Q$10:$Q$12))   <- as written in H13  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=53209.97689
    I  =$E13/sumif($C$2:$C$33,$C13,$E$2:$E$33)*index($R$13:$R$15,match($C13,$Q$13:$Q$15))   <- as written in I13  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=106419.9538
    J  =sum(E13:I13)*$R$3   <- as written in J13  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=1365814.58
    K  =sum(E13:J13)   <- as written in K13  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=12747602.75
    L  entered values: L=0  fmt "$"#,##0
    M  =M12-L13   <- as written in M13  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: M=7237609.283
    N  =K13-L13   <- as written in N13  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: N=12747602.75
    R  ='Source 2023-26 projections (202'!G14   <- as written in R13  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: R=500000
    O  EMPTY (no value, no formula)
[14] B="Togo"
    C:D,Q  entered values: C=2025, D=1, Q=2025
    E  =Maintenance!F21   <- as written in E14  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=1702394.96
    F  =$E14/sumif($C$2:$C$33,$C14,$E$2:$E$33)*index($R$4:$R$6,match($C14,$Q$4:$Q$6))   <- as written in F14  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=30320.39084
    G  =$E14/sumif($C$2:$C$33,$C14,$E$2:$E$33)*index($R$7:$R$9,match($C14,$Q$7:$Q$9))   <- as written in G14  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=94333.11827
    H  =$E14/sumif($C$2:$C$33,$C14,$E$2:$E$33)*index($R$10:$R$12,match($C14,$Q$10:$Q$12))   <- as written in H14  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=8662.968812
    I  =$E14/sumif($C$2:$C$33,$C14,$E$2:$E$33)*index($R$13:$R$15,match($C14,$Q$13:$Q$15))   <- as written in I14  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=17325.93762
    J  =sum(E14:I14)*$R$3   <- as written in J14  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=222364.4851
    K  =sum(E14:J14)   <- as written in K14  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=2075401.861
    L  =if(K14<M13,K14,M13)   <- as written in L14  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: L=2075401.861
    M  =M13-L14   <- as written in M14  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: M=5162207.422
    N  =K14-L14   <- as written in N14  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: N=0
    R  ='Source 2023-26 projections (202'!I14   <- as written in R14  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=787191.945
    O:P  EMPTY (no value, no formula)
[15] B="Uganda"
    C:D,Q  entered values: C=2025, D=1, Q=2026
    E  =Maintenance!F22   <- as written in E15  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=1086673.977
    F  =$E15/sumif($C$2:$C$33,$C15,$E$2:$E$33)*index($R$4:$R$6,match($C15,$Q$4:$Q$6))   <- as written in F15  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=19354.13372
    G  =$E15/sumif($C$2:$C$33,$C15,$E$2:$E$33)*index($R$7:$R$9,match($C15,$Q$7:$Q$9))   <- as written in G15  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=60214.78399
    H  =$E15/sumif($C$2:$C$33,$C15,$E$2:$E$33)*index($R$10:$R$12,match($C15,$Q$10:$Q$12))   <- as written in H15  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=5529.752491
    I  =$E15/sumif($C$2:$C$33,$C15,$E$2:$E$33)*index($R$13:$R$15,match($C15,$Q$13:$Q$15))   <- as written in I15  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=11059.50498
    J  =sum(E15:I15)*$R$3   <- as written in J15  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=141939.8583
    K  =sum(E15:J15)   <- as written in K15  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=1324772.011
    L  entered values: L=0  fmt "$"#,##0
    M  =M14-L15   <- as written in M15  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: M=5162207.422
    N  =K15-L15   <- as written in N15  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: N=1324772.011
    R  ='Source 2023-26 projections (202'!K14   <- as written in R15  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: R=848332.4216
    O:P  EMPTY (no value, no formula)
[16] B="South Sudan"
    C:D  entered values: C=2025, D=1
    E  =Maintenance!F23   <- as written in E16  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=609963.0989
    F  =$E16/sumif($C$2:$C$33,$C16,$E$2:$E$33)*index($R$4:$R$6,match($C16,$Q$4:$Q$6))   <- as written in F16  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=10863.70671
    G  =$E16/sumif($C$2:$C$33,$C16,$E$2:$E$33)*index($R$7:$R$9,match($C16,$Q$7:$Q$9))   <- as written in G16  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=33799.27836
    H  =$E16/sumif($C$2:$C$33,$C16,$E$2:$E$33)*index($R$10:$R$12,match($C16,$Q$10:$Q$12))   <- as written in H16  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=3103.916203
    I  =$E16/sumif($C$2:$C$33,$C16,$E$2:$E$33)*index($R$13:$R$15,match($C16,$Q$13:$Q$15))   <- as written in I16  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=6207.832407
    J  =sum(E16:I16)*$R$3   <- as written in J16  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=79672.53991
    K  =sum(E16:J16)   <- as written in K16  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: K=743610.3725
    L  entered values: L=0  fmt "$"#,##0
    M  =M15-L16   <- as written in M16  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: M=5162207.422
    N  =K16-L16   <- as written in N16  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: N=743610.3725
[17] B="Nigeria - 2 LGAs in Bauchi" | P="Checks on totals"
    C:D  entered values: C=2025, D=1
    E  =Maintenance!F24   <- as written in E17  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=1287683.286
    F  =$E17/sumif($C$2:$C$33,$C17,$E$2:$E$33)*index($R$4:$R$6,match($C17,$Q$4:$Q$6))   <- as written in F17  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=22934.19649
    G  =$E17/sumif($C$2:$C$33,$C17,$E$2:$E$33)*index($R$7:$R$9,match($C17,$Q$7:$Q$9))   <- as written in G17  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=71353.11286
    H  =$E17/sumif($C$2:$C$33,$C17,$E$2:$E$33)*index($R$10:$R$12,match($C17,$Q$10:$Q$12))   <- as written in H17  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=6552.627568
    I  =$E17/sumif($C$2:$C$33,$C17,$E$2:$E$33)*index($R$13:$R$15,match($C17,$Q$13:$Q$15))   <- as written in I17  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=13105.25514
    J  =sum(E17:I17)*$R$3   <- as written in J17  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=168195.4174
    K  =sum(E17:J17)   <- as written in K17  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=1569823.896
    L  =if(K17<M16,K17,M16)   <- as written in L17  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=1569823.896
    M  =M16-L17   <- as written in M17  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=3592383.527
    N  =K17-L17   <- as written in N17  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: N=0
[18] B="Nigeria" | P="2024 spending opportunities"
    C:D  entered values: C=2026, D=1
    E  =Maintenance!G20   <- as written in E18  (pattern 1 of 12 in this row)  fmt "$"#,##0
        values: E=41904144.38
    F  =$E18/sumif($C$2:$C$33,$C18,$E$2:$E$33)*index($R$4:$R$6,match($C18,$Q$4:$Q$6))   <- as written in F18  (pattern 2 of 12 in this row)  fmt "$"#,##0
        values: F=782873.1622
    G  =$E18/sumif($C$2:$C$33,$C18,$E$2:$E$33)*index($R$7:$R$9,match($C18,$Q$7:$Q$9))   <- as written in G18  (pattern 3 of 12 in this row)  fmt "$"#,##0
        values: G=2236780.463
    H  =$E18/sumif($C$2:$C$33,$C18,$E$2:$E$33)*index($R$10:$R$12,match($C18,$Q$10:$Q$12))   <- as written in H18  (pattern 4 of 12 in this row)  fmt "$"#,##0
        values: H=223678.0463
    I  =$E18/sumif($C$2:$C$33,$C18,$E$2:$E$33)*index($R$13:$R$15,match($C18,$Q$13:$Q$15))   <- as written in I18  (pattern 5 of 12 in this row)  fmt "$"#,##0
        values: I=447356.0927
    J  =sum(E18:I18)*$R$3   <- as written in J18  (pattern 6 of 12 in this row)  fmt "$"#,##0
        values: J=5471379.857
    K  =sum(E18:J18)   <- as written in K18  (pattern 7 of 12 in this row)  fmt "$"#,##0
        values: K=51066212
    L  =((K18/(K$18+K$19+K$22))*M$17)+'Available and expected funding'!B23   <- as written in L18  (pattern 8 of 12 in this row)  fmt "$"#,##0
        values: L=9197553.304
    M  =M17 - ((K18/(K$18+K$19+K$22))*M$17)   <- as written in M18  (pattern 9 of 12 in this row)  fmt "$"#,##0
        values: M=787652.493
    N  =K18-L18   <- as written in N18  (pattern 10 of 12 in this row)  fmt "$"#,##0
        values: N=41868658.7
    Q  =('Source 2023-26 projections (202'!G19-'Source 2023-26 projections (202'!G18-'Source 2023-26 projections (202'!G6+Maintenance!I7)*(1+$R$3)   <- as written in Q18  (pattern 11 of 12 in this row)  fmt "$"#,##0
        values: Q=82205666.84
    R  =IF(abs(K37-Q18)<1,"Yes","Off by "&text(abs(K37-Q18),"0,000"))   <- as written in R18  (pattern 12 of 12 in this row)  fmt "$"#,##0
        values: R=Yes
    O  EMPTY (no value, no formula)
[19] B="Burkina Faso" | P="2025 spending opportunities"
    C:D  entered values: C=2026, D=1
    E  =Maintenance!G17   <- as written in E19  (pattern 1 of 12 in this row)  fmt "$"#,##0
        values: E=9988085.095
    F  =$E19/sumif($C$2:$C$33,$C19,$E$2:$E$33)*index($R$4:$R$6,match($C19,$Q$4:$Q$6))   <- as written in F19  (pattern 2 of 12 in this row)  fmt "$"#,##0
        values: F=186602.1578
    G  =$E19/sumif($C$2:$C$33,$C19,$E$2:$E$33)*index($R$7:$R$9,match($C19,$Q$7:$Q$9))   <- as written in G19  (pattern 3 of 12 in this row)  fmt "$"#,##0
        values: G=533149.0223
    H  =$E19/sumif($C$2:$C$33,$C19,$E$2:$E$33)*index($R$10:$R$12,match($C19,$Q$10:$Q$12))   <- as written in H19  (pattern 4 of 12 in this row)  fmt "$"#,##0
        values: H=53314.90223
    I  =$E19/sumif($C$2:$C$33,$C19,$E$2:$E$33)*index($R$13:$R$15,match($C19,$Q$13:$Q$15))   <- as written in I19  (pattern 5 of 12 in this row)  fmt "$"#,##0
        values: I=106629.8045
    J  =sum(E19:I19)*$R$3   <- as written in J19  (pattern 6 of 12 in this row)  fmt "$"#,##0
        values: J=1304133.718
    K  =sum(E19:J19)   <- as written in K19  (pattern 7 of 12 in this row)  fmt "$"#,##0
        values: K=12171914.7
    L  =(K19/(K$18+K$19+K$22))*M$17   <- as written in L19  (pattern 8 of 12 in this row)  fmt "$"#,##0
        values: L=668523.189
    M  =M18-L19   <- as written in M19  (pattern 9 of 12 in this row)  fmt "$"#,##0
        values: M=119129.304
    N  =K19-L19   <- as written in N19  (pattern 10 of 12 in this row)  fmt "$"#,##0
        values: N=11503391.51
    Q  =('Source 2023-26 projections (202'!I19-'Source 2023-26 projections (202'!I18-'Source 2023-26 projections (202'!I6+Maintenance!J7)*(1+$R$3)   <- as written in Q19  (pattern 11 of 12 in this row)  fmt "$"#,##0
        values: Q=94294442.42
    R  =IF(abs(K38-Q19)<1,"Yes","Off by "&text(abs(K38-Q19),"0,000"))   <- as written in R19  (pattern 12 of 12 in this row)  fmt "$"#,##0
        values: R=Yes
    O  EMPTY (no value, no formula)
[20] B="Chad" | P="2026 spending opportunities"
    C:D  entered values: C=2026, D=1
    E  =Maintenance!G18   <- as written in E20  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=0
    F  =$E20/sumif($C$2:$C$33,$C20,$E$2:$E$33)*index($R$4:$R$6,match($C20,$Q$4:$Q$6))   <- as written in F20  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=0
    G  =$E20/sumif($C$2:$C$33,$C20,$E$2:$E$33)*index($R$7:$R$9,match($C20,$Q$7:$Q$9))   <- as written in G20  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=0
    H  =$E20/sumif($C$2:$C$33,$C20,$E$2:$E$33)*index($R$10:$R$12,match($C20,$Q$10:$Q$12))   <- as written in H20  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=0
    I  =$E20/sumif($C$2:$C$33,$C20,$E$2:$E$33)*index($R$13:$R$15,match($C20,$Q$13:$Q$15))   <- as written in I20  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=0
    J  =sum(E20:I20)*$R$3   <- as written in J20  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=0
    K  =sum(E20:J20)   <- as written in K20  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=0
    L  entered values: L=0  fmt "$"#,##0
    M  =M19-L20   <- as written in M20  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: M=119129.304
    N  =K20-L20   <- as written in N20  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: N=0
    Q  =('Source 2023-26 projections (202'!K19-'Source 2023-26 projections (202'!K18-'Source 2023-26 projections (202'!K6+Maintenance!K7)*(1+$R$3)   <- as written in Q20  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: Q=96838120.68
    R  =IF(abs(K39-Q20)<1,"Yes","Off by "&text(abs(K39-Q20),"0,000"))   <- as written in R20  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=Yes
    O  EMPTY (no value, no formula)
[21] B="Mozambique" | P="Available and expected funding (year 1)" | R="-"
    C:D  entered values: C=2026, D=1
    E  =Maintenance!G19   <- as written in E21  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=4840733.995
    F  =$E21/sumif($C$2:$C$33,$C21,$E$2:$E$33)*index($R$4:$R$6,match($C21,$Q$4:$Q$6))   <- as written in F21  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=90436.89559
    G  =$E21/sumif($C$2:$C$33,$C21,$E$2:$E$33)*index($R$7:$R$9,match($C21,$Q$7:$Q$9))   <- as written in G21  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=258391.1303
    H  =$E21/sumif($C$2:$C$33,$C21,$E$2:$E$33)*index($R$10:$R$12,match($C21,$Q$10:$Q$12))   <- as written in H21  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=25839.11303
    I  =$E21/sumif($C$2:$C$33,$C21,$E$2:$E$33)*index($R$13:$R$15,match($C21,$Q$13:$Q$15))   <- as written in I21  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=51678.22605
    J  =sum(E21:I21)*$R$3   <- as written in J21  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=632049.5232
    K  =sum(E21:J21)   <- as written in K21  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=5899128.883
    L  entered values: L=0  fmt "$"#,##0
    M  =M20-L21   <- as written in M21  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: M=119129.304
    N  =K21-L21   <- as written in N21  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: N=5899128.883
    Q  ='Available and expected funding'!B26   <- as written in Q21  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=132952868.1
    O  EMPTY (no value, no formula)
[22] B="Togo" | P="Available and expected funding (year 2)" | R="-"
    C:D  entered values: C=2026, D=1
    E  =Maintenance!G21   <- as written in E22  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=1779853.931
    F  =$E22/sumif($C$2:$C$33,$C22,$E$2:$E$33)*index($R$4:$R$6,match($C22,$Q$4:$Q$6))   <- as written in F22  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=33252.07795
    G  =$E22/sumif($C$2:$C$33,$C22,$E$2:$E$33)*index($R$7:$R$9,match($C22,$Q$7:$Q$9))   <- as written in G22  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=95005.93699
    H  =$E22/sumif($C$2:$C$33,$C22,$E$2:$E$33)*index($R$10:$R$12,match($C22,$Q$10:$Q$12))   <- as written in H22  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=9500.593699
    I  =$E22/sumif($C$2:$C$33,$C22,$E$2:$E$33)*index($R$13:$R$15,match($C22,$Q$13:$Q$15))   <- as written in I22  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=19001.1874
    J  =sum(E22:I22)*$R$3   <- as written in J22  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=232393.6472
    K  =sum(E22:J22)   <- as written in K22  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=2169007.374
    L  =(K22/(K$18+K$19+K$22))*M$17   <- as written in L22  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: L=119129.304
    M  =M21-L22   <- as written in M22  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: M=-1.018634066e-10
    N  =K22-L22   <- as written in N22  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: N=2049878.07
    Q  ='Available and expected funding'!B27   <- as written in Q22  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: Q=0
    O  EMPTY (no value, no formula)
[23] B="Uganda" | P="Available and expected funding (year 3)" | R="-"
    C:D  entered values: C=2026, D=1
    E  =Maintenance!G22   <- as written in E23  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=1180942.945
    F  =$E23/sumif($C$2:$C$33,$C23,$E$2:$E$33)*index($R$4:$R$6,match($C23,$Q$4:$Q$6))   <- as written in F23  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=22062.93795
    G  =$E23/sumif($C$2:$C$33,$C23,$E$2:$E$33)*index($R$7:$R$9,match($C23,$Q$7:$Q$9))   <- as written in G23  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=63036.96558
    H  =$E23/sumif($C$2:$C$33,$C23,$E$2:$E$33)*index($R$10:$R$12,match($C23,$Q$10:$Q$12))   <- as written in H23  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=6303.696558
    I  =$E23/sumif($C$2:$C$33,$C23,$E$2:$E$33)*index($R$13:$R$15,match($C23,$Q$13:$Q$15))   <- as written in I23  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=12607.39312
    J  =sum(E23:I23)*$R$3   <- as written in J23  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=154194.4725
    K  =sum(E23:J23)   <- as written in K23  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=1439148.41
    L  entered values: L=0  fmt "$"#,##0
    M  =M22-L23   <- as written in M23  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: M=-1.018634066e-10
    N  =K23-L23   <- as written in N23  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: N=1439148.41
    Q  ='Available and expected funding'!B28   <- as written in Q23  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=0
    O  EMPTY (no value, no formula)
[24] B="South Sudan" | P="Total"
    C:D  entered values: C=2026, D=1
    E  =Maintenance!G23   <- as written in E24  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=471196.4939
    F  =$E24/sumif($C$2:$C$33,$C24,$E$2:$E$33)*index($R$4:$R$6,match($C24,$Q$4:$Q$6))   <- as written in F24  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=8803.117081
    G  =$E24/sumif($C$2:$C$33,$C24,$E$2:$E$33)*index($R$7:$R$9,match($C24,$Q$7:$Q$9))   <- as written in G24  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=25151.76309
    H  =$E24/sumif($C$2:$C$33,$C24,$E$2:$E$33)*index($R$10:$R$12,match($C24,$Q$10:$Q$12))   <- as written in H24  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=2515.176309
    I  =$E24/sumif($C$2:$C$33,$C24,$E$2:$E$33)*index($R$13:$R$15,match($C24,$Q$13:$Q$15))   <- as written in I24  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=5030.352618
    J  =sum(E24:I24)*$R$3   <- as written in J24  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=61523.62836
    K  =sum(E24:J24)   <- as written in K24  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=574220.5313
    L  entered values: L=0  fmt "$"#,##0
    M  =M23-L24   <- as written in M24  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: M=-1.018634066e-10
    N  =K24-L24   <- as written in N24  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: N=574220.5313
    Q  ='Available and expected funding'!B29   <- as written in Q24  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: Q=132952868.1
    R  =IF(abs(L34-Q24)<1,"Yes","No")   <- as written in R24  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=Yes
    O  EMPTY (no value, no formula)
[25] B="Nigeria - 2 LGAs in Bauchi" | P="Room for more funding"
    C:D  entered values: C=2026, D=2
    E  =Maintenance!G24   <- as written in E25  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: E=1421911.392
    F  =$E25/sumif($C$2:$C$33,$C25,$E$2:$E$33)*index($R$4:$R$6,match($C25,$Q$4:$Q$6))   <- as written in F25  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: F=26564.82513
    G  =$E25/sumif($C$2:$C$33,$C25,$E$2:$E$33)*index($R$7:$R$9,match($C25,$Q$7:$Q$9))   <- as written in G25  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: G=75899.50038
    H  =$E25/sumif($C$2:$C$33,$C25,$E$2:$E$33)*index($R$10:$R$12,match($C25,$Q$10:$Q$12))   <- as written in H25  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: H=7589.950038
    I  =$E25/sumif($C$2:$C$33,$C25,$E$2:$E$33)*index($R$13:$R$15,match($C25,$Q$13:$Q$15))   <- as written in I25  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: I=15179.90008
    J  =sum(E25:I25)*$R$3   <- as written in J25  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: J=185657.4681
    K  =sum(E25:J25)   <- as written in K25  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: K=1732803.036
    L  entered values: L=0  fmt "$"#,##0
    M  =M24-L25   <- as written in M25  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: M=-1.018634066e-10
    N  =K25-L25   <- as written in N25  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: N=1732803.036
    Q  ='Source Room for funding (2023)'!$C$6-sum('Available and expected funding'!B19:B23)   <- as written in Q25  (pattern 10 of 11 in this row)  fmt #,##0
        values: Q=140385361.8
    R  =IF(abs(N34-Q25)<1,"Yes","No")   <- as written in R25  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: R=Yes
    O  EMPTY (no value, no formula)
[26] A="Scale up within current countries" | B="Uganda" | P="Above-country costs"
    C:D  entered values: C=2024, D=2
    E  =Maintenance!E30   <- as written in E26  (pattern 1 of 12 in this row)  fmt "$"#,##0
        values: E=931152.1535
    F  =$E26/sumif($C$2:$C$33,$C26,$E$2:$E$33)*index($R$4:$R$6,match($C26,$Q$4:$Q$6))   <- as written in F26  (pattern 2 of 12 in this row)  fmt "$"#,##0
        values: F=16420.99771
    G  =$E26/sumif($C$2:$C$33,$C26,$E$2:$E$33)*index($R$7:$R$9,match($C26,$Q$7:$Q$9))   <- as written in G26  (pattern 3 of 12 in this row)  fmt "$"#,##0
        values: G=56604.77597
    H  =$E26/sumif($C$2:$C$33,$C26,$E$2:$E$33)*index($R$10:$R$12,match($C26,$Q$10:$Q$12))   <- as written in H26  (pattern 4 of 12 in this row)  fmt "$"#,##0
        values: H=4691.713633
    I  =$E26/sumif($C$2:$C$33,$C26,$E$2:$E$33)*index($R$13:$R$15,match($C26,$Q$13:$Q$15))   <- as written in I26  (pattern 5 of 12 in this row)  fmt "$"#,##0
        values: I=6919.742599
    J  =sum(E26:I26)*$R$3   <- as written in J26  (pattern 6 of 12 in this row)  fmt "$"#,##0
        values: J=121894.726
    K  =sum(E26:J26)   <- as written in K26  (pattern 7 of 12 in this row)  fmt "$"#,##0
        values: K=1137684.109
    L  =if(K26<M25,K26,M25)   <- as written in L26  (pattern 8 of 12 in this row)  fmt "$"#,##0
        values: L=-1.018634066e-10
    M  =M24-L26   <- as written in M26  (pattern 9 of 12 in this row)  fmt "$"#,##0
        values: M=0
    N  =K26-L26   <- as written in N26  (pattern 10 of 12 in this row)  fmt "$"#,##0
        values: N=1137684.109
    Q  =SUM(R4:R6)   <- as written in Q26  (pattern 11 of 12 in this row)  fmt "$"#,##0
        values: Q=4048700.051
    R  =IF(abs(F34-Q26)<1,"Yes","No")   <- as written in R26  (pattern 12 of 12 in this row)  fmt "$"#,##0
        values: R=Yes
    O  EMPTY (no value, no formula)
[27] B="Uganda" | P="Research costs"
    C:D  entered values: C=2025, D=2
    E  =Maintenance!F30   <- as written in E27  (pattern 1 of 12 in this row)  fmt "$"#,##0
        values: E=3853852.268
    F  =$E27/sumif($C$2:$C$33,$C27,$E$2:$E$33)*index($R$4:$R$6,match($C27,$Q$4:$Q$6))   <- as written in F27  (pattern 2 of 12 in this row)  fmt "$"#,##0
        values: F=68638.77639
    G  =$E27/sumif($C$2:$C$33,$C27,$E$2:$E$33)*index($R$7:$R$9,match($C27,$Q$7:$Q$9))   <- as written in G27  (pattern 3 of 12 in this row)  fmt "$"#,##0
        values: G=213549.6816
    H  =$E27/sumif($C$2:$C$33,$C27,$E$2:$E$33)*index($R$10:$R$12,match($C27,$Q$10:$Q$12))   <- as written in H27  (pattern 4 of 12 in this row)  fmt "$"#,##0
        values: H=19611.07897
    I  =$E27/sumif($C$2:$C$33,$C27,$E$2:$E$33)*index($R$13:$R$15,match($C27,$Q$13:$Q$15))   <- as written in I27  (pattern 5 of 12 in this row)  fmt "$"#,##0
        values: I=39222.15794
    J  =sum(E27:I27)*$R$3   <- as written in J27  (pattern 6 of 12 in this row)  fmt "$"#,##0
        values: J=503384.8755
    K  =sum(E27:J27)   <- as written in K27  (pattern 7 of 12 in this row)  fmt "$"#,##0
        values: K=4698258.838
    L  =if(K27<M26,K27,M26)   <- as written in L27  (pattern 8 of 12 in this row)  fmt "$"#,##0
        values: L=0
    M  =M25-L27   <- as written in M27  (pattern 9 of 12 in this row)  fmt "$"#,##0
        values: M=-1.018634066e-10
    N  =K27-L27   <- as written in N27  (pattern 10 of 12 in this row)  fmt "$"#,##0
        values: N=4698258.838
    Q  =SUM(R7:R9)   <- as written in Q27  (pattern 11 of 12 in this row)  fmt "$"#,##0
        values: Q=12617714.43
    R  =IF(abs(G34-Q27)<1,"Yes","No")   <- as written in R27  (pattern 12 of 12 in this row)  fmt "$"#,##0
        values: R=Yes
    O  EMPTY (no value, no formula)
[28] B="South Sudan" | P="Communications and advocacy costs"
    C:D  entered values: C=2025, D=2
    E  =Maintenance!F31   <- as written in E28  (pattern 1 of 12 in this row)  fmt "$"#,##0
        values: E=3882683.205
    F  =$E28/sumif($C$2:$C$33,$C28,$E$2:$E$33)*index($R$4:$R$6,match($C28,$Q$4:$Q$6))   <- as written in F28  (pattern 2 of 12 in this row)  fmt "$"#,##0
        values: F=69152.26785
    G  =$E28/sumif($C$2:$C$33,$C28,$E$2:$E$33)*index($R$7:$R$9,match($C28,$Q$7:$Q$9))   <- as written in G28  (pattern 3 of 12 in this row)  fmt "$"#,##0
        values: G=215147.2617
    H  =$E28/sumif($C$2:$C$33,$C28,$E$2:$E$33)*index($R$10:$R$12,match($C28,$Q$10:$Q$12))   <- as written in H28  (pattern 4 of 12 in this row)  fmt "$"#,##0
        values: H=19757.79081
    I  =$E28/sumif($C$2:$C$33,$C28,$E$2:$E$33)*index($R$13:$R$15,match($C28,$Q$13:$Q$15))   <- as written in I28  (pattern 5 of 12 in this row)  fmt "$"#,##0
        values: I=39515.58163
    J  =sum(E28:I28)*$R$3   <- as written in J28  (pattern 6 of 12 in this row)  fmt "$"#,##0
        values: J=507150.7328
    K  =sum(E28:J28)   <- as written in K28  (pattern 7 of 12 in this row)  fmt "$"#,##0
        values: K=4733406.839
    L  =if(K28<M27,K28,M27)   <- as written in L28  (pattern 8 of 12 in this row)  fmt "$"#,##0
        values: L=-1.018634066e-10
    M  =M26-L28   <- as written in M28  (pattern 9 of 12 in this row)  fmt "$"#,##0
        values: M=1.018634066e-10
    N  =K28-L28   <- as written in N28  (pattern 10 of 12 in this row)  fmt "$"#,##0
        values: N=4733406.839
    Q  =sum(R10:R12)   <- as written in Q28  (pattern 11 of 12 in this row)  fmt "$"#,##0
        values: Q=1156771.443
    R  =IF(abs(H34-Q28)<1,"Yes","No")   <- as written in R28  (pattern 12 of 12 in this row)  fmt "$"#,##0
        values: R=Yes
    O  EMPTY (no value, no formula)
[29] B="Uganda"
    C:D  entered values: C=2026, D=2
    E  =Maintenance!G30   <- as written in E29  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=4188173.952
    F  =$E29/sumif($C$2:$C$33,$C29,$E$2:$E$33)*index($R$4:$R$6,match($C29,$Q$4:$Q$6))   <- as written in F29  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=78245.45839
    G  =$E29/sumif($C$2:$C$33,$C29,$E$2:$E$33)*index($R$7:$R$9,match($C29,$Q$7:$Q$9))   <- as written in G29  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=223558.4525
    H  =$E29/sumif($C$2:$C$33,$C29,$E$2:$E$33)*index($R$10:$R$12,match($C29,$Q$10:$Q$12))   <- as written in H29  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=22355.84525
    I  =$E29/sumif($C$2:$C$33,$C29,$E$2:$E$33)*index($R$13:$R$15,match($C29,$Q$13:$Q$15))   <- as written in I29  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=44711.69051
    J  =sum(E29:I29)*$R$3   <- as written in J29  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=546845.4478
    K  =sum(E29:J29)   <- as written in K29  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=5103890.846
    L  =if(K29<M28,K29,M28)   <- as written in L29  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=1.018634066e-10
    M  =M27-L29   <- as written in M29  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=-2.037268132e-10
    N  =K29-L29   <- as written in N29  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: N=5103890.846
[30] B="South Sudan"
    C:D  entered values: C=2026, D=2
    E  =Maintenance!G31   <- as written in E30  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=6267772.961
    F  =$E30/sumif($C$2:$C$33,$C30,$E$2:$E$33)*index($R$4:$R$6,match($C30,$Q$4:$Q$6))   <- as written in F30  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=117097.5165
    G  =$E30/sumif($C$2:$C$33,$C30,$E$2:$E$33)*index($R$7:$R$9,match($C30,$Q$7:$Q$9))   <- as written in G30  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=334564.3329
    H  =$E30/sumif($C$2:$C$33,$C30,$E$2:$E$33)*index($R$10:$R$12,match($C30,$Q$10:$Q$12))   <- as written in H30  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=33456.43329
    I  =$E30/sumif($C$2:$C$33,$C30,$E$2:$E$33)*index($R$13:$R$15,match($C30,$Q$13:$Q$15))   <- as written in I30  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=66912.86657
    J  =sum(E30:I30)*$R$3   <- as written in J30  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=818376.4933
    K  =sum(E30:J30)   <- as written in K30  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=7638180.604
    L  =if(K30<M29,K30,M29)   <- as written in L30  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=-2.037268132e-10
    M  =M28-L30   <- as written in M30  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=3.055902198e-10
    N  =K30-L30   <- as written in N30  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: N=7638180.604
[31] A="Scale up in new countries" | B="New countries (TBD)" [note] | P="High-level spending opportunities"
    C:D  entered values: C=2024, D=3
    E  ='Source 2023-26 projections (202'!G12   <- as written in E31  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=4327241.961
    F  =$E31/sumif($C$2:$C$33,$C31,$E$2:$E$33)*index($R$4:$R$6,match($C31,$Q$4:$Q$6))   <- as written in F31  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=76311.51374
    G  =$E31/sumif($C$2:$C$33,$C31,$E$2:$E$33)*index($R$7:$R$9,match($C31,$Q$7:$Q$9))   <- as written in G31  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=263053.2087
    H  =$E31/sumif($C$2:$C$33,$C31,$E$2:$E$33)*index($R$10:$R$12,match($C31,$Q$10:$Q$12))   <- as written in H31  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=21803.28964
    I  =$E31/sumif($C$2:$C$33,$C31,$E$2:$E$33)*index($R$13:$R$15,match($C31,$Q$13:$Q$15))   <- as written in I31  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=32157.36593
    J  =sum(E31:I31)*$R$3   <- as written in J31  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=566468.0807
    K  =sum(E31:J31)   <- as written in K31  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=5287035.42
    L  =if(K31<M30,K31,M30)   <- as written in L31  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=3.055902198e-10
    M  =M29-L31   <- as written in M31  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=-5.09317033e-10
    N  =K31-L31   <- as written in N31  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: N=5287035.42
[32] B="New countries (TBD)" [note] | P="Maintain 2023 scale in Burkina Faso" | Q="2024-26"
    C:D  entered values: C=2025, D=3
    E  ='Source 2023-26 projections (202'!I12   <- as written in E32  (pattern 1 of 12 in this row)  fmt "$"#,##0
        values: E=5393670.405
    F  =$E32/sumif($C$2:$C$33,$C32,$E$2:$E$33)*index($R$4:$R$6,match($C32,$Q$4:$Q$6))   <- as written in F32  (pattern 2 of 12 in this row)  fmt "$"#,##0
        values: F=96063.60366
    G  =$E32/sumif($C$2:$C$33,$C32,$E$2:$E$33)*index($R$7:$R$9,match($C32,$Q$7:$Q$9))   <- as written in G32  (pattern 3 of 12 in this row)  fmt "$"#,##0
        values: G=298874.0921
    H  =$E32/sumif($C$2:$C$33,$C32,$E$2:$E$33)*index($R$10:$R$12,match($C32,$Q$10:$Q$12))   <- as written in H32  (pattern 4 of 12 in this row)  fmt "$"#,##0
        values: H=27446.7439
    I  =$E32/sumif($C$2:$C$33,$C32,$E$2:$E$33)*index($R$13:$R$15,match($C32,$Q$13:$Q$15))   <- as written in I32  (pattern 5 of 12 in this row)  fmt "$"#,##0
        values: I=54893.48781
    J  =sum(E32:I32)*$R$3   <- as written in J32  (pattern 6 of 12 in this row)  fmt "$"#,##0
        values: J=704513.7998
    K  =sum(E32:J32)   <- as written in K32  (pattern 7 of 12 in this row)  fmt "$"#,##0
        values: K=6575462.132
    L  =if(K32<M31,K32,M31)   <- as written in L32  (pattern 8 of 12 in this row)  fmt "$"#,##0
        values: L=-5.09317033e-10
    M  =M30-L32   <- as written in M32  (pattern 9 of 12 in this row)  fmt "$"#,##0
        values: M=8.149072528e-10
    N  =K32-L32   <- as written in N32  (pattern 10 of 12 in this row)  fmt "$"#,##0
        values: N=6575462.132
    R  ='RFMF projections'!E10   <- as written in R32  (pattern 11 of 12 in this row)  fmt "$"#,##0.0
        values: R=11.50339151
    S  =R32/sum(R$32:R$42)   <- as written in S32  (pattern 12 of 12 in this row)  fmt 0%
        values: S=0.07654141361
    O  EMPTY (no value, no formula)
[33] B="New countries (TBD)" [note] | P="Maintain 2023 scale in Mozambique" | Q="2024-26"
    C:D  entered values: C=2026, D=3
    E  ='Source 2023-26 projections (202'!K12   <- as written in E33  (pattern 1 of 12 in this row)  fmt "$"#,##0
        values: E=7421050.127
    F  =$E33/sumif($C$2:$C$33,$C33,$E$2:$E$33)*index($R$4:$R$6,match($C33,$Q$4:$Q$6))   <- as written in F33  (pattern 2 of 12 in this row)  fmt "$"#,##0
        values: F=138643.5892
    G  =$E33/sumif($C$2:$C$33,$C33,$E$2:$E$33)*index($R$7:$R$9,match($C33,$Q$7:$Q$9))   <- as written in G33  (pattern 3 of 12 in this row)  fmt "$"#,##0
        values: G=396124.5406
    H  =$E33/sumif($C$2:$C$33,$C33,$E$2:$E$33)*index($R$10:$R$12,match($C33,$Q$10:$Q$12))   <- as written in H33  (pattern 4 of 12 in this row)  fmt "$"#,##0
        values: H=39612.45406
    I  =$E33/sumif($C$2:$C$33,$C33,$E$2:$E$33)*index($R$13:$R$15,match($C33,$Q$13:$Q$15))   <- as written in I33  (pattern 5 of 12 in this row)  fmt "$"#,##0
        values: I=79224.90812
    J  =sum(E33:I33)*$R$3   <- as written in J33  (pattern 6 of 12 in this row)  fmt "$"#,##0
        values: J=968958.6743
    K  =sum(E33:J33)   <- as written in K33  (pattern 7 of 12 in this row)  fmt "$"#,##0
        values: K=9043614.293
    L  =if(K33<M32,K33,M32)   <- as written in L33  (pattern 8 of 12 in this row)  fmt "$"#,##0
        values: L=8.149072528e-10
    M  =M31-L33   <- as written in M33  (pattern 9 of 12 in this row)  fmt "$"#,##0
        values: M=-1.324224286e-09
    N  =K33-L33   <- as written in N33  (pattern 10 of 12 in this row)  fmt "$"#,##0
        values: N=9043614.293
    R  ='RFMF projections'!E12   <- as written in R33  (pattern 11 of 12 in this row)  fmt "$"#,##0.0
        values: R=33.22094216
    S  =R33/sum(R$32:R$42)   <- as written in S33  (pattern 12 of 12 in this row)  fmt 0%
        values: S=0.22104593
    O  EMPTY (no value, no formula)
[34] A="Total" | P="Maintain 2023 scale in Nigeria" | Q="2024-26"
    E:L,N  =SUM(E2:E33)   <- as written in E34  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=224093280.7, F=4048700.051, G=12617714.43, H=1156771.443, I=2135524.367, J=29286238.92, K=273338229.9, L=132952868.1, N=140385361.8
    R  ='RFMF projections'!E13   <- as written in R34  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: R=41.8686587
    S  =R34/sum(R$32:R$42)   <- as written in S34  (pattern 3 of 3 in this row)  fmt 0%
        values: S=0.2785862169
    M,O  EMPTY (no value, no formula)
[35] A="Total with overhead" | P="Maintain 2023 scale in Togo" | Q="2024-26"
    E  =E34*(1+R3)   <- as written in E35  (pattern 1 of 8 in this row)  fmt "$"#,##0
        values: E=250984474.4
    F  =F34*(1+R3)   <- as written in F35  (pattern 2 of 8 in this row)  fmt "$"#,##0
        values: F=4534544.057
    G  =G34*(1+R3)   <- as written in G35  (pattern 3 of 8 in this row)  fmt "$"#,##0
        values: G=14131840.16
    H  =H34*(1+R3)   <- as written in H35  (pattern 4 of 8 in this row)  fmt "$"#,##0
        values: H=1295584.016
    I  =I34*(1+R3)   <- as written in I35  (pattern 5 of 8 in this row)  fmt "$"#,##0
        values: I=2391787.291
    K  =sum(E35:I35)   <- as written in K35  (pattern 6 of 8 in this row)  fmt "$"#,##0
        values: K=273338229.9
    R  ='RFMF projections'!E14   <- as written in R35  (pattern 7 of 8 in this row)  fmt "$"#,##0.0
        values: R=2.04987807
    S  =R35/sum(R$32:R$42)   <- as written in S35  (pattern 8 of 8 in this row)  fmt 0%
        values: S=0.01363950493
    J,L:O  EMPTY (no value, no formula)
[36] P="Maintain 2023 scale in Uganda" | Q="2024-26"
    R  ='RFMF projections'!E15   <- as written in R36  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: R=4.474324383
    S  =R36/sum(R$32:R$42)   <- as written in S36  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0.02977131682
[37] A="Total by year" | P="Maintain 2023 scale in South Sudan" | Q="2024-26"
    C  entered values: C=2024
    K  =sumif($C$2:$C$33,C37,$K$2:$K$33)   <- as written in K37  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: K=82205666.84
    L  =sumif($C$2:$C$33,C37,$L$2:$L$33)   <- as written in L37  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: L=59496332.82
    N  =K37-L37   <- as written in N37  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: N=22709334.02
    R  ='RFMF projections'!E16   <- as written in R37  (pattern 4 of 5 in this row)  fmt "$"#,##0.0
        values: R=1.317830904
    S  =R37/sum(R$32:R$42)   <- as written in S37  (pattern 5 of 5 in this row)  fmt 0%
        values: S=0.008768600128
    D:J,M,O  EMPTY (no value, no formula)
[38] P="Scale up in Uganda" | Q="2024-26"
    C  entered values: C=2025
    K  =sumif($C$2:$C$33,C38,$K$2:$K$33)   <- as written in K38  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: K=94294442.42
    L  =sumif($C$2:$C$33,C38,$L$2:$L$33)   <- as written in L38  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: L=63471329.48
    N  =K38-L38   <- as written in N38  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: N=30823112.94
    R  ='RFMF projections'!E18   <- as written in R38  (pattern 4 of 5 in this row)  fmt "$"#,##0.0
        values: R=10.93983379
    S  =R38/sum(R$32:R$42)   <- as written in S38  (pattern 5 of 5 in this row)  fmt 0%
        values: S=0.07279160606
    D:J,M,O  EMPTY (no value, no formula)
[39] P="Scale up in South Sudan" | Q="2025-26"
    C  entered values: C=2026
    K  =sumif($C$2:$C$33,C39,$K$2:$K$33)   <- as written in K39  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: K=96838120.68
    L  =sumif($C$2:$C$33,C39,$L$2:$L$33)   <- as written in L39  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: L=9985205.797
    N  =K39-L39   <- as written in N39  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: N=86852914.88
    R  ='RFMF projections'!E19   <- as written in R39  (pattern 4 of 5 in this row)  fmt "$"#,##0.0
        values: R=12.37158744
    S  =R39/sum(R$32:R$42)   <- as written in S39  (pattern 5 of 5 in this row)  fmt 0%
        values: S=0.08231822681
    D:J,M,O  EMPTY (no value, no formula)
[40] A="Total" | P="Add 2 LGAs in Bauchi, Nigeria" | Q="2025-26"
    K:L,N  =SUM(K37:K39)   <- as written in K40  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: K=273338229.9, L=132952868.1, N=140385361.8
    R  ='RFMF projections'!E17   <- as written in R40  (pattern 2 of 3 in this row)  fmt "$"#,##0.0
        values: R=1.732803036
    S  =R40/sum(R$32:R$42)   <- as written in S40  (pattern 3 of 3 in this row)  fmt 0%
        values: S=0.01152974701
    M,O  EMPTY (no value, no formula)
[41] P="Scale up in two new countries" | Q="2024-26"
    R  ='RFMF projections'!E20   <- as written in R41  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: R=20.90611185
    S  =R41/sum(R$32:R$42)   <- as written in S41  (pattern 2 of 2 in this row)  fmt 0%
        values: S=0.1391053545
[42] A="Total by location" | B="Burkina Faso" | C="2024-26" | P="Maintain 2023 scale in Borno State, Nigeria" | Q="2024-25"
    K  =sumif($B$2:$B$33,B42,$K$2:$K$33)   <- as written in K42  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: K=34658173.57
    L  =sumif($B$2:$B$33,B42,$L$2:$L$33)   <- as written in L42  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: L=23154782.06
    N  =K42-L42   <- as written in N42  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: N=11503391.51
    R  ='RFMF projections'!E21   <- as written in R42  (pattern 4 of 5 in this row)  fmt "$"#,##0.0
        values: R=9.904409
    S  =R42/sum(R$32:R$42)   <- as written in S42  (pattern 5 of 5 in this row)  fmt 0%
        values: S=0.06590208332
    M,O  EMPTY (no value, no formula)
[43] B="Chad" | C="2024-26" | P="Total"
    K  =sumif($B$2:$B$33,B43,$K$2:$K$33)   <- as written in K43  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: K=5685291.253
    L  =sumif($B$2:$B$33,B43,$L$2:$L$33)   <- as written in L43  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: L=5685291.253
    N  =K43-L43   <- as written in N43  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: N=0
    R  =sum(R32:R42)   <- as written in R43  (pattern 4 of 5 in this row)  fmt "$"#,##0.0
        values: R=150.2897708
    S  =SUM(S32:S42)   <- as written in S43  (pattern 5 of 5 in this row)  fmt 0%
        values: S=1
    M,O,Q  EMPTY (no value, no formula)
[44] B="Nigeria" | C="2024-26"
    K  =sumif($B$2:$B$33,B44,$K$2:$K$33)+K17+K25   <- as written in K44  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: K=142583838.3
    L  =sumif($B$2:$B$33,B44,$L$2:$L$33)   <- as written in L44  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: L=97412552.65
    N  =K44-L44   <- as written in N44  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: N=45171285.63
    M  EMPTY (no value, no formula)
[45] B="Togo" | C="2024-26" | P="Renewal grant"
    K  =sumif($B$2:$B$33,B45,$K$2:$K$33)   <- as written in K45  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: K=5974382.882
    L  =sumif($B$2:$B$33,B45,$L$2:$L$33)+L17   <- as written in L45  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: L=5494328.708
    N  =K45-L45   <- as written in N45  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: N=480054.1746
    M  EMPTY (no value, no formula)
[46] B="Mozambique" | C="2024-26" [note]
    K  =sumif($B$2:$B$33,B46,$K$2:$K$33)   <- as written in K46  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: K=33220942.16
    L  =sumif($B$2:$B$33,B46,$L$2:$L$33)   <- as written in L46  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: L=0
    N  =K46-L46   <- as written in N46  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: N=33220942.16
    P:Q  =P32   <- as written in P46  (pattern 4 of 6 in this row)
        values: P=Maintain 2023 scale in Burkina Faso, Q=2024-26
    R  =N3+N11+N19   <- as written in R46  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: R=11503391.51
    S  =R46/R$51   <- as written in S46  (pattern 6 of 6 in this row)  fmt 0%
        values: S=0.1566110844
    M,O  EMPTY (no value, no formula)
[47] B="Uganda" | C="2024-26"
    K  =sumif($B$2:$B$33,B47,$K$2:$K$33)   <- as written in K47  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: K=15414158.18
    L  =sumif($B$2:$B$33,B47,$L$2:$L$33)   <- as written in L47  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: L=0
    N  =K47-L47   <- as written in N47  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: N=15414158.18
    P:Q  =P34   <- as written in P47  (pattern 4 of 6 in this row)
        values: P=Maintain 2023 scale in Nigeria, Q=2024-26
    R  =N2+N10+N18+'Available and expected funding'!B23   <- as written in R47  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: R=48261480.97
    S  =R47/R$51   <- as written in S47  (pattern 6 of 6 in this row)  fmt 0%
        values: S=0.6570482159
    M,O  EMPTY (no value, no formula)
[48] B="South Sudan" | C="2024-26"
    K  =sumif($B$2:$B$33,B48,$K$2:$K$33)   <- as written in K48  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: K=14895331.76
    L  =sumif($B$2:$B$33,B48,$L$2:$L$33)   <- as written in L48  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: L=1205913.417
    N  =K48-L48   <- as written in N48  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: N=13689418.35
    P:Q  =P35   <- as written in P48  (pattern 4 of 6 in this row)
        values: P=Maintain 2023 scale in Togo, Q=2024-26
    R  =N6+N14+N22   <- as written in R48  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: R=2049878.07
    S  =R48/R$51   <- as written in S48  (pattern 6 of 6 in this row)  fmt 0%
        values: S=0.02790773722
    M,O  EMPTY (no value, no formula)
[49] B="New countries (TBD)" | C="2024-26"
    K  =sumif($B$2:$B$33,B49,$K$2:$K$33)   <- as written in K49  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: K=20906111.85
    L  =sumif($B$2:$B$33,B49,$L$2:$L$33)   <- as written in L49  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: L=6.111804396e-10
    N  =K49-L49   <- as written in N49  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: N=20906111.85
    P:Q  =P40   <- as written in P49  (pattern 4 of 6 in this row)
        values: P=Add 2 LGAs in Bauchi, Nigeria, Q=2025-26
    R  =N9+N17+N25   <- as written in R49  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: R=1732803.036
    S  =R49/R$51   <- as written in S49  (pattern 6 of 6 in this row)  fmt 0%
        values: S=0.02359096986
    M,O  EMPTY (no value, no formula)
[50] A="Total"
    K:L,N  =SUM(K42:K49)   <- as written in K50  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: K=273338229.9, L=132952868.1, N=140385361.8
    P:Q  =P42   <- as written in P50  (pattern 2 of 4 in this row)
        values: P=Maintain 2023 scale in Borno State, Nige…, Q=2024-25
    R  ='Source Borno State, Nigeria'!D10   <- as written in R50  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: R=9904409
    S  =R50/R$51   <- as written in S50  (pattern 4 of 4 in this row)  fmt 0%
        values: S=0.1348419927
    M,O  EMPTY (no value, no formula)
[51] P="Total"
    R:S  =SUM(R46:R50)   <- as written in R51  fmt "$"#,##0
        values: R=73451962.58, S=1
```
