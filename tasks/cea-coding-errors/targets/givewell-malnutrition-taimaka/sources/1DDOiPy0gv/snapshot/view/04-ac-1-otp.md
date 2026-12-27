# AC 1 - OTP

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AC 1 - OTP" | B="Outputs" | C="NGN"
[2] B="All sub-AC costs"
    C  =H19+H41+H66+H73+H89+H93+H119+H127+H137   <- as written in C2  fmt [$₦]#,##0.00
        values: C=2212519083
[3] B="Contingency"
    C  =C2*Inputs!B21   <- as written in C3  fmt [$₦]#,##0.00
        values: C=0
[4] B="Total Cost - OTP"
    C  =C2+C3   <- as written in C4  fmt [$₦]#,##0.00
        values: C=2212519083
[6] B="Inputs (Carried over from main inputs sheet)" | C="Value" | D="Unit"
[7] B="SAM patients" | D="Children"
    C  =Inputs!B2   <- as written in C7
        values: C=20160
[8] B="Under 6 months patients" | D="Children"
    C  =Inputs!B26   <- as written in C8
        values: C=1008
[9] B="Number of OTPs" | D="Facilities"
    C  =Inputs!B7   <- as written in C9
        values: C=8
[10] B="Average LOS (SAM)" | D="Weeks"
    C  =Inputs!B12   <- as written in C10
        values: C=7
[11] B="# of ITP referrals" | D="Children"
    C  =Inputs!B27   <- as written in C11
        values: C=9072
[12] B="Duration" | D="Months"
    C  =Inputs!B20   <- as written in C12
        values: C=12
[13] B="Inflation"
    C  =Inputs!B22   <- as written in C13  fmt 0.0%
        values: C=0.728
[15] A="1.1" | B="Therapeutic food and Commodities" | C="Unit Cost" | D="IA Unit Cost" | E="# of avg dispensed weekly sachet" | F="No. of weeks" | G="Quantity" | H="Total Cost (NGN)" | I="Notes"
[16] A="1.1.1a" | B="RUTF (Ctn)" | I="Deliberate overestimate on # of sachets per week as a buffer"
    C  entered values: C=75000  fmt [$₦]#,##0.00
    D  =C16*(1+$C$13)   <- as written in D16  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=129600
    E  entered values: E=15
    F  =C10   <- as written in F16  (pattern 2 of 4 in this row)  fmt 0
        values: F=7
    G  =ceiling(E16*F16*$C$7/150,1)   <- as written in G16  (pattern 3 of 4 in this row)
        values: G=14112
    H  =D16*G16   <- as written in H16  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=1828915200
[17] A="1.1.2c" | B="Water (sachet)"
    C  entered values: C=20  fmt [$₦]#,##0.00
    D  =C17*(1+$C$13)   <- as written in D17  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=34.56
    E:F  entered values: E=1, F=1
    G  =CEILING(E17*F17*$C$7,1)*7*1.2   <- as written in G17  (pattern 2 of 3 in this row)
        values: G=169344
    H  =D17*G17   <- as written in H17  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5852528.64
[19] B="Subtotal"
    H  =SUM(H16:H17)   <- as written in H19  fmt [$₦]#,##0.00
        values: H=1834767729
[21] A="1.2" | B="Drugs" | C="Price per unit" | D="IA Unit Cost" | E="Rate of Consumption - Units of Drug per Admitted Patient" | F="Unit" | G="Quantity" | H="Total Cost (NGN)" | I="Notes"
[22] B="20% Zinc oxide cream" | F="Bottles"
    C  entered values: C=360  fmt [$₦]#,##0.00
    D  =C22*(1+$C$13)   <- as written in D22  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=622.08
    E  entered values: E=0.2936562074  fmt 0.00
    G  =ceiling($C$7*E22,1)   <- as written in G22  (pattern 2 of 3 in this row)  fmt 0
        values: G=5921
    H  =G22*D22   <- as written in H22  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3683335.68
[23] B="ACT AA (infant)" | F="Sachets"
    C  entered values: C=420  fmt [$₦]#,##0.00
    D  =C23*(1+$C$13)   <- as written in D23  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=725.76
    E  entered values: E=0.17053206  fmt 0.00
    G  =ceiling($C$7*E23,1)   <- as written in G23  (pattern 2 of 3 in this row)  fmt 0
        values: G=3438
    H  =G23*D23   <- as written in H23  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2495162.88
[24] B="ACT AA (toddler)" | F="Sachets"
    C  entered values: C=480  fmt [$₦]#,##0.00
    D  =C24*(1+$C$13)   <- as written in D24  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=829.44
    E  entered values: E=0.17053206  fmt 0.00
    G  =ceiling($C$7*E24,1)   <- as written in G24  (pattern 2 of 3 in this row)  fmt 0
        values: G=3438
    H  =G24*D24   <- as written in H24  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2851614.72
