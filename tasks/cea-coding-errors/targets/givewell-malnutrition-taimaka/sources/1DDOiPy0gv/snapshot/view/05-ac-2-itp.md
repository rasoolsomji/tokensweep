# AC 2 - ITP

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AC 2 - ITP" | B="Outputs" | C="NGN"
[2] B="All sub-AC costs"
    C  =H18+H25+H77+H94+H143+H153+H173+H189+H195   <- as written in C2  fmt [$₦]#,##0.00
        values: C=1021629073
[3] B="Contingency"
    C  =C2*Inputs!B21   <- as written in C3  fmt [$₦]#,##0.00
        values: C=0
[4] B="Total Cost - ITP"
    C  =C2+C3   <- as written in C4  fmt [$₦]#,##0.00
        values: C=1021629073
[6] B="Inputs (Carried over from main inputs sheet)" | C="Value" | D="Unit" | E="Notes"
[7] B="# of ITP admissions" | D="Children"
    C  =Inputs!B27   <- as written in C7
        values: C=9072
[8] B="Number of referrals to FTH" | D="Children" | E="Federal Teaching Hospital - tertiary facility"
    C  =Inputs!B28   <- as written in C8
        values: C=908
[9] B="Number of ITPs" | D="Facilities"
    C  =Inputs!B8   <- as written in C9
        values: C=4
[10] B="Number of non-tertiary ITPs" | D="Facilities"
    C  =C9-1   <- as written in C10
        values: C=3
[11] B="Total bedspace (non-tertiary ITPs)" | D="Beds"
    C  =Inputs!B9   <- as written in C11
        values: C=120
[12] B="Duration" | D="Months"
    C  entered values: C=12
[13] B="Inflation"
    C  =Inputs!B22   <- as written in C13  fmt 0.0%
        values: C=0.728
[15] A="2.1" | B="Caregiver Meals" | C="Unit Cost per Day" | D="IA Unit Cost" | E="Avg. length of stay" | H="Total Cost (NGN)" | I="Notes"
[16] B="Caregiver meals" | I="Food for caregivers while they are with their child in ITP"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C16*(1+$C$13)   <- as written in D16  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3456
    E  =Inputs!B16   <- as written in E16  (pattern 2 of 3 in this row)
        values: E=7
    H  =C7*E16*D16   <- as written in H16  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=219469824
    F:G  EMPTY (no value, no formula)
[18] B="Subtotal"
    H  =H16   <- as written in H18  fmt [$₦]#,##0.00
        values: H=219469824
[20] A="2.2" | B="Therapeutic Formula" | C="Unit Cost" | D="IA Unit Cost" | E="Consumption per child" | F="Total Quantity" | H="Total Cost (NGN)" | I="Notes"
[21] A="2.2.1" | B="F75"
    C  entered values: C=1100  fmt [$₦]#,##0.00
    D  =C21*(1+$C$13)   <- as written in D21  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=1900.8
    E  =Inputs!B14   <- as written in E21  (pattern 2 of 4 in this row)
        values: E=3
    F  =E21*$C$7   <- as written in F21  (pattern 3 of 4 in this row)
        values: F=27216
    H  =D21*F21   <- as written in H21  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=51732172.8
    G  EMPTY (no value, no formula)
[22] B="F100"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C22*(1+$C$13)   <- as written in D22  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  =Inputs!B15   <- as written in E22  (pattern 2 of 4 in this row)
        values: E=4
    F  =E22*$C$7   <- as written in F22  (pattern 3 of 4 in this row)
        values: F=36288
    H  =D22*F22   <- as written in H22  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=94058496
    G  EMPTY (no value, no formula)
[23] A="2.2.2" | B="Water"
    C  entered values: C=20  fmt [$₦]#,##0.00
    D  =C23*(1+$C$13)   <- as written in D23  (pattern 1 of 4 in this row)
        values: D=34.56
    E  =2*Inputs!B16   <- as written in E23  (pattern 2 of 4 in this row)
        values: E=14
    F  =E23*$C$7   <- as written in F23  (pattern 3 of 4 in this row)
        values: F=127008
    H  =D23*F23   <- as written in H23  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=4389396.48
    G  EMPTY (no value, no formula)
[25] B="Subtotal"
    H  =SUM(H21:H23)   <- as written in H25  fmt [$₦]#,##0.00
        values: H=150180065.3
[27] A="2.3" | B="Drugs" | C="Unit Cost" | D="IA Unit Cost" | E="Rate of consumption per child admitted" | F="Total Quantity" | G="Unit" | H="Total Cost (NGN)" | I="Notes"
[28] A="2.3.1" | B="2ml syringe" | G="Pieces"
    C  entered values: C=80  fmt [$₦-468]\ #,##0.00
    D  =C28*(1+$C$13)   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=138.24
    E  entered values: E=1.980689655  fmt 0.000
    F  =E28*$C$7*1.2   <- as written in F28  (pattern 2 of 3 in this row)  fmt 0
        values: F=21562.57986
    H  =D28*F28   <- as written in H28  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2980811.04
[29] B="50ml syringe" | G="Pieces"
    C  entered values: C=700  fmt [$₦-468]\ #,##0.00
    D  =C29*(1+$C$13)   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1209.6
    E  entered values: E=0.2855172414  fmt 0.000
    F  =E29*$C$7   <- as written in F29  (pattern 2 of 3 in this row)  fmt 0
        values: F=2590.212414
    H  =D29*F29   <- as written in H29  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3133120.936
[30] B="5ml syringe" | G="Pieces"
    C  entered values: C=100  fmt [$₦-468]\ #,##0.00
    D  =C30*(1+$C$13)   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=172.8
    E  entered values: E=2.293793103  fmt 0.000
    F  =E30*$C$7*1.2   <- as written in F30  (pattern 2 of 3 in this row)  fmt 0
        values: F=24971.14924
    H  =D30*F30   <- as written in H30  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4315014.589
[31] B="ACT tablets AL 1" | G="Sachets"
    C  entered values: C=300  fmt [$₦-468]\ #,##0.00
    D  =C31*(1+$C$13)   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=0.5379310345  fmt 0.000
    F  =E31*$C$7   <- as written in F31  (pattern 2 of 3 in this row)  fmt 0
        values: F=4880.110345
    H  =D31*F31   <- as written in H31  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2529849.203
[32] B="Amoxicillin susp" | G="Bottles"
    C  entered values: C=700  fmt [$₦-468]\ #,##0.00
    D  =C32*(1+$C$13)   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1209.6
    E  entered values: E=0.4524137931  fmt 0.000
    F  =E32*$C$7   <- as written in F32  (pattern 2 of 3 in this row)  fmt 0
        values: F=4104.297931
    H  =D32*F32   <- as written in H32  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4964558.777
[33] B="Ampicillin IV" | G="Vials"
    C  entered values: C=400  fmt [$₦-468]\ #,##0.00
    D  =C33*(1+$C$13)   <- as written in D33  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.5172413793  fmt 0.000
    F  =E33*$C$7   <- as written in F33  (pattern 2 of 3 in this row)  fmt 0
        values: F=4692.413793
    H  =D33*F33   <- as written in H33  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3243396.414
[34] B="B-complex" | G="Bottles"
    C  entered values: C=700  fmt [$₦-468]\ #,##0.00
    D  =C34*(1+$C$13)   <- as written in D34  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1209.6
    E  entered values: E=1  fmt 0.000
    F  =E34*$C$7   <- as written in F34  (pattern 2 of 3 in this row)  fmt 0
        values: F=9072
    H  =D34*F34   <- as written in H34  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=10973491.2
