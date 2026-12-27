# Effect on iron intake

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study" | C="GiveWell's meta-analysis" [note] | D="Fortification salt" | E="Extra iron in food (mg iron per 100g rice)" | F="Fortification intake per day (mg)" | G="Fortification frequency (days/week)" | H="Duration of fortification (months)" | I="Total additional iron intake per week (mg)" [note] | J="Absorption discount factor relative to NaFeEDTA" [note] | K="Adjustment for noncompliance" [note] | L="Total additional iron intake per week adjusted for absorption difference with NaFeEDTA (mg) and noncompliance" | N="Notes on absorption discount estimate" | O="Source links for absorption discount estimate"
[2] A="Dad 2017" [note] | D="Ferrous sulphate" [note] | N="According to Bothwell and MacPhail 2004, NaFeEDTA is absorbed 2.3 times as well as ferrous sulphate in wheat. Table 1, Pg 425." | O="Bothwell and MacPhail 2004"
    B  entered values: B=0.249  fmt 0.0%
    C  =17.07081/100   <- as written in C2  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.1707081
    E,G:H  entered values: E=2, G=7, H=3
    I,L  =F2*G2   <- as written in I2  (pattern 2 of 3 in this row)  fmt 0
        values: I=0, L=0
    J  =1/2.3   <- as written in J2  (pattern 3 of 3 in this row)  fmt 0.00
        values: J=0.4347826087
    F,K  EMPTY (no value, no formula)
[3] A="Rice"
[4] A="Nutrition International support, West Bengal" | D="ferric pyrophosphate" | N=""From the limited information available, ferric pyrophosphate would appear to be the better absorbed but, like electrolytic iron, it is only about half as well absorbed by adults as ferrous sulfate."" | O="Hurrell 2002"
    E  =B46/10   <- as written in E4  (pattern 1 of 4 in this row)  fmt 0.00
        values: E=0.1493942857
    F  =E4*B22/100   <- as written in F4  (pattern 2 of 4 in this row)
        values: F=0.1995907657
    G:H  entered values: G=7, H=12
    I,L  =F4*G4   <- as written in I4  (pattern 3 of 4 in this row)  fmt 0.0
        values: I=1.39713536, L=0.3037250783
    J  =$J$2/2   <- as written in J4  (pattern 4 of 4 in this row)  fmt 0.0
        values: J=0.2173913043
    K  EMPTY (no value, no formula)
[5] A="Nutrition Internaional support, Madya Pradesh" | D="ferric pyrophosphate"
    E  =E4   <- as written in E5  (pattern 1 of 4 in this row)  fmt 0.00
        values: E=0.1493942857
    F  =E5*B22/100   <- as written in F5  (pattern 2 of 4 in this row)
        values: F=0.1995907657
    G:H  entered values: G=7, H=12
    I,L  =F5*G5   <- as written in I5  (pattern 3 of 4 in this row)  fmt 0.0
        values: I=1.39713536, L=0.3037250783
    J  =$J$2/2   <- as written in J5  (pattern 4 of 4 in this row)  fmt 0.0
        values: J=0.2173913043
    K  EMPTY (no value, no formula)
[6] A="Rice fortification program, West Bengal (without Nutrition International support)" | D="ferric pyrophosphate"
    E  =B32/10   <- as written in E6  (pattern 1 of 4 in this row)
        values: E=3.785714286
    F  =E6*B$22/100   <- as written in F6  (pattern 2 of 4 in this row)
        values: F=5.057714286
    G:H  entered values: G=7, H=12
    I,L  =F6*G6   <- as written in I6  (pattern 3 of 4 in this row)  fmt 0
        values: I=35.404, L=7.696521739
    J  =$J$2/2   <- as written in J6  (pattern 4 of 4 in this row)  fmt 0.0
        values: J=0.2173913043
    K  EMPTY (no value, no formula)
[7] A="Rice fortification program, Madya Pradesh (without Nutrition International support)" | D="ferric pyrophosphate"
    E  =E6   <- as written in E7  (pattern 1 of 4 in this row)
        values: E=3.785714286
    F  =E7*B$22/100   <- as written in F7  (pattern 2 of 4 in this row)
        values: F=5.057714286
    G:H  entered values: G=7, H=12
    I,L  =F7*G7   <- as written in I7  (pattern 3 of 4 in this row)  fmt 0
        values: I=35.404, L=7.696521739
    J  =$J$2/2   <- as written in J7  (pattern 4 of 4 in this row)  fmt 0.0
        values: J=0.2173913043
    K  EMPTY (no value, no formula)
