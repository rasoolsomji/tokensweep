# Subnational

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Link" | B:H="https://map.ox.ac.uk/explorer/#/explorer" | K="https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD000363.pub2/full" | P="https://docs.google.com/spreadsheets/d/1rszxDuWK3lu7cQBhXB3BOKnvYLrwd--iTVAqKznQ1mQ/edit#gid=1862644804"
[2] A="Source" | B:H="Malaria Atlas Project, 2015 estimates" | K="Lengeler 2004" | P="GiveWell cost-effectiveness analysis, 2018, Version 7"
[3] A="Notes" | B:H="Data sent in Jen Rozier email to James Snowden, July 9th 2018" | I="Feed" | J="Calc" | K=""ITNs reduced the incidence of uncomplicated malarial episodes in areas of stable malaria by 50% compared to no nets, and 39% compared to untreated nets"; we have applied a replicability adjustment of 95% to this figure, and an adjustment for insecticide resistance of 65%" | L:O="Calc" | P="In many AMF distributions, the number of nets distributed to each household is based on the number of people in the household and the allocation does not take into account whether there are any non-worn-out nets already in the household. Our model assumes that some portion of people receive a new net when they had a non-worn-out net available. The value here is a guess and is based on the average …" | Q:T="Calc"
[4] A="Raw MAP data" | I="GiveWell analysis"
[5] I="At current net coverage" | K="If net coverage was 0" | P="If net coverage was X%"
[6] A="ISO" | B="Country" | C="Name" | D="Admin_Level" | E="Population" | F="Country and name" | G="Incidence_Rate" | H="ITN_Coverage" | I="Incidence" | J="Number of cases" | K="Net ITT reduction in incidence" | L="Reduction in incidence because of nets coverage" | M="How much higher would incidence be if there were no nets?" | N="Incidence" | O="Number of cases" | P="Net coverage in absence of distribution" | Q="Reduction in incidence because of nets coverage" | R="How much higher would incidence be if there were no nets?" | S="Incidence" | T="Number of cases"
[7] A="COD" | B="Democratic Republic of the Congo" | C="Kinshasa"
    D:E,G:H  entered values: D=1, E=7354208, G=0.191276, H=0.454475
    F  =B7&C7   <- as written in F7  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoKinshasa
    I  =G7   <- as written in I7  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.191276
    J  =I7*E7   <- as written in J7  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=1406683.489
    K  =50%*95%*65%   <- as written in K7  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K7*H7   <- as written in L7  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1403191563
    M,R  =1/(1-L7)-1   <- as written in M7  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.1632223834, R=0.08526864146
    N,S  =(1+M7)*$G7   <- as written in N7  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2224965246, S=0.2075858447
    O,T  =N7*$E7   <- as written in O7  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1636285.721, T=1526629.48
    P  entered values: P=0.2  fmt 0%
    Q  =(H7-P7)*K7   <- as written in Q7  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.07856915625
[8] A="COD" | B="Democratic Republic of the Congo" | C="Nord-Kivu"
    D:E,G:H  entered values: D=1, E=5285756, G=0.102385, H=0.535484
    F  =B8&C8   <- as written in F8  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoNord-Kiv…
    I  =G8   <- as written in I8  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.102385
    J  =I8*E8   <- as written in J8  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=541182.1281
    K  =50%*95%*65%   <- as written in K8  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K8*H8   <- as written in L8  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.165330685
    M,R  =1/(1-L8)-1   <- as written in M8  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.1980792657, R=0.1155493677
    N,S  =(1+M8)*$G8   <- as written in N8  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1226653456, S=0.114215522
    O,T  =N8*$E8   <- as written in O8  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=648379.0866, T=603715.3807
    P  entered values: P=0.2  fmt 0%
    Q  =(H8-P8)*K8   <- as written in Q8  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.103580685
[9] A="COD" | B="Democratic Republic of the Congo" | C="Sud-Kivu"
    D:E,G:H  entered values: D=1, E=3700408, G=0.12612, H=0.563197
    F  =B9&C9   <- as written in F9  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoSud-Kivu
    I  =G9   <- as written in I9  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.12612
    J  =I9*E9   <- as written in J9  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=466695.457
    K  =50%*95%*65%   <- as written in K9  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K9*H9   <- as written in L9  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1738870738
    M,R  =1/(1-L9)-1   <- as written in M9  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2104882616, R=0.1262999844
    N,S  =(1+M9)*$G9   <- as written in N9  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1526667796, S=0.142048954
    O,T  =N9*$E9   <- as written in O9  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=564929.3724, T=525639.0859
    P  entered values: P=0.2  fmt 0%
    Q  =(H9-P9)*K9   <- as written in Q9  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1121370738
[10] A="COD" | B="Democratic Republic of the Congo" | C="Kasai Oriental"
    D:E,G:H  entered values: D=1, E=2874921, G=0.21682, H=0.581317
    F  =B10&C10   <- as written in F10  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoKasai Or…
    I  =G10   <- as written in I10  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.21682
    J  =I10*E10   <- as written in J10  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=623340.3712
    K  =50%*95%*65%   <- as written in K10  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K10*H10   <- as written in L10  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1794816238
    M,R  =1/(1-L10)-1   <- as written in M10  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2187417478, R=0.1334419627
    N,S  =(1+M10)*$G10   <- as written in N10  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2642475858, S=0.2457528864
    O,T  =N10*$E10   <- as written in O10  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=759690.9335, T=706520.1338
    P  entered values: P=0.2  fmt 0%
    Q  =(H10-P10)*K10   <- as written in Q10  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1177316238
[11] A="COD" | B="Democratic Republic of the Congo" | C="Kasai Central"
    D:E,G:H  entered values: D=1, E=3003850, G=0.396304, H=0.650425
    F  =B11&C11   <- as written in F11  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoKasai Ce…
    I  =G11   <- as written in I11  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.396304
    J  =I11*E11   <- as written in J11  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=1190437.77
    K  =50%*95%*65%   <- as written in K11  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K11*H11   <- as written in L11  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2008187188
    M,R  =1/(1-L11)-1   <- as written in M11  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2512805586, R=0.1615328909
    N,S  =(1+M11)*$G11   <- as written in N11  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4958874905, S=0.4603201308
    O,T  =N11*$E11   <- as written in O11  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1489571.638, T=1382732.625
    P  entered values: P=0.2  fmt 0%
    Q  =(H11-P11)*K11   <- as written in Q11  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1390687188
[12] A="COD" | B="Democratic Republic of the Congo" | C="Haut-Uele"
    D:E,G:H  entered values: D=1, E=6076112, G=0.393648, H=0.657652
    F  =B12&C12   <- as written in F12  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoHaut-Uel…
    I  =G12   <- as written in I12  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.393648
    J  =I12*E12   <- as written in J12  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=2391849.337
    K  =50%*95%*65%   <- as written in K12  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K12*H12   <- as written in L12  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.203050055
    M,R  =1/(1-L12)-1   <- as written in M12  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2547839501, R=0.1645511402
    N,S  =(1+M12)*$G12   <- as written in N12  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4939431924, S=0.4584232272
    O,T  =N12*$E12   <- as written in O12  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=3001254.159, T=2785430.872
    P  entered values: P=0.2  fmt 0%
    Q  =(H12-P12)*K12   <- as written in Q12  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.141300055
[13] A="COD" | B="Democratic Republic of the Congo" | C="Kasai"
    D:E,G:H  entered values: D=1, E=2704279, G=0.280027, H=0.659106
    F  =B13&C13   <- as written in F13  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoKasai
    I  =G13   <- as written in I13  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.280027
    J  =I13*E13   <- as written in J13  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=757271.1355
    K  =50%*95%*65%   <- as written in K13  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K13*H13   <- as written in L13  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2034989775
    M,R  =1/(1-L13)-1   <- as written in M13  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2554911692, R=0.165160278
    N,S  =(1+M13)*$G13   <- as written in N13  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3515714256, S=0.3262763372
    O,T  =N13*$E13   <- as written in O13  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=950747.2233, T=882342.2468
    P  entered values: P=0.2  fmt 0%
    Q  =(H13-P13)*K13   <- as written in Q13  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1417489775
[14] A="COD" | B="Democratic Republic of the Congo" | C="Ituri"
    D:E,G:H  entered values: D=1, E=3941694, G=0.338296, H=0.666536
    F  =B14&C14   <- as written in F14  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoIturi
    I  =G14   <- as written in I14  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.338296
    J  =I14*E14   <- as written in J14  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=1333459.313
    K  =50%*95%*65%   <- as written in K14  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K14*H14   <- as written in L14  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.20579299
    M,R  =1/(1-L14)-1   <- as written in M14  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2591175694, R=0.1682829725
    N,S  =(1+M14)*$G14   <- as written in N14  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4259544372, S=0.3952254565
    O,T  =N14*$E14   <- as written in O14  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1678982.05, T=1557857.81
    P  entered values: P=0.2  fmt 0%
    Q  =(H14-P14)*K14   <- as written in Q14  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.14404299
[15] A="COD" | B="Democratic Republic of the Congo" | C="Sankuru"
    D:E,G:H  entered values: D=1, E=2149458, G=0.224857, H=0.66856
    F  =B15&C15   <- as written in F15  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoSankuru
    I  =G15   <- as written in I15  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.224857
    J  =I15*E15   <- as written in J15  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=483320.6775
    K  =50%*95%*65%   <- as written in K15  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K15*H15   <- as written in L15  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2064179
    M,R  =1/(1-L15)-1   <- as written in M15  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2601090675, R=0.169136526
    N,S  =(1+M15)*$G15   <- as written in N15  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2833443446, S=0.2628885318
    O,T  =N15*$E15   <- as written in O15  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=609036.7682, T=565067.8579
    P  entered values: P=0.2  fmt 0%
    Q  =(H15-P15)*K15   <- as written in Q15  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1446679
[16] A="COD" | B="Democratic Republic of the Congo" | C="Bas-Uele"
    D:E,G:H  entered values: D=1, E=959479.7, G=0.372399, H=0.672043
    F  =B16&C16   <- as written in F16  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoBas-Uele
    I  =G16   <- as written in I16  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.372399
    J  =I16*E16   <- as written in J16  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=357309.2808
    K  =50%*95%*65%   <- as written in K16  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K16*H16   <- as written in L16  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2074932763
    M,R  =1/(1-L16)-1   <- as written in M16  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2618189474, R=0.1706082869
    N,S  =(1+M16)*$G16   <- as written in N16  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4699001142, S=0.4359333554
    O,T  =N16*$E16   <- as written in O16  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=450859.6206, T=418269.2051
    P  entered values: P=0.2  fmt 0%
    Q  =(H16-P16)*K16   <- as written in Q16  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1457432763
[17] A="COD" | B="Democratic Republic of the Congo" | C="Lualaba"
    D:E,G:H  entered values: D=1, E=1887684, G=0.360298, H=0.706178
    F  =B17&C17   <- as written in F17  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoLualaba
    I  =G17   <- as written in I17  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.360298
    J  =I17*E17   <- as written in J17  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=680128.7698
    K  =50%*95%*65%   <- as written in K17  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K17*H17   <- as written in L17  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2180324575
    M,R  =1/(1-L17)-1   <- as written in M17  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2788254571, R=0.1852307788
    N,S  =(1+M17)*$G17   <- as written in N17  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4607582546, S=0.4270362791
    O,T  =N17*$E17   <- as written in O17  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=869765.985, T=806109.5516
    P  entered values: P=0.2  fmt 0%
    Q  =(H17-P17)*K17   <- as written in Q17  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1562824575
[18] A="COD" | B="Democratic Republic of the Congo" | C="Maniema"
    D:E,G:H  entered values: D=1, E=1882729, G=0.361091, H=0.70771
    F  =B18&C18   <- as written in F18  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoManiema
    I  =G18   <- as written in I18  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.361091
    J  =I18*E18   <- as written in J18  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=679836.4973
    K  =50%*95%*65%   <- as written in K18  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K18*H18   <- as written in L18  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2185054625
    M,R  =1/(1-L18)-1   <- as written in M18  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2795994751, R=0.1858956157
    N,S  =(1+M18)*$G18   <- as written in N18  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4620518541, S=0.4282162338
    O,T  =N18*$E18   <- as written in O18  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=869918.4252, T=806215.1216
    P  entered values: P=0.2  fmt 0%
    Q  =(H18-P18)*K18   <- as written in Q18  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1567554625
[19] A="COD" | B="Democratic Republic of the Congo" | C="Tshopo"
    D:E,G:H  entered values: D=1, E=2661897, G=0.313171, H=0.718137
    F  =B19&C19   <- as written in F19  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoTshopo
    I  =G19   <- as written in I19  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.313171
    J  =I19*E19   <- as written in J19  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=833628.9454
    K  =50%*95%*65%   <- as written in K19  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K19*H19   <- as written in L19  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2217247988
    M,R  =1/(1-L19)-1   <- as written in M19  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2848925398, R=0.1904404755
    N,S  =(1+M19)*$G19   <- as written in N19  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4023910816, S=0.3728114341
    O,T  =N19*$E19   <- as written in O19  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1071123.613, T=992385.6381
    P  entered values: P=0.2  fmt 0%
    Q  =(H19-P19)*K19   <- as written in Q19  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1599747988
[20] A="COD" | B="Democratic Republic of the Congo" | C="Tshuapa"
    D:E,G:H  entered values: D=1, E=1019058, G=0.257158, H=0.721075
    F  =B20&C20   <- as written in F20  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoTshuapa
    I  =G20   <- as written in I20  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.257158
    J  =I20*E20   <- as written in J20  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=262058.9172
    K  =50%*95%*65%   <- as written in K20  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K20*H20   <- as written in L20  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2226319063
    M,R  =1/(1-L20)-1   <- as written in M20  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2863918754, R=0.1917273712
    N,S  =(1+M20)*$G20   <- as written in N20  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3308059619, S=0.3064622273
    O,T  =N20*$E20   <- as written in O20  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=337110.4619, T=312302.7845
    P  entered values: P=0.2  fmt 0%
    Q  =(H20-P20)*K20   <- as written in Q20  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1608819063
[21] A="COD" | B="Democratic Republic of the Congo" | C="Lomami"
    D:E,G:H  entered values: D=1, E=2415918, G=0.397998, H=0.739961
    F  =B21&C21   <- as written in F21  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoLomami
    I  =G21   <- as written in I21  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.397998
    J  =I21*E21   <- as written in J21  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=961530.5322
    K  =50%*95%*65%   <- as written in K21  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K21*H21   <- as written in L21  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2284629588
    M,R  =1/(1-L21)-1   <- as written in M21  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.296114051, R=0.2000666643
    N,S  =(1+M21)*$G21   <- as written in N21  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.5158508001, S=0.4776241323
    O,T  =N21*$E21   <- as written in O21  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1246253.233, T=1153900.738
    P  entered values: P=0.2  fmt 0%
    Q  =(H21-P21)*K21   <- as written in Q21  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1667129588
[22] A="COD" | B="Democratic Republic of the Congo" | C="Tanganyka"
    D:E,G:H  entered values: D=1, E=1967070, G=0.409356, H=0.762979
    F  =B22&C22   <- as written in F22  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoTanganyk…
    I  =G22   <- as written in I22  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.409356
    J  =I22*E22   <- as written in J22  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=805231.9069
    K  =50%*95%*65%   <- as written in K22  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K22*H22   <- as written in L22  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2355697663
    M,R  =1/(1-L22)-1   <- as written in M22  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3081638531, R=0.2103896452
    N,S  =(1+M22)*$G22   <- as written in N22  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.5355047222, S=0.4954802636
    O,T  =N22*$E22   <- as written in O22  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1053375.274, T=974644.3621
    P  entered values: P=0.2  fmt 0%
    Q  =(H22-P22)*K22   <- as written in Q22  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1738197663
[23] A="COD" | B="Democratic Republic of the Congo" | C="Haut-Katanga"
    D:E,G:H  entered values: D=1, E=2220501, G=0.308706, H=0.79661
    F  =B23&C23   <- as written in F23  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoHaut-Kat…
    I  =G23   <- as written in I23  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.308706
    J  =I23*E23   <- as written in J23  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=685481.9817
    K  =50%*95%*65%   <- as written in K23  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K23*H23   <- as written in L23  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2459533375
    M,R  =1/(1-L23)-1   <- as written in M23  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3261778743, R=0.2257956498
    N,S  =(1+M23)*$G23   <- as written in N23  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4093990669, S=0.3784104719
    O,T  =N23*$E23   <- as written in O23  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=909071.0374, T=840260.8312
    P  entered values: P=0.2  fmt 0%
    Q  =(H23-P23)*K23   <- as written in Q23  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1842033375
[24] A="COD" | B="Democratic Republic of the Congo" | C="Sud-Ubangi"
    D:E,G:H  entered values: D=1, E=2056235, G=0.246998, H=0.810437
    F  =B24&C24   <- as written in F24  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoSud-Uban…
    I  =G24   <- as written in I24  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.246998
    J  =I24*E24   <- as written in J24  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=507885.9325
    K  =50%*95%*65%   <- as written in K24  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K24*H24   <- as written in L24  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2502224238
    M,R  =1/(1-L24)-1   <- as written in M24  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3337288706, R=0.2322440164
    N,S  =(1+M24)*$G24   <- as written in N24  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3294283636, S=0.3043618076
    O,T  =N24*$E24   <- as written in O24  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=677382.1312, T=625839.4014
    P  entered values: P=0.2  fmt 0%
    Q  =(H24-P24)*K24   <- as written in Q24  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1884724238
[25] A="COD" | B="Democratic Republic of the Congo" | C="Mai-Ndombe"
    D:E,G:H  entered values: D=1, E=1547942, G=0.286543, H=0.821412
    F  =B25&C25   <- as written in F25  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoMai-Ndom…
    I  =G25   <- as written in I25  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.286543
    J  =I25*E25   <- as written in J25  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=443551.9445
    K  =50%*95%*65%   <- as written in K25  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K25*H25   <- as written in L25  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.253610955
    M,R  =1/(1-L25)-1   <- as written in M25  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3397838657, R=0.237410822
    N,S  =(1+M25)*$G25   <- as written in N25  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3839056882, S=0.3545714092
    O,T  =N25*$E25   <- as written in O25  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=594263.7388, T=548855.9763
    P  entered values: P=0.2  fmt 0%
    Q  =(H25-P25)*K25   <- as written in Q25  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.191860955
[26] A="COD" | B="Democratic Republic of the Congo" | C="Equateur"
    D:E,G:H  entered values: D=1, E=1448084, G=0.242474, H=0.825231
    F  =B26&C26   <- as written in F26  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoEquateur
    I  =G26   <- as written in I26  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.242474
    J  =I26*E26   <- as written in J26  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=351122.7198
    K  =50%*95%*65%   <- as written in K26  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K26*H26   <- as written in L26  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2547900713
    M,R  =1/(1-L26)-1   <- as written in M26  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3419037528, R=0.2392189059
    N,S  =(1+M26)*$G26   <- as written in N26  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3253767706, S=0.300478365
    O,T  =N26*$E26   <- as written in O26  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=471172.8954, T=435117.9127
    P  entered values: P=0.2  fmt 0%
    Q  =(H26-P26)*K26   <- as written in Q26  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1930400713
[27] A="COD" | B="Democratic Republic of the Congo" | C="Mongala"
    D:E,G:H  entered values: D=1, E=1494273, G=0.153225, H=0.861115
    F  =B27&C27   <- as written in F27  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoMongala
    I  =G27   <- as written in I27  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.153225
    J  =I27*E27   <- as written in J27  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=228959.9804
    K  =50%*95%*65%   <- as written in K27  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K27*H27   <- as written in L27  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2658692563
    M,R  =1/(1-L27)-1   <- as written in M27  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3621551863, R=0.2564696506
    N,S  =(1+M27)*$G27   <- as written in N27  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2087162284, S=0.1925225622
    O,T  =N27*$E27   <- as written in O27  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=311879.0248, T=287681.2666
    P  entered values: P=0.2  fmt 0%
    Q  =(H27-P27)*K27   <- as written in Q27  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2041192563
[28] A="COD" | B="Democratic Republic of the Congo" | C="Kwilu"
    D:E,G:H  entered values: D=1, E=4433355, G=0.14011, H=0.861453
    F  =B28&C28   <- as written in F28  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoKwilu
    I  =G28   <- as written in I28  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.14011
    J  =I28*E28   <- as written in J28  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=621157.3691
    K  =50%*95%*65%   <- as written in K28  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K28*H28   <- as written in L28  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2659736138
    M,R  =1/(1-L28)-1   <- as written in M28  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3623488457, R=0.256634423
    N,S  =(1+M28)*$G28   <- as written in N28  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1908786968, S=0.176067049
    O,T  =N28*$E28   <- as written in O28  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=846233.0247, T=780567.7321
    P  entered values: P=0.2  fmt 0%
    Q  =(H28-P28)*K28   <- as written in Q28  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2042236138
[29] A="COD" | B="Democratic Republic of the Congo" | C="Haut-Lomami"
    D:E,G:H  entered values: D=1, E=2861865, G=0.277442, H=0.878975
    F  =B29&C29   <- as written in F29  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoHaut-Lom…
    I  =G29   <- as written in I29  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.277442
    J  =I29*E29   <- as written in J29  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=794001.5493
    K  =50%*95%*65%   <- as written in K29  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K29*H29   <- as written in L29  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2713835313
    M,R  =1/(1-L29)-1   <- as written in M29  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3724641741, R=0.2652358615
    N,S  =(1+M29)*$G29   <- as written in N29  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3807792054, S=0.3510295679
    O,T  =N29*$E29   <- as written in O29  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1089738.681, T=1004599.234
    P  entered values: P=0.2  fmt 0%
    Q  =(H29-P29)*K29   <- as written in Q29  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2096335313
