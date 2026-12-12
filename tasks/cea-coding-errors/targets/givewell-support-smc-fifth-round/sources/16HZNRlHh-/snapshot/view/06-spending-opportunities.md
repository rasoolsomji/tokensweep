# Spending opportunities

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Description" [note] | B="Location" | C="Year" | D="Priority level" [note] | E="Line item cost" | F="Allocation of above-country costs" | G="Allocation of research costs" [note] | H="Allocation of external relations costs" [note] | I="Overheads" | J="Total cost" | K="Expected allocation of funding" | L="Remaining funding" | M="Funding gap"
[2] A="Maintain 2021 scale" | B="Burkina Faso" | O="Inputs"
    C:D  entered values: C=2022, D=1
    E  =Maintenance!E14   <- as written in E2  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=9550091.525
    F  =$E2/sumif($C$2:$C$27,$C2,$E$2:$E$27)*index($Q$4:$Q$6,match($C2,$P$4:$P$6))   <- as written in F2  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=191001.8305
    G  =$E2/sumif($C$2:$C$27,$C2,$E$2:$E$27)*index($Q$7:$Q$9,match($C2,$P$7:$P$9))   <- as written in G2  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=292232.8007
    H  =$E2/sumif($C$2:$C$27,$C2,$E$2:$E$27)*index($Q$10:$Q$12,match($C2,$P$10:$P$12))   <- as written in H2  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=73058.20016
    I  =sum(E2:H2)*$Q$3   <- as written in I2  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=1212766.123
    J  =sum(E2:I2)   <- as written in J2  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=11319150.48
    K  =if(J2<P18,J2,P18)   <- as written in K2  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: K=11319150.48
    L  =P18-K2   <- as written in L2  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: L=62950761.15
    M  =J2-K2   <- as written in M2  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: M=0
[3] A="Maintain 2021 scale" | B="Chad" | O="Overhead rate"
    C:D  entered values: C=2022, D=1
    E  =Maintenance!E15   <- as written in E3  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=5034157.622
    F  =$E3/sumif($C$2:$C$27,$C3,$E$2:$E$27)*index($Q$4:$Q$6,match($C3,$P$4:$P$6))   <- as written in F3  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=100683.1524
    G  =$E3/sumif($C$2:$C$27,$C3,$E$2:$E$27)*index($Q$7:$Q$9,match($C3,$P$7:$P$9))   <- as written in G3  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=154045.2232
    H  =$E3/sumif($C$2:$C$27,$C3,$E$2:$E$27)*index($Q$10:$Q$12,match($C3,$P$10:$P$12))   <- as written in H3  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=38511.30581
    I  =sum(E3:H3)*$Q$3   <- as written in I3  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=639287.6764
    J  =sum(E3:I3)   <- as written in J3  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=5966684.979
    K  =if(J3<L2,J3,L2)   <- as written in K3  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: K=5966684.979
    L  =L2-K3   <- as written in L3  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: L=56984076.17
    M  =J3-K3   <- as written in M3  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: M=0
    Q  entered values: Q=0.12  fmt 0.0%
    N,P  EMPTY (no value, no formula)
[4] A="Maintain 2021 scale" | B="Nigeria" | O="Above-country costs"
    C:D,P  entered values: C=2022, D=1, P=2022
    E  =Maintenance!E16   <- as written in E4  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=26661809.53
    F  =$E4/sumif($C$2:$C$27,$C4,$E$2:$E$27)*index($Q$4:$Q$6,match($C4,$P$4:$P$6))   <- as written in F4  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=533236.1906
    G  =$E4/sumif($C$2:$C$27,$C4,$E$2:$E$27)*index($Q$7:$Q$9,match($C4,$P$7:$P$9))   <- as written in G4  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=815851.3717
    H  =$E4/sumif($C$2:$C$27,$C4,$E$2:$E$27)*index($Q$10:$Q$12,match($C4,$P$10:$P$12))   <- as written in H4  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=203962.8429
    I  =sum(E4:H4)*$Q$3   <- as written in I4  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=3385783.193
    J  =sum(E4:I4)   <- as written in J4  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=31600643.13
    K  =if(J4<L3,J4,L3)   <- as written in K4  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=31600643.13
    L  =L3-K4   <- as written in L4  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=25383433.04
    M  =J4-K4   <- as written in M4  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=0
    Q  ='Source 2021-24 projections'!H10   <- as written in Q4  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=1069276.423
    N  EMPTY (no value, no formula)
[5] A="Maintain 2021 scale" | B="Togo"
    C:D,P  entered values: C=2022, D=1, P=2023
    E  =Maintenance!E17   <- as written in E5  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=1311430.612
    F  =$E5/sumif($C$2:$C$27,$C5,$E$2:$E$27)*index($Q$4:$Q$6,match($C5,$P$4:$P$6))   <- as written in F5  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=26228.61224
    G  =$E5/sumif($C$2:$C$27,$C5,$E$2:$E$27)*index($Q$7:$Q$9,match($C5,$P$7:$P$9))   <- as written in G5  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=40129.77673
    H  =$E5/sumif($C$2:$C$27,$C5,$E$2:$E$27)*index($Q$10:$Q$12,match($C5,$P$10:$P$12))   <- as written in H5  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=10032.44418
    I  =sum(E5:H5)*$Q$3   <- as written in I5  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=166538.5734
    J  =sum(E5:I5)   <- as written in J5  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=1554360.019
    K  =if(J5<L4,J5,L4)   <- as written in K5  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=1554360.019
    L  =L4-K5   <- as written in L5  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=23829073.03
    M  =J5-K5   <- as written in M5  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=0
    Q  ='Source 2021-24 projections'!K10   <- as written in Q5  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=1243226.328
    N:O  EMPTY (no value, no formula)
