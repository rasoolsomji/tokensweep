# Hyperparameters of prior Method

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Metric" | B="Enhance effect size"
[2] A="Depression"
    B  entered values: B=-0.193  fmt #,##0.000
[3] A="Happiness"
    B  entered values: B=0.205  fmt #,##0.000
[4] A="LS"
    B  entered values: B=0.193  fmt #,##0.000
[6] A="Metric" | B="Proportion of effect size" | C="Probability of this proportion of effect size (AG)" | D="Probability of this proportion of effect size (SH)" | E="Mean effect size (AG)" | F="Mean effect size (SH)" | G="Median mean effect size" | H="SD calculations (AG)" | I="SD (AG)" | J="SD calculations (SH)" | K="SD (SH)" | L="Median SD"
[7] A="Depression"
    B  =-1/3   <- as written in B7  (pattern 1 of 8 in this row)  fmt #,##0.000
        values: B=-0.3333333333
    C  =1/104   <- as written in C7  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=0.009615384615
    D  entered values: D=0.05  fmt #,##0.00
    E:F  =$B2*sumproduct($B7:$B12,C7:C12)   <- as written in E7  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: E=-0.09340705128, F=-0.08041666667
    G  =median(E7:F7)   <- as written in G7  (pattern 4 of 8 in this row)  fmt #,##0.00
        values: G=-0.08691185897
    H  =(B7*$B$2-$E$7)^2*C7   <- as written in H7  (pattern 5 of 8 in this row)  fmt #,##0.000
        values: H=0.0002392502783
    I,K  =sqrt(sum(H7:H12))   <- as written in I7  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: I=0.06903583482, K=0.07577964217
    J  =(B7*$B$2-F$7)^2*D7   <- as written in J7  (pattern 7 of 8 in this row)  fmt #,##0.000
        values: J=0.001047628125
    L  =median(I7,K7)   <- as written in L7  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: L=0.07240773849
[8]
    B  entered values: B=0  fmt #,##0.000
    C  =20/104   <- as written in C8  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.1923076923
    D  entered values: D=0.2  fmt #,##0.00
    H  =(B8*$B$2-$E$7)^2*C8   <- as written in H8  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: H=0.001677861006
    J  =(B8*$B$2-F$7)^2*D8   <- as written in J8  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: J=0.001293368056
    E:G,I  EMPTY (no value, no formula)
[9]
    B  =1/3   <- as written in B9  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.3333333333
    C  =35/104   <- as written in C9  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.3365384615
    D  entered values: D=0.4  fmt #,##0.00
    H  =(B9*$B$2-$E$7)^2*C9   <- as written in H9  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0002844695927
    J  =(B9*$B$2-F$7)^2*D9   <- as written in J9  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.0001034694444
    E:G,I  EMPTY (no value, no formula)
[10]
    B  =2/3   <- as written in B10  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.6666666667
    C  =30/104   <- as written in C10  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.2884615385
    D  entered values: D=0.2  fmt #,##0.00
    H  =(B10*$B$2-$E$7)^2*C10   <- as written in H10  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0003586270607
    J  =(B10*$B$2-F$7)^2*D10   <- as written in J10  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.0004656125
    E:G,I  EMPTY (no value, no formula)
[11]
    B  entered values: B=1  fmt #,##0.000
    C  =15/104   <- as written in C11  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.1442307692
    D  entered values: D=0.1  fmt #,##0.00
    H  =(B11*$B$2-$E$7)^2*C11   <- as written in H11  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: H=0.001430589726
    J  =(B11*$B$2-F$7)^2*D11   <- as written in J11  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: J=0.001267500694
    E:G,I  EMPTY (no value, no formula)
[12]
    B  =4/3   <- as written in B12  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=1.333333333
    C  =3/104   <- as written in C12  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.02884615385
    D  entered values: D=0.05  fmt #,##0.00
    H  =(B12*$B$2-$E$7)^2*C12   <- as written in H12  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0007751488254
    J  =(B12*$B$2-F$7)^2*D12   <- as written in J12  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.001564975347
    E:G,I  EMPTY (no value, no formula)
[13] A="Happiness"
    B  =-1/3   <- as written in B13  (pattern 1 of 8 in this row)  fmt #,##0.000
        values: B=-0.3333333333
    C  =1/104   <- as written in C13  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=0.009615384615
    D  entered values: D=0.05  fmt #,##0.00
    E:F  =$B3*sumproduct($B13:$B18,C13:C18)   <- as written in E13  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: E=0.09921474359, F=0.08541666667
    G  =median(E13:F13)   <- as written in G13  (pattern 4 of 8 in this row)  fmt #,##0.00
        values: G=0.09231570513
    H  =(B13*$B$3-$E$13)^2*C13   <- as written in H13  (pattern 5 of 8 in this row)  fmt #,##0.000
        values: H=0.00026992652
    I,K  =sqrt(sum(H13:H18))   <- as written in I13  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: I=0.07332821833, K=0.08049132976
    J  =(B13*$B$3-F$13)^2*D13   <- as written in J13  (pattern 7 of 8 in this row)  fmt #,##0.000
        values: J=0.001181953125
    L  =median(I13,K13)   <- as written in L13  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: L=0.07690977404
[14]
    B  entered values: B=0  fmt #,##0.000
    C  =20/104   <- as written in C14  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.1923076923
    D  entered values: D=0.2  fmt #,##0.00
    H  =(B14*$B$3-$E$13)^2*C14   <- as written in H14  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: H=0.001892993336
    J  =(B14*$B$3-F$13)^2*D14   <- as written in J14  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: J=0.001459201389
    E:G,I  EMPTY (no value, no formula)