[30] A="COD" | B="Democratic Republic of the Congo" | C="Kongo Central"
    D:E,G:H  entered values: D=1, E=2733675, G=0.259794, H=0.888132
    F  =B30&C30   <- as written in F30  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoKongo Ce…
    I  =G30   <- as written in I30  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.259794
    J  =I30*E30   <- as written in J30  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=710192.363
    K  =50%*95%*65%   <- as written in K30  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K30*H30   <- as written in L30  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.274210755
    M,R  =1/(1-L30)-1   <- as written in M30  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3778104414, R=0.2697779906
    N,S  =(1+M30)*$G30   <- as written in N30  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3579468858, S=0.3298807033
    O,T  =N30*$E30   <- as written in O30  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=978510.4531, T=901786.6315
    P  entered values: P=0.2  fmt 0%
    Q  =(H30-P30)*K30   <- as written in Q30  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.212460755
[31] A="COD" | B="Democratic Republic of the Congo" | C="Nord-Ubangi"
    D:E,G:H  entered values: D=1, E=1071209, G=0.369993, H=0.889811
    F  =B31&C31   <- as written in F31  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoNord-Uba…
    I  =G31   <- as written in I31  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.369993
    J  =I31*E31   <- as written in J31  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=396339.8315
    K  =50%*95%*65%   <- as written in K31  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K31*H31   <- as written in L31  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2747291463
    M,R  =1/(1-L31)-1   <- as written in M31  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3787952388, R=0.270614362
    N,S  =(1+M31)*$G31   <- as written in N31  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.5101445868, S=0.4701184197
    O,T  =N31*$E31   <- as written in O31  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=546471.4727, T=503595.0822
    P  entered values: P=0.2  fmt 0%
    Q  =(H31-P31)*K31   <- as written in Q31  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2129791463
[32] A="COD" | B="Democratic Republic of the Congo" | C="Kwango"
    D:E,G:H  entered values: D=1, E=1626897, G=0.131896, H=0.941753
    F  =B32&C32   <- as written in F32  (pattern 1 of 9 in this row)
        values: F=Democratic Republic of the CongoKwango
    I  =G32   <- as written in I32  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.131896
    J  =I32*E32   <- as written in J32  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=214581.2067
    K  =50%*95%*65%   <- as written in K32  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K32*H32   <- as written in L32  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2907662388
    M,R  =1/(1-L32)-1   <- as written in M32  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4099723598, R=0.2970441795
    N,S  =(1+M32)*$G32   <- as written in N32  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1859697144, S=0.1710749391
    O,T  =N32*$E32   <- as written in O32  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=302553.5704, T=278321.3052
    P  entered values: P=0.2  fmt 0%
    Q  =(H32-P32)*K32   <- as written in Q32  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2290162388
[33] A="GHA" | B="Ghana" | C="Greater Accra"
    D:E,G:H  entered values: D=1, E=4322395, G=0.130904, H=0.333086
    F  =B33&C33   <- as written in F33  (pattern 1 of 9 in this row)
        values: F=GhanaGreater Accra
    I  =G33   <- as written in I33  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.130904
    J  =I33*E33   <- as written in J33  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=565818.7951
    K  =50%*95%*65%   <- as written in K33  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K33*H33   <- as written in L33  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1028403025
    M,R  =1/(1-L33)-1   <- as written in M33  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.1146287587, R=0.04285106575
    N,S  =(1+M33)*$G33   <- as written in N33  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.145909363, S=0.1365133759
    O,T  =N33*$E33   <- as written in O33  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=630677.9012, T=590064.7335
    P  entered values: P=0.2  fmt 0%
    Q  =(H33-P33)*K33   <- as written in Q33  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.0410903025
[34] A="GHA" | B="Ghana" | C="Ashanti"
    D:E,G:H  entered values: D=1, E=5422314, G=0.245651, H=0.490113
    F  =B34&C34   <- as written in F34  (pattern 1 of 9 in this row)
        values: F=GhanaAshanti
    I  =G34   <- as written in I34  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.245651
    J  =I34*E34   <- as written in J34  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=1331996.856
    K  =50%*95%*65%   <- as written in K34  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K34*H34   <- as written in L34  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1513223888
    M,R  =1/(1-L34)-1   <- as written in M34  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.178303736, R=0.09838496509
    N,S  =(1+M34)*$G34   <- as written in N34  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2894514911, S=0.2698193651
    O,T  =N34*$E34   <- as written in O34  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1569496.872, T=1463045.321
    P  entered values: P=0.2  fmt 0%
    Q  =(H34-P34)*K34   <- as written in Q34  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.08957238875
[35] A="GHA" | B="Ghana" | C="Central"
    D:E,G:H  entered values: D=1, E=2254538, G=0.339728, H=0.530331
    F  =B35&C35   <- as written in F35  (pattern 1 of 9 in this row)
        values: F=GhanaCentral
    I  =G35   <- as written in I35  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.339728
    J  =I35*E35   <- as written in J35  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=765929.6857
    K  =50%*95%*65%   <- as written in K35  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K35*H35   <- as written in L35  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1637396963
    M,R  =1/(1-L35)-1   <- as written in M35  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.1957999148, R=0.1135729688
    N,S  =(1+M35)*$G35   <- as written in N35  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4062467135, S=0.3783119176
    O,T  =N35*$E35   <- as written in O35  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=915898.6529, T=852918.594
    P  entered values: P=0.2  fmt 0%
    Q  =(H35-P35)*K35   <- as written in Q35  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1019896963
[36] A="GHA" | B="Ghana" | C="Western"
    D:E,G:H  entered values: D=1, E=2496002, G=0.340151, H=0.569432
    F  =B36&C36   <- as written in F36  (pattern 1 of 9 in this row)
        values: F=GhanaWestern
    I  =G36   <- as written in I36  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.340151
    J  =I36*E36   <- as written in J36  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=849017.5763
    K  =50%*95%*65%   <- as written in K36  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K36*H36   <- as written in L36  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.17581213
    M,R  =1/(1-L36)-1   <- as written in M36  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2133156, R=0.128747324
    N,S  =(1+M36)*$G36   <- as written in N36  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4127105147, S=0.383944531
    O,T  =N36*$E36   <- as written in O36  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1030126.27, T=958326.3173
    P  entered values: P=0.2  fmt 0%
    Q  =(H36-P36)*K36   <- as written in Q36  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.11406213
[37] A="GHA" | B="Ghana" | C="Northern"
    D:E,G:H  entered values: D=1, E=2668187, G=0.341962, H=0.606768
    F  =B37&C37   <- as written in F37  (pattern 1 of 9 in this row)
        values: F=GhanaNorthern
    I  =G37   <- as written in I37  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.341962
    J  =I37*E37   <- as written in J37  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=912418.5629
    K  =50%*95%*65%   <- as written in K37  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K37*H37   <- as written in L37  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.18733962
    M,R  =1/(1-L37)-1   <- as written in M37  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2305263362, R=0.1436277781
    N,S  =(1+M37)*$G37   <- as written in N37  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.420793247, S=0.3910772422
    O,T  =N37*$E37   <- as written in O37  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1122755.071, T=1043467.214
    P  entered values: P=0.2  fmt 0%
    Q  =(H37-P37)*K37   <- as written in Q37  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.12558962
[38] A="GHA" | B="Ghana" | C="Upper East"
    D:E,G:H  entered values: D=1, E=1129266, G=0.323604, H=0.618234
    F  =B38&C38   <- as written in F38  (pattern 1 of 9 in this row)
        values: F=GhanaUpper East
    I  =G38   <- as written in I38  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.323604
    J  =I38*E38   <- as written in J38  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=365434.9947
    K  =50%*95%*65%   <- as written in K38  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K38*H38   <- as written in L38  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1908797475
    M,R  =1/(1-L38)-1   <- as written in M38  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2359102333, R=0.1482766774
    N,S  =(1+M38)*$G38   <- as written in N38  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3999454951, S=0.3715869259
    O,T  =N38*$E38   <- as written in O38  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=451644.8495, T=419620.4815
    P  entered values: P=0.2  fmt 0%
    Q  =(H38-P38)*K38   <- as written in Q38  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1291297475
[39] A="GHA" | B="Ghana" | C="Brong Ahafo"
    D:E,G:H  entered values: D=1, E=2507106, G=0.325431, H=0.634327
    F  =B39&C39   <- as written in F39  (pattern 1 of 9 in this row)
        values: F=GhanaBrong Ahafo
    I  =G39   <- as written in I39  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.325431
    J  =I39*E39   <- as written in J39  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=815890.0127
    K  =50%*95%*65%   <- as written in K39  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K39*H39   <- as written in L39  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1958484613
    M,R  =1/(1-L39)-1   <- as written in M39  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2435467096, R=0.1548657154
    N,S  =(1+M39)*$G39   <- as written in N39  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4046886492, S=0.3758291046
    O,T  =N39*$E39   <- as written in O39  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1014597.341, T=942243.4032
    P  entered values: P=0.2  fmt 0%
    Q  =(H39-P39)*K39   <- as written in Q39  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1340984613
[40] A="GHA" | B="Ghana" | C="Eastern"
    D:E,G:H  entered values: D=1, E=2890486, G=0.292709, H=0.666362
    F  =B40&C40   <- as written in F40  (pattern 1 of 9 in this row)
        values: F=GhanaEastern
    I  =G40   <- as written in I40  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.292709
    J  =I40*E40   <- as written in J40  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=846071.2666
    K  =50%*95%*65%   <- as written in K40  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K40*H40   <- as written in L40  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2057392675
    M,R  =1/(1-L40)-1   <- as written in M40  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2590324047, R=0.1682096521
    N,S  =(1+M40)*$G40   <- as written in N40  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3685301161, S=0.3419454791
    O,T  =N40*$E40   <- as written in O40  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1065231.141, T=988388.62
    P  entered values: P=0.2  fmt 0%
    Q  =(H40-P40)*K40   <- as written in Q40  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1439892675
[41] A="GHA" | B="Ghana" | C="Upper West"
    D:E,G:H  entered values: D=1, E=740396.6, G=0.377706, H=0.675423
    F  =B41&C41   <- as written in F41  (pattern 1 of 9 in this row)
        values: F=GhanaUpper West
    I  =G41   <- as written in I41  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.377706
    J  =I41*E41   <- as written in J41  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=279652.2382
    K  =50%*95%*65%   <- as written in K41  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K41*H41   <- as written in L41  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2085368513
    M,R  =1/(1-L41)-1   <- as written in M41  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2634827049, R=0.1720400717
    N,S  =(1+M41)*$G41   <- as written in N41  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4772249985, S=0.4426865673
    O,T  =N41*$E41   <- as written in O41  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=353335.7663, T=327763.6293
    P  entered values: P=0.2  fmt 0%
    Q  =(H41-P41)*K41   <- as written in Q41  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1467868513
[42] A="GHA" | B="Ghana" | C="Volta"
    D:E,G:H  entered values: D=1, E=2323953, G=0.227816, H=0.791838
    F  =B42&C42   <- as written in F42  (pattern 1 of 9 in this row)
        values: F=GhanaVolta
    I  =G42   <- as written in I42  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.227816
    J  =I42*E42   <- as written in J42  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=529433.6766
    K  =50%*95%*65%   <- as written in K42  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K42*H42   <- as written in L42  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2444799825
    M,R  =1/(1-L42)-1   <- as written in M42  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3235916678, R=0.2235858145
    N,S  =(1+M42)*$G42   <- as written in N42  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3015353594, S=0.2787524259
    O,T  =N42*$E42   <- as written in O42  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=700754.0031, T=647807.5364
    P  entered values: P=0.2  fmt 0%
    Q  =(H42-P42)*K42   <- as written in Q42  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1827299825
[43] A="MWI" | B="Malawi" | C="Chitipa"
    D:E,G:H  entered values: D=2, E=233302.2, G=0.164394, H=0.713036
    F  =B43&C43   <- as written in F43  (pattern 1 of 9 in this row)
        values: F=MalawiChitipa
    I  =G43   <- as written in I43  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.164394
    J  =I43*E43   <- as written in J43  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=38353.48187
    K  =50%*95%*65%   <- as written in K43  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K43*H43   <- as written in L43  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.220149865
    M,R  =1/(1-L43)-1   <- as written in M43  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2822976558, R=0.1882127372
    N,S  =(1+M43)*$G43   <- as written in N43  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2108020408, S=0.1953350447
    O,T  =N43*$E43   <- as written in O43  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=49180.57989, T=45572.09567
    P  entered values: P=0.2  fmt 0%
    Q  =(H43-P43)*K43   <- as written in Q43  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.158399865
[44] A="MWI" | B="Malawi" | C="Rumphi"
    D:E,G:H  entered values: D=2, E=220766.8, G=0.157565, H=0.750568
    F  =B44&C44   <- as written in F44  (pattern 1 of 9 in this row)
        values: F=MalawiRumphi
    I  =G44   <- as written in I44  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.157565
    J  =I44*E44   <- as written in J44  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=34785.12084
    K  =50%*95%*65%   <- as written in K44  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K44*H44   <- as written in L44  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.23173787
    M,R  =1/(1-L44)-1   <- as written in M44  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3016390643, R=0.2048016696
    N,S  =(1+M44)*$G44   <- as written in N44  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2050927592, S=0.1898345751
    O,T  =N44*$E44   <- as written in O44  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=45277.67214, T=41909.17167
    P  entered values: P=0.2  fmt 0%
    Q  =(H44-P44)*K44   <- as written in Q44  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.16998787
[45] A="MWI" | B="Malawi" | C="Karonga"
    D:E,G:H  entered values: D=2, E=349058.9, G=0.234325, H=0.750794
    F  =B45&C45   <- as written in F45  (pattern 1 of 9 in this row)
        values: F=MalawiKaronga
    I  =G45   <- as written in I45  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.234325
    J  =I45*E45   <- as written in J45  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=81793.22674
    K  =50%*95%*65%   <- as written in K45  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K45*H45   <- as written in L45  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2318076475
    M,R  =1/(1-L45)-1   <- as written in M45  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3017572965, R=0.2049029634
    N,S  =(1+M45)*$G45   <- as written in N45  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3050342785, S=0.2823388869
    O,T  =N45*$E45   <- as written in O45  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=106474.9297, T=98552.90129
    P  entered values: P=0.2  fmt 0%
    Q  =(H45-P45)*K45   <- as written in Q45  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1700576475
[46] A="MWI" | B="Malawi" | C="Mzimba"
    D:E,G:H  entered values: D=2, E=1142185, G=0.195821, H=0.809395
    F  =B46&C46   <- as written in F46  (pattern 1 of 9 in this row)
        values: F=MalawiMzimba
    I  =G46   <- as written in I46  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.195821
    J  =I46*E46   <- as written in J46  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=223663.8089
    K  =50%*95%*65%   <- as written in K46  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K46*H46   <- as written in L46  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2499007063
    M,R  =1/(1-L46)-1   <- as written in M46  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3331568345, R=0.231755706
    N,S  =(1+M46)*$G46   <- as written in N46  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2610601045, S=0.2412036341
    O,T  =N46*$E46   <- as written in O46  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=298178.9354, T=275499.1728
    P  entered values: P=0.2  fmt 0%
    Q  =(H46-P46)*K46   <- as written in Q46  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1881507063
[47] A="MWI" | B="Malawi" | C="Nkhata Bay"
    D:E,G:H  entered values: D=2, E=226893.3, G=0.191512, H=0.852508
    F  =B47&C47   <- as written in F47  (pattern 1 of 9 in this row)
        values: F=MalawiNkhata Bay
    I  =G47   <- as written in I47  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.191512
    J  =I47*E47   <- as written in J47  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=43452.78967
    K  =50%*95%*65%   <- as written in K47  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K47*H47   <- as written in L47  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.263211845
    M,R  =1/(1-L47)-1   <- as written in M47  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.357242232, R=0.2522883143
    N,S  =(1+M47)*$G47   <- as written in N47  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2599281743, S=0.2398282396
    O,T  =N47*$E47   <- as written in O47  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=58975.96124, T=54415.42073
    P  entered values: P=0.2  fmt 0%
    Q  =(H47-P47)*K47   <- as written in Q47  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.201461845
[48] A="MWI" | B="Malawi" | C="Nsanje"
    D:E,G:H  entered values: D=2, E=288189.8, G=0.129457, H=0.866079
    F  =B48&C48   <- as written in F48  (pattern 1 of 9 in this row)
        values: F=MalawiNsanje
    I  =G48   <- as written in I48  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.129457
    J  =I48*E48   <- as written in J48  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=37308.18694
    K  =50%*95%*65%   <- as written in K48  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K48*H48   <- as written in L48  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2674018913
    M,R  =1/(1-L48)-1   <- as written in M48  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3650048888, R=0.2588939144
    N,S  =(1+M48)*$G48   <- as written in N48  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1767094379, S=0.1629726295
    O,T  =N48*$E48   <- as written in O48  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=50925.85757, T=46967.04949
    P  entered values: P=0.2  fmt 0%
    Q  =(H48-P48)*K48   <- as written in Q48  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2056518913
[49] A="MWI" | B="Malawi" | C="Blantyre"
    D:E,G:H  entered values: D=2, E=1445813, G=0.10704, H=0.867892
    F  =B49&C49   <- as written in F49  (pattern 1 of 9 in this row)
        values: F=MalawiBlantyre
    I  =G49   <- as written in I49  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.10704
    J  =I49*E49   <- as written in J49  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=154759.8235
    K  =50%*95%*65%   <- as written in K49  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K49*H49   <- as written in L49  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.267961655
    M,R  =1/(1-L49)-1   <- as written in M49  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3660486597, R=0.2597816613
    N,S  =(1+M49)*$G49   <- as written in N49  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1462218485, S=0.134847029
    O,T  =N49*$E49   <- as written in O49  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=211409.4495, T=194963.5876
    P  entered values: P=0.2  fmt 0%
    Q  =(H49-P49)*K49   <- as written in Q49  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.206211655
[50] A="MWI" | B="Malawi" | C="Kasungu"
    D:E,G:H  entered values: D=2, E=829693.5, G=0.352043, H=0.891754
    F  =B50&C50   <- as written in F50  (pattern 1 of 9 in this row)
        values: F=MalawiKasungu
    I  =G50   <- as written in I50  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.352043
    J  =I50*E50   <- as written in J50  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=292087.7888
    K  =50%*95%*65%   <- as written in K50  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K50*H50   <- as written in L50  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2753290475
    M,R  =1/(1-L50)-1   <- as written in M50  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.379936641, R=0.2715836179
    N,S  =(1+M50)*$G50   <- as written in N50  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4857970349, S=0.4476521116
    O,T  =N50*$E50   <- as written in O50  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=403062.6422, T=371414.0473
    P  entered values: P=0.2  fmt 0%
    Q  =(H50-P50)*K50   <- as written in Q50  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2135790475
[51] A="MWI" | B="Malawi" | C="Lilongwe"
    D:E,G:H  entered values: D=2, E=2489035, G=0.200975, H=0.90495
    F  =B51&C51   <- as written in F51  (pattern 1 of 9 in this row)
        values: F=MalawiLilongwe
    I  =G51   <- as written in I51  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.200975
    J  =I51*E51   <- as written in J51  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=500233.8091
    K  =50%*95%*65%   <- as written in K51  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K51*H51   <- as written in L51  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2794033125
    M,R  =1/(1-L51)-1   <- as written in M51  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3877388244, R=0.278205706
    N,S  =(1+M51)*$G51   <- as written in N51  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2789008102, S=0.2568873918
    O,T  =N51*$E51   <- as written in O51  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=694193.8782, T=639401.7091
    P  entered values: P=0.2  fmt 0%
    Q  =(H51-P51)*K51   <- as written in Q51  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2176533125
[52] A="MWI" | B="Malawi" | C="Dowa"
    D:E,G:H  entered values: D=2, E=759412.4, G=0.273494, H=0.917913
    F  =B52&C52   <- as written in F52  (pattern 1 of 9 in this row)
        values: F=MalawiDowa
    I  =G52   <- as written in I52  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.273494
    J  =I52*E52   <- as written in J52  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=207694.7349
    K  =50%*95%*65%   <- as written in K52  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K52*H52   <- as written in L52  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2834056388
    M,R  =1/(1-L52)-1   <- as written in M52  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3954896299, R=0.2847783703
    N,S  =(1+M52)*$G52   <- as written in N52  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3816580409, S=0.3513791756
    O,T  =N52*$E52   <- as written in O52  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=289835.8488, T=266841.7031
    P  entered values: P=0.2  fmt 0%
    Q  =(H52-P52)*K52   <- as written in Q52  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2216556388
[53] A="MWI" | B="Malawi" | C="Chikwawa"
    D:E,G:H  entered values: D=2, E=586144.6, G=0.113261, H=0.918924
    F  =B53&C53   <- as written in F53  (pattern 1 of 9 in this row)
        values: F=MalawiChikwawa
    I  =G53   <- as written in I53  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.113261
    J  =I53*E53   <- as written in J53  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=66387.32354
    K  =50%*95%*65%   <- as written in K53  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K53*H53   <- as written in L53  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.283717785
    M,R  =1/(1-L53)-1   <- as written in M53  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3960977657, R=0.285293823
    N,S  =(1+M53)*$G53   <- as written in N53  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.158123429, S=0.1455736637
    O,T  =N53*$E53   <- as written in O53  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=92683.19407, T=85327.21687
    P  entered values: P=0.2  fmt 0%
    Q  =(H53-P53)*K53   <- as written in Q53  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.221967785
[54] A="MWI" | B="Malawi" | C="Ntchisi"
    D:E,G:H  entered values: D=2, E=319747.9, G=0.269094, H=0.919469
    F  =B54&C54   <- as written in F54  (pattern 1 of 9 in this row)
        values: F=MalawiNtchisi
    I  =G54   <- as written in I54  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.269094
    J  =I54*E54   <- as written in J54  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=86042.2414
    K  =50%*95%*65%   <- as written in K54  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K54*H54   <- as written in L54  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2838860538
    M,R  =1/(1-L54)-1   <- as written in M54  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3964258136, R=0.2855718597
    N,S  =(1+M54)*$G54   <- as written in N54  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3757698079, S=0.345939674
    O,T  =N54*$E54   <- as written in O54  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=120151.607, T=110613.4843
    P  entered values: P=0.2  fmt 0%
    Q  =(H54-P54)*K54   <- as written in Q54  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2221360538
