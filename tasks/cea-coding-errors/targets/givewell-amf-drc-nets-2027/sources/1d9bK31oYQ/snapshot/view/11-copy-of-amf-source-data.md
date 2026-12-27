# Copy of AMF Source Data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Note: AMF shared this data with GiveWell in December 2023."
[2] B="DRC 2024-26 - Malaria data by health zone and weighted averages by priority level"
[3] T="Metrics vs national average" | X="Metrics vs highest priority category"
[4] B="Zones sanitaires (adm2)" | C="Provinces (adm1)" | D="Population 2024" | E="Prevalence 2018 (GBD estimates) modelisée par MAP" | F="Incidence ajustée pour les tests et le rapportage (/1,000)" | G="Taux de mortalité liée au paludisme (/100,000)" | H="AMF score* = PREV*INC*MORT" | I="Risque de transmission (composite incidence, prévalence, mortalité)" | J="Priorité" | K="Rank in DRC" | L="Comment" | N="Weighted averages" | O="Prevalence" | P="Incidence (/1,000)" | Q="Mortality (/100,000)" | R="AMF score" | T="Prev as % of national average" | U="Incidence as % of national average" | V="Mortality as % of national average" | X="Prev as % of 1a" | Y="Incidence as % of national average" | Z="Mortality as % of national average"
[5] B="tp Yahisuli Zone de Santé" | C="Tshopo" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=122115  fmt #,##0
    E  entered values: E=0.532941626  fmt 0%
    F:G  entered values: F=425.7, G=75.21125514  fmt 0
    H  =F5*E5*G5   <- as written in H5  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=17063.42191
    K  =RANK(H5,$H$5:$H$523)   <- as written in K5  (pattern 2 of 2 in this row)
        values: K=1
[6] B="hu Isiro Zone de Santé" | C="Haut-Uele" | I="1) Élevé 1" | J="Priorité 1a" | N="BEING FUNDED"
    D  entered values: D=296544  fmt #,##0
    E  entered values: E=0.4449747098  fmt 0%
    F:G  entered values: F=363.7, G=90.09292802  fmt 0
    H  =F6*E6*G6   <- as written in H6  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=14580.39639
    K  =RANK(H6,$H$5:$H$523)   <- as written in K6  (pattern 2 of 2 in this row)
        values: K=2
[7] B="kc Mbanza Ngungu Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a" | N="Priorité 1a"
    D  entered values: D=293751  fmt #,##0
    E  entered values: E=0.3234750205  fmt 0%
    F:G  entered values: F=444.6, G=100.2023316  fmt 0
    H  =F7*E7*G7   <- as written in H7  (pattern 1 of 9 in this row)  fmt #,##0
        values: H=14410.79814
    K  =RANK(H7,$H$5:$H$523)   <- as written in K7  (pattern 2 of 9 in this row)
        values: K=3
    O:R  =SUMPRODUCT(E$5:E$214,$D$5:$D$214)/SUM($D$5:$D$214)   <- as written in O7  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.3877907704, P=286.4175663, Q=31.14298739, R=3320.0219
    T  =O7/$O$17   <- as written in T7  (pattern 4 of 9 in this row)  fmt 0%
        values: T=1.257012255
    U  =P7/$P$17   <- as written in U7  (pattern 5 of 9 in this row)  fmt 0%
        values: U=1.281121465
    V  =Q7/$Q$17   <- as written in V7  (pattern 6 of 9 in this row)  fmt 0%
        values: V=1.972318629
    X  =O7/$O$7   <- as written in X7  (pattern 7 of 9 in this row)  fmt 0%
        values: X=1
    Y  =P7/$P$7   <- as written in Y7  (pattern 8 of 9 in this row)  fmt 0%
        values: Y=1
    Z  =Q7/$Q$7   <- as written in Z7  (pattern 9 of 9 in this row)  fmt 0%
        values: Z=1
    L:M,S,W  EMPTY (no value, no formula)
[8] B="hu Dungu Zone de Santé" | C="Haut-Uele" | I="1) Élevé 1" | J="Priorité 1a" | N="Priorité 1b"
    D  entered values: D=171736  fmt #,##0
    E  entered values: E=0.5463008143  fmt 0%
    F:G  entered values: F=348.3, G=70.59654077  fmt 0
    H  =F8*E8*G8   <- as written in H8  (pattern 1 of 9 in this row)  fmt #,##0
        values: H=13432.86789
    K  =RANK(H8,$H$5:$H$523)   <- as written in K8  (pattern 2 of 9 in this row)
        values: K=4
    O:R  =SUMPRODUCT(E$215:E$299,$D$215:$D$299)/SUM($D$215:$D$299)   <- as written in O8  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.3736658629, P=240.5546428, Q=11.76620765, R=916.1992364
    T  =O8/$O$17   <- as written in T8  (pattern 4 of 9 in this row)  fmt 0%
        values: T=1.211226787
    U  =P8/$P$17   <- as written in U8  (pattern 5 of 9 in this row)  fmt 0%
        values: U=1.075980501
    V  =Q8/$Q$17   <- as written in V8  (pattern 6 of 9 in this row)  fmt 0%
        values: V=0.7451664882
    X  =O8/$O$7   <- as written in X8  (pattern 7 of 9 in this row)  fmt 0%
        values: X=0.9635759576
    Y  =P8/$P$7   <- as written in Y8  (pattern 8 of 9 in this row)  fmt 0%
        values: Y=0.8398739154
    Z  =Q8/$Q$7   <- as written in Z8  (pattern 9 of 9 in this row)  fmt 0%
        values: Z=0.377812427
    L:M,S,W  EMPTY (no value, no formula)
[9] B="mn Lusangi Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a" | N="Priorité 2a"
    D  entered values: D=216139  fmt #,##0
    E  entered values: E=0.3686643565  fmt 0%
    F:G  entered values: F=244.8, G=146.1760643  fmt 0
    H  =F9*E9*G9   <- as written in H9  (pattern 1 of 9 in this row)  fmt #,##0
        values: H=13192.24866
    K  =RANK(H9,$H$5:$H$523)   <- as written in K9  (pattern 2 of 9 in this row)
        values: K=5
    O:R  =SUMPRODUCT(E$300:E$345,$D$300:$D$345)/SUM($D$300:$D$345)   <- as written in O9  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.4874087305, P=215.2526573, Q=4.061700559, R=380.0890899
    T  =O9/$O$17   <- as written in T9  (pattern 4 of 9 in this row)  fmt 0%
        values: T=1.579920911
    U  =P9/$P$17   <- as written in U9  (pattern 5 of 9 in this row)  fmt 0%
        values: U=0.9628068669
    V  =Q9/$Q$17   <- as written in V9  (pattern 6 of 9 in this row)  fmt 0%
        values: V=0.2572318313
    X  =O9/$O$7   <- as written in X9  (pattern 7 of 9 in this row)  fmt 0%
        values: X=1.256885846
    Y  =P9/$P$7   <- as written in Y9  (pattern 8 of 9 in this row)  fmt 0%
        values: Y=0.7515344122
    Z  =Q9/$Q$7   <- as written in Z9  (pattern 9 of 9 in this row)  fmt 0%
        values: Z=0.1304210321
    L:M,S,W  EMPTY (no value, no formula)
[10] B="tu Befale Zone de Santé" | C="Tshuapa" | I="1) Élevé 1" | J="Priorité 1a" | N="Priorité 2b"
    D  entered values: D=217733  fmt #,##0
    E  entered values: E=0.5046267151  fmt 0%
    F:G  entered values: F=188, G=136.4894531  fmt 0
    H  =F10*E10*G10   <- as written in H10  (pattern 1 of 9 in this row)  fmt #,##0
        values: H=12948.73018
    K  =RANK(H10,$H$5:$H$523)   <- as written in K10  (pattern 2 of 9 in this row)
        values: K=6
    O:R  =SUMPRODUCT(E$345:E$378,$D$345:$D$378)/SUM($D$345:$D$378)   <- as written in O10  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.3184836953, P=200.4369662, Q=7.36201259, R=384.9159253
    T  =O10/$O$17   <- as written in T10  (pattern 4 of 9 in this row)  fmt 0%
        values: T=1.032355431
    U  =P10/$P$17   <- as written in U10  (pattern 5 of 9 in this row)  fmt 0%
        values: U=0.8965375379
    V  =Q10/$Q$17   <- as written in V10  (pattern 6 of 9 in this row)  fmt 0%
        values: V=0.4662441145
    X  =O10/$O$7   <- as written in X10  (pattern 7 of 9 in this row)  fmt 0%
        values: X=0.8212771413
    Y  =P10/$P$7   <- as written in Y10  (pattern 8 of 9 in this row)  fmt 0%
        values: Y=0.6998068197
    Z  =Q10/$Q$7   <- as written in Z10  (pattern 9 of 9 in this row)  fmt 0%
        values: Z=0.236393911
    L:M,S,W  EMPTY (no value, no formula)
[11] B="nu Businga Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=167502  fmt #,##0
    E  entered values: E=0.4614408552  fmt 0%
    F:G  entered values: F=470.6, G=57.91926736  fmt 0
    H  =F11*E11*G11   <- as written in H11  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=12577.40443
    K  =RANK(H11,$H$5:$H$523)   <- as written in K11  (pattern 2 of 2 in this row)
        values: K=7
[12] B="kc Kangu Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a" | N="NOT BEING FUNDED"
    D  entered values: D=139292  fmt #,##0
    E  entered values: E=0.3456719907  fmt 0%
    F:G  entered values: F=313.1, G=115.8640754  fmt 0
    H  =F12*E12*G12   <- as written in H12  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=12539.95732
    K  =RANK(H12,$H$5:$H$523)   <- as written in K12  (pattern 2 of 2 in this row)
        values: K=8
[13] B="kc Kinkonzi Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a" | N="Priorité 3a"
    D  entered values: D=78298  fmt #,##0
    E  entered values: E=0.2896708773  fmt 0%
    F:G  entered values: F=360.8, G=113.1193901  fmt 0
    H  =F13*E13*G13   <- as written in H13  (pattern 1 of 9 in this row)  fmt #,##0
        values: H=11822.47539
    K  =RANK(H13,$H$5:$H$523)   <- as written in K13  (pattern 2 of 9 in this row)
        values: K=9
    O:R  =SUMPRODUCT(E$379:E$421,$D$379:$D$421)/SUM($D$379:$D$421)   <- as written in O13  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.2196615006, P=203.7725186, Q=6.660754506, R=224.3642317
    T  =O13/$O$17   <- as written in T13  (pattern 4 of 9 in this row)  fmt 0%
        values: T=0.7120262246
    U  =P13/$P$17   <- as written in U13  (pattern 5 of 9 in this row)  fmt 0%
        values: U=0.911457181
    V  =Q13/$Q$17   <- as written in V13  (pattern 6 of 9 in this row)  fmt 0%
        values: V=0.4218326916
    X  =O13/$O$7   <- as written in X13  (pattern 7 of 9 in this row)  fmt 0%
        values: X=0.5664433437
    Y  =P13/$P$7   <- as written in Y13  (pattern 8 of 9 in this row)  fmt 0%
        values: Y=0.7114525875
    Z  =Q13/$Q$7   <- as written in Z13  (pattern 9 of 9 in this row)  fmt 0%
        values: Z=0.2138765437
    L:M,S,W  EMPTY (no value, no formula)
[14] B="su Zongo Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a" | N="Priorité 3c"
    D  entered values: D=109814  fmt #,##0
    E  entered values: E=0.5868750206  fmt 0%
    F:G  entered values: F=561.1, G=34.61332718  fmt 0
    H  =F14*E14*G14   <- as written in H14  (pattern 1 of 9 in this row)  fmt #,##0
        values: H=11398.01544
    K  =RANK(H14,$H$5:$H$523)   <- as written in K14  (pattern 2 of 9 in this row)
        values: K=10
    O:R  =SUMPRODUCT(E$422:E$426,$D$422:$D$426)/SUM($D$422:$D$426)   <- as written in O14  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.2623642879, P=90.50532532, Q=2.68695416, R=78.15897635
    T  =O14/$O$17   <- as written in T14  (pattern 4 of 9 in this row)  fmt 0%
        values: T=0.8504460401
    U  =P14/$P$17   <- as written in U14  (pattern 5 of 9 in this row)  fmt 0%
        values: U=0.4048226387
    V  =Q14/$Q$17   <- as written in V14  (pattern 6 of 9 in this row)  fmt 0%
        values: V=0.1701676746
    X  =O14/$O$7   <- as written in X14  (pattern 7 of 9 in this row)  fmt 0%
        values: X=0.6765614551
    Y  =P14/$P$7   <- as written in Y14  (pattern 8 of 9 in this row)  fmt 0%
        values: Y=0.3159908329
    Z  =Q14/$Q$7   <- as written in Z14  (pattern 9 of 9 in this row)  fmt 0%
        values: Z=0.08627798374
    L:M,S,W  EMPTY (no value, no formula)
[15] B="mn Samba Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a" | N="Priorité 4"
    D  entered values: D=144448  fmt #,##0
    E  entered values: E=0.3659203273  fmt 0%
    F:G  entered values: F=308.4, G=86.21289022  fmt 0
    H  =F15*E15*G15   <- as written in H15  (pattern 1 of 9 in this row)  fmt #,##0
        values: H=9729.109913
    K  =RANK(H15,$H$5:$H$523)   <- as written in K15  (pattern 2 of 9 in this row)
        values: K=11
    O:R  =SUMPRODUCT(E$427:E$454,$D$427:$D$454)/SUM($D$427:$D$454)   <- as written in O15  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.1106983566, P=108.7407327, Q=3.173482327, R=36.84417205
    T  =O15/$O$17   <- as written in T15  (pattern 4 of 9 in this row)  fmt 0%
        values: T=0.3588254324
    U  =P15/$P$17   <- as written in U15  (pattern 5 of 9 in this row)  fmt 0%
        values: U=0.4863880683
    V  =Q15/$Q$17   <- as written in V15  (pattern 6 of 9 in this row)  fmt 0%
        values: V=0.2009800227
    X  =O15/$O$7   <- as written in X15  (pattern 7 of 9 in this row)  fmt 0%
        values: X=0.2854589771
    Y  =P15/$P$7   <- as written in Y15  (pattern 8 of 9 in this row)  fmt 0%
        values: Y=0.3796580431
    Z  =Q15/$Q$7   <- as written in Z15  (pattern 9 of 9 in this row)  fmt 0%
        values: Z=0.1019003825
    L:M,S,W  EMPTY (no value, no formula)
[16] B="kc Lukula Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a" | N="Priorité 5"
    D  entered values: D=269384  fmt #,##0
    E  entered values: E=0.3506919299  fmt 0%
    F:G  entered values: F=261.7, G=105.8436317  fmt 0
    H  =F16*E16*G16   <- as written in H16  (pattern 1 of 9 in this row)  fmt #,##0
        values: H=9713.913407
    K  =RANK(H16,$H$5:$H$523)   <- as written in K16  (pattern 2 of 9 in this row)
        values: K=12
    O:R  =SUMPRODUCT(E$455:E$523,$D$455:$D$523)/SUM($D$455:$D$523)   <- as written in O16  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.1759361042, P=168.1940411, Q=8.59378675, R=386.5320944
    T  =O16/$O$17   <- as written in T16  (pattern 4 of 9 in this row)  fmt 0%
        values: T=0.5702916519
    U  =P16/$P$17   <- as written in U16  (pattern 5 of 9 in this row)  fmt 0%
        values: U=0.7523176705
    V  =Q16/$Q$17   <- as written in V16  (pattern 6 of 9 in this row)  fmt 0%
        values: V=0.5442536866
    X  =O16/$O$7   <- as written in X16  (pattern 7 of 9 in this row)  fmt 0%
        values: X=0.4536882196
    Y  =P16/$P$7   <- as written in Y16  (pattern 8 of 9 in this row)  fmt 0%
        values: Y=0.5872336786
    Z  =Q16/$Q$7   <- as written in Z16  (pattern 9 of 9 in this row)  fmt 0%
        values: Z=0.2759461268
    L:M,S,W  EMPTY (no value, no formula)
[17] B="sn Lomela Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a" | N="Whole country"
    D  entered values: D=158661  fmt #,##0
    E  entered values: E=0.3500100212  fmt 0%
    F:G  entered values: F=334.8, G=77.85027676  fmt 0
    H  =F17*E17*G17   <- as written in H17  (pattern 1 of 6 in this row)  fmt #,##0
        values: H=9122.756626
    K  =RANK(H17,$H$5:$H$523)   <- as written in K17  (pattern 2 of 6 in this row)
        values: K=13
    O  =SUMPRODUCT('Copy of AMF Source Data'!$D$5:$D$523,'Copy of AMF Source Data'!$E$5:$E$523)/SUM('Copy of AMF Source Data'!$D$5:$D$523)   <- as written in O17  (pattern 3 of 6 in this row)  fmt 0%
        values: O=0.3085019807
    P  =SUMPRODUCT('Copy of AMF Source Data'!$F$5:$F$523,'Copy of AMF Source Data'!$D$5:$D$523)/SUM('Copy of AMF Source Data'!$D$5:$D$523)   <- as written in P17  (pattern 4 of 6 in this row)  fmt 0
        values: P=223.5678459
    Q  =SUMPRODUCT('Copy of AMF Source Data'!$G$5:$G$523,'Copy of AMF Source Data'!$D$5:$D$523)/SUM('Copy of AMF Source Data'!$D$5:$D$523)   <- as written in Q17  (pattern 5 of 6 in this row)  fmt 0
        values: Q=15.79003865
    R  =SUMPRODUCT($H$5:$H$523,$D$5:$D$523)/SUM($D$5:$D$523)   <- as written in R17  (pattern 6 of 6 in this row)  fmt #,##0
        values: R=1424.516769
    L:M  EMPTY (no value, no formula)
[18] B="nk Walikale Zone de Santé" | C="Nord-Kivu" | I="1) Élevé 1" | J="Priorité 1a" | N="Funded (1a - 2b)"
    D  entered values: D=254468  fmt #,##0
    E  entered values: E=0.3419860104  fmt 0%
    F:G  entered values: F=823.6, G=31.12963647  fmt 0
    H  =F18*E18*G18   <- as written in H18  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=8767.963389
    K  =RANK(H18,$H$5:$H$523)   <- as written in K18  (pattern 2 of 4 in this row)
        values: K=14
    O:Q  =SUMPRODUCT(E5:E378,$D5:$D378)/SUM($D5:$D378)   <- as written in O18  (pattern 3 of 4 in this row)  fmt 0%
        values: O=0.3868616528, P=258.2639853, Q=20.96395731
    R  =SUMPRODUCT(H5:H378,G5:G378)/SUM(G5:G378)   <- as written in R18  (pattern 4 of 4 in this row)  fmt #,##0
        values: R=4480.266619
    L:M  EMPTY (no value, no formula)
[19] B="ks Mushenge Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a" | N="Unfunded (2b - 5)"
    D  entered values: D=231051  fmt #,##0
    E  entered values: E=0.2558991184  fmt 0%
    F:G  entered values: F=357.6, G=94.48987643  fmt 0
    H  =F19*E19*G19   <- as written in H19  (pattern 1 of 4 in this row)  fmt #,##0
        values: H=8646.723686
    K  =RANK(H19,$H$5:$H$523)   <- as written in K19  (pattern 2 of 4 in this row)
        values: K=15
    O:Q  =SUMPRODUCT(E379:E523,$D379:$D523)/SUM($D379:$D523)   <- as written in O19  (pattern 3 of 4 in this row)  fmt 0%
        values: O=0.1764381605, P=165.0925538, Q=7.070151935
    R  =SUMPRODUCT(H379:H523,G379:G523)/SUM(G379:G523)   <- as written in R19  (pattern 4 of 4 in this row)  fmt #,##0
        values: R=750.7414802
    L:M  EMPTY (no value, no formula)
[20] B="mn Kabambare Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=164952  fmt #,##0
    E  entered values: E=0.3165078985  fmt 0%
    F:G  entered values: F=416.9, G=65.0967792  fmt 0
    H  =F20*E20*G20   <- as written in H20  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=8589.659511
    K  =RANK(H20,$H$5:$H$523)   <- as written in K20  (pattern 2 of 2 in this row)
        values: K=16
[21] B="sn Lodja Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a" | N="*AMF score is the multiplication of prevalence, incidence and mortality together."
    D  entered values: D=472119  fmt #,##0
    E  entered values: E=0.3749004791  fmt 0%
    F:G  entered values: F=304.3, G=74.40979503  fmt 0
    H  =F21*E21*G21   <- as written in H21  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=8488.834293
    K  =RANK(H21,$H$5:$H$523)   <- as written in K21  (pattern 2 of 2 in this row)
        values: K=17
[22] B="nu Bili Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a" | N="This is a crude attempt to incorporate three key malaria burden factors into a single score and cross check against the prioritisation"
    D  entered values: D=227104  fmt #,##0
    E  entered values: E=0.5120683867  fmt 0%
    F:G  entered values: F=278.4, G=57.90279801  fmt 0
    H  =F22*E22*G22   <- as written in H22  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=8254.613554
    K  =RANK(H22,$H$5:$H$523)   <- as written in K22  (pattern 2 of 2 in this row)
        values: K=18
[23] B="sk Kalole Zone de Santé" | C="Sud-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=200595  fmt #,##0
    E  entered values: E=0.2672340662  fmt 0%
    F:G  entered values: F=324.4, G=94.40466061  fmt 0
    H  =F23*E23*G23   <- as written in H23  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=8184.009044
    K  =RANK(H23,$H$5:$H$523)   <- as written in K23  (pattern 2 of 2 in this row)
        values: K=19
[24] B="md Oshwe Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a" | R="Population"
    D  entered values: D=197440  fmt #,##0
    E  entered values: E=0.3432651421  fmt 0%
    F:G  entered values: F=215.1, G=106.9676935  fmt 0
    H  =F24*E24*G24   <- as written in H24  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=7898.102136
    K  =RANK(H24,$H$5:$H$523)   <- as written in K24  (pattern 2 of 2 in this row)
        values: K=20
[25] B="tu Wema Zone de Santé" | C="Tshuapa" | I="1) Élevé 1" | J="Priorité 1a" | P="Funded" | Q="Priorité 1a"
    D  entered values: D=141820  fmt #,##0
    E  entered values: E=0.6951962641  fmt 0%
    F:G  entered values: F=209, G=50.34612964  fmt 0
    H  =F25*E25*G25   <- as written in H25  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=7315.092219
    K  =RANK(H25,$H$5:$H$523)   <- as written in K25  (pattern 2 of 3 in this row)
        values: K=21
    R  =SUM($D$5:$D$214)   <- as written in R25  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=46962802
    L:O  EMPTY (no value, no formula)
[26] B="kc Tshela Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a" | Q="Priorité 1b"
    D  entered values: D=89408  fmt #,##0
    E  entered values: E=0.3389720185  fmt 0%
    F:G  entered values: F=248.6, G=79.15406629  fmt 0
    H  =F26*E26*G26   <- as written in H26  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=6670.189987
    K  =RANK(H26,$H$5:$H$523)   <- as written in K26  (pattern 2 of 3 in this row)
        values: K=22
    R  =SUM($D$215:$D$299)   <- as written in R26  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=20673831
    L:P  EMPTY (no value, no formula)
[27] B="mn Obokote Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a" | Q="Priorité 2a"
    D  entered values: D=86951  fmt #,##0
    E  entered values: E=0.4783075531  fmt 0%
    F:G  entered values: F=263.5, G=52.42551673  fmt 0
    H  =F27*E27*G27   <- as written in H27  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=6607.399684
    K  =RANK(H27,$H$5:$H$523)   <- as written in K27  (pattern 2 of 3 in this row)
        values: K=23
    R  =SUM($D$300:$D$345)   <- as written in R27  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=9373250
    L:P  EMPTY (no value, no formula)
[28] B="nu Wasolo Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a" | Q="Priorité 2b"
    D  entered values: D=95362  fmt #,##0
    E  entered values: E=0.5205649656  fmt 0%
    F:G  entered values: F=403.7, G=30.89174161  fmt 0
    H  =F28*E28*G28   <- as written in H28  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=6491.963649
    K  =RANK(H28,$H$5:$H$523)   <- as written in K28  (pattern 2 of 3 in this row)
        values: K=24
    R  =SUM($D$346:$D$378)   <- as written in R28  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=9596871
    L:P  EMPTY (no value, no formula)
[29] B="kc Vaku Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a" | P="Not funded" | Q="Priorité 3a"
    D  entered values: D=91725  fmt #,##0
    E  entered values: E=0.3695254631  fmt 0%
    F:G  entered values: F=313.6, G=54.31769059  fmt 0
    H  =F29*E29*G29   <- as written in H29  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=6294.507
    K  =RANK(H29,$H$5:$H$523)   <- as written in K29  (pattern 2 of 3 in this row)
        values: K=25
    R  =SUM($D$379:$D$421)   <- as written in R29  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=12505912
    L:O  EMPTY (no value, no formula)
[30] B="it Angumu Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a" | Q="Priorité 3c"
    D  entered values: D=214954  fmt #,##0
    E  entered values: E=0.5062595109  fmt 0%
    F:G  entered values: F=622.6, G=19.21155767  fmt 0
    H  =F30*E30*G30   <- as written in H30  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=6055.428639
    K  =RANK(H30,$H$5:$H$523)   <- as written in K30  (pattern 2 of 3 in this row)
        values: K=26
    R  =SUM($D$422:$D$426)   <- as written in R30  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=827668
    L:P  EMPTY (no value, no formula)
[31] B="bu Bondo Zone de Santé" | C="Bas-Uele" | I="1) Élevé 1" | J="Priorité 1a" | Q="Priorité 4"
    D  entered values: D=161786  fmt #,##0
    E  entered values: E=0.5411453829  fmt 0%
    F:G  entered values: F=211.3, G=52.86862481  fmt 0
    H  =F31*E31*G31   <- as written in H31  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=6045.211062
    K  =RANK(H31,$H$5:$H$523)   <- as written in K31  (pattern 2 of 3 in this row)
        values: K=27
    R  =SUM($D$427:$D$454)   <- as written in R31  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=9083088
    L:P  EMPTY (no value, no formula)
[32] B="nu Gbadolite Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a" | Q="Priorité 5"
    D  entered values: D=229469  fmt #,##0
    E  entered values: E=0.5600583154  fmt 0%
    F:G  entered values: F=461.8, G=22.96184213  fmt 0
    H  =F32*E32*G32   <- as written in H32  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=5938.734433
    K  =RANK(H32,$H$5:$H$523)   <- as written in K32  (pattern 2 of 3 in this row)
        values: K=28
    R  =SUM($D$455:$D$523)   <- as written in R32  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=28971190
    L:P  EMPTY (no value, no formula)
[33] B="it Lita Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a" | Q="Total"
    D  entered values: D=163191  fmt #,##0
    E  entered values: E=0.3027527332  fmt 0%
    F:G  entered values: F=430, G=45.12807475  fmt 0
    H  =F33*E33*G33   <- as written in H33  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=5874.938629
    K  =RANK(H33,$H$5:$H$523)   <- as written in K33  (pattern 2 of 3 in this row)
        values: K=29
    R  =sum(R25:R32)   <- as written in R33  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=137994612
    L:P  EMPTY (no value, no formula)
[34] B="kc Ngidinga Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a" | Q="Total funded"
    D  entered values: D=161904  fmt #,##0
    E  entered values: E=0.399076175  fmt 0%
    F:G  entered values: F=289, G=50.87811864  fmt 0
    H  =F34*E34*G34   <- as written in H34  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=5867.926799
    K  =RANK(H34,$H$5:$H$523)   <- as written in K34  (pattern 2 of 3 in this row)
        values: K=30
    R  =sum(R25:R28)   <- as written in R34  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=86606754
    L:P  EMPTY (no value, no formula)
[35] B="hu Boma Mangbetu Zone de Santé" | C="Haut-Uele" | I="1) Élevé 1" | J="Priorité 1a" | Q="Total not funded"
    D  entered values: D=112295  fmt #,##0
    E  entered values: E=0.4228006894  fmt 0%
    F:G  entered values: F=368, G=36.84513529  fmt 0
    H  =F35*E35*G35   <- as written in H35  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=5732.758686
    K  =RANK(H35,$H$5:$H$523)   <- as written in K35  (pattern 2 of 3 in this row)
        values: K=31
    R  =sum(R29:R32)   <- as written in R35  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=51387858
    L:P  EMPTY (no value, no formula)
[36] B="nu Wapinda Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=87137  fmt #,##0
    E  entered values: E=0.5242619104  fmt 0%
    F:G  entered values: F=329, G=33.20347087  fmt 0
    H  =F36*E36*G36   <- as written in H36  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5727.006658
    K  =RANK(H36,$H$5:$H$523)   <- as written in K36  (pattern 2 of 2 in this row)
        values: K=32
