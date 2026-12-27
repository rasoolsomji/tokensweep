# Calc DALY per kiln (not used)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country name" | B="Number of zigzag kilns" [note] | C="Number of kilns (ZZ + FCBTK)" [note] | D="Total kilns (FCBTK + ZZ)" [note] | E="% of region's kilns in this region" [note] | F="regional DALY from AAP (Point Estimate)" | G="total DALY from AAP across all of country /north india(point estimate)" [note] | H="% of pollution caused by kilns in this area" [note] | I="% of overall DALYs caused by kilns in this region" [note] | J="DALYs caused by kilns in this region" | K="DALY/kiln"
[2] A="IND-Uttar Pradesh"
    B  entered values: B=4174
    C  entered values: C=7510  fmt #,##0
    D  =SUM($C$2:$C$10)   <- as written in D2  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=19579
    E  =C2/D2   <- as written in E2  (pattern 2 of 8 in this row)  fmt 0.00%
        values: E=0.3835742377
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A2,'Data DALY burden from GBD'!A:A,0))   <- as written in F2  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=5603980.748
    G  =SUM($F$2:$F$10)   <- as written in G2  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H2  (pattern 5 of 8 in this row)  fmt 0.0%
        values: H=0.08
    I  =H2*E2   <- as written in I2  (pattern 6 of 8 in this row)  fmt 0.0%
        values: I=0.03068593902
    J  =I2*G2   <- as written in J2  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: J=397117.523
    K  =J2/C2   <- as written in K2  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: K=52.8784984
[3] A="IND-Bihar" | M="1. Geometric mean"
    B  entered values: B=3455
    C  entered values: C=4138  fmt #,##0
    D  =SUM($C$2:$C$10)   <- as written in D3  (pattern 1 of 9 in this row)  fmt #,##0
        values: D=19579
    E  =C3/D3   <- as written in E3  (pattern 2 of 9 in this row)  fmt 0.00%
        values: E=0.2113488942
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A3,'Data DALY burden from GBD'!A:A,0))   <- as written in F3  (pattern 3 of 9 in this row)  fmt #,##0
        values: F=1028352
    G  =SUM($F$2:$F$10)   <- as written in G3  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H3  (pattern 5 of 9 in this row)  fmt 0.0%
        values: H=0.08
    I  =H3*E3   <- as written in I3  (pattern 6 of 9 in this row)  fmt 0.0%
        values: I=0.01690791154
    J  =I3*G3   <- as written in J3  (pattern 7 of 9 in this row)  fmt #,##0.00
        values: J=218811.2264
    K  =J3/C3   <- as written in K3  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: K=52.8784984
    N  =GEOMEAN(K17:K20)   <- as written in N3  (pattern 9 of 9 in this row)  fmt #,##0.00
        values: N=23.56248211
    L  EMPTY (no value, no formula)
[4] A="IND-Haryana" | M="halved to account for seasonality" [note]
    B  entered values: B=2214
    C  entered values: C=2351  fmt #,##0
    D  =SUM($C$2:$C$10)   <- as written in D4  (pattern 1 of 9 in this row)  fmt #,##0
        values: D=19579
    E  =C4/D4   <- as written in E4  (pattern 2 of 9 in this row)  fmt 0.00%
        values: E=0.1200776342
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A4,'Data DALY burden from GBD'!A:A,0))   <- as written in F4  (pattern 3 of 9 in this row)  fmt #,##0
        values: F=869342.5574
    G  =SUM($F$2:$F$10)   <- as written in G4  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H4  (pattern 5 of 9 in this row)  fmt 0.0%
        values: H=0.08
    I  =H4*E4   <- as written in I4  (pattern 6 of 9 in this row)  fmt 0.0%
        values: I=0.009606210736
    J  =I4*G4   <- as written in J4  (pattern 7 of 9 in this row)  fmt #,##0.00
        values: J=124317.3497
    K  =J4/C4   <- as written in K4  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: K=52.8784984
    N  =N3/2   <- as written in N4  (pattern 9 of 9 in this row)  fmt #,##0.00
        values: N=11.78124106
    L  EMPTY (no value, no formula)