[55] A="MWI" | B="Malawi" | C="Thyolo"
    D:E,G:H  entered values: D=2, E=770259.5, G=0.094385, H=0.922854
    F  =B55&C55   <- as written in F55  (pattern 1 of 9 in this row)
        values: F=MalawiThyolo
    I  =G55   <- as written in I55  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.094385
    J  =I55*E55   <- as written in J55  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=72700.94291
    K  =50%*95%*65%   <- as written in K55  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K55*H55   <- as written in L55  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2849311725
    M,R  =1/(1-L55)-1   <- as written in M55  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3984667791, R=0.2873014461
    N,S  =(1+M55)*$G55   <- as written in N55  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1319942869, S=0.121501947
    O,T  =N55*$E55   <- as written in O55  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=101669.8535, T=93588.02894
    P  entered values: P=0.2  fmt 0%
    Q  =(H55-P55)*K55   <- as written in Q55  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2231811725
[56] A="MWI" | B="Malawi" | C="Mwanza"
    D:E,G:H  entered values: D=2, E=117692.4, G=0.175475, H=0.930881
    F  =B56&C56   <- as written in F56  (pattern 1 of 9 in this row)
        values: F=MalawiMwanza
    I  =G56   <- as written in I56  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.175475
    J  =I56*E56   <- as written in J56  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=20652.07389
    K  =50%*95%*65%   <- as written in K56  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K56*H56   <- as written in L56  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2874095088
    M,R  =1/(1-L56)-1   <- as written in M56  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4033305416, R=0.2914215533
    N,S  =(1+M56)*$G56   <- as written in N56  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2462494268, S=0.2266121971
    O,T  =N56*$E56   <- as written in O56  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=28981.68604, T=26670.53334
    P  entered values: P=0.2  fmt 0%
    Q  =(H56-P56)*K56   <- as written in Q56  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2256595088
[57] A="MWI" | B="Malawi" | C="Dedza"
    D:E,G:H  entered values: D=2, E=834276.3, G=0.152262, H=0.933971
    F  =B57&C57   <- as written in F57  (pattern 1 of 9 in this row)
        values: F=MalawiDedza
    I  =G57   <- as written in I57  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.152262
    J  =I57*E57   <- as written in J57  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=127028.578
    K  =50%*95%*65%   <- as written in K57  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K57*H57   <- as written in L57  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2883635463
    M,R  =1/(1-L57)-1   <- as written in M57  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4052118813, R=0.2930146309
    N,S  =(1+M57)*$G57   <- as written in N57  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2139603715, S=0.1968769937
    O,T  =N57*$E57   <- as written in O57  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=178502.0671, T=164249.8099
    P  entered values: P=0.2  fmt 0%
    Q  =(H57-P57)*K57   <- as written in Q57  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2266135463
[58] A="MWI" | B="Malawi" | C="Mulanje"
    D:E,G:H  entered values: D=2, E=669780.5, G=0.132406, H=0.936954
    F  =B58&C58   <- as written in F58  (pattern 1 of 9 in this row)
        values: F=MalawiMulanje
    I  =G58   <- as written in I58  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.132406
    J  =I58*E58   <- as written in J58  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=88682.95688
    K  =50%*95%*65%   <- as written in K58  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K58*H58   <- as written in L58  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2892845475
    M,R  =1/(1-L58)-1   <- as written in M58  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4070328659, R=0.2945562766
    N,S  =(1+M58)*$G58   <- as written in N58  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1862995936, S=0.1714070184
    O,T  =N58*$E58   <- as written in O58  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=124779.835, T=114805.0785
    P  entered values: P=0.2  fmt 0%
    Q  =(H58-P58)*K58   <- as written in Q58  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2275345475
[59] A="MWI" | B="Malawi" | C="Mchinji"
    D:E,G:H  entered values: D=2, E=576819.3, G=0.35952, H=0.94226
    F  =B59&C59   <- as written in F59  (pattern 1 of 9 in this row)
        values: F=MalawiMchinji
    I  =G59   <- as written in I59  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.35952
    J  =I59*E59   <- as written in J59  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=207378.0747
    K  =50%*95%*65%   <- as written in K59  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K59*H59   <- as written in L59  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.290922775
    M,R  =1/(1-L59)-1   <- as written in M59  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.410283626, R=0.2973075776
    N,S  =(1+M59)*$G59   <- as written in N59  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.5070251692, S=0.4664080203
    O,T  =N59*$E59   <- as written in O59  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=292461.9032, T=269033.1478
    P  entered values: P=0.2  fmt 0%
    Q  =(H59-P59)*K59   <- as written in Q59  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.229172775
[60] A="MWI" | B="Malawi" | C="Chiradzulu"
    D:E,G:H  entered values: D=2, E=354754.4, G=0.12731, H=0.944466
    F  =B60&C60   <- as written in F60  (pattern 1 of 9 in this row)
        values: F=MalawiChiradzulu
    I  =G60   <- as written in I60  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.12731
    J  =I60*E60   <- as written in J60  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=45163.78266
    K  =50%*95%*65%   <- as written in K60  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K60*H60   <- as written in L60  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2916038775
    M,R  =1/(1-L60)-1   <- as written in M60  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4116395732, R=0.2984548916
    N,S  =(1+M60)*$G60   <- as written in N60  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1797158341, S=0.1653062922
    O,T  =N60*$E60   <- as written in O60  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=63754.98288, T=58643.13452
    P  entered values: P=0.2  fmt 0%
    Q  =(H60-P60)*K60   <- as written in Q60  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2298538775
[61] A="MWI" | B="Malawi" | C="Neno"
    D:E,G:H  entered values: D=2, E=144480.7, G=0.159069, H=0.948527
    F  =B61&C61   <- as written in F61  (pattern 1 of 9 in this row)
        values: F=MalawiNeno
    I  =G61   <- as written in I61  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.159069
    J  =I61*E61   <- as written in J61  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=22982.40047
    K  =50%*95%*65%   <- as written in K61  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K61*H61   <- as written in L61  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2928577113
    M,R  =1/(1-L61)-1   <- as written in M61  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4141425508, R=0.3005722838
    N,S  =(1+M61)*$G61   <- as written in N61  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2249462414, S=0.2068807326
    O,T  =N61*$E61   <- as written in O61  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=32500.39042, T=29890.27306
    P  entered values: P=0.2  fmt 0%
    Q  =(H61-P61)*K61   <- as written in Q61  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2311077113
[62] A="MWI" | B="Malawi" | C="Ntcheu"
    D:E,G:H  entered values: D=2, E=608972.9, G=0.131034, H=0.954832
    F  =B62&C62   <- as written in F62  (pattern 1 of 9 in this row)
        values: F=MalawiNtcheu
    I  =G62   <- as written in I62  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.131034
    J  =I62*E62   <- as written in J62  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=79796.15498
    K  =50%*95%*65%   <- as written in K62  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K62*H62   <- as written in L62  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.29480438
    M,R  =1/(1-L62)-1   <- as written in M62  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4180462437, R=0.3038734089
    N,S  =(1+M62)*$G62   <- as written in N62  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1858122715, S=0.1708517483
    O,T  =N62*$E62   <- as written in O62  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=113154.6378, T=104044.0846
    P  entered values: P=0.2  fmt 0%
    Q  =(H62-P62)*K62   <- as written in Q62  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.23305438
[63] A="MWI" | B="Malawi" | C="Nkhotakota"
    D:E,G:H  entered values: D=2, E=377310.2, G=0.2297, H=0.960141
    F  =B63&C63   <- as written in F63  (pattern 1 of 9 in this row)
        values: F=MalawiNkhotakota
    I  =G63   <- as written in I63  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.2297
    J  =I63*E63   <- as written in J63  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=86668.15294
    K  =50%*95%*65%   <- as written in K63  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K63*H63   <- as written in L63  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2964435338
    M,R  =1/(1-L63)-1   <- as written in M63  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4213500237, R=0.3066660797
    N,S  =(1+M63)*$G63   <- as written in N63  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3264841005, S=0.3001411985
    O,T  =N63*$E63   <- as written in O63  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=123185.7812, T=113246.3356
    P  entered values: P=0.2  fmt 0%
    Q  =(H63-P63)*K63   <- as written in Q63  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2346935338
[64] A="MWI" | B="Malawi" | C="Phalombe"
    D:E,G:H  entered values: D=2, E=405508.1, G=0.185606, H=0.960425
    F  =B64&C64   <- as written in F64  (pattern 1 of 9 in this row)
        values: F=MalawiPhalombe
    I  =G64   <- as written in I64  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.185606
    J  =I64*E64   <- as written in J64  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=75264.73641
    K  =50%*95%*65%   <- as written in K64  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K64*H64   <- as written in L64  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2965312188
    M,R  =1/(1-L64)-1   <- as written in M64  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4215271902, R=0.3068158081
    N,S  =(1+M64)*$G64   <- as written in N64  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2638439757, S=0.2425528549
    O,T  =N64*$E64   <- as written in O64  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=106990.8693, T=98357.14733
    P  entered values: P=0.2  fmt 0%
    Q  =(H64-P64)*K64   <- as written in Q64  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2347812188
[65] A="MWI" | B="Malawi" | C="Mangochi"
    D:E,G:H  entered values: D=2, E=1027004, G=0.189562, H=0.961426
    F  =B65&C65   <- as written in F65  (pattern 1 of 9 in this row)
        values: F=MalawiMangochi
    I  =G65   <- as written in I65  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.189562
    J  =I65*E65   <- as written in J65  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=194680.9322
    K  =50%*95%*65%   <- as written in K65  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K65*H65   <- as written in L65  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2968402775
    M,R  =1/(1-L65)-1   <- as written in M65  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4221519919, R=0.3073438219
    N,S  =(1+M65)*$G65   <- as written in N65  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2695859759, S=0.2478227096
    O,T  =N65*$E65   <- as written in O65  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=276865.8756, T=254514.914
    P  entered values: P=0.2  fmt 0%
    Q  =(H65-P65)*K65   <- as written in Q65  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2350902775
[66] A="MWI" | B="Malawi" | C="Likoma"
    D:E,G:H  entered values: D=2, E=43.90499, G=0.163569, H=0.962688
    F  =B66&C66   <- as written in F66  (pattern 1 of 9 in this row)
        values: F=MalawiLikoma
    I  =G66   <- as written in I66  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.163569
    J  =I66*E66   <- as written in J66  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=7.181495309
    K  =50%*95%*65%   <- as written in K66  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K66*H66   <- as written in L66  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.29722992
    M,R  =1/(1-L66)-1   <- as written in M66  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4229404872, R=0.3080101179
    N,S  =(1+M66)*$G66   <- as written in N66  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2327489525, S=0.213949907
    O,T  =N66*$E66   <- as written in O66  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=10.21884043, T=9.393468526
    P  entered values: P=0.2  fmt 0%
    Q  =(H66-P66)*K66   <- as written in Q66  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.23547992
[67] A="MWI" | B="Malawi" | C="Balaka"
    D:E,G:H  entered values: D=2, E=431865.1, G=0.159667, H=0.966224
    F  =B67&C67   <- as written in F67  (pattern 1 of 9 in this row)
        values: F=MalawiBalaka
    I  =G67   <- as written in I67  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.159667
    J  =I67*E67   <- as written in J67  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=68954.60492
    K  =50%*95%*65%   <- as written in K67  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K67*H67   <- as written in L67  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.29832166
    M,R  =1/(1-L67)-1   <- as written in M67  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4251544376, R=0.3098806366
    N,S  =(1+M67)*$G67   <- as written in N67  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2275501336, S=0.2091447116
    O,T  =N67*$E67   <- as written in O67  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=98270.9612, T=90322.30179
    P  entered values: P=0.2  fmt 0%
    Q  =(H67-P67)*K67   <- as written in Q67  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.23657166
[68] A="MWI" | B="Malawi" | C="Zomba"
    D:E,G:H  entered values: D=2, E=890364.6, G=0.18578, H=0.969699
    F  =B68&C68   <- as written in F68  (pattern 1 of 9 in this row)
        values: F=MalawiZomba
    I  =G68   <- as written in I68  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.18578
    J  =I68*E68   <- as written in J68  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=165411.9354
    K  =50%*95%*65%   <- as written in K68  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K68*H68   <- as written in L68  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2993945663
    M,R  =1/(1-L68)-1   <- as written in M68  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4273369172, R=0.3117241063
    N,S  =(1+M68)*$G68   <- as written in N68  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2651706525, S=0.2436921045
    O,T  =N68*$E68   <- as written in O68  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=236098.5619, T=216974.8231
    P  entered values: P=0.2  fmt 0%
    Q  =(H68-P68)*K68   <- as written in Q68  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2376445663
[69] A="MWI" | B="Malawi" | C="Salima"
    D:E,G:H  entered values: D=2, E=380757.1, G=0.219408, H=0.971059
    F  =B69&C69   <- as written in F69  (pattern 1 of 9 in this row)
        values: F=MalawiSalima
    I  =G69   <- as written in I69  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.219408
    J  =I69*E69   <- as written in J69  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=83541.1538
    K  =50%*95%*65%   <- as written in K69  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K69*H69   <- as written in L69  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2998144663
    M,R  =1/(1-L69)-1   <- as written in M69  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4281928886, R=0.3124469928
    N,S  =(1+M69)*$G69   <- as written in N69  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3133569453, S=0.2879613698
    O,T  =N69*$E69   <- as written in O69  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=119312.8818, T=109643.3361
    P  entered values: P=0.2  fmt 0%
    Q  =(H69-P69)*K69   <- as written in Q69  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2380644663
[70] A="MWI" | B="Malawi" | C="Machinga"
    D:E,G:H  entered values: D=2, E=638281.4, G=0.178718, H=0.978283
    F  =B70&C70   <- as written in F70  (pattern 1 of 9 in this row)
        values: F=MalawiMachinga
    I  =G70   <- as written in I70  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.178718
    J  =I70*E70   <- as written in J70  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=114072.3752
    K  =50%*95%*65%   <- as written in K70  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K70*H70   <- as written in L70  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.3020448763
    M,R  =1/(1-L70)-1   <- as written in M70  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4327568721, R=0.3163001917
    N,S  =(1+M70)*$G70   <- as written in N70  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2560594427, S=0.2352465377
    O,T  =N70*$E70   <- as written in O70  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=163437.9796, T=150153.4894
    P  entered values: P=0.2  fmt 0%
    Q  =(H70-P70)*K70   <- as written in Q70  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2402948763
[71] A="TGO" | B="Togo" | C="Savanes"
    D:E,G:H  entered values: D=1, E=915831.4, G=0.383556, H=0.662061
    F  =B71&C71   <- as written in F71  (pattern 1 of 9 in this row)
        values: F=TogoSavanes
    I  =G71   <- as written in I71  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.383556
    J  =I71*E71   <- as written in J71  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=351272.6285
    K  =50%*95%*65%   <- as written in K71  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K71*H71   <- as written in L71  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2044113338
    M,R  =1/(1-L71)-1   <- as written in M71  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2569309273, R=0.1664002096
    N,S  =(1+M71)*$G71   <- as written in N71  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4821033987, S=0.4473797988
    O,T  =N71*$E71   <- as written in O71  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=441525.4306, T=409724.4675
    P  entered values: P=0.2  fmt 0%
    Q  =(H71-P71)*K71   <- as written in Q71  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1426613338
[72] A="TGO" | B="Togo" | C="Maritime"
    D:E,G:H  entered values: D=1, E=2986845, G=0.224414, H=0.671359
    F  =B72&C72   <- as written in F72  (pattern 1 of 9 in this row)
        values: F=TogoMaritime
    I  =G72   <- as written in I72  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.224414
    J  =I72*E72   <- as written in J72  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=670289.8338
    K  =50%*95%*65%   <- as written in K72  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K72*H72   <- as written in L72  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2072820913
    M,R  =1/(1-L72)-1   <- as written in M72  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.261482791, R=0.1703189666
    N,S  =(1+M72)*$G72   <- as written in N72  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2830943991, S=0.2626359606
    O,T  =N72*$E72   <- as written in O72  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=845559.0904, T=784452.9057
    P  entered values: P=0.2  fmt 0%
    Q  =(H72-P72)*K72   <- as written in Q72  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1455320913
[73] A="TGO" | B="Togo" | C="Kara"
    D:E,G:H  entered values: D=1, E=889297.9, G=0.479374, H=0.696833
    F  =B73&C73   <- as written in F73  (pattern 1 of 9 in this row)
        values: F=TogoKara
    I  =G73   <- as written in I73  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.479374
    J  =I73*E73   <- as written in J73  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=426306.2915
    K  =50%*95%*65%   <- as written in K73  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K73*H73   <- as written in L73  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2151471888
    M,R  =1/(1-L73)-1   <- as written in M73  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2741242506, R=0.1811914474
    N,S  =(1+M73)*$G73   <- as written in N73  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.6107820385, S=0.5662324689
    O,T  =N73*$E73   <- as written in O73  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=543167.1842, T=503549.3455
    P  entered values: P=0.2  fmt 0%
    Q  =(H73-P73)*K73   <- as written in Q73  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1533971888
[74] A="TGO" | B="Togo" | C="Centrale"
    D:E,G:H  entered values: D=1, E=702252.8, G=0.468196, H=0.72732
    F  =B74&C74   <- as written in F74  (pattern 1 of 9 in this row)
        values: F=TogoCentrale
    I  =G74   <- as written in I74  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.468196
    J  =I74*E74   <- as written in J74  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=328791.9519
    K  =50%*95%*65%   <- as written in K74  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K74*H74   <- as written in L74  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.22456005
    M,R  =1/(1-L74)-1   <- as written in M74  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2895905092, R=0.194472055
    N,S  =(1+M74)*$G74   <- as written in N74  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.6037811181, S=0.5592470383
    O,T  =N74*$E74   <- as written in O74  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=424006.9807, T=392732.7985
    P  entered values: P=0.2  fmt 0%
    Q  =(H74-P74)*K74   <- as written in Q74  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.16281005
[75] A="TGO" | B="Togo" | C="Plateaux"
    D:E,G:H  entered values: D=1, E=1539566, G=0.473904, H=0.750089
    F  =B75&C75   <- as written in F75  (pattern 1 of 9 in this row)
        values: F=TogoPlateaux
    I  =G75   <- as written in I75  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.473904
    J  =I75*E75   <- as written in J75  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=729606.4857
    K  =50%*95%*65%   <- as written in K75  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K75*H75   <- as written in L75  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2315899788
    M,R  =1/(1-L75)-1   <- as written in M75  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3013885456, R=0.2045870367
    N,S  =(1+M75)*$G75   <- as written in N75  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.6167332373, S=0.570858615
    O,T  =N75*$E75   <- as written in O75  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=949501.5233, T=878874.5145
    P  entered values: P=0.2  fmt 0%
    Q  =(H75-P75)*K75   <- as written in Q75  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1698399788
[76] A="UGA" | B="Uganda" | C="Rubanda"
    D:E,G:H  entered values: D=1, E=304842.1, G=0.000615, H=0.009266
    F  =B76&C76   <- as written in F76  (pattern 1 of 9 in this row)
        values: F=UgandaRubanda
    I  =G76   <- as written in I76  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.000615
    J  =I76*E76   <- as written in J76  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=187.4778915
    K  =50%*95%*65%   <- as written in K76  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K76*H76   <- as written in L76  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.0028608775
    M,R  =1/(1-L76)-1   <- as written in M76  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.002869085602, R=-0.05561405935
    N,S  =(1+M76)*$G76   <- as written in N76  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.0006167644876, S=0.0005807973535
    O,T  =N76*$E76   <- as written in O76  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=188.0157816, T=177.0514849
    P  entered values: P=0.2  fmt 0%
    Q  =(H76-P76)*K76   <- as written in Q76  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=-0.0588891225
[77] A="UGA" | B="Uganda" | C="Kisoro"
    D:E,G:H  entered values: D=1, E=316854.6, G=0.005273, H=0.062297
    F  =B77&C77   <- as written in F77  (pattern 1 of 9 in this row)
        values: F=UgandaKisoro
    I  =G77   <- as written in I77  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.005273
    J  =I77*E77   <- as written in J77  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=1670.774306
    K  =50%*95%*65%   <- as written in K77  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K77*H77   <- as written in L77  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.01923419875
    M,R  =1/(1-L77)-1   <- as written in M77  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.01961140848, R=-0.04078192503
    N,S  =(1+M77)*$G77   <- as written in N77  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.005376410957, S=0.005057956909
    O,T  =N77*$E77   <- as written in O77  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=1703.540543, T=1602.636913
    P  entered values: P=0.2  fmt 0%
    Q  =(H77-P77)*K77   <- as written in Q77  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=-0.04251580125
[78] A="UGA" | B="Uganda" | C="Kabale"
    D:E,G:H  entered values: D=1, E=390006.2, G=0.005229, H=0.077552
    F  =B78&C78   <- as written in F78  (pattern 1 of 9 in this row)
        values: F=UgandaKabale
    I  =G78   <- as written in I78  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.005229
    J  =I78*E78   <- as written in J78  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=2039.34242
    K  =50%*95%*65%   <- as written in K78  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K78*H78   <- as written in L78  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.02394418
    M,R  =1/(1-L78)-1   <- as written in M78  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.02453156829, R=-0.03642860665
    N,S  =(1+M78)*$G78   <- as written in N78  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.005357275571, S=0.005038514816
    O,T  =N78*$E78   <- as written in O78  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=2089.370688, T=1965.052017
    P  entered values: P=0.2  fmt 0%
    Q  =(H78-P78)*K78   <- as written in Q78  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=-0.03780582