[37] B="nu Mobayi Mbongo Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=198484  fmt #,##0
    E  entered values: E=0.5692490904  fmt 0%
    F:G  entered values: F=325.1, G=29.9451405  fmt 0
    H  =F37*E37*G37   <- as written in H37  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5541.733922
    K  =RANK(H37,$H$5:$H$523)   <- as written in K37  (pattern 2 of 2 in this row)
        values: K=33
[38] B="nu Loko Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=156422  fmt #,##0
    E  entered values: E=0.5480371102  fmt 0%
    F:G  entered values: F=359.1, G=28.10022413  fmt 0
    H  =F38*E38*G38   <- as written in H38  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5530.127657
    K  =RANK(H38,$H$5:$H$523)   <- as written in K38  (pattern 2 of 2 in this row)
        values: K=34
[39] B="su Libenge Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=226566  fmt #,##0
    E  entered values: E=0.5547373411  fmt 0%
    F:G  entered values: F=424.5, G=22.99734453  fmt 0
    H  =F39*E39*G39   <- as written in H39  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5415.552702
    K  =RANK(H39,$H$5:$H$523)   <- as written in K39  (pattern 2 of 2 in this row)
        values: K=35
[40] B="md Nioki Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=257791  fmt #,##0
    E  entered values: E=0.2275383317  fmt 0%
    F:G  entered values: F=383.1, G=60.41320549  fmt 0
    H  =F40*E40*G40   <- as written in H40  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5266.215189
    K  =RANK(H40,$H$5:$H$523)   <- as written in K40  (pattern 2 of 2 in this row)
        values: K=36
[41] B="tu Boende Zone de Santé" | C="Tshuapa" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=376940  fmt #,##0
    E  entered values: E=0.6029690436  fmt 0%
    F:G  entered values: F=247.5, G=34.1466746  fmt 0
    H  =F41*E41*G41   <- as written in H41  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5095.873462
    K  =RANK(H41,$H$5:$H$523)   <- as written in K41  (pattern 2 of 2 in this row)
        values: K=37
[42] B="su Boto Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=218302  fmt #,##0
    E  entered values: E=0.4857808762  fmt 0%
    F:G  entered values: F=356.7, G=28.99535621  fmt 0
    H  =F42*E42*G42   <- as written in H42  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5024.258452
    K  =RANK(H42,$H$5:$H$523)   <- as written in K42  (pattern 2 of 2 in this row)
        values: K=38
[43] B="kc Kwilu Ngongo Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=272352  fmt #,##0
    E  entered values: E=0.3996899317  fmt 0%
    F:G  entered values: F=376.5, G=33.07025521  fmt 0
    H  =F43*E43*G43   <- as written in H43  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4976.51979
    K  =RANK(H43,$H$5:$H$523)   <- as written in K43  (pattern 2 of 2 in this row)
        values: K=39
[44] B="hk Kashobwe Zone de Santé" | C="Haut-Katanga" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=204036  fmt #,##0
    E  entered values: E=0.6194990934  fmt 0%
    F:G  entered values: F=244.3, G=32.75466754  fmt 0
    H  =F44*E44*G44   <- as written in H44  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4957.210237
    K  =RANK(H44,$H$5:$H$523)   <- as written in K44  (pattern 2 of 2 in this row)
        values: K=40
[45] B="sn Ototo Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=189310  fmt #,##0
    E  entered values: E=0.3464734934  fmt 0%
    F:G  entered values: F=173, G=82.53013824  fmt 0
    H  =F45*E45*G45   <- as written in H45  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4946.849417
    K  =RANK(H45,$H$5:$H$523)   <- as written in K45  (pattern 2 of 2 in this row)
        values: K=41
[46] B="su Gemena Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=494987  fmt #,##0
    E  entered values: E=0.4353782977  fmt 0%
    F:G  entered values: F=436.5, G=25.89978417  fmt 0
    H  =F46*E46*G46   <- as written in H46  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4922.06302
    K  =RANK(H46,$H$5:$H$523)   <- as written in K46  (pattern 2 of 2 in this row)
        values: K=42
[47] B="kg Kenge Zone de Santé" | C="Kwango" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=372490  fmt #,##0
    E  entered values: E=0.4944705242  fmt 0%
    F:G  entered values: F=309.9, G=31.86016511  fmt 0
    H  =F47*E47*G47   <- as written in H47  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4882.137498
    K  =RANK(H47,$H$5:$H$523)   <- as written in K47  (pattern 2 of 2 in this row)
        values: K=43
[48] B="sn Katako Kombe Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=159820  fmt #,##0
    E  entered values: E=0.3188953031  fmt 0%
    F:G  entered values: F=322.6, G=46.52807504  fmt 0
    H  =F48*E48*G48   <- as written in H48  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4786.604789
    K  =RANK(H48,$H$5:$H$523)   <- as written in K48  (pattern 2 of 2 in this row)
        values: K=44
[49] B="bu Ganga Zone de Santé" | C="Bas-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=150257  fmt #,##0
    E  entered values: E=0.4984751649  fmt 0%
    F:G  entered values: F=311.7, G=30.66582388  fmt 0
    H  =F49*E49*G49   <- as written in H49  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4764.693458
    K  =RANK(H49,$H$5:$H$523)   <- as written in K49  (pattern 2 of 2 in this row)
        values: K=45
[50] B="mn Saramabila Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=224306  fmt #,##0
    E  entered values: E=0.2532671234  fmt 0%
    F:G  entered values: F=538.4, G=34.59834722  fmt 0
    H  =F50*E50*G50   <- as written in H50  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4717.796695
    K  =RANK(H50,$H$5:$H$523)   <- as written in K50  (pattern 2 of 2 in this row)
        values: K=46
[51] B="kc Seke Banza Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=223135  fmt #,##0
    E  entered values: E=0.3623873691  fmt 0%
    F:G  entered values: F=234.2, G=55.42180163  fmt 0
    H  =F51*E51*G51   <- as written in H51  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4703.710478
    K  =RANK(H51,$H$5:$H$523)   <- as written in K51  (pattern 2 of 2 in this row)
        values: K=47
[52] B="mn Lubutu Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=157864  fmt #,##0
    E  entered values: E=0.4534064977  fmt 0%
    F:G  entered values: F=230.9, G=44.86029223  fmt 0
    H  =F52*E52*G52   <- as written in H52  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4696.49399
    K  =RANK(H52,$H$5:$H$523)   <- as written in K52  (pattern 2 of 2 in this row)
        values: K=48
[53] B="ks Luebo Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=349445  fmt #,##0
    E  entered values: E=0.4299608874  fmt 0%
    F:G  entered values: F=371.5, G=28.91413719  fmt 0
    H  =F53*E53*G53   <- as written in H53  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4618.468712
    K  =RANK(H53,$H$5:$H$523)   <- as written in K53  (pattern 2 of 2 in this row)
        values: K=49
[54] B="su Tandala Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=320232  fmt #,##0
    E  entered values: E=0.4198820329  fmt 0%
    F:G  entered values: F=323, G=33.95094531  fmt 0
    H  =F54*E54*G54   <- as written in H54  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4604.491595
    K  =RANK(H54,$H$5:$H$523)   <- as written in K54  (pattern 2 of 2 in this row)
        values: K=50
[55] B="ke Miabi Zone de Santé" | C="Kasaï-Oriental" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=207027  fmt #,##0
    E  entered values: E=0.3270547122  fmt 0%
    F:G  entered values: F=520, G=26.90471963  fmt 0
    H  =F55*E55*G55   <- as written in H55  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4575.643973
    K  =RANK(H55,$H$5:$H$523)   <- as written in K55  (pattern 2 of 2 in this row)
        values: K=51
[56] B="hu Rungu Zone de Santé" | C="Haut-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=118397  fmt #,##0
    E  entered values: E=0.484279642  fmt 0%
    F:G  entered values: F=288.3, G=30.29922331  fmt 0
    H  =F56*E56*G56   <- as written in H56  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4230.31153
    K  =RANK(H56,$H$5:$H$523)   <- as written in K56  (pattern 2 of 2 in this row)
        values: K=53
[57] B="lm Kalambayi Kabanga Zone de Santé" | C="Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=282466  fmt #,##0
    E  entered values: E=0.4934989085  fmt 0%
    F:G  entered values: F=239.2, G=34.52515284  fmt 0
    H  =F57*E57*G57   <- as written in H57  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4075.519558
    K  =RANK(H57,$H$5:$H$523)   <- as written in K57  (pattern 2 of 2 in this row)
        values: K=54
[58] B="mn Kibombo Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=144270  fmt #,##0
    E  entered values: E=0.2906437578  fmt 0%
    F:G  entered values: F=270.4, G=49.60882224  fmt 0
    H  =F58*E58*G58   <- as written in H58  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3898.760917
    K  =RANK(H58,$H$5:$H$523)   <- as written in K58  (pattern 2 of 2 in this row)
        values: K=55
[59] B="nu Abuzi Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=109255  fmt #,##0
    E  entered values: E=0.5356873859  fmt 0%
    F:G  entered values: F=481.8, G=14.83710973  fmt 0
    H  =F59*E59*G59   <- as written in H59  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3829.371707
    K  =RANK(H59,$H$5:$H$523)   <- as written in K59  (pattern 2 of 2 in this row)
        values: K=56
[60] B="kc Kizu Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=86216  fmt #,##0
    E  entered values: E=0.3462618738  fmt 0%
    F:G  entered values: F=235.8, G=46.28495195  fmt 0
    H  =F60*E60*G60   <- as written in H60  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3779.099206
    K  =RANK(H60,$H$5:$H$523)   <- as written in K60  (pattern 2 of 2 in this row)
        values: K=57
[61] B="kc Inga Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=139399  fmt #,##0
    E  entered values: E=0.3347482622  fmt 0%
    F:G  entered values: F=268, G=41.73663214  fmt 0
    H  =F61*E61*G61   <- as written in H61  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3744.299042
    K  =RANK(H61,$H$5:$H$523)   <- as written in K61  (pattern 2 of 2 in this row)
        values: K=58
[62] B="sk Mulungu Zone de Santé" | C="Sud-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=203590  fmt #,##0
    E  entered values: E=0.388749294  fmt 0%
    F:G  entered values: F=243, G=39.57631358  fmt 0
    H  =F62*E62*G62   <- as written in H62  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3738.619143
    K  =RANK(H62,$H$5:$H$523)   <- as written in K62  (pattern 2 of 2 in this row)
        values: K=59
[63] B="kr Masuika Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=284452  fmt #,##0
    E  entered values: E=0.643871866  fmt 0%
    F:G  entered values: F=323, G=17.58958122  fmt 0
    H  =F63*E63*G63   <- as written in H63  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3658.115984
    K  =RANK(H63,$H$5:$H$523)   <- as written in K63  (pattern 2 of 2 in this row)
        values: K=60
[64] B="kr Yangala Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=211500  fmt #,##0
    E  entered values: E=0.5499132899  fmt 0%
    F:G  entered values: F=227.9, G=29.16920792  fmt 0
    H  =F64*E64*G64   <- as written in H64  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3655.637948
    K  =RANK(H64,$H$5:$H$523)   <- as written in K64  (pattern 2 of 2 in this row)
        values: K=61
[65] B="kc Kimpese Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=344067  fmt #,##0
    E  entered values: E=0.3725651684  fmt 0%
    F:G  entered values: F=264.1, G=36.7059748  fmt 0
    H  =F65*E65*G65   <- as written in H65  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3611.664605
    K  =RANK(H65,$H$5:$H$523)   <- as written in K65  (pattern 2 of 2 in this row)
        values: K=62
[66] B="bu Likati Zone de Santé" | C="Bas-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=102631  fmt #,##0
    E  entered values: E=0.6528650877  fmt 0%
    F:G  entered values: F=238.7, G=22.96659509  fmt 0
    H  =F66*E66*G66   <- as written in H66  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3579.088833
    K  =RANK(H66,$H$5:$H$523)   <- as written in K66  (pattern 2 of 2 in this row)
        values: K=63
[67] B="nu Karawa Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=321639  fmt #,##0
    E  entered values: E=0.413345793  fmt 0%
    F:G  entered values: F=379.7, G=22.63794382  fmt 0
    H  =F67*E67*G67   <- as written in H67  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3552.966369
    K  =RANK(H67,$H$5:$H$523)   <- as written in K67  (pattern 2 of 2 in this row)
        values: K=64
[68] B="sn Tshumbe Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=158799  fmt #,##0
    E  entered values: E=0.260284956  fmt 0%
    F:G  entered values: F=222.5, G=61.32064488  fmt 0
    H  =F68*E68*G68   <- as written in H68  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3551.287202
    K  =RANK(H68,$H$5:$H$523)   <- as written in K68  (pattern 2 of 2 in this row)
        values: K=65
[69] B="ke Kasansa Zone de Santé" | C="Kasaï-Oriental" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=266100  fmt #,##0
    E  entered values: E=0.4057856327  fmt 0%
    F:G  entered values: F=298, G=28.99604265  fmt 0
    H  =F69*E69*G69   <- as written in H69  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3506.320899
    K  =RANK(H69,$H$5:$H$523)   <- as written in K69  (pattern 2 of 2 in this row)
        values: K=66
[70] B="mn Pangi Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=120002  fmt #,##0
    E  entered values: E=0.2130405471  fmt 0%
    F:G  entered values: F=268.5, G=60.19450349  fmt 0
    H  =F70*E70*G70   <- as written in H70  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3443.209083
    K  =RANK(H70,$H$5:$H$523)   <- as written in K70  (pattern 2 of 2 in this row)
        values: K=67
[71] B="kc Sona Bata Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=128429  fmt #,##0
    E  entered values: E=0.2935329834  fmt 0%
    F:G  entered values: F=294, G=39.77522765  fmt 0
    H  =F71*E71*G71   <- as written in H71  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3432.550323
    K  =RANK(H71,$H$5:$H$523)   <- as written in K71  (pattern 2 of 2 in this row)
        values: K=68
[72] B="sk Lulingu Zone de Santé" | C="Sud-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=156604  fmt #,##0
    E  entered values: E=0.3727173473  fmt 0%
    F:G  entered values: F=381.6, G=24.00199697  fmt 0
    H  =F72*E72*G72   <- as written in H72  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3413.77858
    K  =RANK(H72,$H$5:$H$523)   <- as written in K72  (pattern 2 of 2 in this row)
        values: K=69
[73] B="kg Panzi Zone de Santé" | C="Kwango" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=222085  fmt #,##0
    E  entered values: E=0.3019479809  fmt 0%
    F:G  entered values: F=247.7, G=45.37082791  fmt 0
    H  =F73*E73*G73   <- as written in H73  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3393.398321
    K  =RANK(H73,$H$5:$H$523)   <- as written in K73  (pattern 2 of 2 in this row)
        values: K=70
[74] B="kc Kimvula Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=95601  fmt #,##0
    E  entered values: E=0.3692322637  fmt 0%
    F:G  entered values: F=243.6, G=37.49089507  fmt 0
    H  =F74*E74*G74   <- as written in H74  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3372.117786
    K  =RANK(H74,$H$5:$H$523)   <- as written in K74  (pattern 2 of 2 in this row)
        values: K=71
[75] B="tp Yahuma Zone de Santé" | C="Tshopo" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=276112  fmt #,##0
    E  entered values: E=0.6491156216  fmt 0%
    F:G  entered values: F=241.4, G=21.37045071  fmt 0
    H  =F75*E75*G75   <- as written in H75  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3348.675067
    K  =RANK(H75,$H$5:$H$523)   <- as written in K75  (pattern 2 of 2 in this row)
        values: K=72
[76] B="sn Dikungu Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=206440  fmt #,##0
    E  entered values: E=0.2750492107  fmt 0%
    F:G  entered values: F=257.4, G=46.97014283  fmt 0
    H  =F76*E76*G76   <- as written in H76  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3325.376523
    K  =RANK(H76,$H$5:$H$523)   <- as written in K76  (pattern 2 of 2 in this row)
        values: K=73
[77] B="eq Iboko Zone de Santé" | C="Equateur" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=145747  fmt #,##0
    E  entered values: E=0.4532501456  fmt 0%
    F:G  entered values: F=305.3, G=23.77847112  fmt 0
    H  =F77*E77*G77   <- as written in H77  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3290.399905
    K  =RANK(H77,$H$5:$H$523)   <- as written in K77  (pattern 2 of 2 in this row)
        values: K=74
[78] B="hl Baka Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=36697  fmt #,##0
    E  entered values: E=0.2784026696  fmt 0%
    F:G  entered values: F=272.3, G=43.28012424  fmt 0
    H  =F78*E78*G78   <- as written in H78  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3281.024969
    K  =RANK(H78,$H$5:$H$523)   <- as written in K78  (pattern 2 of 2 in this row)
        values: K=75
[79] B="it Mangala Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=98612  fmt #,##0
    E  entered values: E=0.4127730489  fmt 0%
    F:G  entered values: F=141.4, G=54.7527152  fmt 0
    H  =F79*E79*G79   <- as written in H79  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3195.702949
    K  =RANK(H79,$H$5:$H$523)   <- as written in K79  (pattern 2 of 2 in this row)
        values: K=76
[80] B="kc Boma Bungu Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=156721  fmt #,##0
    E  entered values: E=0.2860722516  fmt 0%
    F:G  entered values: F=287.9, G=38.44574344  fmt 0
    H  =F80*E80*G80   <- as written in H80  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3166.399167
    K  =RANK(H80,$H$5:$H$523)   <- as written in K80  (pattern 2 of 2 in this row)
        values: K=78
[81] B="eq Monieka Zone de Santé" | C="Equateur" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=97615  fmt #,##0
    E  entered values: E=0.5087278649  fmt 0%
    F:G  entered values: F=195.8, G=31.39611809  fmt 0
    H  =F81*E81*G81   <- as written in H81  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3127.333288
    K  =RANK(H81,$H$5:$H$523)   <- as written in K81  (pattern 2 of 2 in this row)
        values: K=79
[82] B="tu Mondombe Zone de Santé" | C="Tshuapa" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=224736  fmt #,##0
    E  entered values: E=0.7256758026  fmt 0%
    F:G  entered values: F=209.2, G=20.46073375  fmt 0
    H  =F82*E82*G82   <- as written in H82  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3106.172184
    K  =RANK(H82,$H$5:$H$523)   <- as written in K82  (pattern 2 of 2 in this row)
        values: K=80
[83] B="kc Nsona Mpangu Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=196311  fmt #,##0
    E  entered values: E=0.3539352341  fmt 0%
    F:G  entered values: F=333.5, G=26.16320778  fmt 0
    H  =F83*E83*G83   <- as written in H83  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3088.237037
    K  =RANK(H83,$H$5:$H$523)   <- as written in K83  (pattern 2 of 2 in this row)
        values: K=81
[84] B="md Bokoro Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=341588  fmt #,##0
    E  entered values: E=0.2782413599  fmt 0%
    F:G  entered values: F=364.3, G=30.36312763  fmt 0
    H  =F84*E84*G84   <- as written in H84  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3077.707647
    K  =RANK(H84,$H$5:$H$523)   <- as written in K84  (pattern 2 of 2 in this row)
        values: K=82
[85] B="ll Kanzenze Zone de Santé" | C="Lualaba" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=194630  fmt #,##0
    E  entered values: E=0.4312368473  fmt 0%
    F:G  entered values: F=265.7, G=26.842127  fmt 0
    H  =F85*E85*G85   <- as written in H85  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3075.560988
    K  =RANK(H85,$H$5:$H$523)   <- as written in K85  (pattern 2 of 2 in this row)
        values: K=83
[86] B="kr Tshikaji Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=183426  fmt #,##0
    E  entered values: E=0.4440670073  fmt 0%
    F:G  entered values: F=310.8, G=22.04714198  fmt 0
    H  =F86*E86*G86   <- as written in H86  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3042.858917
    K  =RANK(H86,$H$5:$H$523)   <- as written in K86  (pattern 2 of 2 in this row)
        values: K=84
[87] B="lm Makota Zone de Santé" | C="Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=277887  fmt #,##0
    E  entered values: E=0.4100953142  fmt 0%
    F:G  entered values: F=306.9, G=24.16016386  fmt 0
    H  =F87*E87*G87   <- as written in H87  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3040.755989
    K  =RANK(H87,$H$5:$H$523)   <- as written in K87  (pattern 2 of 2 in this row)
        values: K=85
[88] B="hu Niangara Zone de Santé" | C="Haut-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=130737  fmt #,##0
    E  entered values: E=0.5871591185  fmt 0%
    F:G  entered values: F=214.5, G=24.03087968  fmt 0
    H  =F88*E88*G88   <- as written in H88  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3026.584303
    K  =RANK(H88,$H$5:$H$523)   <- as written in K88  (pattern 2 of 2 in this row)
        values: K=87
[89] B="kg Wamba Lwadi Zone de Santé" | C="Kwango" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=136468  fmt #,##0
    E  entered values: E=0.4666666376  fmt 0%
    F:G  entered values: F=356.7, G=18.18155372  fmt 0
    H  =F89*E89*G89   <- as written in H89  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3026.501244
    K  =RANK(H89,$H$5:$H$523)   <- as written in K89  (pattern 2 of 2 in this row)
        values: K=88
[90] B="tn Manono Zone de Santé" | C="Tanganyika" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=501760  fmt #,##0
    E  entered values: E=0.390989049  fmt 0%
    F:G  entered values: F=226.6, G=33.679819  fmt 0
    H  =F90*E90*G90   <- as written in H90  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2983.968594
    K  =RANK(H90,$H$5:$H$523)   <- as written in K90  (pattern 2 of 2 in this row)
        values: K=89
[91] B="tp Isangi Zone de Santé" | C="Tshopo" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=223753  fmt #,##0
    E  entered values: E=0.6304384133  fmt 0%
    F:G  entered values: F=269.3, G=17.55799302  fmt 0
    H  =F91*E91*G91   <- as written in H91  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2980.944517
    K  =RANK(H91,$H$5:$H$523)   <- as written in K91  (pattern 2 of 2 in this row)
        values: K=90
[92] B="ks Mweka Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=314013  fmt #,##0
    E  entered values: E=0.2640488756  fmt 0%
    F:G  entered values: F=301.8, G=37.36783426  fmt 0
    H  =F92*E92*G92   <- as written in H92  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2977.840869
    K  =RANK(H92,$H$5:$H$523)   <- as written in K92  (pattern 2 of 2 in this row)
        values: K=91
[93] B="kr Bobozo Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=69028  fmt #,##0
    E  entered values: E=0.4054416353  fmt 0%
    F:G  entered values: F=409.8, G=17.90597734  fmt 0
    H  =F93*E93*G93   <- as written in H93  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2975.077815
    K  =RANK(H93,$H$5:$H$523)   <- as written in K93  (pattern 2 of 2 in this row)
        values: K=92
[94] B="sn Vanga Kete Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=171112  fmt #,##0
    E  entered values: E=0.3496004543  fmt 0%
    F:G  entered values: F=172.7, G=48.89913442  fmt 0
    H  =F94*E94*G94   <- as written in H94  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2952.334065
    K  =RANK(H94,$H$5:$H$523)   <- as written in K94  (pattern 2 of 2 in this row)
        values: K=93
[95] B="sn Bena Dibele Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=162722  fmt #,##0
    E  entered values: E=0.3005337125  fmt 0%
    F:G  entered values: F=283, G=34.71107938  fmt 0
    H  =F95*E95*G95   <- as written in H95  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2952.213424
    K  =RANK(H95,$H$5:$H$523)   <- as written in K95  (pattern 2 of 2 in this row)
        values: K=94
[96] B="nu Bosobolo Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=222612  fmt #,##0
    E  entered values: E=0.5695427326  fmt 0%
    F:G  entered values: F=315.1, G=16.40403639  fmt 0
    H  =F96*E96*G96   <- as written in H96  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2943.916188
    K  =RANK(H96,$H$5:$H$523)   <- as written in K96  (pattern 2 of 2 in this row)
        values: K=95
[97] B="kr Tshibala Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=318796  fmt #,##0
    E  entered values: E=0.5030049754  fmt 0%
    F:G  entered values: F=339.8, G=16.95455501  fmt 0
    H  =F97*E97*G97   <- as written in H97  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2897.891034
    K  =RANK(H97,$H$5:$H$523)   <- as written in K97  (pattern 2 of 2 in this row)
        values: K=96
[98] B="md Ntandembelo Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=121799  fmt #,##0
    E  entered values: E=0.2178026801  fmt 0%
    F:G  entered values: F=297.4, G=44.70142364  fmt 0
    H  =F98*E98*G98   <- as written in H98  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2895.513129
    K  =RANK(H98,$H$5:$H$523)   <- as written in K98  (pattern 2 of 2 in this row)
        values: K=97
[99] B="mn Kampene Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=185134  fmt #,##0
    E  entered values: E=0.2206067258  fmt 0%
    F:G  entered values: F=221.5, G=58.44883292  fmt 0
    H  =F99*E99*G99   <- as written in H99  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2856.066553
    K  =RANK(H99,$H$5:$H$523)   <- as written in K99  (pattern 2 of 2 in this row)
        values: K=98
[100] B="nu Yakoma Zone de Santé" | C="Nord-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=155005  fmt #,##0
    E  entered values: E=0.4813455544  fmt 0%
    F:G  entered values: F=308, G=19.05850962  fmt 0
    H  =F100*E100*G100   <- as written in H100  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2825.508495
    K  =RANK(H100,$H$5:$H$523)   <- as written in K100  (pattern 2 of 2 in this row)
        values: K=99
[101] B="md Kiri Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=167147  fmt #,##0
    E  entered values: E=0.4425766221  fmt 0%
    F:G  entered values: F=253.4, G=24.96109007  fmt 0
    H  =F101*E101*G101   <- as written in H101  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2799.359194
    K  =RANK(H101,$H$5:$H$523)   <- as written in K101  (pattern 2 of 2 in this row)
        values: K=100
[102] B="it Mandima Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=246171  fmt #,##0
    E  entered values: E=0.2819543275  fmt 0%
    F:G  entered values: F=208.5, G=47.08425406  fmt 0
    H  =F102*E102*G102   <- as written in H102  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2767.964516
    K  =RANK(H102,$H$5:$H$523)   <- as written in K102  (pattern 2 of 2 in this row)
        values: K=101
[103] B="kr Luambo Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=354084  fmt #,##0
    E  entered values: E=0.5946759662  fmt 0%
    F:G  entered values: F=199, G=23.26231946  fmt 0
    H  =F103*E103*G103   <- as written in H103  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2752.874918
    K  =RANK(H103,$H$5:$H$523)   <- as written in K103  (pattern 2 of 2 in this row)
        values: K=102
[104] B="sn Minga Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=217254  fmt #,##0
    E  entered values: E=0.2762920902  fmt 0%
    F:G  entered values: F=188.6, G=51.62233957  fmt 0
    H  =F104*E104*G104   <- as written in H104  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2689.972397
    K  =RANK(H104,$H$5:$H$523)   <- as written in K104  (pattern 2 of 2 in this row)
        values: K=104
[105] B="kg Popokabaka Zone de Santé" | C="Kwango" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=223375  fmt #,##0
    E  entered values: E=0.4016788164  fmt 0%
    F:G  entered values: F=259.1, G=25.55047588  fmt 0
    H  =F105*E105*G105   <- as written in H105  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2659.1653
    K  =RANK(H105,$H$5:$H$523)   <- as written in K105  (pattern 2 of 2 in this row)
        values: K=105
[106] B="kg Kimbao Zone de Santé" | C="Kwango" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=182372  fmt #,##0
    E  entered values: E=0.5243400357  fmt 0%
    F:G  entered values: F=284.1, G=17.67014881  fmt 0
    H  =F106*E106*G106   <- as written in H106  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2632.23379
    K  =RANK(H106,$H$5:$H$523)   <- as written in K106  (pattern 2 of 2 in this row)
        values: K=106
[107] B="mn Kasongo Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=318665  fmt #,##0
    E  entered values: E=0.2525398322  fmt 0%
    F:G  entered values: F=279.4, G=37.27198316  fmt 0
    H  =F107*E107*G107   <- as written in H107  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2629.897309
    K  =RANK(H107,$H$5:$H$523)   <- as written in K107  (pattern 2 of 2 in this row)
        values: K=107
[108] B="sn Lusambo Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=161048  fmt #,##0
    E  entered values: E=0.2967593345  fmt 0%
    F:G  entered values: F=222, G=39.82154968  fmt 0
    H  =F108*E108*G108   <- as written in H108  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2623.466481
    K  =RANK(H108,$H$5:$H$523)   <- as written in K108  (pattern 2 of 2 in this row)
        values: K=108
