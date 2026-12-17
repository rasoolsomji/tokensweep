# Estimated ACM in Nigeria

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Input:" | B="Weight"
[2] A="GBD" | F="Source"
    B  entered values: B=0.4  fmt 0%
[3] A="UN IGME"
    B  entered values: B=0.2  fmt 0%
[4] A="MICS 2021 (after adjustments)"
    B  entered values: B=0.4  fmt 0%
[6] A="State" | B="Zone" | C="1-59 month population" [note] | D="Probability of death before age 5, GBD 2021" | E="Zonal mean, GBD" | F="Probability of death before age 5, UN IGME 2021" | H="Probability of death before age 5, MICS 2021" | I="Zonal average probability of death before age 5, 2021 MICS" | J="Average state level variation from zonal average in 2021 MICS, 2018 DHS, 2016-17 MICS" | K="Probability of death before age 5, 2021 MICS, after state-level adjustment" | L="Weighted average" | M="Adjustment" | N="Weighted average of all zonal means" | O="adjustment from zonal mean only method"
[7] A="Abia" | B="South East"
    C  entered values: C=681626  fmt #,##0
    D,I:L  entered values: D=0.071480796, I=0.054, J=0.02874425574, K=0.08274425574, L=0.0802840207  fmt 0.0%
    E:H,M  entered values: E=0.0588183608, F=0.09297, G=0.08965277065, H=0.115, M=0.1231551017  fmt 0%
    N  =$B$2*E7+$B$3*G7+$B$4*I7   <- as written in N7  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.06305789845
    O  =N7/D7-1   <- as written in O7  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.1178344118
[8] A="Adamawa" | B="North East"
    C  entered values: C=552659  fmt #,##0
    D,I:L  entered values: D=0.118841297, I=0.114, J=-0.03781951382, K=0.07618048618, L=0.1025267133  fmt 0.0%
    E:H,M  entered values: E=0.1157566837, F=0.12259, G=0.1410420408, H=0.063, M=-0.1372804247  fmt 0%
    N  =$B$2*E8+$B$3*G8+$B$4*I8   <- as written in N8  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1201110816
    O  =N8/D8-1   <- as written in O8  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.01068470878
[9] A="Akwa Ibom" | B="South South"
    C  entered values: C=295272  fmt #,##0
    D,I:L  entered values: D=0.06013788, I=0.082, J=0.0020813, K=0.0840813, L=0.081079672  fmt 0.0%
    E:H,M  entered values: E=0.06594472229, F=0.11696, G=0.08004294223, H=0.049, M=0.348229635  fmt 0%
    N  =$B$2*E9+$B$3*G9+$B$4*I9   <- as written in N9  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.07518647736
    O  =N9/D9-1   <- as written in O9  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.2502349162
[10] A="Anambra" | B="South East"
    C  entered values: C=928649  fmt #,##0
    D,I:L  entered values: D=0.054148055, I=0.054, J=-0.02158907759, K=0.03241092241, L=0.04832559096  fmt 0.0%
    E:H,M  entered values: E=0.0588183608, F=0.06851, G=0.08965277065, H=0.022, M=-0.1075285906  fmt 0%
    N  =$B$2*E10+$B$3*G10+$B$4*I10   <- as written in N10  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.06305789845
    O  =N10/D10-1   <- as written in O10  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1645459555
[11] A="Bauchi" | B="North East"
    C  entered values: C=1377131  fmt #,##0
    D,I:L  entered values: D=0.150124604, I=0.114, J=0.03218048618, K=0.1461804862, L=0.1492580361  fmt 0.0%
    E:H,M  entered values: E=0.1157566837, F=0.15368, G=0.1410420408, H=0.153, M=-0.005772324487  fmt 0%
    N  =$B$2*E11+$B$3*G11+$B$4*I11   <- as written in N11  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1201110816
    O  =N11/D11-1   <- as written in O11  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.1999240734
[12] A="Bayelsa" | B="South South"
    C  entered values: C=106772  fmt #,##0
    D,I:L  entered values: D=0.062650291, I=0.082, J=0.0040813, K=0.0860813, L=0.0699426364  fmt 0.0%
    E:H,M  entered values: E=0.06594472229, F=0.05225, G=0.08004294223, H=0.1, M=0.1163976301  fmt 0%
    N  =$B$2*E12+$B$3*G12+$B$4*I12   <- as written in N12  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.07518647736
    O  =N12/D12-1   <- as written in O12  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.2000978154