[8] A="Studies"
[9] A="Angeles‐Agdeppa 2008" | D="Ferrous sulphate and ferric pyrophosphate" [note]
    C  entered values: C=0.171  fmt 0.0%
    F  =(12.805 + 12.19)/2   <- as written in F9  (pattern 1 of 7 in this row)  fmt 0.0
        values: F=12.4975
    G  =7*(120/(365/2))   <- as written in G9  (pattern 2 of 7 in this row)  fmt 0.0
        values: G=4.602739726
    H  =2/4.5   <- as written in H9  (pattern 3 of 7 in this row)  fmt 0.0
        values: H=0.4444444444
    I  =F9*G9   <- as written in I9  (pattern 4 of 7 in this row)  fmt 0
        values: I=57.52273973
    J  =average(J2,J4)   <- as written in J9  (pattern 5 of 7 in this row)  fmt 0.00
        values: J=0.3260869565
    K  =120/120*(60% + 56%)/2 + 99/120*(100% - (60% + 56%)/2)   <- as written in K9  (pattern 6 of 7 in this row)  fmt 0%
        values: K=0.9265
    L  =I9*J9*K9   <- as written in L9  (pattern 7 of 7 in this row)  fmt #,##0
        values: L=17.37874512
    E  EMPTY (no value, no formula)
[10] A="Radhika 2011" | D="ferric pyrophosphate" [note]
    C  entered values: C=0.075  fmt 0.0%
    F  entered values: F=19
    G  =7*(166/244)   <- as written in G10  (pattern 1 of 5 in this row)  fmt 0.0
        values: G=4.762295082
    H  entered values: H=8  fmt 0.0
    I  =F10*G10   <- as written in I10  (pattern 2 of 5 in this row)  fmt 0
        values: I=90.48360656
    J  =$J$4   <- as written in J10  (pattern 3 of 5 in this row)  fmt 0.0
        values: J=0.2173913043
    K  =138/166   <- as written in K10  (pattern 4 of 5 in this row)  fmt 0%
        values: K=0.8313253012
    L  =I10*J10*K10   <- as written in L10  (pattern 5 of 5 in this row)  fmt #,##0
        values: L=16.35245902
    E  EMPTY (no value, no formula)
[11] A="Thankachan 2012" | D="ferric pyrophosphate"
    C  entered values: C=0.228  fmt 0.0%
    E  =average(12.5,6.25)   <- as written in E11  (pattern 1 of 6 in this row)
        values: E=9.375
    F  =(average(200,300)/B62)/100*E11   <- as written in F11  (pattern 2 of 6 in this row)
        values: F=9.375
    G  =7*(134/(365/2))   <- as written in G11  (pattern 3 of 6 in this row)  fmt 0.0
        values: G=5.139726027
    H  entered values: H=6  fmt 0.0
    I  =F11*G11   <- as written in I11  (pattern 4 of 6 in this row)  fmt 0
        values: I=48.18493151
    J  =$J$4   <- as written in J11  (pattern 5 of 6 in this row)  fmt 0.0
        values: J=0.2173913043
    K  entered values: K=0.69  fmt 0%
    L  =I11*J11*K11   <- as written in L11  (pattern 6 of 6 in this row)  fmt #,##0
        values: L=7.227739726
[12] A="Hardinsyah 2016" | D="Compound not reported, we assume ferric pyrophosphate"
    C  entered values: C=0.164  fmt 0.0%
    E  entered values: E=10.8
    F  =24*(3*147.6/450)   <- as written in F12  (pattern 1 of 5 in this row)  fmt 0.0
        values: F=23.616
    G:H  entered values: G=5.75, H=4  fmt 0.0
    I  =F12*G12   <- as written in I12  (pattern 2 of 5 in this row)  fmt 0
        values: I=135.792
    J  =$J$4   <- as written in J12  (pattern 3 of 5 in this row)  fmt 0.0
        values: J=0.2173913043
    K  =59.5%   <- as written in K12  (pattern 4 of 5 in this row)  fmt 0%
        values: K=0.595
    L  =I12*J12*K12   <- as written in L12  (pattern 5 of 5 in this row)  fmt #,##0
        values: L=17.5644
[13] A="Perignon 2016 (C)" | D="ferric pyrophosphate"
    C  entered values: C=0.161  fmt 0.0%
    E  =average(10.67,7.55,7.46)   <- as written in E13  (pattern 1 of 6 in this row)
        values: E=8.56
    F  =115/100*E13   <- as written in F13  (pattern 2 of 6 in this row)
        values: F=9.844
    G:H  entered values: G=5.5, H=6  fmt 0.0
    I  =F13*G13   <- as written in I13  (pattern 3 of 6 in this row)  fmt 0
        values: I=54.142
    J  =$J$4   <- as written in J13  (pattern 4 of 6 in this row)  fmt 0.0
        values: J=0.2173913043
    K  =AVERAGE(K9:K12)   <- as written in K13  (pattern 5 of 6 in this row)  fmt 0%
        values: K=0.7607063253
    L  =I13*J13*K13   <- as written in L13  (pattern 6 of 6 in this row)  fmt #,##0
        values: L=8.953513449
