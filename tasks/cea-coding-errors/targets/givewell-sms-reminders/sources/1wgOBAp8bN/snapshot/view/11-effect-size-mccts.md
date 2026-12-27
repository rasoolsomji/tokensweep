# Effect size - mCCTs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Notes"
    A:C  ='CEA Main'!A1   <- as written in A1
        values: A=Main calculations, B=High coverage districts, C=Low coverage districts
[2] A="Incentive amount per visit (current USD)" | D="Set in "CEA Main" tab. Do not adjust values in this spreadsheet."
    B:C  ='CEA Main'!B6   <- as written in B2  fmt "$"#,##0.00
        values: B=0, C=0.9060955519
[3] A="Increase in vaccination rates due to mCCTs" | D="See calculation below"
    B:C  =B39   <- as written in B3  fmt 0.000
        values: B=0, C=0.09702022412
[5] A="Benchmark 1: Effect per dollar from high incentive arms of Korangi trial (High incentive arms vs. SMS)" [note]
[6] A="pp effect from trial (before adjustments)" | D="See referenced cells"
    B:C  =B94   <- as written in B6  fmt 0.000
        values: B=0, C=0.03520062518
[7] A="External validity: Better advertising for incentive at scale" | D="Guess" [note]
    B  entered values: B=1.2  fmt #,##0.00
    C  =$B7   <- as written in C7  fmt 0.00
        values: C=1.2
[8] A="External validity: Spending power in Pakistan during trial vs. today" | D="Internal calculations" [note]
    B  entered values: B=1.1  fmt 0.00
    C  =$B8   <- as written in C8  fmt 0.00
        values: C=1.1
[9] A="External validity: Lower quality implementation at scale" | D="Guess" [note]
    B  entered values: B=0.85  fmt 0.00
    C  =$B9   <- as written in C9  fmt 0.00
        values: C=0.85
[10] A="Internal validity" | D="Guess" [note]
    B  =1.1*0.9   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.99
    C  =$B10   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.99
[11] A="pp effect from trial (after adjustments)" | D="Calculation"
    B:C  =B6*B7*B8*B9*B10   <- as written in B11  fmt 0.000
        values: B=0, C=0.03910015044
[12] A="Benchmark 2: Effect per dollar from low incentive arms of Korangi trial (Low incentive arms vs. SMS)" [note]
[13] A="pp effect from trial (before adjustments)" | D="See referenced cells"
    B:C  =B118   <- as written in B13  fmt 0.000
        values: B=0, C=0.0659654831
[14] A="External validity: Better advertising for incentive at scale" | D="Guess" [note]
    B  entered values: B=1.2  fmt #,##0.00
    C  =$B14   <- as written in C14  fmt 0.00
        values: C=1.2
[15] A="External validity: Spending power in Pakistan during trial vs. today" | D="Internal calculations" [note]
    B  entered values: B=1.1  fmt 0.00
    C  =$B15   <- as written in C15  fmt 0.00
        values: C=1.1
[16] A="External validity: Lower quality implementation at scale" | D="Guess" [note]
    B  =$B9   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.85
    C  =$B16   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.85
[17] A="Internal validity" | D="Guess" [note]
    B  =1.1*0.9   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.99
    C  =$B17   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.99
[18] A="pp effect from trial (after adjustments)" | D="Calculation"
    B:C  =B13*B14*B15*B16*B17   <- as written in B18  fmt 0.000
        values: B=0, C=0.07327313932
[19] A="Benchmark 3: Effect per dollar from New Incentives" [note]
[20] A="pp effect from trial (before adjustments)" | D="See referenced cells"
    B:C  =B142   <- as written in B20  fmt 0.000
        values: B=0, C=0.1264545484
[21] A="Adjustment for spending power - North West Nigeria during New Incentives trial vs. Pakistan today" | D="Internal calculations" [note]
    B  entered values: B=1.1  fmt 0.00
    C  =$B21   <- as written in C21  fmt #,##0.00
        values: C=1.1
[22] A="Adjustment for lower effect of mobile vs. direct cash transfers" | D="Guess" [note]
    B  =0.7   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.7
    C  =$B22   <- as written in C22  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.7
[23] A="Adjustment for encashment rate" | D="Encashment rate for mobile top-ups is assumed to be 100%."
    B  =Costs!B9   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1
    C  =B23   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=1
[24] A="Internal validity" | D="Based on our New Incentives CEA" [note]
    B:C  entered values: B=0.88, C=0.88  fmt #,##0.00
[25] A="pp effect from trial (after adjustments)" | D="Calculation"
    B  =B20*B21*B22*B23   <- as written in B25  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0
    C  =C20*C21*C22*C23*C24   <- as written in C25  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.08568560199
[26] A="Benchmark 4: Effect size from preliminary results of UChicago study" [note]
[27] A="pp effect from trial (before adjustments)" | D="See referenced cells"
    C  =C159   <- as written in C27  fmt 0.000
        values: C=0.1499609545
[28] A="External validity: Better advertising for incentive at scale" | D="See cell note in A26"
    C  entered values: C=1  fmt 0.00
[29] A="External validity: Spending power in Pakistan during study vs. today" | D="See cell note in A26"
    C  entered values: C=1  fmt 0.00