[13] A="Benue" | B="North Central"
    C  entered values: C=1489749  fmt #,##0
    D,I:L  entered values: D=0.085483012, I=0.062, J=-0.02268868869, K=0.03931131131, L=0.06633572932  fmt 0.0%
    E:H,M  entered values: E=0.0744412708, F=0.08209, G=0.1171698434, H=0.042, M=-0.2239893311  fmt 0%
    N  =$B$2*E13+$B$3*G13+$B$4*I13   <- as written in N13  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.078010477
    O  =N13/D13-1   <- as written in O13  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.08741543878
[14] A="Borno" | B="North East"
    C  entered values: C=818609  fmt #,##0
    D,I:L  entered values: D=0.068387563, I=0.114, J=-0.01881951382, K=0.09518048618, L=0.08388921967  fmt 0.0%
    E:H,M  entered values: E=0.1157566837, F=0.09231, G=0.1410420408, H=0.14, M=0.226673623  fmt 0%
    N  =$B$2*E14+$B$3*G14+$B$4*I14   <- as written in N14  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1201110816
    O  =N14/D14-1   <- as written in O14  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.7563293146
[15] A="Cross River" | B="South South"
    C  entered values: C=312107  fmt #,##0
    D,I:L  entered values: D=0.056076099, I=0.082, J=-0.0049187, K=0.0770813, L=0.0713449596  fmt 0.0%
    E:H,M  entered values: E=0.06594472229, F=0.09041, G=0.08004294223, H=0.067, M=0.2722882096  fmt 0%
    N  =$B$2*E15+$B$3*G15+$B$4*I15   <- as written in N15  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.07518647736
    O  =N15/D15-1   <- as written in O15  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.3407936484
[16] A="Delta" | B="South South"
    C  entered values: C=589698  fmt #,##0
    D,I:L  entered values: D=0.07191419, I=0.082, J=-0.0029187, K=0.0790813, L=0.073374196  fmt 0.0%
    E:H,M  entered values: E=0.06594472229, F=0.06488, G=0.08004294223, H=0.089, M=0.02030205722  fmt 0%
    N  =$B$2*E16+$B$3*G16+$B$4*I16   <- as written in N16  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.07518647736
    O  =N16/D16-1   <- as written in O16  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.04550266593
[17] A="Ebonyi" | B="South East"
    C  entered values: C=511114  fmt #,##0
    D,I:L  entered values: D=0.088568103, I=0.054, J=-0.006922410922, K=0.04707758908, L=0.07342627683  fmt 0.0%
    E:H,M  entered values: E=0.0588183608, F=0.09584, G=0.08965277065, H=0.024, M=-0.170962521  fmt 0%
    N  =$B$2*E17+$B$3*G17+$B$4*I17   <- as written in N17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.06305789845
    O  =N17/D17-1   <- as written in O17  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.288029253
[18] A="Edo" | B="South South"
    C  entered values: C=498065  fmt #,##0
    D,I:L  entered values: D=0.063369596, I=0.082, J=-0.009935366667, K=0.07206463333, L=0.06849369173  fmt 0.0%
    E:H,M  entered values: E=0.06594472229, F=0.0716, G=0.08004294223, H=0.081, M=0.08086047658  fmt 0%
    N  =$B$2*E18+$B$3*G18+$B$4*I18   <- as written in N18  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.07518647736
    O  =N18/D18-1   <- as written in O18  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1864755673
[19] A="Ekiti" | B="South West"
    C  entered values: C=222812  fmt #,##0
    D,I:L  entered values: D=0.070656955, I=0.048, J=0.03203770437, K=0.08003770437, L=0.08068986375  fmt 0.0%
    E:H,M  entered values: E=0.05731146492, F=0.10206, G=0.06723269157, H=0.082, M=0.141994638  fmt 0%
    N  =$B$2*E19+$B$3*G19+$B$4*I19   <- as written in N19  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.05557112428
    O  =N19/D19-1   <- as written in O19  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.2135080788
[20] A="Enugu" | B="South East"
    C  entered values: C=620925  fmt #,##0
    D,I:L  entered values: D=0.044891216, I=0.054, J=-0.007629077589, K=0.04637092241, L=0.05208285536  fmt 0.0%
    E:H,M  entered values: E=0.0588183608, F=0.07789, G=0.08965277065, H=0.064, M=0.1602014827  fmt 0%
    N  =$B$2*E20+$B$3*G20+$B$4*I20   <- as written in N20  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.06305789845
    O  =N20/D20-1   <- as written in O20  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4046823425