[35] B="Blood bag" | G="Pieces"
    C  entered values: C=1800  fmt [$₦-468]\ #,##0.00
    D  =C35*(1+$C$13)   <- as written in D35  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3110.4
    E  entered values: E=0.01379310345  fmt 0.000
    F  =E35*$C$7   <- as written in F35  (pattern 2 of 3 in this row)  fmt 0
        values: F=125.1310345
    H  =D35*F35   <- as written in H35  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=389207.5697
[36] B="Ceftriaxone 1g" | G="Vials"
    C  entered values: C=800  fmt [$₦-468]\ #,##0.00
    D  =C36*(1+$C$13)   <- as written in D36  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1382.4
    E  entered values: E=0.2882758621  fmt 0.000
    F  =E36*$C$7   <- as written in F36  (pattern 2 of 3 in this row)  fmt 0
        values: F=2615.238621
    H  =D36*F36   <- as written in H36  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3615305.869
[37] B="Otomed Gutt" | G="Bottles"
    C  entered values: C=800  fmt [$₦-468]\ #,##0.00
    D  =C37*(1+$C$13)   <- as written in D37  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=1382.4
    E  =500/2693   <- as written in E37  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.1856665429
    F  =E37*$C$7   <- as written in F37  (pattern 3 of 4 in this row)  fmt 0
        values: F=1684.366877
    H  =D37*F37   <- as written in H37  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=2328468.771
[38] B="Cotton wool" | G="Rolls"
    C  entered values: C=1700  fmt [$₦-468]\ #,##0.00
    D  =C38*(1+$C$13)   <- as written in D38  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2937.6
    E  entered values: E=0.006896551724  fmt 0.000
    F  =E38*$C$7   <- as written in F38  (pattern 2 of 3 in this row)  fmt 0
        values: F=62.56551724
    H  =D38*F38   <- as written in H38  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=183792.4634
[39] B="Diazepam injection" | G="Ampoules"
    C  entered values: C=600  fmt [$₦-468]\ #,##0.00
    D  =C39*(1+$C$13)   <- as written in D39  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E  entered values: E=0.02068965517  fmt 0.000
    F  =E39*$C$7   <- as written in F39  (pattern 2 of 3 in this row)  fmt 0
        values: F=187.6965517
    H  =D39*F39   <- as written in H39  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=194603.7848
[40] B="Examination gloves" | G="Packs"
    C  entered values: C=3000  fmt [$₦-468]\ #,##0.00
    D  =C40*(1+$C$13)   <- as written in D40  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=5184
    E  entered values: E=0.02896551724  fmt 0.000
    F  =E40*$C$7   <- as written in F40  (pattern 2 of 3 in this row)  fmt 0
        values: F=262.7751724
    H  =D40*F40   <- as written in H40  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1362226.494
[41] B="IV 10% Calcium gluconate" | G="Ampoules"
    C  entered values: C=600  fmt [$₦-468]\ #,##0.00
    D  =C41*(1+$C$13)   <- as written in D41  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E  entered values: E=0.0275862069  fmt 0.000
    F  =E41*$C$7   <- as written in F41  (pattern 2 of 3 in this row)  fmt 0
        values: F=250.262069
    H  =D41*F41   <- as written in H41  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=259471.7131
[42] B="IV Amoxicillin 500mg" | G="Vials"
    C  entered values: C=500  fmt [$₦-468]\ #,##0.00
    D  =C42*(1+$C$13)   <- as written in D42  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  entered values: E=0.6524137931  fmt 0.000
    F  =E42*$C$7   <- as written in F42  (pattern 2 of 3 in this row)  fmt 0
        values: F=5918.697931
    H  =D42*F42   <- as written in H42  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5113755.012
[43] B="IV Artesunate 30mg" | G="Vials"
    C  entered values: C=1050  fmt [$₦-468]\ #,##0.00
    D  =C43*(1+$C$13)   <- as written in D43  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1814.4
    E  entered values: E=0.8896551724  fmt 0.000
    F  =E43*$C$7   <- as written in F43  (pattern 2 of 3 in this row)  fmt 0
        values: F=8070.951724
    H  =D43*F43   <- as written in H43  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=14643934.81
[44] B="IV Augmentin 1.2g" | G="Vials"
    C  entered values: C=1500  fmt [$₦-468]\ #,##0.00
    D  =C44*(1+$C$13)   <- as written in D44  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  entered values: E=0.08827586207  fmt 0.000
    F  =E44*$C$7   <- as written in F44  (pattern 2 of 3 in this row)  fmt 0
        values: F=800.8386207
    H  =D44*F44   <- as written in H44  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2075773.705
[45] B="IV Cannula size 24G" | G="Pieces"
    C  entered values: C=150  fmt [$₦-468]\ #,##0.00
    D  =C45*(1+$C$13)   <- as written in D45  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=259.2
    E  entered values: E=2  fmt 0.000
    F  =E45*$C$7   <- as written in F45  (pattern 2 of 3 in this row)  fmt 0
        values: F=18144
    H  =D45*F45   <- as written in H45  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4702924.8
[46] B="IV Flagyl 500mg" | G="Bags"
    C  entered values: C=500  fmt [$₦-468]\ #,##0.00
    D  =C46*(1+$C$13)   <- as written in D46  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  entered values: E=0.2427586207  fmt 0.000
    F  =E46*$C$7   <- as written in F46  (pattern 2 of 3 in this row)  fmt 0
        values: F=2202.306207
    H  =D46*F46   <- as written in H46  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1902792.563
[47] B="IV Gentamicin 80mg" | G="Ampoules"
    C  entered values: C=800  fmt [$₦-468]\ #,##0.00
    D  =C47*(1+$C$13)   <- as written in D47  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1382.4
    E  entered values: E=1.103448276  fmt 0.000
    F  =E47*$C$7   <- as written in F47  (pattern 2 of 3 in this row)  fmt 0
        values: F=10010.48276
    H  =D47*F47   <- as written in H47  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=13838491.37
[48] B="IV Hydrocortisone 200mg" | G="Vials"
    C  entered values: C=350  fmt [$₦-468]\ #,##0.00
    D  =C48*(1+$C$13)   <- as written in D48  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=604.8
    E  entered values: E=0.008275862069  fmt 0.000
    F  =E48*$C$7   <- as written in F48  (pattern 2 of 3 in this row)  fmt 0
        values: F=75.07862069
    H  =D48*F48   <- as written in H48  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=45407.54979
[49] B="IV 10% Potassium chloride" | G="Ampoules"
    C  entered values: C=800  fmt [$₦-468]\ #,##0.00
    D  =C49*(1+$C$13)   <- as written in D49  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1382.4
    E  entered values: E=3.085517241  fmt 0.000
    F  =E49*$C$7   <- as written in F49  (pattern 2 of 3 in this row)  fmt 0
        values: F=27991.81241
    H  =D49*F49   <- as written in H49  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=38695881.48
[50] B="Syrup Loratidine" | G="Sachets"
    C  entered values: C=600  fmt [$₦-468]\ #,##0.00
    D  =C50*(1+$C$13)   <- as written in D50  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E  entered values: E=0.07586206897  fmt 0.000
    F  =E50*$C$7   <- as written in F50  (pattern 2 of 3 in this row)  fmt 0
        values: F=688.2206897
    H  =D50*F50   <- as written in H50  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=713547.211