[79] A="UGA" | B="Uganda" | C="Kampala"
    D:E,G:H  entered values: D=1, E=2451372, G=0.097496, H=0.439848
    F  =B79&C79   <- as written in F79  (pattern 1 of 9 in this row)
        values: F=UgandaKampala
    I  =G79   <- as written in I79  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.097496
    J  =I79*E79   <- as written in J79  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=238998.9645
    K  =50%*95%*65%   <- as written in K79  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K79*H79   <- as written in L79  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.13580307
    M,R  =1/(1-L79)-1   <- as written in M79  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.1571436617, R=0.0799755014
    N,S  =(1+M79)*$G79   <- as written in N79  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1128168784, S=0.1052932915
    O,T  =N79*$E79   <- as written in O79  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=276556.1369, T=258113.0265
    P  entered values: P=0.2  fmt 0%
    Q  =(H79-P79)*K79   <- as written in Q79  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.07405307
[80] A="UGA" | B="Uganda" | C="Kween"
    D:E,G:H  entered values: D=1, E=122422.7, G=0.136055, H=0.533116
    F  =B80&C80   <- as written in F80  (pattern 1 of 9 in this row)
        values: F=UgandaKween
    I  =G80   <- as written in I80  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.136055
    J  =I80*E80   <- as written in J80  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=16656.22045
    K  =50%*95%*65%   <- as written in K80  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K80*H80   <- as written in L80  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.164599565
    M,R  =1/(1-L80)-1   <- as written in M80  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.1970307389, R=0.1146402665
    N,S  =(1+M80)*$G80   <- as written in N80  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1628620172, S=0.1516523815
    O,T  =N80*$E80   <- as written in O80  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=19938.00787, T=18565.694
    P  entered values: P=0.2  fmt 0%
    Q  =(H80-P80)*K80   <- as written in Q80  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.102849565
[81] A="UGA" | B="Uganda" | C="Iganga"
    D:E,G:H  entered values: D=1, E=568563.4, G=0.287763, H=0.543903
    F  =B81&C81   <- as written in F81  (pattern 1 of 9 in this row)
        values: F=UgandaIganga
    I  =G81   <- as written in I81  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.287763
    J  =I81*E81   <- as written in J81  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=163611.5097
    K  =50%*95%*65%   <- as written in K81  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K81*H81   <- as written in L81  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1679300513
    M,R  =1/(1-L81)-1   <- as written in M81  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2018220361, R=0.1187935572
    N,S  =(1+M81)*$G81   <- as written in N81  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3458399146, S=0.3219473904
    O,T  =N81*$E81   <- as written in O81  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=196631.9177, T=183047.5029
    P  entered values: P=0.2  fmt 0%
    Q  =(H81-P81)*K81   <- as written in Q81  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1061800513
[82] A="UGA" | B="Uganda" | C="Mayuge"
    D:E,G:H  entered values: D=1, E=566972.9, G=0.244563, H=0.556048
    F  =B82&C82   <- as written in F82  (pattern 1 of 9 in this row)
        values: F=UgandaMayuge
    I  =G82   <- as written in I82  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.244563
    J  =I82*E82   <- as written in J82  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=138660.5933
    K  =50%*95%*65%   <- as written in K82  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K82*H82   <- as written in L82  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.17167982
    M,R  =1/(1-L82)-1   <- as written in M82  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2072626312, R=0.1235069127
    N,S  =(1+M82)*$G82   <- as written in N82  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2952517709, S=0.2747682211
    O,T  =N82*$E82   <- as written in O82  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=167399.7528, T=155786.1351
    P  entered values: P=0.2  fmt 0%
    Q  =(H82-P82)*K82   <- as written in Q82  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.10992982
[83] A="UGA" | B="Uganda" | C="Jinja"
    D:E,G:H  entered values: D=1, E=715028.5, G=0.166808, H=0.569566
    F  =B83&C83   <- as written in F83  (pattern 1 of 9 in this row)
        values: F=UgandaJinja
    I  =G83   <- as written in I83  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.166808
    J  =I83*E83   <- as written in J83  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=119272.474
    K  =50%*95%*65%   <- as written in K83  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K83*H83   <- as written in L83  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1758535025
    M,R  =1/(1-L83)-1   <- as written in M83  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.213376509, R=0.128800038
    N,S  =(1+M83)*$G83   <- as written in N83  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2024009087, S=0.1882928767
    O,T  =N83*$E83   <- as written in O83  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=144722.4181, T=134634.7732
    P  entered values: P=0.2  fmt 0%
    Q  =(H83-P83)*K83   <- as written in Q83  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1141035025
[84] A="UGA" | B="Uganda" | C="Moroto"
    D:E,G:H  entered values: D=1, E=192804.4, G=0.130943, H=0.579279
    F  =B84&C84   <- as written in F84  (pattern 1 of 9 in this row)
        values: F=UgandaMoroto
    I  =G84   <- as written in I84  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.130943
    J  =I84*E84   <- as written in J84  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=25246.38655
    K  =50%*95%*65%   <- as written in K84  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K84*H84   <- as written in L84  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1788523913
    M,R  =1/(1-L84)-1   <- as written in M84  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2178078452, R=0.1326341697
    N,S  =(1+M84)*$G84   <- as written in N84  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1594634127, S=0.1483105161
    O,T  =N84*$E84   <- as written in O84  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=30745.2476, T=28594.92007
    P  entered values: P=0.2  fmt 0%
    Q  =(H84-P84)*K84   <- as written in Q84  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1171023913
[85] A="UGA" | B="Uganda" | C="Luuka"
    D:E,G:H  entered values: D=1, E=270874.3, G=0.267299, H=0.581855
    F  =B85&C85   <- as written in F85  (pattern 1 of 9 in this row)
        values: F=UgandaLuuka
    I  =G85   <- as written in I85  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.267299
    J  =I85*E85   <- as written in J85  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=72404.42952
    K  =50%*95%*65%   <- as written in K85  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K85*H85   <- as written in L85  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1796477313
    M,R  =1/(1-L85)-1   <- as written in M85  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2189885225, R=0.1336553996
    N,S  =(1+M85)*$G85   <- as written in N85  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3258344131, S=0.3030249547
    O,T  =N85*$E85   <- as written in O85  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=88260.16856, T=82081.67248
    P  entered values: P=0.2  fmt 0%
    Q  =(H85-P85)*K85   <- as written in Q85  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1178977313
[86] A="UGA" | B="Uganda" | C="Namutumba"
    D:E,G:H  entered values: D=1, E=269265.8, G=0.345211, H=0.588697
    F  =B86&C86   <- as written in F86  (pattern 1 of 9 in this row)
        values: F=UgandaNamutumba
    I  =G86   <- as written in I86  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.345211
    J  =I86*E86   <- as written in J86  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=92953.51608
    K  =50%*95%*65%   <- as written in K86  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K86*H86   <- as written in L86  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1817601988
    M,R  =1/(1-L86)-1   <- as written in M86  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2221356117, R=0.1363768064
    N,S  =(1+M86)*$G86   <- as written in N86  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4218946566, S=0.3922897737
    O,T  =N86*$E86   <- as written in O86  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=113601.8022, T=105630.2198
    P  entered values: P=0.2  fmt 0%
    Q  =(H86-P86)*K86   <- as written in Q86  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1200101988
[87] A="UGA" | B="Uganda" | C="Wakiso"
    D:E,G:H  entered values: D=1, E=2171879, G=0.133812, H=0.601026
    F  =B87&C87   <- as written in F87  (pattern 1 of 9 in this row)
        values: F=UgandaWakiso
    I  =G87   <- as written in I87  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.133812
    J  =I87*E87   <- as written in J87  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=290623.4727
    K  =50%*95%*65%   <- as written in K87  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K87*H87   <- as written in L87  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1855667775
    M,R  =1/(1-L87)-1   <- as written in M87  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2278477503, R=0.1413137964
    N,S  =(1+M87)*$G87   <- as written in N87  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1643007632, S=0.1527214817
    O,T  =N87*$E87   <- as written in O87  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=356841.3772, T=331692.579
    P  entered values: P=0.2  fmt 0%
    Q  =(H87-P87)*K87   <- as written in Q87  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1238167775
[88] A="UGA" | B="Uganda" | C="Bugiri"
    D:E,G:H  entered values: D=1, E=611092.2, G=0.325881, H=0.604097
    F  =B88&C88   <- as written in F88  (pattern 1 of 9 in this row)
        values: F=UgandaBugiri
    I  =G88   <- as written in I88  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.325881
    J  =I88*E88   <- as written in J88  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=199143.3372
    K  =50%*95%*65%   <- as written in K88  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K88*H88   <- as written in L88  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1865149488
    M,R  =1/(1-L88)-1   <- as written in M88  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.229278889, R=0.1425502196
    N,S  =(1+M88)*$G88   <- as written in N88  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4005986336, S=0.3723354081
    O,T  =N88*$E88   <- as written in O88  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=244802.7003, T=227531.2637
    P  entered values: P=0.2  fmt 0%
    Q  =(H88-P88)*K88   <- as written in Q88  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1247649488
[89] A="UGA" | B="Uganda" | C="Buvuma"
    D:E,G:H  entered values: D=1, E=40508.04, G=0.181928, H=0.605487
    F  =B89&C89   <- as written in F89  (pattern 1 of 9 in this row)
        values: F=UgandaBuvuma
    I  =G89   <- as written in I89  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.181928
    J  =I89*E89   <- as written in J89  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=7369.546701
    K  =50%*95%*65%   <- as written in K89  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K89*H89   <- as written in L89  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1869441113
    M,R  =1/(1-L89)-1   <- as written in M89  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2299277502, R=0.1431107322
    N,S  =(1+M89)*$G89   <- as written in N89  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2237582957, S=0.2079638493
    O,T  =N89*$E89   <- as written in O89  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=9064.009994, T=8424.207925
    P  entered values: P=0.2  fmt 0%
    Q  =(H89-P89)*K89   <- as written in Q89  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1251941113
[90] A="UGA" | B="Uganda" | C="Butaleja"
    D:E,G:H  entered values: D=1, E=198228.3, G=0.371336, H=0.6074
    F  =B90&C90   <- as written in F90  (pattern 1 of 9 in this row)
        values: F=UgandaButaleja
    I  =G90   <- as written in I90  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.371336
    J  =I90*E90   <- as written in J90  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=73609.30401
    K  =50%*95%*65%   <- as written in K90  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K90*H90   <- as written in L90  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.18753475
    M,R  =1/(1-L90)-1   <- as written in M90  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2308218721, R=0.1438830425
    N,S  =(1+M90)*$G90   <- as written in N90  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4570484707, S=0.4247649535
    O,T  =N90*$E90   <- as written in O90  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=90599.94136, T=84200.43463
    P  entered values: P=0.2  fmt 0%
    Q  =(H90-P90)*K90   <- as written in Q90  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.12578475
[91] A="UGA" | B="Uganda" | C="Kaliro"
    D:E,G:H  entered values: D=1, E=222831, G=0.314586, H=0.609488
    F  =B91&C91   <- as written in F91  (pattern 1 of 9 in this row)
        values: F=UgandaKaliro
    I  =G91   <- as written in I91  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.314586
    J  =I91*E91   <- as written in J91  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=70099.51297
    K  =50%*95%*65%   <- as written in K91  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K91*H91   <- as written in L91  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.18817942
    M,R  =1/(1-L91)-1   <- as written in M91  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2317992727, R=0.1447271954
    N,S  =(1+M91)*$G91   <- as written in N91  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.387506806, S=0.3601151495
    O,T  =N91*$E91   <- as written in O91  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=86348.52909, T=80244.81887
    P  entered values: P=0.2  fmt 0%
    Q  =(H91-P91)*K91   <- as written in Q91  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.12642942
[92] A="UGA" | B="Uganda" | C="Masaka"
    D:E,G:H  entered values: D=1, E=386241.3, G=0.191998, H=0.611635
    F  =B92&C92   <- as written in F92  (pattern 1 of 9 in this row)
        values: F=UgandaMasaka
    I  =G92   <- as written in I92  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.191998
    J  =I92*E92   <- as written in J92  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=74157.55712
    K  =50%*95%*65%   <- as written in K92  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K92*H92   <- as written in L92  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1888423063
    M,R  =1/(1-L92)-1   <- as written in M92  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2328059115, R=0.1455965014
    N,S  =(1+M92)*$G92   <- as written in N92  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2366962694, S=0.2199522371
    O,T  =N92*$E92   <- as written in O92  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=91421.8748, T=84954.63799
    P  entered values: P=0.2  fmt 0%
    Q  =(H92-P92)*K92   <- as written in Q92  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1270923063
[93] A="UGA" | B="Uganda" | C="Kibuku"
    D:E,G:H  entered values: D=1, E=177908, G=0.370097, H=0.612965
    F  =B93&C93   <- as written in F93  (pattern 1 of 9 in this row)
        values: F=UgandaKibuku
    I  =G93   <- as written in I93  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.370097
    J  =I93*E93   <- as written in J93  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=65843.21708
    K  =50%*95%*65%   <- as written in K93  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K93*H93   <- as written in L93  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1892529438
    M,R  =1/(1-L93)-1   <- as written in M93  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2334303187, R=0.1461356721
    N,S  =(1+M93)*$G93   <- as written in N93  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4564888607, S=0.4241813738
    O,T  =N93*$E93   <- as written in O93  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=81213.02022, T=75465.25986
    P  entered values: P=0.2  fmt 0%
    Q  =(H93-P93)*K93   <- as written in Q93  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1275029438
[94] A="UGA" | B="Uganda" | C="Bukwo"
    D:E,G:H  entered values: D=1, E=63778.39, G=0.148624, H=0.618418
    F  =B94&C94   <- as written in F94  (pattern 1 of 9 in this row)
        values: F=UgandaBukwo
    I  =G94   <- as written in I94  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.148624
    J  =I94*E94   <- as written in J94  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=9478.999435
    K  =50%*95%*65%   <- as written in K94  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K94*H94   <- as written in L94  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1909365575
    M,R  =1/(1-L94)-1   <- as written in M94  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2359970152, R=0.1483515885
    N,S  =(1+M94)*$G94   <- as written in N94  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1836988204, S=0.1706726065
    O,T  =N94*$E94   <- as written in O94  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=11716.01501, T=10885.22406
    P  entered values: P=0.2  fmt 0%
    Q  =(H94-P94)*K94   <- as written in Q94  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1291865575
[95] A="UGA" | B="Uganda" | C="Budaka"
    D:E,G:H  entered values: D=1, E=211284.6, G=0.377488, H=0.621623
    F  =B95&C95   <- as written in F95  (pattern 1 of 9 in this row)
        values: F=UgandaBudaka
    I  =G95   <- as written in I95  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.377488
    J  =I95*E95   <- as written in J95  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=79757.40108
    K  =50%*95%*65%   <- as written in K95  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K95*H95   <- as written in L95  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1919261013
    M,R  =1/(1-L95)-1   <- as written in M95  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2375105811, R=0.1496579956
    N,S  =(1+M95)*$G95   <- as written in N95  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4671453942, S=0.4339820975
    O,T  =N95*$E95   <- as written in O95  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=98700.62776, T=91693.73387
    P  entered values: P=0.2  fmt 0%
    Q  =(H95-P95)*K95   <- as written in Q95  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1301761013
[96] A="UGA" | B="Uganda" | C="Mbale"
    D:E,G:H  entered values: D=1, E=315727.8, G=0.322966, H=0.622096
    F  =B96&C96   <- as written in F96  (pattern 1 of 9 in this row)
        values: F=UgandaMbale
    I  =G96   <- as written in I96  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.322966
    J  =I96*E96   <- as written in J96  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=101969.3447
    K  =50%*95%*65%   <- as written in K96  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K96*H96   <- as written in L96  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.19207214
    M,R  =1/(1-L96)-1   <- as written in M96  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.23773427, R=0.1498510494
    N,S  =(1+M96)*$G96   <- as written in N96  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3997460862, S=0.371362794
    O,T  =N96*$E96   <- as written in O96  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=126210.9524, T=117249.558
    P  entered values: P=0.2  fmt 0%
    Q  =(H96-P96)*K96   <- as written in Q96  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.13032214
[97] A="UGA" | B="Uganda" | C="Buikwe"
    D:E,G:H  entered values: D=1, E=617019, G=0.144461, H=0.62441
    F  =B97&C97   <- as written in F97  (pattern 1 of 9 in this row)
        values: F=UgandaBuikwe
    I  =G97   <- as written in I97  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.144461
    J  =I97*E97   <- as written in J97  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=89135.18176
    K  =50%*95%*65%   <- as written in K97  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K97*H97   <- as written in L97  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1927865875
    M,R  =1/(1-L97)-1   <- as written in M97  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2388297624, R=0.1507964382
    N,S  =(1+M97)*$G97   <- as written in N97  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1789625863, S=0.1662452043
    O,T  =N97*$E97   <- as written in O97  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=110423.316, T=102576.4497
    P  entered values: P=0.2  fmt 0%
    Q  =(H97-P97)*K97   <- as written in Q97  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1310365875
[98] A="UGA" | B="Uganda" | C="Kamuli"
    D:E,G:H  entered values: D=1, E=542557.9, G=0.259343, H=0.629755
    F  =B98&C98   <- as written in F98  (pattern 1 of 9 in this row)
        values: F=UgandaKamuli
    I  =G98   <- as written in I98  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.259343
    J  =I98*E98   <- as written in J98  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=140708.5935
    K  =50%*95%*65%   <- as written in K98  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K98*H98   <- as written in L98  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1944368563
    M,R  =1/(1-L98)-1   <- as written in M98  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2413676169, R=0.152986101
    N,S  =(1+M98)*$G98   <- as written in N98  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3219400019, S=0.2990188744
    O,T  =N98*$E98   <- as written in O98  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=174671.0913, T=162235.0526
    P  entered values: P=0.2  fmt 0%
    Q  =(H98-P98)*K98   <- as written in Q98  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1326868563
[99] A="UGA" | B="Uganda" | C="Amudat"
    D:E,G:H  entered values: D=1, E=142064.7, G=0.195587, H=0.633636
    F  =B99&C99   <- as written in F99  (pattern 1 of 9 in this row)
        values: F=UgandaAmudat
    I  =G99   <- as written in I99  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.195587
    J  =I99*E99   <- as written in J99  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=27786.00848
    K  =50%*95%*65%   <- as written in K99  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K99*H99   <- as written in L99  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.195635115
    M,R  =1/(1-L99)-1   <- as written in M99  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2432168766, R=0.1545812424
    N,S  =(1+M99)*$G99   <- as written in N99  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2431570592, S=0.2258210815
    O,T  =N99*$E99   <- as written in O99  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=34544.03468, T=32081.20419
    P  entered values: P=0.2  fmt 0%
    Q  =(H99-P99)*K99   <- as written in Q99  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.133885115
[100] A="UGA" | B="Uganda" | C="Bukomansimbi"
    D:E,G:H  entered values: D=1, E=213864.8, G=0.237545, H=0.636248
    F  =B100&C100   <- as written in F100  (pattern 1 of 9 in this row)
        values: F=UgandaBukomansimbi
    I  =G100   <- as written in I100  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.237545
    J  =I100*E100   <- as written in J100  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=50802.51392
    K  =50%*95%*65%   <- as written in K100  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K100*H100   <- as written in L100  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.19644157
    M,R  =1/(1-L100)-1   <- as written in M100  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2444645749, R=0.1556572955
    N,S  =(1+M100)*$G100   <- as written in N100  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2956163374, S=0.2745206123
    O,T  =N100*$E100   <- as written in O100  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=63221.92888, T=58710.29584
    P  entered values: P=0.2  fmt 0%
    Q  =(H100-P100)*K100   <- as written in Q100  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.13469157
[101] A="UGA" | B="Uganda" | C="Sironko"
    D:E,G:H  entered values: D=1, E=323191, G=0.302324, H=0.636583
    F  =B101&C101   <- as written in F101  (pattern 1 of 9 in this row)
        values: F=UgandaSironko
    I  =G101   <- as written in I101  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.302324
    J  =I101*E101   <- as written in J101  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=97708.39588
    K  =50%*95%*65%   <- as written in K101  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K101*H101   <- as written in L101  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1965450013
    M,R  =1/(1-L101)-1   <- as written in M101  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2446247787, R=0.155795449
    N,S  =(1+M101)*$G101   <- as written in N101  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3762799416, S=0.3494247033
    O,T  =N101*$E101   <- as written in O101  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=121610.2906, T=112930.9193
    P  entered values: P=0.2  fmt 0%
    Q  =(H101-P101)*K101   <- as written in Q101  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1347950013
[102] A="UGA" | B="Uganda" | C="Mityana"
    D:E,G:H  entered values: D=1, E=350557.7, G=0.23631, H=0.641625
    F  =B102&C102   <- as written in F102  (pattern 1 of 9 in this row)
        values: F=UgandaMityana
    I  =G102   <- as written in I102  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.23631
    J  =I102*E102   <- as written in J102  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=82840.29009
    K  =50%*95%*65%   <- as written in K102  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K102*H102   <- as written in L102  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1981017188
    M,R  =1/(1-L102)-1   <- as written in M102  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2470409569, R=0.1578787589
    N,S  =(1+M102)*$G102   <- as written in N102  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2946882485, S=0.2736183295
    O,T  =N102*$E102   <- as written in O102  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=103305.2346, T=95919.01227
    P  entered values: P=0.2  fmt 0%
    Q  =(H102-P102)*K102   <- as written in Q102  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1363517188
[103] A="UGA" | B="Uganda" | C="Bududa"
    D:E,G:H  entered values: D=1, E=89424.24, G=0.300828, H=0.644061
    F  =B103&C103   <- as written in F103  (pattern 1 of 9 in this row)
        values: F=UgandaBududa
    I  =G103   <- as written in I103  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.300828
    J  =I103*E103   <- as written in J103  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=26901.31527
    K  =50%*95%*65%   <- as written in K103  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K103*H103   <- as written in L103  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1988538338
    M,R  =1/(1-L103)-1   <- as written in M103  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2482116774, R=0.1588879857
    N,S  =(1+M103)*$G103   <- as written in N103  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3754970225, S=0.348625955
    O,T  =N103*$E103   <- as written in O103  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=33578.53586, T=31175.61107
    P  entered values: P=0.2  fmt 0%
    Q  =(H103-P103)*K103   <- as written in Q103  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1371038338