[14] A="Ara 2019" | D="Compound not reported, we assume ferric pyrophosphate"
    C  entered values: C=0.203  fmt 0.0%
    E,G  entered values: E=6, G=7
    F  =(30/30.5/4.5)*10*E14   <- as written in F14  (pattern 1 of 5 in this row)
        values: F=13.1147541
    H  entered values: H=12  fmt 0.0
    I  =F14*G14   <- as written in I14  (pattern 2 of 5 in this row)  fmt 0
        values: I=91.80327869
    J  =$J$4   <- as written in J14  (pattern 3 of 5 in this row)  fmt 0.0
        values: J=0.2173913043
    K  =100%   <- as written in K14  (pattern 4 of 5 in this row)  fmt 0%
        values: K=1
    L  =I14*J14*K14   <- as written in L14  (pattern 5 of 5 in this row)  fmt #,##0
        values: L=19.9572345
[15] A="Average"
    I:L  =AVERAGE.WEIGHTED(I9:I14,$C$9:$C$14)   <- Google-only formula recovered from the export wrapper, as in I15; the stored result is all the export keeps  fmt 0.00
        values: I=77.07748397, J=0.2359411612, K=0.799555505, L=14.19113809
[16] A="Inputs"
[17] A="Average quantity of fortified rice produced in West Bengal per year, million metric tons (MMT)"
    B  entered values: B=4.62
[18] A="Average quantity of fortified rice produced in Madhya Pradesh per year, MMT"
    B  entered values: B=3.3  fmt #,##0.0
[19] A="Wastage from warehouses to allocation (best guess)" | C="Subjective guess"
    B  entered values: B=0.25  fmt 0%
[20] A="Rice allocation, per person, per day (grams)" | C="Nutrition International, Questions and answers on technical assistance for fortification of rice in India, 2023 (unpublished)"
    B  entered values: B=167  fmt #,##0
[21] A="Wastage from allocation to consumption (best guess)" | C="Subjective guess"
    B  entered values: B=0.2  fmt 0%
[22] A="Rice consumption, per person, per day (grams)" | C="Calc"
    B  =B20*(1-B21)   <- as written in B22  fmt #,##0
        values: B=133.6
[23] A="Total beneficiaries in West Bengal per year" | C="Calc"
    B  =B17*1000000*1000*1000*(1-$B$19)/$B$20/365   <- as written in B23  fmt #,##0
        values: B=56845213.68
[24] A="Total beneficiaries in Madhya Pradesh per year" | C="Calc"
    B  =B18*1000000*1000*1000*(1-$B$19)/$B$20/365   <- as written in B24  fmt #,##0
        values: B=40603724.06
[25] A="Years of program implementation"
    B  entered values: B=3  fmt #,##0
[27] A="Rice consumption sense checks"
[28] A="Total fortified rice to which beneficiaries are entitled, per year, MMT"
    B  =('NI Cost'!C86*21+'NI Cost'!J86*3+'NI Cost'!N86*5+'NI Cost'!R86*2)*12/1000/1000000   <- as written in B28  fmt #,##0.0
        values: B=4.417711692
[29] A="Average quantity of fortified rice produced in Madya Pradesh per year, destined to Madya Pradesh PDS beneficiaries, MMT" | C="Nutrition International, email to GiveWell, August 29th 2024 (unpublished)"
    B  entered values: B=1.9  fmt #,##0.0
[32] A="Average iron content in rice fortified above minimum standard (mg/kg of rice)"
    B  =average(A66,A70,A73,A74,A76,A78,A82,A84,A87,A88,A92,A97,A99,A101)   <- as written in B32  fmt 0
        values: B=37.85714286
[33] A="Average iron content in rice fortified below minimum standard (mg/kg of rice)"
    B  =B107   <- as written in B33  fmt 0.0
        values: B=18.2
[34] A="% of rice fortified within standards, without Nutrition International support"
    B  =F55   <- as written in B34  fmt 0%
        values: B=0.65
[35] A="% of rice fortified within standards, with Nutrition International support"
    B  =F56   <- as written in B35  fmt 0%
        values: B=0.75