[25] B="ACT tablets AL 1" | F="Sachets"
    C  entered values: C=360  fmt [$₦]#,##0.00
    D  =C25*(1+$C$13)   <- as written in D25  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=622.08
    E  entered values: E=1.511255116  fmt 0.00
    G  =ceiling($C$7*E25,1)   <- as written in G25  (pattern 2 of 3 in this row)  fmt 0
        values: G=30467
    H  =G25*D25   <- as written in H25  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=18952911.36
[26] B="ACT tablets AL 2" | F="Sachets"
    C  entered values: C=420  fmt [$₦]#,##0.00
    D  =C26*(1+$C$13)   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=725.76
    E  entered values: E=0.17053206  fmt 0.00
    G  =ceiling($C$7*E26,1)   <- as written in G26  (pattern 2 of 3 in this row)  fmt 0
        values: G=3438
    H  =G26*D26   <- as written in H26  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2495162.88
[27] B="Amoxicillin susp" | F="Bottles"
    C  entered values: C=840  fmt [$₦]#,##0.00
    D  =C27*(1+$C$13)   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1451.52
    E  entered values: E=2.455661664  fmt 0.00
    G  =ceiling($C$7*E27,1)   <- as written in G27  (pattern 2 of 3 in this row)  fmt 0
        values: G=49507
    H  =G27*D27   <- as written in H27  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=71860400.64
[28] B="Cotton wool" | F="Rolls"
    C  entered values: C=2040  fmt [$₦]#,##0.00
    D  =C28*(1+$C$13)   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3525.12
    E  entered values: E=0.00136425648  fmt 0.00
    G  =ceiling($C$7*E28,1)   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0
        values: G=28
    H  =G28*D28   <- as written in H28  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=98703.36
[29] B="Examination gloves" | F="Packs"
    C  entered values: C=3600  fmt [$₦]#,##0.00
    D  =C29*(1+$C$13)   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6220.8
    E  entered values: E=0.017053206  fmt 0.00
    G  =ceiling($C$7*E29,1)   <- as written in G29  (pattern 2 of 3 in this row)  fmt 0
        values: G=344
    H  =G29*D29   <- as written in H29  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2139955.2
[30] B="Loratadine" | F="Bottles"
    C  entered values: C=720  fmt [$₦]#,##0.00
    D  =C30*(1+$C$13)   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1244.16
    E  entered values: E=0.2796725784  fmt 0.00
    G  =ceiling($C$7*E30,1)   <- as written in G30  (pattern 2 of 3 in this row)  fmt 0
        values: G=5639
    H  =G30*D30   <- as written in H30  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=7015818.24
[31] B="Malaria RDT" | F="Packs"
    C  entered values: C=4800  fmt [$₦]#,##0.00
    D  =C31*(1+$C$13)   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=8294.4
    E  entered values: E=0.07844474761  fmt 0.00
    G  =ceiling($C$7*E31,1)   <- as written in G31  (pattern 2 of 3 in this row)  fmt 0
        values: G=1582
    H  =G31*D31   <- as written in H31  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=13121740.8
[32] B="Medicine envelopes" | F="Packs"
    C  entered values: C=600  fmt [$₦]#,##0.00
    D  =C32*(1+$C$13)   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E  entered values: E=0.01432469304  fmt 0.00
    G  =ceiling($C$7*E32,1)   <- as written in G32  (pattern 2 of 3 in this row)  fmt 0
        values: G=289
    H  =G32*D32   <- as written in H32  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=299635.2
[33] B="Methylated spirit" | F="Bottles"
    C  entered values: C=360  fmt [$₦]#,##0.00
    D  =C33*(1+$C$13)   <- as written in D33  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=622.08
    E  entered values: E=0.006821282401  fmt 0.00
    G  =ceiling($C$7*E33,1)   <- as written in G33  (pattern 2 of 3 in this row)  fmt 0
        values: G=138
    H  =G33*D33   <- as written in H33  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=85847.04
[34] B="Nystatin suspension" | F="Bottles"
    C  entered values: C=1080  fmt [$₦]#,##0.00
    D  =C34*(1+$C$13)   <- as written in D34  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1866.24
    E  entered values: E=0.4017735334  fmt 0.00
    G  =ceiling($C$7*E34,1)   <- as written in G34  (pattern 2 of 3 in this row)  fmt 0
        values: G=8100
    H  =G34*D34   <- as written in H34  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=15116544
