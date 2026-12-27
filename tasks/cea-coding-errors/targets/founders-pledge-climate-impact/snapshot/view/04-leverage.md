# Leverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="IMPORTED"
[3]
    A:H  =Politics!A4   <- as written in A3
        values: A=, B=Probabilities, C=, D=, E=, F=, G=, H=
[4]
    A:H  =Politics!A5   <- as written in A4
        values: A=, B=Executive Control, C=, D=Legislative Politics, E=, F=, G=, H=
[5]
    A:H  =Politics!A6   <- as written in A5
        values: A=Year, B=Democratic Presidency, C=Republican Presidency, D=D Trifecta, E=Divided Gov - cooperative, F=Divided Gov - obstruction, G=R Trifecta, H=
[6]
    A:G  entered values: A=2020, B=0, C=1, D=0, E=0, F=1, G=0
[7]
    A:H  =Politics!A7   <- as written in A7
        values: A=2021, B=1, C=0, D=0.16, E=0.21, F=0.63, G=0, H=
[8]
    A:H  =Politics!A8   <- as written in A8
        values: A=2022, B=1, C=0, D=0.16, E=0.21, F=0.63, G=0, H=
[9]
    A:H  =Politics!A9   <- as written in A9
        values: A=2023, B=1, C=0, D=0.125, E=0.21875, F=0.65625, G=0, H=
[10]
    A:H  =Politics!A10   <- as written in A10
        values: A=2024, B=1, C=0, D=0.125, E=0.21875, F=0.65625, G=0, H=
[11]
    A:H  =Politics!A11   <- as written in A11
        values: A=2025, B=0.625, C=0.375, D=0.084375, E=0.20078125, F=0.60234375, G=0.1125, H=
[12]
    A:H  =Politics!A12   <- as written in A12
        values: A=2026, B=0.625, C=0.375, D=0.084375, E=0.20078125, F=0.60234375, G=0.1125, H=
[13]
    A:H  =Politics!A13   <- as written in A13
        values: A=2027, B=0.625, C=0.375, D=0.06125, E=0.220625, F=0.661875, G=0.05625, H=
[14]
    A:H  =Politics!A14   <- as written in A14
        values: A=2028, B=0.625, C=0.375, D=0.06125, E=0.220625, F=0.661875, G=0.05625, H=
[15]
    A:H  =Politics!A15   <- as written in A15
        values: A=2029, B=0.3625, C=0.6375, D=0.09609375, E=0.1600585938, F=0.4801757813, G=0.263671875, H=
[16]
    A:H  =Politics!A16   <- as written in A16
        values: A=2030, B=0.3625, C=0.6375, D=0.09609375, E=0.1600585938, F=0.4801757813, G=0.263671875, H=
[17]
    A:H  =Politics!A17   <- as written in A17
        values: A=, B=, C=, D=, E=, F=, G=, H=
[19] A="VALUE"
[20]
    B:G  =Value!B19   <- as written in B20
        values: B=13.26315789, C=4.684210526, D=18.36842105, E=9.973684211, F=4.342105263, G=3.552631579
[21] A="SPECIAL MOMENTS"
[22]
    A:G  entered values: A=2020, B=1, C=1, D=1, E=1, F=1, G=1
[23]
    A:G  entered values: A=2021, B=1.2, C=1, D=3, E=2, F=1, G=1
[24]
    A:G  entered values: A=2022, B=1, C=1, D=1.5, E=1.125, F=1, G=1
[25]
    A:G  entered values: A=2023, B=1, C=1, D=1, E=1, F=1, G=1
[26]
    A:G  entered values: A=2024, B=1, C=1, D=1, E=1, F=1, G=1
[27]
    A:G  entered values: A=2025, B=1, C=1, D=1, E=1, F=1, G=1
[28]
    A:G  entered values: A=2026, B=1, C=1, D=1, E=1, F=1, G=1
[29]
    A:G  entered values: A=2027, B=1, C=1, D=1, E=1, F=1, G=1