[109] B="sn Djalo Ndjeka Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=124975  fmt #,##0
    E  entered values: E=0.3244356649  fmt 0%
    F:G  entered values: F=221.4, G=36.42622324  fmt 0
    H  =F109*E109*G109   <- as written in H109  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2616.497663
    K  =RANK(H109,$H$5:$H$523)   <- as written in K109  (pattern 2 of 2 in this row)
        values: K=109
[110] B="ks Ndjoko Mpunda Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=216198  fmt #,##0
    E  entered values: E=0.4164647687  fmt 0%
    F:G  entered values: F=300, G=20.87702944  fmt 0
    H  =F110*E110*G110   <- as written in H110  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2608.364171
    K  =RANK(H110,$H$5:$H$523)   <- as written in K110  (pattern 2 of 2 in this row)
        values: K=110
[111] B="kc Nselo Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=107465  fmt #,##0
    E  entered values: E=0.3937047438  fmt 0%
    F:G  entered values: F=357.3, G=18.33567113  fmt 0
    H  =F111*E111*G111   <- as written in H111  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2579.291784
    K  =RANK(H111,$H$5:$H$523)   <- as written in K111  (pattern 2 of 2 in this row)
        values: K=111
[112] B="sn Wembo Nyama Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=128053  fmt #,##0
    E  entered values: E=0.2410478166  fmt 0%
    F:G  entered values: F=440.6, G=24.14292612  fmt 0
    H  =F112*E112*G112   <- as written in H112  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2564.115596
    K  =RANK(H112,$H$5:$H$523)   <- as written in K112  (pattern 2 of 2 in this row)
        values: K=112
[113] B="md Pendjwa Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=128618  fmt #,##0
    E  entered values: E=0.5397306143  fmt 0%
    F:G  entered values: F=258.6, G=18.34330952  fmt 0
    H  =F113*E113*G113   <- as written in H113  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2560.255262
    K  =RANK(H113,$H$5:$H$523)   <- as written in K113  (pattern 2 of 2 in this row)
        values: K=113
[114] B="tu Monkoto Zone de Santé" | C="Tshuapa" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=190850  fmt #,##0
    E  entered values: E=0.5999053373  fmt 0%
    F:G  entered values: F=155.4, G=26.81033602  fmt 0
    H  =F114*E114*G114   <- as written in H114  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2499.401335
    K  =RANK(H114,$H$5:$H$523)   <- as written in K114  (pattern 2 of 2 in this row)
        values: K=115
[115] B="it Rimba Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=256192  fmt #,##0
    E  entered values: E=0.5424421412  fmt 0%
    F:G  entered values: F=361.3, G=12.69303998  fmt 0
    H  =F115*E115*G115   <- as written in H115  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2487.637135
    K  =RANK(H115,$H$5:$H$523)   <- as written in K115  (pattern 2 of 2 in this row)
        values: K=116
[116] B="bu Buta Zone de Santé" | C="Bas-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=280433  fmt #,##0
    E  entered values: E=0.626480137  fmt 0%
    F:G  entered values: F=235.9, G=16.6440248  fmt 0
    H  =F116*E116*G116   <- as written in H116  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2459.764905
    K  =RANK(H116,$H$5:$H$523)   <- as written in K116  (pattern 2 of 2 in this row)
        values: K=117
[117] B="hu Watsa Zone de Santé" | C="Haut-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=327231  fmt #,##0
    E  entered values: E=0.5801705004  fmt 0%
    F:G  entered values: F=209.3, G=19.81242208  fmt 0
    H  =F117*E117*G117   <- as written in H117  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2405.816187
    K  =RANK(H117,$H$5:$H$523)   <- as written in K117  (pattern 2 of 2 in this row)
        values: K=118
[118] B="mn Kunda Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=385946  fmt #,##0
    E  entered values: E=0.2939200422  fmt 0%
    F:G  entered values: F=244.3, G=32.40626559  fmt 0
    H  =F118*E118*G118   <- as written in H118  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2326.921087
    K  =RANK(H118,$H$5:$H$523)   <- as written in K118  (pattern 2 of 2 in this row)
        values: K=119
[119] B="mg Boso Manzi Zone de Santé" | C="Mongala" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=187713  fmt #,##0
    E  entered values: E=0.3364428413  fmt 0%
    F:G  entered values: F=327.7, G=20.82589551  fmt 0
    H  =F119*E119*G119   <- as written in H119  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2296.103278
    K  =RANK(H119,$H$5:$H$523)   <- as written in K119  (pattern 2 of 2 in this row)
        values: K=120
[120] B="su Bokonzi Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=258455  fmt #,##0
    E  entered values: E=0.4326694152  fmt 0%
    F:G  entered values: F=482.2, G=10.88518309  fmt 0
    H  =F120*E120*G120   <- as written in H120  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2271.010493
    K  =RANK(H120,$H$5:$H$523)   <- as written in K120  (pattern 2 of 2 in this row)
        values: K=121
[121] B="kc Gombe Matadi Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=127703  fmt #,##0
    E  entered values: E=0.2891717992  fmt 0%
    F:G  entered values: F=391, G=19.89383924  fmt 0
    H  =F121*E121*G121   <- as written in H121  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2249.320279
    K  =RANK(H121,$H$5:$H$523)   <- as written in K121  (pattern 2 of 2 in this row)
        values: K=122
[122] B="sn Kole Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=165038  fmt #,##0
    E  entered values: E=0.2155659575  fmt 0%
    F:G  entered values: F=275.2, G=37.69269592  fmt 0
    H  =F122*E122*G122   <- as written in H122  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2236.072126
    K  =RANK(H122,$H$5:$H$523)   <- as written in K122  (pattern 2 of 2 in this row)
        values: K=123
[123] B="su Bulu Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=170025  fmt #,##0
    E  entered values: E=0.3412450275  fmt 0%
    F:G  entered values: F=434.1, G=14.83514446  fmt 0
    H  =F123*E123*G123   <- as written in H123  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2197.596208
    K  =RANK(H123,$H$5:$H$523)   <- as written in K123  (pattern 2 of 2 in this row)
        values: K=124
[124] B="su Kungu Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=259898  fmt #,##0
    E  entered values: E=0.460539436  fmt 0%
    F:G  entered values: F=241.3, G=19.63939057  fmt 0
    H  =F124*E124*G124   <- as written in H124  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2182.489454
    K  =RANK(H124,$H$5:$H$523)   <- as written in K124  (pattern 2 of 2 in this row)
        values: K=125
[125] B="hl Mukanga Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=306129  fmt #,##0
    E  entered values: E=0.359228089  fmt 0%
    F:G  entered values: F=240.9, G=25.15889284  fmt 0
    H  =F125*E125*G125   <- as written in H125  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2177.201442
    K  =RANK(H125,$H$5:$H$523)   <- as written in K125  (pattern 2 of 2 in this row)
        values: K=126
[126] B="kg Boko Zone de Santé" | C="Kwango" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=254298  fmt #,##0
    E  entered values: E=0.4136431502  fmt 0%
    F:G  entered values: F=286.9, G=18.18440569  fmt 0
    H  =F126*E126*G126   <- as written in H126  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2158.020157
    K  =RANK(H126,$H$5:$H$523)   <- as written in K126  (pattern 2 of 2 in this row)
        values: K=127
[127] B="kn Maluku 1 Zone de Santé" | C="Kinshasa" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=336187  fmt #,##0
    E  entered values: E=0.252404983  fmt 0%
    F:G  entered values: F=222.4, G=38.36534668  fmt 0
    H  =F127*E127*G127   <- as written in H127  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2153.63368
    K  =RANK(H127,$H$5:$H$523)   <- as written in K127  (pattern 2 of 2 in this row)
        values: K=128
[128] B="eq Bolomba Zone de Santé" | C="Equateur" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=323978  fmt #,##0
    E  entered values: E=0.3747092522  fmt 0%
    F:G  entered values: F=280.5, G=20.46657591  fmt 0
    H  =F128*E128*G128   <- as written in H128  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2151.158807
    K  =RANK(H128,$H$5:$H$523)   <- as written in K128  (pattern 2 of 2 in this row)
        values: K=129
[129] B="hl Kaniama Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=365810  fmt #,##0
    E  entered values: E=0.6208013534  fmt 0%
    F:G  entered values: F=207.4, G=16.66866496  fmt 0
    H  =F129*E129*G129   <- as written in H129  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2146.160633
    K  =RANK(H129,$H$5:$H$523)   <- as written in K129  (pattern 2 of 2 in this row)
        values: K=130
[130] B="tn Kansimba Zone de Santé" | C="Tanganyika" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=236371  fmt #,##0
    E  entered values: E=0.3257186699  fmt 0%
    F:G  entered values: F=152.7, G=42.51855001  fmt 0
    H  =F130*E130*G130   <- as written in H130  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2114.755364
    K  =RANK(H130,$H$5:$H$523)   <- as written in K130  (pattern 2 of 2 in this row)
        values: K=133
[131] B="kl Mukedi Zone de Santé" | C="KWILU" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=276077  fmt #,##0
    E  entered values: E=0.3033962495  fmt 0%
    F:G  entered values: F=306.6, G=22.72242471  fmt 0
    H  =F131*E131*G131   <- as written in H131  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2113.669261
    K  =RANK(H131,$H$5:$H$523)   <- as written in K131  (pattern 2 of 2 in this row)
        values: K=134
[132] B="hu Wamba Zone de Santé" | C="Haut-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=148977  fmt #,##0
    E  entered values: E=0.4266278882  fmt 0%
    F:G  entered values: F=336.9, G=14.2594177  fmt 0
    H  =F132*E132*G132   <- as written in H132  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2049.519446
    K  =RANK(H132,$H$5:$H$523)   <- as written in K132  (pattern 2 of 2 in this row)
        values: K=135
[133] B="eq Makanza Zone de Santé" | C="Equateur" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=172440  fmt #,##0
    E  entered values: E=0.2861676986  fmt 0%
    F:G  entered values: F=226.5, G=31.22519874  fmt 0
    H  =F133*E133*G133   <- as written in H133  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2023.923198
    K  =RANK(H133,$H$5:$H$523)   <- as written in K133  (pattern 2 of 2 in this row)
        values: K=136
[134] B="lm Kabinda Zone de Santé" | C="Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=537210  fmt #,##0
    E  entered values: E=0.3906191766  fmt 0%
    F:G  entered values: F=244.4, G=21.07460659  fmt 0
    H  =F134*E134*G134   <- as written in H134  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2011.936354
    K  =RANK(H134,$H$5:$H$523)   <- as written in K134  (pattern 2 of 2 in this row)
        values: K=137
[135] B="ks Kanzala Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=337767  fmt #,##0
    E  entered values: E=0.2769403921  fmt 0%
    F:G  entered values: F=396.9, G=18.14158862  fmt 0
    H  =F135*E135*G135   <- as written in H135  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1994.080637
    K  =RANK(H135,$H$5:$H$523)   <- as written in K135  (pattern 2 of 2 in this row)
        values: K=138
[136] B="ks Kakenge Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=231404  fmt #,##0
    E  entered values: E=0.1803261566  fmt 0%
    F:G  entered values: F=384, G=28.37906201  fmt 0
    H  =F136*E136*G136   <- as written in H136  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1965.115077
    K  =RANK(H136,$H$5:$H$523)   <- as written in K136  (pattern 2 of 2 in this row)
        values: K=139
[137] B="sk Bunyakiri Zone de Santé" | C="Sud-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=388092  fmt #,##0
    E  entered values: E=0.2536874756  fmt 0%
    F:G  entered values: F=334.8, G=22.99265296  fmt 0
    H  =F137*E137*G137   <- as written in H137  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1952.87102
    K  =RANK(H137,$H$5:$H$523)   <- as written in K137  (pattern 2 of 2 in this row)
        values: K=140
[138] B="kr Ndekesha Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=264979  fmt #,##0
    E  entered values: E=0.5477641838  fmt 0%
    F:G  entered values: F=216.3, G=16.40044927  fmt 0
    H  =F138*E138*G138   <- as written in H138  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1943.148075
    K  =RANK(H138,$H$5:$H$523)   <- as written in K138  (pattern 2 of 2 in this row)
        values: K=141
[139] B="kl Pay Kongila Zone de Santé" | C="KWILU" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=194499  fmt #,##0
    E  entered values: E=0.4700512862  fmt 0%
    F:G  entered values: F=185.2, G=22.27595012  fmt 0
    H  =F139*E139*G139   <- as written in H139  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1939.199384
    K  =RANK(H139,$H$5:$H$523)   <- as written in K139  (pattern 2 of 2 in this row)
        values: K=142
[140] B="ks Tshikapa Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=485315  fmt #,##0
    E  entered values: E=0.2399633906  fmt 0%
    F:G  entered values: F=203.2, G=39.65575242  fmt 0
    H  =F140*E140*G140   <- as written in H140  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1933.636734
    K  =RANK(H140,$H$5:$H$523)   <- as written in K140  (pattern 2 of 2 in this row)
        values: K=143
[141] B="bu Bili Zone de Santé" | C="Bas-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=84901  fmt #,##0
    E  entered values: E=0.5100565394  fmt 0%
    F:G  entered values: F=113.6, G=33.21113339  fmt 0
    H  =F141*E141*G141   <- as written in H141  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1924.333535
    K  =RANK(H141,$H$5:$H$523)   <- as written in K141  (pattern 2 of 2 in this row)
        values: K=144
[142] B="it Bunia Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=708605  fmt #,##0
    E  entered values: E=0.2916082988  fmt 0%
    F:G  entered values: F=214.8, G=30.70638025  fmt 0
    H  =F142*E142*G142   <- as written in H142  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1923.369744
    K  =RANK(H142,$H$5:$H$523)   <- as written in K142  (pattern 2 of 2 in this row)
        values: K=145
[143] B="kc Kibunzi Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=84322  fmt #,##0
    E  entered values: E=0.2918577242  fmt 0%
    F:G  entered values: F=160, G=41.1311054  fmt 0
    H  =F143*E143*G143   <- as written in H143  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1920.70893
    K  =RANK(H143,$H$5:$H$523)   <- as written in K143  (pattern 2 of 2 in this row)
        values: K=146
[144] B="su Mbaya Zone de Santé" | C="Sud-Ubangi" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=95552  fmt #,##0
    E  entered values: E=0.3409185206  fmt 0%
    F:G  entered values: F=381.3, G=14.74201474  fmt 0
    H  =F144*E144*G144   <- as written in H144  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1916.347399
    K  =RANK(H144,$H$5:$H$523)   <- as written in K144  (pattern 2 of 2 in this row)
        values: K=147
[145] B="tp Yabaondo Zone de Santé" | C="Tshopo" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=226800  fmt #,##0
    E  entered values: E=0.6305436302  fmt 0%
    F:G  entered values: F=238.7, G=12.72361758  fmt 0
    H  =F145*E145*G145   <- as written in H145  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1915.041409
    K  =RANK(H145,$H$5:$H$523)   <- as written in K145  (pattern 2 of 2 in this row)
        values: K=148
[146] B="kg Feshi Zone de Santé" | C="Kwango" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=185471  fmt #,##0
    E  entered values: E=0.4168049581  fmt 0%
    F:G  entered values: F=329.7, G=13.84226736  fmt 0
    H  =F146*E146*G146   <- as written in H146  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1902.212613
    K  =RANK(H146,$H$5:$H$523)   <- as written in K146  (pattern 2 of 2 in this row)
        values: K=149
[147] B="nk Pinga Zone de Santé" | C="Nord-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=214664  fmt #,##0
    E  entered values: E=0.3215036334  fmt 0%
    F:G  entered values: F=350.4, G=16.72051657  fmt 0
    H  =F147*E147*G147   <- as written in H147  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1883.647673
    K  =RANK(H147,$H$5:$H$523)   <- as written in K147  (pattern 2 of 2 in this row)
        values: K=150
[148] B="hk Lukafu Zone de Santé" | C="Haut-Katanga" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=164532  fmt #,##0
    E  entered values: E=0.4364319566  fmt 0%
    F:G  entered values: F=220.1, G=19.50850393  fmt 0
    H  =F148*E148*G148   <- as written in H148  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1873.961013
    K  =RANK(H148,$H$5:$H$523)   <- as written in K148  (pattern 2 of 2 in this row)
        values: K=151
[149] B="kl Kingandu Zone de Santé" | C="KWILU" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=136442  fmt #,##0
    E  entered values: E=0.3261082257  fmt 0%
    F:G  entered values: F=284.2, G=20.16441756  fmt 0
    H  =F149*E149*G149   <- as written in H149  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1868.837367
    K  =RANK(H149,$H$5:$H$523)   <- as written in K149  (pattern 2 of 2 in this row)
        values: K=152
[150] B="hl Malemba Nkulu Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=515075  fmt #,##0
    E  entered values: E=0.3417727181  fmt 0%
    F:G  entered values: F=217.9, G=25.0808298  fmt 0
    H  =F150*E150*G150   <- as written in H150  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1867.826461
    K  =RANK(H150,$H$5:$H$523)   <- as written in K150  (pattern 2 of 2 in this row)
        values: K=153
[151] B="mg Binga Zone de Santé" | C="Mongala" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=384356  fmt #,##0
    E  entered values: E=0.2699328681  fmt 0%
    F:G  entered values: F=355.8, G=19.08605935  fmt 0
    H  =F151*E151*G151   <- as written in H151  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1833.065497
    K  =RANK(H151,$H$5:$H$523)   <- as written in K151  (pattern 2 of 2 in this row)
        values: K=155
[152] B="ke Bibanga Zone de Santé" | C="Kasaï-Oriental" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=210396  fmt #,##0
    E  entered values: E=0.3278251595  fmt 0%
    F:G  entered values: F=306.5, G=18.18462352  fmt 0
    H  =F152*E152*G152   <- as written in H152  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1827.162083
    K  =RANK(H152,$H$5:$H$523)   <- as written in K152  (pattern 2 of 2 in this row)
        values: K=157
[153] B="kl Ipamu Zone de Santé" | C="KWILU" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=283914  fmt #,##0
    E  entered values: E=0.3172649432  fmt 0%
    F:G  entered values: F=224.1, G=25.49422374  fmt 0
    H  =F153*E153*G153   <- as written in H153  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1812.615694
    K  =RANK(H153,$H$5:$H$523)   <- as written in K153  (pattern 2 of 2 in this row)
        values: K=158
[154] B="sn Tshudi Loto Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=87675  fmt #,##0
    E  entered values: E=0.3876785844  fmt 0%
    F:G  entered values: F=109.8, G=42.43120453  fmt 0
    H  =F154*E154*G154   <- as written in H154  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1806.17369
    K  =RANK(H154,$H$5:$H$523)   <- as written in K154  (pattern 2 of 2 in this row)
        values: K=159
[155] B="ks Dekese Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=247551  fmt #,##0
    E  entered values: E=0.3356361262  fmt 0%
    F:G  entered values: F=244.9, G=21.83739873  fmt 0
    H  =F155*E155*G155   <- as written in H155  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1794.974938
    K  =RANK(H155,$H$5:$H$523)   <- as written in K155  (pattern 2 of 2 in this row)
        values: K=160
[156] B="hk Kambove Zone de Santé" | C="Haut-Katanga" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=272077  fmt #,##0
    E  entered values: E=0.3363402159  fmt 0%
    F:G  entered values: F=201.7, G=26.41770884  fmt 0
    H  =F156*E156*G156   <- as written in H156  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1792.172653
    K  =RANK(H156,$H$5:$H$523)   <- as written in K156  (pattern 2 of 2 in this row)
        values: K=161
[157] B="lm Tshofa Zone de Santé" | C="Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=193543  fmt #,##0
    E  entered values: E=0.2497404321  fmt 0%
    F:G  entered values: F=244.1, G=29.25455731  fmt 0
    H  =F157*E157*G157   <- as written in H157  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1783.405776
    K  =RANK(H157,$H$5:$H$523)   <- as written in K157  (pattern 2 of 2 in this row)
        values: K=162
[158] B="hl Kinkondja Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=368448  fmt #,##0
    E  entered values: E=0.2771491725  fmt 0%
    F:G  entered values: F=255.1, G=25.12555115  fmt 0
    H  =F158*E158*G158   <- as written in H158  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1776.395409
    K  =RANK(H158,$H$5:$H$523)   <- as written in K158  (pattern 2 of 2 in this row)
        values: K=163
[159] B="it Adi Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=259331  fmt #,##0
    E  entered values: E=0.2642610307  fmt 0%
    F:G  entered values: F=247.6, G=26.83898673  fmt 0
    H  =F159*E159*G159   <- as written in H159  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1756.102578
    K  =RANK(H159,$H$5:$H$523)   <- as written in K159  (pattern 2 of 2 in this row)
        values: K=164
[160] B="mg Yamongili Zone de Santé" | C="Mongala" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=203046  fmt #,##0
    E  entered values: E=0.5933970001  fmt 0%
    F:G  entered values: F=289.9, G=10.10600072  fmt 0
    H  =F160*E160*G160   <- as written in H160  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1738.492761
    K  =RANK(H160,$H$5:$H$523)   <- as written in K160  (pattern 2 of 2 in this row)
        values: K=165
[161] B="kc Muanda Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=337177  fmt #,##0
    E  entered values: E=0.2055241228  fmt 0%
    F:G  entered values: F=407.1, G=20.45397855  fmt 0
    H  =F161*E161*G161   <- as written in H161  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1711.36128
    K  =RANK(H161,$H$5:$H$523)   <- as written in K161  (pattern 2 of 2 in this row)
        values: K=166
[162] B="hk Mufunga Sampwe Zone de Santé" | C="Haut-Katanga" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=254949  fmt #,##0
    E  entered values: E=0.5882720475  fmt 0%
    F:G  entered values: F=144.6, G=20.09727079  fmt 0
    H  =F162*E162*G162   <- as written in H162  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1709.557017
    K  =RANK(H162,$H$5:$H$523)   <- as written in K162  (pattern 2 of 2 in this row)
        values: K=167
[163] B="bu Poko Zone de Santé" | C="Bas-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=152939  fmt #,##0
    E  entered values: E=0.4614961376  fmt 0%
    F:G  entered values: F=258, G=14.16755495  fmt 0
    H  =F163*E163*G163   <- as written in H163  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1686.874147
    K  =RANK(H163,$H$5:$H$523)   <- as written in K163  (pattern 2 of 2 in this row)
        values: K=168
[164] B="nk Manguredjipa Zone de Santé" | C="Nord-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=103311  fmt #,##0
    E  entered values: E=0.4272679804  fmt 0%
    F:G  entered values: F=313.8, G=12.29421166  fmt 0
    H  =F164*E164*G164   <- as written in H164  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1648.367233
    K  =RANK(H164,$H$5:$H$523)   <- as written in K164  (pattern 2 of 2 in this row)
        values: K=169
[165] B="tn Mbulula Zone de Santé" | C="Tanganyika" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=293767  fmt #,##0
    E  entered values: E=0.4415612158  fmt 0%
    F:G  entered values: F=100.8, G=37.03356669  fmt 0
    H  =F165*E165*G165   <- as written in H165  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1648.340743
    K  =RANK(H165,$H$5:$H$523)   <- as written in K165  (pattern 2 of 2 in this row)
        values: K=170
[166] B="it Aru Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=241665  fmt #,##0
    E  entered values: E=0.3548718638  fmt 0%
    F:G  entered values: F=246.3, G=18.35724999  fmt 0
    H  =F166*E166*G166   <- as written in H166  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1604.514335
    K  =RANK(H166,$H$5:$H$523)   <- as written in K166  (pattern 2 of 2 in this row)
        values: K=172
[167] B="mn Ferekeni Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=61725  fmt #,##0
    E  entered values: E=0.4259745301  fmt 0%
    F:G  entered values: F=219.4, G=17.14223379  fmt 0
    H  =F167*E167*G167   <- as written in H167  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1602.092803
    K  =RANK(H167,$H$5:$H$523)   <- as written in K167  (pattern 2 of 2 in this row)
        values: K=173
[168] B="kl Koshibanda Zone de Santé" | C="KWILU" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=276926  fmt #,##0
    E  entered values: E=0.2788197661  fmt 0%
    F:G  entered values: F=165.2, G=34.63872211  fmt 0
    H  =F168*E168*G168   <- as written in H168  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1595.495057
    K  =RANK(H168,$H$5:$H$523)   <- as written in K168  (pattern 2 of 2 in this row)
        values: K=174
[169] B="it Nizi Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=237910  fmt #,##0
    E  entered values: E=0.3075590402  fmt 0%
    F:G  entered values: F=300.2, G=17.21036392  fmt 0
    H  =F169*E169*G169   <- as written in H169  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1589.019543
    K  =RANK(H169,$H$5:$H$523)   <- as written in K169  (pattern 2 of 2 in this row)
        values: K=175
[170] B="ks Banga Lubaka Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=195770  fmt #,##0
    E  entered values: E=0.3441257825  fmt 0%
    F:G  entered values: F=315.9, G=14.57350634  fmt 0
    H  =F170*E170*G170   <- as written in H170  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1584.276178
    K  =RANK(H170,$H$5:$H$523)   <- as written in K170  (pattern 2 of 2 in this row)
        values: K=176
[171] B="kr Kalomba Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=293433  fmt #,##0
    E  entered values: E=0.4130273274  fmt 0%
    F:G  entered values: F=217.9, G=17.31487093  fmt 0
    H  =F171*E171*G171   <- as written in H171  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1558.315089
    K  =RANK(H171,$H$5:$H$523)   <- as written in K171  (pattern 2 of 2 in this row)
        values: K=177
[172] B="hl Kayamba Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=132488  fmt #,##0
    E  entered values: E=0.3887467537  fmt 0%
    F:G  entered values: F=356.5, G=11.15742327  fmt 0
    H  =F172*E172*G172   <- as written in H172  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1546.287405
    K  =RANK(H172,$H$5:$H$523)   <- as written in K172  (pattern 2 of 2 in this row)
        values: K=178
[173] B="kr Mikalayi Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=297254  fmt #,##0
    E  entered values: E=0.5079996842  fmt 0%
    F:G  entered values: F=233.2, G=12.77101927  fmt 0
    H  =F173*E173*G173   <- as written in H173  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1512.92552
    K  =RANK(H173,$H$5:$H$523)   <- as written in K173  (pattern 2 of 2 in this row)
        values: K=180
[174] B="bu Ango Zone de Santé" | C="Bas-Uele" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=131848  fmt #,##0
    E  entered values: E=0.5164848705  fmt 0%
    F:G  entered values: F=145.2, G=20.084044  fmt 0
    H  =F174*E174*G174   <- as written in H174  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1506.174826
    K  =RANK(H174,$H$5:$H$523)   <- as written in K174  (pattern 2 of 2 in this row)
        values: K=181
[175] B="sn Omendjadi Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=199428  fmt #,##0
    E  entered values: E=0.3816762698  fmt 0%
    F:G  entered values: F=182.7, G=21.31298654  fmt 0
    H  =F175*E175*G175   <- as written in H175  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1486.202601
    K  =RANK(H175,$H$5:$H$523)   <- as written in K175  (pattern 2 of 2 in this row)
        values: K=182
[176] B="sk Kitutu Zone de Santé" | C="Sud-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=206392  fmt #,##0
    E  entered values: E=0.23344645  fmt 0%
    F:G  entered values: F=268.6, G=23.63391072  fmt 0
    H  =F176*E176*G176   <- as written in H176  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1481.934037
    K  =RANK(H176,$H$5:$H$523)   <- as written in K176  (pattern 2 of 2 in this row)
        values: K=183
[177] B="mg Lisala Zone de Santé" | C="Mongala" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=453308  fmt #,##0
    E  entered values: E=0.2578890054  fmt 0%
    F:G  entered values: F=407.5, G=14.08321011  fmt 0
    H  =F177*E177*G177   <- as written in H177  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1480.001307
    K  =RANK(H177,$H$5:$H$523)   <- as written in K177  (pattern 2 of 2 in this row)
        values: K=184
[178] B="mg Bosondjo Zone de Santé" | C="Mongala" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=278770  fmt #,##0
    E  entered values: E=0.3907657248  fmt 0%
    F:G  entered values: F=270.7, G=13.96104135  fmt 0
    H  =F178*E178*G178   <- as written in H178  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1476.802887
    K  =RANK(H178,$H$5:$H$523)   <- as written in K178  (pattern 2 of 2 in this row)
        values: K=185
[179] B="ke Kabeya Kamwanga Zone de Santé" | C="Kasaï-Oriental" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=274680  fmt #,##0
    E  entered values: E=0.3126425049  fmt 0%
    F:G  entered values: F=253, G=18.57684481  fmt 0
    H  =F179*E179*G179   <- as written in H179  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1469.401557
    K  =RANK(H179,$H$5:$H$523)   <- as written in K179  (pattern 2 of 2 in this row)
        values: K=186