[30] A="External validity: Lower quality implementation at scale" | D="See cell note in A26"
    C  entered values: C=1  fmt 0.00
[31] A="Internal validity" | D="Guess" [note]
    C  =0.8   <- as written in C31  fmt 0.00
        values: C=0.8
[32] A="pp effect from trial (after adjustments)" | D="Calculation"
    C  =C27*C28*C29*C30*C31   <- as written in C32  fmt 0.000
        values: C=0.1199687636
[34] A="Combining estimates from different benchmarks"
[35] A="Weight on benchmark 1" | D="See Helper for weight on benchmark 1 and benchmark 2"
    B  =if(B2*$B$46+$B$47>$B$44,if(B2*$B$46+$B$47<$B$43,B2*$B$46+$B$47,$B$43),0)   <- as written in B35  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =if(C2*$B$46+$B$47>$B$44,if(C2*$B$46+$B$47<$B$43,C2*$B$46+$B$47,$B$43),0)*(1-C38)   <- as written in C35  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02463857042
[36] A="Weight on benchmark 2" | D="See Helper for weight on benchmark 1 and benchmark 2"
    B  =1-B35-B37   <- as written in B36  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8
    C  =1*(1-C38)-C35-C37   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3753614296
[37] A="Weight on benchmark 3" | D="Assumption"
    B  entered values: B=0.2  fmt 0%
    C  =B37*(1-C38)   <- as written in C37  fmt 0%
        values: C=0.1
[38] A="Weight on benchmark 4" | D="Assumption"
    B:C  entered values: B=0, C=0.5  fmt 0%
[39] A="Best guess" | D="Calculation"
    B  =B11*B35+B18*B36+B25*B37   <- as written in B39  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0
    C  =C11*C35+C18*C36+C25*C37+C32*C38   <- as written in C39  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.09702022412
[40] A="Best guess from just Korangi trial (not used; just for illustration)" | D="Calculation"
    B:C  =B11*(B35/(B35+B36))+B18*(B36/(B35+B36))   <- as written in B40  fmt 0.000
        values: B=0, C=0.07116820533
[42] A="Helper for weight on benchmark 1 and benchmark 2" | B="Weight" | C="Incentive size"
[43] A="High incentive" | D="Calculation"
    B  =1-C37   <- as written in B43  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9
    C  =average(B212:B217)   <- as written in C43  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.45
[44] A="Low incentive" | D="Calculation"
    B  entered values: B=0  fmt #,##0.00
    C  =average(C212:C217)   <- as written in C44  fmt "$"#,##0.00
        values: C=0.8166666667
[45] A="Weight on high incentive = m $ + b"
[46] A="m"
    B  =(B44-B43)/(C44-C43)   <- as written in B46  fmt #,##0.00
        values: B=0.5510204082
[47] A="b"
    B  =B43-$B$46*C43   <- as written in B47  fmt #,##0.00
        values: B=-0.45
[49] A="Best guesses across sequence"
[50] A="Baseline" [note]
[51] A="BCG" | D="Calculations"
    B:C  =B74   <- as written in B51  fmt #,##0.00
        values: B=0.784905, C=0.639158225
[52] A="Penta-1" | D="Calculations"
    B:C  =B75   <- as written in B52  fmt #,##0.00
        values: B=0.823772, C=0.656935825
[53] A="Penta-2" | D="Calculations"
    B:C  =B76   <- as written in B53  fmt #,##0.00
        values: B=0.734423, C=0.545392
[54] A="Penta-3" | D="Calculations"
    B:C  =B77   <- as written in B54  fmt #,##0.00
        values: B=0.658441, C=0.48191195
[55] A="Measles 1" | D="Calculations"
    B:C  =B78   <- as written in B55  fmt #,##0.00
        values: B=0.464611, C=0.323037975
[56] A="Measles 2" | D="Calculations" | E="Checks"
    B:C  =B79   <- as written in B56  fmt #,##0.00
        values: B=0.109576, C=0.0643536
[57] A="Best guess for effect size"
[58] A="BCG" | D="Calculations"
    B  =(B$35*B$7*B$8*B$9*B$10*B81)+(B$36*B$14*B$15*B$16*B$17*B105)+(B$37*B$21*B$22*B$23*B129)   <- as written in B58  (pattern 1 of 6 in this row)  fmt 0.00
        values: B=0
    C  =(C$35*C$7*C$8*C$9*C$10*C81)+(C$36*C$14*C$15*C$16*C$17*C105)+(C$37*C$21*C$22*C$23*C129)+(C$38*C$28*C$29*C$30*C$31*C146)   <- as written in C58  (pattern 2 of 6 in this row)  fmt 0.00
        values: C=0.1211866192
    E  =SUM($C$35*C81,$C$36*C105,$C$37*C129,$C$38*C146)   <- as written in E58  (pattern 3 of 6 in this row)  fmt 0.00
        values: E=0.1408648275
    F  =SUMPRODUCT(E58:E63,C88:C93)   <- as written in F58  (pattern 4 of 6 in this row)  fmt 0.000
        values: F=0.1132541232
    G  =MIN(E58,C129)   <- as written in G58  (pattern 5 of 6 in this row)  fmt 0.00
        values: G=0.1211887422
    H  =SUMPRODUCT(G58:G63,C88:C93)   <- as written in H58  (pattern 6 of 6 in this row)  fmt 0.000
        values: H=0.1077036093
