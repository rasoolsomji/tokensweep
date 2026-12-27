# AC 1 - OTP

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AC 1 - OTP" | B="Outputs" | C="NGN"
[2] B="All sub-AC costs"
    C  =H19+H41+H66+H73+H95+H103+H128+H136+H146   <- as written in C2  fmt [$₦]#,##0.00
        values: C=1754329720
[3] B="Contingency"
    C  =C2*Inputs!B21   <- as written in C3  fmt [$₦]#,##0.00
        values: C=0
[4] B="Total Cost - OTP"
    C  =C2+C3   <- as written in C4  fmt [$₦]#,##0.00
        values: C=1754329720
[6] B="Inputs (Carried over from main inputs sheet)" | C="Value" | D="Unit"
[7] B="SAM patients" | D="Children"
    C  =Inputs!B2   <- as written in C7
        values: C=19160
[8] B="Under 6 months patients" | D="Children"
    C  =Inputs!B26   <- as written in C8
        values: C=958
[9] B="Number of OTPs" | D="Facilities"
    C  =Inputs!B7   <- as written in C9
        values: C=8
[10] B="Average LOS (SAM)" | D="Weeks"
    C  =Inputs!B12   <- as written in C10
        values: C=7
[11] B="# of ITP referrals" | D="Children"
    C  =Inputs!B27   <- as written in C11
        values: C=8622
[12] B="Duration" | D="Months"
    C  =Inputs!B20   <- as written in C12
        values: C=12
[13] B="Inflation"
    C  =Inputs!B22   <- as written in C13  fmt 0%
        values: C=0.44
[15] A="1.1" | B="Therapeutic food and Commodities" | C="Unit Cost" | D="IA Unit Cost" | E="# of avg dispensed weekly sachet" | F="No. of weeks" | G="Quantity" | H="Total Cost (NGN)" | I="Notes"
[16] A="1.1.1a" | B="RUTF (Ctn)" | I="Deliberate overestimate on # of sachets per week as a buffer"
    C  entered values: C=75000  fmt [$₦]#,##0.00
    D  =C16*(1+$C$13)   <- as written in D16  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=108000
    E  entered values: E=15
    F  =C10   <- as written in F16  (pattern 2 of 4 in this row)  fmt 0
        values: F=7
    G  =ceiling(E16*F16*$C$7/150,1)   <- as written in G16  (pattern 3 of 4 in this row)
        values: G=13412
    H  =D16*G16   <- as written in H16  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=1448496000
[17] A="1.1.2c" | B="Water (sachet)"
    C  entered values: C=20  fmt [$₦]#,##0.00
    D  =C17*(1+$C$13)   <- as written in D17  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=28.8
    E:F  entered values: E=1, F=1
    G  =CEILING(E17*F17*$C$7,1)*7*1.2   <- as written in G17  (pattern 2 of 3 in this row)
        values: G=160944
    H  =D17*G17   <- as written in H17  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4635187.2
[19] B="Subtotal"
    H  =SUM(H16:H17)   <- as written in H19  fmt [$₦]#,##0.00
        values: H=1453131187
[21] A="1.2" | B="Drugs" | C="Price per unit" | D="IA Unit Cost" | E="Rate of Consumption - Units of Drug per Admitted Patient" | F="Unit" | G="Quantity" | H="Total Cost (NGN)" | I="Notes"
[22] B="20% Zinc oxide cream" | F="Bottles"
    C  entered values: C=360  fmt [$₦]#,##0.00
    D  =C22*(1+$C$13)   <- as written in D22  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=0.2936562074  fmt 0.00
    G  =ceiling($C$7*E22,1)   <- as written in G22  (pattern 2 of 3 in this row)  fmt 0
        values: G=5627
    H  =G22*D22   <- as written in H22  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2917036.8
[23] B="ACT AA (infant)" | F="Sachets"
    C  entered values: C=420  fmt [$₦]#,##0.00
    D  =C23*(1+$C$13)   <- as written in D23  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=604.8
    E  entered values: E=0.17053206  fmt 0.00
    G  =ceiling($C$7*E23,1)   <- as written in G23  (pattern 2 of 3 in this row)  fmt 0
        values: G=3268
    H  =G23*D23   <- as written in H23  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1976486.4
[24] B="ACT AA (toddler)" | F="Sachets"
    C  entered values: C=480  fmt [$₦]#,##0.00
    D  =C24*(1+$C$13)   <- as written in D24  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.17053206  fmt 0.00
    G  =ceiling($C$7*E24,1)   <- as written in G24  (pattern 2 of 3 in this row)  fmt 0
        values: G=3268
    H  =G24*D24   <- as written in H24  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2258841.6
[25] B="ACT tablets AL 1" | F="Sachets"
    C  entered values: C=360  fmt [$₦]#,##0.00
    D  =C25*(1+$C$13)   <- as written in D25  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=1.511255116  fmt 0.00
    G  =ceiling($C$7*E25,1)   <- as written in G25  (pattern 2 of 3 in this row)  fmt 0
        values: G=28956
    H  =G25*D25   <- as written in H25  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=15010790.4