[5] A="IND-Punjab"
    B  entered values: B=2045
    C  entered values: C=2327  fmt #,##0
    D  =SUM($C$2:$C$10)   <- as written in D5  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=19579
    E  =C5/D5   <- as written in E5  (pattern 2 of 8 in this row)  fmt 0.00%
        values: E=0.118851831
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A5,'Data DALY burden from GBD'!A:A,0))   <- as written in F5  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=953977.1203
    G  =SUM($F$2:$F$10)   <- as written in G5  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H5  (pattern 5 of 8 in this row)  fmt 0.0%
        values: H=0.08
    I  =H5*E5   <- as written in I5  (pattern 6 of 8 in this row)  fmt 0.0%
        values: I=0.009508146483
    J  =I5*G5   <- as written in J5  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: J=123048.2658
    K  =J5/C5   <- as written in K5  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: K=52.8784984
[6] A="IND-West Bengal" | M="2. Arithmetic mean"
    B  entered values: B=1626
    C  entered values: C=2291  fmt #,##0
    D  =SUM($C$2:$C$10)   <- as written in D6  (pattern 1 of 9 in this row)  fmt #,##0
        values: D=19579
    E  =C6/D6   <- as written in E6  (pattern 2 of 9 in this row)  fmt 0.00%
        values: E=0.1170131263
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A6,'Data DALY burden from GBD'!A:A,0))   <- as written in F6  (pattern 3 of 9 in this row)  fmt #,##0
        values: F=1816109.427
    G  =SUM($F$2:$F$10)   <- as written in G6  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H6  (pattern 5 of 9 in this row)  fmt 0.0%
        values: H=0.08
    I  =H6*E6   <- as written in I6  (pattern 6 of 9 in this row)  fmt 0.0%
        values: I=0.009361050105
    J  =I6*G6   <- as written in J6  (pattern 7 of 9 in this row)  fmt #,##0.00
        values: J=121144.6398
    K  =J6/C6   <- as written in K6  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: K=52.8784984
    N  =AVERAGE(K17:K20)   <- as written in N6  (pattern 9 of 9 in this row)  fmt #,##0.00
        values: N=26.97356105
    L  EMPTY (no value, no formula)
[7] A="IND-Jharkhand" | M="halved to account for seasonality"
    B:C  entered values: B=57, C=366
    D  =SUM($C$2:$C$10)   <- as written in D7  (pattern 1 of 9 in this row)  fmt #,##0
        values: D=19579
    E  =C7/D7   <- as written in E7  (pattern 2 of 9 in this row)  fmt 0.00%
        values: E=0.01869349814
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A7,'Data DALY burden from GBD'!A:A,0))   <- as written in F7  (pattern 3 of 9 in this row)  fmt #,##0
        values: F=412218.1
    G  =SUM($F$2:$F$10)   <- as written in G7  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H7  (pattern 5 of 9 in this row)  fmt 0.0%
        values: H=0.08
    I  =H7*E7   <- as written in I7  (pattern 6 of 9 in this row)  fmt 0.0%
        values: I=0.001495479851
    J  =I7*G7   <- as written in J7  (pattern 7 of 9 in this row)  fmt #,##0.00
        values: J=19353.53042
    K  =J7/C7   <- as written in K7  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: K=52.8784984
    N  =N6/2   <- as written in N7  (pattern 9 of 9 in this row)  fmt #,##0.00
        values: N=13.48678053
    L  EMPTY (no value, no formula)
[8] A="IND-Uttarakhand"
    B:C  entered values: B=164, C=233
    D  =SUM($C$2:$C$10)   <- as written in D8  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=19579
    E  =C8/D8   <- as written in E8  (pattern 2 of 8 in this row)  fmt 0.00%
        values: E=0.01190050564
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A8,'Data DALY burden from GBD'!A:A,0))   <- as written in F8  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=451425.2697
    G  =SUM($F$2:$F$10)   <- as written in G8  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H8  (pattern 5 of 8 in this row)  fmt 0.0%
        values: H=0.08
    I  =H8*E8   <- as written in I8  (pattern 6 of 8 in this row)  fmt 0.0%
        values: I=0.0009520404515
    J  =I8*G8   <- as written in J8  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: J=12320.69013
    K  =J8/C8   <- as written in K8  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: K=52.8784984