[180] B="mn Alunguli Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=221928  fmt #,##0
    E  entered values: E=0.1737137089  fmt 0%
    F:G  entered values: F=168.1, G=49.27594529  fmt 0
    H  =F180*E180*G180   <- as written in H180  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1438.920403
    K  =RANK(H180,$H$5:$H$523)   <- as written in K180  (pattern 2 of 2 in this row)
        values: K=187
[181] B="it Biringi Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=131381  fmt #,##0
    E  entered values: E=0.4920183907  fmt 0%
    F:G  entered values: F=270.5, G=10.69168521  fmt 0
    H  =F181*E181*G181   <- as written in H181  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1422.966806
    K  =RANK(H181,$H$5:$H$523)   <- as written in K181  (pattern 2 of 2 in this row)
        values: K=188
[182] B="nk Itebero Zone de Santé" | C="Nord-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=234132  fmt #,##0
    E  entered values: E=0.3316486058  fmt 0%
    F:G  entered values: F=363.2, G=11.65690401  fmt 0
    H  =F182*E182*G182   <- as written in H182  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1404.129733
    K  =RANK(H182,$H$5:$H$523)   <- as written in K182  (pattern 2 of 2 in this row)
        values: K=189
[183] B="eq Lotumbe Zone de Santé" | C="Equateur" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=157768  fmt #,##0
    E  entered values: E=0.5508691831  fmt 0%
    F:G  entered values: F=240.4, G=10.56717553  fmt 0
    H  =F183*E183*G183   <- as written in H183  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1399.399978
    K  =RANK(H183,$H$5:$H$523)   <- as written in K183  (pattern 2 of 2 in this row)
        values: K=190
[184] B="tu Lingomo Zone de Santé" | C="Tshuapa" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=167786  fmt #,##0
    E  entered values: E=0.570999035  fmt 0%
    F:G  entered values: F=241, G=10.12200389  fmt 0
    H  =F184*E184*G184   <- as written in H184  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1392.896723
    K  =RANK(H184,$H$5:$H$523)   <- as written in K184  (pattern 2 of 2 in this row)
        values: K=191
[185] B="ks Ilebo Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=259130  fmt #,##0
    E  entered values: E=0.2847323658  fmt 0%
    F:G  entered values: F=398, G=12.22143556  fmt 0
    H  =F185*E185*G185   <- as written in H185  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1384.975627
    K  =RANK(H185,$H$5:$H$523)   <- as written in K185  (pattern 2 of 2 in this row)
        values: K=193
[186] B="hl Mulongo Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=429489  fmt #,##0
    E  entered values: E=0.390398159  fmt 0%
    F:G  entered values: F=260.5, G=13.25510119  fmt 0
    H  =F186*E186*G186   <- as written in H186  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1348.02683
    K  =RANK(H186,$H$5:$H$523)   <- as written in K186  (pattern 2 of 2 in this row)
        values: K=197
[187] B="ll Kasaji Zone de Santé" | C="Lualaba" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=361425  fmt #,##0
    E  entered values: E=0.4535914795  fmt 0%
    F:G  entered values: F=277, G=10.69296921  fmt 0
    H  =F187*E187*G187   <- as written in H187  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1343.516404
    K  =RANK(H187,$H$5:$H$523)   <- as written in K187  (pattern 2 of 2 in this row)
        values: K=198
[188] B="nk Kibua Zone de Santé" | C="Nord-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=142936  fmt #,##0
    E  entered values: E=0.2571314624  fmt 0%
    F:G  entered values: F=440, G=11.81570455  fmt 0
    H  =F188*E188*G188   <- as written in H188  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1336.803332
    K  =RANK(H188,$H$5:$H$523)   <- as written in K188  (pattern 2 of 2 in this row)
        values: K=200
[189] B="md Bosobe Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=170477  fmt #,##0
    E  entered values: E=0.2273545415  fmt 0%
    F:G  entered values: F=286.7, G=20.48516808  fmt 0
    H  =F189*E189*G189   <- as written in H189  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1335.275432
    K  =RANK(H189,$H$5:$H$523)   <- as written in K189  (pattern 2 of 2 in this row)
        values: K=201
[190] B="kr Bena Tshadi Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=139005  fmt #,##0
    E  entered values: E=0.2339654906  fmt 0%
    F:G  entered values: F=357.3, G=15.93048516  fmt 0
    H  =F190*E190*G190   <- as written in H190  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1331.722763
    K  =RANK(H190,$H$5:$H$523)   <- as written in K190  (pattern 2 of 2 in this row)
        values: K=202
[191] B="kr Lubunga Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=137841  fmt #,##0
    E  entered values: E=0.2782935808  fmt 0%
    F:G  entered values: F=338, G=14.03574436  fmt 0
    H  =F191*E191*G191   <- as written in H191  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1320.247454
    K  =RANK(H191,$H$5:$H$523)   <- as written in K191  (pattern 2 of 2 in this row)
        values: K=203
[192] B="kl Vanga Zone de Santé" | C="KWILU" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=379364  fmt #,##0
    E  entered values: E=0.4045380621  fmt 0%
    F:G  entered values: F=201.4, G=16.19592441  fmt 0
    H  =F192*E192*G192   <- as written in H192  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1319.54619
    K  =RANK(H192,$H$5:$H$523)   <- as written in K192  (pattern 2 of 2 in this row)
        values: K=204
[193] B="md Bolobo Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=187564  fmt #,##0
    E  entered values: E=0.1997892652  fmt 0%
    F:G  entered values: F=191.2, G=34.40543114  fmt 0
    H  =F193*E193*G193   <- as written in H193  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1314.277406
    K  =RANK(H193,$H$5:$H$523)   <- as written in K193  (pattern 2 of 2 in this row)
        values: K=205
[194] B="it Bambu Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=139281  fmt #,##0
    E  entered values: E=0.3431486189  fmt 0%
    F:G  entered values: F=173.1, G=21.99835294  fmt 0
    H  =F194*E194*G194   <- as written in H194  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1306.680737
    K  =RANK(H194,$H$5:$H$523)   <- as written in K194  (pattern 2 of 2 in this row)
        values: K=206
[195] B="lm Kalenda Zone de Santé" | C="Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=275882  fmt #,##0
    E  entered values: E=0.5663619592  fmt 0%
    F:G  entered values: F=216.2, G=10.44094186  fmt 0
    H  =F195*E195*G195   <- as written in H195  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1278.466764
    K  =RANK(H195,$H$5:$H$523)   <- as written in K195  (pattern 2 of 2 in this row)
        values: K=207
[196] B="md Banzow Moke Zone de Santé" | C="MAI NDOMBE" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=176545  fmt #,##0
    E  entered values: E=0.2485327082  fmt 0%
    F:G  entered values: F=219, G=23.41293732  fmt 0
    H  =F196*E196*G196   <- as written in H196  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1274.334878
    K  =RANK(H196,$H$5:$H$523)   <- as written in K196  (pattern 2 of 2 in this row)
        values: K=208
[197] B="ke Cilundu Zone de Santé" | C="Kasaï-Oriental" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=246885  fmt #,##0
    E  entered values: E=0.3836346762  fmt 0%
    F:G  entered values: F=273.2, G=12.11837564  fmt 0
    H  =F197*E197*G197   <- as written in H197  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1270.114754
    K  =RANK(H197,$H$5:$H$523)   <- as written in K197  (pattern 2 of 2 in this row)
        values: K=209
[198] B="kc Massa Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=212013  fmt #,##0
    E  entered values: E=0.2200448066  fmt 0%
    F:G  entered values: F=315, G=18.32310293  fmt 0
    H  =F198*E198*G198   <- as written in H198  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1270.049647
    K  =RANK(H198,$H$5:$H$523)   <- as written in K198  (pattern 2 of 2 in this row)
        values: K=210
[199] B="eq Lukolela Zone de Santé" | C="Equateur" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=175721  fmt #,##0
    E  entered values: E=0.2672996867  fmt 0%
    F:G  entered values: F=223.4, G=20.94015643  fmt 0
    H  =F199*E199*G199   <- as written in H199  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1250.436206
    K  =RANK(H199,$H$5:$H$523)   <- as written in K199  (pattern 2 of 2 in this row)
        values: K=212
[200] B="hl Kinda Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=92052  fmt #,##0
    E  entered values: E=0.4493590532  fmt 0%
    F:G  entered values: F=225.9, G=12.29942477  fmt 0
    H  =F200*E200*G200   <- as written in H200  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1248.517192
    K  =RANK(H200,$H$5:$H$523)   <- as written in K200  (pattern 2 of 2 in this row)
        values: K=213
[201] B="sk Kamituga Zone de Santé" | C="Sud-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=311810  fmt #,##0
    E  entered values: E=0.2358931309  fmt 0%
    F:G  entered values: F=251.6, G=20.82182852  fmt 0
    H  =F201*E201*G201   <- as written in H201  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1235.790342
    K  =RANK(H201,$H$5:$H$523)   <- as written in K201  (pattern 2 of 2 in this row)
        values: K=214
[202] B="lm NGandajika Zone de Santé" | C="Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=518410  fmt #,##0
    E  entered values: E=0.4851866141  fmt 0%
    F:G  entered values: F=218.4, G=11.47030148  fmt 0
    H  =F202*E202*G202   <- as written in H202  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1215.447703
    K  =RANK(H202,$H$5:$H$523)   <- as written in K202  (pattern 2 of 2 in this row)
        values: K=218
[203] B="ks Mutena Zone de Santé" | C="Kasaï" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=258907  fmt #,##0
    E  entered values: E=0.3025232611  fmt 0%
    F:G  entered values: F=276.3, G=14.51435863  fmt 0
    H  =F203*E203*G203   <- as written in H203  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1213.214265
    K  =RANK(H203,$H$5:$H$523)   <- as written in K203  (pattern 2 of 2 in this row)
        values: K=219
[204] B="hl Lwamba Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=187731  fmt #,##0
    E  entered values: E=0.3462399667  fmt 0%
    F:G  entered values: F=286.9, G=11.98430057  fmt 0
    H  =F204*E204*G204   <- as written in H204  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1190.475435
    K  =RANK(H204,$H$5:$H$523)   <- as written in K204  (pattern 2 of 2 in this row)
        values: K=220
[205] B="mg Boso Mondanda Zone de Santé" | C="Mongala" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=197612  fmt #,##0
    E  entered values: E=0.3385099213  fmt 0%
    F:G  entered values: F=276.2, G=12.58165494  fmt 0
    H  =F205*E205*G205   <- as written in H205  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1176.33995
    K  =RANK(H205,$H$5:$H$523)   <- as written in K205  (pattern 2 of 2 in this row)
        values: K=223
[206] B="kr Dibaya Zone de Santé" | C="Kasaï-Central" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=292505  fmt #,##0
    E  entered values: E=0.4029284115  fmt 0%
    F:G  entered values: F=219.6, G=12.81728502  fmt 0
    H  =F206*E206*G206   <- as written in H206  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1134.112846
    K  =RANK(H206,$H$5:$H$523)   <- as written in K206  (pattern 2 of 2 in this row)
        values: K=226
[207] B="mn Kailo Zone de Santé" | C="Maniema" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=218335  fmt #,##0
    E  entered values: E=0.2979518679  fmt 0%
    F:G  entered values: F=343, G=10.98683777  fmt 0
    H  =F207*E207*G207   <- as written in H207  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1122.82725
    K  =RANK(H207,$H$5:$H$523)   <- as written in K207  (pattern 2 of 2 in this row)
        values: K=227
[208] B="nk Kibirizi Zone de Santé" | C="Nord-Kivu" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=462542  fmt #,##0
    E  entered values: E=0.1719868911  fmt 0%
    F:G  entered values: F=296.4, G=20.16044766  fmt 0
    H  =F208*E208*G208   <- as written in H208  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1027.717417
    K  =RANK(H208,$H$5:$H$523)   <- as written in K208  (pattern 2 of 2 in this row)
        values: K=240
[209] B="sn Pania Mutombo Zone de Santé" | C="Sankuru" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=137258  fmt #,##0
    E  entered values: E=0.2902670155  fmt 0%
    F:G  entered values: F=90.2, G=37.4748748  fmt 0
    H  =F209*E209*G209   <- as written in H209  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=981.1703497
    K  =RANK(H209,$H$5:$H$523)   <- as written in K209  (pattern 2 of 2 in this row)
        values: K=247
[210] B="it Mambasa Zone de Santé" | C="Ituri" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=148160  fmt #,##0
    E  entered values: E=0.3829352928  fmt 0%
    F:G  entered values: F=212.4, G=11.74772598  fmt 0
    H  =F210*E210*G210   <- as written in H210  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=955.5066514
    K  =RANK(H210,$H$5:$H$523)   <- as written in K210  (pattern 2 of 2 in this row)
        values: K=251
[211] B="hl Songa Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=239700  fmt #,##0
    E  entered values: E=0.3574774079  fmt 0%
    F:G  entered values: F=228.4, G=10.50245495  fmt 0
    H  =F211*E211*G211   <- as written in H211  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=857.502761
    K  =RANK(H211,$H$5:$H$523)   <- as written in K211  (pattern 2 of 2 in this row)
        values: K=265
[212] B="tn Kalemie Zone de Santé" | C="Tanganyika" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=532426  fmt #,##0
    E  entered values: E=0.3266481321  fmt 0%
    F:G  entered values: F=233.9, G=11.14039685  fmt 0
    H  =F212*E212*G212   <- as written in H212  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=851.1597194
    K  =RANK(H212,$H$5:$H$523)   <- as written in K212  (pattern 2 of 2 in this row)
        values: K=267
[213] B="hl Kitenge Zone de Santé" | C="Haut-Lomami" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=369339  fmt #,##0
    E  entered values: E=0.3266447815  fmt 0%
    F:G  entered values: F=227, G=11.19211107  fmt 0
    H  =F213*E213*G213   <- as written in H213  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=829.8767416
    K  =RANK(H213,$H$5:$H$523)   <- as written in K213  (pattern 2 of 2 in this row)
        values: K=268
[214] B="eq Ntondo Zone de Santé" | C="Equateur" | I="1) Élevé 1" | J="Priorité 1a"
    D  entered values: D=80702  fmt #,##0
    E  entered values: E=0.322482555  fmt 0%
    F:G  entered values: F=239.4, G=10.23468124  fmt 0
    H  =F214*E214*G214   <- as written in H214  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=790.1411737
    K  =RANK(H214,$H$5:$H$523)   <- as written in K214  (pattern 2 of 2 in this row)
        values: K=272
[215] B="lm Wikong Zone de Santé" | C="Lomami" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=181288  fmt #,##0
    E  entered values: E=0.7157937433  fmt 0%
    F:G  entered values: F=191.9, G=18.58569727  fmt 0
    H  =F215*E215*G215   <- as written in H215  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2552.946605
    K  =RANK(H215,$H$5:$H$523)   <- as written in K215  (pattern 2 of 2 in this row)
        values: K=114
[216] B="tu Bokungu Zone de Santé" | C="Tshuapa" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=229551  fmt #,##0
    E  entered values: E=0.780970117  fmt 0%
    F:G  entered values: F=163.4, G=16.73396952  fmt 0
    H  =F216*E216*G216   <- as written in H216  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2135.430504
    K  =RANK(H216,$H$5:$H$523)   <- as written in K216  (pattern 2 of 2 in this row)
        values: K=131
[217] B="mg Lolo Zone de Santé" | C="Mongala" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=161551  fmt #,##0
    E  entered values: E=0.6602618908  fmt 0%
    F:G  entered values: F=362.4, G=7.804616988  fmt 0
    H  =F217*E217*G217   <- as written in H217  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1867.48024
    K  =RANK(H217,$H$5:$H$523)   <- as written in K217  (pattern 2 of 2 in this row)
        values: K=154
[218] B="lm Luputa Zone de Santé" | C="Lomami" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=398339  fmt #,##0
    E  entered values: E=0.6333137284  fmt 0%
    F:G  entered values: F=196.4, G=14.70754957  fmt 0
    H  =F218*E218*G218   <- as written in H218  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1829.366436
    K  =RANK(H218,$H$5:$H$523)   <- as written in K218  (pattern 2 of 2 in this row)
        values: K=156
[219] B="tp Banalia Zone de Santé" | C="Tshopo" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=184306  fmt #,##0
    E  entered values: E=0.6014477449  fmt 0%
    F:G  entered values: F=282.3, G=9.54642546  fmt 0
    H  =F219*E219*G219   <- as written in H219  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1620.875153
    K  =RANK(H219,$H$5:$H$523)   <- as written in K219  (pattern 2 of 2 in this row)
        values: K=171
[220] B="it Mongbwalu Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=177512  fmt #,##0
    E  entered values: E=0.5053821046  fmt 0%
    F:G  entered values: F=189.1, G=15.96541645  fmt 0
    H  =F220*E220*G220   <- as written in H220  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1525.779024
    K  =RANK(H220,$H$5:$H$523)   <- as written in K220  (pattern 2 of 2 in this row)
        values: K=179
[221] B="su Bwamanda Zone de Santé" | C="Sud-Ubangi" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=274580  fmt #,##0
    E  entered values: E=0.4533960413  fmt 0%
    F:G  entered values: F=452.8, G=6.768285949  fmt 0
    H  =F221*E221*G221   <- as written in H221  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1389.513724
    K  =RANK(H221,$H$5:$H$523)   <- as written in K221  (pattern 2 of 2 in this row)
        values: K=192
[222] B="mn Tunda Zone de Santé" | C="Maniema" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=97646  fmt #,##0
    E  entered values: E=0.2831245836  fmt 0%
    F:G  entered values: F=197.1, G=24.80679324  fmt 0
    H  =F222*E222*G222   <- as written in H222  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1384.314704
    K  =RANK(H222,$H$5:$H$523)   <- as written in K222  (pattern 2 of 2 in this row)
        values: K=194
[223] B="tu Busanga Zone de Santé" | C="Tshuapa" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=121966  fmt #,##0
    E  entered values: E=0.7358179814  fmt 0%
    F:G  entered values: F=123.3, G=15.07386192  fmt 0
    H  =F223*E223*G223   <- as written in H223  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1367.59658
    K  =RANK(H223,$H$5:$H$523)   <- as written in K223  (pattern 2 of 2 in this row)
        values: K=195
[224] B="hu Gombari Zone de Santé" | C="Haut-Uele" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=127752  fmt #,##0
    E  entered values: E=0.5323943812  fmt 0%
    F:G  entered values: F=308, G=8.242355216  fmt 0
    H  =F224*E224*G224   <- as written in H224  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1351.56055
    K  =RANK(H224,$H$5:$H$523)   <- as written in K224  (pattern 2 of 2 in this row)
        values: K=196
[225] B="hk Kasenga Zone de Santé" | C="Haut-Katanga" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=260226  fmt #,##0
    E  entered values: E=0.486358608  fmt 0%
    F:G  entered values: F=190.2, G=14.49297867  fmt 0
    H  =F225*E225*G225   <- as written in H225  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1340.678894
    K  =RANK(H225,$H$5:$H$523)   <- as written in K225  (pattern 2 of 2 in this row)
        values: K=199
[226] B="tp Basali Zone de Santé" | C="Tshopo" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=128742  fmt #,##0
    E  entered values: E=0.7529108182  fmt 0%
    F:G  entered values: F=155.9, G=10.7999136  fmt 0
    H  =F226*E226*G226   <- as written in H226  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1267.680861
    K  =RANK(H226,$H$5:$H$523)   <- as written in K226  (pattern 2 of 2 in this row)
        values: K=211
[227] B="kr Bilomba Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=125305  fmt #,##0
    E  entered values: E=0.5280522312  fmt 0%
    F:G  entered values: F=295.8, G=7.904999473  fmt 0
    H  =F227*E227*G227   <- as written in H227  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1234.743922
    K  =RANK(H227,$H$5:$H$523)   <- as written in K227  (pattern 2 of 2 in this row)
        values: K=215
[228] B="mn Kalima Zone de Santé" | C="Maniema" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=198082  fmt #,##0
    E  entered values: E=0.2593691167  fmt 0%
    F:G  entered values: F=241.5, G=19.61285415  fmt 0
    H  =F228*E228*G228   <- as written in H228  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1228.50293
    K  =RANK(H228,$H$5:$H$523)   <- as written in K228  (pattern 2 of 2 in this row)
        values: K=216
[229] B="hu Pawa Zone de Santé" | C="Haut-Uele" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=192277  fmt #,##0
    E  entered values: E=0.4248312045  fmt 0%
    F:G  entered values: F=410.9, G=6.976106834  fmt 0
    H  =F229*E229*G229   <- as written in H229  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1217.771127
    K  =RANK(H229,$H$5:$H$523)   <- as written in K229  (pattern 2 of 2 in this row)
        values: K=217
[230] B="md Yumbi Zone de Santé" | C="MAI NDOMBE" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=227234  fmt #,##0
    E  entered values: E=0.1879228997  fmt 0%
    F:G  entered values: F=349, G=18.0863224  fmt 0
    H  =F230*E230*G230   <- as written in H230  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1186.193118
    K  =RANK(H230,$H$5:$H$523)   <- as written in K230  (pattern 2 of 2 in this row)
        values: K=221
[231] B="ll Kapanga Zone de Santé" | C="Lualaba" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=224791  fmt #,##0
    E  entered values: E=0.6513255363  fmt 0%
    F:G  entered values: F=202, G=8.984271909  fmt 0
    H  =F231*E231*G231   <- as written in H231  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1182.040515
    K  =RANK(H231,$H$5:$H$523)   <- as written in K231  (pattern 2 of 2 in this row)
        values: K=222
[232] B="it Mahagi Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=227725  fmt #,##0
    E  entered values: E=0.5217399402  fmt 0%
    F:G  entered values: F=342.1, G=6.392548115  fmt 0
    H  =F232*E232*G232   <- as written in H232  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1140.988228
    K  =RANK(H232,$H$5:$H$523)   <- as written in K232  (pattern 2 of 2 in this row)
        values: K=224
[233] B="ll Lubudi Zone de Santé" | C="Lualaba" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=145300  fmt #,##0
    E  entered values: E=0.566602902  fmt 0%
    F:G  entered values: F=218.9, G=8.998875141  fmt 0
    H  =F233*E233*G233   <- as written in H233  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1116.124862
    K  =RANK(H233,$H$5:$H$523)   <- as written in K233  (pattern 2 of 2 in this row)
        values: K=229
[234] B="kr Bunkonde Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=126523  fmt #,##0
    E  entered values: E=0.4635099227  fmt 0%
    F:G  entered values: F=366.6, G=6.554559424  fmt 0
    H  =F234*E234*G234   <- as written in H234  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1113.768682
    K  =RANK(H234,$H$5:$H$523)   <- as written in K234  (pattern 2 of 2 in this row)
        values: K=230
[235] B="su Ndage Zone de Santé" | C="Sud-Ubangi" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=177107  fmt #,##0
    E  entered values: E=0.308161966  fmt 0%
    F:G  entered values: F=419.8, G=8.596709916  fmt 0
    H  =F235*E235*G235   <- as written in H235  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1112.125356
    K  =RANK(H235,$H$5:$H$523)   <- as written in K235  (pattern 2 of 2 in this row)
        values: K=231
[236] B="it Logo Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=288856  fmt #,##0
    E  entered values: E=0.5132204245  fmt 0%
    F:G  entered values: F=167, G=12.86746167  fmt 0
    H  =F236*E236*G236   <- as written in H236  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1102.841971
    K  =RANK(H236,$H$5:$H$523)   <- as written in K236  (pattern 2 of 2 in this row)
        values: K=232
[237] B="kr Tshikula Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=174006  fmt #,##0
    E  entered values: E=0.4038915917  fmt 0%
    F:G  entered values: F=392.1, G=6.919022279  fmt 0
    H  =F237*E237*G237   <- as written in H237  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1095.737143
    K  =RANK(H237,$H$5:$H$523)   <- as written in K237  (pattern 2 of 2 in this row)
        values: K=233
[238] B="kr Luiza Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=277889  fmt #,##0
    E  entered values: E=0.5313247629  fmt 0%
    F:G  entered values: F=316.6, G=6.458815822  fmt 0
    H  =F238*E238*G238   <- as written in H238  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1086.485333
    K  =RANK(H238,$H$5:$H$523)   <- as written in K238  (pattern 2 of 2 in this row)
        values: K=234
[239] B="tp Bafwagbogbo Zone de Santé" | C="Tshopo" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=83139  fmt #,##0
    E  entered values: E=0.5067683671  fmt 0%
    F:G  entered values: F=191, G=11.06004375  fmt 0
    H  =F239*E239*G239   <- as written in H239  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1070.532139
    K  =RANK(H239,$H$5:$H$523)   <- as written in K239  (pattern 2 of 2 in this row)
        values: K=235
[240] B="bu Viadana Zone de Santé" | C="Bas-Uele" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=130178  fmt #,##0
    E  entered values: E=0.5088455667  fmt 0%
    F:G  entered values: F=268.8, G=7.797270955  fmt 0
    H  =F240*E240*G240   <- as written in H240  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1066.492696
    K  =RANK(H240,$H$5:$H$523)   <- as written in K240  (pattern 2 of 2 in this row)
        values: K=236
[241] B="sk Kimbi Lulenge Zone de Santé" | C="Sud-Kivu" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=417814  fmt #,##0
    E  entered values: E=0.2097654881  fmt 0%
    F:G  entered values: F=274.8, G=18.37710312  fmt 0
    H  =F241*E241*G241   <- as written in H241  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1059.321575
    K  =RANK(H241,$H$5:$H$523)   <- as written in K241  (pattern 2 of 2 in this row)
        values: K=237
[242] B="kr Muetshi Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=163754  fmt #,##0
    E  entered values: E=0.2027993526  fmt 0%
    F:G  entered values: F=282.7, G=18.43448667  fmt 0
    H  =F242*E242*G242   <- as written in H242  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1056.874504
    K  =RANK(H242,$H$5:$H$523)   <- as written in K242  (pattern 2 of 2 in this row)
        values: K=238
[243] B="kr Bena Leka Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=503176  fmt #,##0
    E  entered values: E=0.2620593107  fmt 0%
    F:G  entered values: F=295.1, G=13.51339695  fmt 0
    H  =F243*E243*G243   <- as written in H243  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1045.041021
    K  =RANK(H243,$H$5:$H$523)   <- as written in K243  (pattern 2 of 2 in this row)
        values: K=239
[244] B="mg Yambuku Zone de Santé" | C="Mongala" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=413248  fmt #,##0
    E  entered values: E=0.508252242  fmt 0%
    F:G  entered values: F=262.3, G=7.675254095  fmt 0
    H  =F244*E244*G244   <- as written in H244  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1023.223146
    K  =RANK(H244,$H$5:$H$523)   <- as written in K244  (pattern 2 of 2 in this row)
        values: K=241
[245] B="md Mimia Zone de Santé" | C="MAI NDOMBE" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=74685  fmt #,##0
    E  entered values: E=0.4738225121  fmt 0%
    F:G  entered values: F=281.8, G=7.585526815  fmt 0
    H  =F245*E245*G245   <- as written in H245  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1012.843692
    K  =RANK(H245,$H$5:$H$523)   <- as written in K245  (pattern 2 of 2 in this row)
        values: K=242
[246] B="it Rwampara Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=242708  fmt #,##0
    E  entered values: E=0.2888936094  fmt 0%
    F:G  entered values: F=213.5, G=16.34454297  fmt 0
    H  =F246*E246*G246   <- as written in H246  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1008.111561
    K  =RANK(H246,$H$5:$H$523)   <- as written in K246  (pattern 2 of 2 in this row)
        values: K=243
[247] B="tp Opienge Zone de Santé" | C="Tshopo" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=81110  fmt #,##0
    E  entered values: E=0.4992561213  fmt 0%
    F:G  entered values: F=148.9, G=13.43760918  fmt 0
    H  =F247*E247*G247   <- as written in H247  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=998.9416064
    K  =RANK(H247,$H$5:$H$523)   <- as written in K247  (pattern 2 of 2 in this row)
        values: K=244
[248] B="it Komanda Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=252095  fmt #,##0
    E  entered values: E=0.3030901616  fmt 0%
    F:G  entered values: F=197.4, G=16.60646822  fmt 0
    H  =F248*E248*G248   <- as written in H248  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=993.5649585
    K  =RANK(H248,$H$5:$H$523)   <- as written in K248  (pattern 2 of 2 in this row)
        values: K=245
[249] B="kl Gungu Zone de Santé" | C="KWILU" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=317671  fmt #,##0
    E  entered values: E=0.2741201862  fmt 0%
    F:G  entered values: F=219.8, G=16.16613397  fmt 0
    H  =F249*E249*G249   <- as written in H249  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=974.0357113
    K  =RANK(H249,$H$5:$H$523)   <- as written in K249  (pattern 2 of 2 in this row)
        values: K=249