[6] A="Piloting new countries" | B="Mozambique"
    C:D,P  entered values: C=2022, D=2, P=2024
    E  ='Source Workings'!F19*0.5   <- as written in E6  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=1677498
    F  =$E6/sumif($C$2:$C$27,$C6,$E$2:$E$27)*index($Q$4:$Q$6,match($C6,$P$4:$P$6))   <- as written in F6  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=33549.96
    G  =$E6/sumif($C$2:$C$27,$C6,$E$2:$E$27)*index($Q$7:$Q$9,match($C6,$P$7:$P$9))   <- as written in G6  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=51331.4388
    H  =$E6/sumif($C$2:$C$27,$C6,$E$2:$E$27)*index($Q$10:$Q$12,match($C6,$P$10:$P$12))   <- as written in H6  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=12832.8597
    I  =sum(E6:H6)*$Q$3   <- as written in I6  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=213025.471
    J  =sum(E6:I6)   <- as written in J6  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=1988237.73
    K  =if(J6<L5,J6,L5)   <- as written in K6  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=1988237.73
    L  =L5-K6   <- as written in L6  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=21840835.3
    M  =J6-K6   <- as written in M6  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=0
    Q  ='Source 2021-24 projections'!N10   <- as written in Q6  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=1422152.633
    N:O  EMPTY (no value, no formula)
[7] A="Piloting new countries" | B="Uganda" | O="Research costs"
    C:D,P  entered values: C=2022, D=2, P=2022
    E  ='Source 2021-24 projections'!H8   <- as written in E7  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=1768544.067
    F  =$E7/sumif($C$2:$C$27,$C7,$E$2:$E$27)*index($Q$4:$Q$6,match($C7,$P$4:$P$6))   <- as written in F7  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=35370.88133
    G  =$E7/sumif($C$2:$C$27,$C7,$E$2:$E$27)*index($Q$7:$Q$9,match($C7,$P$7:$P$9))   <- as written in G7  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=54117.44844
    H  =$E7/sumif($C$2:$C$27,$C7,$E$2:$E$27)*index($Q$10:$Q$12,match($C7,$P$10:$P$12))   <- as written in H7  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=13529.36211
    I  =sum(E7:H7)*$Q$3   <- as written in I7  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=224587.411
    J  =sum(E7:I7)   <- as written in J7  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=2096149.17
    K  =if(J7<L6,J7,L6)   <- as written in K7  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=2096149.17
    L  =L6-K7   <- as written in L7  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=19744686.13
    M  =J7-K7   <- as written in M7  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=0
    Q  ='Source 2021-24 projections'!H11   <- as written in Q7  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=1635992.927
    N  EMPTY (no value, no formula)
[8] A="Maintain 2021 scale" | B="Burkina Faso"
    C:D,P  entered values: C=2023, D=3, P=2023
    E  =Maintenance!F14   <- as written in E8  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=9884344.728
    F  =$E8/sumif($C$2:$C$27,$C8,$E$2:$E$27)*index($Q$4:$Q$6,match($C8,$P$4:$P$6))   <- as written in F8  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=197686.8946
    G  =$E8/sumif($C$2:$C$27,$C8,$E$2:$E$27)*index($Q$7:$Q$9,match($C8,$P$7:$P$9))   <- as written in G8  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=302460.9487
    H  =$E8/sumif($C$2:$C$27,$C8,$E$2:$E$27)*index($Q$10:$Q$12,match($C8,$P$10:$P$12))   <- as written in H8  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=75615.23717
    I  =sum(E8:H8)*$Q$3   <- as written in I8  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=1255212.937
    J  =sum(E8:I8)   <- as written in J8  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=11715320.75
    K  =J8/sum($J$8:$J$11)*$L$7   <- as written in K8  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=4363324.59
    L  =L7-K8   <- as written in L8  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=15381361.54
    M  =J8-K8   <- as written in M8  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=7351996.155
    Q  ='Source 2021-24 projections'!K11   <- as written in Q8  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=1902136.281
    N:O  EMPTY (no value, no formula)
[9] A="Maintain 2021 scale" | B="Chad"
    C:D,P  entered values: C=2023, D=3, P=2024
    E  =Maintenance!F15   <- as written in E9  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=5163985.138
    F  =$E9/sumif($C$2:$C$27,$C9,$E$2:$E$27)*index($Q$4:$Q$6,match($C9,$P$4:$P$6))   <- as written in F9  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=103279.7028
    G  =$E9/sumif($C$2:$C$27,$C9,$E$2:$E$27)*index($Q$7:$Q$9,match($C9,$P$7:$P$9))   <- as written in G9  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=158017.9452
    H  =$E9/sumif($C$2:$C$27,$C9,$E$2:$E$27)*index($Q$10:$Q$12,match($C9,$P$10:$P$12))   <- as written in H9  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=39504.48631
    I  =sum(E9:H9)*$Q$3   <- as written in I9  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=655774.4727
    J  =sum(E9:I9)   <- as written in J9  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=6120561.745
    K  =J9/sum($J$8:$J$11)*$L$7   <- as written in K9  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=2279578.865
    L  =L8-K9   <- as written in L9  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=13101782.67
    M  =J9-K9   <- as written in M9  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=3840982.88
    Q  ='Source 2021-24 projections'!N11   <- as written in Q9  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=2175893.529
    N:O  EMPTY (no value, no formula)
[10] A="Maintain 2021 scale" | B="Nigeria" | O="External relations costs"
    C:D,P  entered values: C=2023, D=3, P=2022
    E  =Maintenance!F16   <- as written in E10  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=28342125.95
    F  =$E10/sumif($C$2:$C$27,$C10,$E$2:$E$27)*index($Q$4:$Q$6,match($C10,$P$4:$P$6))   <- as written in F10  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=566842.5189
    G  =$E10/sumif($C$2:$C$27,$C10,$E$2:$E$27)*index($Q$7:$Q$9,match($C10,$P$7:$P$9))   <- as written in G10  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=867269.054
    H  =$E10/sumif($C$2:$C$27,$C10,$E$2:$E$27)*index($Q$10:$Q$12,match($C10,$P$10:$P$12))   <- as written in H10  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=216817.2635
    I  =sum(E10:H10)*$Q$3   <- as written in I10  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=3599166.574
    J  =sum(E10:I10)   <- as written in J10  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=33592221.36
    K  =J10/sum($J$8:$J$11)*$L$7   <- as written in K10  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=12511289.16
    L  =L9-K10   <- as written in L10  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=590493.5075
    M  =J10-K10   <- as written in M10  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=21080932.19
    Q  ='Source 2021-24 projections'!H12   <- as written in Q10  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=408998.2317
    N  EMPTY (no value, no formula)