[30]
    A:G  entered values: A=2028, B=1, C=1, D=1, E=1, F=1, G=1
[31]
    A:G  entered values: A=2029, B=1, C=1, D=1, E=1, F=1, G=1
[32]
    A:G  entered values: A=2030, B=1, C=1, D=1, E=1, F=1, G=1
[34] A="AFFECTABILITY" | I="First term President?" | J="Year in cycle" | K="Cycle factor" | L="Expected affectability" | N="Affectability of overall pie"
[35] N="Year" | O="Non-budget" | P="Budget" | R="If budget is 1/3" | S="Normalized at 2021"
    A,I:K  entered values: A=2020, I=1, J=4, K=0.33
    B:G  =$L35   <- as written in B35  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.33, C=0.33, D=0.33, E=0.33, F=0.33, G=0.33
    L  =K35*I35+(1-I35)*K35*$O$45   <- as written in L35  (pattern 2 of 2 in this row)  fmt 0.00
        values: L=0.33
    H  EMPTY (no value, no formula)
[36]
    A,J:K,N:P  entered values: A=2021, J=1, K=1, N=2021, O=40, P=25
    B:G  =$L36   <- as written in B36  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=1, C=1, D=1, E=1, F=1, G=1
    I  =Politics!L7   <- as written in I36  (pattern 2 of 5 in this row)
        values: I=1
    L  =K36*I36+(1-I36)*K36*$O$45   <- as written in L36  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=1
    R  =(O36*2+P36)/3   <- as written in R36  (pattern 4 of 5 in this row)
        values: R=35
    S  =R36/$R$36   <- as written in S36  (pattern 5 of 5 in this row)  fmt 0.00
        values: S=1
    H,M,Q  EMPTY (no value, no formula)
[37]
    A,J:K,N:P  entered values: A=2022, J=2, K=0.71, N=2022, O=25, P=25
    B:G  =$L37   <- as written in B37  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=0.71, C=0.71, D=0.71, E=0.71, F=0.71, G=0.71
    I  =Politics!L8   <- as written in I37  (pattern 2 of 5 in this row)
        values: I=1
    L  =K37*I37+(1-I37)*K37*$O$45   <- as written in L37  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=0.71
    R  =(O37*2+P37)/3   <- as written in R37  (pattern 4 of 5 in this row)  fmt 0
        values: R=25
    S  =R37/$R$36   <- as written in S37  (pattern 5 of 5 in this row)  fmt 0.00
        values: S=0.7142857143
    H,M,Q  EMPTY (no value, no formula)
[38]
    A,J:K,N:P  entered values: A=2023, J=3, K=0.71, N=2023, O=25, P=25
    B:G  =$L38   <- as written in B38  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=0.71, C=0.71, D=0.71, E=0.71, F=0.71, G=0.71
    I  =Politics!L9   <- as written in I38  (pattern 2 of 5 in this row)
        values: I=1
    L  =K38*I38+(1-I38)*K38*$O$45   <- as written in L38  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=0.71
    R  =(O38*2+P38)/3   <- as written in R38  (pattern 4 of 5 in this row)  fmt 0
        values: R=25
    S  =R38/$R$36   <- as written in S38  (pattern 5 of 5 in this row)  fmt 0.00
        values: S=0.7142857143
    H,M,Q  EMPTY (no value, no formula)
[39]
    A,J:K,N:P  entered values: A=2024, J=4, K=0.33, N=2024, O=5, P=25
    B:G  =$L39   <- as written in B39  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=0.33, C=0.33, D=0.33, E=0.33, F=0.33, G=0.33
    I  =Politics!L10   <- as written in I39  (pattern 2 of 5 in this row)
        values: I=1
    L  =K39*I39+(1-I39)*K39*$O$45   <- as written in L39  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=0.33
    R  =(O39*2+P39)/3   <- as written in R39  (pattern 4 of 5 in this row)  fmt 0
        values: R=11.66666667
    S  =R39/$R$36   <- as written in S39  (pattern 5 of 5 in this row)  fmt 0.00
        values: S=0.3333333333
    H,M,Q  EMPTY (no value, no formula)