[26] B="ACT tablets AL 2" | F="Sachets"
    C  entered values: C=420  fmt [$₦]#,##0.00
    D  =C26*(1+$C$13)   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=604.8
    E  entered values: E=0.17053206  fmt 0.00
    G  =ceiling($C$7*E26,1)   <- as written in G26  (pattern 2 of 3 in this row)  fmt 0
        values: G=3268
    H  =G26*D26   <- as written in H26  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1976486.4
[27] B="Amoxicillin susp" | F="Bottles"
    C  entered values: C=840  fmt [$₦]#,##0.00
    D  =C27*(1+$C$13)   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1209.6
    E  entered values: E=2.455661664  fmt 0.00
    G  =ceiling($C$7*E27,1)   <- as written in G27  (pattern 2 of 3 in this row)  fmt 0
        values: G=47051
    H  =G27*D27   <- as written in H27  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=56912889.6
[28] B="Cotton wool" | F="Rolls"
    C  entered values: C=2040  fmt [$₦]#,##0.00
    D  =C28*(1+$C$13)   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2937.6
    E  entered values: E=0.00136425648  fmt 0.00
    G  =ceiling($C$7*E28,1)   <- as written in G28  (pattern 2 of 3 in this row)  fmt 0
        values: G=27
    H  =G28*D28   <- as written in H28  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=79315.2
[29] B="Examination gloves" | F="Packs"
    C  entered values: C=3600  fmt [$₦]#,##0.00
    D  =C29*(1+$C$13)   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=5184
    E  entered values: E=0.017053206  fmt 0.00
    G  =ceiling($C$7*E29,1)   <- as written in G29  (pattern 2 of 3 in this row)  fmt 0
        values: G=327
    H  =G29*D29   <- as written in H29  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1695168
[30] B="Loratadine" | F="Bottles"
    C  entered values: C=720  fmt [$₦]#,##0.00
    D  =C30*(1+$C$13)   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1036.8
    E  entered values: E=0.2796725784  fmt 0.00
    G  =ceiling($C$7*E30,1)   <- as written in G30  (pattern 2 of 3 in this row)  fmt 0
        values: G=5359
    H  =G30*D30   <- as written in H30  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5556211.2
[31] B="Malaria RDT" | F="Packs"
    C  entered values: C=4800  fmt [$₦]#,##0.00
    D  =C31*(1+$C$13)   <- as written in D31  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6912
    E  entered values: E=0.07844474761  fmt 0.00
    G  =ceiling($C$7*E31,1)   <- as written in G31  (pattern 2 of 3 in this row)  fmt 0
        values: G=1504
    H  =G31*D31   <- as written in H31  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=10395648
[32] B="Medicine envelopes" | F="Packs"
    C  entered values: C=600  fmt [$₦]#,##0.00
    D  =C32*(1+$C$13)   <- as written in D32  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  entered values: E=0.01432469304  fmt 0.00
    G  =ceiling($C$7*E32,1)   <- as written in G32  (pattern 2 of 3 in this row)  fmt 0
        values: G=275
    H  =G32*D32   <- as written in H32  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=237600
[33] B="Methylated spirit" | F="Bottles"
    C  entered values: C=360  fmt [$₦]#,##0.00
    D  =C33*(1+$C$13)   <- as written in D33  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=0.006821282401  fmt 0.00
    G  =ceiling($C$7*E33,1)   <- as written in G33  (pattern 2 of 3 in this row)  fmt 0
        values: G=131
    H  =G33*D33   <- as written in H33  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=67910.4
[34] B="Nystatin suspension" | F="Bottles"
    C  entered values: C=1080  fmt [$₦]#,##0.00
    D  =C34*(1+$C$13)   <- as written in D34  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1555.2
    E  entered values: E=0.4017735334  fmt 0.00
    G  =ceiling($C$7*E34,1)   <- as written in G34  (pattern 2 of 3 in this row)  fmt 0
        values: G=7698
    H  =G34*D34   <- as written in H34  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=11971929.6
[35] B="ORS" | F="Packs"
    C  entered values: C=360  fmt [$₦]#,##0.00
    D  =C35*(1+$C$13)   <- as written in D35  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=0.3410641201  fmt 0.00
    G  =ceiling($C$7*E35,1)   <- as written in G35  (pattern 2 of 3 in this row)  fmt 0
        values: G=6535
    H  =G35*D35   <- as written in H35  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3387744
[36] B="Otomed Gutt" | F="Bottles"
    C  entered values: C=840  fmt [$₦]#,##0.00
    D  =C36*(1+$C$13)   <- as written in D36  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1209.6
    E  entered values: E=0.4208731241  fmt 0.00
    G  =ceiling($C$7*E36,1)   <- as written in G36  (pattern 2 of 3 in this row)  fmt 0
        values: G=8064
    H  =G36*D36   <- as written in H36  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=9754214.4