[104] A="UGA" | B="Uganda" | C="Kalungu"
    D:E,G:H  entered values: D=1, E=252955.5, G=0.226517, H=0.647248
    F  =B104&C104   <- as written in F104  (pattern 1 of 9 in this row)
        values: F=UgandaKalungu
    I  =G104   <- as written in I104  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.226517
    J  =I104*E104   <- as written in J104  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=57298.72099
    K  =50%*95%*65%   <- as written in K104  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K104*H104   <- as written in L104  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.19983782
    M,R  =1/(1-L104)-1   <- as written in M104  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2497466451, R=0.160211009
    N,S  =(1+M104)*$G104   <- as written in N104  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2830888608, S=0.2628075171
    O,T  =N104*$E104   <- as written in O104  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=71608.88433, T=66478.6069
    P  entered values: P=0.2  fmt 0%
    Q  =(H104-P104)*K104   <- as written in Q104  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.13808782
[105] A="UGA" | B="Uganda" | C="Pallisa"
    D:E,G:H  entered values: D=1, E=365572.2, G=0.344293, H=0.648058
    F  =B105&C105   <- as written in F105  (pattern 1 of 9 in this row)
        values: F=UgandaPallisa
    I  =G105   <- as written in I105  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.344293
    J  =I105*E105   <- as written in J105  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=125863.9495
    K  =50%*95%*65%   <- as written in K105  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K105*H105   <- as written in L105  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2000879075
    M,R  =1/(1-L105)-1   <- as written in M105  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2501373706, R=0.1605477469
    N,S  =(1+M105)*$G105   <- as written in N105  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4304135457, S=0.3995684654
    O,T  =N105*$E105   <- as written in O105  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=157347.2268, T=146071.1229
    P  entered values: P=0.2  fmt 0%
    Q  =(H105-P105)*K105   <- as written in Q105  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1383379075
[106] A="UGA" | B="Uganda" | C="Gomba"
    D:E,G:H  entered values: D=1, E=208231.3, G=0.258521, H=0.648703
    F  =B106&C106   <- as written in F106  (pattern 1 of 9 in this row)
        values: F=UgandaGomba
    I  =G106   <- as written in I106  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.258521
    J  =I106*E106   <- as written in J106  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=53832.16391
    K  =50%*95%*65%   <- as written in K106  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K106*H106   <- as written in L106  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2002870513
    M,R  =1/(1-L106)-1   <- as written in M106  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2504486786, R=0.1608160298
    N,S  =(1+M106)*$G106   <- as written in N106  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3232672428, S=0.3000953208
    O,T  =N106*$E106   <- as written in O106  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=67314.35822, T=62489.23878
    P  entered values: P=0.2  fmt 0%
    Q  =(H106-P106)*K106   <- as written in Q106  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1385370513
[107] A="UGA" | B="Uganda" | C="Napak"
    D:E,G:H  entered values: D=1, E=261200, G=0.153997, H=0.650304
    F  =B107&C107   <- as written in F107  (pattern 1 of 9 in this row)
        values: F=UgandaNapak
    I  =G107   <- as written in I107  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.153997
    J  =I107*E107   <- as written in J107  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=40224.0164
    K  =50%*95%*65%   <- as written in K107  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K107*H107   <- as written in L107  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.20078136
    M,R  =1/(1-L107)-1   <- as written in M107  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2512220686, R=0.1614824902
    N,S  =(1+M107)*$G107   <- as written in N107  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1926844449, S=0.178864819
    O,T  =N107*$E107   <- as written in O107  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=50329.17701, T=46719.49074
    P  entered values: P=0.2  fmt 0%
    Q  =(H107-P107)*K107   <- as written in Q107  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.13903136
[108] A="UGA" | B="Uganda" | C="Manafwa"
    D:E,G:H  entered values: D=1, E=225401, G=0.304949, H=0.650528
    F  =B108&C108   <- as written in F108  (pattern 1 of 9 in this row)
        values: F=UgandaManafwa
    I  =G108   <- as written in I108  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.304949
    J  =I108*E108   <- as written in J108  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=68735.80955
    K  =50%*95%*65%   <- as written in K108  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K108*H108   <- as written in L108  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.20085052
    M,R  =1/(1-L108)-1   <- as written in M108  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2513303519, R=0.1615757974
    N,S  =(1+M108)*$G108   <- as written in N108  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3815919395, S=0.3542213779
    O,T  =N108*$E108   <- as written in O108  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=86011.20475, T=79841.85279
    P  entered values: P=0.2  fmt 0%
    Q  =(H108-P108)*K108   <- as written in Q108  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.13910052
[109] A="UGA" | B="Uganda" | C="Kanungu"
    D:E,G:H  entered values: D=1, E=357260.4, G=0.091363, H=0.653514
    F  =B109&C109   <- as written in F109  (pattern 1 of 9 in this row)
        values: F=UgandaKanungu
    I  =G109   <- as written in I109  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.091363
    J  =I109*E109   <- as written in J109  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=32640.38193
    K  =50%*95%*65%   <- as written in K109  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K109*H109   <- as written in L109  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2017724475
    M,R  =1/(1-L109)-1   <- as written in M109  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2527755987, R=0.1628210493
    N,S  =(1+M109)*$G109   <- as written in N109  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.114457337, S=0.1062388195
    O,T  =N109*$E109   <- as written in O109  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=40891.07401, T=37954.92316
    P  entered values: P=0.2  fmt 0%
    Q  =(H109-P109)*K109   <- as written in Q109  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1400224475
[110] A="UGA" | B="Uganda" | C="Tororo"
    D:E,G:H  entered values: D=1, E=498371.9, G=0.358193, H=0.654342
    F  =B110&C110   <- as written in F110  (pattern 1 of 9 in this row)
        values: F=UgandaTororo
    I  =G110   <- as written in I110  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.358193
    J  =I110*E110   <- as written in J110  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=178513.326
    K  =50%*95%*65%   <- as written in K110  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K110*H110   <- as written in L110  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2020280925
    M,R  =1/(1-L110)-1   <- as written in M110  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2531769485, R=0.1631668232
    N,S  =(1+M110)*$G110   <- as written in N110  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4488792107, S=0.4166382139
    O,T  =N110*$E110   <- as written in O110  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=223708.7851, T=207640.7783
    P  entered values: P=0.2  fmt 0%
    Q  =(H110-P110)*K110   <- as written in Q110  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1402780925
[111] A="UGA" | B="Uganda" | C="Namayingo"
    D:E,G:H  entered values: D=1, E=197938.6, G=0.29189, H=0.655943
    F  =B111&C111   <- as written in F111  (pattern 1 of 9 in this row)
        values: F=UgandaNamayingo
    I  =G111   <- as written in I111  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.29189
    J  =I111*E111   <- as written in J111  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=57776.29795
    K  =50%*95%*65%   <- as written in K111  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K111*H111   <- as written in L111  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2025224013
    M,R  =1/(1-L111)-1   <- as written in M111  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.253953718, R=0.1638359865
    N,S  =(1+M111)*$G111   <- as written in N111  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3660165508, S=0.3397120861
    O,T  =N111*$E111   <- as written in O111  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=72448.80363, T=67242.13472
    P  entered values: P=0.2  fmt 0%
    Q  =(H111-P111)*K111   <- as written in Q111  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1407724013
[112] A="UGA" | B="Uganda" | C="Mubende"
    D:E,G:H  entered values: D=1, E=523635.4, G=0.263726, H=0.656896
    F  =B112&C112   <- as written in F112  (pattern 1 of 9 in this row)
        values: F=UgandaMubende
    I  =G112   <- as written in I112  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.263726
    J  =I112*E112   <- as written in J112  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=138096.2695
    K  =50%*95%*65%   <- as written in K112  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K112*H112   <- as written in L112  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.20281664
    M,R  =1/(1-L112)-1   <- as written in M112  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2544165498, R=0.1642346736
    N,S  =(1+M112)*$G112   <- as written in N112  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.330822259, S=0.3070389535
    O,T  =N112*$E112   <- as written in O112  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=173230.2459, T=160776.4652
    P  entered values: P=0.2  fmt 0%
    Q  =(H112-P112)*K112   <- as written in Q112  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.14106664
[113] A="UGA" | B="Uganda" | C="Rukungiri"
    D:E,G:H  entered values: D=1, E=436807.8, G=0.105931, H=0.657135
    F  =B113&C113   <- as written in F113  (pattern 1 of 9 in this row)
        values: F=UgandaRukungiri
    I  =G113   <- as written in I113  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.105931
    J  =I113*E113   <- as written in J113  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=46271.48706
    K  =50%*95%*65%   <- as written in K113  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K113*H113   <- as written in L113  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2028904313
    M,R  =1/(1-L113)-1   <- as written in M113  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2545326756, R=0.164334702
    N,S  =(1+M113)*$G113   <- as written in N113  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1328939009, S=0.1233391393
    O,T  =N113*$E113   <- as written in O113  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=58049.09247, T=53875.4981
    P  entered values: P=0.2  fmt 0%
    Q  =(H113-P113)*K113   <- as written in Q113  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1411404313
[114] A="UGA" | B="Uganda" | C="Bulambuli"
    D:E,G:H  entered values: D=1, E=173803.4, G=0.269214, H=0.65726
    F  =B114&C114   <- as written in F114  (pattern 1 of 9 in this row)
        values: F=UgandaBulambuli
    I  =G114   <- as written in I114  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.269214
    J  =I114*E114   <- as written in J114  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=46790.30853
    K  =50%*95%*65%   <- as written in K114  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K114*H114   <- as written in L114  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.202929025
    M,R  =1/(1-L114)-1   <- as written in M114  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2545934194, R=0.1643870249
    N,S  =(1+M114)*$G114   <- as written in N114  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3377541128, S=0.3134692885
    O,T  =N114*$E114   <- as written in O114  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=58702.81317, T=54482.02814
    P  entered values: P=0.2  fmt 0%
    Q  =(H114-P114)*K114   <- as written in Q114  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.141179025
[115] A="UGA" | B="Uganda" | C="Butambala"
    D:E,G:H  entered values: D=1, E=133225, G=0.224077, H=0.658065
    F  =B115&C115   <- as written in F115  (pattern 1 of 9 in this row)
        values: F=UgandaButambala
    I  =G115   <- as written in I115  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.224077
    J  =I115*E115   <- as written in J115  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=29852.65833
    K  =50%*95%*65%   <- as written in K115  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K115*H115   <- as written in L115  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2031775688
    M,R  =1/(1-L115)-1   <- as written in M115  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2549847504, R=0.1647240974
    N,S  =(1+M115)*$G115   <- as written in N115  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2812132179, S=0.2609878816
    O,T  =N115*$E115   <- as written in O115  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=37464.63096, T=34770.11052
    P  entered values: P=0.2  fmt 0%
    Q  =(H115-P115)*K115   <- as written in Q115  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1414275688
[116] A="UGA" | B="Uganda" | C="Lwengo"
    D:E,G:H  entered values: D=1, E=385285.5, G=0.179078, H=0.668093
    F  =B116&C116   <- as written in F116  (pattern 1 of 9 in this row)
        values: F=UgandaLwengo
    I  =G116   <- as written in I116  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.179078
    J  =I116*E116   <- as written in J116  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=68996.15677
    K  =50%*95%*65%   <- as written in K116  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K116*H116   <- as written in L116  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2062737138
    M,R  =1/(1-L116)-1   <- as written in M116  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2598801593, R=0.1689394739
    N,S  =(1+M116)*$G116   <- as written in N116  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2256168192, S=0.2093313431
    O,T  =N116*$E116   <- as written in O116  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=86926.88898, T=80652.3312
    P  entered values: P=0.2  fmt 0%
    Q  =(H116-P116)*K116   <- as written in Q116  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1445237138
[117] A="UGA" | B="Uganda" | C="Kayunga"
    D:E,G:H  entered values: D=1, E=492156.1, G=0.209353, H=0.67164
    F  =B117&C117   <- as written in F117  (pattern 1 of 9 in this row)
        values: F=UgandaKayunga
    I  =G117   <- as written in I117  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.209353
    J  =I117*E117   <- as written in J117  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=103034.356
    K  =50%*95%*65%   <- as written in K117  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K117*H117   <- as written in L117  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.20736885
    M,R  =1/(1-L117)-1   <- as written in M117  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2616208687, R=0.1704378075
    N,S  =(1+M117)*$G117   <- as written in N117  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2641241137, S=0.2450346663
    O,T  =N117*$E117   <- as written in O117  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=129990.2937, T=120595.3057
    P  entered values: P=0.2  fmt 0%
    Q  =(H117-P117)*K117   <- as written in Q117  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.14561885
[118] A="UGA" | B="Uganda" | C="Kaabong"
    D:E,G:H  entered values: D=1, E=207747.3, G=0.116182, H=0.671843
    F  =B118&C118   <- as written in F118  (pattern 1 of 9 in this row)
        values: F=UgandaKaabong
    I  =G118   <- as written in I118  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.116182
    J  =I118*E118   <- as written in J118  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=24136.49681
    K  =50%*95%*65%   <- as written in K118  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K118*H118   <- as written in L118  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2074315263
    M,R  =1/(1-L118)-1   <- as written in M118  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2617206375, R=0.1705236756
    N,S  =(1+M118)*$G118   <- as written in N118  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1465892271, S=0.1359937817
    O,T  =N118*$E118   <- as written in O118  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=30453.51614, T=28252.34096
    P  entered values: P=0.2  fmt 0%
    Q  =(H118-P118)*K118   <- as written in Q118  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1456815263
[119] A="UGA" | B="Uganda" | C="Mpigi"
    D:E,G:H  entered values: D=1, E=297547.5, G=0.195662, H=0.673047
    F  =B119&C119   <- as written in F119  (pattern 1 of 9 in this row)
        values: F=UgandaMpigi
    I  =G119   <- as written in I119  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.195662
    J  =I119*E119   <- as written in J119  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=58218.73895
    K  =50%*95%*65%   <- as written in K119  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K119*H119   <- as written in L119  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2078032613
    M,R  =1/(1-L119)-1   <- as written in M119  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2623126947, R=0.171033221
    N,S  =(1+M119)*$G119   <- as written in N119  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2469866265, S=0.2291267021
    O,T  =N119*$E119   <- as written in O119  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=73490.25324, T=68176.07739
    P  entered values: P=0.2  fmt 0%
    Q  =(H119-P119)*K119   <- as written in Q119  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1460532613
[120] A="UGA" | B="Uganda" | C="Gulu"
    D:E,G:H  entered values: D=1, E=234850.2, G=0.28382, H=0.673836
    F  =B120&C120   <- as written in F120  (pattern 1 of 9 in this row)
        values: F=UgandaGulu
    I  =G120   <- as written in I120  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.28382
    J  =I120*E120   <- as written in J120  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=66655.18376
    K  =50%*95%*65%   <- as written in K120  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K120*H120   <- as written in L120  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.208046865
    M,R  =1/(1-L120)-1   <- as written in M120  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2627009804, R=0.1713673747
    N,S  =(1+M120)*$G120   <- as written in N120  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3583797923, S=0.3324574883
    O,T  =N120*$E120   <- as written in O120  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=84165.56589, T=78077.70761
    P  entered values: P=0.2  fmt 0%
    Q  =(H120-P120)*K120   <- as written in Q120  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.146296865
[121] A="UGA" | B="Uganda" | C="Mitooma"
    D:E,G:H  entered values: D=1, E=290962, G=0.138932, H=0.675581
    F  =B121&C121   <- as written in F121  (pattern 1 of 9 in this row)
        values: F=UgandaMitooma
    I  =G121   <- as written in I121  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.138932
    J  =I121*E121   <- as written in J121  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=40423.93258
    K  =50%*95%*65%   <- as written in K121  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K121*H121   <- as written in L121  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2085856338
    M,R  =1/(1-L121)-1   <- as written in M121  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2635605855, R=0.1721070869
    N,S  =(1+M121)*$G121   <- as written in N121  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1755489993, S=0.1628431818
    O,T  =N121*$E121   <- as written in O121  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=51078.08792, T=47381.17786
    P  entered values: P=0.2  fmt 0%
    Q  =(H121-P121)*K121   <- as written in Q121  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1468356338
[122] A="UGA" | B="Uganda" | C="Ssembabule"
    D:E,G:H  entered values: D=1, E=306161.8, G=0.228926, H=0.676582
    F  =B122&C122   <- as written in F122  (pattern 1 of 9 in this row)
        values: F=UgandaSsembabule
    I  =G122   <- as written in I122  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.228926
    J  =I122*E122   <- as written in J122  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=70088.39623
    K  =50%*95%*65%   <- as written in K122  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K122*H122   <- as written in L122  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2088946925
    M,R  =1/(1-L122)-1   <- as written in M122  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.264054217, R=0.1725318365
    N,S  =(1+M122)*$G122   <- as written in N122  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2893748757, S=0.2684230232
    O,T  =N122*$E122   <- as written in O122  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=88595.53281, T=82180.87595
    P  entered values: P=0.2  fmt 0%
    Q  =(H122-P122)*K122   <- as written in Q122  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1471446925
[123] A="UGA" | B="Uganda" | C="Nakapiripirit"
    D:E,G:H  entered values: D=1, E=227860, G=0.187476, H=0.67671
    F  =B123&C123   <- as written in F123  (pattern 1 of 9 in this row)
        values: F=UgandaNakapiripirit
    I  =G123   <- as written in I123  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.187476
    J  =I123*E123   <- as written in J123  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=42718.28136
    K  =50%*95%*65%   <- as written in K123  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K123*H123   <- as written in L123  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2089342125
    M,R  =1/(1-L123)-1   <- as written in M123  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2641173665, R=0.1725861724
    N,S  =(1+M123)*$G123   <- as written in N123  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2369916674, S=0.2198317653
    O,T  =N123*$E123   <- as written in O123  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=54000.92133, T=50090.86603
    P  entered values: P=0.2  fmt 0%
    Q  =(H123-P123)*K123   <- as written in Q123  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1471842125
[124] A="UGA" | B="Uganda" | C="Rakai"
    D:E,G:H  entered values: D=1, E=549983.8, G=0.160897, H=0.677993
    F  =B124&C124   <- as written in F124  (pattern 1 of 9 in this row)
        values: F=UgandaRakai
    I  =G124   <- as written in I124  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.160897
    J  =I124*E124   <- as written in J124  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=88490.74347
    K  =50%*95%*65%   <- as written in K124  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K124*H124   <- as written in L124  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2093303388
    M,R  =1/(1-L124)-1   <- as written in M124  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2647506905, R=0.1731310826
    N,S  =(1+M124)*$G124   <- as written in N124  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2034945918, S=0.1887532718
    O,T  =N124*$E124   <- as written in O124  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=111918.7289, T=103811.2417
    P  entered values: P=0.2  fmt 0%
    Q  =(H124-P124)*K124   <- as written in Q124  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1475803388
[125] A="UGA" | B="Uganda" | C="Buyende"
    D:E,G:H  entered values: D=1, E=301196, G=0.29316, H=0.678006
    F  =B125&C125   <- as written in F125  (pattern 1 of 9 in this row)
        values: F=UgandaBuyende
    I  =G125   <- as written in I125  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.29316
    J  =I125*E125   <- as written in J125  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=88298.61936
    K  =50%*95%*65%   <- as written in K125  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K125*H125   <- as written in L125  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2093343525
    M,R  =1/(1-L125)-1   <- as written in M125  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2647571109, R=0.1731366065
    N,S  =(1+M125)*$G125   <- as written in N125  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3707761946, S=0.3439167275
    O,T  =N125*$E125   <- as written in O125  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=111676.3067, T=103586.3427
    P  entered values: P=0.2  fmt 0%
    Q  =(H125-P125)*K125   <- as written in Q125  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1475843525
[126] A="UGA" | B="Uganda" | C="Mukono"
    D:E,G:H  entered values: D=1, E=850589.3, G=0.156712, H=0.679817
    F  =B126&C126   <- as written in F126  (pattern 1 of 9 in this row)
        values: F=UgandaMukono
    I  =G126   <- as written in I126  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.156712
    J  =I126*E126   <- as written in J126  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=133297.5504
    K  =50%*95%*65%   <- as written in K126  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K126*H126   <- as written in L126  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2098934988
    M,R  =1/(1-L126)-1   <- as written in M126  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2656521601, R=0.1739066363
    N,S  =(1+M126)*$G126   <- as written in N126  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1983428813, S=0.1839652568
    O,T  =N126*$E126   <- as written in O126  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=168708.3326, T=156478.879
    P  entered values: P=0.2  fmt 0%
    Q  =(H126-P126)*K126   <- as written in Q126  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1481434988
[127] A="UGA" | B="Uganda" | C="Kapchorwa"
    D:E,G:H  entered values: D=1, E=127614.7, G=0.2284, H=0.680445
    F  =B127&C127   <- as written in F127  (pattern 1 of 9 in this row)
        values: F=UgandaKapchorwa
    I  =G127   <- as written in I127  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.2284
    J  =I127*E127   <- as written in J127  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=29147.19748
    K  =50%*95%*65%   <- as written in K127  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K127*H127   <- as written in L127  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2100873938
    M,R  =1/(1-L127)-1   <- as written in M127  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2659628319, R=0.1741738955
    N,S  =(1+M127)*$G127   <- as written in N127  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2891459108, S=0.2681813177
    O,T  =N127*$E127   <- as written in O127  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=36899.26867, T=34223.87841
    P  entered values: P=0.2  fmt 0%
    Q  =(H127-P127)*K127   <- as written in Q127  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1483373938