[40]
    A,J:K,N:P  entered values: A=2025, J=1, K=1, N=2025, O=40, P=25
    B:G  =$L40   <- as written in B40  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=0.9025, C=0.9025, D=0.9025, E=0.9025, F=0.9025, G=0.9025
    I  =Politics!L11   <- as written in I40  (pattern 2 of 5 in this row)
        values: I=0.675
    L  =K40*I40+(1-I40)*K40*$O$45   <- as written in L40  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=0.9025
    R  =(O40*2+P40)/3   <- as written in R40  (pattern 4 of 5 in this row)  fmt 0
        values: R=35
    S  =R40/$R$36   <- as written in S40  (pattern 5 of 5 in this row)  fmt 0.00
        values: S=1
    H,M,Q  EMPTY (no value, no formula)
[41]
    A,J:K,N:P  entered values: A=2026, J=2, K=0.71, N=2026, O=25, P=25
    B:G  =$L41   <- as written in B41  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=0.640775, C=0.640775, D=0.640775, E=0.640775, F=0.640775, G=0.640775
    I  =Politics!L12   <- as written in I41  (pattern 2 of 5 in this row)
        values: I=0.675
    L  =K41*I41+(1-I41)*K41*$O$45   <- as written in L41  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=0.640775
    R  =(O41*2+P41)/3   <- as written in R41  (pattern 4 of 5 in this row)  fmt 0
        values: R=25
    S  =R41/$R$36   <- as written in S41  (pattern 5 of 5 in this row)  fmt 0.00
        values: S=0.7142857143
    H,M,Q  EMPTY (no value, no formula)
[42]
    A,J:K,N:P  entered values: A=2027, J=3, K=0.71, N=2027, O=25, P=25
    B:G  =$L42   <- as written in B42  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=0.640775, C=0.640775, D=0.640775, E=0.640775, F=0.640775, G=0.640775
    I  =Politics!L13   <- as written in I42  (pattern 2 of 5 in this row)
        values: I=0.675
    L  =K42*I42+(1-I42)*K42*$O$45   <- as written in L42  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=0.640775
    R  =(O42*2+P42)/3   <- as written in R42  (pattern 4 of 5 in this row)  fmt 0
        values: R=25
    S  =R42/$R$36   <- as written in S42  (pattern 5 of 5 in this row)  fmt 0.00
        values: S=0.7142857143
    H,M,Q  EMPTY (no value, no formula)
[43]
    A,J:K,N:P  entered values: A=2028, J=4, K=0.33, N=2028, O=5, P=25
    B:G  =$L43   <- as written in B43  (pattern 1 of 5 in this row)  fmt 0.00
        values: B=0.297825, C=0.297825, D=0.297825, E=0.297825, F=0.297825, G=0.297825
    I  =Politics!L14   <- as written in I43  (pattern 2 of 5 in this row)
        values: I=0.675
    L  =K43*I43+(1-I43)*K43*$O$45   <- as written in L43  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=0.297825
    R  =(O43*2+P43)/3   <- as written in R43  (pattern 4 of 5 in this row)  fmt 0
        values: R=11.66666667
    S  =R43/$R$36   <- as written in S43  (pattern 5 of 5 in this row)  fmt 0.00
        values: S=0.3333333333
    H,M,Q  EMPTY (no value, no formula)
[44]
    A,J:K  entered values: A=2029, J=1, K=1
    B:G  =$L44   <- as written in B44  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.881875, C=0.881875, D=0.881875, E=0.881875, F=0.881875, G=0.881875
    I  =Politics!L15   <- as written in I44  (pattern 2 of 3 in this row)
        values: I=0.60625
    L  =K44*I44+(1-I44)*K44*$O$45   <- as written in L44  (pattern 3 of 3 in this row)  fmt 0.00
        values: L=0.881875
    H  EMPTY (no value, no formula)