[21] A="FCT (Abuja)" | B="North Central"
    C  entered values: C=910257  fmt #,##0
    D,I:L  entered values: D=0.064340544, I=0.062, J=-0.02135535536, K=0.04064464464, L=0.06190807546  fmt 0.0%
    E:H,M  entered values: E=0.0744412708, F=0.09957, G=0.1171698434, H=0.041, M=-0.03780615442  fmt 0%
    N  =$B$2*E21+$B$3*G21+$B$4*I21   <- as written in N21  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.078010477
    O  =N21/D21-1   <- as written in O21  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.2124621918
[22] A="Gombe" | B="North East"
    C  entered values: C=641906  fmt #,##0
    D,I:L  entered values: D=0.12251321, I=0.114, J=0.03451381951, K=0.1485138195, L=0.1444788118  fmt 0.0%
    E:H,M  entered values: E=0.1157566837, F=0.18034, G=0.1410420408, H=0.117, M=0.1792917009  fmt 0%
    N  =$B$2*E22+$B$3*G22+$B$4*I22   <- as written in N22  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1201110816
    O  =N22/D22-1   <- as written in O22  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.01960709666
[23] A="Imo" | B="South East"
    C  entered values: C=1516471  fmt #,##0
    D,I:L  entered values: D=0.051662426, I=0.054, J=0.01407758908, K=0.06807758908, L=0.06866400603  fmt 0.0%
    E:H,M  entered values: E=0.0588183608, F=0.10384, G=0.08965277065, H=0.057, M=0.3290898502  fmt 0%
    N  =$B$2*E23+$B$3*G23+$B$4*I23   <- as written in N23  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.06305789845
    O  =N23/D23-1   <- as written in O23  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.2205756356
[24] A="Jigawa" | B="North West"
    C  entered values: C=1129716  fmt #,##0
    D,I:L  entered values: D=0.14642539, I=0.158, J=0.02478354978, K=0.1827835498, L=0.1743275759  fmt 0.0%
    E:H,M  entered values: E=0.132874395, F=0.21322, G=0.1821200861, H=0.174, M=0.1905556537  fmt 0%
    N  =$B$2*E24+$B$3*G24+$B$4*I24   <- as written in N24  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1527737752
    O  =N24/D24-1   <- as written in O24  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.04335576786
[25] A="Kaduna" | B="North West"
    C  entered values: C=1918508  fmt #,##0
    D,I:L  entered values: D=0.095868046, I=0.158, J=-0.03621645022, K=0.1217835498, L=0.1258506383  fmt 0.0%
    E:H,M  entered values: E=0.132874395, F=0.19395, G=0.1821200861, H=0.127, M=0.3127485493  fmt 0%
    N  =$B$2*E25+$B$3*G25+$B$4*I25   <- as written in N25  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1527737752
    O  =N25/D25-1   <- as written in O25  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.5935839061
[26] A="Kano" | B="North West"
    C  entered values: C=3353056  fmt #,##0
    D,I:L  entered values: D=0.139800648, I=0.158, J=0.00345021645, K=0.1614502165, L=0.1536683458  fmt 0.0%
    E:H,M  entered values: E=0.132874395, F=0.16584, G=0.1821200861, H=0.148, M=0.09919623391  fmt 0%
    N  =$B$2*E26+$B$3*G26+$B$4*I26   <- as written in N26  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1527737752
    O  =N26/D26-1   <- as written in O26  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.09279733251
[27] A="Katsina" | B="North West"
    C  entered values: C=2066622  fmt #,##0
    D,I:L  entered values: D=0.117307508, I=0.158, J=-0.00754978355, K=0.1504502165, L=0.1412970898  fmt 0.0%
    E:H,M  entered values: E=0.132874395, F=0.17097, G=0.1821200861, H=0.159, M=0.2045016742  fmt 0%
    N  =$B$2*E27+$B$3*G27+$B$4*I27   <- as written in N27  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1527737752
    O  =N27/D27-1   <- as written in O27  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.3023358677
[28] A="Kebbi" | B="North West"
    C  entered values: C=979022  fmt #,##0
    D,I:L  entered values: D=0.1281887, I=0.158, J=0.03345021645, K=0.1914502165, L=0.1783635666  fmt 0.0%
    E:H,M  entered values: E=0.132874395, F=0.25254, G=0.1821200861, H=0.179, M=0.3914141151  fmt 0%
    N  =$B$2*E28+$B$3*G28+$B$4*I28   <- as written in N28  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1527737752
    O  =N28/D28-1   <- as written in O28  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1917881624
[29] A="Kogi" | B="North Central"
    C  entered values: C=411937  fmt #,##0
    D,I:L  entered values: D=0.054692493, I=0.062, J=0.01297797798, K=0.07497797798, L=0.08190618839  fmt 0.0%
    E:H,M  entered values: E=0.0744412708, F=0.15019, G=0.1171698434, H=0.067, M=0.4975764296  fmt 0%
    N  =$B$2*E29+$B$3*G29+$B$4*I29   <- as written in N29  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.078010477
    O  =N29/D29-1   <- as written in O29  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4263470674