[128] A="UGA" | B="Uganda" | C="Busia"
    D:E,G:H  entered values: D=1, E=464825.8, G=0.319264, H=0.680661
    F  =B128&C128   <- as written in F128  (pattern 1 of 9 in this row)
        values: F=UgandaBusia
    I  =G128   <- as written in I128  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.319264
    J  =I128*E128   <- as written in J128  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=148402.1442
    K  =50%*95%*65%   <- as written in K128  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K128*H128   <- as written in L128  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2101540838
    M,R  =1/(1-L128)-1   <- as written in M128  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2660697225, R=0.1742658471
    N,S  =(1+M128)*$G128   <- as written in N128  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4042104839, S=0.3749008114
    O,T  =N128*$E128   <- as written in O128  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=187887.4615, T=174263.5696
    P  entered values: P=0.2  fmt 0%
    Q  =(H128-P128)*K128   <- as written in Q128  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1484040838
[129] A="UGA" | B="Uganda" | C="Kalangala"
    D:E,G:H  entered values: D=1, E=41958.49, G=0.165464, H=0.685965
    F  =B129&C129   <- as written in F129  (pattern 1 of 9 in this row)
        values: F=UgandaKalangala
    I  =G129   <- as written in I129  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.165464
    J  =I129*E129   <- as written in J129  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=6942.619589
    K  =50%*95%*65%   <- as written in K129  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K129*H129   <- as written in L129  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2117916938
    M,R  =1/(1-L129)-1   <- as written in M129  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2687001546, R=0.1765282987
    N,S  =(1+M129)*$G129   <- as written in N129  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2099242024, S=0.1946730784
    O,T  =N129*$E129   <- as written in O129  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=8808.102546, T=8168.188414
    P  entered values: P=0.2  fmt 0%
    Q  =(H129-P129)*K129   <- as written in Q129  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1500416938
[130] A="UGA" | B="Uganda" | C="Bushenyi"
    D:E,G:H  entered values: D=1, E=351976.3, G=0.142738, H=0.686437
    F  =B130&C130   <- as written in F130  (pattern 1 of 9 in this row)
        values: F=UgandaBushenyi
    I  =G130   <- as written in I130  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.142738
    J  =I130*E130   <- as written in J130  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=50240.39311
    K  =50%*95%*65%   <- as written in K130  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K130*H130   <- as written in L130  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2119374238
    M,R  =1/(1-L130)-1   <- as written in M130  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.268934765, R=0.1767300555
    N,S  =(1+M130)*$G130   <- as written in N130  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1811252105, S=0.1679640947
    O,T  =N130*$E130   <- as written in O130  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=63751.78142, T=59119.38057
    P  entered values: P=0.2  fmt 0%
    Q  =(H130-P130)*K130   <- as written in Q130  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1501874238
[131] A="UGA" | B="Uganda" | C="Kotido"
    D:E,G:H  entered values: D=1, E=80172.76, G=0.150934, H=0.692979
    F  =B131&C131   <- as written in F131  (pattern 1 of 9 in this row)
        values: F=UgandaKotido
    I  =G131   <- as written in I131  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.150934
    J  =I131*E131   <- as written in J131  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=12100.79536
    K  =50%*95%*65%   <- as written in K131  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K131*H131   <- as written in L131  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2139572663
    M,R  =1/(1-L131)-1   <- as written in M131  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2721954635, R=0.179533582
    N,S  =(1+M131)*$G131   <- as written in N131  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1920175501, S=0.1780317217
    O,T  =N131*$E131   <- as written in O131  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=15394.57696, T=14273.29449
    P  entered values: P=0.2  fmt 0%
    Q  =(H131-P131)*K131   <- as written in Q131  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1522072663
[132] A="UGA" | B="Uganda" | C="Kasese"
    D:E,G:H  entered values: D=1, E=1000267, G=0.138781, H=0.702086
    F  =B132&C132   <- as written in F132  (pattern 1 of 9 in this row)
        values: F=UgandaKasese
    I  =G132   <- as written in I132  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.138781
    J  =I132*E132   <- as written in J132  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=138818.0545
    K  =50%*95%*65%   <- as written in K132  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K132*H132   <- as written in L132  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2167690525
    M,R  =1/(1-L132)-1   <- as written in M132  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2767626243, R=0.1834586365
    N,S  =(1+M132)*$G132   <- as written in N132  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1771903938, S=0.164241573
    O,T  =N132*$E132   <- as written in O132  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=177237.7036, T=164285.4255
    P  entered values: P=0.2  fmt 0%
    Q  =(H132-P132)*K132   <- as written in Q132  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1550190525
[133] A="UGA" | B="Uganda" | C="Sheema"
    D:E,G:H  entered values: D=1, E=323663, G=0.133514, H=0.702409
    F  =B133&C133   <- as written in F133  (pattern 1 of 9 in this row)
        values: F=UgandaSheema
    I  =G133   <- as written in I133  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.133514
    J  =I133*E133   <- as written in J133  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=43213.54178
    K  =50%*95%*65%   <- as written in K133  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K133*H133   <- as written in L133  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2168687788
    M,R  =1/(1-L133)-1   <- as written in M133  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2769252111, R=0.183598327
    N,S  =(1+M133)*$G133   <- as written in N133  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1704873926, S=0.158026947
    O,T  =N133*$E133   <- as written in O133  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=55180.46096, T=51147.47576
    P  entered values: P=0.2  fmt 0%
    Q  =(H133-P133)*K133   <- as written in Q133  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1551187788
[134] A="UGA" | B="Uganda" | C="Kiboga"
    D:E,G:H  entered values: D=1, E=224582.1, G=0.263142, H=0.707222
    F  =B134&C134   <- as written in F134  (pattern 1 of 9 in this row)
        values: F=UgandaKiboga
    I  =G134   <- as written in I134  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.263142
    J  =I134*E134   <- as written in J134  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=59096.98296
    K  =50%*95%*65%   <- as written in K134  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K134*H134   <- as written in L134  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2183547925
    M,R  =1/(1-L134)-1   <- as written in M134  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2793528194, R=0.1856837591
    N,S  =(1+M134)*$G134   <- as written in N134  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3366514596, S=0.3120031957
    O,T  =N134*$E134   <- as written in O134  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=75605.89177, T=70070.3329
    P  entered values: P=0.2  fmt 0%
    Q  =(H134-P134)*K134   <- as written in Q134  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1566047925
[135] A="UGA" | B="Uganda" | C="Kabarole"
    D:E,G:H  entered values: D=1, E=604023.3, G=0.20534, H=0.707262
    F  =B135&C135   <- as written in F135  (pattern 1 of 9 in this row)
        values: F=UgandaKabarole
    I  =G135   <- as written in I135  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.20534
    J  =I135*E135   <- as written in J135  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=124030.1444
    K  =50%*95%*65%   <- as written in K135  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K135*H135   <- as written in L135  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2183671425
    M,R  =1/(1-L135)-1   <- as written in M135  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2793730335, R=0.1857011215
    N,S  =(1+M135)*$G135   <- as written in N135  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2627064587, S=0.2434718683
    O,T  =N135*$E135   <- as written in O135  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=158680.8221, T=147062.6813
    P  entered values: P=0.2  fmt 0%
    Q  =(H135-P135)*K135   <- as written in Q135  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1566171425
[136] A="UGA" | B="Uganda" | C="Rubirizi"
    D:E,G:H  entered values: D=1, E=167623.6, G=0.159477, H=0.708626
    F  =B136&C136   <- as written in F136  (pattern 1 of 9 in this row)
        values: F=UgandaRubirizi
    I  =G136   <- as written in I136  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.159477
    J  =I136*E136   <- as written in J136  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=26732.10886
    K  =50%*95%*65%   <- as written in K136  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K136*H136   <- as written in L136  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2187882775
    M,R  =1/(1-L136)-1   <- as written in M136  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2800627169, R=0.1862934856
    N,S  =(1+M136)*$G136   <- as written in N136  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2041405619, S=0.1891865262
    O,T  =N136*$E136   <- as written in O136  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=34218.77589, T=31712.12659
    P  entered values: P=0.2  fmt 0%
    Q  =(H136-P136)*K136   <- as written in Q136  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1570382775
[137] A="UGA" | B="Uganda" | C="Luwero"
    D:E,G:H  entered values: D=1, E=431802.6, G=0.210692, H=0.709947
    F  =B137&C137   <- as written in F137  (pattern 1 of 9 in this row)
        values: F=UgandaLuwero
    I  =G137   <- as written in I137  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.210692
    J  =I137*E137   <- as written in J137  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=90977.3534
    K  =50%*95%*65%   <- as written in K137  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K137*H137   <- as written in L137  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2191961363
    M,R  =1/(1-L137)-1   <- as written in M137  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2807313673, R=0.1868677399
    N,S  =(1+M137)*$G137   <- as written in N137  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2698398532, S=0.2500635379
    O,T  =N137*$E137   <- as written in O137  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=116517.5502, T=107978.0858
    P  entered values: P=0.2  fmt 0%
    Q  =(H137-P137)*K137   <- as written in Q137  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1574461363
[138] A="UGA" | B="Uganda" | C="Nakaseke"
    D:E,G:H  entered values: D=1, E=179808.7, G=0.246717, H=0.71252
    F  =B138&C138   <- as written in F138  (pattern 1 of 9 in this row)
        values: F=UgandaNakaseke
    I  =G138   <- as written in I138  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.246717
    J  =I138*E138   <- as written in J138  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=44361.86304
    K  =50%*95%*65%   <- as written in K138  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K138*H138   <- as written in L138  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.21999055
    M,R  =1/(1-L138)-1   <- as written in M138  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2820357497, R=0.1879878509
    N,S  =(1+M138)*$G138   <- as written in N138  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3163000141, S=0.2930967986
    O,T  =N138*$E138   <- as written in O138  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=56873.49434, T=52701.35433
    P  entered values: P=0.2  fmt 0%
    Q  =(H138-P138)*K138   <- as written in Q138  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.15824055
[139] A="UGA" | B="Uganda" | C="Bundibugyo"
    D:E,G:H  entered values: D=1, E=353304.8, G=0.214809, H=0.713156
    F  =B139&C139   <- as written in F139  (pattern 1 of 9 in this row)
        values: F=UgandaBundibugyo
    I  =G139   <- as written in I139  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.214809
    J  =I139*E139   <- as written in J139  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=75893.05078
    K  =50%*95%*65%   <- as written in K139  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K139*H139   <- as written in L139  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.220186915
    M,R  =1/(1-L139)-1   <- as written in M139  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2823585796, R=0.1882650485
    N,S  =(1+M139)*$G139   <- as written in N139  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2754621641, S=0.2552500268
    O,T  =N139*$E139   <- as written in O139  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=97322.1048, T=90181.05967
    P  entered values: P=0.2  fmt 0%
    Q  =(H139-P139)*K139   <- as written in Q139  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.158436915
[140] A="UGA" | B="Uganda" | C="Mbarara"
    D:E,G:H  entered values: D=1, E=366326, G=0.136265, H=0.716627
    F  =B140&C140   <- as written in F140  (pattern 1 of 9 in this row)
        values: F=UgandaMbarara
    I  =G140   <- as written in I140  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.136265
    J  =I140*E140   <- as written in J140  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=49917.41239
    K  =50%*95%*65%   <- as written in K140  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K140*H140   <- as written in L140  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2212585863
    M,R  =1/(1-L140)-1   <- as written in M140  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2841233076, R=0.1897801496
    N,S  =(1+M140)*$G140   <- as written in N140  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1749810625, S=0.1621253921
    O,T  =N140*$E140   <- as written in O140  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=64100.11271, T=59390.74638
    P  entered values: P=0.2  fmt 0%
    Q  =(H140-P140)*K140   <- as written in Q140  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1595085863
[141] A="UGA" | B="Uganda" | C="Lyantonde"
    D:E,G:H  entered values: D=1, E=102188.3, G=0.174395, H=0.717356
    F  =B141&C141   <- as written in F141  (pattern 1 of 9 in this row)
        values: F=UgandaLyantonde
    I  =G141   <- as written in I141  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.174395
    J  =I141*E141   <- as written in J141  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=17821.12858
    K  =50%*95%*65%   <- as written in K141  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K141*H141   <- as written in L141  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.221483665
    M,R  =1/(1-L141)-1   <- as written in M141  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2844945636, R=0.1900988512
    N,S  =(1+M141)*$G141   <- as written in N141  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2240094294, S=0.2075472892
    O,T  =N141*$E141   <- as written in O141  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=22891.14278, T=21208.90465
    P  entered values: P=0.2  fmt 0%
    Q  =(H141-P141)*K141   <- as written in Q141  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.159733665
[142] A="UGA" | B="Uganda" | C="Kyegegwa"
    D:E,G:H  entered values: D=1, E=218514.1, G=0.275055, H=0.719132
    F  =B142&C142   <- as written in F142  (pattern 1 of 9 in this row)
        values: F=UgandaKyegegwa
    I  =G142   <- as written in I142  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.275055
    J  =I142*E142   <- as written in J142  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=60103.39578
    K  =50%*95%*65%   <- as written in K142  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K142*H142   <- as written in L142  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.222032005
    M,R  =1/(1-L142)-1   <- as written in M142  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2853999219, R=0.1908759916
    N,S  =(1+M142)*$G142   <- as written in N142  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3535556755, S=0.3275563959
    O,T  =N142*$E142   <- as written in O142  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=77256.90023, T=71575.69105
    P  entered values: P=0.2  fmt 0%
    Q  =(H142-P142)*K142   <- as written in Q142  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.160282005
[143] A="UGA" | B="Uganda" | C="Bukedea"
    D:E,G:H  entered values: D=1, E=200365.2, G=0.321634, H=0.72216
    F  =B143&C143   <- as written in F143  (pattern 1 of 9 in this row)
        values: F=UgandaBukedea
    I  =G143   <- as written in I143  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.321634
    J  =I143*E143   <- as written in J143  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=64444.26074
    K  =50%*95%*65%   <- as written in K143  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K143*H143   <- as written in L143  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2229669
    M,R  =1/(1-L143)-1   <- as written in M143  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2869464634, R=0.1922033241
    N,S  =(1+M143)*$G143   <- as written in N143  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4139257388, S=0.3834531239
    O,T  =N143*$E143   <- as written in O143  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=82936.31344, T=76830.66187
    P  entered values: P=0.2  fmt 0%
    Q  =(H143-P143)*K143   <- as written in Q143  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1612169
[144] A="UGA" | B="Uganda" | C="Ntungamo"
    D:E,G:H  entered values: D=1, E=665209.1, G=0.08664, H=0.724304
    F  =B144&C144   <- as written in F144  (pattern 1 of 9 in this row)
        values: F=UgandaNtungamo
    I  =G144   <- as written in I144  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.08664
    J  =I144*E144   <- as written in J144  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=57633.71642
    K  =50%*95%*65%   <- as written in K144  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K144*H144   <- as written in L144  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.22362886
    M,R  =1/(1-L144)-1   <- as written in M144  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.288043757, R=0.1931449432
    N,S  =(1+M144)*$G144   <- as written in N144  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1115961111, S=0.1033740779
    O,T  =N144*$E144   <- as written in O144  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=74234.74863, T=68765.37731
    P  entered values: P=0.2  fmt 0%
    Q  =(H144-P144)*K144   <- as written in Q144  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.16187886
[145] A="UGA" | B="Uganda" | C="Buhweju"
    D:E,G:H  entered values: D=1, E=137549, G=0.11643, H=0.731105
    F  =B145&C145   <- as written in F145  (pattern 1 of 9 in this row)
        values: F=UgandaBuhweju
    I  =G145   <- as written in I145  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.11643
    J  =I145*E145   <- as written in J145  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=16014.83007
    K  =50%*95%*65%   <- as written in K145  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K145*H145   <- as written in L145  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2257286688
    M,R  =1/(1-L145)-1   <- as written in M145  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2915369066, R=0.1961417282
    N,S  =(1+M145)*$G145   <- as written in N145  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.150373642, S=0.1392667814
    O,T  =N145*$E145   <- as written in O145  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=20683.74409, T=19156.00652
    P  entered values: P=0.2  fmt 0%
    Q  =(H145-P145)*K145   <- as written in Q145  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1639786688
[146] A="UGA" | B="Uganda" | C="Serere"
    D:E,G:H  entered values: D=1, E=384481.3, G=0.285099, H=0.731283
    F  =B146&C146   <- as written in F146  (pattern 1 of 9 in this row)
        values: F=UgandaSerere
    I  =G146   <- as written in I146  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.285099
    J  =I146*E146   <- as written in J146  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=109615.2341
    K  =50%*95%*65%   <- as written in K146  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K146*H146   <- as written in L146  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2257836263
    M,R  =1/(1-L146)-1   <- as written in M146  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2916285859, R=0.1962203641
    N,S  =(1+M146)*$G146   <- as written in N146  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3682420182, S=0.3410412296
    O,T  =N146*$E146   <- as written in O146  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=141582.1699, T=131123.9753
    P  entered values: P=0.2  fmt 0%
    Q  =(H146-P146)*K146   <- as written in Q146  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1640336263
[147] A="UGA" | B="Uganda" | C="Ntoroko"
    D:E,G:H  entered values: D=1, E=133511.2, G=0.214134, H=0.731486
    F  =B147&C147   <- as written in F147  (pattern 1 of 9 in this row)
        values: F=UgandaNtoroko
    I  =G147   <- as written in I147  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.214134
    J  =I147*E147   <- as written in J147  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=28589.2873
    K  =50%*95%*65%   <- as written in K147  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K147*H147   <- as written in L147  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2258463025
    M,R  =1/(1-L147)-1   <- as written in M147  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2917331574, R=0.196310057
    N,S  =(1+M147)*$G147   <- as written in N147  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2766039879, S=0.2561706577
    O,T  =N147*$E147   <- as written in O147  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=36929.73035, T=34201.65192
    P  entered values: P=0.2  fmt 0%
    Q  =(H147-P147)*K147   <- as written in Q147  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1640963025
[148] A="UGA" | B="Uganda" | C="Kagadi"
    D:E,G:H  entered values: D=1, E=542093.4, G=0.295674, H=0.736318
    F  =B148&C148   <- as written in F148  (pattern 1 of 9 in this row)
        values: F=UgandaKagadi
    I  =G148   <- as written in I148  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.295674
    J  =I148*E148   <- as written in J148  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=160282.924
    K  =50%*95%*65%   <- as written in K148  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K148*H148   <- as written in L148  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2273381825
    M,R  =1/(1-L148)-1   <- as written in M148  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2942272769, R=0.1984489901
    N,S  =(1+M148)*$G148   <- as written in N148  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3826693559, S=0.3543502067
    O,T  =N148*$E148   <- as written in O148  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=207442.5322, T=192090.9083
    P  entered values: P=0.2  fmt 0%
    Q  =(H148-P148)*K148   <- as written in Q148  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1655881825
[149] A="UGA" | B="Uganda" | C="Ngora"
    D:E,G:H  entered values: D=1, E=147458.3, G=0.278494, H=0.74247
    F  =B149&C149   <- as written in F149  (pattern 1 of 9 in this row)
        values: F=UgandaNgora
    I  =G149   <- as written in I149  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.278494
    J  =I149*E149   <- as written in J149  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=41066.2518
    K  =50%*95%*65%   <- as written in K149  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K149*H149   <- as written in L149  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2292376125
    M,R  =1/(1-L149)-1   <- as written in M149  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2974167087, R=0.2011833277
    N,S  =(1+M149)*$G149   <- as written in N149  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3613227689, S=0.3345223497
    O,T  =N149*$E149   <- as written in O149  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=53280.04125, T=49328.097
    P  entered values: P=0.2  fmt 0%
    Q  =(H149-P149)*K149   <- as written in Q149  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1674876125
[150] A="UGA" | B="Uganda" | C="Isingiro"
    D:E,G:H  entered values: D=1, E=187765.2, G=0.089552, H=0.743123
    F  =B150&C150   <- as written in F150  (pattern 1 of 9 in this row)
        values: F=UgandaIsingiro
    I  =G150   <- as written in I150  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.089552
    J  =I150*E150   <- as written in J150  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=16814.74919
    K  =50%*95%*65%   <- as written in K150  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K150*H150   <- as written in L150  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2294392263
    M,R  =1/(1-L150)-1   <- as written in M150  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.297756172, R=0.2014742949
    N,S  =(1+M150)*$G150   <- as written in N150  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1162166607, S=0.1075944261
    O,T  =N150*$E150   <- as written in O150  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=21821.44454, T=20202.48893
    P  entered values: P=0.2  fmt 0%
    Q  =(H150-P150)*K150   <- as written in Q150  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1676892263
[151] A="UGA" | B="Uganda" | C="Kumi"
    D:E,G:H  entered values: D=1, E=235934.9, G=0.297622, H=0.743216
    F  =B151&C151   <- as written in F151  (pattern 1 of 9 in this row)
        values: F=UgandaKumi
    I  =G151   <- as written in I151  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.297622
    J  =I151*E151   <- as written in J151  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=70219.41681
    K  =50%*95%*65%   <- as written in K151  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K151*H151   <- as written in L151  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.22946794
    M,R  =1/(1-L151)-1   <- as written in M151  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2978045326, R=0.2015157458
    N,S  =(1+M151)*$G151   <- as written in N151  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3862551806, S=0.3575975193
    O,T  =N151*$E151   <- as written in O151  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=91131.07741, T=84369.73495
    P  entered values: P=0.2  fmt 0%
    Q  =(H151-P151)*K151   <- as written in Q151  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.16771794
[152] A="UGA" | B="Uganda" | C="Zombo"
    D:E,G:H  entered values: D=1, E=272488.3, G=0.23542, H=0.743505
    F  =B152&C152   <- as written in F152  (pattern 1 of 9 in this row)
        values: F=UgandaZombo
    I  =G152   <- as written in I152  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.23542
    J  =I152*E152   <- as written in J152  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=64149.19559
    K  =50%*95%*65%   <- as written in K152  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K152*H152   <- as written in L152  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2295571688
    M,R  =1/(1-L152)-1   <- as written in M152  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2979548377, R=0.2016445738
    N,S  =(1+M152)*$G152   <- as written in N152  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3055645279, S=0.2828911656
    O,T  =N152*$E152   <- as written in O152  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=83262.75875, T=77084.53279
    P  entered values: P=0.2  fmt 0%
    Q  =(H152-P152)*K152   <- as written in Q152  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1678071688