[37] B="Paracetamol syrup" | F="Bottles"
    C  entered values: C=480  fmt [$₦]#,##0.00
    D  =C37*(1+$C$13)   <- as written in D37  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.3410641201  fmt 0.00
    G  =ceiling($C$7*E37,1)   <- as written in G37  (pattern 2 of 3 in this row)  fmt 0
        values: G=6535
    H  =G37*D37   <- as written in H37  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4516992
[38] B="Tabs Albendazole 400mg" | F="Tablets"
    C  entered values: C=240  fmt [$₦]#,##0.00
    D  =C38*(1+$C$13)   <- as written in D38  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=345.6
    E  entered values: E=0.4208731241  fmt 0.00
    G  =ceiling($C$7*E38,1)   <- as written in G38  (pattern 2 of 3 in this row)  fmt 0
        values: G=8064
    H  =G38*D38   <- as written in H38  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2786918.4
[39] B="Tetracycline ointment" | F="Bottles"
    C  entered values: C=480  fmt [$₦]#,##0.00
    D  =C39*(1+$C$13)   <- as written in D39  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=691.2
    E  entered values: E=0.3311732606  fmt 0.00
    G  =ceiling($C$7*E39,1)   <- as written in G39  (pattern 2 of 3 in this row)  fmt 0
        values: G=6346
    H  =G39*D39   <- as written in H39  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4386355.2
[40] B="Zinc Sulphate" | F="Sachets"
    C  entered values: C=300  fmt [$₦]#,##0.00
    D  =C40*(1+$C$13)   <- as written in D40  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=432
    E  entered values: E=0.2339699864  fmt 0.00
    G  =ceiling($C$7*E40,1)   <- as written in G40  (pattern 2 of 3 in this row)  fmt 0
        values: G=4483
    H  =G40*D40   <- as written in H40  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1936656
[41] B="Subtotal"
    H  =SUM(H22:H40)   <- as written in H41  fmt [$₦]#,##0.00
        values: H=137825193.6
[43] A="1.3" | B="OTP Equipment + Supplies" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity/location" | F="Locations" | H="Total Cost (NGN)" | I="Notes"
[44] B="30 Ltrs Hand washing container/bucket with Tape"
    C  entered values: C=3800  fmt [$₦]#,##0.00
    D  =C44*(1+$C$13)   <- as written in D44  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=5472
    E  entered values: E=4
    F  =C$9   <- as written in F44  (pattern 2 of 3 in this row)
        values: F=8
    H  =D44*E44*F44   <- as written in H44  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=175104
    G  EMPTY (no value, no formula)
[45] B="6*7 Mat"
    C  entered values: C=10000  fmt [$₦]#,##0.00
    D  =C45*(1+$C$13)   <- as written in D45  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=14400
    E  entered values: E=4
    F  =C$9   <- as written in F45  (pattern 2 of 3 in this row)
        values: F=8
    H  =D45*E45*F45   <- as written in H45  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=460800
    G  EMPTY (no value, no formula)
[46] B="Antiseptic Soap (SEPTOL) - Ctn"
    C  entered values: C=12600  fmt [$₦]#,##0.00
    D  =C46*(1+$C$13)   <- as written in D46  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=18144
    E  entered values: E=3
    F  =C$9   <- as written in F46  (pattern 2 of 3 in this row)
        values: F=8
    H  =D46*E46*F46   <- as written in H46  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=435456
    G  EMPTY (no value, no formula)
[47] B="Broom"
    C  entered values: C=200  fmt [$₦]#,##0.00
    D  =C47*(1+$C$13)   <- as written in D47  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=288
    E  entered values: E=10
    F  =C$9   <- as written in F47  (pattern 2 of 3 in this row)
        values: F=8
    H  =D47*E47*F47   <- as written in H47  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=23040
    G  EMPTY (no value, no formula)
[48] B="Calibrated wooden H/L Board"
    C  entered values: C=60000  fmt [$₦]#,##0.00
    D  =C48*(1+$C$13)   <- as written in D48  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=86400
    E  entered values: E=2
    F  =C$9   <- as written in F48  (pattern 2 of 3 in this row)
        values: F=8
    H  =D48*E48*F48   <- as written in H48  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1382400
    G  EMPTY (no value, no formula)
[49] B="Correcting fluid"
    C  entered values: C=200  fmt [$₦]#,##0.00
    D  =C49*(1+$C$13)   <- as written in D49  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=288
    E  entered values: E=10
    F  =C$9   <- as written in F49  (pattern 2 of 3 in this row)
        values: F=8
    H  =D49*E49*F49   <- as written in H49  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=23040
    G  EMPTY (no value, no formula)
[50] B="Medium size polytin per bag"
    C  entered values: C=32000  fmt [$₦]#,##0.00
    D  =C50*(1+$C$13)   <- as written in D50  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=46080
    E  entered values: E=2
    F  =C$9   <- as written in F50  (pattern 2 of 3 in this row)
        values: F=8
    H  =D50*E50*F50   <- as written in H50  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=737280
    G  EMPTY (no value, no formula)