[250] B="lm Kanda Kanda Zone de Santé" | C="Lomami" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=317988  fmt #,##0
    E  entered values: E=0.5254253919  fmt 0%
    F:G  entered values: F=241.8, G=7.59702486  fmt 0
    H  =F250*E250*G250   <- as written in H250  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=965.1857491
    K  =RANK(H250,$H$5:$H$523)   <- as written in K250  (pattern 2 of 2 in this row)
        values: K=250
[251] B="eq Bikoro Zone de Santé" | C="Equateur" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=195014  fmt #,##0
    E  entered values: E=0.2975392072  fmt 0%
    F:G  entered values: F=345.5, G=9.211283823  fmt 0
    H  =F251*E251*G251   <- as written in H251  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=946.9180987
    K  =RANK(H251,$H$5:$H$523)   <- as written in K251  (pattern 2 of 2 in this row)
        values: K=252
[252] B="ks Nyanga Zone de Santé" | C="Kasaï" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=166448  fmt #,##0
    E  entered values: E=0.3305698029  fmt 0%
    F:G  entered values: F=298.7, G=9.568401312  fmt 0
    H  =F252*E252*G252   <- as written in H252  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=944.7954288
    K  =RANK(H252,$H$5:$H$523)   <- as written in K252  (pattern 2 of 2 in this row)
        values: K=253
[253] B="su Bangabola Zone de Santé" | C="Sud-Ubangi" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=178485  fmt #,##0
    E  entered values: E=0.4289031387  fmt 0%
    F:G  entered values: F=252.3, G=8.696963021  fmt 0
    H  =F253*E253*G253   <- as written in H253  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=941.11804
    K  =RANK(H253,$H$5:$H$523)   <- as written in K253  (pattern 2 of 2 in this row)
        values: K=254
[254] B="md Kwamouth Zone de Santé" | C="MAI NDOMBE" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=286308  fmt #,##0
    E  entered values: E=0.3315750838  fmt 0%
    F:G  entered values: F=142.2, G=19.68073475  fmt 0
    H  =F254*E254*G254   <- as written in H254  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=927.9461892
    K  =RANK(H254,$H$5:$H$523)   <- as written in K254  (pattern 2 of 2 in this row)
        values: K=255
[255] B="hk Pweto Zone de Santé" | C="Haut-Katanga" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=420470  fmt #,##0
    E  entered values: E=0.3346256642  fmt 0%
    F:G  entered values: F=188.6, G=14.59610493  fmt 0
    H  =F255*E255*G255   <- as written in H255  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=921.1660241
    K  =RANK(H255,$H$5:$H$523)   <- as written in K255  (pattern 2 of 2 in this row)
        values: K=256
[256] B="mn Punia Zone de Santé" | C="Maniema" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=139139  fmt #,##0
    E  entered values: E=0.4061039847  fmt 0%
    F:G  entered values: F=196.7, G=11.47603302  fmt 0
    H  =F256*E256*G256   <- as written in H256  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=916.7130206
    K  =RANK(H256,$H$5:$H$523)   <- as written in K256  (pattern 2 of 2 in this row)
        values: K=257
[257] B="it Ariwara Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=276977  fmt #,##0
    E  entered values: E=0.2430116071  fmt 0%
    F:G  entered values: F=228.6, G=16.46613269  fmt 0
    H  =F257*E257*G257   <- as written in H257  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=914.734069
    K  =RANK(H257,$H$5:$H$523)   <- as written in K257  (pattern 2 of 2 in this row)
        values: K=258
[258] B="kr Demba Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=434470  fmt #,##0
    E  entered values: E=0.3408261565  fmt 0%
    F:G  entered values: F=316.6, G=8.086593142  fmt 0
    H  =F258*E258*G258   <- as written in H258  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=872.5883708
    K  =RANK(H258,$H$5:$H$523)   <- as written in K258  (pattern 2 of 2 in this row)
        values: K=260
[259] B="tp Yakusu Zone de Santé" | C="Tshopo" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=203573  fmt #,##0
    E  entered values: E=0.5961692154  fmt 0%
    F:G  entered values: F=140, G=10.41400892  fmt 0
    H  =F259*E259*G259   <- as written in H259  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=869.1916142
    K  =RANK(H259,$H$5:$H$523)   <- as written in K259  (pattern 2 of 2 in this row)
        values: K=261
[260] B="ks Kamonia Zone de Santé" | C="Kasaï" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=489752  fmt #,##0
    E  entered values: E=0.23174213  fmt 0%
    F:G  entered values: F=213.8, G=17.53562049  fmt 0
    H  =F260*E260*G260   <- as written in H260  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=868.8280487
    K  =RANK(H260,$H$5:$H$523)   <- as written in K260  (pattern 2 of 2 in this row)
        values: K=262
[261] B="ke Mukumbi Zone de Santé" | C="Kasaï-Oriental" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=198583  fmt #,##0
    E  entered values: E=0.2786795999  fmt 0%
    F:G  entered values: F=105.6, G=29.1082599  fmt 0
    H  =F261*E261*G261   <- as written in H261  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=856.6143403
    K  =RANK(H261,$H$5:$H$523)   <- as written in K261  (pattern 2 of 2 in this row)
        values: K=266
[262] B="nk Biena Zone de Santé" | C="Nord-Kivu" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=167841  fmt #,##0
    E  entered values: E=0.2910066399  fmt 0%
    F:G  entered values: F=217.4, G=13.09559092  fmt 0
    H  =F262*E262*G262   <- as written in H262  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=828.4905105
    K  =RANK(H262,$H$5:$H$523)   <- as written in K262  (pattern 2 of 2 in this row)
        values: K=269
[263] B="kg Kajiji Zone de Santé" | C="Kwango" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=165921  fmt #,##0
    E  entered values: E=0.2374921107  fmt 0%
    F:G  entered values: F=273.7, G=12.61504371  fmt 0
    H  =F263*E263*G263   <- as written in H263  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=819.9979083
    K  =RANK(H263,$H$5:$H$523)   <- as written in K263  (pattern 2 of 2 in this row)
        values: K=270
[264] B="hl Kabondo Dianda Zone de Santé" | C="Haut-Lomami" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=329320  fmt #,##0
    E  entered values: E=0.2678165956  fmt 0%
    F:G  entered values: F=238.2, G=12.33839207  fmt 0
    H  =F264*E264*G264   <- as written in H264  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=787.1143114
    K  =RANK(H264,$H$5:$H$523)   <- as written in K264  (pattern 2 of 2 in this row)
        values: K=273
[265] B="tn Kiambi Zone de Santé" | C="Tanganyika" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=247549  fmt #,##0
    E  entered values: E=0.3796533852  fmt 0%
    F:G  entered values: F=159.5, G=12.9933578  fmt 0
    H  =F265*E265*G265   <- as written in H265  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=786.8090773
    K  =RANK(H265,$H$5:$H$523)   <- as written in K265  (pattern 2 of 2 in this row)
        values: K=274
[266] B="kr Mutoto Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=176825  fmt #,##0
    E  entered values: E=0.347134342  fmt 0%
    F:G  entered values: F=363, G=6.224557123  fmt 0
    H  =F266*E266*G266   <- as written in H266  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=784.3549873
    K  =RANK(H266,$H$5:$H$523)   <- as written in K266  (pattern 2 of 2 in this row)
        values: K=275
[267] B="kr Kananga Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=419349  fmt #,##0
    E  entered values: E=0.3875840157  fmt 0%
    F:G  entered values: F=295.5, G=6.812490292  fmt 0
    H  =F267*E267*G267   <- as written in H267  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=780.2418478
    K  =RANK(H267,$H$5:$H$523)   <- as written in K267  (pattern 2 of 2 in this row)
        values: K=276
[268] B="lm Kamiji Zone de Santé" | C="Lomami" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=128610  fmt #,##0
    E  entered values: E=0.4184385818  fmt 0%
    F:G  entered values: F=154.7, G=11.96489159  fmt 0
    H  =F268*E268*G268   <- as written in H268  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=774.5167299
    K  =RANK(H268,$H$5:$H$523)   <- as written in K268  (pattern 2 of 2 in this row)
        values: K=277
[269] B="kl Idiofa Zone de Santé" | C="KWILU" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=389576  fmt #,##0
    E  entered values: E=0.2360255876  fmt 0%
    F:G  entered values: F=255.6, G=12.76868654  fmt 0
    H  =F269*E269*G269   <- as written in H269  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=770.3111114
    K  =RANK(H269,$H$5:$H$523)   <- as written in K269  (pattern 2 of 2 in this row)
        values: K=278
[270] B="ll Fungurume Zone de Santé" | C="Lualaba" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=494649  fmt #,##0
    E  entered values: E=0.2736403996  fmt 0%
    F:G  entered values: F=244.7, G=11.22753514  fmt 0
    H  =F270*E270*G270   <- as written in H270  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=751.7935723
    K  =RANK(H270,$H$5:$H$523)   <- as written in K270  (pattern 2 of 2 in this row)
        values: K=279
[271] B="kc Kisantu Zone de Santé" | C="Kongo-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=401096  fmt #,##0
    E  entered values: E=0.3654460769  fmt 0%
    F:G  entered values: F=314.3, G=6.518297793  fmt 0
    H  =F271*E271*G271   <- as written in H271  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=748.6897419
    K  =RANK(H271,$H$5:$H$523)   <- as written in K271  (pattern 2 of 2 in this row)
        values: K=280
[272] B="tp Opala Zone de Santé" | C="Tshopo" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=174871  fmt #,##0
    E  entered values: E=0.4427755207  fmt 0%
    F:G  entered values: F=218, G=7.72797527  fmt 0
    H  =F272*E272*G272   <- as written in H272  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=745.9433037
    K  =RANK(H272,$H$5:$H$523)   <- as written in K272  (pattern 2 of 2 in this row)
        values: K=281
[273] B="it Drodro Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=156092  fmt #,##0
    E  entered values: E=0.3436463562  fmt 0%
    F:G  entered values: F=329.9, G=6.560424241  fmt 0
    H  =F273*E273*G273   <- as written in H273  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=743.7482956
    K  =RANK(H273,$H$5:$H$523)   <- as written in K273  (pattern 2 of 2 in this row)
        values: K=282
[274] B="kl Mosango Zone de Santé" | C="KWILU" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=156855  fmt #,##0
    E  entered values: E=0.4893374962  fmt 0%
    F:G  entered values: F=242.8, G=6.247353552  fmt 0
    H  =F274*E274*G274   <- as written in H274  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=742.2552229
    K  =RANK(H274,$H$5:$H$523)   <- as written in K274  (pattern 2 of 2 in this row)
        values: K=283
[275] B="it Gety Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=271806  fmt #,##0
    E  entered values: E=0.2417650961  fmt 0%
    F:G  entered values: F=150.6, G=20.23312074  fmt 0
    H  =F275*E275*G275   <- as written in H275  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=736.6843544
    K  =RANK(H275,$H$5:$H$523)   <- as written in K275  (pattern 2 of 2 in this row)
        values: K=284
[276] B="kn Maluku 2 Zone de Santé" | C="Kinshasa" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=102671  fmt #,##0
    E  entered values: E=0.3278133846  fmt 0%
    F:G  entered values: F=185.4, G=12.10879285  fmt 0
    H  =F276*E276*G276   <- as written in H276  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=735.9312776
    K  =RANK(H276,$H$5:$H$523)   <- as written in K276  (pattern 2 of 2 in this row)
        values: K=285
[277] B="hu Makoro Zone de Santé" | C="Haut-Uele" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=161643  fmt #,##0
    E  entered values: E=0.5190083096  fmt 0%
    F:G  entered values: F=259, G=5.451109604  fmt 0
    H  =F277*E277*G277   <- as written in H277  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=732.7553358
    K  =RANK(H277,$H$5:$H$523)   <- as written in K277  (pattern 2 of 2 in this row)
        values: K=287
[278] B="kl Bagata Zone de Santé" | C="KWILU" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=237339  fmt #,##0
    E  entered values: E=0.2301446957  fmt 0%
    F:G  entered values: F=247.9, G=12.80670882  fmt 0
    H  =F278*E278*G278   <- as written in H278  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=730.6594941
    K  =RANK(H278,$H$5:$H$523)   <- as written in K278  (pattern 2 of 2 in this row)
        values: K=288
[279] B="it Tchomia Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=117840  fmt #,##0
    E  entered values: E=0.2939718548  fmt 0%
    F:G  entered values: F=217.9, G=11.36225912  fmt 0
    H  =F279*E279*G279   <- as written in H279  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=727.8261782
    K  =RANK(H279,$H$5:$H$523)   <- as written in K279  (pattern 2 of 2 in this row)
        values: K=289
[280] B="eq Basankusu Zone de Santé" | C="Equateur" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=315109  fmt #,##0
    E  entered values: E=0.4038314142  fmt 0%
    F:G  entered values: F=238.7, G=7.535769214  fmt 0
    H  =F280*E280*G280   <- as written in H280  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=726.4071468
    K  =RANK(H280,$H$5:$H$523)   <- as written in K280  (pattern 2 of 2 in this row)
        values: K=290
[281] B="it Nyarambe Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=277940  fmt #,##0
    E  entered values: E=0.5215973881  fmt 0%
    F:G  entered values: F=202.2, G=6.533234951  fmt 0
    H  =F281*E281*G281   <- as written in H281  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=689.0406375
    K  =RANK(H281,$H$5:$H$523)   <- as written in K281  (pattern 2 of 2 in this row)
        values: K=292
[282] B="it Damas Zone de Santé" | C="Ituri" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=121202  fmt #,##0
    E  entered values: E=0.4835739378  fmt 0%
    F:G  entered values: F=107.8, G=13.1439629  fmt 0
    H  =F282*E282*G282   <- as written in H282  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=685.1851977
    K  =RANK(H282,$H$5:$H$523)   <- as written in K282  (pattern 2 of 2 in this row)
        values: K=293
[283] B="kr Lubondaie Zone de Santé" | C="Kasaï-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=191018  fmt #,##0
    E  entered values: E=0.420922036  fmt 0%
    F:G  entered values: F=295.9, G=5.501064456  fmt 0
    H  =F283*E283*G283   <- as written in H283  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=685.1621464
    K  =RANK(H283,$H$5:$H$523)   <- as written in K283  (pattern 2 of 2 in this row)
        values: K=294
[284] B="tn Ankoro Zone de Santé" | C="Tanganyika" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=340613  fmt #,##0
    E  entered values: E=0.3869809363  fmt 0%
    F:G  entered values: F=170.1, G=10.07296182  fmt 0
    H  =F284*E284*G284   <- as written in H284  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=663.0573177
    K  =RANK(H284,$H$5:$H$523)   <- as written in K284  (pattern 2 of 2 in this row)
        values: K=301
[285] B="kc Boko Kivulu Zone de Santé" | C="Kongo-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=256490  fmt #,##0
    E  entered values: E=0.3582039754  fmt 0%
    F:G  entered values: F=284, G=6.424705133  fmt 0
    H  =F285*E285*G285   <- as written in H285  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=653.5847971
    K  =RANK(H285,$H$5:$H$523)   <- as written in K285  (pattern 2 of 2 in this row)
        values: K=302
[286] B="kl Lusanga Zone de Santé" | C="KWILU" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=377382  fmt #,##0
    E  entered values: E=0.3046088189  fmt 0%
    F:G  entered values: F=167.7, G=12.63116385  fmt 0
    H  =F286*E286*G286   <- as written in H286  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=645.2364666
    K  =RANK(H286,$H$5:$H$523)   <- as written in K286  (pattern 2 of 2 in this row)
        values: K=303
[287] B="kc Mangembo Zone de Santé" | C="Kongo-Central" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=62315  fmt #,##0
    E  entered values: E=0.1602019705  fmt 0%
    F:G  entered values: F=258.6, G=15.3698367  fmt 0
    H  =F287*E287*G287   <- as written in H287  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=636.7451229
    K  =RANK(H287,$H$5:$H$523)   <- as written in K287  (pattern 2 of 2 in this row)
        values: K=306
[288] B="kl Bulungu Zone de Santé" | C="KWILU" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=379570  fmt #,##0
    E  entered values: E=0.3365228504  fmt 0%
    F:G  entered values: F=165.4, G=10.36553764  fmt 0
    H  =F288*E288*G288   <- as written in H288  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=576.9549408
    K  =RANK(H288,$H$5:$H$523)   <- as written in K288  (pattern 2 of 2 in this row)
        values: K=312
[289] B="bu Monga Zone de Santé" | C="Bas-Uele" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=102439  fmt #,##0
    E  entered values: E=0.4852316179  fmt 0%
    F:G  entered values: F=225.3, G=5.223405033  fmt 0
    H  =F289*E289*G289   <- as written in H289  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=571.0366553
    K  =RANK(H289,$H$5:$H$523)   <- as written in K289  (pattern 2 of 2 in this row)
        values: K=313
[290] B="tp Ubundu Zone de Santé" | C="Tshopo" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=139374  fmt #,##0
    E  entered values: E=0.493741714  fmt 0%
    F:G  entered values: F=226.5, G=5.033599275  fmt 0
    H  =F290*E290*G290   <- as written in H290  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=562.919982
    K  =RANK(H290,$H$5:$H$523)   <- as written in K290  (pattern 2 of 2 in this row)
        values: K=316
[291] B="eq Ingende Zone de Santé" | C="Equateur" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=195407  fmt #,##0
    E  entered values: E=0.4390779228  fmt 0%
    F:G  entered values: F=228, G=5.599166844  fmt 0
    H  =F291*E291*G291   <- as written in H291  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=560.5312848
    K  =RANK(H291,$H$5:$H$523)   <- as written in K291  (pattern 2 of 2 in this row)
        values: K=317
[292] B="mg Bongandanga Zone de Santé" | C="Mongala" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=179127  fmt #,##0
    E  entered values: E=0.4098442259  fmt 0%
    F:G  entered values: F=216.7, G=6.215426689  fmt 0
    H  =F292*E292*G292   <- as written in H292  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=552.0122055
    K  =RANK(H292,$H$5:$H$523)   <- as written in K292  (pattern 2 of 2 in this row)
        values: K=318
[293] B="hl Butumba Zone de Santé" | C="Haut-Lomami" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=280691  fmt #,##0
    E  entered values: E=0.3655897703  fmt 0%
    F:G  entered values: F=247, G=5.916609614  fmt 0
    H  =F293*E293*G293   <- as written in H293  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=534.2738315
    K  =RANK(H293,$H$5:$H$523)   <- as written in K293  (pattern 2 of 2 in this row)
        values: K=324
[294] B="kl Kimputu Zone de Santé" | C="KWILU" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=236560  fmt #,##0
    E  entered values: E=0.3274730439  fmt 0%
    F:G  entered values: F=301.2, G=5.384449709  fmt 0
    H  =F294*E294*G294   <- as written in H294  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=531.0945553
    K  =RANK(H294,$H$5:$H$523)   <- as written in K294  (pattern 2 of 2 in this row)
        values: K=325
[295] B="md Inongo Zone de Santé" | C="MAI NDOMBE" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=338701  fmt #,##0
    E  entered values: E=0.3113587188  fmt 0%
    F:G  entered values: F=209, G=7.934650221  fmt 0
    H  =F295*E295*G295   <- as written in H295  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=516.3392082
    K  =RANK(H295,$H$5:$H$523)   <- as written in K295  (pattern 2 of 2 in this row)
        values: K=330
[296] B="kn Nsele Zone de Santé" | C="Kinshasa" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=543755  fmt #,##0
    E  entered values: E=0.1839862395  fmt 0%
    F:G  entered values: F=243.7, G=11.49168449  fmt 0
    H  =F296*E296*G296   <- as written in H296  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=515.2577893
    K  =RANK(H296,$H$5:$H$523)   <- as written in K296  (pattern 2 of 2 in this row)
        values: K=331
[297] B="nk Rutshuru Zone de Santé" | C="Nord-Kivu" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=397724  fmt #,##0
    E  entered values: E=0.1272113293  fmt 0%
    F:G  entered values: F=221.3, G=18.19902453  fmt 0
    H  =F297*E297*G297   <- as written in H297  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=512.3365212
    K  =RANK(H297,$H$5:$H$523)   <- as written in K297  (pattern 2 of 2 in this row)
        values: K=333
[298] B="mn Kindu Zone de Santé" | C="Maniema" | I="2) Élevé 2" | J="Priorité 1b"
    D  entered values: D=579829  fmt #,##0
    E  entered values: E=0.161906004  fmt 0%
    F:G  entered values: F=127.2, G=23.39859674  fmt 0
    H  =F298*E298*G298   <- as written in H298  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=481.8810834
    K  =RANK(H298,$H$5:$H$523)   <- as written in K298  (pattern 2 of 2 in this row)
        values: K=340
[299] B="lm Lubao Zone de Santé" | C="Lomami" | I="2) Élevé 2" | J="Priorité 1b" | L="High priority but low score"
    D  entered values: D=343393  fmt #,##0
    E  entered values: E=0.3538082425  fmt 0%
    F:G  entered values: F=251.7, G=5.014000633  fmt 0
    H  =F299*E299*G299   <- as written in H299  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=446.5144789
    K  =RANK(H299,$H$5:$H$523)   <- as written in K299  (pattern 2 of 2 in this row)
        values: K=346
[300] B="hu Doruma Zone de Santé" | C="Haut-Uele" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=86000  fmt #,##0
    E  entered values: E=0.6635818338  fmt 0%
    F:G  entered values: F=150.8, G=9.88288778  fmt 0
    H  =F300*E300*G300   <- as written in H300  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=988.9622032
    K  =RANK(H300,$H$5:$H$523)   <- as written in K300  (pattern 2 of 2 in this row)
        values: K=246
[301] B="kl Moanza Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=235024  fmt #,##0
    E  entered values: E=0.6064111838  fmt 0%
    F:G  entered values: F=173.6, G=9.309755153  fmt 0
    H  =F301*E301*G301   <- as written in H301  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=980.0656822
    K  =RANK(H301,$H$5:$H$523)   <- as written in K301  (pattern 2 of 2 in this row)
        values: K=248
[302] B="bu Titule Zone de Santé" | C="Bas-Uele" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=101248  fmt #,##0
    E  entered values: E=0.5693592131  fmt 0%
    F:G  entered values: F=153, G=9.312239387  fmt 0
    H  =F302*E302*G302   <- as written in H302  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=811.2074213
    K  =RANK(H302,$H$5:$H$523)   <- as written in K302  (pattern 2 of 2 in this row)
        values: K=271
[303] B="tu Mompono Zone de Santé" | C="Tshuapa" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=170902  fmt #,##0
    E  entered values: E=0.7088115915  fmt 0%
    F:G  entered values: F=162.6, G=6.215117652  fmt 0
    H  =F303*E303*G303   <- as written in H303  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=716.3094929
    K  =RANK(H303,$H$5:$H$523)   <- as written in K303  (pattern 2 of 2 in this row)
        values: K=291
[304] B="ll Bunkeya Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=76962  fmt #,##0
    E  entered values: E=0.5852580356  fmt 0%
    F:G  entered values: F=378.7, G=3.053295269  fmt 0
    H  =F304*E304*G304   <- as written in H304  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=676.7238694
    K  =RANK(H304,$H$5:$H$523)   <- as written in K304  (pattern 2 of 2 in this row)
        values: K=296
[305] B="kl Masi Manimba Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=326972  fmt #,##0
    E  entered values: E=0.5628198656  fmt 0%
    F:G  entered values: F=172.5, G=6.901311249  fmt 0
    H  =F305*E305*G305   <- as written in H305  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=670.0236495
    K  =RANK(H305,$H$5:$H$523)   <- as written in K305  (pattern 2 of 2 in this row)
        values: K=298
[306] B="eq Mampoko Zone de Santé" | C="Equateur" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=140243  fmt #,##0
    E  entered values: E=0.2810643087  fmt 0%
    F:G  entered values: F=166.3, G=14.32978106  fmt 0
    H  =F306*E306*G306   <- as written in H306  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=669.7882181
    K  =RANK(H306,$H$5:$H$523)   <- as written in K306  (pattern 2 of 2 in this row)
        values: K=299
[307] B="tp Yalimbongo Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=148036  fmt #,##0
    E  entered values: E=0.7104587304  fmt 0%
    F:G  entered values: F=237.4, G=3.957919401  fmt 0
    H  =F307*E307*G307   <- as written in H307  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=667.5541745
    K  =RANK(H307,$H$5:$H$523)   <- as written in K307  (pattern 2 of 2 in this row)
        values: K=300
[308] B="tu Djolu Zone de Santé" | C="Tshuapa" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=290548  fmt #,##0
    E  entered values: E=0.6978029626  fmt 0%
    F:G  entered values: F=153.4, G=6.019518288  fmt 0
    H  =F308*E308*G308   <- as written in H308  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=644.3471424
    K  =RANK(H308,$H$5:$H$523)   <- as written in K308  (pattern 2 of 2 in this row)
        values: K=304
[309] B="ll Kalamba Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=135149  fmt #,##0
    E  entered values: E=0.7298820444  fmt 0%
    F:G  entered values: F=179.8, G=4.882574093  fmt 0
    H  =F309*E309*G309   <- as written in H309  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=640.7538284
    K  =RANK(H309,$H$5:$H$523)   <- as written in K309  (pattern 2 of 2 in this row)
        values: K=305
[310] B="kc Kimpangu Zone de Santé" | C="Kongo-Central" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=139474  fmt #,##0
    E  entered values: E=0.4115496731  fmt 0%
    F:G  entered values: F=149.5, G=9.522972339  fmt 0
    H  =F310*E310*G310   <- as written in H310  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=585.9168349
    K  =RANK(H310,$H$5:$H$523)   <- as written in K310  (pattern 2 of 2 in this row)
        values: K=311
[311] B="ll Kafakumba Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=169008  fmt #,##0
    E  entered values: E=0.5892427818  fmt 0%
    F:G  entered values: F=177.7, G=5.425678379  fmt 0
    H  =F311*E311*G311   <- as written in H311  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=568.1143317
    K  =RANK(H311,$H$5:$H$523)   <- as written in K311  (pattern 2 of 2 in this row)
        values: K=314
[312] B="kr Ndesha Zone de Santé" | C="Kasaï-Central" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=145863  fmt #,##0
    E  entered values: E=0.4158192873  fmt 0%
    F:G  entered values: F=288.6, G=4.597489771  fmt 0
    H  =F312*E312*G312   <- as written in H312  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=551.7238118
    K  =RANK(H312,$H$5:$H$523)   <- as written in K312  (pattern 2 of 2 in this row)
        values: K=319
[313] B="bu Aketi Zone de Santé" | C="Bas-Uele" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=176395  fmt #,##0
    E  entered values: E=0.7207800251  fmt 0%
    F:G  entered values: F=177.6, G=4.299358167  fmt 0
    H  =F313*E313*G313   <- as written in H313  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=550.3631282
    K  =RANK(H313,$H$5:$H$523)   <- as written in K313  (pattern 2 of 2 in this row)
        values: K=320
[314] B="it Nia Nia Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=152887  fmt #,##0
    E  entered values: E=0.4110157441  fmt 0%
    F:G  entered values: F=273, G=4.887068004  fmt 0
    H  =F314*E314*G314   <- as written in H314  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=548.3646965
    K  =RANK(H314,$H$5:$H$523)   <- as written in K314  (pattern 2 of 2 in this row)
        values: K=321
[315] B="hu Faradje Zone de Santé" | C="Haut-Uele" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=141283  fmt #,##0
    E  entered values: E=0.4464466177  fmt 0%
    F:G  entered values: F=249.5, G=4.696757225  fmt 0
    H  =F315*E315*G315   <- as written in H315  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=523.1644186
    K  =RANK(H315,$H$5:$H$523)   <- as written in K315  (pattern 2 of 2 in this row)
        values: K=329
[316] B="tp Basoko Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=228795  fmt #,##0
    E  entered values: E=0.6965944884  fmt 0%
    F:G  entered values: F=239.4, G=3.021832742  fmt 0
    H  =F316*E316*G316   <- as written in H316  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=503.9350926
    K  =RANK(H316,$H$5:$H$523)   <- as written in K316  (pattern 2 of 2 in this row)
        values: K=334
[317] B="tp Wanierukula Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=107700  fmt #,##0
    E  entered values: E=0.5084270654  fmt 0%
    F:G  entered values: F=180.7, G=5.44591121  fmt 0
    H  =F317*E317*G317   <- as written in H317  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=500.330952
    K  =RANK(H317,$H$5:$H$523)   <- as written in K317  (pattern 2 of 2 in this row)
        values: K=335