[35] B="ORS" | F="Packs"
    C  entered values: C=360  fmt [$₦]#,##0.00
    D  =C35*(1+$C$13)   <- as written in D35  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=622.08
    E  entered values: E=0.3410641201  fmt 0.00
    G  =ceiling($C$7*E35,1)   <- as written in G35  (pattern 2 of 3 in this row)  fmt 0
        values: G=6876
    H  =G35*D35   <- as written in H35  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4277422.08
[36] B="Otomed Gutt" | F="Bottles"
    C  entered values: C=840  fmt [$₦]#,##0.00
    D  =C36*(1+$C$13)   <- as written in D36  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1451.52
    E  entered values: E=0.4208731241  fmt 0.00
    G  =ceiling($C$7*E36,1)   <- as written in G36  (pattern 2 of 3 in this row)  fmt 0
        values: G=8485
    H  =G36*D36   <- as written in H36  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=12316147.2
[37] B="Paracetamol syrup" | F="Bottles"
    C  entered values: C=480  fmt [$₦]#,##0.00
    D  =C37*(1+$C$13)   <- as written in D37  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=829.44
    E  entered values: E=0.3410641201  fmt 0.00
    G  =ceiling($C$7*E37,1)   <- as written in G37  (pattern 2 of 3 in this row)  fmt 0
        values: G=6876
    H  =G37*D37   <- as written in H37  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5703229.44
[38] B="Tabs Albendazole 400mg" | F="Tablets"
    C  entered values: C=240  fmt [$₦]#,##0.00
    D  =C38*(1+$C$13)   <- as written in D38  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=414.72
    E  entered values: E=0.4208731241  fmt 0.00
    G  =ceiling($C$7*E38,1)   <- as written in G38  (pattern 2 of 3 in this row)  fmt 0
        values: G=8485
    H  =G38*D38   <- as written in H38  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3518899.2
[39] B="Tetracycline ointment" | F="Bottles"
    C  entered values: C=480  fmt [$₦]#,##0.00
    D  =C39*(1+$C$13)   <- as written in D39  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=829.44
    E  entered values: E=0.3311732606  fmt 0.00
    G  =ceiling($C$7*E39,1)   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0
        values: G=6677
    H  =G39*D39   <- as written in H39  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5538170.88
[40] B="Zinc Sulphate" | F="Sachets"
    C  entered values: C=300  fmt [$₦]#,##0.00
    D  =C40*(1+$C$13)   <- as written in D40  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=0.2339699864  fmt 0.00
    G  =ceiling($C$7*E40,1)   <- as written in G40  (pattern 2 of 3 in this row)  fmt 0
        values: G=4717
    H  =G40*D40   <- as written in H40  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2445292.8
[41] B="Subtotal"
    H  =SUM(H22:H40)   <- as written in H41  fmt [$₦]#,##0.00
        values: H=174015993.6
[43] A="1.3" | B="OTP Equipment + Supplies" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity/location" | F="Locations" | H="Total Cost (NGN)" | I="Notes"
[44] B="30 Ltrs Hand washing container/bucket with Tape"
    C  entered values: C=3800  fmt [$₦]#,##0.00
    D  =C44*(1+$C$13)   <- as written in D44  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6566.4
    E  entered values: E=4
    F  =C$9   <- as written in F44  (pattern 2 of 3 in this row)
        values: F=8
    H  =D44*E44*F44   <- as written in H44  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=210124.8
    G  EMPTY (no value, no formula)
[45] B="6*7 Mat"
    C  entered values: C=10000  fmt [$₦]#,##0.00
    D  =C45*(1+$C$13)   <- as written in D45  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=17280
    E  entered values: E=4
    F  =C$9   <- as written in F45  (pattern 2 of 3 in this row)
        values: F=8
    H  =D45*E45*F45   <- as written in H45  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=552960
    G  EMPTY (no value, no formula)
[46] B="Antiseptic Soap (SEPTOL) - Ctn"
    C  entered values: C=12600  fmt [$₦]#,##0.00
    D  =C46*(1+$C$13)   <- as written in D46  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=21772.8
    E  entered values: E=3
    F  =C$9   <- as written in F46  (pattern 2 of 3 in this row)
        values: F=8
    H  =D46*E46*F46   <- as written in H46  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=522547.2
    G  EMPTY (no value, no formula)
[47] B="Broom"
    C  entered values: C=200  fmt [$₦]#,##0.00
    D  =C47*(1+$C$13)   <- as written in D47  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=345.6
    E  entered values: E=10
    F  =C$9   <- as written in F47  (pattern 2 of 3 in this row)
        values: F=8
    H  =D47*E47*F47   <- as written in H47  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=27648
    G  EMPTY (no value, no formula)