[51] B="Mopping Bucket"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C51*(1+$C$13)   <- as written in D51  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=5040
    E  entered values: E=4
    F  =C$9   <- as written in F51  (pattern 2 of 3 in this row)
        values: F=8
    H  =D51*E51*F51   <- as written in H51  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=161280
    G  EMPTY (no value, no formula)
[52] B="Mops"
    C  entered values: C=2500  fmt [$₦]#,##0.00
    D  =C52*(1+$C$13)   <- as written in D52  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3600
    E  entered values: E=4
    F  =C$9   <- as written in F52  (pattern 2 of 3 in this row)
        values: F=8
    H  =D52*E52*F52   <- as written in H52  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=115200
    G  EMPTY (no value, no formula)
[53] B="Pens"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C53*(1+$C$13)   <- as written in D53  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=5040
    E  entered values: E=2
    F  =C$9   <- as written in F53  (pattern 2 of 3 in this row)
        values: F=8
    H  =D53*E53*F53   <- as written in H53  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=80640
    G  EMPTY (no value, no formula)
[54] B="Digital weighing scale"
    C  entered values: C=10500  fmt [$₦]#,##0.00
    D  =C54*(1+$C$13)   <- as written in D54  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=15120
    E  entered values: E=2
    F  =C$9   <- as written in F54  (pattern 2 of 3 in this row)
        values: F=8
    H  =D54*E54*F54   <- as written in H54  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=241920
    G  EMPTY (no value, no formula)
[55] B="Stapler"
    C  entered values: C=4500  fmt [$₦]#,##0.00
    D  =C55*(1+$C$13)   <- as written in D55  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6480
    E  entered values: E=3
    F  =C$9   <- as written in F55  (pattern 2 of 3 in this row)
        values: F=8
    H  =D55*E55*F55   <- as written in H55  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=155520
    G  EMPTY (no value, no formula)
[56] B="Scissors"
    C  entered values: C=1000  fmt [$₦]#,##0.00
    D  =C56*(1+$C$13)   <- as written in D56  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1440
    E  entered values: E=3
    F  =C$9   <- as written in F56  (pattern 2 of 3 in this row)
        values: F=8
    H  =D56*E56*F56   <- as written in H56  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=34560
    G  EMPTY (no value, no formula)
[57] B="Staples (boxes)"
    C  entered values: C=600  fmt [$₦]#,##0.00
    D  =C57*(1+$C$13)   <- as written in D57  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  entered values: E=4
    F  =C$9   <- as written in F57  (pattern 2 of 3 in this row)
        values: F=8
    H  =D57*E57*F57   <- as written in H57  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=27648
    G  EMPTY (no value, no formula)
[58] B="Water proof File Jacket (pack)"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C58*(1+$C$13)   <- as written in D58  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2160
    E  entered values: E=30
    F  =C$9   <- as written in F58  (pattern 2 of 3 in this row)
        values: F=8
    H  =D58*E58*F58   <- as written in H58  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=518400
    G  EMPTY (no value, no formula)
[59] B="Detergent (ctn)"
    C  entered values: C=12600  fmt [$₦]#,##0.00
    D  =C59*(1+$C$13)   <- as written in D59  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=18144
    E  entered values: E=2
    F  =C$9   <- as written in F59  (pattern 2 of 3 in this row)
        values: F=8
    H  =D59*E59*F59   <- as written in H59  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=290304
    G  EMPTY (no value, no formula)
[60] B="Hand Sanitizer (pcs)"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C60*(1+$C$13)   <- as written in D60  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2160
    E  entered values: E=28
    F  =C$9   <- as written in F60  (pattern 2 of 3 in this row)
        values: F=8
    H  =D60*E60*F60   <- as written in H60  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=483840
    G  EMPTY (no value, no formula)
[61] B="Hypo (bleach) ctn"
    C  entered values: C=8600  fmt [$₦]#,##0.00
    D  =C61*(1+$C$13)   <- as written in D61  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=12384
    E  entered values: E=23
    F  =C$9   <- as written in F61  (pattern 2 of 3 in this row)
        values: F=8
    H  =D61*E61*F61   <- as written in H61  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2278656
    G  EMPTY (no value, no formula)
[62] B="Izal (ctn)"
    C  entered values: C=18000  fmt [$₦]#,##0.00
    D  =C62*(1+$C$13)   <- as written in D62  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=25920
    E  entered values: E=22
    F  =C$9   <- as written in F62  (pattern 2 of 3 in this row)
        values: F=8
    H  =D62*E62*F62   <- as written in H62  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4561920
    G  EMPTY (no value, no formula)
[63] B="MUAC tapes"
    C  entered values: C=1200  fmt [$₦]#,##0.00
    D  =C63*(1+$C$13)   <- as written in D63  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1728
    E  entered values: E=40
    F  =C$9   <- as written in F63  (pattern 2 of 3 in this row)
        values: F=8
    H  =D63*E63*F63   <- as written in H63  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=552960
    G  EMPTY (no value, no formula)