[59] A="Penta-1" | D="Calculations"
    B  =(B$35*B$7*B$8*B$9*B$10*B82)+(B$36*B$14*B$15*B$16*B$17*B106)+(B$37*B$21*B$22*B$23*B130)   <- as written in B59  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0
    C  =(C$35*C$7*C$8*C$9*C$10*C82)+(C$36*C$14*C$15*C$16*C$17*C106)+(C$37*C$21*C$22*C$23*C130)+(C$38*C$28*C$29*C$30*C$31*C147)   <- as written in C59  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.1127038123
    E  =SUM($C$35*C82,$C$36*C106,$C$37*C130,$C$38*C147)   <- as written in E59  (pattern 3 of 4 in this row)  fmt 0.00
        values: E=0.1308085271
    G  =E59   <- as written in G59  (pattern 4 of 4 in this row)  fmt 0.00
        values: G=0.1308085271
    F  EMPTY (no value, no formula)
[60] A="Penta-2" | D="Calculations"
    B  =(B$35*B$7*B$8*B$9*B$10*B83)+(B$36*B$14*B$15*B$16*B$17*B107)+(B$37*B$21*B$22*B$23*B131)   <- as written in B60  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0
    C  =(C$35*C$7*C$8*C$9*C$10*C83)+(C$36*C$14*C$15*C$16*C$17*C107)+(C$37*C$21*C$22*C$23*C131)+(C$38*C$28*C$29*C$30*C$31*C148)   <- as written in C60  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.07679188152
    E  =SUM($C$35*C83,$C$36*C107,$C$37*C131,$C$38*C148)   <- as written in E60  (pattern 3 of 4 in this row)  fmt 0.00
        values: E=0.08720363348
    G  =E60   <- as written in G60  (pattern 4 of 4 in this row)  fmt 0.00
        values: G=0.08720363348
    F  EMPTY (no value, no formula)
[61] A="Penta-3" | D="Calculations"
    B  =(B$35*B$7*B$8*B$9*B$10*B84)+(B$36*B$14*B$15*B$16*B$17*B108)+(B$37*B$21*B$22*B$23*B132)   <- as written in B61  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0
    C  =(C$35*C$7*C$8*C$9*C$10*C84)+(C$36*C$14*C$15*C$16*C$17*C108)+(C$37*C$21*C$22*C$23*C132)+(C$38*C$28*C$29*C$30*C$31*C149)   <- as written in C61  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.04747350728
    E  =SUM($C$35*C84,$C$36*C108,$C$37*C132,$C$38*C149)   <- as written in E61  (pattern 3 of 4 in this row)  fmt 0.00
        values: E=0.05192973373
    G  =E61   <- as written in G61  (pattern 4 of 4 in this row)  fmt 0.00
        values: G=0.05192973373
    F  EMPTY (no value, no formula)
[62] A="Measles 1" | D="Calculations"
    B  =(B$35*B$7*B$8*B$9*B$10*B85)+(B$36*B$14*B$15*B$16*B$17*B109)+(B$37*B$21*B$22*B$23*B133)   <- as written in B62  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0
    C  =(C$35*C$7*C$8*C$9*C$10*C85)+(C$36*C$14*C$15*C$16*C$17*C109)+(C$37*C$21*C$22*C$23*C133)+(C$38*C$28*C$29*C$30*C$31*C150)   <- as written in C62  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.08425701813
    E  =SUM($C$35*C85,$C$36*C109,$C$37*C133,$C$38*C150)   <- as written in E62  (pattern 3 of 4 in this row)  fmt 0.00
        values: E=0.1003477735
    G  =E62   <- as written in G62  (pattern 4 of 4 in this row)  fmt 0.00
        values: G=0.1003477735
    F  EMPTY (no value, no formula)
[63] A="Measles 2" | D="Calculations"
    B  =(B$35*B$7*B$8*B$9*B$10*B86)+(B$36*B$14*B$15*B$16*B$17*B110)+(B$37*B$21*B$22*B$23*B134)   <- as written in B63  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0
    C  =(C$35*C$7*C$8*C$9*C$10*C86)+(C$36*C$14*C$15*C$16*C$17*C110)+(C$37*C$21*C$22*C$23*C134)+(C$38*C$28*C$29*C$30*C$31*C151)   <- as written in C63  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.03961822515
    E  =SUM($C$35*C86,$C$36*C110,$C$37*C134,$C$38*C151)   <- as written in E63  (pattern 3 of 4 in this row)  fmt 0.00
        values: E=0.03815335128
    G  =E63   <- as written in G63  (pattern 4 of 4 in this row)  fmt 0.00
        values: G=0.03815335128
    F  EMPTY (no value, no formula)
[64] A="Implied vaccination rates with incentives"
[65] A="BCG" | D="Calculations"
    B:C  =B51+B58   <- as written in B65  fmt #,##0.00
        values: B=0.784905, C=0.7603448442