[51] B="Methylated spirit" | G="Bottles"
    C  entered values: C=300  fmt [$₦-468]\ #,##0.00
    D  =C51*(1+$C$13)   <- as written in D51  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=0.0275862069  fmt 0.000
    F  =E51*$C$7   <- as written in F51  (pattern 2 of 3 in this row)  fmt 0
        values: F=250.262069
    H  =D51*F51   <- as written in H51  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=129735.8566
[52] B="NG-tube size 8" | G="Pieces"
    C  entered values: C=400  fmt [$₦-468]\ #,##0.00
    D  =C52*(1+$C$13)   <- as written in D52  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.4827586207  fmt 0.000
    F  =E52*$C$7   <- as written in F52  (pattern 2 of 3 in this row)  fmt 0
        values: F=4379.586207
    H  =D52*F52   <- as written in H52  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3027169.986
[53] B="Nystatin suspension 100,000iu/5ml" | G="Bottles"
    C  entered values: C=900  fmt [$₦-468]\ #,##0.00
    D  =C53*(1+$C$13)   <- as written in D53  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1555.2
    E  entered values: E=0.2068965517  fmt 0.000
    F  =E53*$C$7   <- as written in F53  (pattern 2 of 3 in this row)  fmt 0
        values: F=1876.965517
    H  =D53*F53   <- as written in H53  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2919056.772
[54] B="ORS" | G="Pieces"
    C  entered values: C=300  fmt [$₦-468]\ #,##0.00
    D  =C54*(1+$C$13)   <- as written in D54  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=0.564137931  fmt 0.000
    F  =E54*$C$7   <- as written in F54  (pattern 2 of 3 in this row)  fmt 0
        values: F=5117.85931
    H  =D54*F54   <- as written in H54  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2653098.266
[55] B="Paracetamol syrup 120mg/5ml" | G="Bottles"
    C  entered values: C=400  fmt [$₦-468]\ #,##0.00
    D  =C55*(1+$C$13)   <- as written in D55  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.08275862069  fmt 0.000
    F  =E55*$C$7   <- as written in F55  (pattern 2 of 3 in this row)  fmt 0
        values: F=750.7862069
    H  =D55*F55   <- as written in H55  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=518943.4262
[56] B="Plaster" | G="Rolls"
    C  entered values: C=1200  fmt [$₦-468]\ #,##0.00
    D  =C56*(1+$C$13)   <- as written in D56  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2073.6
    E  entered values: E=0.06896551724  fmt 0.000
    F  =E56*$C$7   <- as written in F56  (pattern 2 of 3 in this row)  fmt 0
        values: F=625.6551724
    H  =D56*F56   <- as written in H56  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1297358.566
[57] B="Surgical gloves" | G="Pieces"
    C  entered values: C=250  fmt [$₦-468]\ #,##0.00
    D  =C57*(1+$C$13)   <- as written in D57  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=432
    E  entered values: E=0.1379310345  fmt 0.000
    F  =E57*$C$7   <- as written in F57  (pattern 2 of 3 in this row)  fmt 0
        values: F=1251.310345
    H  =D57*F57   <- as written in H57  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=540566.069
[58] B="Susp cefuroxime 125/5ml" | G="Bottles"
    C  entered values: C=2500  fmt [$₦-468]\ #,##0.00
    D  =C58*(1+$C$13)   <- as written in D58  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4320
    E  entered values: E=0.3931034483  fmt 0.000
    F  =E58*$C$7   <- as written in F58  (pattern 2 of 3 in this row)  fmt 0
        values: F=3566.234483
    H  =D58*F58   <- as written in H58  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=15406132.97
[59] B="Susp Flagyl 125/5ml" | G="Bottles"
    C  entered values: C=600  fmt [$₦-468]\ #,##0.00
    D  =C59*(1+$C$13)   <- as written in D59  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E  entered values: E=0.2413793103  fmt 0.000
    F  =E59*$C$7   <- as written in F59  (pattern 2 of 3 in this row)  fmt 0
        values: F=2189.793103
    H  =D59*F59   <- as written in H59  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2270377.49
[60] B="Syrup Multivite w/o ferrous sulfate" | G="Bottles"
    C  entered values: C=700  fmt [$₦-468]\ #,##0.00
    D  =C60*(1+$C$13)   <- as written in D60  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1209.6
    E  entered values: E=0.4965517241  fmt 0.000
    F  =E60*$C$7   <- as written in F60  (pattern 2 of 3 in this row)  fmt 0
        values: F=4504.717241
    H  =D60*F60   <- as written in H60  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5448905.975
[61] B="Tabs ACT AL 2" | G="Sachets"
    C  entered values: C=350  fmt [$₦-468]\ #,##0.00
    D  =C61*(1+$C$13)   <- as written in D61  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=604.8
    E  entered values: E=0.08275862069  fmt 0.000
    F  =E61*$C$7   <- as written in F61  (pattern 2 of 3 in this row)  fmt 0
        values: F=750.7862069
    H  =D61*F61   <- as written in H61  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=454075.4979
[62] B="Tabs Albendazole 400mg" | G="Sachets"
    C  entered values: C=200  fmt [$₦-468]\ #,##0.00
    D  =C62*(1+$C$13)   <- as written in D62  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=345.6
    F  =ceiling($C$7/2,1)   <- as written in F62  (pattern 2 of 3 in this row)  fmt 0
        values: F=4536
    H  =D62*F62   <- as written in H62  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1567641.6
    E  EMPTY (no value, no formula)
[63] B="3% Tetracycline ointment" | G="Tubes"
    C  entered values: C=400  fmt [$₦-468]\ #,##0.00
    D  =C63*(1+$C$13)   <- as written in D63  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.1379310345  fmt 0.000
    F  =E63*$C$7   <- as written in F63  (pattern 2 of 3 in this row)  fmt 0
        values: F=1251.310345
    H  =D63*F63   <- as written in H63  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=864905.7103
[64] B="Vitamin C Syrup" | G="Bottles"
    C  entered values: C=600  fmt [$₦-468]\ #,##0.00
    D  =C64*(1+$C$13)   <- as written in D64  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E  entered values: E=1  fmt 0.000
    F  =E64*$C$7   <- as written in F64  (pattern 2 of 3 in this row)  fmt 0
        values: F=9072
    H  =D64*F64   <- as written in H64  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=9405849.6
[65] B="Water for injection 10ml" | G="Ampoules"
    C  entered values: C=150  fmt [$₦-468]\ #,##0.00
    D  =C65*(1+$C$13)   <- as written in D65  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=259.2
    E  entered values: E=0.1379310345  fmt 0.000
    F  =E65*$C$7   <- as written in F65  (pattern 2 of 3 in this row)  fmt 0
        values: F=1251.310345
    H  =D65*F65   <- as written in H65  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=324339.6414
[66] B="Zinc Oxide cream" | G="Tubes"
    C  entered values: C=300  fmt [$₦-468]\ #,##0.00
    D  =C66*(1+$C$13)   <- as written in D66  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=0.1103448276  fmt 0.000
    F  =E66*$C$7   <- as written in F66  (pattern 2 of 3 in this row)  fmt 0
        values: F=1001.048276
    H  =D66*F66   <- as written in H66  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=518943.4262
[67] B="Tabs Zinc Sulphate 20mg" | G="Sachets"
    C  entered values: C=250  fmt [$₦-468]\ #,##0.00
    D  =C67*(1+$C$13)   <- as written in D67  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=432
    E  entered values: E=0.5379310345  fmt 0.000
    F  =E67*$C$7   <- as written in F67  (pattern 2 of 3 in this row)  fmt 0
        values: F=4880.110345
    H  =D67*F67   <- as written in H67  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2108207.669