[15]
    B  =1/3   <- as written in B15  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.3333333333
    C  =35/104   <- as written in C15  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.3365384615
    D  entered values: D=0.4  fmt #,##0.00
    H  =(B15*$B$3-$E$13)^2*C15   <- as written in H15  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0003209437738
    J  =(B15*$B$3-F$13)^2*D15   <- as written in J15  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.0001167361111
    E:G,I  EMPTY (no value, no formula)
[16]
    B  =2/3   <- as written in B16  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.6666666667
    C  =30/104   <- as written in C16  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.2884615385
    D  entered values: D=0.2  fmt #,##0.00
    H  =(B16*$B$3-$E$13)^2*C16   <- as written in H16  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0004046095795
    J  =(B16*$B$3-F$13)^2*D16   <- as written in J16  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.0005253125
    E:G,I  EMPTY (no value, no formula)
[17]
    B  entered values: B=1  fmt #,##0.000
    C  =15/104   <- as written in C17  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.1442307692
    D  entered values: D=0.1  fmt #,##0.00
    H  =(B17*$B$3-$E$13)^2*C17   <- as written in H17  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: H=0.001614017376
    J  =(B17*$B$3-F$13)^2*D17   <- as written in J17  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: J=0.001430017361
    E:G,I  EMPTY (no value, no formula)
[18]
    B  =4/3   <- as written in B18  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=1.333333333
    C  =3/104   <- as written in C18  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.02884615385
    D  entered values: D=0.05  fmt #,##0.00
    H  =(B18*$B$3-$E$13)^2*C18   <- as written in H18  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0008745370181
    J  =(B18*$B$3-F$13)^2*D18   <- as written in J18  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.001765633681
    E:G,I  EMPTY (no value, no formula)
[19] A="LS"
    B  =-1/3   <- as written in B19  (pattern 1 of 8 in this row)  fmt #,##0.000
        values: B=-0.3333333333
    C  =1/104   <- as written in C19  (pattern 2 of 8 in this row)  fmt #,##0.00
        values: C=0.009615384615
    D  entered values: D=0.05  fmt #,##0.00
    E:F  =$B4*sumproduct($B19:$B24,C19:C24)   <- as written in E19  (pattern 3 of 8 in this row)  fmt #,##0.00
        values: E=0.09340705128, F=0.08041666667
    G  =median(E19:F19)   <- as written in G19  (pattern 4 of 8 in this row)  fmt #,##0.00
        values: G=0.08691185897
    H  =(B19*$B$4-E$19)^2*C19   <- as written in H19  (pattern 5 of 8 in this row)  fmt #,##0.000
        values: H=0.0002392502783
    I,K  =sqrt(sum(H19:H24))   <- as written in I19  (pattern 6 of 8 in this row)  fmt #,##0.00
        values: I=0.06903583482, K=0.07577964217
    J  =(B19*$B$4-F$19)^2*D19   <- as written in J19  (pattern 7 of 8 in this row)  fmt #,##0.000
        values: J=0.001047628125
    L  =median(I19,K19)   <- as written in L19  (pattern 8 of 8 in this row)  fmt #,##0.00
        values: L=0.07240773849
[20]
    B  entered values: B=0  fmt #,##0.000
    C  =20/104   <- as written in C20  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.1923076923
    D  entered values: D=0.2  fmt #,##0.00
    H  =(B20*$B$4-E$19)^2*C20   <- as written in H20  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: H=0.001677861006
    J  =(B20*$B$4-F$19)^2*D20   <- as written in J20  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: J=0.001293368056
    E:G,I  EMPTY (no value, no formula)
[21]
    B  =1/3   <- as written in B21  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.3333333333
    C  =35/104   <- as written in C21  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.3365384615
    D  entered values: D=0.4  fmt #,##0.00
    H  =(B21*$B$4-E$19)^2*C21   <- as written in H21  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0002844695927
    J  =(B21*$B$4-F$19)^2*D21   <- as written in J21  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.0001034694444
    E:G,I  EMPTY (no value, no formula)
[22]
    B  =2/3   <- as written in B22  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=0.6666666667
    C  =30/104   <- as written in C22  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.2884615385
    D  entered values: D=0.2  fmt #,##0.00
    H  =(B22*$B$4-E$19)^2*C22   <- as written in H22  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0003586270607
    J  =(B22*$B$4-F$19)^2*D22   <- as written in J22  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.0004656125
    E:G,I  EMPTY (no value, no formula)
[23]
    B  entered values: B=1  fmt #,##0.000
    C  =15/104   <- as written in C23  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=0.1442307692
    D  entered values: D=0.1  fmt #,##0.00
    H  =(B23*$B$4-E$19)^2*C23   <- as written in H23  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: H=0.001430589726
    J  =(B23*$B$4-F$19)^2*D23   <- as written in J23  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: J=0.001267500694
    E:G,I  EMPTY (no value, no formula)
[24]
    B  =4/3   <- as written in B24  (pattern 1 of 4 in this row)  fmt #,##0.000
        values: B=1.333333333
    C  =3/104   <- as written in C24  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.02884615385
    D  entered values: D=0.05  fmt #,##0.00
    H  =(B24*$B$4-E$19)^2*C24   <- as written in H24  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: H=0.0007751488254
    J  =(B24*$B$4-F$19)^2*D24   <- as written in J24  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: J=0.001564975347
    E:G,I  EMPTY (no value, no formula)
```