[45] N="2nd President inertia"
    A,J:K,O  entered values: A=2030, J=2, K=0.71, O=0.7
    B:G  =$L45   <- as written in B45  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.62613125, C=0.62613125, D=0.62613125, E=0.62613125, F=0.62613125, G=0.62613125
    I  =Politics!L16   <- as written in I45  (pattern 2 of 3 in this row)
        values: I=0.60625
    L  =K45*I45+(1-I45)*K45*$O$45   <- as written in L45  (pattern 3 of 3 in this row)  fmt 0.00
        values: L=0.62613125
    H,M  EMPTY (no value, no formula)
[47] A="VALUE"
[48]
    A  entered values: A=2020
    B:G  =B$20*B22*B35   <- as written in B48
        values: B=4.376842105, C=1.545789474, D=6.061578947, E=3.291315789, F=1.432894737, G=1.172368421
[49]
    A  entered values: A=2021
    B:G  =B$20*B23*B36   <- as written in B49
        values: B=15.91578947, C=4.684210526, D=55.10526316, E=19.94736842, F=4.342105263, G=3.552631579
[50]
    A  entered values: A=2022
    B:G  =B$20*B24*B37   <- as written in B50
        values: B=9.416842105, C=3.325789474, D=19.56236842, E=7.966480263, F=3.082894737, G=2.522368421
[51]
    A  entered values: A=2023
    B:G  =B$20*B25*B38   <- as written in B51
        values: B=9.416842105, C=3.325789474, D=13.04157895, E=7.081315789, F=3.082894737, G=2.522368421
[52]
    A  entered values: A=2024
    B:G  =B$20*B26*B39   <- as written in B52
        values: B=4.376842105, C=1.545789474, D=6.061578947, E=3.291315789, F=1.432894737, G=1.172368421
[53]
    A  entered values: A=2025
    B:G  =B$20*B27*B40   <- as written in B53
        values: B=11.97, C=4.2275, D=16.5775, E=9.00125, F=3.91875, G=3.20625
[54]
    A  entered values: A=2026
    B:G  =B$20*B28*B41   <- as written in B54
        values: B=8.4987, C=3.001525, D=11.770025, E=6.3908875, F=2.7823125, G=2.2764375
[55]
    A  entered values: A=2027
    B:G  =B$20*B29*B42   <- as written in B55
        values: B=8.4987, C=3.001525, D=11.770025, E=6.3908875, F=2.7823125, G=2.2764375
[56]
    A  entered values: A=2028
    B:G  =B$20*B30*B43   <- as written in B56
        values: B=3.9501, C=1.395075, D=5.470575, E=2.9704125, F=1.2931875, G=1.0580625
[57]
    A  entered values: A=2029
    B:G  =B$20*B31*B44   <- as written in B57
        values: B=11.69644737, C=4.130888158, D=16.19865132, E=8.795542763, F=3.829194079, G=3.132976974
[58]
    A  entered values: A=2030
    B:G  =B$20*B32*B45   <- as written in B58
        values: B=8.304477632, C=2.932930592, D=11.50104243, E=6.244835362, F=2.718727796, G=2.224413651
[61] A="EXPECTED VALUE" | I="TOTAL EXPECTED VALUE"
[62]
    A  entered values: A=2020
    B:G  =B6*B48   <- as written in B62  (pattern 1 of 2 in this row)  fmt 0
        values: B=0, C=1.545789474, D=0, E=0, F=1.432894737, G=0
    I  =SUM(B62:G62)   <- as written in I62  (pattern 2 of 2 in this row)  fmt 0
        values: I=2.978684211
    H  EMPTY (no value, no formula)
[63]
    A  entered values: A=2021
    B:G  =B7*B49   <- as written in B63  (pattern 1 of 2 in this row)  fmt 0
        values: B=15.91578947, C=0, D=8.816842105, E=4.188947368, F=2.735526316, G=0
    I  =SUM(B63:G63)   <- as written in I63  (pattern 2 of 2 in this row)  fmt 0
        values: I=31.65710526
    H  EMPTY (no value, no formula)