[68] B="Calimax Susp" | G="Bottles"
    C  entered values: C=2000  fmt [$₦-468]\ #,##0.00
    D  =C68*(1+$C$13)   <- as written in D68  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3456
    E  entered values: E=0.2  fmt 0.000
    F  =E68*$C$7   <- as written in F68  (pattern 2 of 3 in this row)  fmt 0
        values: F=1814.4
    H  =D68*F68   <- as written in H68  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=6270566.4
[69] B="Fluconazole Susp" | G="Bottles"
    C  entered values: C=1700  fmt [$₦-46A]#,##0.00
    D  =C69*(1+$C$13)   <- as written in D69  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2937.6
    E  entered values: E=0.1  fmt 0.000
    F  =E69*$C$7   <- as written in F69  (pattern 2 of 3 in this row)  fmt 0
        values: F=907.2
    H  =D69*F69   <- as written in H69  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2664990.72
[70] B="Azithromycin Susp" | G="Bottles"
    C  entered values: C=1700  fmt [$₦-46A]#,##0.00
    D  =C70*(1+$C$13)   <- as written in D70  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2937.6
    E  entered values: E=0.5  fmt 0.000
    F  =E70*$C$7   <- as written in F70  (pattern 2 of 3 in this row)  fmt 0
        values: F=4536
    H  =D70*F70   <- as written in H70  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=13324953.6
[71] B="Folic acid" | G="Tabs"
    C  entered values: C=4  fmt [$₦-46A]#,##0.00
    D  =C71*(1+$C$13)   <- as written in D71  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6.912
    E  entered values: E=10  fmt 0.000
    F  =E71*$C$7   <- as written in F71  (pattern 2 of 3 in this row)  fmt 0
        values: F=90720
    H  =D71*F71   <- as written in H71  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=627056.64
[72] B="IV Ceftriaxone + Sulbactam - Tandak" | G="Vials"
    C  entered values: C=2500  fmt [$₦-46A]#,##0.00
    D  =C72*(1+$C$13)   <- as written in D72  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4320
    E  entered values: E=2  fmt 0.000
    F  =E72*$C$8   <- as written in F72  (pattern 2 of 3 in this row)  fmt 0
        values: F=1816
    H  =D72*F72   <- as written in H72  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=7845120
[73] A="2.3.1.b" | B="Additional funds for rare prescriptions" | G="Patients"
    C  entered values: C=5000  fmt [$₦]#,##0.00
    D  =C73*(1+$C$13)   <- as written in D73  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=8640
    F  =C8   <- as written in F73  (pattern 2 of 3 in this row)  fmt 0
        values: F=908
    H  =D73*F73   <- as written in H73  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=7845120
    E  EMPTY (no value, no formula)
[75] A="2.3.2" | B="Prescriptions for caregivers when needed" | I="In order to keep caregivers in the hospital with their kids, we will prescribe medications for them when they are sick"
    H  =(100000/2693)*C7*(1+C13)   <- as written in H75  fmt [$₦]#,##0.00
        values: H=582117.1927
[77] B="Subtotal"
    H  =SUM(H27:H75)   <- as written in H77  fmt [$₦]#,##0.00
        values: H=210821060.4
[79] A="2.4" | B="Laboratory Investigations" | C="Unit Cost" | D="IA Unit Cost" | E="Rate of testing per child admitted" | H="Total Cost (NGN)" | I="Notes"
[80] B="E/U/Cr"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C80*(1+$C$13)   <- as written in D80  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=6048
    E  entered values: E=0.5  fmt 0.00%
    H  =D80*E80*$C$7   <- as written in H80  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=27433728
    F:G  EMPTY (no value, no formula)
[81] B="MP"
    C  entered values: C=350  fmt [$₦-46A]#,##0.00
    D  =C81*(1+$C$13)   <- as written in D81  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=604.8
    E  entered values: E=1  fmt 0.00%
    H  =D81*E81*$C$7   <- as written in H81  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=5486745.6
    F:G  EMPTY (no value, no formula)
[82] B="Repeat Hb"
    C  entered values: C=400  fmt [$₦-46A]#,##0.00
    D  =C82*(1+$C$13)   <- as written in D82  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.25  fmt 0.00%
    H  =D82*E82*$C$7   <- as written in H82  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=1567641.6
    F:G  EMPTY (no value, no formula)
[83] B="Stool mcs"
    C  entered values: C=500  fmt [$₦-46A]#,##0.00
    D  =C83*(1+$C$13)   <- as written in D83  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  entered values: E=0.1  fmt 0.00%
    H  =D83*E83*$C$7   <- as written in H83  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=783820.8
    F:G  EMPTY (no value, no formula)
[84] B="Hb/PCV"
    C  entered values: C=400  fmt [$₦-46A]#,##0.00
    D  =C84*(1+$C$13)   <- as written in D84  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=1  fmt 0.00%
    H  =D84*E84*$C$7   <- as written in H84  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=6270566.4
    F:G  EMPTY (no value, no formula)
[85] B="FBC"
    C  entered values: C=1550  fmt [$₦-46A]#,##0.00
    D  =C85*(1+$C$13)   <- as written in D85  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2678.4
    E  entered values: E=0.5  fmt 0.00%
    H  =D85*E85*$C$7   <- as written in H85  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=12149222.4
    F:G  EMPTY (no value, no formula)
[86] B="RBS"
    C  entered values: C=500  fmt [$₦-46A]#,##0.00
    D  =C86*(1+$C$13)   <- as written in D86  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  entered values: E=0.3  fmt 0.00%
    H  =D86*E86*$C$7   <- as written in H86  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2351462.4
    F:G  EMPTY (no value, no formula)
[87] B="Blood culture"
    C  entered values: C=7000  fmt [$₦-46A]#,##0.00
    D  =C87*(1+$C$13)   <- as written in D87  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=12096
    E  entered values: E=0.05  fmt 0.00%
    H  =D87*E87*$C$7   <- as written in H87  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=5486745.6
    F:G  EMPTY (no value, no formula)
[88] B="Genotype"
    C  entered values: C=2000  fmt [$₦-46A]#,##0.00
    D  =C88*(1+$C$13)   <- as written in D88  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=3456
    E  entered values: E=0.05  fmt 0.00%
    H  =D88*E88*$C$7   <- as written in H88  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=1567641.6
    F:G  EMPTY (no value, no formula)
[89] B="Widal"
    C  entered values: C=500  fmt [$₦-46A]#,##0.00
    D  =C89*(1+$C$13)   <- as written in D89  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  entered values: E=0.1  fmt 0.00%
    H  =D89*E89*$C$7   <- as written in H89  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=783820.8
    F:G  EMPTY (no value, no formula)
[90] B="CXR"
    C  entered values: C=1500  fmt [$₦-46A]#,##0.00
    D  =C90*(1+$C$13)   <- as written in D90  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  entered values: E=0.1  fmt 0.00%
    H  =D90*E90*$C$7   <- as written in H90  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2351462.4
    F:G  EMPTY (no value, no formula)
[91] B="Gxm Blood transfusion screening"
    C  entered values: C=8500  fmt [$₦-46A]#,##0.00
    D  =C91*(1+$C$13)   <- as written in D91  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=14688
    E  entered values: E=0.05  fmt 0.00%
    H  =D91*E91*$C$7   <- as written in H91  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=6662476.8
    F:G  EMPTY (no value, no formula)