[48] B="Calibrated wooden H/L Board"
    C  entered values: C=60000  fmt [$₦]#,##0.00
    D  =C48*(1+$C$13)   <- as written in D48  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=103680
    E  entered values: E=2
    F  =C$9   <- as written in F48  (pattern 2 of 3 in this row)
        values: F=8
    H  =D48*E48*F48   <- as written in H48  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1658880
    G  EMPTY (no value, no formula)
[49] B="Correcting fluid"
    C  entered values: C=200  fmt [$₦]#,##0.00
    D  =C49*(1+$C$13)   <- as written in D49  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=345.6
    E  entered values: E=10
    F  =C$9   <- as written in F49  (pattern 2 of 3 in this row)
        values: F=8
    H  =D49*E49*F49   <- as written in H49  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=27648
    G  EMPTY (no value, no formula)
[50] B="Medium size polytin per bag"
    C  entered values: C=32000  fmt [$₦]#,##0.00
    D  =C50*(1+$C$13)   <- as written in D50  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=55296
    E  entered values: E=2
    F  =C$9   <- as written in F50  (pattern 2 of 3 in this row)
        values: F=8
    H  =D50*E50*F50   <- as written in H50  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=884736
    G  EMPTY (no value, no formula)
[51] B="Mopping Bucket"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C51*(1+$C$13)   <- as written in D51  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6048
    E  entered values: E=4
    F  =C$9   <- as written in F51  (pattern 2 of 3 in this row)
        values: F=8
    H  =D51*E51*F51   <- as written in H51  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=193536
    G  EMPTY (no value, no formula)
[52] B="Mops"
    C  entered values: C=2500  fmt [$₦]#,##0.00
    D  =C52*(1+$C$13)   <- as written in D52  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4320
    E  entered values: E=4
    F  =C$9   <- as written in F52  (pattern 2 of 3 in this row)
        values: F=8
    H  =D52*E52*F52   <- as written in H52  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=138240
    G  EMPTY (no value, no formula)
[53] B="Pens"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C53*(1+$C$13)   <- as written in D53  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6048
    E  entered values: E=2
    F  =C$9   <- as written in F53  (pattern 2 of 3 in this row)
        values: F=8
    H  =D53*E53*F53   <- as written in H53  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=96768
    G  EMPTY (no value, no formula)
[54] B="Digital weighing scale"
    C  entered values: C=10500  fmt [$₦]#,##0.00
    D  =C54*(1+$C$13)   <- as written in D54  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=18144
    E  entered values: E=2
    F  =C$9   <- as written in F54  (pattern 2 of 3 in this row)
        values: F=8
    H  =D54*E54*F54   <- as written in H54  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=290304
    G  EMPTY (no value, no formula)
[55] B="Stapler"
    C  entered values: C=4500  fmt [$₦]#,##0.00
    D  =C55*(1+$C$13)   <- as written in D55  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7776
    E  entered values: E=3
    F  =C$9   <- as written in F55  (pattern 2 of 3 in this row)
        values: F=8
    H  =D55*E55*F55   <- as written in H55  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=186624
    G  EMPTY (no value, no formula)
[56] B="Scissors"
    C  entered values: C=1000  fmt [$₦]#,##0.00
    D  =C56*(1+$C$13)   <- as written in D56  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1728
    E  entered values: E=3
    F  =C$9   <- as written in F56  (pattern 2 of 3 in this row)
        values: F=8
    H  =D56*E56*F56   <- as written in H56  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=41472
    G  EMPTY (no value, no formula)
[57] B="Staples (boxes)"
    C  entered values: C=600  fmt [$₦]#,##0.00
    D  =C57*(1+$C$13)   <- as written in D57  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E  entered values: E=4
    F  =C$9   <- as written in F57  (pattern 2 of 3 in this row)
        values: F=8
    H  =D57*E57*F57   <- as written in H57  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=33177.6
    G  EMPTY (no value, no formula)
[58] B="Water proof File Jacket (pack)"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C58*(1+$C$13)   <- as written in D58  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  entered values: E=30
    F  =C$9   <- as written in F58  (pattern 2 of 3 in this row)
        values: F=8
    H  =D58*E58*F58   <- as written in H58  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=622080
    G  EMPTY (no value, no formula)
[59] B="Detergent (ctn)"
    C  entered values: C=12600  fmt [$₦]#,##0.00
    D  =C59*(1+$C$13)   <- as written in D59  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=21772.8
    E  entered values: E=2
    F  =C$9   <- as written in F59  (pattern 2 of 3 in this row)
        values: F=8
    H  =D59*E59*F59   <- as written in H59  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=348364.8
    G  EMPTY (no value, no formula)
[60] B="Hand Sanitizer (pcs)"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C60*(1+$C$13)   <- as written in D60  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  entered values: E=28
    F  =C$9   <- as written in F60  (pattern 2 of 3 in this row)
        values: F=8
    H  =D60*E60*F60   <- as written in H60  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=580608
    G  EMPTY (no value, no formula)