[9] A="IND-Madhya Pradesh"
    B:C  entered values: B=73, C=212
    D  =SUM($C$2:$C$10)   <- as written in D9  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=19579
    E  =C9/D9   <- as written in E9  (pattern 2 of 8 in this row)  fmt 0.00%
        values: E=0.01082792788
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A9,'Data DALY burden from GBD'!A:A,0))   <- as written in F9  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=1651685.725
    G  =SUM($F$2:$F$10)   <- as written in G9  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H9  (pattern 5 of 8 in this row)  fmt 0.0%
        values: H=0.08
    I  =H9*E9   <- as written in I9  (pattern 6 of 8 in this row)  fmt 0.0%
        values: I=0.0008662342306
    J  =I9*G9   <- as written in J9  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: J=11210.24166
    K  =J9/C9   <- as written in K9  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: K=52.8784984
[10] A="IND-Himachal Pradesh" | M="geometric mean us + Eil"
    B:C  entered values: B=133, C=151
    D  =SUM($C$2:$C$10)   <- as written in D10  (pattern 1 of 9 in this row)  fmt #,##0
        values: D=19579
    E  =C10/D10   <- as written in E10  (pattern 2 of 9 in this row)  fmt 0.00%
        values: E=0.007712344859
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A10,'Data DALY burden from GBD'!A:A,0))   <- as written in F10  (pattern 3 of 9 in this row)  fmt #,##0
        values: F=154260.5546
    G  =SUM($F$2:$F$10)   <- as written in G10  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("India",'% air pollution caused by kilns'!A:A,0))   <- as written in H10  (pattern 5 of 9 in this row)  fmt 0.0%
        values: H=0.08
    I  =H10*E10   <- as written in I10  (pattern 6 of 9 in this row)  fmt 0.0%
        values: I=0.0006169875887
    J  =I10*G10   <- as written in J10  (pattern 7 of 9 in this row)  fmt #,##0.00
        values: J=7984.653259
    K  =J10/C10   <- as written in K10  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: K=52.8784984
    N  =GEOMEAN(N4,D29)   <- as written in N10  (pattern 9 of 9 in this row)  fmt #,##0.00
        values: N=11.78124106
    L  EMPTY (no value, no formula)
[11] A="PAK-Azad Kashmir"
    B:C  entered values: B=1, C=59
    D  =SUM($C$11:$C$16)   <- as written in D11  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=11277
    E  =C11/D11   <- as written in E11  (pattern 2 of 8 in this row)  fmt 0.00%
        values: E=0.005231887913
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A11,'Data DALY burden from GBD'!A:A,0))   <- as written in F11  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=81489.25154
    G  =INDEX(G:G,MATCH("Pakistan",A:A,0))   <- as written in G11  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=4376825.034
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("Pakistan",'% air pollution caused by kilns'!A:A,0))   <- as written in H11  (pattern 5 of 8 in this row)  fmt 0.0%
        values: H=0.06
    I  =H11*E11   <- as written in I11  (pattern 6 of 8 in this row)  fmt 0.0%
        values: I=0.0003139132748
    J  =I11*G11   <- as written in J11  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: J=1373.94348
    K  =J11/C11   <- as written in K11  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: K=23.28717762
[12] A="PAK-Balochistan" | M="conservative"
    B:C  entered values: B=0, C=10
    D  =SUM($C$11:$C$16)   <- as written in D12  (pattern 1 of 9 in this row)  fmt #,##0
        values: D=11277
    E  =C12/D12   <- as written in E12  (pattern 2 of 9 in this row)  fmt 0.00%
        values: E=0.0008867606633
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A12,'Data DALY burden from GBD'!A:A,0))   <- as written in F12  (pattern 3 of 9 in this row)  fmt #,##0
        values: F=171505.7376
    G  =INDEX(G:G,MATCH("Pakistan",A:A,0))   <- as written in G12  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=4376825.034
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("Pakistan",'% air pollution caused by kilns'!A:A,0))   <- as written in H12  (pattern 5 of 9 in this row)  fmt 0.0%
        values: H=0.06
    I  =H12*E12   <- as written in I12  (pattern 6 of 9 in this row)  fmt 0.0%
        values: I=5.32056398e-05
    J  =I12*G12   <- as written in J12  (pattern 7 of 9 in this row)  fmt #,##0.00
        values: J=232.8717762
    K  =J12/C12   <- as written in K12  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: K=23.28717762
    N  =N10   <- as written in N12  (pattern 9 of 9 in this row)  fmt #,##0.00
        values: N=11.78124106
    L  EMPTY (no value, no formula)