[318] B="mg Yamaluka Zone de Santé" | C="Mongala" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=198775  fmt #,##0
    E  entered values: E=0.4261032164  fmt 0%
    F:G  entered values: F=250, G=4.466728456  fmt 0
    H  =F318*E318*G318   <- as written in H318  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=475.8218405
    K  =RANK(H318,$H$5:$H$523)   <- as written in K318  (pattern 2 of 2 in this row)
        values: K=341
[319] B="tu Ikela Zone de Santé" | C="Tshuapa" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=240873  fmt #,##0
    E  entered values: E=0.4470598351  fmt 0%
    F:G  entered values: F=144.2, G=6.715044834  fmt 0
    H  =F319*E319*G319   <- as written in H319  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=432.8922698
    K  =RANK(H319,$H$5:$H$523)   <- as written in K319  (pattern 2 of 2 in this row)
        values: K=349
[320] B="su Budjala Zone de Santé" | C="Sud-Ubangi" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=178503  fmt #,##0
    E  entered values: E=0.4047964939  fmt 0%
    F:G  entered values: F=345.9, G=3.060668572  fmt 0
    H  =F320*E320*G320   <- as written in H320  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=428.5520811
    K  =RANK(H320,$H$5:$H$523)   <- as written in K320  (pattern 2 of 2 in this row)
        values: K=350
[321] B="ll Sandoa Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=274286  fmt #,##0
    E  entered values: E=0.5776148485  fmt 0%
    F:G  entered values: F=170.1, G=4.27611247  fmt 0
    H  =F321*E321*G321   <- as written in H321  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=420.1378242
    K  =RANK(H321,$H$5:$H$523)   <- as written in K321  (pattern 2 of 2 in this row)
        values: K=353
[322] B="kg Mwela Lembwa Zone de Santé" | C="Kwango" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=105546  fmt #,##0
    E  entered values: E=0.4737481624  fmt 0%
    F:G  entered values: F=306.2, G=2.656113044  fmt 0
    H  =F322*E322*G322   <- as written in H322  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=385.3002399
    K  =RANK(H322,$H$5:$H$523)   <- as written in K322  (pattern 2 of 2 in this row)
        values: K=355
[323] B="ks Kamwesha Zone de Santé" | C="Kasaï" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=632821  fmt #,##0
    E  entered values: E=0.4760819086  fmt 0%
    F:G  entered values: F=300.5, G=2.562455271  fmt 0
    H  =F323*E323*G323   <- as written in H323  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=366.5915482
    K  =RANK(H323,$H$5:$H$523)   <- as written in K323  (pattern 2 of 2 in this row)
        values: K=359
[324] B="ks Kalonda Ouest Zone de Santé" | C="Kasaï" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=542766  fmt #,##0
    E  entered values: E=0.3827780186  fmt 0%
    F:G  entered values: F=173.1, G=5.263168549  fmt 0
    H  =F324*E324*G324   <- as written in H324  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=348.7316271
    K  =RANK(H324,$H$5:$H$523)   <- as written in K324  (pattern 2 of 2 in this row)
        values: K=361
[325] B="su Bogosenubea Zone de Santé" | C="Sud-Ubangi" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=197242  fmt #,##0
    E  entered values: E=0.5446010574  fmt 0%
    F:G  entered values: F=317.1, G=2.004922084  fmt 0
    H  =F325*E325*G325   <- as written in H325  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=346.236
    K  =RANK(H325,$H$5:$H$523)   <- as written in K325  (pattern 2 of 2 in this row)
        values: K=363
[326] B="mg Pimu Zone de Santé" | C="Mongala" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=370728  fmt #,##0
    E  entered values: E=0.2882858326  fmt 0%
    F:G  entered values: F=261.8, G=4.480845984  fmt 0
    H  =F326*E326*G326   <- as written in H326  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=338.1839239
    K  =RANK(H326,$H$5:$H$523)   <- as written in K326  (pattern 2 of 2 in this row)
        values: K=366
[327] B="su Mawuya Zone de Santé" | C="Sud-Ubangi" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=153592  fmt #,##0
    E  entered values: E=0.4724386384  fmt 0%
    F:G  entered values: F=329.2, G=2.158603384  fmt 0
    H  =F327*E327*G327   <- as written in H327  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=335.7206762
    K  =RANK(H327,$H$5:$H$523)   <- as written in K327  (pattern 2 of 2 in this row)
        values: K=367
[328] B="eq Bomongo Zone de Santé" | C="Equateur" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=139073  fmt #,##0
    E  entered values: E=0.3021986857  fmt 0%
    F:G  entered values: F=215.4, G=4.756393385  fmt 0
    H  =F328*E328*G328   <- as written in H328  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=309.6107537
    K  =RANK(H328,$H$5:$H$523)   <- as written in K328  (pattern 2 of 2 in this row)
        values: K=373
[329] B="kl Kikongo Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=241347  fmt #,##0
    E  entered values: E=0.3502887866  fmt 0%
    F:G  entered values: F=218, G=4.034155853  fmt 0
    H  =F329*E329*G329   <- as written in H329  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=308.0600638
    K  =RANK(H329,$H$5:$H$523)   <- as written in K329  (pattern 2 of 2 in this row)
        values: K=374
[330] B="eq Djombo Zone de Santé" | C="Equateur" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=108100  fmt #,##0
    E  entered values: E=0.3393384572  fmt 0%
    F:G  entered values: F=219.7, G=3.582720539  fmt 0
    H  =F330*E330*G330   <- as written in H330  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=267.1013428
    K  =RANK(H330,$H$5:$H$523)   <- as written in K330  (pattern 2 of 2 in this row)
        values: K=383
[331] B="kl Djuma Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=281313  fmt #,##0
    E  entered values: E=0.3861958926  fmt 0%
    F:G  entered values: F=151.9, G=4.510006577  fmt 0
    H  =F331*E331*G331   <- as written in H331  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=264.5712198
    K  =RANK(H331,$H$5:$H$523)   <- as written in K331  (pattern 2 of 2 in this row)
        values: K=384
[332] B="kl Mokala Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=284825  fmt #,##0
    E  entered values: E=0.3160097716  fmt 0%
    F:G  entered values: F=188.7, G=4.256175323  fmt 0
    H  =F332*E332*G332   <- as written in H332  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=253.8001776
    K  =RANK(H332,$H$5:$H$523)   <- as written in K332  (pattern 2 of 2 in this row)
        values: K=387
[333] B="tp Lowa Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=144317  fmt #,##0
    E  entered values: E=0.4915446409  fmt 0%
    F:G  entered values: F=90.5, G=5.172302321  fmt 0
    H  =F333*E333*G333   <- as written in H333  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=230.0887826
    K  =RANK(H333,$H$5:$H$523)   <- as written in K333  (pattern 2 of 2 in this row)
        values: K=391
[334] B="hu Aba Zone de Santé" | C="Haut-Uele" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=198518  fmt #,##0
    E  entered values: E=0.3409452413  fmt 0%
    F:G  entered values: F=457.3, G=1.306113919  fmt 0
    H  =F334*E334*G334   <- as written in H334  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=203.6417837
    K  =RANK(H334,$H$5:$H$523)   <- as written in K334  (pattern 2 of 2 in this row)
        values: K=398
[335] B="it Laybo Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=190315  fmt #,##0
    E  entered values: E=0.3180325427  fmt 0%
    F:G  entered values: F=137.2, G=4.451690808  fmt 0
    H  =F335*E335*G335   <- as written in H335  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=194.2453655
    K  =RANK(H335,$H$5:$H$523)   <- as written in K335  (pattern 2 of 2 in this row)
        values: K=402
[336] B="tu Yalifafu Zone de Santé" | C="Tshuapa" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=217466  fmt #,##0
    E  entered values: E=0.6343629378  fmt 0%
    F:G  entered values: F=112.5, G=1.549218677  fmt 0
    H  =F336*E336*G336   <- as written in H336  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=110.5612775
    K  =RANK(H336,$H$5:$H$523)   <- as written in K336  (pattern 2 of 2 in this row)
        values: K=428
[337] B="it Adja Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=147831  fmt #,##0
    E  entered values: E=0.3737712592  fmt 0%
    F:G  entered values: F=220.9, G=1.226399475  fmt 0
    H  =F337*E337*G337   <- as written in H337  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=101.2589863
    K  =RANK(H337,$H$5:$H$523)   <- as written in K337  (pattern 2 of 2 in this row)
        values: K=435
[338] B="su Bominenge Zone de Santé" | C="Sud-Ubangi" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=150850  fmt #,##0
    E  entered values: E=0.4324408765  fmt 0%
    F:G  entered values: F=430.4, G=0.5266900166  fmt 0
    H  =F338*E338*G338   <- as written in H338  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=98.02889066
    K  =RANK(H338,$H$5:$H$523)   <- as written in K338  (pattern 2 of 2 in this row)
        values: K=437
[339] B="kl Yasa Bonga Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=291768  fmt #,##0
    E  entered values: E=0.4677365488  fmt 0%
    F:G  entered values: F=118.3, G=1.45458777  fmt 0
    H  =F339*E339*G339   <- as written in H339  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=80.48704504
    K  =RANK(H339,$H$5:$H$523)   <- as written in K339  (pattern 2 of 2 in this row)
        values: K=447
[340] B="mg Bumba Zone de Santé" | C="Mongala" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=325208  fmt #,##0
    E  entered values: E=0.5338998437  fmt 0%
    F:G  entered values: F=304.2, G=0.3848107501  fmt 0
    H  =F340*E340*G340   <- as written in H340  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=62.49801147
    K  =RANK(H340,$H$5:$H$523)   <- as written in K340  (pattern 2 of 2 in this row)
        values: K=457
[341] B="it Kambala Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 2a"
    D  entered values: D=147385  fmt #,##0
    E  entered values: E=0.5389319999  fmt 0%
    F:G  entered values: F=164.7, G=0.6584188729  fmt 0
    H  =F341*E341*G341   <- as written in H341  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=58.44264209
    K  =RANK(H341,$H$5:$H$523)   <- as written in K341  (pattern 2 of 2 in this row)
        values: K=460
[342] B="it Aungba Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=202787  fmt #,##0
    E  entered values: E=0.5233456905  fmt 0%
    F:G  entered values: F=172.7, G=0.4842239826  fmt 0
    H  =F342*E342*G342   <- as written in H342  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=43.76503551
    K  =RANK(H342,$H$5:$H$523)   <- as written in K342  (pattern 2 of 2 in this row)
        values: K=468
[343] B="tp Yaleko Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=180722  fmt #,##0
    E  entered values: E=0.5032497768  fmt 0%
    F:G  entered values: F=126.3, G=0.5505819651  fmt 0
    H  =F343*E343*G343   <- as written in H343  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=34.99523571
    K  =RANK(H343,$H$5:$H$523)   <- as written in K343  (pattern 2 of 2 in this row)
        values: K=475
[344] B="tp Bafwasende Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=106815  fmt #,##0
    E  entered values: E=0.4813276577  fmt 0%
    F:G  entered values: F=140.1, G=0  fmt 0
    H  =F344*E344*G344   <- as written in H344  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    K  =RANK(H344,$H$5:$H$523)   <- as written in K344  (pattern 2 of 2 in this row)
        values: K=512
[345] B="tp Bengamisa Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 2a" | L="High priority but low score"
    D  entered values: D=146989  fmt #,##0
    E  entered values: E=0.7067093272  fmt 0%
    F:G  entered values: F=186.4, G=0  fmt 0
    H  =F345*E345*G345   <- as written in H345  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    K  =RANK(H345,$H$5:$H$523)   <- as written in K345  (pattern 2 of 2 in this row)
        values: K=512
[346] B="kg Kasongo Lunda Zone de Santé" | C="Kwango" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=230383  fmt #,##0
    E  entered values: E=0.5126589084  fmt 0%
    F:G  entered values: F=154.9, G=9.231763421  fmt 0
    H  =F346*E346*G346   <- as written in H346  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=733.1023179
    K  =RANK(H346,$H$5:$H$523)   <- as written in K346  (pattern 2 of 2 in this row)
        values: K=286
[347] B="ll Dilolo Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=248445  fmt #,##0
    E  entered values: E=0.4612855728  fmt 0%
    F:G  entered values: F=151.6, G=9.584139618  fmt 0
    H  =F347*E347*G347   <- as written in H347  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=670.2274405
    K  =RANK(H347,$H$5:$H$523)   <- as written in K347  (pattern 2 of 2 in this row)
        values: K=297
[348] B="hk Kafubu Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=186692  fmt #,##0
    E  entered values: E=0.268399489  fmt 0%
    F:G  entered values: F=174.1, G=12.57087659  fmt 0
    H  =F348*E348*G348   <- as written in H348  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=587.416334
    K  =RANK(H348,$H$5:$H$523)   <- as written in K348  (pattern 2 of 2 in this row)
        values: K=310
[349] B="hl Bukama Zone de Santé" | C="Haut-Lomami" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=465941  fmt #,##0
    E  entered values: E=0.4430915  fmt 0%
    F:G  entered values: F=269.6, G=4.727332441  fmt 0
    H  =F349*E349*G349   <- as written in H349  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=564.7151657
    K  =RANK(H349,$H$5:$H$523)   <- as written in K349  (pattern 2 of 2 in this row)
        values: K=315
[350] B="hl Kabongo Zone de Santé" | C="Haut-Lomami" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=538850  fmt #,##0
    E  entered values: E=0.3081562301  fmt 0%
    F:G  entered values: F=195.8, G=9.058586408  fmt 0
    H  =F350*E350*G350   <- as written in H350  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=546.5678361
    K  =RANK(H350,$H$5:$H$523)   <- as written in K350  (pattern 2 of 2 in this row)
        values: K=322
[351] B="tn Kabalo Zone de Santé" | C="Tanganyika" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=403629  fmt #,##0
    E  entered values: E=0.3857890956  fmt 0%
    F:G  entered values: F=83.6, G=16.89509525  fmt 0
    H  =F351*E351*G351   <- as written in H351  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=544.900078
    K  =RANK(H351,$H$5:$H$523)   <- as written in K351  (pattern 2 of 2 in this row)
        values: K=323
[352] B="ks Kitangwa Zone de Santé" | C="Kasaï" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=351682  fmt #,##0
    E  entered values: E=0.2490253745  fmt 0%
    F:G  entered values: F=292.9, G=7.277225921  fmt 0
    H  =F352*E352*G352   <- as written in H352  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=530.7974543
    K  =RANK(H352,$H$5:$H$523)   <- as written in K352  (pattern 2 of 2 in this row)
        values: K=326
[353] B="tn Nyunzu Zone de Santé" | C="Tanganyika" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=335246  fmt #,##0
    E  entered values: E=0.3848931208  fmt 0%
    F:G  entered values: F=363.7, G=3.768672057  fmt 0
    H  =F353*E353*G353   <- as written in H353  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=527.5599247
    K  =RANK(H353,$H$5:$H$523)   <- as written in K353  (pattern 2 of 2 in this row)
        values: K=327
[354] B="tn Moba Zone de Santé" | C="Tanganyika" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=439609  fmt #,##0
    E  entered values: E=0.2759938739  fmt 0%
    F:G  entered values: F=98.7, G=18.13965961  fmt 0
    H  =F354*E354*G354   <- as written in H354  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=494.1351272
    K  =RANK(H354,$H$5:$H$523)   <- as written in K354  (pattern 2 of 2 in this row)
        values: K=336
[355] B="ll Manika Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=644368  fmt #,##0
    E  entered values: E=0.1858916481  fmt 0%
    F:G  entered values: F=174.4, G=14.93342368  fmt 0
    H  =F355*E355*G355   <- as written in H355  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=484.1341801
    K  =RANK(H355,$H$5:$H$523)   <- as written in K355  (pattern 2 of 2 in this row)
        values: K=338
[356] B="hk Kilwa Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=556438  fmt #,##0
    E  entered values: E=0.4180997203  fmt 0%
    F:G  entered values: F=155.7, G=7.417688063  fmt 0
    H  =F356*E356*G356   <- as written in H356  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=482.8775954
    K  =RANK(H356,$H$5:$H$523)   <- as written in K356  (pattern 2 of 2 in this row)
        values: K=339
[357] B="hl Kamina Zone de Santé" | C="Haut-Lomami" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=475413  fmt #,##0
    E  entered values: E=0.4057455214  fmt 0%
    F:G  entered values: F=234, G=4.833197814  fmt 0
    H  =F357*E357*G357   <- as written in H357  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=458.8853179
    K  =RANK(H357,$H$5:$H$523)   <- as written in K357  (pattern 2 of 2 in this row)
        values: K=343
[358] B="eq Lilanga Bobangi Zone de Santé" | C="Equateur" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=102550  fmt #,##0
    E  entered values: E=0.2025286222  fmt 0%
    F:G  entered values: F=199.3, G=11.23056347  fmt 0
    H  =F358*E358*G358   <- as written in H358  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=453.3099518
    K  =RANK(H358,$H$5:$H$523)   <- as written in K358  (pattern 2 of 2 in this row)
        values: K=344
[359] B="hk Mitwaba Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=203962  fmt #,##0
    E  entered values: E=0.4487567065  fmt 0%
    F:G  entered values: F=126.9, G=7.929543364  fmt 0
    H  =F359*E359*G359   <- as written in H359  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=451.5654985
    K  =RANK(H359,$H$5:$H$523)   <- as written in K359  (pattern 2 of 2 in this row)
        values: K=345
[360] B="ll Mutshatsha Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=112887  fmt #,##0
    E  entered values: E=0.2599664115  fmt 0%
    F:G  entered values: F=238.6, G=6.791402085  fmt 0
    H  =F360*E360*G360   <- as written in H360  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=421.2569919
    K  =RANK(H360,$H$5:$H$523)   <- as written in K360  (pattern 2 of 2 in this row)
        values: K=352
[361] B="tn Nyemba Zone de Santé" | C="Tanganyika" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=548056  fmt #,##0
    E  entered values: E=0.2747445276  fmt 0%
    F:G  entered values: F=380.3, G=3.525748815  fmt 0
    H  =F361*E361*G361   <- as written in H361  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=368.3890772
    K  =RANK(H361,$H$5:$H$523)   <- as written in K361  (pattern 2 of 2 in this row)
        values: K=358
[362] B="eq Irebu Zone de Santé" | C="Equateur" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=65078  fmt #,##0
    E  entered values: E=0.27625341  fmt 0%
    F:G  entered values: F=154, G=8.142792001  fmt 0
    H  =F362*E362*G362   <- as written in H362  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=346.4190048
    K  =RANK(H362,$H$5:$H$523)   <- as written in K362  (pattern 2 of 2 in this row)
        values: K=362
[363] B="ll Dilala Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=414287  fmt #,##0
    E  entered values: E=0.1787342534  fmt 0%
    F:G  entered values: F=210.4, G=9.156767379  fmt 0
    H  =F363*E363*G363   <- as written in H363  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=344.3465273
    K  =RANK(H363,$H$5:$H$523)   <- as written in K363  (pattern 2 of 2 in this row)
        values: K=364
[364] B="kg Kitenda Zone de Santé" | C="Kwango" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=219939  fmt #,##0
    E  entered values: E=0.4059979418  fmt 0%
    F:G  entered values: F=239, G=3.45742185  fmt 0
    H  =F364*E364*G364   <- as written in H364  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=335.485771
    K  =RANK(H364,$H$5:$H$523)   <- as written in K364  (pattern 2 of 2 in this row)
        values: K=368
[365] B="lm Kamana Zone de Santé" | C="Lomami" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=255295  fmt #,##0
    E  entered values: E=0.3009001418  fmt 0%
    F:G  entered values: F=280.9, G=3.386343722  fmt 0
    H  =F365*E365*G365   <- as written in H365  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=286.223422
    K  =RANK(H365,$H$5:$H$523)   <- as written in K365  (pattern 2 of 2 in this row)
        values: K=378
[366] B="ks Mikope Zone de Santé" | C="Kasaï" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=257423  fmt #,##0
    E  entered values: E=0.3120094872  fmt 0%
    F:G  entered values: F=235.2, G=3.855099654  fmt 0
    H  =F366*E366*G366   <- as written in H366  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=282.9050671
    K  =RANK(H366,$H$5:$H$523)   <- as written in K366  (pattern 2 of 2 in this row)
        values: K=381
[367] B="hk Kilela Balanda Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=84284  fmt #,##0
    E  entered values: E=0.1889105395  fmt 0%
    F:G  entered values: F=145.8, G=8.568036328  fmt 0
    H  =F367*E367*G367   <- as written in H367  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=235.9907668
    K  =RANK(H367,$H$5:$H$523)   <- as written in K367  (pattern 2 of 2 in this row)
        values: K=389
[368] B="kc Luozi Zone de Santé" | C="Kongo-Central" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=108990  fmt #,##0
    E  entered values: E=0.1991932566  fmt 0%
    F:G  entered values: F=256.7, G=4.025643348  fmt 0
    H  =F368*E368*G368   <- as written in H368  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=205.8428549
    K  =RANK(H368,$H$5:$H$523)   <- as written in K368  (pattern 2 of 2 in this row)
        values: K=397
[369] B="lm Kalonda Est Zone de Santé" | C="Lomami" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=306091  fmt #,##0
    E  entered values: E=0.3445364187  fmt 0%
    F:G  entered values: F=142.7, G=3.638838046  fmt 0
    H  =F369*E369*G369   <- as written in H369  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=178.904735
    K  =RANK(H369,$H$5:$H$523)   <- as written in K369  (pattern 2 of 2 in this row)
        values: K=406
[370] B="kg Kahemba Zone de Santé" | C="Kwango" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=297026  fmt #,##0
    E  entered values: E=0.2163130742  fmt 0%
    F:G  entered values: F=143.7, G=5.618256027  fmt 0
    H  =F370*E370*G370   <- as written in H370  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=174.6389309
    K  =RANK(H370,$H$5:$H$523)   <- as written in K370  (pattern 2 of 2 in this row)
        values: K=408
[371] B="nk Binza Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=227885  fmt #,##0
    E  entered values: E=0.2082196082  fmt 0%
    F:G  entered values: F=214.6, G=3.707943806  fmt 0
    H  =F371*E371*G371   <- as written in H371  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=165.6854938
    K  =RANK(H371,$H$5:$H$523)   <- as written in K371  (pattern 2 of 2 in this row)
        values: K=410
[372] B="tn Kongolo Zone de Santé" | C="Tanganyika" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=488974  fmt #,##0
    E  entered values: E=0.4271168428  fmt 0%
    F:G  entered values: F=108.9, G=3.21306647  fmt 0
    H  =F372*E372*G372   <- as written in H372  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=149.4494384
    K  =RANK(H372,$H$5:$H$523)   <- as written in K372  (pattern 2 of 2 in this row)
        values: K=412
[373] B="kg Kisanji Zone de Santé" | C="Kwango" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=153097  fmt #,##0
    E  entered values: E=0.2906717743  fmt 0%
    F:G  entered values: F=230.1, G=2.135018575  fmt 0
    H  =F373*E373*G373   <- as written in H373  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=142.7976755
    K  =RANK(H373,$H$5:$H$523)   <- as written in K373  (pattern 2 of 2 in this row)
        values: K=415
[374] B="nk Mutwanga Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=373961  fmt #,##0
    E  entered values: E=0.1860534358  fmt 0%
    F:G  entered values: F=137.8, G=5.360478042  fmt 0
    H  =F374*E374*G374   <- as written in H374  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=137.4328122
    K  =RANK(H374,$H$5:$H$523)   <- as written in K374  (pattern 2 of 2 in this row)
        values: K=418
[375] B="kg Tembo Zone de Santé" | C="Kwango" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=138972  fmt #,##0
    E  entered values: E=0.2461612952  fmt 0%
    F:G  entered values: F=316.1, G=1.736035762  fmt 0
    H  =F375*E375*G375   <- as written in H375  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=135.083695
    K  =RANK(H375,$H$5:$H$523)   <- as written in K375  (pattern 2 of 2 in this row)
        values: K=420
[376] B="sk Minembwe Zone de Santé" | C="Sud-Kivu" | I="3) Élevé 3" | J="Priorité 2b"
    D  entered values: D=112162  fmt #,##0
    E  entered values: E=0.1239890694  fmt 0%
    F:G  entered values: F=80.8, G=11.34279827  fmt 0
    H  =F376*E376*G376   <- as written in H376  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=113.6357465
    K  =RANK(H376,$H$5:$H$523)   <- as written in K376  (pattern 2 of 2 in this row)
        values: K=426
[377] B="sk Mwenga Zone de Santé" | C="Sud-Kivu" | I="3) Élevé 3" | J="Priorité 2b" | L="High priority but low score"
    D  entered values: D=165585  fmt #,##0
    E  entered values: E=0.1025024943  fmt 0%
    F:G  entered values: F=204.2, G=3.128911139  fmt 0
    H  =F377*E377*G377   <- as written in H377  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=65.49126827
    K  =RANK(H377,$H$5:$H$523)   <- as written in K377  (pattern 2 of 2 in this row)
        values: K=455
[378] B="it Lolwa Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 2b" | L="High priority but low score"
    D  entered values: D=83671  fmt #,##0
    E  entered values: E=0.3775367485  fmt 0%
    F:G  entered values: F=122.9, G=0  fmt 0
    H  =F378*E378*G378   <- as written in H378  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    K  =RANK(H378,$H$5:$H$523)   <- as written in K378  (pattern 2 of 2 in this row)
        values: K=512
[379] B="it Nyankunde Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 3a" | L="Low priority but high score"
    D  entered values: D=102047  fmt #,##0
    E  entered values: E=0.2650037278  fmt 0%
    F:G  entered values: F=193.7, G=17.64181817  fmt 0
    H  =F379*E379*G379   <- as written in H379  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=905.5760861
    K  =RANK(H379,$H$5:$H$523)   <- as written in K379  (pattern 2 of 2 in this row)
        values: K=259
[380] B="nk Mabalako Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=250561  fmt #,##0
    E  entered values: E=0.2747530731  fmt 0%
    F:G  entered values: F=196.8, G=11.46723238  fmt 0
    H  =F380*E380*G380   <- as written in H380  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=620.049364
    K  =RANK(H380,$H$5:$H$523)   <- as written in K380  (pattern 2 of 2 in this row)
        values: K=308
[381] B="kl Mungindu Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=169477  fmt #,##0
    E  entered values: E=0.2514245009  fmt 0%
    F:G  entered values: F=214.4, G=9.541256393  fmt 0
    H  =F381*E381*G381   <- as written in H381  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=514.3253662
    K  =RANK(H381,$H$5:$H$523)   <- as written in K381  (pattern 2 of 2 in this row)
        values: K=332
[382] B="hk Kipushi Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=336983  fmt #,##0
    E  entered values: E=0.1634258119  fmt 0%
    F:G  entered values: F=181.5, G=14.83008431  fmt 0
    H  =F382*E382*G382   <- as written in H382  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=439.8867702
    K  =RANK(H382,$H$5:$H$523)   <- as written in K382  (pattern 2 of 2 in this row)
        values: K=347
[383] B="it Fataki Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=153366  fmt #,##0
    E  entered values: E=0.3727361952  fmt 0%
    F:G  entered values: F=190, G=6.176194476  fmt 0
    H  =F383*E383*G383   <- as written in H383  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=437.3973337
    K  =RANK(H383,$H$5:$H$523)   <- as written in K383  (pattern 2 of 2 in this row)
        values: K=348
[384] B="nk Oicha Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=460695  fmt #,##0
    E  entered values: E=0.2677641213  fmt 0%
    F:G  entered values: F=128.6, G=12.29080034  fmt 0
    H  =F384*E384*G384   <- as written in H384  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=423.2271463
    K  =RANK(H384,$H$5:$H$523)   <- as written in K384  (pattern 2 of 2 in this row)
        values: K=351
[385] B="kl Sia Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=133770  fmt #,##0
    E  entered values: E=0.267582943  fmt 0%
    F:G  entered values: F=285.5, G=5.32663699  fmt 0
    H  =F385*E385*G385   <- as written in H385  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=406.9280611
    K  =RANK(H385,$H$5:$H$523)   <- as written in K385  (pattern 2 of 2 in this row)
        values: K=354
[386] B="eq Bolenge Zone de Santé" | C="Equateur" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=143800  fmt #,##0
    E  entered values: E=0.1904743883  fmt 0%
    F:G  entered values: F=254, G=7.932982167  fmt 0
    H  =F386*E386*G386   <- as written in H386  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=383.801601
    K  =RANK(H386,$H$5:$H$523)   <- as written in K386  (pattern 2 of 2 in this row)
        values: K=356
[387] B="sk Kaniola Zone de Santé" | C="Sud-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=251349  fmt #,##0
    E  entered values: E=0.2662161931  fmt 0%
    F:G  entered values: F=218.6, G=5.879240402  fmt 0
    H  =F387*E387*G387   <- as written in H387  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=342.1415711
    K  =RANK(H387,$H$5:$H$523)   <- as written in K387  (pattern 2 of 2 in this row)
        values: K=365