[64] B="Tripod Metallic Hand washing container holder"
    C  entered values: C=16000  fmt [$₦]#,##0.00
    D  =C64*(1+$C$13)   <- as written in D64  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=23040
    E  entered values: E=2
    F  =C$9   <- as written in F64  (pattern 2 of 3 in this row)
        values: F=8
    H  =D64*E64*F64   <- as written in H64  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=368640
    G  EMPTY (no value, no formula)
[65] B="Notice Board"
    C  entered values: C=5000  fmt [$₦]#,##0.00
    D  =C65*(1+$C$13)   <- as written in D65  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7200
    E  entered values: E=1
    F  =C$9   <- as written in F65  (pattern 2 of 3 in this row)
        values: F=8
    H  =D65*E65*F65   <- as written in H65  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=57600
    G  EMPTY (no value, no formula)
[66] B="Subtotal"
    H  =SUM(H44:H65)   <- as written in H66  fmt [$₦]#,##0.00
        values: H=13166208
[68] A="1.4" | B="U6m Counseling Supplies + Incentives" | C="Unit Cost" | D="IA Unit Cost" | E="# of patients" | F="Quantity" | G="# of weeks" | H="Total Cost (NGN)" | I="Notes"
[69] B="MIYCN counselling cards (80 pages + Extra Binding)" | I="4 sets per facility"
    C  entered values: C=9700  fmt [$₦]#,##0.00
    D  =C69*(1+$C$13)   <- as written in D69  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=13968
    F  =4*C9   <- as written in F69  (pattern 2 of 3 in this row)
        values: F=32
    H  =D69*F69   <- as written in H69  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=446976
    E,G  EMPTY (no value, no formula)
[70] B="BMS" | I="Based on historical data, ~15% of U6 cases require breastmilk supplementation"
    C  entered values: C=5000  fmt [$₦]#,##0.00
    D  =C70*(1+$C$13)   <- as written in D70  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7200
    E  =0.148*C8   <- as written in E70  (pattern 2 of 3 in this row)
        values: E=141.784
    F:G  entered values: F=3, G=6
    H  =D70*E70*F70   <- as written in H70  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3062534.4
[71] B="Individual incentive - cash or in-kind (medium detergent)" | I="The remainder of U6 cases just receive a small incentive to come back for counseling each week"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C71*(1+$C$13)   <- as written in D71  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=720
    E  =C8-E70   <- as written in E71  (pattern 2 of 3 in this row)
        values: E=816.216
    F:G  entered values: F=1, G=6
    H  =D71*E71*F71*G71   <- as written in H71  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3526053.12
[73] B="Subtotal"
    H  =SUM(H69:H71)   <- as written in H73  fmt [$₦]#,##0.00
        values: H=7035563.52
[75] A="1.5" | B="Community Mobilization" | C="Unit Cost" | D="IA Unit Cost" | H="Total Cost (NGN)" | I="Notes"
[76] A="1.5.1" | B="Transport"
[77] B="Site" | C="Unit Cost" | D="IA Unit Cost" | E="Number of visits requiring transport per month" | H="Total Cost (NGN)"
[78] B="Jalingo/Ashaka"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C78*(1+$C$13)   <- as written in D78  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2160
    E  entered values: E=5
    H  =D78*E78*$C$12   <- as written in H78  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=129600
    F:G  EMPTY (no value, no formula)
[79] B="Sangaru/Bajoga"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C79*(1+$C$13)   <- as written in D79  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2160
    E  entered values: E=5
    H  =D79*E79*$C$12   <- as written in H79  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=129600
    F:G  EMPTY (no value, no formula)
[80] B="Kuri"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C80*(1+$C$13)   <- as written in D80  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2880
    E  entered values: E=5
    H  =D80*E80*$C$12   <- as written in H80  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=172800
    F:G  EMPTY (no value, no formula)
[81] B="Kurjale"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C81*(1+$C$13)   <- as written in D81  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2880
    E  entered values: E=5
    H  =D81*E81*$C$12   <- as written in H81  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=172800
    F:G  EMPTY (no value, no formula)
[82] B="New sites"
    D  =average(D78:D81)   <- as written in D82  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2520
    E  entered values: E=5
    H  =D82*E82*$C$12*2   <- as written in H82  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=302400
    F:G  EMPTY (no value, no formula)
[83] B="1.5.1 Subtotal"
    H  =sum(H78:H81)   <- as written in H83  fmt [$₦]#,##0.00
        values: H=604800
[85] B="Item/Description" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | F="# of times per year" | G="# of locations" | H="Total Cost (NGN)"
[86] A="1.5.2" | B="Community dialogue refreshments" | I="150 participants per dialogue"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C86*(1+$C$13)   <- as written in D86  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=720
    E:F  entered values: E=150, F=6
    G  =C$9   <- as written in G86  (pattern 2 of 3 in this row)
        values: G=8
    H  =D86*E86*F86*G86   <- as written in H86  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5184000