[153] A="UGA" | B="Uganda" | C="Ibanda"
    D:E,G:H  entered values: D=1, E=117897.5, G=0.175978, H=0.745201
    F  =B153&C153   <- as written in F153  (pattern 1 of 9 in this row)
        values: F=UgandaIbanda
    I  =G153   <- as written in I153  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.175978
    J  =I153*E153   <- as written in J153  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=20747.36626
    K  =50%*95%*65%   <- as written in K153  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K153*H153   <- as written in L153  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2300808088
    M,R  =1/(1-L153)-1   <- as written in M153  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2988376071, R=0.2024011596
    N,S  =(1+M153)*$G153   <- as written in N153  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2285668444, S=0.2115961513
    O,T  =N153*$E153   <- as written in O153  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=26947.45954, T=24946.65724
    P  entered values: P=0.2  fmt 0%
    Q  =(H153-P153)*K153   <- as written in Q153  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1683308088
[154] A="UGA" | B="Uganda" | C="Kyenjojo"
    D:E,G:H  entered values: D=1, E=525861.6, G=0.256659, H=0.745311
    F  =B154&C154   <- as written in F154  (pattern 1 of 9 in this row)
        values: F=UgandaKyenjojo
    I  =G154   <- as written in I154  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.256659
    J  =I154*E154   <- as written in J154  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=134967.1124
    K  =50%*95%*65%   <- as written in K154  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K154*H154   <- as written in L154  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2301147713
    M,R  =1/(1-L154)-1   <- as written in M154  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2988949036, R=0.2024502636
    N,S  =(1+M154)*$G154   <- as written in N154  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3333730671, S=0.3086196822
    O,T  =N154*$E154   <- as written in O154  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=175308.0944, T=162291.2399
    P  entered values: P=0.2  fmt 0%
    Q  =(H154-P154)*K154   <- as written in Q154  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1683647713
[155] A="UGA" | B="Uganda" | C="Kibaale"
    D:E,G:H  entered values: D=1, E=154390.5, G=0.293322, H=0.745954
    F  =B155&C155   <- as written in F155  (pattern 1 of 9 in this row)
        values: F=UgandaKibaale
    I  =G155   <- as written in I155  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.293322
    J  =I155*E155   <- as written in J155  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=45286.13024
    K  =50%*95%*65%   <- as written in K155  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K155*H155   <- as written in L155  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2303132975
    M,R  =1/(1-L155)-1   <- as written in M155  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2992299292, R=0.2027373786
    N,S  =(1+M155)*$G155   <- as written in N155  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3810927213, S=0.3527893334
    O,T  =N155*$E155   <- as written in O155  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=58837.09579, T=54467.32157
    P  entered values: P=0.2  fmt 0%
    Q  =(H155-P155)*K155   <- as written in Q155  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1685632975
[156] A="UGA" | B="Uganda" | C="Kamwenge"
    D:E,G:H  entered values: D=1, E=456586.3, G=0.218938, H=0.752139
    F  =B156&C156   <- as written in F156  (pattern 1 of 9 in this row)
        values: F=UgandaKamwenge
    I  =G156   <- as written in I156  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.218938
    J  =I156*E156   <- as written in J156  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=99964.09135
    K  =50%*95%*65%   <- as written in K156  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K156*H156   <- as written in L156  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2322229163
    M,R  =1/(1-L156)-1   <- as written in M156  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.30246138, R=0.2055061487
    N,S  =(1+M156)*$G156   <- as written in N156  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2851582896, S=0.2639311052
    O,T  =N156*$E156   <- as written in O156  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=130199.3684, T=120507.3268
    P  entered values: P=0.2  fmt 0%
    Q  =(H156-P156)*K156   <- as written in Q156  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1704729163
[157] A="UGA" | B="Uganda" | C="Lira"
    D:E,G:H  entered values: D=1, E=383880.4, G=0.296486, H=0.753444
    F  =B157&C157   <- as written in F157  (pattern 1 of 9 in this row)
        values: F=UgandaLira
    I  =G157   <- as written in I157  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.296486
    J  =I157*E157   <- as written in J157  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=113815.1643
    K  =50%*95%*65%   <- as written in K157  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K157*H157   <- as written in L157  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.232625835
    M,R  =1/(1-L157)-1   <- as written in M157  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3031452525, R=0.206091973
    N,S  =(1+M157)*$G157   <- as written in N157  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3863643233, S=0.3575893847
    O,T  =N157*$E157   <- as written in O157  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=148317.691, T=137271.556
    P  entered values: P=0.2  fmt 0%
    Q  =(H157-P157)*K157   <- as written in Q157  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.170875835
[158] A="UGA" | B="Uganda" | C="Omoro"
    D:E,G:H  entered values: D=1, E=128198.6, G=0.326128, H=0.757588
    F  =B158&C158   <- as written in F158  (pattern 1 of 9 in this row)
        values: F=UgandaOmoro
    I  =G158   <- as written in I158  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.326128
    J  =I158*E158   <- as written in J158  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=41809.15302
    K  =50%*95%*65%   <- as written in K158  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K158*H158   <- as written in L158  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.233905295
    M,R  =1/(1-L158)-1   <- as written in M158  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3053216443, R=0.207956026
    N,S  =(1+M158)*$G158   <- as written in N158  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4257019372, S=0.3939482828
    O,T  =N158*$E158   <- as written in O158  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=54574.39237, T=50503.61833
    P  entered values: P=0.2  fmt 0%
    Q  =(H158-P158)*K158   <- as written in Q158  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.172155295
[159] A="UGA" | B="Uganda" | C="Abim"
    D:E,G:H  entered values: D=1, E=29742.76, G=0.209147, H=0.758335
    F  =B159&C159   <- as written in F159  (pattern 1 of 9 in this row)
        values: F=UgandaAbim
    I  =G159   <- as written in I159  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.209147
    J  =I159*E159   <- as written in J159  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=6220.609026
    K  =50%*95%*65%   <- as written in K159  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K159*H159   <- as written in L159  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2341359313
    M,R  =1/(1-L159)-1   <- as written in M159  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3057147356, R=0.2082926545
    N,S  =(1+M159)*$G159   <- as written in N159  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2730863198, S=0.2527107838
    O,T  =N159*$E159   <- as written in O159  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=8122.340869, T=7516.316192
    P  entered values: P=0.2  fmt 0%
    Q  =(H159-P159)*K159   <- as written in Q159  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1723859313
[160] A="UGA" | B="Uganda" | C="Kakumiro"
    D:E,G:H  entered values: D=1, E=245359.5, G=0.28054, H=0.760382
    F  =B160&C160   <- as written in F160  (pattern 1 of 9 in this row)
        values: F=UgandaKakumiro
    I  =G160   <- as written in I160  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.28054
    J  =I160*E160   <- as written in J160  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=68833.15413
    K  =50%*95%*65%   <- as written in K160  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K160*H160   <- as written in L160  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2347679425
    M,R  =1/(1-L160)-1   <- as written in M160  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3067931358, R=0.2092160778
    N,S  =(1+M160)*$G160   <- as written in N160  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3666077463, S=0.3392334785
    O,T  =N160*$E160   <- as written in O160  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=89950.69333, T=83234.15666
    P  entered values: P=0.2  fmt 0%
    Q  =(H160-P160)*K160   <- as written in Q160  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1730179425
[161] A="UGA" | B="Uganda" | C="Kyankwanzi"
    D:E,G:H  entered values: D=1, E=243967.6, G=0.281996, H=0.760954
    F  =B161&C161   <- as written in F161  (pattern 1 of 9 in this row)
        values: F=UgandaKyankwanzi
    I  =G161   <- as written in I161  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.281996
    J  =I161*E161   <- as written in J161  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=68797.88733
    K  =50%*95%*65%   <- as written in K161  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K161*H161   <- as written in L161  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2349445475
    M,R  =1/(1-L161)-1   <- as written in M161  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3070947952, R=0.2094743654
    N,S  =(1+M161)*$G161   <- as written in N161  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3685955039, S=0.3410669332
    O,T  =N161*$E161   <- as written in O161  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=89925.36045, T=83209.28112
    P  entered values: P=0.2  fmt 0%
    Q  =(H161-P161)*K161   <- as written in Q161  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1731945475
[162] A="UGA" | B="Uganda" | C="Nebbi"
    D:E,G:H  entered values: D=1, E=465050, G=0.230237, H=0.765005
    F  =B162&C162   <- as written in F162  (pattern 1 of 9 in this row)
        values: F=UgandaNebbi
    I  =G162   <- as written in I162  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.230237
    J  =I162*E162   <- as written in J162  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=107071.7169
    K  =50%*95%*65%   <- as written in K162  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K162*H162   <- as written in L162  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2361952938
    M,R  =1/(1-L162)-1   <- as written in M162  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3092351904, R=0.2113067643
    N,S  =(1+M162)*$G162   <- as written in N162  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3014343825, S=0.2788876355
    O,T  =N162*$E162   <- as written in O162  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=140182.0596, T=129696.6949
    P  entered values: P=0.2  fmt 0%
    Q  =(H162-P162)*K162   <- as written in Q162  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1744452938
[163] A="UGA" | B="Uganda" | C="Soroti"
    D:E,G:H  entered values: D=1, E=445146.3, G=0.259162, H=0.767406
    F  =B163&C163   <- as written in F163  (pattern 1 of 9 in this row)
        values: F=UgandaSoroti
    I  =G163   <- as written in I163  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.259162
    J  =I163*E163   <- as written in J163  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=115365.0054
    K  =50%*95%*65%   <- as written in K163  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K163*H163   <- as written in L163  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2369366025
    M,R  =1/(1-L163)-1   <- as written in M163  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3105070998, R=0.2123954376
    N,S  =(1+M163)*$G163   <- as written in N163  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.339633641, S=0.3142068264
    O,T  =N163*$E163   <- as written in O163  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=151186.6586, T=139868.0062
    P  entered values: P=0.2  fmt 0%
    Q  =(H163-P163)*K163   <- as written in Q163  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1751866025
[164] A="UGA" | B="Uganda" | C="Hoima"
    D:E,G:H  entered values: D=1, E=767905.5, G=0.262345, H=0.768732
    F  =B164&C164   <- as written in F164  (pattern 1 of 9 in this row)
        values: F=UgandaHoima
    I  =G164   <- as written in I164  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.262345
    J  =I164*E164   <- as written in J164  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=201456.1684
    K  =50%*95%*65%   <- as written in K164  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K164*H164   <- as written in L164  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.237346005
    M,R  =1/(1-L164)-1   <- as written in M164  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3112105969, R=0.2129975183
    N,S  =(1+M164)*$G164   <- as written in N164  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.343989544, S=0.3182238339
    O,T  =N164*$E164   <- as written in O164  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=264151.4628, T=244365.8323
    P  entered values: P=0.2  fmt 0%
    Q  =(H164-P164)*K164   <- as written in Q164  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.175596005
[165] A="UGA" | B="Uganda" | C="Oyam"
    D:E,G:H  entered values: D=1, E=309475.9, G=0.330685, H=0.770495
    F  =B165&C165   <- as written in F165  (pattern 1 of 9 in this row)
        values: F=UgandaOyam
    I  =G165   <- as written in I165  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.330685
    J  =I165*E165   <- as written in J165  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=102339.038
    K  =50%*95%*65%   <- as written in K165  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K165*H165   <- as written in L165  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2378903313
    M,R  =1/(1-L165)-1   <- as written in M165  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3121471108, R=0.2137989489
    N,S  =(1+M165)*$G165   <- as written in N165  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4339073674, S=0.4013851054
    O,T  =N165*$E165   <- as written in O165  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=134283.873, T=124219.0167
    P  entered values: P=0.2  fmt 0%
    Q  =(H165-P165)*K165   <- as written in Q165  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1761403313
[166] A="UGA" | B="Uganda" | C="Katakwi"
    D:E,G:H  entered values: D=1, E=99801.69, G=0.213682, H=0.770768
    F  =B166&C166   <- as written in F166  (pattern 1 of 9 in this row)
        values: F=UgandaKatakwi
    I  =G166   <- as written in I166  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.213682
    J  =I166*E166   <- as written in J166  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=21325.82472
    K  =50%*95%*65%   <- as written in K166  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K166*H166   <- as written in L166  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.23797462
    M,R  =1/(1-L166)-1   <- as written in M166  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3122922494, R=0.2139231449
    N,S  =(1+M166)*$G166   <- as written in N166  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2804132324, S=0.2593935255
    O,T  =N166*$E166   <- as written in O166  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=27985.71449, T=25887.91222
    P  entered values: P=0.2  fmt 0%
    Q  =(H166-P166)*K166   <- as written in Q166  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.17622462
[167] A="UGA" | B="Uganda" | C="Maracha"
    D:E,G:H  entered values: D=1, E=134264.1, G=0.236142, H=0.78287
    F  =B167&C167   <- as written in F167  (pattern 1 of 9 in this row)
        values: F=UgandaMaracha
    I  =G167   <- as written in I167  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.236142
    J  =I167*E167   <- as written in J167  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=31705.3931
    K  =50%*95%*65%   <- as written in K167  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K167*H167   <- as written in L167  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2417111125
    M,R  =1/(1-L167)-1   <- as written in M167  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.318758611, R=0.219454364
    N,S  =(1+M167)*$G167   <- as written in N167  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3114142959, S=0.2879643924
    O,T  =N167*$E167   <- as written in O167  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=41811.76017, T=38663.27998
    P  entered values: P=0.2  fmt 0%
    Q  =(H167-P167)*K167   <- as written in Q167  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1799611125
[168] A="UGA" | B="Uganda" | C="Kole"
    D:E,G:H  entered values: D=1, E=220728.6, G=0.322812, H=0.785313
    F  =B168&C168   <- as written in F168  (pattern 1 of 9 in this row)
        values: F=UgandaKole
    I  =G168   <- as written in I168  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.322812
    J  =I168*E168   <- as written in J168  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=71253.84082
    K  =50%*95%*65%   <- as written in K168  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K168*H168   <- as written in L168  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2424653888
    M,R  =1/(1-L168)-1   <- as written in M168  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3200716973, R=0.2205770574
    N,S  =(1+M168)*$G168   <- as written in N168  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4261349847, S=0.3940169211
    O,T  =N168*$E168   <- as written in O168  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=94060.17859, T=86970.80336
    P  entered values: P=0.2  fmt 0%
    Q  =(H168-P168)*K168   <- as written in Q168  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1807153888
[169] A="UGA" | B="Uganda" | C="Nakasongola"
    D:E,G:H  entered values: D=1, E=220330.7, G=0.258869, H=0.785854
    F  =B169&C169   <- as written in F169  (pattern 1 of 9 in this row)
        values: F=UgandaNakasongola
    I  =G169   <- as written in I169  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.258869
    J  =I169*E169   <- as written in J169  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=57036.78798
    K  =50%*95%*65%   <- as written in K169  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K169*H169   <- as written in L169  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2426324225
    M,R  =1/(1-L169)-1   <- as written in M169  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3203628327, R=0.2208259565
    N,S  =(1+M169)*$G169   <- as written in N169  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3418010061, S=0.3160339945
    O,T  =N169*$E169   <- as written in O169  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=75309.25494, T=69631.99124
    P  entered values: P=0.2  fmt 0%
    Q  =(H169-P169)*K169   <- as written in Q169  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1808824225
[170] A="UGA" | B="Uganda" | C="Buliisa"
    D:E,G:H  entered values: D=1, E=123869.6, G=0.240263, H=0.789615
    F  =B170&C170   <- as written in F170  (pattern 1 of 9 in this row)
        values: F=UgandaBuliisa
    I  =G170   <- as written in I170  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.240263
    J  =I170*E170   <- as written in J170  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=29761.2817
    K  =50%*95%*65%   <- as written in K170  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K170*H170   <- as written in L170  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2437936313
    M,R  =1/(1-L170)-1   <- as written in M170  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3223903439, R=0.2225590975
    N,S  =(1+M170)*$G170   <- as written in N170  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3177214712, S=0.2937357165
    O,T  =N170*$E170   <- as written in O170  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=39356.03155, T=36384.9257
    P  entered values: P=0.2  fmt 0%
    Q  =(H170-P170)*K170   <- as written in Q170  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1820436313
[171] A="UGA" | B="Uganda" | C="Amuria"
    D:E,G:H  entered values: D=1, E=158318.6, G=0.237812, H=0.792644
    F  =B171&C171   <- as written in F171  (pattern 1 of 9 in this row)
        values: F=UgandaAmuria
    I  =G171   <- as written in I171  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.237812
    J  =I171*E171   <- as written in J171  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=37650.0629
    K  =50%*95%*65%   <- as written in K171  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K171*H171   <- as written in L171  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.244728835
    M,R  =1/(1-L171)-1   <- as written in M171  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3240277748, R=0.2239585005
    N,S  =(1+M171)*$G171   <- as written in N171  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3148696932, S=0.2910720189
    O,T  =N171*$E171   <- as written in O171  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=49849.72901, T=46082.11454
    P  entered values: P=0.2  fmt 0%
    Q  =(H171-P171)*K171   <- as written in Q171  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.182978835
[172] A="UGA" | B="Uganda" | C="Nwoya"
    D:E,G:H  entered values: D=1, E=64115.15, G=0.307097, H=0.793025
    F  =B172&C172   <- as written in F172  (pattern 1 of 9 in this row)
        values: F=UgandaNwoya
    I  =G172   <- as written in I172  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.307097
    J  =I172*E172   <- as written in J172  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=19689.57022
    K  =50%*95%*65%   <- as written in K172  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K172*H172   <- as written in L172  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2448464688
    M,R  =1/(1-L172)-1   <- as written in M172  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3242340248, R=0.22413475
    N,S  =(1+M172)*$G172   <- as written in N172  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4066682963, S=0.3759281093
    O,T  =N172*$E172   <- as written in O172  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=26073.59882, T=24102.68712
    P  entered values: P=0.2  fmt 0%
    Q  =(H172-P172)*K172   <- as written in Q172  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1830964688
[173] A="UGA" | B="Uganda" | C="Arua"
    D:E,G:H  entered values: D=1, E=543180, G=0.222743, H=0.795987
    F  =B173&C173   <- as written in F173  (pattern 1 of 9 in this row)
        values: F=UgandaArua
    I  =G173   <- as written in I173  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.222743
    J  =I173*E173   <- as written in J173  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=120989.5427
    K  =50%*95%*65%   <- as written in K173  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K173*H173   <- as written in L173  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2457609863
    M,R  =1/(1-L173)-1   <- as written in M173  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3258396632, R=0.2255066957
    N,S  =(1+M173)*$G173   <- as written in N173  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2953215041, S=0.2729730379
    O,T  =N173*$E173   <- as written in O173  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=160412.7346, T=148273.4947
    P  entered values: P=0.2  fmt 0%
    Q  =(H173-P173)*K173   <- as written in Q173  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1840109863
[174] A="UGA" | B="Uganda" | C="Kitgum"
    D:E,G:H  entered values: D=1, E=343457.3, G=0.221977, H=0.798918
    F  =B174&C174   <- as written in F174  (pattern 1 of 9 in this row)
        values: F=UgandaKitgum
    I  =G174   <- as written in I174  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.221977
    J  =I174*E174   <- as written in J174  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=76239.62108
    K  =50%*95%*65%   <- as written in K174  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K174*H174   <- as written in L174  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2466659325
    M,R  =1/(1-L174)-1   <- as written in M174  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3274323347, R=0.2268673133
    N,S  =(1+M174)*$G174   <- as written in N174  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2946594474, S=0.2723363256
    O,T  =N174*$E174   <- as written in O174  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=101202.9382, T=93535.89908
    P  entered values: P=0.2  fmt 0%
    Q  =(H174-P174)*K174   <- as written in Q174  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1849159325
[175] A="UGA" | B="Uganda" | C="Amuru"
    D:E,G:H  entered values: D=1, E=155148.5, G=0.304291, H=0.799258
    F  =B175&C175   <- as written in F175  (pattern 1 of 9 in this row)
        values: F=UgandaAmuru
    I  =G175   <- as written in I175  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.304291
    J  =I175*E175   <- as written in J175  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=47210.29221
    K  =50%*95%*65%   <- as written in K175  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K175*H175   <- as written in L175  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2467709075
    M,R  =1/(1-L175)-1   <- as written in M175  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3276173344, R=0.2270253424
    N,S  =(1+M175)*$G175   <- as written in N175  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4039820063, S=0.3733727685
    O,T  =N175*$E175   <- as written in O175  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=62677.20231, T=57928.22497
    P  entered values: P=0.2  fmt 0%
    Q  =(H175-P175)*K175   <- as written in Q175  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1850209075
[176] A="UGA" | B="Uganda" | C="Alebtong"
    D:E,G:H  entered values: D=1, E=223261.8, G=0.274968, H=0.80138
    F  =B176&C176   <- as written in F176  (pattern 1 of 9 in this row)
        values: F=UgandaAlebtong
    I  =G176   <- as written in I176  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.274968
    J  =I176*E176   <- as written in J176  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=61389.85062
    K  =50%*95%*65%   <- as written in K176  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K176*H176   <- as written in L176  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.247426075
    M,R  =1/(1-L176)-1   <- as written in M176  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3287731169, R=0.2280125504
    N,S  =(1+M176)*$G176   <- as written in N176  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3653700864, S=0.337664155
    O,T  =N176*$E176   <- as written in O176  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=81573.18316, T=75387.50703
    P  entered values: P=0.2  fmt 0%
    Q  =(H176-P176)*K176   <- as written in Q176  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.185676075