[92] B="Urinalysis"
    C  entered values: C=400  fmt [$₦-46A]#,##0.00
    D  =C92*(1+$C$13)   <- as written in D92  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.3  fmt 0.00%
    H  =D92*E92*$C$7   <- as written in H92  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=1881169.92
    F:G  EMPTY (no value, no formula)
[94] B="Subtotal"
    H  =SUM(H80:H92)   <- as written in H94  fmt [$₦]#,##0.00
        values: H=74776504.32
[96] A="2.5" | B="Non-Drug Consumables + Equipment" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | F="Units" | H="Total Cost (NGN)" | I="Notes"
[97] B="Hypo" | F="Sachets"
    C  entered values: C=50  fmt [$₦]#,##0.00
    D  =C97*(1+$C$13)   <- as written in D97  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=86.4
    E  =4*7*52*C10   <- as written in E97  (pattern 2 of 3 in this row)
        values: E=4368
    H  =D97*E97   <- as written in H97  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=377395.2
    G  EMPTY (no value, no formula)
[98] B="Detergent" | F="Sachets"
    C  entered values: C=100  fmt [$₦-468]\ #,##0.00
    D  =C98*(1+$C$13)   <- as written in D98  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=172.8
    E  =3*C7+1*C10*365   <- as written in E98  (pattern 2 of 3 in this row)
        values: E=28311
    H  =D98*E98   <- as written in H98  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4892140.8
    G  EMPTY (no value, no formula)
[99] B="Soap" | F="Pieces"
    C  entered values: C=200  fmt [$₦-468]\ #,##0.00
    D  =C99*(1+$C$13)   <- as written in D99  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=345.6
    E  =1*C7   <- as written in E99  (pattern 2 of 3 in this row)
        values: E=9072
    H  =D99*E99   <- as written in H99  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3135283.2
    G  EMPTY (no value, no formula)
[100] B="Izal" | F="Bottles"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C100*(1+$C$13)   <- as written in D100  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  =2*C10*C12   <- as written in E100  (pattern 2 of 3 in this row)
        values: E=72
    H  =D100*E100   <- as written in H100  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=186624
    G  EMPTY (no value, no formula)
[101] B="Waste bin" | F="Pieces"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C101*(1+$C$13)   <- as written in D101  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  =ceiling(1.1*C10,1)   <- as written in E101  (pattern 2 of 3 in this row)
        values: E=4
    H  =D101*E101   <- as written in H101  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=10368
    G  EMPTY (no value, no formula)
[102] B="Stethoscope" | F="Pieces"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C102*(1+$C$13)   <- as written in D102  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E  =2*C10   <- as written in E102  (pattern 2 of 3 in this row)
        values: E=6
    H  =D102*E102   <- as written in H102  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=155520
    G  EMPTY (no value, no formula)
[103] B="Blanket" | F="Pieces"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C103*(1+$C$13)   <- as written in D103  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6048
    E  =2*C11*1.25   <- as written in E103  (pattern 2 of 3 in this row)
        values: E=300
    H  =D103*E103   <- as written in H103  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1814400
    G  EMPTY (no value, no formula)
[104] B="Rechargeable lamp" | F="Pieces"
    C  entered values: C=7000  fmt [$₦]#,##0.00
    D  =C104*(1+$C$13)   <- as written in D104  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=12096
    E  =6*C10   <- as written in E104  (pattern 2 of 3 in this row)
        values: E=18
    H  =D104*E104   <- as written in H104  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=217728
    G  EMPTY (no value, no formula)
[105] B="Oxygen cylinder refill" | F="Refills"
    C  entered values: C=6000  fmt [$₦]#,##0.00
    D  =C105*(1+$C$13)   <- as written in D105  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=10368
    E  =3*C10   <- as written in E105  (pattern 2 of 3 in this row)
        values: E=9
    H  =D105*E105   <- as written in H105  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=93312
    G  EMPTY (no value, no formula)
[106] B="Feeding cups and saucers" | F="Pieces"
    C  entered values: C=700  fmt [$₦]#,##0.00
    D  =C106*(1+$C$13)   <- as written in D106  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1209.6
    E  =2*C11*1.25   <- as written in E106  (pattern 2 of 3 in this row)
        values: E=300
    H  =D106*E106   <- as written in H106  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=362880
    G  EMPTY (no value, no formula)
[107] B="Water flask" | F="Pieces"
    C  entered values: C=20000  fmt [$₦]#,##0.00
    D  =C107*(1+$C$13)   <- as written in D107  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=34560
    E  =6*C10   <- as written in E107  (pattern 2 of 3 in this row)
        values: E=18
    H  =D107*E107   <- as written in H107  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=622080
    G  EMPTY (no value, no formula)
[108] B="Wash basin" | F="Pieces"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C108*(1+$C$13)   <- as written in D108  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  =4*C10   <- as written in E108  (pattern 2 of 3 in this row)
        values: E=12
    H  =D108*E108   <- as written in H108  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=31104
    G  EMPTY (no value, no formula)
[109] B="Washing bowl" | F="Pieces"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C109*(1+$C$13)   <- as written in D109  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  =4*C10   <- as written in E109  (pattern 2 of 3 in this row)
        values: E=12
    H  =D109*E109   <- as written in H109  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=31104
    G  EMPTY (no value, no formula)
[110] B="Plastic bucket" | F="Pieces"
    C  entered values: C=1000  fmt [$₦]#,##0.00
    D  =C110*(1+$C$13)   <- as written in D110  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1728
    E  =2*C11   <- as written in E110  (pattern 2 of 3 in this row)
        values: E=240
    H  =D110*E110   <- as written in H110  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=414720
    G  EMPTY (no value, no formula)
[111] B="Plastic kettle" | F="Pieces"
    C  entered values: C=300  fmt [$₦]#,##0.00
    D  =C111*(1+$C$13)   <- as written in D111  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  =2*C11   <- as written in E111  (pattern 2 of 3 in this row)
        values: E=240
    H  =D111*E111   <- as written in H111  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=124416
    G  EMPTY (no value, no formula)
[112] B="Cabinet" | F="Pieces"
    C  entered values: C=300000  fmt [$₦]#,##0.00
    D  =C112*(1+$C$13)   <- as written in D112  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518400
    E  =1*C10   <- as written in E112  (pattern 2 of 3 in this row)
        values: E=3
    H  =D112*E112   <- as written in H112  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1555200
    G  EMPTY (no value, no formula)
[113] B="Table" | F="Pieces"
    C  entered values: C=10000  fmt [$₦]#,##0.00
    D  =C113*(1+$C$13)   <- as written in D113  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=17280
    E  =2*C10   <- as written in E113  (pattern 2 of 3 in this row)
        values: E=6
    H  =D113*E113   <- as written in H113  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=103680
    G  EMPTY (no value, no formula)
[114] B="Chair" | F="Pieces"
    C  entered values: C=6000  fmt [$₦]#,##0.00
    D  =C114*(1+$C$13)   <- as written in D114  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=10368
    E  =5*C10   <- as written in E114  (pattern 2 of 3 in this row)
        values: E=15
    H  =D114*E114   <- as written in H114  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=155520
    G  EMPTY (no value, no formula)