[13] A="PAK-Islamabad" | M="our calculation"
    B:C  entered values: B=1, C=28
    D  =SUM($C$11:$C$16)   <- as written in D13  (pattern 1 of 9 in this row)  fmt #,##0
        values: D=11277
    E  =C13/D13   <- as written in E13  (pattern 2 of 9 in this row)  fmt 0.00%
        values: E=0.002482929857
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A13,'Data DALY burden from GBD'!A:A,0))   <- as written in F13  (pattern 3 of 9 in this row)  fmt #,##0
        values: F=35876.79482
    G  =INDEX(G:G,MATCH("Pakistan",A:A,0))   <- as written in G13  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=4376825.034
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("Pakistan",'% air pollution caused by kilns'!A:A,0))   <- as written in H13  (pattern 5 of 9 in this row)  fmt 0.0%
        values: H=0.06
    I  =H13*E13   <- as written in I13  (pattern 6 of 9 in this row)  fmt 0.0%
        values: I=0.0001489757914
    J  =I13*G13   <- as written in J13  (pattern 7 of 9 in this row)  fmt #,##0.00
        values: J=652.0409734
    K  =J13/C13   <- as written in K13  (pattern 8 of 9 in this row)  fmt #,##0.00
        values: K=23.28717762
    N  =N4   <- as written in N13  (pattern 9 of 9 in this row)  fmt #,##0.00
        values: N=11.78124106
    L  EMPTY (no value, no formula)
[14] A="PAK-Khyber-Pakhtunkhwa"
    B:C  entered values: B=8, C=850
    D  =SUM($C$11:$C$16)   <- as written in D14  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=11277
    E  =C14/D14   <- as written in E14  (pattern 2 of 8 in this row)  fmt 0.00%
        values: E=0.07537465638
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A14,'Data DALY burden from GBD'!A:A,0))   <- as written in F14  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=761460.9956
    G  =INDEX(G:G,MATCH("Pakistan",A:A,0))   <- as written in G14  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=4376825.034
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("Pakistan",'% air pollution caused by kilns'!A:A,0))   <- as written in H14  (pattern 5 of 8 in this row)  fmt 0.0%
        values: H=0.06
    I  =H14*E14   <- as written in I14  (pattern 6 of 8 in this row)  fmt 0.0%
        values: I=0.004522479383
    J  =I14*G14   <- as written in J14  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: J=19794.10098
    K  =J14/C14   <- as written in K14  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: K=23.28717762
[15] A="PAK-Punjab"
    B  entered values: B=1299
    C  entered values: C=9491  fmt #,##0
    D  =SUM($C$11:$C$16)   <- as written in D15  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=11277
    E  =C15/D15   <- as written in E15  (pattern 2 of 8 in this row)  fmt 0.00%
        values: E=0.8416245455
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A15,'Data DALY burden from GBD'!A:A,0))   <- as written in F15  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=2105530.318
    G  =INDEX(G:G,MATCH("Pakistan",A:A,0))   <- as written in G15  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=4376825.034
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("Pakistan",'% air pollution caused by kilns'!A:A,0))   <- as written in H15  (pattern 5 of 8 in this row)  fmt 0.0%
        values: H=0.06
    I  =H15*E15   <- as written in I15  (pattern 6 of 8 in this row)  fmt 0.0%
        values: I=0.05049747273
    J  =I15*G15   <- as written in J15  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: J=221018.6028
    K  =J15/C15   <- as written in K15  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: K=23.28717762