[11] A="Maintain 2021 scale" | B="Togo"
    C:D,P  entered values: C=2023, D=3, P=2023
    E  =Maintenance!F17   <- as written in E11  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: E=1337659.224
    F  =$E11/sumif($C$2:$C$27,$C11,$E$2:$E$27)*index($Q$4:$Q$6,match($C11,$P$4:$P$6))   <- as written in F11  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: F=26753.18449
    G  =$E11/sumif($C$2:$C$27,$C11,$E$2:$E$27)*index($Q$7:$Q$9,match($C11,$P$7:$P$9))   <- as written in G11  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: G=40932.37227
    H  =$E11/sumif($C$2:$C$27,$C11,$E$2:$E$27)*index($Q$10:$Q$12,match($C11,$P$10:$P$12))   <- as written in H11  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: H=10233.09307
    I  =sum(E11:H11)*$Q$3   <- as written in I11  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: I=169869.3449
    J  =sum(E11:I11)   <- as written in J11  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: J=1585447.219
    K  =J11/sum($J$8:$J$11)*$L$7   <- as written in K11  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: K=590493.5075
    L  =L10-K11   <- as written in L11  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: L=2.211891115e-09
    M  =J11-K11   <- as written in M11  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: M=994953.7118
    Q  ='Source 2021-24 projections'!K12   <- as written in Q11  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: Q=475534.0703
    N:O  EMPTY (no value, no formula)
[12] A="Maintain 2021 scale" | B="Burkina Faso"
    C:D,P  entered values: C=2024, D=4, P=2024
    E  =Maintenance!G14   <- as written in E12  (pattern 1 of 8 in this row)  fmt "$"#,##0
        values: E=9941483.821
    F  =$E12/sumif($C$2:$C$27,$C12,$E$2:$E$27)*index($Q$4:$Q$6,match($C12,$P$4:$P$6))   <- as written in F12  (pattern 2 of 8 in this row)  fmt "$"#,##0
        values: F=198829.6764
    G  =$E12/sumif($C$2:$C$27,$C12,$E$2:$E$27)*index($Q$7:$Q$9,match($C12,$P$7:$P$9))   <- as written in G12  (pattern 3 of 8 in this row)  fmt "$"#,##0
        values: G=304209.4049
    H  =$E12/sumif($C$2:$C$27,$C12,$E$2:$E$27)*index($Q$10:$Q$12,match($C12,$P$10:$P$12))   <- as written in H12  (pattern 4 of 8 in this row)  fmt "$"#,##0
        values: H=76052.35123
    I  =sum(E12:H12)*$Q$3   <- as written in I12  (pattern 5 of 8 in this row)  fmt "$"#,##0
        values: I=1262469.03
    J  =sum(E12:I12)   <- as written in J12  (pattern 6 of 8 in this row)  fmt "$"#,##0
        values: J=11783044.28
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J12-K12   <- as written in M12  (pattern 7 of 8 in this row)  fmt "$"#,##0
        values: M=11783044.28
    Q  ='Source 2021-24 projections'!N12   <- as written in Q12  (pattern 8 of 8 in this row)  fmt "$"#,##0
        values: Q=543973.3821
    N:O  EMPTY (no value, no formula)
[13] A="Maintain 2021 scale" | B="Chad"
    C:D  entered values: C=2024, D=4
    E  =Maintenance!G15   <- as written in E13  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: E=5488697.258
    F  =$E13/sumif($C$2:$C$27,$C13,$E$2:$E$27)*index($Q$4:$Q$6,match($C13,$P$4:$P$6))   <- as written in F13  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: F=109773.9452
    G  =$E13/sumif($C$2:$C$27,$C13,$E$2:$E$27)*index($Q$7:$Q$9,match($C13,$P$7:$P$9))   <- as written in G13  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: G=167954.1361
    H  =$E13/sumif($C$2:$C$27,$C13,$E$2:$E$27)*index($Q$10:$Q$12,match($C13,$P$10:$P$12))   <- as written in H13  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: H=41988.53403
    I  =sum(E13:H13)*$Q$3   <- as written in I13  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: I=697009.6648
    J  =sum(E13:I13)   <- as written in J13  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: J=6505423.538
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J13-K13   <- as written in M13  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: M=6505423.538
[14] A="Maintain 2021 scale" | B="Nigeria" | O="Checks on totals"
    C:D  entered values: C=2024, D=4
    E  =Maintenance!G16   <- as written in E14  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: E=29246243.69
    F  =$E14/sumif($C$2:$C$27,$C14,$E$2:$E$27)*index($Q$4:$Q$6,match($C14,$P$4:$P$6))   <- as written in F14  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: F=584924.8739
    G  =$E14/sumif($C$2:$C$27,$C14,$E$2:$E$27)*index($Q$7:$Q$9,match($C14,$P$7:$P$9))   <- as written in G14  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: G=894935.0571
    H  =$E14/sumif($C$2:$C$27,$C14,$E$2:$E$27)*index($Q$10:$Q$12,match($C14,$P$10:$P$12))   <- as written in H14  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: H=223733.7643
    I  =sum(E14:H14)*$Q$3   <- as written in I14  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: I=3713980.487
    J  =sum(E14:I14)   <- as written in J14  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: J=34663817.88
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J14-K14   <- as written in M14  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: M=34663817.88
[15] A="Maintain 2021 scale" | B="Togo" | O="2022 spending opportunities"
    C:D  entered values: C=2024, D=4
    E  =Maintenance!G17   <- as written in E15  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=1326516.449
    F  =$E15/sumif($C$2:$C$27,$C15,$E$2:$E$27)*index($Q$4:$Q$6,match($C15,$P$4:$P$6))   <- as written in F15  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=26530.32898
    G  =$E15/sumif($C$2:$C$27,$C15,$E$2:$E$27)*index($Q$7:$Q$9,match($C15,$P$7:$P$9))   <- as written in G15  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=40591.40334
    H  =$E15/sumif($C$2:$C$27,$C15,$E$2:$E$27)*index($Q$10:$Q$12,match($C15,$P$10:$P$12))   <- as written in H15  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=10147.85083
    I  =sum(E15:H15)*$Q$3   <- as written in I15  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=168454.3239
    J  =sum(E15:I15)   <- as written in J15  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=1572240.356
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J15-K15   <- as written in M15  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: M=1572240.356
    P  ='Source 2021-24 projections'!H15   <- as written in P15  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: P=63367459.36
    Q  =IF(abs(J33-P15)<1,"Yes","Off by "&text(abs(J33-P15),"0,000"))   <- as written in Q15  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: Q=Yes
    N  EMPTY (no value, no formula)