[64]
    A  entered values: A=2022
    B:G  =B8*B50   <- as written in B64  (pattern 1 of 2 in this row)  fmt 0
        values: B=9.416842105, C=0, D=3.129978947, E=1.672960855, F=1.942223684, G=0
    I  =SUM(B64:G64)   <- as written in I64  (pattern 2 of 2 in this row)  fmt 0
        values: I=16.16200559
    H  EMPTY (no value, no formula)
[65]
    A  entered values: A=2023
    B:G  =B9*B51   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0
        values: B=9.416842105, C=0, D=1.630197368, E=1.549037829, F=2.023149671, G=0
    I  =SUM(B65:G65)   <- as written in I65  (pattern 2 of 2 in this row)  fmt 0
        values: I=14.61922697
    H  EMPTY (no value, no formula)
[66]
    A  entered values: A=2024
    B:G  =B10*B52   <- as written in B66  (pattern 1 of 2 in this row)  fmt 0
        values: B=4.376842105, C=0, D=0.7576973684, E=0.7199753289, F=0.9403371711, G=0
    I  =SUM(B66:G66)   <- as written in I66  (pattern 2 of 2 in this row)  fmt 0
        values: I=6.794851974
    H  EMPTY (no value, no formula)
[67]
    A  entered values: A=2025
    B:G  =B11*B53   <- as written in B67  (pattern 1 of 2 in this row)  fmt 0
        values: B=7.48125, C=1.5853125, D=1.398726563, E=1.807282227, F=2.36043457, G=0.360703125
    I  =SUM(B67:G67)   <- as written in I67  (pattern 2 of 2 in this row)  fmt 0
        values: I=14.99370898
    H  EMPTY (no value, no formula)
[68]
    A  entered values: A=2026
    B:G  =B12*B54   <- as written in B68  (pattern 1 of 2 in this row)  fmt 0
        values: B=5.3116875, C=1.125571875, D=0.9930958594, E=1.283170381, F=1.675908545, G=0.2560992188
    I  =SUM(B68:G68)   <- as written in I68  (pattern 2 of 2 in this row)  fmt 0
        values: I=10.64553338
    H  EMPTY (no value, no formula)
[69]
    A  entered values: A=2027
    B:G  =B13*B55   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0
        values: B=5.3116875, C=1.125571875, D=0.7209140313, E=1.409989555, F=1.841543086, G=0.1280496094
    I  =SUM(B69:G69)   <- as written in I69  (pattern 2 of 2 in this row)  fmt 0
        values: I=10.53775566
    H  EMPTY (no value, no formula)
[70]
    A  entered values: A=2028
    B:G  =B14*B56   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0
        values: B=2.4688125, C=0.523153125, D=0.3350727188, E=0.6553472578, F=0.8559284766, G=0.05951601563
    I  =SUM(B70:G70)   <- as written in I70  (pattern 2 of 2 in this row)  fmt 0
        values: I=4.897830094
    H  EMPTY (no value, no formula)
[71]
    A  entered values: A=2029
    B:G  =B15*B57   <- as written in B71  (pattern 1 of 2 in this row)  fmt 0
        values: B=4.239962171, C=2.633441201, D=1.55658915, E=1.407802206, F=1.838686258, G=0.826077913
    I  =SUM(B71:G71)   <- as written in I71  (pattern 2 of 2 in this row)  fmt 0
        values: I=12.5025589
    H  EMPTY (no value, no formula)
[72]
    A  entered values: A=2030
    B:G  =B16*B58   <- as written in B72  (pattern 1 of 2 in this row)  fmt 0
        values: B=3.010373141, C=1.869743252, D=1.105178296, E=0.9995395662, F=1.305467243, G=0.5865153182
    I  =SUM(B72:G72)   <- as written in I72  (pattern 2 of 2 in this row)  fmt 0
        values: I=8.876816818
    H  EMPTY (no value, no formula)
```