[61] B="Hypo (bleach) ctn"
    C  entered values: C=8600  fmt [$₦]#,##0.00
    D  =C61*(1+$C$13)   <- as written in D61  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=14860.8
    E  entered values: E=23
    F  =C$9   <- as written in F61  (pattern 2 of 3 in this row)
        values: F=8
    H  =D61*E61*F61   <- as written in H61  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2734387.2
    G  EMPTY (no value, no formula)
[62] B="Izal (ctn)"
    C  entered values: C=18000  fmt [$₦]#,##0.00
    D  =C62*(1+$C$13)   <- as written in D62  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=31104
    E  entered values: E=22
    F  =C$9   <- as written in F62  (pattern 2 of 3 in this row)
        values: F=8
    H  =D62*E62*F62   <- as written in H62  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5474304
    G  EMPTY (no value, no formula)
[63] B="MUAC tapes"
    C  entered values: C=1200  fmt [$₦]#,##0.00
    D  =C63*(1+$C$13)   <- as written in D63  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2073.6
    E  entered values: E=40
    F  =C$9   <- as written in F63  (pattern 2 of 3 in this row)
        values: F=8
    H  =D63*E63*F63   <- as written in H63  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=663552
    G  EMPTY (no value, no formula)
[64] B="Tripod Metallic Hand washing container holder"
    C  entered values: C=16000  fmt [$₦]#,##0.00
    D  =C64*(1+$C$13)   <- as written in D64  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=27648
    E  entered values: E=2
    F  =C$9   <- as written in F64  (pattern 2 of 3 in this row)
        values: F=8
    H  =D64*E64*F64   <- as written in H64  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=442368
    G  EMPTY (no value, no formula)
[65] B="Notice Board"
    C  entered values: C=5000  fmt [$₦]#,##0.00
    D  =C65*(1+$C$13)   <- as written in D65  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=8640
    E  entered values: E=1
    F  =C$9   <- as written in F65  (pattern 2 of 3 in this row)
        values: F=8
    H  =D65*E65*F65   <- as written in H65  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=69120
    G  EMPTY (no value, no formula)
[66] B="Subtotal"
    H  =SUM(H44:H65)   <- as written in H66  fmt [$₦]#,##0.00
        values: H=15799449.6
[68] A="1.4" | B="U6m Counseling Supplies + Incentives" | C="Unit Cost" | D="IA Unit Cost" | E="# of patients" | F="Quantity" | G="# of weeks" | H="Total Cost (NGN)" | I="Notes"
[69] B="MIYCN counselling cards (80 pages + Extra Binding)" | I="4 sets per facility"
    C  entered values: C=9700  fmt [$₦]#,##0.00
    D  =C69*(1+$C$13)   <- as written in D69  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=16761.6
    F  =4*C9   <- as written in F69  (pattern 2 of 3 in this row)
        values: F=32
    H  =D69*F69   <- as written in H69  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=536371.2
    E,G  EMPTY (no value, no formula)
[70] B="BMS" | I="Based on historical data, ~15% of U6 cases require breastmilk supplementation"
    C  entered values: C=5000  fmt [$₦]#,##0.00
    D  =C70*(1+$C$13)   <- as written in D70  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=8640
    E  =0.148*C8   <- as written in E70  (pattern 2 of 3 in this row)
        values: E=149.184
    F:G  entered values: F=3, G=6
    H  =D70*E70*F70   <- as written in H70  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3866849.28
[71] B="Individual incentive - cash or in-kind (medium detergent)" | I="The remainder of U6 cases just receive a small incentive to come back for counseling each week"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C71*(1+$C$13)   <- as written in D71  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  =C8-E70   <- as written in E71  (pattern 2 of 3 in this row)
        values: E=858.816
    F:G  entered values: F=1, G=6
    H  =D71*E71*F71*G71   <- as written in H71  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4452102.144
[73] B="Subtotal"
    H  =SUM(H69:H71)   <- as written in H73  fmt [$₦]#,##0.00
        values: H=8855322.624
[75] A="1.5" | B="Community Mobilization" | C="Unit Cost" | D="IA Unit Cost" | H="Total Cost (NGN)" | I="Notes"
[76] A="1.5.1" | B="Transport" | C="Unit Cost" | D="IA Unit Cost" | E="Number of visits requiring transport per month" | F="Number of sites" | H="Total Cost (NGN)"
[77] B="Average Site"
    C,E  entered values: C=1750, E=5
    D  =C77*(1+$C$13)   <- as written in D77  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3024
    F  =C9   <- as written in F77  (pattern 2 of 3 in this row)
        values: F=8
    H  =D77*E77*F77*C12   <- as written in H77  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1451520
    G  EMPTY (no value, no formula)