[115] B="Scissors" | F="Pieces"
    C  entered values: C=1000  fmt [$₦-468]\ #,##0.00
    D  =C115*(1+$C$13)   <- as written in D115  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1728
    E  =2*C10   <- as written in E115  (pattern 2 of 3 in this row)
        values: E=6
    H  =D115*E115   <- as written in H115  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=10368
    G  EMPTY (no value, no formula)
[116] B="Mackintosh (bed liner/mattress cover)" | F="Pieces"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C116*(1+$C$13)   <- as written in D116  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  =C11*1.25   <- as written in E116  (pattern 2 of 3 in this row)
        values: E=150
    H  =D116*E116   <- as written in H116  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=129600
    G  EMPTY (no value, no formula)
[117] B="Drug basket" | F="Pieces"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C117*(1+$C$13)   <- as written in D117  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3456
    E  =1*C11   <- as written in E117  (pattern 2 of 3 in this row)
        values: E=120
    H  =D117*E117   <- as written in H117  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=414720
    G  EMPTY (no value, no formula)
[118] B="Mattreses" | F="Pieces" | I="Each lasts ~2 years"
    C  entered values: C=37000  fmt [$₦]#,##0.00
    D  =C118*(1+$C$13)   <- as written in D118  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=63936
    E  =ceiling(1*C11/2,1)   <- as written in E118  (pattern 2 of 3 in this row)
        values: E=60
    H  =D118*E118   <- as written in H118  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3836160
    G  EMPTY (no value, no formula)
[119] B="Beds" | F="Pieces" | I="Each lasts ~3 years"
    C  entered values: C=45000  fmt [$₦]#,##0.00
    D  =C119*(1+$C$13)   <- as written in D119  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=77760
    E  =CEILING(1*C11/3,1)   <- as written in E119  (pattern 2 of 3 in this row)
        values: E=40
    H  =D119*E119   <- as written in H119  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3110400
    G  EMPTY (no value, no formula)
[120] B="Mats" | F="Pieces"
    C  entered values: C=2500  fmt [$₦]#,##0.00
    D  =C120*(1+$C$13)   <- as written in D120  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4320
    E  =20*C10   <- as written in E120  (pattern 2 of 3 in this row)
        values: E=60
    H  =D120*E120   <- as written in H120  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=259200
    G  EMPTY (no value, no formula)
[121] B="Potty" | F="Pieces"
    C  entered values: C=300  fmt [$₦]#,##0.00
    D  =C121*(1+$C$13)   <- as written in D121  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  =2*C11*1.25   <- as written in E121  (pattern 2 of 3 in this row)
        values: E=300
    H  =D121*E121   <- as written in H121  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=155520
    G  EMPTY (no value, no formula)
[122] B="Brooms" | F="Pieces"
    C  entered values: C=200  fmt [$₦]#,##0.00
    D  =C122*(1+$C$13)   <- as written in D122  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=345.6
    E  =15*C10   <- as written in E122  (pattern 2 of 3 in this row)
        values: E=45
    H  =D122*E122   <- as written in H122  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=15552
    G  EMPTY (no value, no formula)
[123] B="Mops" | F="Pieces"
    C  entered values: C=2500  fmt [$₦]#,##0.00
    D  =C123*(1+$C$13)   <- as written in D123  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4320
    E  =5*C10   <- as written in E123  (pattern 2 of 3 in this row)
        values: E=15
    H  =D123*E123   <- as written in H123  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=64800
    G  EMPTY (no value, no formula)
[124] B="Mop buckets" | F="Pieces"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C124*(1+$C$13)   <- as written in D124  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6048
    E  =ceiling(1.1*3*C10,1)   <- as written in E124  (pattern 2 of 3 in this row)
        values: E=10
    H  =D124*E124   <- as written in H124  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=60480
    G  EMPTY (no value, no formula)
[125] B="Aprons" | F="Pieces"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C125*(1+$C$13)   <- as written in D125  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3456
    E  =4*C10   <- as written in E125  (pattern 2 of 3 in this row)
        values: E=12
    H  =D125*E125   <- as written in H125  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=41472
    G  EMPTY (no value, no formula)
[126] B="Glucometer" | F="Pieces"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C126*(1+$C$13)   <- as written in D126  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E  =2*C10   <- as written in E126  (pattern 2 of 3 in this row)
        values: E=6
    H  =D126*E126   <- as written in H126  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=155520
    G  EMPTY (no value, no formula)
[127] B="Infrared thermometer" | F="Pieces"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C127*(1+$C$13)   <- as written in D127  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E  =4*C10   <- as written in E127  (pattern 2 of 3 in this row)
        values: E=12
    H  =D127*E127   <- as written in H127  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=311040
    G  EMPTY (no value, no formula)
[128] B="Glucometer strips" | F="Pieces"
    C  entered values: C=8500  fmt [$₦]#,##0.00
    D  =C128*(1+$C$13)   <- as written in D128  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=14688
    E  =4*C10   <- as written in E128  (pattern 2 of 3 in this row)
        values: E=12
    H  =D128*E128   <- as written in H128  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=176256
    G  EMPTY (no value, no formula)
[129] B="Pulse oximeter" | F="Pieces"
    C  entered values: C=150000  fmt [$₦]#,##0.00
    D  =C129*(1+$C$13)   <- as written in D129  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=259200
    E  =2*C10   <- as written in E129  (pattern 2 of 3 in this row)
        values: E=6
    H  =D129*E129   <- as written in H129  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1555200
    G  EMPTY (no value, no formula)
[130] B="Bed sheets" | F="Pieces"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C130*(1+$C$13)   <- as written in D130  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3456
    E  =2*C11*1.25   <- as written in E130  (pattern 2 of 3 in this row)
        values: E=300
    H  =D130*E130   <- as written in H130  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1036800
    G  EMPTY (no value, no formula)
[131] B="Cooking gas" | F="Refills"
    C  entered values: C=12000  fmt [$₦]#,##0.00
    D  =C131*(1+$C$13)   <- as written in D131  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=20736
    E  =C10*C12   <- as written in E131  (pattern 2 of 3 in this row)
        values: E=36
    H  =D131*E131   <- as written in H131  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=746496
    G  EMPTY (no value, no formula)
[132] B="Measuring cups" | F="Pieces"
    C  entered values: C=1000  fmt [$₦]#,##0.00
    D  =C132*(1+$C$13)   <- as written in D132  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1728
    E  =10*C10   <- as written in E132  (pattern 2 of 3 in this row)
        values: E=30
    H  =D132*E132   <- as written in H132  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=51840
    G  EMPTY (no value, no formula)
[133] B="Measuring containers (2 litres)" | F="Pieces"
    C  entered values: C=2500  fmt [$₦]#,##0.00
    D  =C133*(1+$C$13)   <- as written in D133  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4320
    E  =5*C10   <- as written in E133  (pattern 2 of 3 in this row)
        values: E=15
    H  =D133*E133   <- as written in H133  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=64800
    G  EMPTY (no value, no formula)
[134] B="Insecticidal net" | F="Pieces"
    C  entered values: C=2500  fmt [$₦]#,##0.00
    D  =C134*(1+$C$13)   <- as written in D134  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4320
    E  =2*C11*1.25   <- as written in E134  (pattern 2 of 3 in this row)
        values: E=300
    H  =D134*E134   <- as written in H134  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1296000
    G  EMPTY (no value, no formula)
[135] B="Sanitizer" | F="Pieces"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C135*(1+$C$13)   <- as written in D135  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  =2*C10*C12   <- as written in E135  (pattern 2 of 3 in this row)
        values: E=72
    H  =D135*E135   <- as written in H135  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=186624
    G  EMPTY (no value, no formula)