[66] A="Penta-1" | D="Calculations"
    B:C  =B52+B59   <- as written in B66  fmt #,##0.00
        values: B=0.823772, C=0.7696396373
[67] A="Penta-2" | D="Calculations"
    B:C  =B53+B60   <- as written in B67  fmt #,##0.00
        values: B=0.734423, C=0.6221838815
[68] A="Penta-3" | D="Calculations"
    B:C  =B54+B61   <- as written in B68  fmt #,##0.00
        values: B=0.658441, C=0.5293854573
[69] A="Measles 1" | D="Calculations"
    B:C  =B55+B62   <- as written in B69  fmt #,##0.00
        values: B=0.464611, C=0.4072949931
[70] A="Measles 2" | D="Calculations"
    B:C  =B56+B63   <- as written in B70  fmt #,##0.00
        values: B=0.109576, C=0.1039718252
[72] A="Benchmark 1: Effect per dollar from high incentive arms of Korangi trial (High incentive arms vs. SMS)"
[73] A="Baseline" [note]
[74] A="BCG"
    B:C  ='Baseline vaccination coverage i'!B4*'Baseline vaccination coverage i'!B$35   <- as written in B74  fmt #,##0.00
        values: B=0.784905, C=0.639158225
[75] A="Penta-1"
    B:C  =average('Baseline vaccination coverage i'!B5,'Baseline vaccination coverage i'!B8,'Baseline vaccination coverage i'!B11)*'Baseline vaccination coverage i'!B$35   <- as written in B75  fmt #,##0.00
        values: B=0.823772, C=0.656935825
[76] A="Penta-2"
    B  =average('Baseline vaccination coverage i'!B6,'Baseline vaccination coverage i'!B9,'Baseline vaccination coverage i'!B12)*'Baseline vaccination coverage i'!B$35   <- as written in B76  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.734423
    C  =average('Baseline vaccination coverage i'!C6,'Baseline vaccination coverage i'!C9,'Baseline vaccination coverage i'!C12)*'Baseline vaccination coverage i'!B$35   <- as written in C76  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.545392
[77] A="Penta-3"
    B:C  =average('Baseline vaccination coverage i'!B7,'Baseline vaccination coverage i'!B10,'Baseline vaccination coverage i'!B13)*'Baseline vaccination coverage i'!B$35   <- as written in B77  fmt #,##0.00
        values: B=0.658441, C=0.48191195
[78] A="Measles 1"
    B:C  ='Baseline vaccination coverage i'!B16*'Baseline vaccination coverage i'!B$35   <- as written in B78  fmt #,##0.00
        values: B=0.464611, C=0.323037975
[79] A="Measles 2" | E="Checks"
    B:C  ='Baseline vaccination coverage i'!B17*'Baseline vaccination coverage i'!B$35   <- as written in B79  fmt #,##0.00
        values: B=0.109576, C=0.0643536
[80] A="Implied effect size" | E="Not "high risk"" | F=""High risk""
[81] A="BCG" [note]
    B:C  =(1-B74)*$B220*B$2   <- as written in B81  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.03360427294
    E:F  =B74+B81   <- as written in E81  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.784905, F=0.6727624979
    D  EMPTY (no value, no formula)
[82] A="Penta-1"
    B:C  =(1-B75)*$B220*B$2   <- as written in B82  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.03194869045
    E:F  =B75+B82   <- as written in E82  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.823772, F=0.6888845155
    D  EMPTY (no value, no formula)
[83] A="Penta-2"
    B:C  =(1-B76)*$B221*B$2   <- as written in B83  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.038111047
    E:F  =B76+B83   <- as written in E83  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.734423, F=0.583503047
    D  EMPTY (no value, no formula)
[84] A="Penta-3"
    B:C  =(1-B77)*$B222*B$2   <- as written in B84  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.03346833038
    E:F  =B77+B84   <- as written in E84  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.658441, F=0.5153802804
    D  EMPTY (no value, no formula)
[85] A="Measles 1"
    B:C  =(1-B78)*$B223*B$2   <- as written in B85  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.03825873767
    E:F  =B78+B85   <- as written in E85  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.464611, F=0.3612967127
    D  EMPTY (no value, no formula)
[86] A="Measles 2"
    B:C  =(1-B79)*$B224*B$2   <- as written in B86  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.04636218758
    E:F  =B79+B86   <- as written in E86  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.109576, F=0.1107157876
    D  EMPTY (no value, no formula)
[87] A="% of vaccine-preventable deaths targeted by vaccines given at visit" [note]
[88] A="BCG"
    B:C  ='Vaccine efficacy and deaths amo'!$B57   <- as written in B88  fmt 0%
        values: B=0.2820944199, C=0.2820944199
[89] A="Penta-1"
    B:C  ='Vaccine efficacy and deaths amo'!$B58   <- as written in B89  fmt 0%
        values: B=0.2845484413, C=0.2845484413
[90] A="Penta-2"
    B:C  ='Vaccine efficacy and deaths amo'!$B59   <- as written in B90  fmt 0%
        values: B=0.321695868, C=0.321695868
[91] A="Penta-3"
    B:C  ='Vaccine efficacy and deaths amo'!$B60   <- as written in B91  fmt 0%
        values: B=0.02595481484, C=0.02595481484