[388] B="lm Mweneditu Zone de Santé" | C="Lomami" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=534095  fmt #,##0
    E  entered values: E=0.4328995002  fmt 0%
    F:G  entered values: F=193.1, G=3.916208797  fmt 0
    H  =F388*E388*G388   <- as written in H388  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=327.3672248
    K  =RANK(H388,$H$5:$H$523)   <- as written in K388  (pattern 2 of 2 in this row)
        values: K=369
[389] B="kr Katende Zone de Santé" | C="Kasaï-Central" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=128710  fmt #,##0
    E  entered values: E=0.2536963963  fmt 0%
    F:G  entered values: F=364.6, G=3.461435284  fmt 0
    H  =F389*E389*G389   <- as written in H389  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=320.1748236
    K  =RANK(H389,$H$5:$H$523)   <- as written in K389  (pattern 2 of 2 in this row)
        values: K=371
[390] B="ke Tshilenge Zone de Santé" | C="Kasaï-Oriental" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=386176  fmt #,##0
    E  entered values: E=0.310620364  fmt 0%
    F:G  entered values: F=215.1, G=4.774323687  fmt 0
    H  =F390*E390*G390   <- as written in H390  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=318.9937649
    K  =RANK(H390,$H$5:$H$523)   <- as written in K390  (pattern 2 of 2 in this row)
        values: K=372
[391] B="kl Kikwit Nord Zone de Santé" | C="KWILU" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=411196  fmt #,##0
    E  entered values: E=0.2292931924  fmt 0%
    F:G  entered values: F=209.1, G=6.288055838  fmt 0
    H  =F391*E391*G391   <- as written in H391  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=301.4821359
    K  =RANK(H391,$H$5:$H$523)   <- as written in K391  (pattern 2 of 2 in this row)
        values: K=375
[392] B="nk Rwanguba Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=279506  fmt #,##0
    E  entered values: E=0.1211906713  fmt 0%
    F:G  entered values: F=171, G=14.15227852  fmt 0
    H  =F392*E392*G392   <- as written in H392  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=293.2862268
    K  =RANK(H392,$H$5:$H$523)   <- as written in K392  (pattern 2 of 2 in this row)
        values: K=376
[393] B="md Mushie Zone de Santé" | C="MAI NDOMBE" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=202510  fmt #,##0
    E  entered values: E=0.2125101365  fmt 0%
    F:G  entered values: F=212.2, G=6.353522711  fmt 0
    H  =F393*E393*G393   <- as written in H393  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=286.5098891
    K  =RANK(H393,$H$5:$H$523)   <- as written in K393  (pattern 2 of 2 in this row)
        values: K=377
[394] B="hk Kapolowe Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=306644  fmt #,##0
    E  entered values: E=0.2466348213  fmt 0%
    F:G  entered values: F=163.5, G=7.09250039  fmt 0
    H  =F394*E394*G394   <- as written in H394  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=286.0036121
    K  =RANK(H394,$H$5:$H$523)   <- as written in K394  (pattern 2 of 2 in this row)
        values: K=379
[395] B="ll Lualaba Zone de Santé" | C="Lualaba" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=331016  fmt #,##0
    E  entered values: E=0.151791606  fmt 0%
    F:G  entered values: F=212.1, G=8.533750985  fmt 0
    H  =F395*E395*G395   <- as written in H395  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=274.7441097
    K  =RANK(H395,$H$5:$H$523)   <- as written in K395  (pattern 2 of 2 in this row)
        values: K=382
[396] B="kn Mont Ngafula 2 Zone de Santé" | C="Kinshasa" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=349059  fmt #,##0
    E  entered values: E=0.1648282004  fmt 0%
    F:G  entered values: F=196.1, G=7.456624033  fmt 0
    H  =F396*E396*G396   <- as written in H396  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=241.0190426
    K  =RANK(H396,$H$5:$H$523)   <- as written in K396  (pattern 2 of 2 in this row)
        values: K=388
[397] B="nk Bambo Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=226645  fmt #,##0
    E  entered values: E=0.1098045411  fmt 0%
    F:G  entered values: F=254.9, G=8.409305639  fmt 0
    H  =F397*E397*G397   <- as written in H397  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=235.3695485
    K  =RANK(H397,$H$5:$H$523)   <- as written in K397  (pattern 2 of 2 in this row)
        values: K=390
[398] B="kc Kuimba Zone de Santé" | C="Kongo-Central" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=110189  fmt #,##0
    E  entered values: E=0.3158500945  fmt 0%
    F:G  entered values: F=162, G=4.365515917  fmt 0
    H  =F398*E398*G398   <- as written in H398  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=223.3734756
    K  =RANK(H398,$H$5:$H$523)   <- as written in K398  (pattern 2 of 2 in this row)
        values: K=392
[399] B="nk Masisi Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=553119  fmt #,##0
    E  entered values: E=0.1313494208  fmt 0%
    F:G  entered values: F=193.8, G=8.264140288  fmt 0
    H  =F399*E399*G399   <- as written in H399  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=210.3679698
    K  =RANK(H399,$H$5:$H$523)   <- as written in K399  (pattern 2 of 2 in this row)
        values: K=394
[400] B="ks Bulape Zone de Santé" | C="Kasaï" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=243662  fmt #,##0
    E  entered values: E=0.1908607957  fmt 0%
    F:G  entered values: F=310.5, G=3.549340266  fmt 0
    H  =F400*E400*G400   <- as written in H400  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=210.3419863
    K  =RANK(H400,$H$5:$H$523)   <- as written in K400  (pattern 2 of 2 in this row)
        values: K=395
[401] B="nk Kalunguta Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=221892  fmt #,##0
    E  entered values: E=0.1889385834  fmt 0%
    F:G  entered values: F=147, G=7.047899286  fmt 0
    H  =F401*E401*G401   <- as written in H401  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=195.7481557
    K  =RANK(H401,$H$5:$H$523)   <- as written in K401  (pattern 2 of 2 in this row)
        values: K=401
[402] B="lm Mulumba Zone de Santé" | C="Lomami" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=441672  fmt #,##0
    E  entered values: E=0.4064088551  fmt 0%
    F:G  entered values: F=199.1, G=2.395745157  fmt 0
    H  =F402*E402*G402   <- as written in H402  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=193.8541224
    K  =RANK(H402,$H$5:$H$523)   <- as written in K402  (pattern 2 of 2 in this row)
        values: K=403
[403] B="nk Musienene Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=342120  fmt #,##0
    E  entered values: E=0.3738522099  fmt 0%
    F:G  entered values: F=99.4, G=5.081834474  fmt 0
    H  =F403*E403*G403   <- as written in H403  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=188.8455918
    K  =RANK(H403,$H$5:$H$523)   <- as written in K403  (pattern 2 of 2 in this row)
        values: K=404
[404] B="kc Kitona Zone de Santé" | C="Kongo-Central" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=122367  fmt #,##0
    E  entered values: E=0.1575525776  fmt 0%
    F:G  entered values: F=186.4, G=6.160941392  fmt 0
    H  =F404*E404*G404   <- as written in H404  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=180.9332974
    K  =RANK(H404,$H$5:$H$523)   <- as written in K404  (pattern 2 of 2 in this row)
        values: K=405
[405] B="ke Tshishimbi Zone de Santé" | C="Kasaï-Oriental" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=259902  fmt #,##0
    E  entered values: E=0.3045098747  fmt 0%
    F:G  entered values: F=247.7, G=2.316605894  fmt 0
    H  =F405*E405*G405   <- as written in H405  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=174.7348551
    K  =RANK(H405,$H$5:$H$523)   <- as written in K405  (pattern 2 of 2 in this row)
        values: K=407
[406] B="it Linga Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=121988  fmt #,##0
    E  entered values: E=0.4613834858  fmt 0%
    F:G  entered values: F=201.8, G=1.805771245  fmt 0
    H  =F406*E406*G406   <- as written in H406  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=168.1302818
    K  =RANK(H406,$H$5:$H$523)   <- as written in K406  (pattern 2 of 2 in this row)
        values: K=409
[407] B="it Kilo Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=53602  fmt #,##0
    E  entered values: E=0.405183353  fmt 0%
    F:G  entered values: F=107.3, G=3.309833515  fmt 0
    H  =F407*E407*G407   <- as written in H407  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=143.8988971
    K  =RANK(H407,$H$5:$H$523)   <- as written in K407  (pattern 2 of 2 in this row)
        values: K=414
[408] B="kr Katoka Zone de Santé" | C="Kasaï-Central" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=234350  fmt #,##0
    E  entered values: E=0.4054210867  fmt 0%
    F:G  entered values: F=270.6, G=1.26507815  fmt 0
    H  =F408*E408*G408   <- as written in H408  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=138.7878604
    K  =RANK(H408,$H$5:$H$523)   <- as written in K408  (pattern 2 of 2 in this row)
        values: K=416
[409] B="nk Kyondo Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=254049  fmt #,##0
    E  entered values: E=0.1633842768  fmt 0%
    F:G  entered values: F=70.4, G=11.78683954  fmt 0
    H  =F409*E409*G409   <- as written in H409  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=135.5752115
    K  =RANK(H409,$H$5:$H$523)   <- as written in K409  (pattern 2 of 2 in this row)
        values: K=419
[410] B="kr Lukonga Zone de Santé" | C="Kasaï-Central" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=376617  fmt #,##0
    E  entered values: E=0.3779453387  fmt 0%
    F:G  entered values: F=296.6, G=1.201313035  fmt 0
    H  =F410*E410*G410   <- as written in H410  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=134.6654943
    K  =RANK(H410,$H$5:$H$523)   <- as written in K410  (pattern 2 of 2 in this row)
        values: K=422
[411] B="sk Lemera Zone de Santé" | C="Sud-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=241003  fmt #,##0
    E  entered values: E=0.07428241649  fmt 0%
    F:G  entered values: F=273.7, G=6.467726047  fmt 0
    H  =F411*E411*G411   <- as written in H411  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=131.4959682
    K  =RANK(H411,$H$5:$H$523)   <- as written in K411  (pattern 2 of 2 in this row)
        values: K=423
[412] B="hk Mumbunda Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=746303  fmt #,##0
    E  entered values: E=0.1562514034  fmt 0%
    F:G  entered values: F=110.7, G=6.443431823  fmt 0
    H  =F412*E412*G412   <- as written in H412  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=111.4522359
    K  =RANK(H412,$H$5:$H$523)   <- as written in K412  (pattern 2 of 2 in this row)
        values: K=427
[413] B="sk Walungu Zone de Santé" | C="Sud-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=333101  fmt #,##0
    E  entered values: E=0.06721110731  fmt 0%
    F:G  entered values: F=114.6, G=13.92076817  fmt 0
    H  =F413*E413*G413   <- as written in H413  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=107.2232259
    K  =RANK(H413,$H$5:$H$523)   <- as written in K413  (pattern 2 of 2 in this row)
        values: K=430
[414] B="nk Kamango Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=197827  fmt #,##0
    E  entered values: E=0.2950556017  fmt 0%
    F:G  entered values: F=241.9, G=1.485850984  fmt 0
    H  =F414*E414*G414   <- as written in H414  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=106.0510539
    K  =RANK(H414,$H$5:$H$523)   <- as written in K414  (pattern 2 of 2 in this row)
        values: K=431
[415] B="eq Mbandaka Zone de Santé" | C="Equateur" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=300307  fmt #,##0
    E  entered values: E=0.204145356  fmt 0%
    F:G  entered values: F=316, G=1.522533496  fmt 0
    H  =F415*E415*G415   <- as written in H415  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=98.21853303
    K  =RANK(H415,$H$5:$H$523)   <- as written in K415  (pattern 2 of 2 in this row)
        values: K=436
[416] B="eq Wangata Zone de Santé" | C="Equateur" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=272023  fmt #,##0
    E  entered values: E=0.1430203269  fmt 0%
    F:G  entered values: F=320.5, G=2.111825377  fmt 0
    H  =F416*E416*G416   <- as written in H416  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=96.80188284
    K  =RANK(H416,$H$5:$H$523)   <- as written in K416  (pattern 2 of 2 in this row)
        values: K=438
[417] B="sk Nundu Zone de Santé" | C="Sud-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=268898  fmt #,##0
    E  entered values: E=0.02971004671  fmt 0%
    F:G  entered values: F=327.8, G=9.135966014  fmt 0
    H  =F417*E417*G417   <- as written in H417  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=88.97474646
    K  =RANK(H417,$H$5:$H$523)   <- as written in K417  (pattern 2 of 2 in this row)
        values: K=440
[418] B="nk Birambizo Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=279074  fmt #,##0
    E  entered values: E=0.1059462942  fmt 0%
    F:G  entered values: F=293.5, G=2.781950704  fmt 0
    H  =F418*E418*G418   <- as written in H418  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=86.50541744
    K  =RANK(H418,$H$5:$H$523)   <- as written in K418  (pattern 2 of 2 in this row)
        values: K=441
[419] B="nk Mweso Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=562214  fmt #,##0
    E  entered values: E=0.115318666  fmt 0%
    F:G  entered values: F=338.7, G=1.950751332  fmt 0
    H  =F419*E419*G419   <- as written in H419  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=76.1932886
    K  =RANK(H419,$H$5:$H$523)   <- as written in K419  (pattern 2 of 2 in this row)
        values: K=450
[420] B="it Rethy Zone de Santé" | C="Ituri" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=226150  fmt #,##0
    E  entered values: E=0.3734753334  fmt 0%
    F:G  entered values: F=148.1, G=1.218298849  fmt 0
    H  =F420*E420*G420   <- as written in H420  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=67.38617663
    K  =RANK(H420,$H$5:$H$523)   <- as written in K420  (pattern 2 of 2 in this row)
        values: K=453
[421] B="nk Katwa Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 3a"
    D  entered values: D=585878  fmt #,##0
    E  entered values: E=0.03186802566  fmt 0%
    F:G  entered values: F=52.6, G=13.04538836  fmt 0
    H  =F421*E421*G421   <- as written in H421  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=21.86743855
    K  =RANK(H421,$H$5:$H$523)   <- as written in K421  (pattern 2 of 2 in this row)
        values: K=483
[422] B="lm Ludimbi Lukula Zone de Santé" | C="Lomami" | I="4) Modéré" | J="Priorité 3c"
    D  entered values: D=204936  fmt #,##0
    E  entered values: E=0.2788999242  fmt 0%
    F:G  entered values: F=178, G=4.24829139  fmt 0
    H  =F422*E422*G422   <- as written in H422  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=210.9029701
    K  =RANK(H422,$H$5:$H$523)   <- as written in K422  (pattern 2 of 2 in this row)
        values: K=393
[423] B="it Jiba Zone de Santé" | C="Ituri" | I="4) Modéré" | J="Priorité 3c"
    D  entered values: D=136364  fmt #,##0
    E  entered values: E=0.4131599267  fmt 0%
    F:G  entered values: F=84, G=2.730114528  fmt 0
    H  =F423*E423*G423   <- as written in H423  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=94.74980915
    K  =RANK(H423,$H$5:$H$523)   <- as written in K423  (pattern 2 of 2 in this row)
        values: K=439
[424] B="it Boga Zone de Santé" | C="Ituri" | I="4) Modéré" | J="Priorité 3c"
    D  entered values: D=52656  fmt #,##0
    E  entered values: E=0.2479705344  fmt 0%
    F:G  entered values: F=106.9, G=1.229059892  fmt 0
    H  =F424*E424*G424   <- as written in H424  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=32.57998123
    K  =RANK(H424,$H$5:$H$523)   <- as written in K424  (pattern 2 of 2 in this row)
        values: K=476
[425] B="nk Alimbongo Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 3c"
    D  entered values: D=315378  fmt #,##0
    E  entered values: E=0.2622397383  fmt 0%
    F:G  entered values: F=28.7, G=2.565164335  fmt 0
    H  =F425*E425*G425   <- as written in H425  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=19.30614629
    K  =RANK(H425,$H$5:$H$523)   <- as written in K425  (pattern 2 of 2 in this row)
        values: K=487
[426] B="sk Itombwe Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 3c"
    D  entered values: D=118334  fmt #,##0
    E  entered values: E=0.0666923255  fmt 0%
    F:G  entered values: F=103.9, G=0.9065443436  fmt 0
    H  =F426*E426*G426   <- as written in H426  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=6.281747291
    K  =RANK(H426,$H$5:$H$523)   <- as written in K426  (pattern 2 of 2 in this row)
        values: K=501
[427] B="kn Mont Ngafula 1 Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=460872  fmt #,##0
    E  entered values: E=0.2245418264  fmt 0%
    F:G  entered values: F=191.8, G=3.701245998  fmt 0
    H  =F427*E427*G427   <- as written in H427  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=159.4020141
    K  =RANK(H427,$H$5:$H$523)   <- as written in K427  (pattern 2 of 2 in this row)
        values: K=411
[428] B="ke Citenge Zone de Santé" | C="Kasaï-Oriental" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=307475  fmt #,##0
    E  entered values: E=0.2786046073  fmt 0%
    F:G  entered values: F=124.9, G=2.472991401  fmt 0
    H  =F428*E428*G428   <- as written in H428  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=86.05445108
    K  =RANK(H428,$H$5:$H$523)   <- as written in K428  (pattern 2 of 2 in this row)
        values: K=442
[429] B="nk Katoyi Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=343139  fmt #,##0
    E  entered values: E=0.068936147  fmt 0%
    F:G  entered values: F=137.3, G=8.878694832  fmt 0
    H  =F429*E429*G429   <- as written in H429  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=84.03625156
    K  =RANK(H429,$H$5:$H$523)   <- as written in K429  (pattern 2 of 2 in this row)
        values: K=444
[430] B="nk Kayna Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=485364  fmt #,##0
    E  entered values: E=0.1063841249  fmt 0%
    F:G  entered values: F=94.8, G=7.45988507  fmt 0
    H  =F430*E430*G430   <- as written in H430  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=75.23454509
    K  =RANK(H430,$H$5:$H$523)   <- as written in K430  (pattern 2 of 2 in this row)
        values: K=451
[431] B="kl Bandundu Zone de Santé" | C="KWILU" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=447357  fmt #,##0
    E  entered values: E=0.1891710164  fmt 0%
    F:G  entered values: F=149.1, G=2.205079769  fmt 0
    H  =F431*E431*G431   <- as written in H431  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=62.1951537
    K  =RANK(H431,$H$5:$H$523)   <- as written in K431  (pattern 2 of 2 in this row)
        values: K=458
[432] B="nk Vuhovi Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=153048  fmt #,##0
    E  entered values: E=0.1745740488  fmt 0%
    F:G  entered values: F=75.8, G=4.198152813  fmt 0
    H  =F432*E432*G432   <- as written in H432  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=55.55295088
    K  =RANK(H432,$H$5:$H$523)   <- as written in K432  (pattern 2 of 2 in this row)
        values: K=462
[433] B="nk Beni Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=530531  fmt #,##0
    E  entered values: E=0.2289656901  fmt 0%
    F:G  entered values: F=105.1, G=2.048623139  fmt 0
    H  =F433*E433*G433   <- as written in H433  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=49.29866958
    K  =RANK(H433,$H$5:$H$523)   <- as written in K433  (pattern 2 of 2 in this row)
        values: K=466
[434] B="sk Nyangezi Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=198161  fmt #,##0
    E  entered values: E=0.06551820311  fmt 0%
    F:G  entered values: F=136.3, G=4.713078269  fmt 0
    H  =F434*E434*G434   <- as written in H434  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=42.08840674
    K  =RANK(H434,$H$5:$H$523)   <- as written in K434  (pattern 2 of 2 in this row)
        values: K=469
[435] B="sk Mubumbano Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=240963  fmt #,##0
    E  entered values: E=0.1397200042  fmt 0%
    F:G  entered values: F=102.3, G=2.773835336  fmt 0
    H  =F435*E435*G435   <- as written in H435  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=39.64741712
    K  =RANK(H435,$H$5:$H$523)   <- as written in K435  (pattern 2 of 2 in this row)
        values: K=472
[436] B="sk Idjwi Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=371106  fmt #,##0
    E  entered values: E=0.04860661309  fmt 0%
    F:G  entered values: F=204.1, G=3.839791115  fmt 0
    H  =F436*E436*G436   <- as written in H436  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=38.09306911
    K  =RANK(H436,$H$5:$H$523)   <- as written in K436  (pattern 2 of 2 in this row)
        values: K=473
[437] B="sk Kalonge Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=251773  fmt #,##0
    E  entered values: E=0.1813916575  fmt 0%
    F:G  entered values: F=65.3, G=3.204878741  fmt 0
    H  =F437*E437*G437   <- as written in H437  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=37.96138882
    K  =RANK(H437,$H$5:$H$523)   <- as written in K437  (pattern 2 of 2 in this row)
        values: K=474
[438] B="sk Minova Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=398558  fmt #,##0
    E  entered values: E=0.04094469522  fmt 0%
    F:G  entered values: F=198.1, G=3.656660476  fmt 0
    H  =F438*E438*G438   <- as written in H438  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=29.65970013
    K  =RANK(H438,$H$5:$H$523)   <- as written in K438  (pattern 2 of 2 in this row)
        values: K=479
[439] B="hk Vangu Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=196194  fmt #,##0
    E  entered values: E=0.1236005351  fmt 0%
    F:G  entered values: F=75, G=3.031736215  fmt 0
    H  =F439*E439*G439   <- as written in H439  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=28.10431638
    K  =RANK(H439,$H$5:$H$523)   <- as written in K439  (pattern 2 of 2 in this row)
        values: K=481
[440] B="nk Lubero Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=362313  fmt #,##0
    E  entered values: E=0.1083348747  fmt 0%
    F:G  entered values: F=37.7, G=6.576990827  fmt 0
    H  =F440*E440*G440   <- as written in H440  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=26.86190889
    K  =RANK(H440,$H$5:$H$523)   <- as written in K440  (pattern 2 of 2 in this row)
        values: K=482
[441] B="hk Kisanga Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=642751  fmt #,##0
    E  entered values: E=0.1509692413  fmt 0%
    F:G  entered values: F=73.9, G=1.919171476  fmt 0
    H  =F441*E441*G441   <- as written in H441  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=21.41148019
    K  =RANK(H441,$H$5:$H$523)   <- as written in K441  (pattern 2 of 2 in this row)
        values: K=484
[442] B="nk Butembo Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=300766  fmt #,##0
    E  entered values: E=0.09283026805  fmt 0%
    F:G  entered values: F=34.7, G=5.578600489  fmt 0
    H  =F442*E442*G442   <- as written in H442  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=17.96984536
    K  =RANK(H442,$H$5:$H$523)   <- as written in K442  (pattern 2 of 2 in this row)
        values: K=488
[443] B="sk Ruzizi Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=206102  fmt #,##0
    E  entered values: E=0.06369863522  fmt 0%
    F:G  entered values: F=184.8, G=1.467832452  fmt 0
    H  =F443*E443*G443   <- as written in H443  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=17.27860114
    K  =RANK(H443,$H$5:$H$523)   <- as written in K443  (pattern 2 of 2 in this row)
        values: K=489
[444] B="sk Kalehe Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=262114  fmt #,##0
    E  entered values: E=0.03321504841  fmt 0%
    F:G  entered values: F=100.6, G=4.580012824  fmt 0
    H  =F444*E444*G444   <- as written in H444  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=15.30380998
    K  =RANK(H444,$H$5:$H$523)   <- as written in K444  (pattern 2 of 2 in this row)
        values: K=491
[445] B="kl Kikwit Sud Zone de Santé" | C="KWILU" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=465725  fmt #,##0
    E  entered values: E=0.2247558802  fmt 0%
    F:G  entered values: F=136.7, G=0.3287300173  fmt 0
    H  =F445*E445*G445   <- as written in H445  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=10.0999434
    K  =RANK(H445,$H$5:$H$523)   <- as written in K445  (pattern 2 of 2 in this row)
        values: K=496
[446] B="sk Mwana Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=168756  fmt #,##0
    E  entered values: E=0.05298992175  fmt 0%
    F:G  entered values: F=45.2, G=3.237188825  fmt 0
    H  =F446*E446*G446   <- as written in H446  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=7.753534891
    K  =RANK(H446,$H$5:$H$523)   <- as written in K446  (pattern 2 of 2 in this row)
        values: K=498
[447] B="nk Kirotshe Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=561879  fmt #,##0
    E  entered values: E=0.02416087941  fmt 0%
    F:G  entered values: F=82.5, G=3.540877346  fmt 0
    H  =F447*E447*G447   <- as written in H447  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=7.057933621
    K  =RANK(H447,$H$5:$H$523)   <- as written in K447  (pattern 2 of 2 in this row)
        values: K=500
[448] B="sk Katana Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=288219  fmt #,##0
    E  entered values: E=0.005949452519  fmt 0%
    F:G  entered values: F=194.7, G=2.778825351  fmt 0
    H  =F448*E448*G448   <- as written in H448  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3.218875703
    K  =RANK(H448,$H$5:$H$523)   <- as written in K448  (pattern 2 of 2 in this row)
        values: K=504
[449] B="nk Masereka Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=198829  fmt #,##0
    E  entered values: E=0.02663546801  fmt 0%
    F:G  entered values: F=28.7, G=1.11531212  fmt 0
    H  =F449*E449*G449   <- as written in H449  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0.8525868904
    K  =RANK(H449,$H$5:$H$523)   <- as written in K449  (pattern 2 of 2 in this row)
        values: K=508
[450] B="sk Kaziba Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=159571  fmt #,##0
    E  entered values: E=0.01271066144  fmt 0%
    F:G  entered values: F=73.5, G=0.6921804376  fmt 0
    H  =F450*E450*G450   <- as written in H450  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0.6466582331
    K  =RANK(H450,$H$5:$H$523)   <- as written in K450  (pattern 2 of 2 in this row)
        values: K=509
[451] B="nk Nyiragongo Zone de Santé" | C="Nord-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=406259  fmt #,##0
    E  entered values: E=0.02919070305  fmt 0%
    F:G  entered values: F=19.4, G=0.87924713  fmt 0
    H  =F451*E451*G451   <- as written in H451  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0.4979173325
    K  =RANK(H451,$H$5:$H$523)   <- as written in K451  (pattern 2 of 2 in this row)
        values: K=510
[452] B="sk Kabare Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=264363  fmt #,##0
    E  entered values: E=0.01796803899  fmt 0%
    F:G  entered values: F=62.9, G=0.4259469866  fmt 0
    H  =F452*E452*G452   <- as written in H452  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0.4814008769
    K  =RANK(H452,$H$5:$H$523)   <- as written in K452  (pattern 2 of 2 in this row)
        values: K=511
[453] B="sk Haut Plateau Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=161978  fmt #,##0
    E  entered values: E=0.01222386225  fmt 0%
    F:G  entered values: F=38.8, G=0  fmt 0
    H  =F453*E453*G453   <- as written in H453  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    K  =RANK(H453,$H$5:$H$523)   <- as written in K453  (pattern 2 of 2 in this row)
        values: K=512
[454] B="sk Nyantende Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 4"
    D  entered values: D=248922  fmt #,##0
    E  entered values: E=0.06603323761  fmt 0%
    F:G  entered values: F=153.3, G=0  fmt 0
    H  =F454*E454*G454   <- as written in H454  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    K  =RANK(H454,$H$5:$H$523)   <- as written in K454  (pattern 2 of 2 in this row)
        values: K=512
[455] B="kc Nzanza Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 5"
    D  entered values: D=293555  fmt #,##0
    E  entered values: E=0.280712828  fmt 0%
    F:G  entered values: F=525.7, G=29.32358274  fmt 0
    H  =F455*E455*G455   <- as written in H455  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=4327.30262
    K  =RANK(H455,$H$5:$H$523)   <- as written in K455  (pattern 2 of 2 in this row)
        values: K=52
[456] B="kn Gombe Zone de Santé" | C="Kinshasa" | I="1) Élevé 1" | J="Priorité 5"
    D  entered values: D=103302  fmt #,##0
    E  entered values: E=0.1327250608  fmt 0%
    F:G  entered values: F=727.7, G=32.80543914  fmt 0
    H  =F456*E456*G456   <- as written in H456  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3168.481411
    K  =RANK(H456,$H$5:$H$523)   <- as written in K456  (pattern 2 of 2 in this row)
        values: K=77
[457] B="kc Boma Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 5"
    D  entered values: D=495405  fmt #,##0
    E  entered values: E=0.2456486473  fmt 0%
    F:G  entered values: F=366, G=33.746797  fmt 0
    H  =F457*E457*G457   <- as written in H457  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3034.086943
    K  =RANK(H457,$H$5:$H$523)   <- as written in K457  (pattern 2 of 2 in this row)
        values: K=86