[177] A="UGA" | B="Uganda" | C="Pader"
    D:E,G:H  entered values: D=1, E=316777.6, G=0.261496, H=0.802139
    F  =B177&C177   <- as written in F177  (pattern 1 of 9 in this row)
        values: F=UgandaPader
    I  =G177   <- as written in I177  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.261496
    J  =I177*E177   <- as written in J177  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=82836.07529
    K  =50%*95%*65%   <- as written in K177  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K177*H177   <- as written in L177  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2476604163
    M,R  =1/(1-L177)-1   <- as written in M177  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3291870076, R=0.2283660422
    N,S  =(1+M177)*$G177   <- as written in N177  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3475770857, S=0.3212128066
    O,T  =N177*$E177   <- as written in O177  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=110104.635, T=101753.022
    P  entered values: P=0.2  fmt 0%
    Q  =(H177-P177)*K177   <- as written in Q177  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1859104163
[178] A="UGA" | B="Uganda" | C="Lamwo"
    D:E,G:H  entered values: D=1, E=243731.5, G=0.238217, H=0.803463
    F  =B178&C178   <- as written in F178  (pattern 1 of 9 in this row)
        values: F=UgandaLamwo
    I  =G178   <- as written in I178  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.238217
    J  =I178*E178   <- as written in J178  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=58060.98674
    K  =50%*95%*65%   <- as written in K178  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K178*H178   <- as written in L178  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2480692013
    M,R  =1/(1-L178)-1   <- as written in M178  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3299096162, R=0.2289831609
    N,S  =(1+M178)*$G178   <- as written in N178  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3168070791, S=0.2927646816
    O,T  =N178*$E178   <- as written in O178  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=77215.86459, T=71355.975
    P  entered values: P=0.2  fmt 0%
    Q  =(H178-P178)*K178   <- as written in Q178  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1863192013
[179] A="UGA" | B="Uganda" | C="Kaberamaido"
    D:E,G:H  entered values: D=1, E=275024, G=0.27817, H=0.80406
    F  =B179&C179   <- as written in F179  (pattern 1 of 9 in this row)
        values: F=UgandaKaberamaido
    I  =G179   <- as written in I179  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.27817
    J  =I179*E179   <- as written in J179  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=76503.42608
    K  =50%*95%*65%   <- as written in K179  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K179*H179   <- as written in L179  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.248253525
    M,R  =1/(1-L179)-1   <- as written in M179  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3302357021, R=0.2292616265
    N,S  =(1+M179)*$G179   <- as written in N179  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3700316653, S=0.3419437066
    O,T  =N179*$E179   <- as written in O179  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=101767.5887, T=94042.72597
    P  entered values: P=0.2  fmt 0%
    Q  =(H179-P179)*K179   <- as written in Q179  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.186503525
[180] A="UGA" | B="Uganda" | C="Koboko"
    D:E,G:H  entered values: D=1, E=129860.1, G=0.239777, H=0.805699
    F  =B180&C180   <- as written in F180  (pattern 1 of 9 in this row)
        values: F=UgandaKoboko
    I  =G180   <- as written in I180  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.239777
    J  =I180*E180   <- as written in J180  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=31137.4652
    K  =50%*95%*65%   <- as written in K180  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K180*H180   <- as written in L180  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2487595663
    M,R  =1/(1-L180)-1   <- as written in M180  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.331131759, R=0.2300267734
    N,S  =(1+M180)*$G180   <- as written in N180  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3191747798, S=0.2949321296
    O,T  =N180*$E180   <- as written in O180  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=41448.06882, T=38299.91585
    P  entered values: P=0.2  fmt 0%
    Q  =(H180-P180)*K180   <- as written in Q180  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1870095663
[181] A="UGA" | B="Uganda" | C="Kiryandongo"
    D:E,G:H  entered values: D=1, E=372589.6, G=0.298083, H=0.809197
    F  =B181&C181   <- as written in F181  (pattern 1 of 9 in this row)
        values: F=UgandaKiryandongo
    I  =G181   <- as written in I181  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.298083
    J  =I181*E181   <- as written in J181  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=111062.6257
    K  =50%*95%*65%   <- as written in K181  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K181*H181   <- as written in L181  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2498395738
    M,R  =1/(1-L181)-1   <- as written in M181  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3330481921, R=0.2316629614
    N,S  =(1+M181)*$G181   <- as written in N181  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3973590042, S=0.3671377905
    O,T  =N181*$E181   <- as written in O181  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=148051.8324, T=136791.7225
    P  entered values: P=0.2  fmt 0%
    Q  =(H181-P181)*K181   <- as written in Q181  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1880895738
[182] A="UGA" | B="Uganda" | C="Amolatar"
    D:E,G:H  entered values: D=1, E=118989.5, G=0.283528, H=0.810568
    F  =B182&C182   <- as written in F182  (pattern 1 of 9 in this row)
        values: F=UgandaAmolatar
    I  =G182   <- as written in I182  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.283528
    J  =I182*E182   <- as written in J182  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=33736.85496
    K  =50%*95%*65%   <- as written in K182  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K182*H182   <- as written in L182  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.25026287
    M,R  =1/(1-L182)-1   <- as written in M182  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3338008216, R=0.2323054341
    N,S  =(1+M182)*$G182   <- as written in N182  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3781698794, S=0.3493930951
    O,T  =N182*$E182   <- as written in O182  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=44998.24486, T=41574.10969
    P  entered values: P=0.2  fmt 0%
    Q  =(H182-P182)*K182   <- as written in Q182  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.18851287
[183] A="UGA" | B="Uganda" | C="Otuke"
    D:E,G:H  entered values: D=1, E=77157.33, G=0.238882, H=0.812394
    F  =B183&C183   <- as written in F183  (pattern 1 of 9 in this row)
        values: F=UgandaOtuke
    I  =G183   <- as written in I183  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.238882
    J  =I183*E183   <- as written in J183  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=18431.49731
    K  =50%*95%*65%   <- as written in K183  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K183*H183   <- as written in L183  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2508266475
    M,R  =1/(1-L183)-1   <- as written in M183  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3348045505, R=0.2331621687
    N,S  =(1+M183)*$G183   <- as written in N183  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3188607806, S=0.2945802452
    O,T  =N183*$E183   <- as written in O183  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=24602.44647, T=22729.02519
    P  entered values: P=0.2  fmt 0%
    Q  =(H183-P183)*K183   <- as written in Q183  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1890766475
[184] A="UGA" | B="Uganda" | C="Dokolo"
    D:E,G:H  entered values: D=1, E=186369.9, G=0.271003, H=0.812432
    F  =B184&C184   <- as written in F184  (pattern 1 of 9 in this row)
        values: F=UgandaDokolo
    I  =G184   <- as written in I184  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.271003
    J  =I184*E184   <- as written in J184  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=50506.80201
    K  =50%*95%*65%   <- as written in K184  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K184*H184   <- as written in L184  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.25083838
    M,R  =1/(1-L184)-1   <- as written in M184  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3348254546, R=0.2331800104
    N,S  =(1+M184)*$G184   <- as written in N184  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3617417027, S=0.3341954824
    O,T  =N184*$E184   <- as written in O184  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=67417.76495, T=62283.97863
    P  entered values: P=0.2  fmt 0%
    Q  =(H184-P184)*K184   <- as written in Q184  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.18908838
[185] A="UGA" | B="Uganda" | C="Masindi"
    D:E,G:H  entered values: D=1, E=419078.7, G=0.255058, H=0.813347
    F  =B185&C185   <- as written in F185  (pattern 1 of 9 in this row)
        values: F=UgandaMasindi
    I  =G185   <- as written in I185  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.255058
    J  =I185*E185   <- as written in J185  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=106889.3751
    K  =50%*95%*65%   <- as written in K185  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K185*H185   <- as written in L185  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2511208863
    M,R  =1/(1-L185)-1   <- as written in M185  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3353290026, R=0.2336097767
    N,S  =(1+M185)*$G185   <- as written in N185  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3405863447, S=0.3146420424
    O,T  =N185*$E185   <- as written in O185  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=142732.4826, T=131859.7781
    P  entered values: P=0.2  fmt 0%
    Q  =(H185-P185)*K185   <- as written in Q185  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1893708863
[186] A="UGA" | B="Uganda" | C="Agago"
    D:E,G:H  entered values: D=1, E=406659.3, G=0.221143, H=0.82225
    F  =B186&C186   <- as written in F186  (pattern 1 of 9 in this row)
        values: F=UgandaAgago
    I  =G186   <- as written in I186  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.221143
    J  =I186*E186   <- as written in J186  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=89929.85758
    K  =50%*95%*65%   <- as written in K186  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K186*H186   <- as written in L186  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2538696875
    M,R  =1/(1-L186)-1   <- as written in M186  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3402484569, R=0.2378071164
    N,S  =(1+M186)*$G186   <- as written in N186  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2963865645, S=0.2737323791
    O,T  =N186*$E186   <- as written in O186  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=120528.3529, T=111315.8177
    P  entered values: P=0.2  fmt 0%
    Q  =(H186-P186)*K186   <- as written in Q186  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1921196875
[187] A="UGA" | B="Uganda" | C="Apac"
    D:E,G:H  entered values: D=1, E=283131, G=0.316998, H=0.828915
    F  =B187&C187   <- as written in F187  (pattern 1 of 9 in this row)
        values: F=UgandaApac
    I  =G187   <- as written in I187  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.316998
    J  =I187*E187   <- as written in J187  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=89751.96074
    K  =50%*95%*65%   <- as written in K187  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K187*H187   <- as written in L187  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2559275063
    M,R  =1/(1-L187)-1   <- as written in M187  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3439550694, R=0.2409680888
    N,S  =(1+M187)*$G187   <- as written in N187  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4260310691, S=0.3933844022
    O,T  =N187*$E187   <- as written in O187  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=120622.6026, T=111379.3192
    P  entered values: P=0.2  fmt 0%
    Q  =(H187-P187)*K187   <- as written in Q187  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1941775063
[188] A="UGA" | B="Uganda" | C="Yumbe"
    D:E,G:H  entered values: D=1, E=728862.3, G=0.235695, H=0.856585
    F  =B188&C188   <- as written in F188  (pattern 1 of 9 in this row)
        values: F=UgandaYumbe
    I  =G188   <- as written in I188  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.235695
    J  =I188*E188   <- as written in J188  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=171789.1998
    K  =50%*95%*65%   <- as written in K188  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K188*H188   <- as written in L188  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2644706188
    M,R  =1/(1-L188)-1   <- as written in M188  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3595649956, R=0.2542654727
    N,S  =(1+M188)*$G188   <- as written in N188  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3204426716, S=0.2956241006
    O,T  =N188*$E188   <- as written in O188  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=233558.5827, T=215469.2619
    P  entered values: P=0.2  fmt 0%
    Q  =(H188-P188)*K188   <- as written in Q188  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2027206188
[189] A="UGA" | B="Uganda" | C="Adjumani"
    D:E,G:H  entered values: D=1, E=503764.6, G=0.223892, H=0.866788
    F  =B189&C189   <- as written in F189  (pattern 1 of 9 in this row)
        values: F=UgandaAdjumani
    I  =G189   <- as written in I189  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.223892
    J  =I189*E189   <- as written in J189  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=112788.8638
    K  =50%*95%*65%   <- as written in K189  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K189*H189   <- as written in L189  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.267620795
    M,R  =1/(1-L189)-1   <- as written in M189  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3654128806, R=0.2592409317
    N,S  =(1+M189)*$G189   <- as written in N189  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.3057050207, S=0.2819339707
    O,T  =N189*$E189   <- as written in O189  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=154003.3675, T=142028.354
    P  entered values: P=0.2  fmt 0%
    Q  =(H189-P189)*K189   <- as written in Q189  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.205870795
[190] A="UGA" | B="Uganda" | C="Moyo"
    D:E,G:H  entered values: D=1, E=552811.3, G=0.202429, H=0.880228
    F  =B190&C190   <- as written in F190  (pattern 1 of 9 in this row)
        values: F=UgandaMoyo
    I  =G190   <- as written in I190  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.202429
    J  =I190*E190   <- as written in J190  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=111905.0386
    K  =50%*95%*65%   <- as written in K190  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K190*H190   <- as written in L190  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.271770395
    M,R  =1/(1-L190)-1   <- as written in M190  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3731932802, R=0.2658554647
    N,S  =(1+M190)*$G190   <- as written in N190  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2779741425, S=0.2562458559
    O,T  =N190*$E190   <- as written in O190  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=153667.2471, T=141655.6047
    P  entered values: P=0.2  fmt 0%
    Q  =(H190-P190)*K190   <- as written in Q190  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.210020395
[191] A="ZMB" | B="Zambia" | C="Lusaka"
    D:E,G:H  entered values: D=1, E=2581454, G=0.107438, H=0.463444
    F  =B191&C191   <- as written in F191  (pattern 1 of 9 in this row)
        values: F=ZambiaLusaka
    I  =G191   <- as written in I191  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.107438
    J  =I191*E191   <- as written in J191  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=277346.2549
    K  =50%*95%*65%   <- as written in K191  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K191*H191   <- as written in L191  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.143088335
    M,R  =1/(1-L191)-1   <- as written in M191  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.1669814298, R=0.08854003394
    N,S  =(1+M191)*$G191   <- as written in N191  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1253781509, S=0.1169505642
    O,T  =N191*$E191   <- as written in O191  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=323657.929, T=301902.5017
    P  entered values: P=0.2  fmt 0%
    Q  =(H191-P191)*K191   <- as written in Q191  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.081338335
[192] A="ZMB" | B="Zambia" | C="Southern"
    D:E,G:H  entered values: D=1, E=1896322, G=0.080535, H=0.517033
    F  =B192&C192   <- as written in F192  (pattern 1 of 9 in this row)
        values: F=ZambiaSouthern
    I  =G192   <- as written in I192  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.080535
    J  =I192*E192   <- as written in J192  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=152720.2923
    K  =50%*95%*65%   <- as written in K192  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K192*H192   <- as written in L192  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1596339388
    M,R  =1/(1-L192)-1   <- as written in M192  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.1899576222, R=0.1085048177
    N,S  =(1+M192)*$G192   <- as written in N192  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.0958332371, S=0.08927343549
    O,T  =N192*$E192   <- as written in O192  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=181730.6758, T=169291.1797
    P  entered values: P=0.2  fmt 0%
    Q  =(H192-P192)*K192   <- as written in Q192  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.09788393875
[193] A="ZMB" | B="Zambia" | C="Western"
    D:E,G:H  entered values: D=1, E=1031153, G=0.201016, H=0.571781
    F  =B193&C193   <- as written in F193  (pattern 1 of 9 in this row)
        values: F=ZambiaWestern
    I  =G193   <- as written in I193  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.201016
    J  =I193*E193   <- as written in J193  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=207278.2514
    K  =50%*95%*65%   <- as written in K193  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K193*H193   <- as written in L193  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.1765373838
    M,R  =1/(1-L193)-1   <- as written in M193  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2143842116, R=0.1296721055
    N,S  =(1+M193)*$G193   <- as written in N193  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2441106567, S=0.227082168
    O,T  =N193*$E193   <- as written in O193  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=251715.436, T=234156.4587
    P  entered values: P=0.2  fmt 0%
    Q  =(H193-P193)*K193   <- as written in Q193  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1147873838
[194] A="ZMB" | B="Zambia" | C="Central"
    D:E,G:H  entered values: D=1, E=1637359, G=0.183715, H=0.671374
    F  =B194&C194   <- as written in F194  (pattern 1 of 9 in this row)
        values: F=ZambiaCentral
    I  =G194   <- as written in I194  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.183715
    J  =I194*E194   <- as written in J194  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=300807.4087
    K  =50%*95%*65%   <- as written in K194  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K194*H194   <- as written in L194  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2072867225
    M,R  =1/(1-L194)-1   <- as written in M194  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2614901609, R=0.1703253099
    N,S  =(1+M194)*$G194   <- as written in N194  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2317546649, S=0.2150063143
    O,T  =N194*$E194   <- as written in O194  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=379465.5864, T=352042.5238
    P  entered values: P=0.2  fmt 0%
    Q  =(H194-P194)*K194   <- as written in Q194  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1455367225
[195] A="ZMB" | B="Zambia" | C="Copperbelt"
    D:E,G:H  entered values: D=1, E=2420984, G=0.120372, H=0.689369
    F  =B195&C195   <- as written in F195  (pattern 1 of 9 in this row)
        values: F=ZambiaCopperbelt
    I  =G195   <- as written in I195  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.120372
    J  =I195*E195   <- as written in J195  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=291418.686
    K  =50%*95%*65%   <- as written in K195  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K195*H195   <- as written in L195  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2128426788
    M,R  =1/(1-L195)-1   <- as written in M195  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2703940788, R=0.177984893
    N,S  =(1+M195)*$G195   <- as written in N195  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.1529198761, S=0.1417963975
    O,T  =N195*$E195   <- as written in O195  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=370216.5732, T=343286.8097
    P  entered values: P=0.2  fmt 0%
    Q  =(H195-P195)*K195   <- as written in Q195  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1510926788
[196] A="ZMB" | B="Zambia" | C="North-Western"
    D:E,G:H  entered values: D=1, E=815776, G=0.215785, H=0.699822
    F  =B196&C196   <- as written in F196  (pattern 1 of 9 in this row)
        values: F=ZambiaNorth-Western
    I  =G196   <- as written in I196  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.215785
    J  =I196*E196   <- as written in J196  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=176032.2242
    K  =50%*95%*65%   <- as written in K196  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K196*H196   <- as written in L196  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2160700425
    M,R  =1/(1-L196)-1   <- as written in M196  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.2756241682, R=0.1824804303
    N,S  =(1+M196)*$G196   <- as written in N196  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2752605611, S=0.2551615396
    O,T  =N196*$E196   <- as written in O196  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=224550.9595, T=208154.6602
    P  entered values: P=0.2  fmt 0%
    Q  =(H196-P196)*K196   <- as written in Q196  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1543200425
[197] A="ZMB" | B="Zambia" | C="Muchinga"
    D:E,G:H  entered values: D=1, E=855924.1, G=0.226965, H=0.813159
    F  =B197&C197   <- as written in F197  (pattern 1 of 9 in this row)
        values: F=ZambiaMuchinga
    I  =G197   <- as written in I197  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.226965
    J  =I197*E197   <- as written in J197  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=194264.8134
    K  =50%*95%*65%   <- as written in K197  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K197*H197   <- as written in L197  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2510628413
    M,R  =1/(1-L197)-1   <- as written in M197  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3352255103, R=0.2335214505
    N,S  =(1+M197)*$G197   <- as written in N197  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.303049458, S=0.279966196
    O,T  =N197*$E197   <- as written in O197  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=259387.3346, T=239629.8144
    P  entered values: P=0.2  fmt 0%
    Q  =(H197-P197)*K197   <- as written in Q197  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1893128413
[198] A="ZMB" | B="Zambia" | C="Northern"
    D:E,G:H  entered values: D=1, E=1306940, G=0.220097, H=0.818697
    F  =B198&C198   <- as written in F198  (pattern 1 of 9 in this row)
        values: F=ZambiaNorthern
    I  =G198   <- as written in I198  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.220097
    J  =I198*E198   <- as written in J198  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=287653.5732
    K  =50%*95%*65%   <- as written in K198  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K198*H198   <- as written in L198  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2527726988
    M,R  =1/(1-L198)-1   <- as written in M198  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.3382808662, R=0.2361286262
    N,S  =(1+M198)*$G198   <- as written in N198  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.2945516038, S=0.2720682022
    O,T  =N198*$E198   <- as written in O198  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=384961.2731, T=355576.8162
    P  entered values: P=0.2  fmt 0%
    Q  =(H198-P198)*K198   <- as written in Q198  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.1910226988
[199] A="ZMB" | B="Zambia" | C="Eastern"
    D:E,G:H  entered values: D=1, E=1862348, G=0.297984, H=0.93651
    F  =B199&C199   <- as written in F199  (pattern 1 of 9 in this row)
        values: F=ZambiaEastern
    I  =G199   <- as written in I199  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.297984
    J  =I199*E199   <- as written in J199  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=554949.9064
    K  =50%*95%*65%   <- as written in K199  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K199*H199   <- as written in L199  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2891474625
    M,R  =1/(1-L199)-1   <- as written in M199  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4067615254, R=0.2943265799
    N,S  =(1+M199)*$G199   <- as written in N199  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.4191924264, S=0.3856886116
    O,T  =N199*$E199   <- as written in O199  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=780682.1769, T=718286.4144
    P  entered values: P=0.2  fmt 0%
    Q  =(H199-P199)*K199   <- as written in Q199  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2273974625
[200] A="ZMB" | B="Zambia" | C="Luapula"
    D:E,G:H  entered values: D=1, E=1125462, G=0.33339, H=0.945006
    F  =B200&C200   <- as written in F200  (pattern 1 of 9 in this row)
        values: F=ZambiaLuapula
    I  =G200   <- as written in I200  (pattern 2 of 9 in this row)  fmt #,##0.00
        values: I=0.33339
    J  =I200*E200   <- as written in J200  (pattern 3 of 9 in this row)  fmt #,##0
        values: J=375217.7762
    K  =50%*95%*65%   <- as written in K200  (pattern 4 of 9 in this row)  fmt 0%
        values: K=0.30875
    L  =K200*H200   <- as written in L200  (pattern 5 of 9 in this row)  fmt 0%
        values: L=0.2917706025
    M,R  =1/(1-L200)-1   <- as written in M200  (pattern 6 of 9 in this row)  fmt 0%
        values: M=0.4119718887, R=0.2987360483
    N,S  =(1+M200)*$G200   <- as written in N200  (pattern 7 of 9 in this row)  fmt 0.00
        values: N=0.470737308, S=0.4329856112
    O,T  =N200*$E200   <- as written in O200  (pattern 8 of 9 in this row)  fmt #,##0
        values: O=529796.9521, T=487308.8519
    P  entered values: P=0.2  fmt 0%
    Q  =(H200-P200)*K200   <- as written in Q200  (pattern 9 of 9 in this row)  fmt 0%
        values: Q=0.2300206025
```