[16] A="PAK-Sindh"
    B:C  entered values: B=4, C=839
    D  =SUM($C$11:$C$16)   <- as written in D16  (pattern 1 of 8 in this row)  fmt #,##0
        values: D=11277
    E  =C16/D16   <- as written in E16  (pattern 2 of 8 in this row)  fmt 0.00%
        values: E=0.07439921965
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A16,'Data DALY burden from GBD'!A:A,0))   <- as written in F16  (pattern 3 of 8 in this row)  fmt #,##0
        values: F=1220961.936
    G  =INDEX(G:G,MATCH("Pakistan",A:A,0))   <- as written in G16  (pattern 4 of 8 in this row)  fmt #,##0
        values: G=4376825.034
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH("Pakistan",'% air pollution caused by kilns'!A:A,0))   <- as written in H16  (pattern 5 of 8 in this row)  fmt 0.0%
        values: H=0.06
    I  =H16*E16   <- as written in I16  (pattern 6 of 8 in this row)  fmt 0.0%
        values: I=0.004463953179
    J  =I16*G16   <- as written in J16  (pattern 7 of 8 in this row)  fmt #,##0.00
        values: J=19537.94203
    K  =J16/C16   <- as written in K16  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: K=23.28717762
[17] A="Nepal"
    B  entered values: B=263
    C  entered values: C=1236  fmt #,##0
    D,G  =C17   <- as written in D17  (pattern 1 of 7 in this row)  fmt #,##0
        values: D=1236, G=363339.4547
    E  =C17/D17   <- as written in E17  (pattern 2 of 7 in this row)  fmt 0.00%
        values: E=1
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A17,'Data DALY burden from GBD'!A:A,0))   <- as written in F17  (pattern 3 of 7 in this row)  fmt #,##0
        values: F=363339.4547
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH(A17,'% air pollution caused by kilns'!A:A,0))   <- as written in H17  (pattern 4 of 7 in this row)  fmt 0.0%
        values: H=0.05
    I  =H17*E17   <- as written in I17  (pattern 5 of 7 in this row)  fmt 0%
        values: I=0.05
    J  =I17*G17   <- as written in J17  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: J=18166.97273
    K  =J17/C17   <- as written in K17  (pattern 7 of 7 in this row)  fmt #,##0.00
        values: K=14.698198
[18] A="Bangladesh"
    B  entered values: B=5011
    C  entered values: C=6978  fmt #,##0
    D,G  =C18   <- as written in D18  (pattern 1 of 7 in this row)  fmt #,##0
        values: D=6978, G=1188379.231
    E  =C18/D18   <- as written in E18  (pattern 2 of 7 in this row)  fmt 0.00%
        values: E=1
    F  =INDEX('Data DALY burden from GBD'!O:O,MATCH(A18,'Data DALY burden from GBD'!A:A,0))   <- as written in F18  (pattern 3 of 7 in this row)  fmt #,##0
        values: F=1188379.231
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH(A18,'% air pollution caused by kilns'!A:A,0))   <- as written in H18  (pattern 4 of 7 in this row)  fmt 0.0%
        values: H=0.1
    I  =H18*E18   <- as written in I18  (pattern 5 of 7 in this row)  fmt 0%
        values: I=0.1
    J  =I18*G18   <- as written in J18  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: J=118837.9231
    K  =J18/C18   <- as written in K18  (pattern 7 of 7 in this row)  fmt #,##0.00
        values: K=17.03037018
[19] A="India"
    B  entered values: B=13941
    C  entered values: C=19579  fmt #,##0
    D,G  =C19   <- as written in D19  (pattern 1 of 7 in this row)  fmt #,##0
        values: D=19579, G=12941351.5
    E  =C19/D19   <- as written in E19  (pattern 2 of 7 in this row)  fmt 0.00%
        values: E=1
    F  =SUM(F2:F10)   <- as written in F19  (pattern 3 of 7 in this row)  fmt #,##0
        values: F=12941351.5
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH(A19,'% air pollution caused by kilns'!A:A,0))   <- as written in H19  (pattern 4 of 7 in this row)  fmt 0.0%
        values: H=0.08
    I  =H19*E19   <- as written in I19  (pattern 5 of 7 in this row)  fmt 0%
        values: I=0.08
    J  =I19*G19   <- as written in J19  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: J=1035308.12
    K  =J19/C19   <- as written in K19  (pattern 7 of 7 in this row)  fmt #,##0.00
        values: K=52.8784984