[16] A="Scale-up in new countries" | B="Mozambique" | O="2023 spending opportunities"
    C:D  entered values: C=2022, D=5
    E  ='Source Workings'!F20*0.5   <- as written in E16  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=4120000
    F  =$E16/sumif($C$2:$C$27,$C16,$E$2:$E$27)*index($Q$4:$Q$6,match($C16,$P$4:$P$6))   <- as written in F16  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=82400
    G  =$E16/sumif($C$2:$C$27,$C16,$E$2:$E$27)*index($Q$7:$Q$9,match($C16,$P$7:$P$9))   <- as written in G16  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=126072
    H  =$E16/sumif($C$2:$C$27,$C16,$E$2:$E$27)*index($Q$10:$Q$12,match($C16,$P$10:$P$12))   <- as written in H16  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=31518
    I  =sum(E16:H16)*$Q$3   <- as written in I16  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=523198.8
    J  =sum(E16:I16)   <- as written in J16  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=4883188.8
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J16-K16   <- as written in M16  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: M=4883188.8
    P  ='Source 2021-24 projections'!K15   <- as written in P16  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: P=73676078.63
    Q  =IF(abs(J34-P16)<1,"Yes","Off by "&text(abs(J34-P16),"0,000"))   <- as written in Q16  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: Q=Yes
    N  EMPTY (no value, no formula)
[17] A="Scale-up in new countries" | B="Mozambique" | O="2024 spending opportunities"
    C:D  entered values: C=2023, D=6
    E  =E16   <- as written in E17  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=4120000
    F  =$E17/sumif($C$2:$C$27,$C17,$E$2:$E$27)*index($Q$4:$Q$6,match($C17,$P$4:$P$6))   <- as written in F17  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=82400
    G  =$E17/sumif($C$2:$C$27,$C17,$E$2:$E$27)*index($Q$7:$Q$9,match($C17,$P$7:$P$9))   <- as written in G17  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=126072
    H  =$E17/sumif($C$2:$C$27,$C17,$E$2:$E$27)*index($Q$10:$Q$12,match($C17,$P$10:$P$12))   <- as written in H17  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=31518
    I  =sum(E17:H17)*$Q$3   <- as written in I17  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=523198.8
    J  =sum(E17:I17)   <- as written in J17  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=4883188.8
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J17-K17   <- as written in M17  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: M=4883188.8
    P  ='Source 2021-24 projections'!N15   <- as written in P17  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: P=84279609.34
    Q  =IF(abs(J35-P17)<1,"Yes","Off by "&text(abs(J35-P17),"0,000"))   <- as written in Q17  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: Q=Yes
    N  EMPTY (no value, no formula)
[18] A="Expansion within current countries" | B="Nigeria" | O="Available and expected funding (year 1)" | Q="-"
    C:D  entered values: C=2022, D=7
    E  =Maintenance!E23   <- as written in E18  (pattern 1 of 8 in this row)  fmt "$"#,##0
        values: E=3140289.779
    F  =$E18/sumif($C$2:$C$27,$C18,$E$2:$E$27)*index($Q$4:$Q$6,match($C18,$P$4:$P$6))   <- as written in F18  (pattern 2 of 8 in this row)  fmt "$"#,##0
        values: F=62805.79558
    G  =$E18/sumif($C$2:$C$27,$C18,$E$2:$E$27)*index($Q$7:$Q$9,match($C18,$P$7:$P$9))   <- as written in G18  (pattern 3 of 8 in this row)  fmt "$"#,##0
        values: G=96092.86723
    H  =$E18/sumif($C$2:$C$27,$C18,$E$2:$E$27)*index($Q$10:$Q$12,match($C18,$P$10:$P$12))   <- as written in H18  (pattern 4 of 8 in this row)  fmt "$"#,##0
        values: H=24023.21681
    I  =sum(E18:H18)*$Q$3   <- as written in I18  (pattern 5 of 8 in this row)  fmt "$"#,##0
        values: I=398785.399
    J  =sum(E18:I18)   <- as written in J18  (pattern 6 of 8 in this row)  fmt "$"#,##0
        values: J=3721997.057
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J18-K18   <- as written in M18  (pattern 7 of 8 in this row)  fmt "$"#,##0
        values: M=3721997.057
    P  ='Available and expected funding'!B29   <- as written in P18  (pattern 8 of 8 in this row)  fmt "$"#,##0
        values: P=74269911.63
    N  EMPTY (no value, no formula)