[87] A="1.5.3" | B="Community Mobilization Equipment/Field Training"
[88] B="Poly file jacket (psc)"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C88*(1+$C$13)   <- as written in D88  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=720
    E:F  entered values: E=4, F=2
    G  =C$9   <- as written in G88  (pattern 2 of 3 in this row)
        values: G=8
    H  =D88*E88*F88*G88   <- as written in H88  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=46080
[89] B="Stapler for each CM lead"
    C  entered values: C=4500  fmt [$₦]#,##0.00
    D  =C89*(1+$C$13)   <- as written in D89  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6480
    E:F  entered values: E=1, F=1
    G  =C$9   <- as written in G89  (pattern 2 of 3 in this row)
        values: G=8
    H  =D89*E89*F89*G89   <- as written in H89  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=51840
[90] B="Staple pins"
    C  entered values: C=600  fmt [$₦]#,##0.00
    D  =C90*(1+$C$13)   <- as written in D90  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E:F  entered values: E=1, F=1
    G  =C$9   <- as written in G90  (pattern 2 of 3 in this row)
        values: G=8
    H  =D90*E90*F90*G90   <- as written in H90  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=6912
[91] B="CMs counseling cards"
    C  entered values: C=10000  fmt [$₦]#,##0.00
    D  =C91*(1+$C$13)   <- as written in D91  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=14400
    E:F  entered values: E=4, F=1
    G  =C$9   <- as written in G91  (pattern 2 of 3 in this row)
        values: G=8
    H  =D91*E91*F91*G91   <- as written in H91  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=460800
[92] B="Quarterly refresher-training CMs"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C92*(1+$C$13)   <- as written in D92  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=720
    E:F  entered values: E=10, F=4
    G  =C$9   <- as written in G92  (pattern 2 of 3 in this row)
        values: G=8
    H  =D92*E92*F92*G92   <- as written in H92  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=230400
[93] B="1.5.3 Subtotal"
    H  =sum(H88:H92)   <- as written in H93  fmt [$₦]#,##0.00
        values: H=796032
[95] B="Subtotal"
    H  =H83+H86+H93   <- as written in H95  fmt [$₦]#,##0.00
        values: H=6584832
[97] A="1.6" | B="ITP Referral Transport" | C="Unit Cost" | D="IA Unit Cost" | E="Estimated Caseload %" | F="# of patients" | H="Total Cost (NGN)" | I="Notes"
[98] B="Kuri"
    C  entered values: C=600  fmt [$₦]#,##0.00
    D  =C98*(1+$C$13)   <- as written in D98  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=864
    E  =1/6   <- as written in E98  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.1666666667
    F  =E98*C$11   <- as written in F98  (pattern 3 of 4 in this row)
        values: F=1437
    H  =D98*F98   <- as written in H98  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=1241568
    G  EMPTY (no value, no formula)
[99] B="Kurjale"
    C  entered values: C=800  fmt [$₦]#,##0.00
    D  =C99*(1+$C$13)   <- as written in D99  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=1152
    E  =1/6   <- as written in E99  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.1666666667
    F  =E99*C$11   <- as written in F99  (pattern 3 of 4 in this row)
        values: F=1437
    H  =D99*F99   <- as written in H99  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=1655424
    G  EMPTY (no value, no formula)
[100] B="Jalingo"
    C  entered values: C=500  fmt [$₦]#,##0.00
    D  =C100*(1+$C$13)   <- as written in D100  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=720
    E  =1/6   <- as written in E100  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.1666666667
    F  =E100*C$11   <- as written in F100  (pattern 3 of 4 in this row)
        values: F=1437
    H  =D100*F100   <- as written in H100  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=1034640
    G  EMPTY (no value, no formula)
[101] B="Sangaru"
    C  entered values: C=200  fmt [$₦]#,##0.00
    D  =C101*(1+$C$13)   <- as written in D101  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=288
    E  =1/6   <- as written in E101  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.1666666667
    F  =E101*C$11   <- as written in F101  (pattern 3 of 4 in this row)
        values: F=1437
    H  =D101*F101   <- as written in H101  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=413856
    G  EMPTY (no value, no formula)
[102] B="New sites"
    D  =average(D98:D101)   <- as written in D102  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=756
    E  =1/6*2   <- as written in E102  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.3333333333
    F  =E102*C$11   <- as written in F102  (pattern 3 of 4 in this row)
        values: F=2874
    H  =D102*F102   <- as written in H102  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=2172744
    G  EMPTY (no value, no formula)
[103] B="Subtotal"
    H  =SUM(H98:H101)   <- as written in H103  fmt [$₦]#,##0.00
        values: H=4345488
[105] A="1.8" | B="Staffing" | C="Monthly Salary" | D="IA Monthly Salary" | E="# of persons" | F="# of locations" | H="Total Cost (NGN)" | I="Notes"
[106] A="1.8.1" | B="Contract Staff - Facility"
[107] B="Lead Triage Officer"
    C  entered values: C=117000  fmt [$₦]#,##0.00
    D  =C107*(1+$C$13)   <- as written in D107  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=168480
    E  entered values: E=1
    F  =C$9   <- as written in F107  (pattern 2 of 3 in this row)
        values: F=8
    H  =D107*E107*F107*C$12   <- as written in H107  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=16174080
    G  EMPTY (no value, no formula)