[458] B="kc Matadi Zone de Santé" | C="Kongo-Central" | I="1) Élevé 1" | J="Priorité 5" | L="High priority but excluded as urban. High incidence due to urban hospital?"
    D  entered values: D=686602  fmt #,##0
    E  entered values: E=0.2671528657  fmt 0%
    F:G  entered values: F=476.2, G=21.39684006  fmt 0
    H  =F458*E458*G458   <- as written in H458  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2722.067364
    K  =RANK(H458,$H$5:$H$523)   <- as written in K458  (pattern 2 of 2 in this row)
        values: K=103
[459] B="sk Fizi Zone de Santé" | C="Sud-Kivu" | I="1) Élevé 1" | J="Priorité 5" | L="High priority but excluded due to being urban"
    D  entered values: D=673136  fmt #,##0
    E  entered values: E=0.1236319731  fmt 0%
    F:G  entered values: F=548.8, G=31.17587554  fmt 0
    H  =F459*E459*G459   <- as written in H459  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2115.259051
    K  =RANK(H459,$H$5:$H$523)   <- as written in K459  (pattern 2 of 2 in this row)
        values: K=132
[460] B="kn Lemba Zone de Santé" | C="Kinshasa" | I="1) Élevé 1" | J="Priorité 5" | L="High priority but excluded as urban. High incidence due to urban hospital?"
    D  entered values: D=507344  fmt #,##0
    E  entered values: E=0.116414763  fmt 0%
    F:G  entered values: F=210, G=46.61255954  fmt 0
    H  =F460*E460*G460   <- as written in H460  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1139.541915
    K  =RANK(H460,$H$5:$H$523)   <- as written in K460  (pattern 2 of 2 in this row)
        values: K=225
[461] B="hk Panda Zone de Santé" | C="Haut-Katanga" | I="2) Élevé 2" | J="Priorité 5" | L="High priority but excluded due to being urban"
    D  entered values: D=128635  fmt #,##0
    E  entered values: E=0.2169525368  fmt 0%
    F:G  entered values: F=274.5, G=18.7528376  fmt 0
    H  =F461*E461*G461   <- as written in H461  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1116.796577
    K  =RANK(H461,$H$5:$H$523)   <- as written in K461  (pattern 2 of 2 in this row)
        values: K=228
[462] B="tp Makiso Kisangani Zone de Santé" | C="Tshopo" | I="1) Élevé 1" | J="Priorité 5" | L="Low priority but high score, high prev"
    D  entered values: D=619207  fmt #,##0
    E  entered values: E=0.4257565551  fmt 0%
    F:G  entered values: F=201.6, G=10.08596962  fmt 0
    H  =F462*E462*G462   <- as written in H462  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=865.7042042
    K  =RANK(H462,$H$5:$H$523)   <- as written in K462  (pattern 2 of 2 in this row)
        values: K=263
[463] B="tp Kabondo Zone de Santé" | C="Tshopo" | I="2) Élevé 2" | J="Priorité 5" | L="Low priority but high score"
    D  entered values: D=317502  fmt #,##0
    E  entered values: E=0.5464777138  fmt 0%
    F:G  entered values: F=261.5, G=6.036551318  fmt 0
    H  =F463*E463*G463   <- as written in H463  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=862.6468596
    K  =RANK(H463,$H$5:$H$523)   <- as written in K463  (pattern 2 of 2 in this row)
        values: K=264
[464] B="sk Shabunda Zone de Santé" | C="Sud-Kivu" | I="2) Élevé 2" | J="Priorité 5" | L="Low priority but high score"
    D  entered values: D=263009  fmt #,##0
    E  entered values: E=0.3107843925  fmt 0%
    F:G  entered values: F=230.7, G=9.474856101  fmt 0
    H  =F464*E464*G464   <- as written in H464  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=679.3278475
    K  =RANK(H464,$H$5:$H$523)   <- as written in K464  (pattern 2 of 2 in this row)
        values: K=295
[465] B="kn Kimbanseke Zone de Santé" | C="Kinshasa" | I="2) Élevé 2" | J="Priorité 5"
    D  entered values: D=492932  fmt #,##0
    E  entered values: E=0.1302862393  fmt 0%
    F:G  entered values: F=320.2, G=14.98287671  fmt 0
    H  =F465*E465*G465   <- as written in H465  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=625.0504641
    K  =RANK(H465,$H$5:$H$523)   <- as written in K465  (pattern 2 of 2 in this row)
        values: K=307
[466] B="ke Dibindi Zone de Santé" | C="Kasaï-Oriental" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=358328  fmt #,##0
    E  entered values: E=0.2143760662  fmt 0%
    F:G  entered values: F=292.6, G=9.376523685  fmt 0
    H  =F466*E466*G466   <- as written in H466  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=588.155922
    K  =RANK(H466,$H$5:$H$523)   <- as written in K466  (pattern 2 of 2 in this row)
        values: K=309
[467] B="ke Bonzola Zone de Santé" | C="Kasaï-Oriental" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=236244  fmt #,##0
    E  entered values: E=0.264662594  fmt 0%
    F:G  entered values: F=235.6, G=8.42030416  fmt 0
    H  =F467*E467*G467   <- as written in H467  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=525.043916
    K  =RANK(H467,$H$5:$H$523)   <- as written in K467  (pattern 2 of 2 in this row)
        values: K=328
[468] B="tp Lubunga Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=288631  fmt #,##0
    E  entered values: E=0.5007391776  fmt 0%
    F:G  entered values: F=145.1, G=6.740247704  fmt 0
    H  =F468*E468*G468   <- as written in H468  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=489.727894
    K  =RANK(H468,$H$5:$H$523)   <- as written in K468  (pattern 2 of 2 in this row)
        values: K=337
[469] B="kn Selembao Zone de Santé" | C="Kinshasa" | I="2) Élevé 2" | J="Priorité 5"
    D  entered values: D=600974  fmt #,##0
    E  entered values: E=0.124498972  fmt 0%
    F:G  entered values: F=186.6, G=20.1485851  fmt 0
    H  =F469*E469*G469   <- as written in H469  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=468.0820195
    K  =RANK(H469,$H$5:$H$523)   <- as written in K469  (pattern 2 of 2 in this row)
        values: K=342
[470] B="kn Biyela Zone de Santé" | C="Kinshasa" | I="2) Élevé 2" | J="Priorité 5"
    D  entered values: D=473844  fmt #,##0
    E  entered values: E=0.1655189022  fmt 0%
    F:G  entered values: F=218, G=10.45358087  fmt 0
    H  =F470*E470*G470   <- as written in H470  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=377.1978203
    K  =RANK(H470,$H$5:$H$523)   <- as written in K470  (pattern 2 of 2 in this row)
        values: K=357
[471] B="kn Lingwala Zone de Santé" | C="Kinshasa" | I="1) Élevé 1" | J="Priorité 5"
    D  entered values: D=128646  fmt #,##0
    E  entered values: E=0.1034537045  fmt 0%
    F:G  entered values: F=108.6, G=31.72812522  fmt 0
    H  =F471*E471*G471   <- as written in H471  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=356.4677811
    K  =RANK(H471,$H$5:$H$523)   <- as written in K471  (pattern 2 of 2 in this row)
        values: K=360
[472] B="hk Likasi Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=352970  fmt #,##0
    E  entered values: E=0.2113717486  fmt 0%
    F:G  entered values: F=135.7, G=11.40164184  fmt 0
    H  =F472*E472*G472   <- as written in H472  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=327.0349606
    K  =RANK(H472,$H$5:$H$523)   <- as written in K472  (pattern 2 of 2 in this row)
        values: K=370
[473] B="kn Kalamu 2 Zone de Santé" | C="Kinshasa" | I="2) Élevé 2" | J="Priorité 5"
    D  entered values: D=181854  fmt #,##0
    E  entered values: E=0.1016335951  fmt 0%
    F:G  entered values: F=123.3, G=22.66643219  fmt 0
    H  =F473*E473*G473   <- as written in H473  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=284.0426332
    K  =RANK(H473,$H$5:$H$523)   <- as written in K473  (pattern 2 of 2 in this row)
        values: K=380
[474] B="hk Kikula Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=457416  fmt #,##0
    E  entered values: E=0.4835939534  fmt 0%
    F:G  entered values: F=69.6, G=7.818262782  fmt 0
    H  =F474*E474*G474   <- as written in H474  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=263.1481767
    K  =RANK(H474,$H$5:$H$523)   <- as written in K474  (pattern 2 of 2 in this row)
        values: K=385
[475] B="kn Limete Zone de Santé" | C="Kinshasa" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=488533  fmt #,##0
    E  entered values: E=0.1456560258  fmt 0%
    F:G  entered values: F=235.6, G=7.614452841  fmt 0
    H  =F475*E475*G475   <- as written in H475  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=261.3018253
    K  =RANK(H475,$H$5:$H$523)   <- as written in K475  (pattern 2 of 2 in this row)
        values: K=386
[476] B="hk Lubumbashi Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=586661  fmt #,##0
    E  entered values: E=0.1321163371  fmt 0%
    F:G  entered values: F=147.9, G=10.58681186  fmt 0
    H  =F476*E476*G476   <- as written in H476  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=206.8663699
    K  =RANK(H476,$H$5:$H$523)   <- as written in K476  (pattern 2 of 2 in this row)
        values: K=396
[477] B="kn Masina 1 Zone de Santé" | C="Kinshasa" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=661522  fmt #,##0
    E  entered values: E=0.1356613844  fmt 0%
    F:G  entered values: F=129.9, G=11.29890732  fmt 0
    H  =F477*E477*G477   <- as written in H477  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=199.1140207
    K  =RANK(H477,$H$5:$H$523)   <- as written in K477  (pattern 2 of 2 in this row)
        values: K=399
[478] B="kn Ndjili Zone de Santé" | C="Kinshasa" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=563195  fmt #,##0
    E  entered values: E=0.1119032464  fmt 0%
    F:G  entered values: F=112.6, G=15.69514547  fmt 0
    H  =F478*E478*G478   <- as written in H478  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=197.7636285
    K  =RANK(H478,$H$5:$H$523)   <- as written in K478  (pattern 2 of 2 in this row)
        values: K=400
[479] B="sk Miti Murhesa Zone de Santé" | C="Sud-Kivu" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=356606  fmt #,##0
    E  entered values: E=0.06757068709  fmt 0%
    F:G  entered values: F=98.8, G=22.29941847  fmt 0
    H  =F479*E479*G479   <- as written in H479  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=148.8705583
    K  =RANK(H479,$H$5:$H$523)   <- as written in K479  (pattern 2 of 2 in this row)
        values: K=413
[480] B="kn Kisenso Zone de Santé" | C="Kinshasa" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=688127  fmt #,##0
    E  entered values: E=0.1147885538  fmt 0%
    F:G  entered values: F=146.2, G=8.246829728  fmt 0
    H  =F480*E480*G480   <- as written in H480  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=138.3990104
    K  =RANK(H480,$H$5:$H$523)   <- as written in K480  (pattern 2 of 2 in this row)
        values: K=417
[481] B="tp Mangobo Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=376334  fmt #,##0
    E  entered values: E=0.3517377319  fmt 0%
    F:G  entered values: F=136.5, G=2.807726864  fmt 0
    H  =F481*E481*G481   <- as written in H481  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=134.8051449
    K  =RANK(H481,$H$5:$H$523)   <- as written in K481  (pattern 2 of 2 in this row)
        values: K=421
[482] B="tp Tshopo Zone de Santé" | C="Tshopo" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=249336  fmt #,##0
    E  entered values: E=0.6127947415  fmt 0%
    F:G  entered values: F=169, G=1.155328084  fmt 0
    H  =F482*E482*G482   <- as written in H482  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=119.6484467
    K  =RANK(H482,$H$5:$H$523)   <- as written in K482  (pattern 2 of 2 in this row)
        values: K=424
[483] B="ke Mpokolo Zone de Santé" | C="Kasaï-Oriental" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=352467  fmt #,##0
    E  entered values: E=0.2367065785  fmt 0%
    F:G  entered values: F=181, G=2.712894387  fmt 0
    H  =F483*E483*G483   <- as written in H483  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=116.2309506
    K  =RANK(H483,$H$5:$H$523)   <- as written in K483  (pattern 2 of 2 in this row)
        values: K=425
[484] B="kn Kingabwa Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=461013  fmt #,##0
    E  entered values: E=0.1679257308  fmt 0%
    F:G  entered values: F=157.3, G=4.166956039  fmt 0
    H  =F484*E484*G484   <- as written in H484  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=110.0689664
    K  =RANK(H484,$H$5:$H$523)   <- as written in K484  (pattern 2 of 2 in this row)
        values: K=429
[485] B="hk Sakania Zone de Santé" | C="Haut-Katanga" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=516731  fmt #,##0
    E  entered values: E=0.2357966979  fmt 0%
    F:G  entered values: F=75.8, G=5.855866219  fmt 0
    H  =F485*E485*G485   <- as written in H485  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=104.664179
    K  =RANK(H485,$H$5:$H$523)   <- as written in K485  (pattern 2 of 2 in this row)
        values: K=432
[486] B="kn Kokolo Zone de Santé" | C="Kinshasa" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=467049  fmt #,##0
    E  entered values: E=0.1094630251  fmt 0%
    F:G  entered values: F=173.1, G=5.501249163  fmt 0
    H  =F486*E486*G486   <- as written in H486  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=104.2379422
    K  =RANK(H486,$H$5:$H$523)   <- as written in K486  (pattern 2 of 2 in this row)
        values: K=433
[487] B="ke Muya Zone de Santé" | C="Kasaï-Oriental" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=395052  fmt #,##0
    E  entered values: E=0.2570835394  fmt 0%
    F:G  entered values: F=132.5, G=3.024826262  fmt 0
    H  =F487*E487*G487   <- as written in H487  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=103.036378
    K  =RANK(H487,$H$5:$H$523)   <- as written in K487  (pattern 2 of 2 in this row)
        values: K=434
[488] B="kn Kintambo Zone de Santé" | C="Kinshasa" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=143716  fmt #,##0
    E  entered values: E=0.1043403895  fmt 0%
    F:G  entered values: F=123.6, G=6.654156852  fmt 0
    H  =F488*E488*G488   <- as written in H488  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=85.81514849
    K  =RANK(H488,$H$5:$H$523)   <- as written in K488  (pattern 2 of 2 in this row)
        values: K=443
[489] B="kn Police Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=211657  fmt #,##0
    E  entered values: E=0.1037010401  fmt 0%
    F:G  entered values: F=183.2, G=4.354289909  fmt 0
    H  =F489*E489*G489   <- as written in H489  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=82.72293273
    K  =RANK(H489,$H$5:$H$523)   <- as written in K489  (pattern 2 of 2 in this row)
        values: K=445
[490] B="nk Karisimbi Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=831249  fmt #,##0
    E  entered values: E=0.09590683629  fmt 0%
    F:G  entered values: F=68.9, G=12.39415393  fmt 0
    H  =F490*E490*G490   <- as written in H490  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=81.9003339
    K  =RANK(H490,$H$5:$H$523)   <- as written in K490  (pattern 2 of 2 in this row)
        values: K=446
[491] B="sk Uvira Zone de Santé" | C="Sud-Kivu" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=442684  fmt #,##0
    E  entered values: E=0.03512426093  fmt 0%
    F:G  entered values: F=306.9, G=7.443660792  fmt 0
    H  =F491*E491*G491   <- as written in H491  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=80.23995147
    K  =RANK(H491,$H$5:$H$523)   <- as written in K491  (pattern 2 of 2 in this row)
        values: K=448
[492] B="kn Kingasani Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=378000  fmt #,##0
    E  entered values: E=0.1221481692  fmt 0%
    F:G  entered values: F=142.8, G=4.430735673  fmt 0
    H  =F492*E492*G492   <- as written in H492  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=77.28425258
    K  =RANK(H492,$H$5:$H$523)   <- as written in K492  (pattern 2 of 2 in this row)
        values: K=449
[493] B="hk Katuba Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=278698  fmt #,##0
    E  entered values: E=0.1647358954  fmt 0%
    F:G  entered values: F=91.1, G=4.780000478  fmt 0
    H  =F493*E493*G493   <- as written in H493  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=71.73557071
    K  =RANK(H493,$H$5:$H$523)   <- as written in K493  (pattern 2 of 2 in this row)
        values: K=452
[494] B="nk Goma Zone de Santé" | C="Nord-Kivu" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=389031  fmt #,##0
    E  entered values: E=0.06780300287  fmt 0%
    F:G  entered values: F=79.1, G=12.26884013  fmt 0
    H  =F494*E494*G494   <- as written in H494  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=65.80045843
    K  =RANK(H494,$H$5:$H$523)   <- as written in K494  (pattern 2 of 2 in this row)
        values: K=454
[495] B="kn Binza Ozone Zone de Santé" | C="Kinshasa" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=743125  fmt #,##0
    E  entered values: E=0.1111647245  fmt 0%
    F:G  entered values: F=261.8, G=2.160304171  fmt 0
    H  =F495*E495*G495   <- as written in H495  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=62.87116999
    K  =RANK(H495,$H$5:$H$523)   <- as written in K495  (pattern 2 of 2 in this row)
        values: K=456
[496] B="ke Lukelenge Zone de Santé" | C="Kasaï-Oriental" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=358880  fmt #,##0
    E  entered values: E=0.2732936963  fmt 0%
    F:G  entered values: F=185.4, G=1.223316411  fmt 0
    H  =F496*E496*G496   <- as written in H496  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=61.98379265
    K  =RANK(H496,$H$5:$H$523)   <- as written in K496  (pattern 2 of 2 in this row)
        values: K=459
[497] B="hk Kamalondo Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=47578  fmt #,##0
    E  entered values: E=0.1691116273  fmt 0%
    F:G  entered values: F=125.3, G=2.630609775  fmt 0
    H  =F497*E497*G497   <- as written in H497  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=55.74179751
    K  =RANK(H497,$H$5:$H$523)   <- as written in K497  (pattern 2 of 2 in this row)
        values: K=461
[498] B="kn Matete Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=425942  fmt #,##0
    E  entered values: E=0.110989511  fmt 0%
    F:G  entered values: F=113.4, G=4.357678229  fmt 0
    H  =F498*E498*G498   <- as written in H498  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=54.84665569
    K  =RANK(H498,$H$5:$H$523)   <- as written in K498  (pattern 2 of 2 in this row)
        values: K=463
[499] B="hk Kampemba Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=894999  fmt #,##0
    E  entered values: E=0.1895926084  fmt 0%
    F:G  entered values: F=113.5, G=2.456714579  fmt 0
    H  =F499*E499*G499   <- as written in H499  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=52.865454
    K  =RANK(H499,$H$5:$H$523)   <- as written in K499  (pattern 2 of 2 in this row)
        values: K=464
[500] B="kn Bumbu Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=509484  fmt #,##0
    E  entered values: E=0.1103014753  fmt 0%
    F:G  entered values: F=74.3, G=6.169778054  fmt 0
    H  =F500*E500*G500   <- as written in H500  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=50.56379668
    K  =RANK(H500,$H$5:$H$523)   <- as written in K500  (pattern 2 of 2 in this row)
        values: K=465
[501] B="hk Ruashi Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=858038  fmt #,##0
    E  entered values: E=0.2149735001  fmt 0%
    F:G  entered values: F=132.5, G=1.679699609  fmt 0
    H  =F501*E501*G501   <- as written in H501  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=47.84454478
    K  =RANK(H501,$H$5:$H$523)   <- as written in K501  (pattern 2 of 2 in this row)
        values: K=467
[502] B="kn Ngaba Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=272629  fmt #,##0
    E  entered values: E=0.1095162078  fmt 0%
    F:G  entered values: F=70.9, G=5.376151392  fmt 0
    H  =F502*E502*G502   <- as written in H502  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=41.74419805
    K  =RANK(H502,$H$5:$H$523)   <- as written in K502  (pattern 2 of 2 in this row)
        values: K=470
[503] B="ke Bipemba Zone de Santé" | C="Kasaï-Oriental" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=458096  fmt #,##0
    E  entered values: E=0.2283079997  fmt 0%
    F:G  entered values: F=196.1, G=0.9011586648  fmt 0
    H  =F503*E503*G503   <- as written in H503  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=40.34595367
    K  =RANK(H503,$H$5:$H$523)   <- as written in K503  (pattern 2 of 2 in this row)
        values: K=471
[504] B="kn Masina 2 Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=630516  fmt #,##0
    E  entered values: E=0.1377987824  fmt 0%
    F:G  entered values: F=129.2, G=1.785910189  fmt 0
    H  =F504*E504*G504   <- as written in H504  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=31.79563545
    K  =RANK(H504,$H$5:$H$523)   <- as written in K504  (pattern 2 of 2 in this row)
        values: K=477
[505] B="kn Binza Meteo Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=719695  fmt #,##0
    E  entered values: E=0.1323947199  fmt 0%
    F:G  entered values: F=74.6, G=3.207953022  fmt 0
    H  =F505*E505*G505   <- as written in H505  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=31.68381671
    K  =RANK(H505,$H$5:$H$523)   <- as written in K505  (pattern 2 of 2 in this row)
        values: K=478
[506] B="hk Kenya Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=403820  fmt #,##0
    E  entered values: E=0.1717599742  fmt 0%
    F:G  entered values: F=77.5, G=2.173007624  fmt 0
    H  =F506*E506*G506   <- as written in H506  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=28.92576934
    K  =RANK(H506,$H$5:$H$523)   <- as written in K506  (pattern 2 of 2 in this row)
        values: K=480
[507] B="ke Diulu Zone de Santé" | C="Kasaï-Oriental" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=470334  fmt #,##0
    E  entered values: E=0.2122764675  fmt 0%
    F:G  entered values: F=145.7, G=0.6795878979  fmt 0
    H  =F507*E507*G507   <- as written in H507  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=21.01875752
    K  =RANK(H507,$H$5:$H$523)   <- as written in K507  (pattern 2 of 2 in this row)
        values: K=485
[508] B="kn Kikimi Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=525710  fmt #,##0
    E  entered values: E=0.1913435347  fmt 0%
    F:G  entered values: F=94.1, G=1.135405638  fmt 0
    H  =F508*E508*G508   <- as written in H508  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=20.4434629
    K  =RANK(H508,$H$5:$H$523)   <- as written in K508  (pattern 2 of 2 in this row)
        values: K=486
[509] B="ke Nzaba Zone de Santé" | C="Kasaï-Oriental" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=377216  fmt #,##0
    E  entered values: E=0.1937699541  fmt 0%
    F:G  entered values: F=145.2, G=0.5755097578  fmt 0
    H  =F509*E509*G509   <- as written in H509  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=16.1921957
    K  =RANK(H509,$H$5:$H$523)   <- as written in K509  (pattern 2 of 2 in this row)
        values: K=490
[510] B="ke Lubilanji Zone de Santé" | C="Kasaï-Oriental" | I="3) Élevé 3" | J="Priorité 5"
    D  entered values: D=317336  fmt #,##0
    E  entered values: E=0.2055750513  fmt 0%
    F:G  entered values: F=222.1, G=0.3284104605  fmt 0
    H  =F510*E510*G510   <- as written in H510  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=14.99463669
    K  =RANK(H510,$H$5:$H$523)   <- as written in K510  (pattern 2 of 2 in this row)
        values: K=492
[511] B="ke Kansele Zone de Santé" | C="Kasaï-Oriental" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=332972  fmt #,##0
    E  entered values: E=0.2138956277  fmt 0%
    F:G  entered values: F=197.1, G=0.3301921058  fmt 0
    H  =F511*E511*G511   <- as written in H511  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=13.92051227
    K  =RANK(H511,$H$5:$H$523)   <- as written in K511  (pattern 2 of 2 in this row)
        values: K=493
[512] B="hk Tshamilemba Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=399450  fmt #,##0
    E  entered values: E=0.1518513014  fmt 0%
    F:G  entered values: F=116.4, G=0.6838471875  fmt 0
    H  =F512*E512*G512   <- as written in H512  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=12.08733514
    K  =RANK(H512,$H$5:$H$523)   <- as written in K512  (pattern 2 of 2 in this row)
        values: K=494
[513] B="kn Makala Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=506844  fmt #,##0
    E  entered values: E=0.1089090942  fmt 0%
    F:G  entered values: F=98.1, G=1.005075632  fmt 0
    H  =F513*E513*G513   <- as written in H513  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=10.7382101
    K  =RANK(H513,$H$5:$H$523)   <- as written in K513  (pattern 2 of 2 in this row)
        values: K=495
[514] B="kn Ngiri Ngiri Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=237388  fmt #,##0
    E  entered values: E=0.113627417  fmt 0%
    F:G  entered values: F=89.8, G=0.8794301293  fmt 0
    H  =F514*E514*G514   <- as written in H514  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=8.973478188
    K  =RANK(H514,$H$5:$H$523)   <- as written in K514  (pattern 2 of 2 in this row)
        values: K=497
[515] B="sk Bagira Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=294171  fmt #,##0
    E  entered values: E=0.06519782081  fmt 0%
    F:G  entered values: F=43.5, G=2.619035147  fmt 0
    H  =F515*E515*G515   <- as written in H515  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=7.427859215
    K  =RANK(H515,$H$5:$H$523)   <- as written in K515  (pattern 2 of 2 in this row)
        values: K=499
[516] B="sk Ibanda Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=807764  fmt #,##0
    E  entered values: E=0.03960046786  fmt 0%
    F:G  entered values: F=25.2, G=5.970136963  fmt 0
    H  =F516*E516*G516   <- as written in H516  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5.957789467
    K  =RANK(H516,$H$5:$H$523)   <- as written in K516  (pattern 2 of 2 in this row)
        values: K=502
[517] B="kn Bandalungwa Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=257048  fmt #,##0
    E  entered values: E=0.1014754719  fmt 0%
    F:G  entered values: F=142.7, G=0.3573853686  fmt 0
    H  =F517*E517*G517   <- as written in H517  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=5.17513664
    K  =RANK(H517,$H$5:$H$523)   <- as written in K517  (pattern 2 of 2 in this row)
        values: K=503
[518] B="kn Kalamu 1 Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=228951  fmt #,##0
    E  entered values: E=0.1014674529  fmt 0%
    F:G  entered values: F=48.9, G=0.5050530558  fmt 0
    H  =F518*E518*G518   <- as written in H518  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2.505951267
    K  =RANK(H518,$H$5:$H$523)   <- as written in K518  (pattern 2 of 2 in this row)
        values: K=505
[519] B="kn Kinshasa Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=253724  fmt #,##0
    E  entered values: E=0.1036944229  fmt 0%
    F:G  entered values: F=52.3, G=0.4136744217  fmt 0
    H  =F519*E519*G519   <- as written in H519  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=2.243446701
    K  =RANK(H519,$H$5:$H$523)   <- as written in K519  (pattern 2 of 2 in this row)
        values: K=506
[520] B="sk Kadutu Zone de Santé" | C="Sud-Kivu" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=630290  fmt #,##0
    E  entered values: E=0.04171152355  fmt 0%
    F:G  entered values: F=20.4, G=1.483463095  fmt 0
    H  =F520*E520*G520   <- as written in H520  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=1.262301119
    K  =RANK(H520,$H$5:$H$523)   <- as written in K520  (pattern 2 of 2 in this row)
        values: K=507
[521] B="hk Kowe Zone de Santé" | C="Haut-Katanga" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=88221  fmt #,##0
    E  entered values: E=0.1002618968  fmt 0%
    F:G  entered values: F=28.8, G=0  fmt 0
    H  =F521*E521*G521   <- as written in H521  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    K  =RANK(H521,$H$5:$H$523)   <- as written in K521  (pattern 2 of 2 in this row)
        values: K=512
[522] B="kn Barumbu Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=232122  fmt #,##0
    E  entered values: E=0.1532592701  fmt 0%
    F:G  entered values: F=73.5, G=0  fmt 0
    H  =F522*E522*G522   <- as written in H522  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    K  =RANK(H522,$H$5:$H$523)   <- as written in K522  (pattern 2 of 2 in this row)
        values: K=512
[523] B="kn Kasa Vubu Zone de Santé" | C="Kinshasa" | I="4) Modéré" | J="Priorité 5"
    D  entered values: D=191650  fmt #,##0
    E  entered values: E=0.1015106624  fmt 0%
    F:G  entered values: F=89.3, G=0  fmt 0
    H  =F523*E523*G523   <- as written in H523  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=0
    K  =RANK(H523,$H$5:$H$523)   <- as written in K523  (pattern 2 of 2 in this row)
        values: K=512
[524]
    D  =sum(D5:D523)   <- as written in D524  fmt #,##0
        values: D=137994612
[526] B="AVG K-O"
```