[19] A="Maintain 2022 expansion" | B="Nigeria" | O="Available and expected funding (year 2)" | Q="-"
    C:D  entered values: C=2023, D=8
    E  =Maintenance!F23   <- as written in E19  (pattern 1 of 8 in this row)  fmt "$"#,##0
        values: E=3338201.344
    F  =$E19/sumif($C$2:$C$27,$C19,$E$2:$E$27)*index($Q$4:$Q$6,match($C19,$P$4:$P$6))   <- as written in F19  (pattern 2 of 8 in this row)  fmt "$"#,##0
        values: F=66764.02688
    G  =$E19/sumif($C$2:$C$27,$C19,$E$2:$E$27)*index($Q$7:$Q$9,match($C19,$P$7:$P$9))   <- as written in G19  (pattern 3 of 8 in this row)  fmt "$"#,##0
        values: G=102148.9611
    H  =$E19/sumif($C$2:$C$27,$C19,$E$2:$E$27)*index($Q$10:$Q$12,match($C19,$P$10:$P$12))   <- as written in H19  (pattern 4 of 8 in this row)  fmt "$"#,##0
        values: H=25537.24028
    I  =sum(E19:H19)*$Q$3   <- as written in I19  (pattern 5 of 8 in this row)  fmt "$"#,##0
        values: I=423918.1887
    J  =sum(E19:I19)   <- as written in J19  (pattern 6 of 8 in this row)  fmt "$"#,##0
        values: J=3956569.761
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J19-K19   <- as written in M19  (pattern 7 of 8 in this row)  fmt "$"#,##0
        values: M=3956569.761
    P  ='Available and expected funding'!B30   <- as written in P19  (pattern 8 of 8 in this row)  fmt "$"#,##0
        values: P=0
    N  EMPTY (no value, no formula)
[20] A="Maintain 2022 expansion" | B="Nigeria" | O="Available and expected funding (year 3)" | Q="-"
    C:D  entered values: C=2024, D=9
    E  =Maintenance!G23   <- as written in E20  (pattern 1 of 8 in this row)  fmt "$"#,##0
        values: E=3444690.43
    F  =$E20/sumif($C$2:$C$27,$C20,$E$2:$E$27)*index($Q$4:$Q$6,match($C20,$P$4:$P$6))   <- as written in F20  (pattern 2 of 8 in this row)  fmt "$"#,##0
        values: F=68893.8086
    G  =$E20/sumif($C$2:$C$27,$C20,$E$2:$E$27)*index($Q$7:$Q$9,match($C20,$P$7:$P$9))   <- as written in G20  (pattern 3 of 8 in this row)  fmt "$"#,##0
        values: G=105407.5272
    H  =$E20/sumif($C$2:$C$27,$C20,$E$2:$E$27)*index($Q$10:$Q$12,match($C20,$P$10:$P$12))   <- as written in H20  (pattern 4 of 8 in this row)  fmt "$"#,##0
        values: H=26351.88179
    I  =sum(E20:H20)*$Q$3   <- as written in I20  (pattern 5 of 8 in this row)  fmt "$"#,##0
        values: I=437441.2377
    J  =sum(E20:I20)   <- as written in J20  (pattern 6 of 8 in this row)  fmt "$"#,##0
        values: J=4082784.885
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J20-K20   <- as written in M20  (pattern 7 of 8 in this row)  fmt "$"#,##0
        values: M=4082784.885
    P  ='Available and expected funding'!B31   <- as written in P20  (pattern 8 of 8 in this row)  fmt "$"#,##0
        values: P=0
    N  EMPTY (no value, no formula)
[21] A="Piloting new countries" | B="New country" | O="Total"
    C:D  entered values: C=2022, D=10
    E  ='Source 2021-24 projections'!H9   <- as written in E21  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=200000
    F  =$E21/sumif($C$2:$C$27,$C21,$E$2:$E$27)*index($Q$4:$Q$6,match($C21,$P$4:$P$6))   <- as written in F21  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=4000
    G  =$E21/sumif($C$2:$C$27,$C21,$E$2:$E$27)*index($Q$7:$Q$9,match($C21,$P$7:$P$9))   <- as written in G21  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=6120
    H  =$E21/sumif($C$2:$C$27,$C21,$E$2:$E$27)*index($Q$10:$Q$12,match($C21,$P$10:$P$12))   <- as written in H21  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=1530
    I  =sum(E21:H21)*$Q$3   <- as written in I21  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=25398
    J  =sum(E21:I21)   <- as written in J21  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=237048
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J21-K21   <- as written in M21  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: M=237048
    P  ='Available and expected funding'!B32   <- as written in P21  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: P=74269911.63
    Q  =IF(abs(K28-P21)<1,"Yes","No")   <- as written in Q21  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: Q=Yes
    N  EMPTY (no value, no formula)
[22] A="Expansion within new countries" | B="Mozambique" | D="N/A" | O="Room for more funding"
    C  entered values: C=2023
    E  ='Source Workings'!F21*0.5   <- as written in E22  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=6000000
    F  =$E22/sumif($C$2:$C$27,$C22,$E$2:$E$27)*index($Q$4:$Q$6,match($C22,$P$4:$P$6))   <- as written in F22  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=120000
    G  =$E22/sumif($C$2:$C$27,$C22,$E$2:$E$27)*index($Q$7:$Q$9,match($C22,$P$7:$P$9))   <- as written in G22  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=183600
    H  =$E22/sumif($C$2:$C$27,$C22,$E$2:$E$27)*index($Q$10:$Q$12,match($C22,$P$10:$P$12))   <- as written in H22  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=45900
    I  =sum(E22:H22)*$Q$3   <- as written in I22  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=761940
    J  =sum(E22:I22)   <- as written in J22  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=7111440
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J22-K22   <- as written in M22  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: M=7111440
    P  ='Source Room for funding'!C5-sum('Available and expected funding'!B19:B24)   <- as written in P22  (pattern 8 of 9 in this row)  fmt #,##0
        values: P=147053235.7
    Q  =IF(abs(M28-P22)<1,"Yes","No")   <- as written in Q22  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: Q=Yes
    N  EMPTY (no value, no formula)