[108] B="Triage Officer"
    C  entered values: C=100100  fmt [$₦]#,##0.00
    D  =C108*(1+$C$13)   <- as written in D108  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=144144
    E  entered values: E=3
    F  =C$9   <- as written in F108  (pattern 2 of 3 in this row)
        values: F=8
    H  =D108*E108*F108*C$12   <- as written in H108  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=41513472
    G  EMPTY (no value, no formula)
[109] B="Lead Community Mobilizer"
    C  entered values: C=58500  fmt [$₦]#,##0.00
    D  =C109*(1+$C$13)   <- as written in D109  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=84240
    E  entered values: E=1
    F  =C$9   <- as written in F109  (pattern 2 of 3 in this row)
        values: F=8
    H  =D109*E109*F109*C$12   <- as written in H109  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=8087040
    G  EMPTY (no value, no formula)
[110] B="MIYCN Counselor"
    C  entered values: C=83200  fmt [$₦]#,##0.00
    D  =C110*(1+$C$13)   <- as written in D110  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=119808
    E  entered values: E=1
    F  =C$9   <- as written in F110  (pattern 2 of 3 in this row)
        values: F=8
    H  =D110*E110*F110*C$12   <- as written in H110  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=11501568
    G  EMPTY (no value, no formula)
[111] B="1.8.1 Subtotal"
    H  =sum(H107:H110)   <- as written in H111  fmt [$₦]#,##0.00
        values: H=77276160
[113] A="1.8.2" | B="Stipended Personnel and Facility Support"
[114] B="Cleaner"
    C  entered values: C=5200  fmt [$₦]#,##0.00
    D  =C114*(1+$C$13)   <- as written in D114  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7488
    E  entered values: E=1
    F  =C$9   <- as written in F114  (pattern 2 of 3 in this row)
        values: F=8
    H  =D114*E114*F114*C$12   <- as written in H114  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=718848
    G  EMPTY (no value, no formula)
[115] B="Security"
    C  entered values: C=5200  fmt [$₦]#,##0.00
    D  =C115*(1+$C$13)   <- as written in D115  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7488
    E  entered values: E=1
    F  =C$9   <- as written in F115  (pattern 2 of 3 in this row)
        values: F=8
    H  =D115*E115*F115*C$12   <- as written in H115  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=718848
    G  EMPTY (no value, no formula)
[116] B="CHIPS agent" | I="Community Mobilization"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C116*(1+$C$13)   <- as written in D116  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=21600
    E  entered values: E=4
    F  =C$9   <- as written in F116  (pattern 2 of 3 in this row)
        values: F=8
    H  =D116*E116*F116*C$12   <- as written in H116  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=8294400
    G  EMPTY (no value, no formula)
[117] B="Health facility general usage/maintenance"
    C  entered values: C=50500  fmt [$₦]#,##0.00
    D  =C117*(1+$C$13)   <- as written in D117  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=72720
    F  =C$9   <- as written in F117  (pattern 2 of 3 in this row)
        values: F=8
    H  =D117*F117*C$12   <- as written in H117  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=6981120
    E,G  EMPTY (no value, no formula)
[118] B="1.8.2 Subtotal"
    H  =SUM(H114:H117)   <- as written in H118  fmt [$₦]#,##0.00
        values: H=16713216
[120] A="1.8.4" | B="Contract Staff - Program"
[121] B="OTP Director"
    C  entered values: C=910000  fmt [$₦]#,##0.00
    D  =C121*(1+$C$13)   <- as written in D121  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1310400
    E  entered values: E=1
    H  =D121*E121*C$12   <- as written in H121  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=15724800
    F:G  EMPTY (no value, no formula)
[122] B="OTP Supervisor"
    C  entered values: C=336800  fmt [$₦]#,##0.00
    D  =C122*(1+$C$13)   <- as written in D122  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=484992
    E  entered values: E=1
    H  =D122*E122*C$12   <- as written in H122  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=5819904
    F:G  EMPTY (no value, no formula)
[123] B="CM Program Officer (Deba)"
    C  entered values: C=223900  fmt [$₦]#,##0.00
    D  =C123*(1+$C$13)   <- as written in D123  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=322416
    E  entered values: E=1
    H  =D123*E123*C$12   <- as written in H123  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=3868992
    F:G  EMPTY (no value, no formula)
[124] B="CM Program Officer (Bajoga)"
    C  entered values: C=170400  fmt [$₦]#,##0.00
    D  =C124*(1+$C$13)   <- as written in D124  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=245376
    E  entered values: E=1
    H  =D124*E124*C$12   <- as written in H124  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2944512
    F:G  EMPTY (no value, no formula)