[79] B="Item/Description" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | F="# of times per year" | G="# of locations" | H="Total Cost (NGN)"
[80] A="1.5.2" | B="Community dialogue refreshments" | I="150 participants per dialogue"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C80*(1+$C$13)   <- as written in D80  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E:F  entered values: E=150, F=6
    G  =C$9   <- as written in G80  (pattern 2 of 3 in this row)
        values: G=8
    H  =D80*E80*F80*G80   <- as written in H80  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=6220800
[81] A="1.5.3" | B="Community Mobilization Equipment/Field Training"
[82] B="Poly file jacket (psc)"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C82*(1+$C$13)   <- as written in D82  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E:F  entered values: E=4, F=2
    G  =C$9   <- as written in G82  (pattern 2 of 3 in this row)
        values: G=8
    H  =D82*E82*F82*G82   <- as written in H82  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=55296
[83] B="Stapler for each CM lead"
    C  entered values: C=4500  fmt [$₦]#,##0.00
    D  =C83*(1+$C$13)   <- as written in D83  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7776
    E:F  entered values: E=1, F=1
    G  =C$9   <- as written in G83  (pattern 2 of 3 in this row)
        values: G=8
    H  =D83*E83*F83*G83   <- as written in H83  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=62208
[84] B="Staple pins"
    C  entered values: C=600  fmt [$₦]#,##0.00
    D  =C84*(1+$C$13)   <- as written in D84  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E:F  entered values: E=1, F=1
    G  =C$9   <- as written in G84  (pattern 2 of 3 in this row)
        values: G=8
    H  =D84*E84*F84*G84   <- as written in H84  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=8294.4
[85] B="CMs counseling cards"
    C  entered values: C=10000  fmt [$₦]#,##0.00
    D  =C85*(1+$C$13)   <- as written in D85  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=17280
    E:F  entered values: E=4, F=1
    G  =C$9   <- as written in G85  (pattern 2 of 3 in this row)
        values: G=8
    H  =D85*E85*F85*G85   <- as written in H85  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=552960
[86] B="Quarterly refresher-training CMs"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C86*(1+$C$13)   <- as written in D86  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E:F  entered values: E=10, F=4
    G  =C$9   <- as written in G86  (pattern 2 of 3 in this row)
        values: G=8
    H  =D86*E86*F86*G86   <- as written in H86  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=276480
[87] B="1.5.3 Subtotal"
    H  =sum(H82:H86)   <- as written in H87  fmt [$₦]#,##0.00
        values: H=955238.4
[89] B="Subtotal"
    H  =H77+H80+H87   <- as written in H89  fmt [$₦]#,##0.00
        values: H=8627558.4
[91] A="1.6" | B="ITP Referral Transport" | C="Unit Cost" | D="IA Unit Cost" | E="Estimated Caseload %" | F="# of patients" | H="Total Cost (NGN)" | I="Notes"
[92] B="Average site"
    C  entered values: C=525  fmt [$₦]#,##0.00
    D  =C92*(1+$C$13)   <- as written in D92  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=907.2
    E  entered values: E=1  fmt 0.0%
    F  =E92*C$11   <- as written in F92  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=9072
    H  =D92*F92   <- as written in H92  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=8230118.4
    G  EMPTY (no value, no formula)
[93] B="Subtotal"
    H  =SUM(H92)   <- as written in H93  fmt [$₦]#,##0.00
        values: H=8230118.4
[95] A="1.8" | B="Staffing" | C="Monthly Salary" | D="IA Monthly Salary" | E="# of persons" | F="# of locations" | H="Total Cost (NGN)" | I="Notes"
[96] A="1.8.1" | B="Contract Staff - Facility"
[97] B="Lead Triage Officer"
    C  entered values: C=117000  fmt [$₦]#,##0.00
    D  =C97*(1+$C$13)   <- as written in D97  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=202176
    E  entered values: E=1
    F  =C$9   <- as written in F97  (pattern 2 of 3 in this row)
        values: F=8
    H  =D97*E97*F97*C$12   <- as written in H97  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=19408896
    G  EMPTY (no value, no formula)
[98] B="Triage Officer"
    C  entered values: C=100100  fmt [$₦]#,##0.00
    D  =C98*(1+$C$13)   <- as written in D98  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=172972.8
    E  entered values: E=3
    F  =C$9   <- as written in F98  (pattern 2 of 3 in this row)
        values: F=8
    H  =D98*E98*F98*C$12   <- as written in H98  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=49816166.4
    G  EMPTY (no value, no formula)