[23] A="Scale-up in new countries" | B="Uganda" | D="N/A" | O="Above-country costs"
    C  entered values: C=2023
    E  ='Source 2021-24 projections'!K8   <- as written in E23  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=2625000
    F  =$E23/sumif($C$2:$C$27,$C23,$E$2:$E$27)*index($Q$4:$Q$6,match($C23,$P$4:$P$6))   <- as written in F23  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=52500
    G  =$E23/sumif($C$2:$C$27,$C23,$E$2:$E$27)*index($Q$7:$Q$9,match($C23,$P$7:$P$9))   <- as written in G23  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=80325
    H  =$E23/sumif($C$2:$C$27,$C23,$E$2:$E$27)*index($Q$10:$Q$12,match($C23,$P$10:$P$12))   <- as written in H23  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=20081.25
    I  =sum(E23:H23)*$Q$3   <- as written in I23  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=333348.75
    J  =sum(E23:I23)   <- as written in J23  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=3111255
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J23-K23   <- as written in M23  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: M=3111255
    P  =SUM(Q4:Q6)   <- as written in P23  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: P=3734655.383
    Q  =IF(abs(F28-P23)<1,"Yes","No")   <- as written in Q23  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: Q=Yes
    N  EMPTY (no value, no formula)
[24] A="Scale-up in new countries" | B="New country" | D="N/A" | O="Research costs"
    C  entered values: C=2023
    E  ='Source 2021-24 projections'!K9   <- as written in E24  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=1350000
    F  =$E24/sumif($C$2:$C$27,$C24,$E$2:$E$27)*index($Q$4:$Q$6,match($C24,$P$4:$P$6))   <- as written in F24  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=27000
    G  =$E24/sumif($C$2:$C$27,$C24,$E$2:$E$27)*index($Q$7:$Q$9,match($C24,$P$7:$P$9))   <- as written in G24  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=41310
    H  =$E24/sumif($C$2:$C$27,$C24,$E$2:$E$27)*index($Q$10:$Q$12,match($C24,$P$10:$P$12))   <- as written in H24  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=10327.5
    I  =sum(E24:H24)*$Q$3   <- as written in I24  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=171436.5
    J  =sum(E24:I24)   <- as written in J24  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=1600074
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J24-K24   <- as written in M24  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: M=1600074
    P  =SUM(Q7:Q9)   <- as written in P24  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: P=5714022.737
    Q  =IF(abs(G28-P24)<1,"Yes","No")   <- as written in Q24  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: Q=Yes
    N  EMPTY (no value, no formula)
[25] A="Maintain 2023 scale" | B="Mozambique" | D="N/A" | O="Communications and advocacy costs"
    C  entered values: C=2024
    E  =E22+('Source Workings'!F22*0.5)   <- as written in E25  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: E=12210000
    F  =$E25/sumif($C$2:$C$27,$C25,$E$2:$E$27)*index($Q$4:$Q$6,match($C25,$P$4:$P$6))   <- as written in F25  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: F=244200
    G  =$E25/sumif($C$2:$C$27,$C25,$E$2:$E$27)*index($Q$7:$Q$9,match($C25,$P$7:$P$9))   <- as written in G25  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: G=373626
    H  =$E25/sumif($C$2:$C$27,$C25,$E$2:$E$27)*index($Q$10:$Q$12,match($C25,$P$10:$P$12))   <- as written in H25  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: H=93406.5
    I  =sum(E25:H25)*$Q$3   <- as written in I25  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: I=1550547.9
    J  =sum(E25:I25)   <- as written in J25  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: J=14471780.4
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J25-K25   <- as written in M25  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: M=14471780.4
    P  =sum(Q10:Q12)   <- as written in P25  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: P=1428505.684
    Q  =IF(abs(H28-P25)<1,"Yes","No")   <- as written in Q25  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: Q=Yes
    N  EMPTY (no value, no formula)
[26] A="Maintain 2023 scale" | B="Uganda" | D="N/A"
    C  entered values: C=2024
    E  ='Source 2021-24 projections'!N8   <- as written in E26  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: E=2700000
    F  =$E26/sumif($C$2:$C$27,$C26,$E$2:$E$27)*index($Q$4:$Q$6,match($C26,$P$4:$P$6))   <- as written in F26  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: F=54000
    G  =$E26/sumif($C$2:$C$27,$C26,$E$2:$E$27)*index($Q$7:$Q$9,match($C26,$P$7:$P$9))   <- as written in G26  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: G=82620
    H  =$E26/sumif($C$2:$C$27,$C26,$E$2:$E$27)*index($Q$10:$Q$12,match($C26,$P$10:$P$12))   <- as written in H26  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: H=20655
    I  =sum(E26:H26)*$Q$3   <- as written in I26  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: I=342873
    J  =sum(E26:I26)   <- as written in J26  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: J=3200148
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J26-K26   <- as written in M26  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: M=3200148
[27] A="Maintenance and expansion within new countries" | B="New country" | D="N/A" | O="High-level spending opportunities"
    C  entered values: C=2024
    E  ='Source 2021-24 projections'!N9   <- as written in E27  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: E=6750000
    F  =$E27/sumif($C$2:$C$27,$C27,$E$2:$E$27)*index($Q$4:$Q$6,match($C27,$P$4:$P$6))   <- as written in F27  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: F=135000
    G  =$E27/sumif($C$2:$C$27,$C27,$E$2:$E$27)*index($Q$7:$Q$9,match($C27,$P$7:$P$9))   <- as written in G27  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: G=206550
    H  =$E27/sumif($C$2:$C$27,$C27,$E$2:$E$27)*index($Q$10:$Q$12,match($C27,$P$10:$P$12))   <- as written in H27  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: H=51637.5
    I  =sum(E27:H27)*$Q$3   <- as written in I27  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: I=857182.5
    J  =sum(E27:I27)   <- as written in J27  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: J=8000370
    K:L  entered values: K=0, L=0  fmt "$"#,##0
    M  =J27-K27   <- as written in M27  (pattern 7 of 7 in this row)  fmt "$"#,##0
        values: M=8000370
[28] A="Total" | O="Maintain 2021 scale in Nigeria" | P="2023-24"
    E:K,M  =SUM(E2:E27)   <- as written in E28  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=186732769.2, F=3734655.383, G=5714022.737, H=1428505.684, I=23713194.36, J=221323147.3, K=74269911.63, M=147053235.7
    Q  ='RFMF projections'!E12   <- as written in Q28  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: Q=55.74475007
    R  =Q28/sum(Q$28:Q$33)   <- as written in R28  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.6974101728
    L,N  EMPTY (no value, no formula)