[92] A="Measles 1"
    B:C  ='Vaccine efficacy and deaths amo'!$B61   <- as written in B92  fmt 0%
        values: B=0.05828039006, C=0.05828039006
[93] A="Measles 2"
    B:C  ='Vaccine efficacy and deaths amo'!$B62   <- as written in B93  fmt 0%
        values: B=0.02742606591, C=0.02742606591
[94] A="Weighted avg." [note]
    B:C  =sumproduct(B81:B86,B88:B93)   <- as written in B94  fmt 0.000
        values: B=0, C=0.03520062518
[96] A="Benchmark 2: Effect per dollar from low incentive arms of Korangi trial (Low incentive arms vs. SMS)"
[97] A="Baseline" [note]
[98] A="BCG"
    B:C  ='Baseline vaccination coverage i'!B4*'Baseline vaccination coverage i'!B$35   <- as written in B98  fmt #,##0.00
        values: B=0.784905, C=0.639158225
[99] A="Penta-1"
    B:C  =average('Baseline vaccination coverage i'!B5,'Baseline vaccination coverage i'!B8,'Baseline vaccination coverage i'!B11)*'Baseline vaccination coverage i'!B$35   <- as written in B99  fmt #,##0.00
        values: B=0.823772, C=0.656935825
[100] A="Penta-2"
    B:C  =average('Baseline vaccination coverage i'!B6,'Baseline vaccination coverage i'!B9,'Baseline vaccination coverage i'!B12)*'Baseline vaccination coverage i'!B$35   <- as written in B100  fmt #,##0.00
        values: B=0.734423, C=0.5590268
[101] A="Penta-3"
    B:C  =average('Baseline vaccination coverage i'!B7,'Baseline vaccination coverage i'!B10,'Baseline vaccination coverage i'!B13)*'Baseline vaccination coverage i'!B$35   <- as written in B101  fmt #,##0.00
        values: B=0.658441, C=0.48191195
[102] A="Measles 1"
    B:C  ='Baseline vaccination coverage i'!B16*'Baseline vaccination coverage i'!B$35   <- as written in B102  fmt #,##0.00
        values: B=0.464611, C=0.323037975
[103] A="Measles 2" | E="Checks"
    B:C  ='Baseline vaccination coverage i'!B17*'Baseline vaccination coverage i'!B$35   <- as written in B103  fmt #,##0.00
        values: B=0.109576, C=0.0643536
[104] A="Implied effect size" | E="Not "high risk"" | F=""High risk""
[105] A="BCG" [note]
    B:C  =(1-B98)*$C220*B$2   <- as written in B105  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.07373042299
    E:F  =B98+B105   <- as written in E105  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.784905, F=0.712888648
    D  EMPTY (no value, no formula)
[106] A="Penta-1"
    B:C  =(1-B99)*$C220*B$2   <- as written in B106  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.07009794455
    E:F  =B99+B106   <- as written in E106  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.823772, F=0.7270337695
    D  EMPTY (no value, no formula)
[107] A="Penta-2"
    B:C  =(1-B100)*$C221*B$2   <- as written in B107  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.06170704319
    E:F  =B100+B107   <- as written in E107  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.734423, F=0.6207338432
    D  EMPTY (no value, no formula)
[108] A="Penta-3"
    B:C  =(1-B101)*$C222*B$2   <- as written in B108  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.0523973335
    E:F  =B101+B108   <- as written in E108  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.658441, F=0.5343092835
    D  EMPTY (no value, no formula)
[109] A="Measles 1"
    B:C  =(1-B102)*$C223*B$2   <- as written in B109  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.03277138943
    E:F  =B102+B109   <- as written in E109  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.464611, F=0.3558093644
    D  EMPTY (no value, no formula)
[110] A="Measles 2"
    B:C  =(1-B103)*$C224*B$2   <- as written in B110  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.07655082866
    E:F  =B103+B110   <- as written in E110  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.109576, F=0.1409044287
    D  EMPTY (no value, no formula)
[111] A="% of vaccine-preventable deaths targeted by vaccines given at visit" [note]
[112] A="BCG"
    B:C  =B88   <- as written in B112  fmt 0%
        values: B=0.2820944199, C=0.2820944199
[113] A="Penta-1"
    B:C  =B89   <- as written in B113  fmt 0%
        values: B=0.2845484413, C=0.2845484413
[114] A="Penta-2"
    B:C  =B90   <- as written in B114  fmt 0%
        values: B=0.321695868, C=0.321695868
[115] A="Penta-3"
    B:C  =B91   <- as written in B115  fmt 0%
        values: B=0.02595481484, C=0.02595481484
[116] A="Measles 1"
    B:C  =B92   <- as written in B116  fmt 0%
        values: B=0.05828039006, C=0.05828039006
[117] A="Measles 2"
    B:C  =B93   <- as written in B117  fmt 0%
        values: B=0.02742606591, C=0.02742606591
[118] A="Weighted avg." [note]
    B:C  =sumproduct(B105:B110,B112:B117)   <- as written in B118  fmt 0.000
        values: B=0, C=0.0659654831