[30] A="Kwara" | B="North Central"
    C  entered values: C=450375  fmt #,##0
    D,I:L  entered values: D=0.048396453, I=0.062, J=-0.03002202202, K=0.03197797798, L=0.04992377239  fmt 0.0%
    E:H,M  entered values: E=0.0744412708, F=0.08887, G=0.1171698434, H=0.042, M=0.03155849854  fmt 0%
    N  =$B$2*E30+$B$3*G30+$B$4*I30   <- as written in N30  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.078010477
    O  =N30/D30-1   <- as written in O30  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.6119048435
[31] A="Lagos" | B="South West"
    C  entered values: C=658856  fmt #,##0
    D,I:L  entered values: D=0.056410043, I=0.048, J=-0.01429562896, K=0.03370437104, L=0.04962776562  fmt 0.0%
    E:H,M  entered values: E=0.05731146492, F=0.06791, G=0.06723269157, H=0.015, M=-0.1202317358  fmt 0%
    N  =$B$2*E31+$B$3*G31+$B$4*I31   <- as written in N31  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.05557112428
    O  =N31/D31-1   <- as written in O31  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.01487179713
[32] A="Nasarawa" | B="North Central"
    C  entered values: C=959124  fmt #,##0
    D,I:L  entered values: D=0.074437746, I=0.062, J=0.01831131131, K=0.08031131131, L=0.09006562292  fmt 0.0%
    E:H,M  entered values: E=0.0744412708, F=0.14083, G=0.1171698434, H=0.065, M=0.2099455957  fmt 0%
    N  =$B$2*E32+$B$3*G32+$B$4*I32   <- as written in N32  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.078010477
    O  =N32/D32-1   <- as written in O32  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.04799622758
[33] A="Niger" | B="North Central"
    C  entered values: C=2072105  fmt #,##0
    D,I:L  entered values: D=0.087941889, I=0.062, J=0.01897797798, K=0.08097797798, L=0.09487394679  fmt 0.0%
    E:H,M  entered values: E=0.0744412708, F=0.13653, G=0.1171698434, H=0.061, M=0.07882543655  fmt 0%
    N  =$B$2*E33+$B$3*G33+$B$4*I33   <- as written in N33  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.078010477
    O  =N33/D33-1   <- as written in O33  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.1129315292
[34] A="Ogun" | B="South West"
    C  entered values: C=1695390  fmt #,##0
    D,I:L  entered values: D=0.06218455, I=0.048, J=0.004704371038, K=0.05270437104, L=0.05702356842  fmt 0.0%
    E:H,M  entered values: E=0.05731146492, F=0.05534, G=0.06723269157, H=0.085, M=-0.08299459568  fmt 0%
    N  =$B$2*E34+$B$3*G34+$B$4*I34   <- as written in N34  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.05557112428
    O  =N34/D34-1   <- as written in O34  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.1063515892
[35] A="Ondo" | B="South West"
    C  entered values: C=482571  fmt #,##0
    D,I:L  entered values: D=0.066857949, I=0.048, J=0.0143710377, K=0.0623710377, L=0.06837959468  fmt 0.0%
    E:H,M  entered values: E=0.05731146492, F=0.08344, G=0.06723269157, H=0.064, M=0.02275938321  fmt 0%
    N  =$B$2*E35+$B$3*G35+$B$4*I35   <- as written in N35  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.05557112428
    O  =N35/D35-1   <- as written in O35  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.1688179922
[36] A="Osun" | B="South West"
    C  entered values: C=556216  fmt #,##0
    D,I:L  entered values: D=0.046340817, I=0.048, J=0.009371037704, K=0.0573710377, L=0.05604074188  fmt 0.0%
    E:H,M  entered values: E=0.05731146492, F=0.07278, G=0.06723269157, H=0.024, M=0.2093170883  fmt 0%
    N  =$B$2*E36+$B$3*G36+$B$4*I36   <- as written in N36  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.05557112428
    O  =N36/D36-1   <- as written in O36  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1991830935
[37] A="Oyo" | B="South West"
    C  entered values: C=779243  fmt #,##0
    D,I:L  entered values: D=0.045574158, I=0.048, J=-0.01029562896, K=0.03770437104, L=0.04702741162  fmt 0.0%
    E:H,M  entered values: E=0.05731146492, F=0.06858, G=0.06723269157, H=0.057, M=0.0318876679  fmt 0%
    N  =$B$2*E37+$B$3*G37+$B$4*I37   <- as written in N37  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.05557112428
    O  =N37/D37-1   <- as written in O37  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.2193560281