[29] A="Total with overhead" | O="Expand and maintain expansion in Nigeria" | P="2022-24"
    E  =E28*(1+Q3)   <- as written in E29  (pattern 1 of 7 in this row)  fmt "$"#,##0
        values: E=209140701.5
    F  =F28*(1+Q3)   <- as written in F29  (pattern 2 of 7 in this row)  fmt "$"#,##0
        values: F=4182814.029
    G  =G28*(1+Q3)   <- as written in G29  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: G=6399705.465
    H  =H28*(1+Q3)   <- as written in H29  (pattern 4 of 7 in this row)  fmt "$"#,##0
        values: H=1599926.366
    J  =sum(E29:H29)   <- as written in J29  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: J=221323147.3
    Q  ='RFMF projections'!E15   <- as written in Q29  (pattern 6 of 7 in this row)  fmt #,##0.0
        values: Q=11.7613517
    R  =Q29/sum(Q$28:Q$33)   <- as written in R29  (pattern 7 of 7 in this row)  fmt 0%
        values: R=0.1471436559
    I,K:N  EMPTY (no value, no formula)
[30] A="Total, excluding some future costs in new countries" [note] | O="Maintain 2021 scale in Burkina Faso"
    E:K,M  =sum(E2:E21)   <- as written in E30  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=155097769.2, F=3101955.383, G=4745991.737, H=1186497.934, I=19695865.71, J=183828079.9, K=74269911.63, M=109558168.3
    P  entered values: P=2023  fmt 0
    Q  ='RFMF projections'!C10   <- as written in Q30  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: Q=7.351996155
    R  =Q30/sum(Q$28:Q$33)   <- as written in R30  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.09197918911
    L,N  EMPTY (no value, no formula)
[31] A="Excluded future costs only" | O="Maintain 2021 scale in Chad"
    J  =J28-J30   <- as written in J31  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=37495067.4
    P  entered values: P=2023  fmt 0
    Q  ='RFMF projections'!C11   <- as written in Q31  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: Q=3.84098288
    R  =Q31/sum(Q$28:Q$33)   <- as written in R31  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.04805368274
    K:N  EMPTY (no value, no formula)
[32] O="Maintain 2021 scale in Togo"
    P  entered values: P=2023  fmt 0
    Q  ='RFMF projections'!C13   <- as written in Q32  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: Q=0.9949537118
    R  =Q32/sum(Q$28:Q$33)   <- as written in R32  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.01244764465
[33] A="Total by year" | O="Piloting new countries"
    C  entered values: C=2022
    J  =sumif($C$2:$C$27,C33,$J$2:$J$27)   <- as written in J33  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: J=63367459.36
    K  =sumif($C$2:$C$27,C33,$K$2:$K$27)   <- as written in K33  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: K=54525225.51
    M  =J33-K33   <- as written in M33  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: M=8842233.857
    P  entered values: P=2022  fmt 0
    Q  ='RFMF projections'!B16   <- as written in Q33  (pattern 4 of 5 in this row)  fmt 0.0
        values: Q=0.237048
    R  =Q33/sum(Q$28:Q$33)   <- as written in R33  (pattern 5 of 5 in this row)  fmt 0%
        values: R=0.002965654818
    D:I,L,N  EMPTY (no value, no formula)
[34] O="Maintain 2021 scale in Burkina Faso"
    C  entered values: C=2023
    J  =sumif($C$2:$C$27,C34,$J$2:$J$27)   <- as written in J34  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: J=73676078.63
    K  =sumif($C$2:$C$27,C34,$K$2:$K$27)   <- as written in K34  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: K=19744686.13
    M  =J34-K34   <- as written in M34  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: M=53931392.5
    P  entered values: P=2024  fmt 0
    Q  ='RFMF projections'!D10   <- as written in Q34  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: Q=11.78304428
    D:I,L,N  EMPTY (no value, no formula)
[35] O="Maintain 2021 scale in Chad"
    C  entered values: C=2024
    J  =sumif($C$2:$C$27,C35,$J$2:$J$27)   <- as written in J35  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: J=84279609.34
    K  =sumif($C$2:$C$27,C35,$K$2:$K$27)   <- as written in K35  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: K=0
    M  =J35-K35   <- as written in M35  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: M=84279609.34
    P  entered values: P=2024  fmt 0
    Q  ='RFMF projections'!D11   <- as written in Q35  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: Q=6.505423538
    D:I,L,N  EMPTY (no value, no formula)
[36] O="Maintain 2021 scale in Togo"
    P  entered values: P=2024  fmt 0
    Q  ='RFMF projections'!D13   <- as written in Q36  fmt #,##0.0
        values: Q=1.572240356
[37] A="Total, excluding some future costs in new countries" [note] | O="Scale up in Mozambique" | P="2022-23"
    C  entered values: C=2022
    J  =sumif($C$2:$C$21,C37,$J$2:$J$21)   <- as written in J37  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: J=63367459.36
    K  =sumif($C$2:$C$21,C37,$K$2:$K$21)   <- as written in K37  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: K=54525225.51
    M  =J37-K37   <- as written in M37  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: M=8842233.857
    Q  ='RFMF projections'!E14   <- as written in Q37  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: Q=9.7663776
    D:I,L,N  EMPTY (no value, no formula)
[38] O="Total"
    C  entered values: C=2023
    J  =sumif($C$2:$C$21,C38,$J$2:$J$21)   <- as written in J38  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: J=61853309.63
    K  =sumif($C$2:$C$21,C38,$K$2:$K$21)   <- as written in K38  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: K=19744686.13
    M  =J38-K38   <- as written in M38  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: M=42108623.5
    Q  =sum(Q28:Q37)   <- as written in Q38  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: Q=109.5581683
    D:I,L,N,P  EMPTY (no value, no formula)