[120] A="Benchmark 3: Effect size to match % decrease in unvaccinated / $ from New Incentives at current baseline vaccination rates"
[121] A="Baseline"
[122] A="BCG"
    B:C  =B74   <- as written in B122  fmt #,##0.00
        values: B=0.784905, C=0.639158225
[123] A="Penta-1"
    B:C  =B75   <- as written in B123  fmt #,##0.00
        values: B=0.823772, C=0.656935825
[124] A="Penta-2"
    B:C  =B76   <- as written in B124  fmt #,##0.00
        values: B=0.734423, C=0.545392
[125] A="Penta-3"
    B:C  =B77   <- as written in B125  fmt #,##0.00
        values: B=0.658441, C=0.48191195
[126] A="Measles 1"
    B:C  =B78   <- as written in B126  fmt #,##0.00
        values: B=0.464611, C=0.323037975
[127] A="Measles 2" | E="Checks"
    B:C  =B79   <- as written in B127  fmt #,##0.00
        values: B=0.109576, C=0.0643536
[128] A="Implied effect size" | E="Not "high risk"" | F=""High risk""
[129] A="BCG"
    B:C  =(1-B122)*$B184*B$2   <- as written in B129  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.1211887422
    E:F  =B122+B129   <- as written in E129  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.784905, F=0.7603469672
    D  EMPTY (no value, no formula)
[130] A="Penta-1"
    B:C  =(1-B123)*$B185*B$2   <- as written in B130  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.1216365351
    E:F  =B123+B130   <- as written in E130  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.823772, F=0.7785723601
    D  EMPTY (no value, no formula)
[131] A="Penta-2"
    B:C  =(1-B124)*$B186*B$2   <- as written in B131  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.1537575171
    E:F  =B124+B131   <- as written in E131  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.734423, F=0.6991495171
    D  EMPTY (no value, no formula)
[132] A="Penta-3"
    B:C  =(1-B125)*$B187*B$2   <- as written in B132  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.1463181125
    E:F  =B125+B132   <- as written in E132  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.658441, F=0.6282300625
    D  EMPTY (no value, no formula)
[133] A="Measles 1"
    B:C  =(1-B126)*$B188*B$2   <- as written in B133  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.04569840487
    E:F  =B126+B133   <- as written in E133  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.464611, F=0.3687363799
    D  EMPTY (no value, no formula)
[134] A="Measles 2" [note]
    B:C  =(1-B127)*$B188*B$2   <- as written in B134  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0, C=0.06316092546
    E:F  =B127+B134   <- as written in E134  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.109576, F=0.1275145255
    D  EMPTY (no value, no formula)
[135] A="% of vaccine-preventable deaths targeted by vaccines given at visit"
[136] A="BCG"
    B  =B88   <- as written in B136  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2820944199
    C  =$C$88   <- as written in C136  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2820944199
[137] A="Penta-1"
    B  =B89   <- as written in B137  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2845484413
    C  =$C$89   <- as written in C137  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2845484413
[138] A="Penta-2"
    B  =B90   <- as written in B138  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.321695868
    C  =$C$90   <- as written in C138  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.321695868
[139] A="Penta-3"
    B  =B91   <- as written in B139  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02595481484
    C  =$C$91   <- as written in C139  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02595481484
[140] A="Measles 1"
    B  =B92   <- as written in B140  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05828039006
    C  =$C$92   <- as written in C140  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05828039006
[141] A="Measles 2"
    B  =B93   <- as written in B141  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02742606591
    C  =$C$93   <- as written in C141  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02742606591
[142] A="Weighted avg." [note]
    B:C  =sumproduct(B129:B134,B136:B141)   <- as written in B142  fmt 0.000
        values: B=0, C=0.1264545484
[144] A="Benchmark 4: Effect size from preliminary results of UChicago study"
[145] A="Implied effect size" | E="Not "high risk"" | F=""High risk""
[146] A="BCG"
    B  =(1-B139)*$B201*B$2   <- as written in B146  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0
    C  =MIN(C235/($C$242*$C$243))   <- as written in C146  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.2004848701
    E:F  =B139+B146   <- as written in E146  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.02595481484, F=0.2264396849
    D  EMPTY (no value, no formula)
[147] A="Penta-1"
    B  =(1-B140)*$B202*B$2   <- as written in B147  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0
    C  =C236/($C$242*$C$243)   <- as written in C147  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1830912778
    E:F  =B140+B147   <- as written in E147  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.05828039006, F=0.2413716678
    D  EMPTY (no value, no formula)
[148] A="Penta-2"
    B  =(1-B141)*$B203*B$2   <- as written in B148  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0
    C  =C237/($C$242*$C$243)   <- as written in C148  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.09545287222
    E:F  =B141+B148   <- as written in E148  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.02742606591, F=0.1228789381
    D  EMPTY (no value, no formula)
[149] A="Penta-3"
    B  =(1-B142)*$B204*B$2   <- as written in B149  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0
    C  =C238/($C$242*$C$243)   <- as written in C149  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.03361074532
    E:F  =B142+B149   <- as written in E149  (pattern 3 of 3 in this row)  fmt 0.000
        values: E=0, F=0.1600652937
    D  EMPTY (no value, no formula)