[36] A="Increase in rice fortified above minimum and below maximum standards, with Nutrition International support"
    B  =B35-B34   <- as written in B36  fmt 0%
        values: B=0.1
[37] A="% of fortified rice that doesn't meet quality standards due to being under-fortified"
    B  entered values: B=0.95  fmt 0%
[38] A="% of rice fortified above minimum standard, without Nutrition International support"
    B  =B34+(1-B34)*(1-B37)   <- as written in B38  fmt 0.00%
        values: B=0.6675
[39] A="% of rice fortified below minimum standard, without Nutrition International support"
    B  =1-B38   <- as written in B39  fmt 0.00%
        values: B=0.3325
[40] A="Average iron content in fortified rice (mg/kg of rice), without Nutrition International support"
    B  =B38*$B$32+B39*$B$33   <- as written in B40  fmt 0.00
        values: B=31.32114286
[41] A="% of rice fortified above minimum standard, with Nutrition International support"
    B  =B35+(1-B35)*(1-B37)   <- as written in B41  fmt 0%
        values: B=0.7625
[42] A="% of rice fortified below minimum standard, with Nutrition International support"
    B  =1-B41   <- as written in B42  fmt 0.00%
        values: B=0.2375
[43] A="Average iron content in fortified rice (mg/kg of rice), with Nutrition International support"
    B  =B41*$B$32+B42*$B$33   <- as written in B43  fmt 0.00
        values: B=33.18857143
[44] A="Additional iron content in fortified rice (mg/kg of rice), with Nutrition International support"
    B  =B43-B40   <- as written in B44  fmt 0.00
        values: B=1.867428571
[45] A="Skeptical adjustment (GiveWell's best guess)"
    B  entered values: B=0.8  fmt 0%
[46] A="Additional iron content in fortified rice (mg/kg of rice), with Nutrition International support, after skeptical adjustment"
    B  =B44*B45   <- as written in B46  fmt 0.00
        values: B=1.493942857
[48] A="Additional calculations"
[50] A="Iron dose increase in the India rice fortification programs vs iron dose increase in trial settings"
    B  =average(L6,L7)/L15   <- as written in B50  fmt 0.00%
        values: B=0.5423470401
[51] A="Iron dose increase from Nutritional International programs vs iron dose increase in India rice fortification program"
    B  =average(L4,L5)/average(L6:L7)   <- as written in B51  fmt 0.00%
        values: B=0.03946264151
[52] A="Iron dose increase from Nutritional International programs vs iron dose increase in trial settings"
    B  =B50*B51   <- as written in B52  fmt 0.00%
        values: B=0.02140244682
[54] A="Year" | F="Average"
    B:E  entered values: B=0, C=1, D=2, E=3
[55] A="Nutrition International's best guess - coverage of adequately fortified rice, without Nutrition International support"
    B  =average(0.5,0.6)   <- as written in B55  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.55
    C:E  =B55+$B$58   <- as written in C55  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.6, D=0.65, E=0.7
    F  =AVERAGE(C55:E55)   <- as written in F55  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.65
[56] A="Nutrition International best guess - coverage of adequately fortified rice, with Nutrition International support"
    B  =B55   <- as written in B56  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.55
    C  =B55+0.1   <- as written in C56  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.65
    D  =B55+0.2   <- as written in D56  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.75
    E  =B55+0.3   <- as written in E56  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.85
    F  =AVERAGE(C56:E56)   <- as written in F56  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.75
[58] A="Increase in coverage of adequately fortified rice, per year, pp (GiveWell's best guess)"
    B  entered values: B=0.05  fmt 0%
[60] A="Duration of study programs, weighted average"
    B  =AVERAGE.WEIGHTED(G9:G14,C9:C14)   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps
        values: B=5.55448918
[62] A="Cooked to uncooked rice, weight ratio"
    B  entered values: B=2.5
[64] A="Nutrition International, Micronutrient Analysis of Fortified Rice from FCI District Sagar (unpublished)"
[65] A="Iron (mg/kg) (Rounded)" | B="Above minimum? (Sufficient fortification is 28-42.5 mg/kg)" [note]
[66]
    A  entered values: A=33
    B  =IF($A66>=28,1,0)   <- as written in B66
        values: B=1
[67]
    A  entered values: A=12
    B  =IF($A67>=28,1,0)   <- as written in B67
        values: B=0
[68]
    A  entered values: A=16
    B  =IF($A68>=28,1,0)   <- as written in B68
        values: B=0
[69]
    A  entered values: A=22
    B  =IF($A69>=28,1,0)   <- as written in B69
        values: B=0
[70]
    A  entered values: A=50
    B  =IF($A70>=28,1,0)   <- as written in B70
        values: B=1