[99] B="Lead Community Mobilizer"
    C  entered values: C=58500  fmt [$₦]#,##0.00
    D  =C99*(1+$C$13)   <- as written in D99  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=101088
    E  entered values: E=1
    F  =C$9   <- as written in F99  (pattern 2 of 3 in this row)
        values: F=8
    H  =D99*E99*F99*C$12   <- as written in H99  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=9704448
    G  EMPTY (no value, no formula)
[100] B="MIYCN Counselor"
    C  entered values: C=83200  fmt [$₦]#,##0.00
    D  =C100*(1+$C$13)   <- as written in D100  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=143769.6
    E  entered values: E=1
    F  =C$9   <- as written in F100  (pattern 2 of 3 in this row)
        values: F=8
    H  =D100*E100*F100*C$12   <- as written in H100  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=13801881.6
    G  EMPTY (no value, no formula)
[101] B="1.8.1 Subtotal"
    H  =sum(H97:H100)   <- as written in H101  fmt [$₦]#,##0.00
        values: H=92731392
[103] A="1.8.2" | B="Stipended Personnel and Facility Support"
[104] B="Cleaner"
    C  entered values: C=5200  fmt [$₦]#,##0.00
    D  =C104*(1+$C$13)   <- as written in D104  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=8985.6
    E  entered values: E=1
    F  =C$9   <- as written in F104  (pattern 2 of 3 in this row)
        values: F=8
    H  =D104*E104*F104*C$12   <- as written in H104  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=862617.6
    G  EMPTY (no value, no formula)
[105] B="Security"
    C  entered values: C=5200  fmt [$₦]#,##0.00
    D  =C105*(1+$C$13)   <- as written in D105  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=8985.6
    E  entered values: E=1
    F  =C$9   <- as written in F105  (pattern 2 of 3 in this row)
        values: F=8
    H  =D105*E105*F105*C$12   <- as written in H105  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=862617.6
    G  EMPTY (no value, no formula)
[106] B="CHIPS agent" | I="Community Mobilization"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C106*(1+$C$13)   <- as written in D106  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E  entered values: E=4
    F  =C$9   <- as written in F106  (pattern 2 of 3 in this row)
        values: F=8
    H  =D106*E106*F106*C$12   <- as written in H106  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=9953280
    G  EMPTY (no value, no formula)
[107] B="Health facility general usage/maintenance"
    C  entered values: C=50500  fmt [$₦]#,##0.00
    D  =C107*(1+$C$13)   <- as written in D107  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=87264
    F  =C$9   <- as written in F107  (pattern 2 of 3 in this row)
        values: F=8
    H  =D107*F107*C$12   <- as written in H107  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=8377344
    E,G  EMPTY (no value, no formula)
[108] B="1.8.2 Subtotal"
    H  =SUM(H104:H107)   <- as written in H108  fmt [$₦]#,##0.00
        values: H=20055859.2
[110] A="1.8.4" | B="Contract Staff - Program"
[111] B="OTP Director"
    C  entered values: C=910000  fmt [$₦]#,##0.00
    D  =C111*(1+$C$13)   <- as written in D111  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1572480
    E  entered values: E=1
    H  =D111*E111*C$12   <- as written in H111  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=18869760
    F:G  EMPTY (no value, no formula)
[112] B="OTP Supervisor"
    C  entered values: C=336800  fmt [$₦]#,##0.00
    D  =C112*(1+$C$13)   <- as written in D112  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=581990.4
    E  entered values: E=1
    H  =D112*E112*C$12   <- as written in H112  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=6983884.8
    F:G  EMPTY (no value, no formula)
[113] B="CM Program Officer (Deba)"
    C  entered values: C=223900  fmt [$₦]#,##0.00
    D  =C113*(1+$C$13)   <- as written in D113  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=386899.2
    E  entered values: E=1
    H  =D113*E113*C$12   <- as written in H113  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=4642790.4
    F:G  EMPTY (no value, no formula)
[114] B="CM Program Officer (Bajoga)"
    C  entered values: C=170400  fmt [$₦]#,##0.00
    D  =C114*(1+$C$13)   <- as written in D114  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=294451.2
    E  entered values: E=1
    H  =D114*E114*C$12   <- as written in H114  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=3533414.4
    F:G  EMPTY (no value, no formula)
[115] B="Additional CM Program Officer"
    C  entered values: C=170400  fmt [$₦]#,##0.00
    D  =C115*(1+$C$13)   <- as written in D115  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=294451.2
    E  entered values: E=1
    H  =D115*E115*C$12   <- as written in H115  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=3533414.4
    F:G  EMPTY (no value, no formula)
[116] B="MIYCF Program Officer"
    C  entered values: C=170400  fmt [$₦]#,##0.00
    D  =C116*(1+$C$13)   <- as written in D116  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=294451.2
    E  entered values: E=1
    H  =D116*E116*C$12   <- as written in H116  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=3533414.4
    F:G  EMPTY (no value, no formula)