[150] A="Measles 1"
    B  =(1-B143)*$B205*B$2   <- as written in B150  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0
    C  =C239/($C$242*$C$243)   <- as written in C150  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1650683537
    E:F  =B143+B150   <- as written in E150  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0, F=0.1650683537
    D  EMPTY (no value, no formula)
[151] A="Measles 2"
    B  =(1-B144)*$B205*B$2   <- as written in B151  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0
    C  =C240/($C$242*$C$243)   <- as written in C151  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.003921464452
    E:F  =B144+B151   <- as written in E151  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0, F=0.003921464452
    D  EMPTY (no value, no formula)
[152] A="% of vaccine-preventable deaths targeted by vaccines given at visit"
[153] A="BCG"
    B  =B105   <- as written in B153  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =$C$88   <- as written in C153  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2820944199
[154] A="Penta-1"
    B  =B106   <- as written in B154  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =$C$89   <- as written in C154  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2845484413
[155] A="Penta-2"
    B  =B107   <- as written in B155  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =$C$90   <- as written in C155  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.321695868
[156] A="Penta-3"
    B  =B108   <- as written in B156  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =$C$91   <- as written in C156  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02595481484
[157] A="Measles 1"
    B  =B109   <- as written in B157  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =$C$92   <- as written in C157  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05828039006
[158] A="Measles 2"
    B  =B110   <- as written in B158  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =$C$93   <- as written in C158  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02742606591
[159] A="Weighted avg." [note]
    B:C  =sumproduct(B146:B151,B153:B158)   <- as written in B159  fmt 0.000
        values: B=0, C=0.1499609545
[161] A="Reference: New Incentives effect sizes"
[162] A="Baseline"
[163] A="BCG" [note]
    B  entered values: B=0.63
[164] A="Penta-1" [note]
    B  entered values: B=0.54
[165] A="Penta-2" [note]
    B  =average(0.4,0.36)   <- as written in B165
        values: B=0.38
[166] A="Penta-3" [note]
    B  =AVERAGE(0.3,0.27)   <- as written in B166  fmt 0.00
        values: B=0.285
[167] A="Measles 1" [note]
    B  entered values: B=0.59
[168] A="Effect size (unadjusted)"
[169] A="BCG" [note]
    B  entered values: B=0.16
[170] A="Penta-1" [note]
    B  entered values: B=0.21
[171] A="Penta-2" [note]
    B  =average(0.27,0.27)   <- as written in B171
        values: B=0.27
[172] A="Penta-3" [note]
    B  =average(0.27,0.25)   <- as written in B172
        values: B=0.26
[173] A="Measles 1" [note]
    B  entered values: B=0.14
[174] A="Adjustments"
[175] A="Self-reporting bias adjustment" [note]
    B  entered values: B=1.2  fmt 0.00
[176] A="All adjustments"
    B  =B175   <- as written in B176  fmt 0.00
        values: B=1.2
[177] A="Incentive size" [note]
[178] A="BCG"
    B  entered values: B=1.4  fmt "$"#,##0.00
[179] A="Penta-1"
    B  entered values: B=1.4  fmt "$"#,##0.00
[180] A="Penta-2"
    B  entered values: B=1.4  fmt "$"#,##0.00
[181] A="Penta-3"
    B  entered values: B=1.4  fmt "$"#,##0.00
[182] A="Measles 1"
    B  entered values: B=5.5  fmt "$"#,##0.00
[183] A="% decrease in unvaccinated / $ (with adjustments)"
[184] A="BCG"
    B  =B169/(1-B163)/B178*$B$176   <- as written in B184  fmt 0%
        values: B=0.3706563707
[185] A="Penta-1"
    B  =B170/(1-B164)/B179*$B$176   <- as written in B185  fmt 0%
        values: B=0.3913043478
[186] A="Penta-2"
    B  =B171/(1-B165)/B180*$B$176   <- as written in B186  fmt 0%
        values: B=0.3732718894
[187] A="Penta-3"
    B  =B172/(1-B166)/B181*$B$176   <- as written in B187  fmt 0%
        values: B=0.3116883117
[188] A="Measles 1"
    B  =B173/(1-B167)/B182*$B$176   <- as written in B188  fmt 0%
        values: B=0.07450110865
[189] A="% decrease in unvaccinated (not used in calculations; just for reference)"
[190] A="BCG"
    B  =B169/(1-B163)*$B$176   <- as written in B190  fmt 0%
        values: B=0.5189189189
[191] A="Penta-1"
    B  =B170/(1-B164)*$B$176   <- as written in B191  fmt 0%
        values: B=0.547826087
[192] A="Penta-2"
    B  =B171/(1-B165)*$B$176   <- as written in B192  fmt 0%
        values: B=0.5225806452
[193] A="Penta-3"
    B  =B172/(1-B166)*$B$176   <- as written in B193  fmt 0%
        values: B=0.4363636364
[194] A="Measles 1"
    B  =B173/(1-B167)*$B$176   <- as written in B194  fmt 0%
        values: B=0.4097560976
[196] A="Reference: Effect size observed in mCCTs trial (High and low incentives vs. SMS)" [note] | B="High incentive" | C="Low incentive"
[197] A="Baseline" [note]
[198] A="BCG"
    B:C  entered values: B=1, C=1  fmt 0.00