[38] A="Plateau" | B="North Central"
    C  entered values: C=1906719  fmt #,##0
    D,I:L  entered values: D=0.066384868, I=0.062, J=0.01331131131, K=0.07531131131, L=0.08059647172  fmt 0.0%
    E:H,M  entered values: E=0.0744412708, F=0.11959, G=0.1171698434, H=0.105, M=0.2140789634  fmt 0%
    N  =$B$2*E38+$B$3*G38+$B$4*I38   <- as written in N38  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.078010477
    O  =N38/D38-1   <- as written in O38  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1751243822
[39] A="Rivers" | B="South South"
    C  entered values: C=474674  fmt #,##0
    D,I:L  entered values: D=0.072072748, I=0.082, J=0.007747966667, K=0.08974796667, L=0.08157028587  fmt 0.0%
    E:H,M  entered values: E=0.06594472229, F=0.08421, G=0.08004294223, H=0.1, M=0.131777102  fmt 0%
    N  =$B$2*E39+$B$3*G39+$B$4*I39   <- as written in N39  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.07518647736
    O  =N39/D39-1   <- as written in O39  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.04320258974
[40] A="Sokoto" | B="North West"
    C  entered values: C=1457144  fmt #,##0
    D,I:L  entered values: D=0.158421519, I=0.158, J=0.00445021645, K=0.1624502165, L=0.1618006942  fmt 0.0%
    E:H,M  entered values: E=0.132874395, F=0.16726, G=0.1821200861, H=0.202, M=0.02133027888  fmt 0%
    N  =$B$2*E40+$B$3*G40+$B$4*I40   <- as written in N40  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1527737752
    O  =N40/D40-1   <- as written in O40  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.03565010498
[41] A="Taraba" | B="North East"
    C  entered values: C=1451497  fmt #,##0
    D,I:L  entered values: D=0.11497779, I=0.114, J=-0.01581951382, K=0.09818048618, L=0.1154353105  fmt 0.0%
    E:H,M  entered values: E=0.1157566837, F=0.15086, G=0.1410420408, H=0.083, M=0.003979207395  fmt 0%
    N  =$B$2*E41+$B$3*G41+$B$4*I41   <- as written in N41  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1201110816
    O  =N41/D41-1   <- as written in O41  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.04464594118
[42] A="Yobe" | B="North East"
    C  entered values: C=836032  fmt #,##0
    D,I:L  entered values: D=0.099652549, I=0.114, J=-0.01948618049, K=0.09451381951, L=0.1042505474  fmt 0.0%
    E:H,M  entered values: E=0.1157566837, F=0.13292, G=0.1410420408, H=0.052, M=0.04614029899  fmt 0%
    N  =$B$2*E42+$B$3*G42+$B$4*I42   <- as written in N42  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1201110816
    O  =N42/D42-1   <- as written in O42  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.2052986387
[43] A="Zamfara" | B="North West"
    C  entered values: C=786948  fmt #,##0
    D,I:L  entered values: D=0.173533394, I=0.158, J=-0.00954978355, K=0.1484502165, L=0.1582314442  fmt 0.0%
    E:H,M  entered values: E=0.132874395, F=0.14719, G=0.1821200861, H=0.136, M=-0.08817870421  fmt 0%
    N  =$B$2*E43+$B$3*G43+$B$4*I43   <- as written in N43  (pattern 1 of 2 in this row)  fmt 0.0%
        values: N=0.1527737752
    O  =N43/D43-1   <- as written in O43  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.1196289562
[45] A="Group of States"
[46] A="PMI States" [note]
    D,L  entered values: D=0.1051272786, L=0.1105370427  fmt 0.0%
    F,H,M  entered values: F=0.1353473368, H=0.1109768271, M=0.05145918525  fmt 0%
    E,G,I:K  EMPTY (no value, no formula)
[47] A="Global Fund States" [note]
    D,L  entered values: D=0.1058513689, L=0.1178227423  fmt 0.0%
    F,H,M  entered values: F=0.1462116915, H=0.1094035694, M=0.1130960657  fmt 0%
    E,G,I:K  EMPTY (no value, no formula)
[48] A="All States"
    D,L  entered values: D=0.09516917915, L=0.1040693507  fmt 0.0%
    E:H,M  entered values: E=0.09516917915, F=0.130147708, G=0.130147708, H=0.1002951664, M=0.09794084839  fmt 0%
    I:K  EMPTY (no value, no formula)
```