[136] B="Patient folder" | F="Pieces"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C136*(1+$C$13)   <- as written in D136  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  =C7   <- as written in E136  (pattern 2 of 3 in this row)
        values: E=9072
    H  =D136*E136   <- as written in H136  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=7838208
    G  EMPTY (no value, no formula)
[137] B="Sugar for ReSoMal" | F="Bags"
    C  entered values: C=80000  fmt [$₦]#,##0.00
    D  =C137*(1+$C$13)   <- as written in D137  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=138240
    E  =ceiling(3/2693*6750,1)   <- as written in E137  (pattern 2 of 3 in this row)
        values: E=8
    H  =D137*E137   <- as written in H137  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1105920
    G  EMPTY (no value, no formula)
[138] B="Weighing scale" | F="Pieces"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C138*(1+$C$13)   <- as written in D138  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E  =1*C10   <- as written in E138  (pattern 2 of 3 in this row)
        values: E=3
    H  =D138*E138   <- as written in H138  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=77760
    G  EMPTY (no value, no formula)
[139] B="30 ltr bucket" | F="Pieces"
    C  entered values: C=7000  fmt [$₦]#,##0.00
    D  =C139*(1+$C$13)   <- as written in D139  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=12096
    E  =2*C10   <- as written in E139  (pattern 2 of 3 in this row)
        values: E=6
    H  =D139*E139   <- as written in H139  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=72576
    G  EMPTY (no value, no formula)
[140] B="Battery for scales (Dura cell)" | F="Pieces"
    C  entered values: C=4500  fmt [$₦]#,##0.00
    D  =C140*(1+$C$13)   <- as written in D140  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7776
    E  =ceiling(1.1*2*C10,1)   <- as written in E140  (pattern 2 of 3 in this row)
        values: E=7
    H  =D140*E140   <- as written in H140  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=54432
    G  EMPTY (no value, no formula)
[141] B="Hand towel" | F="Pieces"
    C  entered values: C=1000  fmt [$₦]#,##0.00
    D  =C141*(1+$C$13)   <- as written in D141  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1728
    E  =10*C10   <- as written in E141  (pattern 2 of 3 in this row)
        values: E=30
    H  =D141*E141   <- as written in H141  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=51840
    G  EMPTY (no value, no formula)
[143] B="Subtotal"
    H  =SUM(H97:H141)   <- as written in H143  fmt [$₦]#,##0.00
        values: H=37163059.2
[145] A="2.6" | B="Referral Care" | C="Unit Cost" | D="IA Unit Cost" | H="Total Cost (NGN)" | I="Notes"
[146] A="2.6.1" | B="Transfer back to OTP" | C="Unit Cost" | D="IA Unit Cost" | E="Estimated Caseload %" | F="# of patients" | H="Total Cost (NGN)"
[147] B="Average site"
    C  entered values: C=525  fmt [$₦]#,##0.00
    D  =C147*(1+$C$13)   <- as written in D147  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=907.2
    E  entered values: E=1  fmt 0.0%
    F  =E147*C$7   <- as written in F147  (pattern 2 of 3 in this row)
        values: F=9072
    H  =D147*F147   <- as written in H147  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=8230118.4
    G  EMPTY (no value, no formula)
[149] A="2.6.3" | B="Referral for tertiary care" | C="Unit Cost" | D="IA Unit Cost" | H="Total Cost (NGN)"
[150] B="Average transport cost of referral"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C150*(1+$C$13)   <- as written in D150  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    H  =D150*C$8   <- as written in H150  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=23535360
    E:G  EMPTY (no value, no formula)
[151] B="Treatment cost @ FTH"
    C  entered values: C=100000  fmt [$₦]#,##0.00
    D  =C151*(1+$C$13)   <- as written in D151  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=172800
    H  =D151*C$8   <- as written in H151  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=156902400
    E:G  EMPTY (no value, no formula)
[153] B="Subtotal"
    H  =SUM(H147:H151)   <- as written in H153  fmt [$₦]#,##0.00
        values: H=188667878.4
[155] A="2.7" | B="Training" | C="Unit cost" | D="IA Unit Cost" | E="# of participants" | F="# of days" | H="Total Cost (NGN)"
[156] A="2.7.1" | B="Annual Training"
[157] B="Hall"
    C  entered values: C=100000  fmt [$₦]#,##0.00
    D  =C157*(1+$C$13)   <- as written in D157  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=172800
    F  entered values: F=3
    H  =D157*F157   <- as written in H157  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=518400
    E,G  EMPTY (no value, no formula)
[158] B="Breakfast"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C158*(1+$C$13)   <- as written in D158  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3456
    E  =20*C$10   <- as written in E158  (pattern 2 of 3 in this row)
        values: E=60
    F  entered values: F=3
    H  =D158*E158*F158   <- as written in H158  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=622080
    G  EMPTY (no value, no formula)
[159] B="Lunch"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C159*(1+$C$13)   <- as written in D159  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6048
    E  =20*C$10   <- as written in E159  (pattern 2 of 3 in this row)
        values: E=60
    F  entered values: F=3
    H  =D159*E159*F159   <- as written in H159  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1088640
    G  EMPTY (no value, no formula)
[160] B="Printing of training materials"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C160*(1+$C$13)   <- as written in D160  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  =20*C$10   <- as written in E160  (pattern 2 of 3 in this row)
        values: E=60
    H  =D160*E160   <- as written in H160  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=51840
    F:G  EMPTY (no value, no formula)
[161] B="Notepads"
    C  entered values: C=1000  fmt [$₦]#,##0.00
    D  =C161*(1+$C$13)   <- as written in D161  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1728
    E  =20*C$10   <- as written in E161  (pattern 2 of 3 in this row)
        values: E=60
    H  =D161*E161   <- as written in H161  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=103680
    F:G  EMPTY (no value, no formula)
[162] B="Pens"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C162*(1+$C$13)   <- as written in D162  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  =20*C$10   <- as written in E162  (pattern 2 of 3 in this row)
        values: E=60
    H  =D162*E162   <- as written in H162  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=51840
    F:G  EMPTY (no value, no formula)
[163] B="Transportation (Deba)"
    C  entered values: C=3000  fmt [$₦]#,##0.00
    D  =C163*(1+$C$13)   <- as written in D163  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=5184
    E  =20   <- as written in E163  (pattern 2 of 3 in this row)
        values: E=20
    H  =D163*E163   <- as written in H163  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=103680
    F:G  EMPTY (no value, no formula)
[164] B="Transportation (Bajoga)"
    C  entered values: C=6000  fmt [$₦]#,##0.00
    D  =C164*(1+$C$13)   <- as written in D164  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=10368
    E  =E163   <- as written in E164  (pattern 2 of 3 in this row)
        values: E=20
    H  =D164*E164   <- as written in H164  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=207360
    F:G  EMPTY (no value, no formula)
[165] B="Allowance (Internal staff)"
    C  entered values: C=9000  fmt [$₦]#,##0.00
    D  =C165*(1+$C$13)   <- as written in D165  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=15552
    E  =E163+E164   <- as written in E165  (pattern 2 of 3 in this row)
        values: E=40
    F  entered values: F=3
    H  =D165*E165*F165   <- as written in H165  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1866240
    G  EMPTY (no value, no formula)
[166] B="Allowance (External facilitators)"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C166*(1+$C$13)   <- as written in D166  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E:F  entered values: E=2, F=1
    H  =D166*E166*F166   <- as written in H166  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=51840
    G  EMPTY (no value, no formula)