[199] A="Penta-1"
    B:C  entered values: B=0.944942888, C=0.944942888  fmt 0.00
[200] A="Penta-2"
    B:C  entered values: B=0.8543130588, C=0.8543130588  fmt 0.00
[201] A="Penta-3"
    B:C  entered values: B=0.7598023463, C=0.7598023463  fmt 0.00
[202] A="Measles 1"
    B:C  entered values: B=0.6402976159, C=0.6402976159  fmt 0.00
[203] A="Measles 2"
    B:C  entered values: B=0.4345693147, C=0.4345693147  fmt 0.00
[204] A="Effect size"
[205] A="BCG"
    B:C  entered values: B=0, C=0  fmt 0.000
[206] A="Penta-1"
    B:C  entered values: B=0.01315649118, C=0.009622126146  fmt 0.000
[207] A="Penta-2"
    B:C  entered values: B=0.03133887411, C=0.01743696395  fmt 0.000
[208] A="Penta-3"
    B:C  entered values: B=0.03981513493, C=0.0207779203  fmt 0.000
[209] A="Measles 1"
    B:C  entered values: B=0.06057583531, C=0.01729586851  fmt 0.000
[210] A="Measles 2"
    B:C  entered values: B=0.08348747146, C=0.04595005439  fmt 0.000
[211] A="Incentive size" [note]
[212] A="BCG"
    B  =average(2.4,2.25)   <- as written in B212  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.325
    C  =average(0.8,0.75)   <- as written in C212  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.775
[213] A="Penta-1"
    B  =average(2.4,2.25)   <- as written in B213  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.325
    C  =average(0.8,0.75)   <- as written in C213  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.775
[214] A="Penta-2"
    B  =average(2.4,2.25)   <- as written in B214  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.325
    C  =average(0.8,0.75)   <- as written in C214  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.775
[215] A="Penta-3"
    B  =average(2.4,2.25)   <- as written in B215  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.325
    C  =average(0.8,0.75)   <- as written in C215  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.775
[216] A="Measles 1"
    B  =average(2.4,3)   <- as written in B216  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.7
    C  =average(0.8,1)   <- as written in C216  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.9
[217] A="Measles 2"
    B  =average(2.4,3)   <- as written in B217  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.7
    C  =average(0.8,1)   <- as written in C217  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.9
[218] A="% decrease in unvaccinated / $"
[219] A="BCG" | B:C="-"
[220] A="Penta-1"
    B:C  =B206/(1-B199)/B213   <- as written in B220  fmt 0%
        values: B=0.1027788359, C=0.2255048654
[221] A="Penta-2"
    B:C  =B207/(1-B200)/B214   <- as written in B221  fmt 0%
        values: B=0.09252089124, C=0.1544359992
[222] A="Penta-3"
    B:C  =B208/(1-B201)/B215   <- as written in B222  fmt 0%
        values: B=0.07129457326, C=0.1116173257
[223] A="Measles 1"
    B:C  =B209/(1-B202)/B216   <- as written in B223  fmt 0%
        values: B=0.06237238214, C=0.05342647848
[224] A="Measles 2"
    B:C  =B210/(1-B203)/B217   <- as written in B224  fmt 0%
        values: B=0.05468625338, C=0.09029509244
[225] A="% decrease in unvaccinated (not used in calculations; just for reference)"
[226] A="BCG" | B:C="-"
[227] A="Penta-1"
    B:C  =B206/(1-B199)   <- as written in B227  fmt 0%
        values: B=0.2389607935, C=0.1747662707
[228] A="Penta-2"
    B:C  =B207/(1-B200)   <- as written in B228  fmt 0%
        values: B=0.2151110721, C=0.1196878994
[229] A="Penta-3"
    B:C  =B208/(1-B201)   <- as written in B229  fmt 0%
        values: B=0.1657598828, C=0.0865034274
[230] A="Measles 1"
    B:C  =B209/(1-B202)   <- as written in B230  fmt 0%
        values: B=0.1684054318, C=0.04808383063
[231] A="Measles 2"
    B:C  =B210/(1-B203)   <- as written in B231  fmt 0%
        values: B=0.1476528841, C=0.08126558319
[233] A="Reference: Effect size observed in preliminary results of UChicago study"
[234] C="Annualized Estimates of Total Additional Vaccines Administered Across 7 mCCT Districts (scale-up)" [note]
[235] A="BCG"
    C  entered values: C=63395  fmt #,##0
[236] A="Penta-1"
    C  entered values: C=57895  fmt #,##0
[237] A="Penta-2"
    C  entered values: C=30183  fmt #,##0
[238] A="Penta-3"
    C  entered values: C=10628  fmt #,##0
[239] A="Measles 1"
    C  entered values: C=52196  fmt #,##0
[240] A="Measles 2"
    C  entered values: C=1240  fmt #,##0
[242] A="Infants enrolled in ZM, 2022" [note]
    C  =527014   <- as written in C242  fmt #,##0
        values: C=527014
[243] A="% of infants enrolled in ZM who were eligible for mCCTs, 2022"
    C  entered values: C=0.6  fmt 0%
```
