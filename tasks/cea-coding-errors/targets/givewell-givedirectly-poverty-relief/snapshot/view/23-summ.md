# Summ

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Within-org fungibility"
[2] I="2018-2023"
    C:H  entered values: C=2018, D=2019, E=2020, F=2021, G=2022, H=2023
[3] A="Large transfers for poverty relief" | B="Restricted"
    C:H  =SUMIFS(Historic!$F$2:$F$151,Historic!$C$2:$C$151,$A$3,Historic!$A$2:$A$151,C$2)   <- as written in C3  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=10381813, D=20750939, E=6196718, F=9077819, G=10936087, H=47745591
    I  =SUM(C3:H3)   <- as written in I3  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=105088967
[4] B="Flexible"
    C:H  =SUMIFS(Historic!$G$2:$G$151,Historic!$C$2:$C$151,$A$3,Historic!$A$2:$A$151,C$2)   <- as written in C4  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=37025961, D=26013812, E=22626296, F=72791750, G=79630908, H=72971671
    I  =SUM(C4:H4)   <- as written in I4  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=311060398
    J  =sum(I3:I4)   <- as written in J4  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=416149365
[5] A="Basic income" | B="Restricted"
    C:H  =SUMIFS(Historic!$F$2:$F$151,Historic!$C$2:$C$151,$A$5,Historic!$A$2:$A$151,C$2)   <- as written in C5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1500465, D=1161717, E=1330818, F=24415858, G=12062030, H=8445745
    I  =SUM(C5:H5)   <- as written in I5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=48916633
[6] B="Flexible"
    C:H  =SUMIFS(Historic!$G$2:$G$151,Historic!$C$2:$C$151,$A$5,Historic!$A$2:$A$151,C$2)   <- as written in C6  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=485260, D=282812, E=154527, F=5255931, G=1215197, H=4086290
    I  =SUM(C6:H6)   <- as written in I6  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=11480017
    J  =sum(I5:I6)   <- as written in J6  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=60396650
[7] A="Emergency relief" | B="Restricted"
    C:H  =SUMIFS(Historic!$F$2:$F$151,Historic!$C$2:$C$151,$A$7,Historic!$A$2:$A$151,C$2)   <- as written in C7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=0, D=0, E=43026819, F=19125068, G=9975288, H=4864443
    I  =SUM(C7:H7)   <- as written in I7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=76991618
[8] B="Flexible"
    C:H  =SUMIFS(Historic!$G$2:$G$151,Historic!$C$2:$C$151,$A$7,Historic!$A$2:$A$151,C$2)   <- as written in C8  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=0, D=0, E=13862431, F=24970567, G=10237236, H=2073743
    I  =SUM(C8:H8)   <- as written in I8  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=51143977
    J  =sum(I7:I8)   <- as written in J8  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=128135595
[9] A="Fundraising / salaries / misc." | B="Restricted"
    C:H  =SUMIFS(Historic!$F$2:$F$151,Historic!$C$2:$C$151,$A$9,Historic!$A$2:$A$151,C$2)   <- as written in C9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=-8163, D=90633, E=0, F=21891, G=86394, H=218552
    I  =SUM(C9:H9)   <- as written in I9  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=409307
[10] B="Flexible"
    C:H  =SUMIFS(Historic!$G$2:$G$151,Historic!$C$2:$C$151,$A$9,Historic!$A$2:$A$151,C$2)   <- as written in C10  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=2541717, D=6500189, E=2825158, F=11403335, G=827969, H=4662642
    I  =SUM(C10:H10)   <- as written in I10  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=28761010
    J  =sum(I9:I10)   <- as written in J10  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=29170317
[11] A="Other program types" | B="Restricted"
    C:H  =SUMIFS(Historic!$F$2:$F$151,Historic!$C$2:$C$151,$A$11,Historic!$A$2:$A$151,C$2)   <- as written in C11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=0, D=130004, E=3130639, F=8212241, G=9150162, H=7985791
    I  =SUM(C11:H11)   <- as written in I11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=28608837
[12] B="Flexible"
    C:H  =SUMIFS(Historic!$G$2:$G$151,Historic!$C$2:$C$151,$A$11,Historic!$A$2:$A$151,C$2)   <- as written in C12  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=0, D=0, E=111231, F=4452006, G=6222318, H=5668556
    I  =SUM(C12:H12)   <- as written in I12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=16454111
    J  =sum(I11:I12)   <- as written in J12  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=45062948
[13] A="US programs" | B="Restricted"
    C:H  =SUMIFS(Historic!$G$2:$G$151,Historic!$C$2:$C$151,$A$11,Historic!$A$2:$A$151,C$2)   <- as written in C13  fmt "$"#,##0
        values: C=0, D=0, E=111231, F=4452006, G=6222318, H=5668556
[14] B="Flexible"
    C:H  =SUMIFS(Historic!$F$2:$F$151,Historic!$C$2:$C$151,$A$11,Historic!$A$2:$A$151,C$2)   <- as written in C14  fmt "$"#,##0
        values: C=0, D=130004, E=3130639, F=8212241, G=9150162, H=7985791
[16]
    B:G  entered values: B=2018, C=2019, D=2020, E=2021, F=2022, G=2023
[17] A="Cash for Poverty Relief restricted funding"
    B:G  =C3   <- as written in B17  fmt "$"#,##0
        values: B=10381813, C=20750939, D=6196718, E=9077819, F=10936087, G=47745591