[125] B="MIYCF Program Officer"
    C  entered values: C=170400  fmt [$₦]#,##0.00
    D  =C125*(1+$C$13)   <- as written in D125  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=245376
    E  entered values: E=1
    H  =D125*E125*C$12   <- as written in H125  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2944512
    F:G  EMPTY (no value, no formula)
[126] B="1.8.4 Subtotal"
    H  =sum(H121:H125)   <- as written in H126  fmt [$₦]#,##0.00
        values: H=31302720
[128] B="Subtotal"
    H  =H111+H118+H126   <- as written in H128  fmt [$₦]#,##0.00
        values: H=125292096
[130] A="1.9" | B="Transport Cost for Supervision" | C="Unit cost/month" | D="IA Unit Cost" | E="# of months" | H="Total Cost (NGN)" | I="Notes"
[131] B="Average TRR for Director"
    C  entered values: C=10000  fmt [$₦]#,##0.00
    D  =C131*(1+$C$13)   <- as written in D131  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=14400
    E  =C$12   <- as written in E131  (pattern 2 of 3 in this row)
        values: E=12
    H  =D131*E131   <- as written in H131  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=172800
    F:G  EMPTY (no value, no formula)
[132] B="Average TRR for supervisors"
    C  entered values: C=4300  fmt [$₦]#,##0.00
    D  =C132*(1+$C$13)   <- as written in D132  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6192
    E  =C$12   <- as written in E132  (pattern 2 of 3 in this row)
        values: E=12
    H  =D132*E132   <- as written in H132  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=74304
    F:G  EMPTY (no value, no formula)
[133] B="Average TRR for POs, Deba"
    C  entered values: C=11350  fmt [$₦]#,##0.00
    D  =C133*(1+$C$13)   <- as written in D133  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=16344
    E  =C$12   <- as written in E133  (pattern 2 of 3 in this row)
        values: E=12
    H  =D133*E133   <- as written in H133  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=196128
    F:G  EMPTY (no value, no formula)
[134] B="Average TRR for POs, Bajoga"
    C  entered values: C=15250  fmt [$₦]#,##0.00
    D  =C134*(1+$C$13)   <- as written in D134  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=21960
    E  =C$12   <- as written in E134  (pattern 2 of 3 in this row)
        values: E=12
    H  =D134*E134   <- as written in H134  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=263520
    F:G  EMPTY (no value, no formula)
[136] B="Subtotal"
    H  =sum(H131:H134)   <- as written in H136  fmt [$₦]#,##0.00
        values: H=706752
[138] A="1.10" | B="Training" | C="Unit cost" | D="IA Unit Cost" | E="# of participants" | F="# of days" | H="Total Cost (NGN)"
[139] B="Hall"
    C  entered values: C=100000  fmt [$₦]#,##0.00
    D  =C139*(1+$C$13)   <- as written in D139  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=144000
    F  entered values: F=3
    H  =D139*F139   <- as written in H139  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=432000
    E,G  EMPTY (no value, no formula)
[140] B="Breakfast"
    C  entered values: C=2000  fmt [$₦]#,##0.00
    D  =C140*(1+$C$13)   <- as written in D140  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2880
    E  =(sum(E$107:E$110)+E$116)*C$9+10   <- as written in E140  (pattern 2 of 3 in this row)
        values: E=90
    F  entered values: F=3
    H  =D140*E140*F140   <- as written in H140  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=777600
    G  EMPTY (no value, no formula)
[141] B="Lunch"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C141*(1+$C$13)   <- as written in D141  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=5040
    E  =(sum(E$107:E$110)+E$116)*C$9+10   <- as written in E141  (pattern 2 of 3 in this row)
        values: E=90
    F  entered values: F=3
    H  =D141*E141*F141   <- as written in H141  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1360800
    G  EMPTY (no value, no formula)
[142] B="Transportation (average)"
    C  entered values: C=4500  fmt [$₦]#,##0.00
    D  =C142*(1+$C$13)   <- as written in D142  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6480
    E  =(sum(E$107:E$110)+E$116)*C$9   <- as written in E142  (pattern 2 of 3 in this row)
        values: E=80
    H  =D142*E142   <- as written in H142  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=518400
    F:G  EMPTY (no value, no formula)
[143] B="Allowance (Internal staff)"
    C  entered values: C=9000  fmt [$₦]#,##0.00
    D  =C143*(1+$C$13)   <- as written in D143  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=12960
    E  =E142   <- as written in E143  (pattern 2 of 3 in this row)
        values: E=80
    F  entered values: F=3
    H  =D143*E143*F143   <- as written in H143  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3110400
    G  EMPTY (no value, no formula)
[144] B="Allowance (External facilitators)"
    C  entered values: C=15000  fmt [$₦]#,##0.00
    D  =C144*(1+$C$13)   <- as written in D144  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=21600
    E:F  entered values: E=2, F=1
    H  =D144*E144*F144   <- as written in H144  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=43200
    G  EMPTY (no value, no formula)
[146] B="Subtotal"
    H  =sum(H139:H144)   <- as written in H146  fmt [$₦]#,##0.00
        values: H=6242400
```