[20] A="Pakistan"
    B  entered values: B=1313
    C  entered values: C=11277  fmt #,##0
    D,G  =C20   <- as written in D20  (pattern 1 of 7 in this row)  fmt #,##0
        values: D=11277, G=4376825.034
    E  =C20/D20   <- as written in E20  (pattern 2 of 7 in this row)  fmt 0.00%
        values: E=1
    F  =SUM(F11:F16)   <- as written in F20  (pattern 3 of 7 in this row)  fmt #,##0
        values: F=4376825.034
    H  =INDEX('% air pollution caused by kilns'!B:B,MATCH(A20,'% air pollution caused by kilns'!A:A,0))   <- as written in H20  (pattern 4 of 7 in this row)  fmt 0.0%
        values: H=0.06
    I  =H20*E20   <- as written in I20  (pattern 5 of 7 in this row)  fmt 0%
        values: I=0.06
    J  =I20*G20   <- as written in J20  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: J=262609.502
    K  =J20/C20   <- as written in K20  (pattern 7 of 7 in this row)  fmt #,##0.00
        values: K=23.28717762
[22] B="Value" | C="Unit" | D="Source" | E="Notes"
[23] A="DALYs per kiln due to PM2.5"
[24] A="Particulate matter emission (PM2.5) reduction" | C="kg/kiln/year" | D="Brooks"
    B  entered values: B=450  fmt #,##0
[25] A="% reduction in PM2.5" | D="Brooks"
    B  entered values: B=0.09  fmt 0%
[26] A="PM2.5 DALY/kg" | D="Source"
    B  entered values: B=0.003  fmt 0.00E+00
[27] A="DALYs due to PM2.5 per kiln per year" | C="DALYs" | E="-> Similar to above estimate"
    B  =B24*B26/B25   <- as written in B27  fmt #,##0.00
        values: B=15
[29] A="DALYs per kiln due to SO2"
[30] A="SO2 emission reduction - estimate 1" | C="kg/kiln/year" | D="Source" | E="See fig 3 at bottom, similar SO2 as PM2.5 emissions"
    B  entered values: B=450
[31] A="Total bricks produced per kiln" | C="bricks/year" | D="Brooks, table S24"
    B  =61.52*100000   <- as written in B31  fmt #,##0
        values: B=6152000
[32] A="Weight of a brick" | C="kg" | D="Google" | E="Multiple sources agree"
    B  entered values: B=3  fmt #,##0.00
[33] A="Grams of SO2 per kg of brick" | C="g/kg" | D="https://www.sciencedirect.com/science/article/pii/S1352231014006888" | E="Table 4. I wasn't sure which kiln type to use so I average the first three"
    B  =AVERAGE(0.52,0.06,0.24)   <- as written in B33  fmt #,##0.00
        values: B=0.2733333333
[34] A="Relative reduction in SO2" | D="Brooks" | E="Assuming that SO2 reduction is proportional to the reduction in coal use"
    B  entered values: B=0.115  fmt 0.00%
[35] A="SO2 emission reduction - estimate 2" | C="kg/kiln/year"
    B  =B31*B32*B33/1000*B34   <- as written in B35  fmt #,##0
        values: B=580.1336
[36] A="SO2 emission reduction - average"
    B  =AVERAGE(B30,B35)   <- as written in B36  fmt #,##0.00
        values: B=515.0668
[37] A="SO2 DALY/kg" | D="Source"
    B  entered values: B=0.0009  fmt 0.00E+00
[38] A="DALYs due to SO2 per kiln per year" | C="DALYs"
    B  =B36*B37/B34   <- as written in B38  fmt #,##0.00
        values: B=4.030957565
[40] A="DALYs per kiln"
[41] A="Total" | C="DALYs"
    B  =B27+B38   <- as written in B41  fmt #,##0.00
        values: B=19.03095757
```