[71]
    A  entered values: A=7
    B  =IF($A71>=28,1,0)   <- as written in B71
        values: B=0
[72]
    A  entered values: A=17
    B  =IF($A72>=28,1,0)   <- as written in B72
        values: B=0
[73]
    A  entered values: A=34
    B  =IF($A73>=28,1,0)   <- as written in B73
        values: B=1
[74]
    A  entered values: A=41
    B  =IF($A74>=28,1,0)   <- as written in B74
        values: B=1
[75]
    A  entered values: A=22
    B  =IF($A75>=28,1,0)   <- as written in B75
        values: B=0
[76]
    A  entered values: A=53
    B  =IF($A76>=28,1,0)   <- as written in B76
        values: B=1
[77]
    A  entered values: A=18
    B  =IF($A77>=28,1,0)   <- as written in B77
        values: B=0
[78]
    A  entered values: A=32
    B  =IF($A78>=28,1,0)   <- as written in B78
        values: B=1
[79]
    A  entered values: A=12
    B  =IF($A79>=28,1,0)   <- as written in B79
        values: B=0
[80]
    A  entered values: A=18
    B  =IF($A80>=28,1,0)   <- as written in B80
        values: B=0
[81]
    A  entered values: A=20
    B  =IF($A81>=28,1,0)   <- as written in B81
        values: B=0
[82]
    A  entered values: A=28
    B  =IF($A82>=28,1,0)   <- as written in B82
        values: B=1
[83]
    A  entered values: A=22
    B  =IF($A83>=28,1,0)   <- as written in B83
        values: B=0
[84]
    A  entered values: A=31
    B  =IF($A84>=28,1,0)   <- as written in B84
        values: B=1
[85]
    A  entered values: A=26
    B  =IF($A85>=28,1,0)   <- as written in B85
        values: B=0
[86]
    A  entered values: A=16
    B  =IF($A86>=28,1,0)   <- as written in B86
        values: B=0
[87]
    A  entered values: A=35
    B  =IF($A87>=28,1,0)   <- as written in B87
        values: B=1
[88]
    A  entered values: A=34
    B  =IF($A88>=28,1,0)   <- as written in B88
        values: B=1
[89]
    A  entered values: A=25
    B  =IF($A89>=28,1,0)   <- as written in B89
        values: B=0
[90]
    A  entered values: A=21
    B  =IF($A90>=28,1,0)   <- as written in B90
        values: B=0
[91]
    A  entered values: A=24
    B  =IF($A91>=28,1,0)   <- as written in B91
        values: B=0
[92]
    A  entered values: A=31
    B  =IF($A92>=28,1,0)   <- as written in B92
        values: B=1
[93]
    A  entered values: A=17
    B  =IF($A93>=28,1,0)   <- as written in B93
        values: B=0
[94]
    A  entered values: A=23
    B  =IF($A94>=28,1,0)   <- as written in B94
        values: B=0
[95]
    A  entered values: A=13
    B  =IF($A95>=28,1,0)   <- as written in B95
        values: B=0
[96]
    A  entered values: A=16
    B  =IF($A96>=28,1,0)   <- as written in B96
        values: B=0
[97]
    A  entered values: A=42
    B  =IF($A97>=28,1,0)   <- as written in B97
        values: B=1
[98]
    A  entered values: A=27
    B  =IF($A98>=28,1,0)   <- as written in B98
        values: B=0
[99]
    A  entered values: A=30
    B  =IF($A99>=28,1,0)   <- as written in B99
        values: B=1
[100]
    A  entered values: A=14
    B  =IF($A100>=28,1,0)   <- as written in B100
        values: B=0
[101]
    A  entered values: A=56
    B  =IF($A101>=28,1,0)   <- as written in B101
        values: B=1
[102]
    A  entered values: A=15
    B  =IF($A102>=28,1,0)   <- as written in B102
        values: B=0
[103]
    A  entered values: A=19
    B  =IF($A103>=28,1,0)   <- as written in B103
        values: B=0
[104]
    A  entered values: A=13
    B  =IF($A104>=28,1,0)   <- as written in B104
        values: B=0
[105] A="GW calcs"
[106] A="% rice above minimum standards, from NI data from MP"
    B  =sum(B66:B104)/count(A66:A104)   <- as written in B106  fmt 0.00%
        values: B=0.358974359
[107] A="Average iron content of underfortified rice, data from MP"
    B  =average(FILTER(A66:A104,A66:A104<28))   <- Google-only formula recovered from the export wrapper, as in B107; the stored result is all the export keeps
        values: B=18.2
```