[167] B="Logistics (transport, setup, etc.)"
    C  entered values: C=20000  fmt [$₦]#,##0.00
    D  =C167*(1+$C$13)   <- as written in D167  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=34560
    H  =D167   <- as written in H167  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=34560
    E:G  EMPTY (no value, no formula)
[169] A="2.7.5" | B="Quarterly Refresher Training (at facilities)"
[170] B="Training materials (printing, binding, etc.)"
    C  entered values: C=1000  fmt [$₦]#,##0.00
    D  =C170*(1+$C$13)   <- as written in D170  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1728
    E  =20*C$10   <- as written in E170  (pattern 2 of 3 in this row)
        values: E=60
    F  entered values: F=3
    H  =D170*E170*F170   <- as written in H170  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=311040
    G  EMPTY (no value, no formula)
[171] B="Refreshments"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C171*(1+$C$13)   <- as written in D171  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  =20*C$10   <- as written in E171  (pattern 2 of 3 in this row)
        values: E=60
    F  entered values: F=3
    H  =D171*E171*F171   <- as written in H171  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=466560
    G  EMPTY (no value, no formula)
[173] B="Subtotal"
    H  =SUM(H157:H171)   <- as written in H173  fmt [$₦]#,##0.00
        values: H=5477760
[175] A="2.8" | B="Staffing" | C="Monthly Salary" | D="IA Monthly Salary" | E="# of persons" | F="# of locations" | H="Total Cost (NGN)" | I="Notes"
[176] A="2.8.1 - contract staff (facility)" | B="ITP nurse" | I="Based on total bedspace"
    C  entered values: C=102500  fmt [$₦]#,##0.00
    D  =C176*(1+$C$13)   <- as written in D176  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=177120
    E  =ceiling((10/60)*C$11,1)   <- as written in E176  (pattern 2 of 3 in this row)
        values: E=20
    H  =D176*E176*$C$12   <- as written in H176  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=42508800
    F:G  EMPTY (no value, no formula)
[177] B="ITP CHEW" | I="Based on total bedspace"
    C  entered values: C=77000  fmt [$₦]#,##0.00
    D  =C177*(1+$C$13)   <- as written in D177  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=133056
    E  =ceiling((10/60)*C$11,1)   <- as written in E177  (pattern 2 of 3 in this row)
        values: E=20
    H  =D177*E177*$C$12   <- as written in H177  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=31933440
    F:G  EMPTY (no value, no formula)
[178] B="Feeding assistants" | I="Based on total bedspace"
    C  entered values: C=30000  fmt [$₦]#,##0.00
    D  =C178*(1+$C$13)   <- as written in D178  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=51840
    E  =ceiling((10/60)*C$11,1)   <- as written in E178  (pattern 2 of 3 in this row)
        values: E=20
    H  =D178*E178*$C$12   <- as written in H178  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=12441600
    F:G  EMPTY (no value, no formula)
[179] B="Pharmacy technician"
    C  entered values: C=40000  fmt [$₦]#,##0.00
    D  =C179*(1+$C$13)   <- as written in D179  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=69120
    E  entered values: E=1
    F  =C$10   <- as written in F179  (pattern 2 of 3 in this row)
        values: F=3
    H  =D179*E179*F179*$C$12   <- as written in H179  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2488320
    G  EMPTY (no value, no formula)
[180] A="2.8.2 - stipended staff" | B="Clinical mentor" | I="Just at tertiary facility"
    C  entered values: C=250000  fmt [$₦]#,##0.00
    D  =C180*(1+$C$13)   <- as written in D180  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=432000
    E:F  entered values: E=1, F=1
    H  =D180*E180*F180*$C$12   <- as written in H180  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=5184000
    G  EMPTY (no value, no formula)
[181] B="ITP physician"
    C  entered values: C=102500  fmt [$₦]#,##0.00
    D  =C181*(1+$C$13)   <- as written in D181  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=177120
    E  entered values: E=1
    F  =C$10   <- as written in F181  (pattern 2 of 3 in this row)
        values: F=3
    H  =D181*E181*F181*$C$12   <- as written in H181  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=6376320
    G  EMPTY (no value, no formula)
[182] B="Ward focal person"
    C  entered values: C=102500  fmt [$₦]#,##0.00
    D  =C182*(1+$C$13)   <- as written in D182  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=177120
    E  entered values: E=1
    F  =C$10   <- as written in F182  (pattern 2 of 3 in this row)
        values: F=3
    H  =D182*E182*F182*$C$12   <- as written in H182  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=6376320
    G  EMPTY (no value, no formula)
[183] B="Laboratory focal person"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C183*(1+$C$13)   <- as written in D183  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E  entered values: E=1
    F  =C$10   <- as written in F183  (pattern 2 of 3 in this row)
        values: F=3
    H  =D183*E183*F183*$C$12   <- as written in H183  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=933120
    G  EMPTY (no value, no formula)
[184] B="Cleaners/laundry"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C184*(1+$C$13)   <- as written in D184  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E  entered values: E=1
    F  =C9   <- as written in F184  (pattern 2 of 3 in this row)
        values: F=4
    H  =D184*E184*F184*$C$12   <- as written in H184  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1244160
    G  EMPTY (no value, no formula)
[185] A="2.8.3 - contract staff (program)" | B="Director"
    C  entered values: C=796600  fmt [$₦]#,##0.00
    D  =C185*(1+$C$13)   <- as written in D185  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1376524.8
    E  entered values: E=1
    H  =D185*E185*$C$12   <- as written in H185  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=16518297.6
    F:G  EMPTY (no value, no formula)
[186] B="Supervisor"
    C  entered values: C=284000  fmt [$₦]#,##0.00
    D  =C186*(1+$C$13)   <- as written in D186  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=490752
    E  entered values: E=1
    H  =D186*E186*$C$12   <- as written in H186  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=5889024
    F:G  EMPTY (no value, no formula)
[187] B="ITP assistant"
    C  entered values: C=90000  fmt [$₦]#,##0.00
    D  =C187*(1+$C$13)   <- as written in D187  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=155520
    E  entered values: E=1
    H  =D187*E187*$C$12   <- as written in H187  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=1866240
    F:G  EMPTY (no value, no formula)
[189] B="Subtotal"
    H  =SUM(H176:H187)   <- as written in H189  fmt [$₦]#,##0.00
        values: H=133759641.6
[191] A="2.9" | B="Transport Cost for Supervision" | C="Unit cost/month" | D="IA Unit Cost" | E="# of months" | H="Total Cost (NGN)" | I="Notes"
[192] B="Supervisor"
    C  entered values: C=20000  fmt [$₦]#,##0.00
    D  =C192*(1+$C$13)   <- as written in D192  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=34560
    E  =C$12   <- as written in E192  (pattern 2 of 3 in this row)
        values: E=12
    H  =D192*E192   <- as written in H192  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=414720
    F:G  EMPTY (no value, no formula)
[193] B="Director"
    C  entered values: C=43333.33333  fmt [$₦]#,##0.00
    D  =C193*(1+$C$13)   <- as written in D193  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=74880
    E  =C$12   <- as written in E193  (pattern 2 of 3 in this row)
        values: E=12
    H  =D193*E193   <- as written in H193  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=898560
    F:G  EMPTY (no value, no formula)
[195] B="Subtotal"
    H  =sum(H192:H193)   <- as written in H195  fmt [$₦]#,##0.00
        values: H=1313280
```