[39] O="Total for bolded opportunities"
    C  entered values: C=2024
    J  =sumif($C$2:$C$21,C39,$J$2:$J$21)   <- as written in J39  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: J=58607310.94
    K  =sumif($C$2:$C$21,C39,$K$2:$K$21)   <- as written in K39  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: K=0
    M  =J39-K39   <- as written in M39  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: M=58607310.94
    Q  =sum(Q28:Q33)   <- as written in Q39  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: Q=79.93108252
    D:I,L,N,P  EMPTY (no value, no formula)
[41] A="Total by location" | B="Burkina Faso" | C="2022-24"
    J  =sumif($B$2:$B$27,B41,$J$2:$J$27)   <- as written in J41  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=34817515.51
    K  =sumif($B$2:$B$27,B41,$K$2:$K$27)   <- as written in K41  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=15682475.07
    M  =J41-K41   <- as written in M41  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=19135040.44
    L  EMPTY (no value, no formula)
[42] B="Chad" | C="2022-24"
    J  =sumif($B$2:$B$27,B42,$J$2:$J$27)   <- as written in J42  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=18592670.26
    K  =sumif($B$2:$B$27,B42,$K$2:$K$27)   <- as written in K42  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=8246263.845
    M  =J42-K42   <- as written in M42  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=10346406.42
    L  EMPTY (no value, no formula)
[43] B="Nigeria" | C="2022-24"
    J  =sumif($B$2:$B$27,B43,$J$2:$J$27)   <- as written in J43  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=111618034.1
    K  =sumif($B$2:$B$27,B43,$K$2:$K$27)   <- as written in K43  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=44111932.29
    M  =J43-K43   <- as written in M43  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=67506101.77
    L  EMPTY (no value, no formula)
[44] B="Togo" | C="2022-24"
    J  =sumif($B$2:$B$27,B44,$J$2:$J$27)   <- as written in J44  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=4712047.594
    K  =sumif($B$2:$B$27,B44,$K$2:$K$27)   <- as written in K44  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=2144853.526
    M  =J44-K44   <- as written in M44  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=2567194.068
    L  EMPTY (no value, no formula)
[45] B="Mozambique" | C="2022-24"
    J  =sumif($B$2:$B$27,B45,$J$2:$J$27)   <- as written in J45  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=33337835.73
    K  =sumif($B$2:$B$27,B45,$K$2:$K$27)   <- as written in K45  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=1988237.73
    M  =J45-K45   <- as written in M45  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=31349598
    L  EMPTY (no value, no formula)
[46] B="Uganda" | C="2022-24"
    J  =sumif($B$2:$B$27,B46,$J$2:$J$27)   <- as written in J46  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=8407552.17
    K  =sumif($B$2:$B$27,B46,$K$2:$K$27)   <- as written in K46  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=2096149.17
    M  =J46-K46   <- as written in M46  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=6311403
    L  EMPTY (no value, no formula)
[47] B="New country" | C="2022-24"
    J  =sumif($B$2:$B$27,B47,$J$2:$J$27)   <- as written in J47  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=9837492
    K  =sumif($B$2:$B$27,B47,$K$2:$K$27)   <- as written in K47  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=0
    M  =J47-K47   <- as written in M47  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=9837492
    L  EMPTY (no value, no formula)
[49] A="Total, excluding some future costs in new countries" [note] | B="Burkina Faso" | C="2022-24"
    J  =sumif($B$2:$B$21,B49,$J$2:$J$21)   <- as written in J49  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=34817515.51
    K  =sumif($B$2:$B$21,B49,$K$2:$K$21)   <- as written in K49  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=15682475.07
    M  =J49-K49   <- as written in M49  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=19135040.44
    L  EMPTY (no value, no formula)
[50] B="Chad" | C="2022-24"
    J  =sumif($B$2:$B$21,B50,$J$2:$J$21)   <- as written in J50  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=18592670.26
    K  =sumif($B$2:$B$21,B50,$K$2:$K$21)   <- as written in K50  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=8246263.845
    M  =J50-K50   <- as written in M50  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=10346406.42
    L  EMPTY (no value, no formula)
[51] B="Nigeria" | C="2022-24"
    J  =sumif($B$2:$B$21,B51,$J$2:$J$21)   <- as written in J51  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=111618034.1
    K  =sumif($B$2:$B$21,B51,$K$2:$K$21)   <- as written in K51  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=44111932.29
    M  =J51-K51   <- as written in M51  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=67506101.77
    L  EMPTY (no value, no formula)
[52] B="Togo" | C="2022-24"
    J  =sumif($B$2:$B$21,B52,$J$2:$J$21)   <- as written in J52  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=4712047.594
    K  =sumif($B$2:$B$21,B52,$K$2:$K$21)   <- as written in K52  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=2144853.526
    M  =J52-K52   <- as written in M52  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=2567194.068
    L  EMPTY (no value, no formula)
[53] B="Mozambique" | C="2022-24"
    J  =sumif($B$2:$B$21,B53,$J$2:$J$21)   <- as written in J53  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=11754615.33
    K  =sumif($B$2:$B$21,B53,$K$2:$K$21)   <- as written in K53  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=1988237.73
    M  =J53-K53   <- as written in M53  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=9766377.6
    L  EMPTY (no value, no formula)
[54] B="Uganda" | C="2022-24"
    J  =sumif($B$2:$B$21,B54,$J$2:$J$21)   <- as written in J54  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=2096149.17
    K  =sumif($B$2:$B$21,B54,$K$2:$K$21)   <- as written in K54  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=2096149.17
    M  =J54-K54   <- as written in M54  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=0
    L  EMPTY (no value, no formula)
[55] B="New country" | C="2022-24"
    J  =sumif($B$2:$B$21,B55,$J$2:$J$21)   <- as written in J55  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: J=237048
    K  =sumif($B$2:$B$21,B55,$K$2:$K$21)   <- as written in K55  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=0
    M  =J55-K55   <- as written in M55  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=237048
    L  EMPTY (no value, no formula)
```