[18] A="Cash for Poverty Relief flexible funding"
    B:G  =C4   <- as written in B18  fmt "$"#,##0
        values: B=37025961, C=26013812, D=22626296, E=72791750, F=79630908, G=72971671
[19] A="Other programs flexible funding"
    B:G  =SUM(C6,C8,C10,C12)   <- as written in B19  fmt "$"#,##0
        values: B=3026977, C=6783001, D=16953347, E=46081839, F=18502720, G=16491231
[20] A="Other programs restricted funding"
    B:G  =SUM(C5,C7,C9,C11)   <- as written in B20  fmt "$"#,##0
        values: B=1492302, C=1382354, D=47488276, E=51775058, F=31273874, G=21514531
[24] B="Cash for poverty relief" | C="Basic income" | D="Emergency relief" | E="Fundraising / salaries / misc." | F="Other program types" | G="US programs"
[25] A="Restricted"
    B  =H3   <- as written in B25  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=47745591
    C  =H5   <- as written in C25  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=8445745
    D  =H7   <- as written in D25  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=4864443
    E  =H9   <- as written in E25  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: E=218552
    F  =H11   <- as written in F25  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: F=7985791
    G  =H13   <- as written in G25  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: G=5668556
[26] A="Flexible"
    B  =H4   <- as written in B26  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=72971671
    C  =H6   <- as written in C26  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=4086290
    D  =H8   <- as written in D26  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=2073743
    E  =H10   <- as written in E26  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: E=4662642
    F  =H12   <- as written in F26  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: F=5668556
    G  =H14   <- as written in G26  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: G=7985791
[29] A="Poverty Relief x-country allocation"
[30] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[31] A="2024 planned flexible allocation"
    B  =Flex!B7   <- as written in B31  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=7801000
    C  =Flex!B5   <- as written in C31  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=14327686
    E  =Flex!B4   <- as written in E31  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: E=13014878
    F  =Flex!B6   <- as written in F31  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: F=8649386
    D  EMPTY (no value, no formula)
[32] A="% of marginal allocation"
    B:F  =B31/sum($B$31:$F$31)   <- as written in B32  fmt 0%
        values: B=0.178133695, C=0.3271687794, D=0, E=0.2971911689, F=0.1975063566
[34] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[35]
    A  entered values: A=2018
    B:F  =SUMIFS(Historic!$E$2:$E$151,Historic!$C$2:$C$151,"Large transfers for poverty relief",Historic!$B$2:$B$151,B$34,Historic!$A$2:$A$151,$A35)   <- as written in B35  fmt "$"#,##0
        values: B=16186235, C=4500037, D=0, E=10649677, F=7217166
[36]
    A  entered values: A=2019
    B:F  =SUMIFS(Historic!$E$2:$E$151,Historic!$C$2:$C$151,"Large transfers for poverty relief",Historic!$B$2:$B$151,B$34,Historic!$A$2:$A$151,$A36)   <- as written in B36  fmt "$"#,##0
        values: B=10958185, C=334465, D=0, E=8155819, F=24986265
[37]
    A  entered values: A=2020
    B:F  =SUMIFS(Historic!$E$2:$E$151,Historic!$C$2:$C$151,"Large transfers for poverty relief",Historic!$B$2:$B$151,B$34,Historic!$A$2:$A$151,$A37)   <- as written in B37  fmt "$"#,##0
        values: B=8225058, C=7457197, D=0, E=4935583, F=4465543
[38]
    A  entered values: A=2021
    B:F  =SUMIFS(Historic!$E$2:$E$151,Historic!$C$2:$C$151,"Large transfers for poverty relief",Historic!$B$2:$B$151,B$34,Historic!$A$2:$A$151,$A38)   <- as written in B38  fmt "$"#,##0
        values: B=15249775, C=23007782, D=0, E=18754734, F=7166217
[39]
    A  entered values: A=2022
    B:F  =SUMIFS(Historic!$E$2:$E$151,Historic!$C$2:$C$151,"Large transfers for poverty relief",Historic!$B$2:$B$151,B$34,Historic!$A$2:$A$151,$A39)   <- as written in B39  fmt "$"#,##0
        values: B=22280216, C=4032697, D=0, E=27208357, F=8410615
[40]
    A  entered values: A=2023
    B:F  =SUMIFS(Historic!$E$2:$E$151,Historic!$C$2:$C$151,"Large transfers for poverty relief",Historic!$B$2:$B$151,B$34,Historic!$A$2:$A$151,$A40)   <- as written in B40  fmt "$"#,##0
        values: B=11690469, C=49593702, D=8249276, E=37040243, F=10039811
[43] A="Leverage"
[44] A="Large transfers for poverty relief"
[45] H="Total"
    B:G  entered values: B=2018, C=2019, D=2020, E=2021, F=2022, G=2023
[46] A="GD Poverty Relief allocations (flexible + restricted)"
    B:G  =C3+C4   <- as written in B46  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=47407774, C=46764751, D=28823014, E=81869569, F=90566995, G=120717262
    H  =SUM(B46:G46)   <- as written in H46  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=416149365
[47] A="Estimated inst $ crowded in"
    B:G  =SUMIFS(Historic!$I$2:$I$151,Historic!$C$2:$C$151,$A$44,Historic!$A$2:$A$151,B$45)   <- as written in B47  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=10350000, C=3350000, D=50000, E=707272, F=3045000, G=6250000
    H  =SUM(B47:G47)   <- as written in H47  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=23752272
```