[117] B="1.8.4 Subtotal"
    H  =sum(H111:H116)   <- as written in H117  fmt [$₦]#,##0.00
        values: H=41096678.4
[119] B="Subtotal"
    H  =H101+H108+H117   <- as written in H119  fmt [$₦]#,##0.00
        values: H=153883929.6
[121] A="1.9" | B="Transport Cost for Supervision" | C="Unit cost/month" | D="IA Unit Cost" | E="# of months" | H="Total Cost (NGN)" | I="Notes"
[122] B="Average TRR for Director"
    C  entered values: C=10000  fmt [$₦]#,##0.00
    D  =C122*(1+$C$13)   <- as written in D122  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=17280
    E  =C$12   <- as written in E122  (pattern 2 of 3 in this row)
        values: E=12
    H  =D122*E122   <- as written in H122  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=207360
    F:G  EMPTY (no value, no formula)
[123] B="Average TRR for supervisors"
    C  entered values: C=4300  fmt [$₦]#,##0.00
    D  =C123*(1+$C$13)   <- as written in D123  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7430.4
    E  =C$12   <- as written in E123  (pattern 2 of 3 in this row)
        values: E=12
    H  =D123*E123   <- as written in H123  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=89164.8
    F:G  EMPTY (no value, no formula)
[124] B="Average TRR for POs, Deba"
    C  entered values: C=11350  fmt [$₦]#,##0.00
    D  =C124*(1+$C$13)   <- as written in D124  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=19612.8
    E  =C$12   <- as written in E124  (pattern 2 of 3 in this row)
        values: E=12
    H  =D124*E124   <- as written in H124  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=235353.6
    F:G  EMPTY (no value, no formula)
[125] B="Average TRR for POs, Bajoga"
    C  entered values: C=15250  fmt [$₦]#,##0.00
    D  =C125*(1+$C$13)   <- as written in D125  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=26352
    E  =C$12   <- as written in E125  (pattern 2 of 3 in this row)
        values: E=12
    H  =D125*E125   <- as written in H125  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=316224
    F:G  EMPTY (no value, no formula)
[127] B="Subtotal"
    H  =sum(H122:H125)   <- as written in H127  fmt [$₦]#,##0.00
        values: H=848102.4
[129] A="1.10" | B="Training" | C="Unit cost" | D="IA Unit Cost" | E="# of participants" | F="# of days" | H="Total Cost (NGN)"
[130] B="Hall"
    C  entered values: C=100000  fmt [$₦]#,##0.00
    D  =C130*(1+$C$13)   <- as written in D130  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=172800
    F  entered values: F=3
    H  =D130*F130   <- as written in H130  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=518400
    E,G  EMPTY (no value, no formula)
[131] B="Breakfast"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C131*(1+$C$13)   <- as written in D131  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3456
    E  =(sum(E$97:E$100)+E$106)*C$9+10   <- as written in E131  (pattern 2 of 3 in this row)
        values: E=90
    F  entered values: F=3
    H  =D131*E131*F131   <- as written in H131  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=933120
    G  EMPTY (no value, no formula)
[132] B="Lunch"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C132*(1+$C$13)   <- as written in D132  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6048
    E  =(sum(E$97:E$100)+E$106)*C$9+10   <- as written in E132  (pattern 2 of 3 in this row)
        values: E=90
    F  entered values: F=3
    H  =D132*E132*F132   <- as written in H132  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1632960
    G  EMPTY (no value, no formula)
[133] B="Transportation (average)"
    C  entered values: C=4500  fmt [$₦]#,##0.00
    D  =C133*(1+$C$13)   <- as written in D133  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7776
    E  =(sum(E$97:E$100)+E$106)*C$9   <- as written in E133  (pattern 2 of 3 in this row)
        values: E=80
    H  =D133*E133   <- as written in H133  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=622080
    F:G  EMPTY (no value, no formula)
[134] B="Allowance (Internal staff)"
    C  entered values: C=9000  fmt [$₦]#,##0.00
    D  =C134*(1+$C$13)   <- as written in D134  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=15552
    E  =E133   <- as written in E134  (pattern 2 of 3 in this row)
        values: E=80
    F  entered values: F=3
    H  =D134*E134*F134   <- as written in H134  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3732480
    G  EMPTY (no value, no formula)
[135] B="Allowance (External facilitators)"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C135*(1+$C$13)   <- as written in D135  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E:F  entered values: E=2, F=1
    H  =D135*E135*F135   <- as written in H135  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=51840
    G  EMPTY (no value, no formula)
[137] B="Subtotal"
    H  =sum(H130:H135)   <- as written in H137  fmt [$₦]#,##0.00
        values: H=7490880
```
