# Calcs for Supplements Delivered

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Region" | C="Target population" | D="Year" | E="Round" | F="Admin coverage" | G="Totals" | H="Target pop" | I="Admin coverage" | J="# of districts"
[2] A="Cote d'Ivoire" | B="Abengourou" | E="R2" | G="R2 2023"
    C  entered values: C=139994  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1  fmt 0%
    H  =sum(C2:C103)   <- as written in H2  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=4508401
    I  =AVERAGE.WEIGHTED(F2:F103,C2:C103)   <- Google-only formula recovered from the export wrapper, as in I2; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: I=0.9346978186
    J  =ROWS(E2:E103)   <- as written in J2  (pattern 3 of 3 in this row)
        values: J=102
[3] A="Cote d'Ivoire" | B="ABOBO EST" | E="R2" | G="R1 2024"
    C  entered values: C=78667  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.47  fmt 0%
    H  =sum(C104:C)   <- as written in H3  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=4890907
    I  =AVERAGE.WEIGHTED(F104:F,C104:C)   <- Google-only formula recovered from the export wrapper, as in I3; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00%
        values: I=0.8525444381
    J  =ROWS(E104:X)   <- as written in J3  (pattern 3 of 3 in this row)
        values: J=104
[4] A="Cote d'Ivoire" | B="ABOBO OUEST" | E="R2"
    C  entered values: C=67604  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.71  fmt 0%
[5] A="Cote d'Ivoire" | B="ABOISSO" | E="R2"
    C  entered values: C=43652  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.83  fmt 0%
[6] A="Cote d'Ivoire" | B="ADIAKE" | E="R2"
    C  entered values: C=10124  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.86  fmt 0%
[7] A="Cote d'Ivoire" | B="ADJAME-PLATEAU-ATTECOUBE" | E="R2"
    C  entered values: C=63871  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.54  fmt 0%
[8] A="Cote d'Ivoire" | B="Adzopé" | E="R2"
    C  entered values: C=60617  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.99  fmt 0%
[9] A="Cote d'Ivoire" | B="AGBOVILLE" | E="R2"
    C  entered values: C=44125  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.97  fmt 0%
[10] A="Cote d'Ivoire" | B="Agnibilékrou" | E="R2"
    C  entered values: C=56131  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.01  fmt 0%
[11] A="Cote d'Ivoire" | B="Akoupé" | E="R2"
    C  entered values: C=52185  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.99  fmt 0%
[12] A="Cote d'Ivoire" | B="Alépé" | E="R2"
    C  entered values: C=63936  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.99  fmt 0%
[13] A="Cote d'Ivoire" | B="ANYAMA" | E="R2"
    C  entered values: C=48333  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.77  fmt 0%
[14] A="Cote d'Ivoire" | B="ARRAH" | E="R2"
    C  entered values: C=10732  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.79  fmt 0%
[15] A="Cote d'Ivoire" | B="Bangolo" | E="R2"
    C  entered values: C=93642  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.97  fmt 0%
[16] A="Cote d'Ivoire" | B="Béoumi" | E="R2"
    C  entered values: C=49273  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.02  fmt 0%
[17] A="Cote d'Ivoire" | B="Bettié" | E="R2"
    C  entered values: C=22661  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1  fmt 0%
[18] A="Cote d'Ivoire" | B="Biankouma" | E="R2"
    C  entered values: C=67350  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.99  fmt 0%
[19] A="Cote d'Ivoire" | B="Bloléquin" | E="R2"
    C  entered values: C=42493  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.06  fmt 0%
[20] A="Cote d'Ivoire" | B="BOCANDA" | E="R2"
    C  entered values: C=16674  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.74  fmt 0%
[21] A="Cote d'Ivoire" | B="Bondoukou" | E="R2"
    C  entered values: C=71892  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.05  fmt 0%
[22] A="Cote d'Ivoire" | B="BONGOUANOU" | E="R2"
    C  entered values: C=19215  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1  fmt 0%
[23] A="Cote d'Ivoire" | B="Botro" | E="R2"
    C  entered values: C=25358  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.08  fmt 0%
[24] A="Cote d'Ivoire" | B="BOUAFLE" | E="R2"
    C  entered values: C=57086  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.66  fmt 0%
[25] A="Cote d'Ivoire" | B="Bouaké Nord-Est" | E="R2"
    C  entered values: C=105720  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1  fmt 0%
[26] A="Cote d'Ivoire" | B="Bouaké Nord-Ouest" | E="R2"
    C  entered values: C=94714  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.01  fmt 0%
[27] A="Cote d'Ivoire" | B="Bouaké Sud" | E="R2"
    C  entered values: C=52540  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1  fmt 0%
[28] A="Cote d'Ivoire" | B="Boundiali" | E="R2"
    C  entered values: C=46779  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.02  fmt 0%
[29] A="Cote d'Ivoire" | B="BUYO" | E="R2"
    C  entered values: C=24522  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.1  fmt 0%
[30] A="Cote d'Ivoire" | B="COCODY BINGERVILLE" | E="R2"
    C  entered values: C=81953  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.85  fmt 0%
[31] A="Cote d'Ivoire" | B="DABAKALA" | E="R2"
    C  entered values: C=34618  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.96  fmt 0%
[32] A="Cote d'Ivoire" | B="DABOU" | E="R2"
    C  entered values: C=23520  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.81  fmt 0%
[33] A="Cote d'Ivoire" | B="DALOA" | E="R2"
    C  entered values: C=82913  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.93  fmt 0%
[34] A="Cote d'Ivoire" | B="Danané" | E="R2"
    C  entered values: C=103955  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.98  fmt 0%
[35] A="Cote d'Ivoire" | B="DAOUKRO" | E="R2"
    C  entered values: C=25076  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.86  fmt 0%
[36] A="Cote d'Ivoire" | B="DIANRA" | E="R2"
    C  entered values: C=19487  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.9  fmt 0%
[37] A="Cote d'Ivoire" | B="DIDIEVI" | E="R2"
    C  entered values: C=11496  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.94  fmt 0%
[38] A="Cote d'Ivoire" | B="DIKODOUGOU" | E="R2"
    C  entered values: C=14507  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.41  fmt 0%
[39] A="Cote d'Ivoire" | B="DIMBOKRO" | E="R2"
    C  entered values: C=10794  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.86  fmt 0%
[40] A="Cote d'Ivoire" | B="Divo" | E="R2"
    C  entered values: C=153516  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.03  fmt 0%
[41] A="Cote d'Ivoire" | B="Duékoué" | E="R2"
    C  entered values: C=151996  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.97  fmt 0%
[42] A="Cote d'Ivoire" | B="FRESCO" | E="R2"
    C  entered values: C=14887  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.16  fmt 0%
[43] A="Cote d'Ivoire" | B="Gagnoa 1" | E="R2"
    C  entered values: C=109554  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.01  fmt 0%
[44] A="Cote d'Ivoire" | B="Gagnoa 2" | E="R2"
    C  entered values: C=53010  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1  fmt 0%
[45] A="Cote d'Ivoire" | B="GRAND-BASSAM" | E="R2"
    C  entered values: C=26140  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.9  fmt 0%
[46] A="Cote d'Ivoire" | B="GRAND-LAHOU" | E="R2"
    C  entered values: C=19438  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.78  fmt 0%
[47] A="Cote d'Ivoire" | B="GUEYO" | E="R2"
    C  entered values: C=14837  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.08  fmt 0%
[48] A="Cote d'Ivoire" | B="Guitry" | E="R2"
    C  entered values: C=60411  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.03  fmt 0%
[49] A="Cote d'Ivoire" | B="ISSIA" | E="R2"
    C  entered values: C=49642  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.82  fmt 0%
[50] A="Cote d'Ivoire" | B="JACQUEVILLE" | E="R2"
    C  entered values: C=9772  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.89  fmt 0%
[51] A="Cote d'Ivoire" | B="Kani" | E="R2"
    C  entered values: C=27930  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.04  fmt 0%
[52] A="Cote d'Ivoire" | B="KATIOLA" | E="R2"
    C  entered values: C=16894  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.91  fmt 0%
[53] A="Cote d'Ivoire" | B="KORHOGO 1" | E="R2"
    C  entered values: C=80280  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.94  fmt 0%
[54] A="Cote d'Ivoire" | B="KORHOGO 2" | E="R2"
    C  entered values: C=15732  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.75  fmt 0%
[55] A="Cote d'Ivoire" | B="Koro" | E="R2"
    C  entered values: C=16530  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.04  fmt 0%
[56] A="Cote d'Ivoire" | B="KOUASSI KOUASSIKRO" | E="R2"
    C  entered values: C=3994  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.74  fmt 0%
[57] A="Cote d'Ivoire" | B="KOUMASSI" | E="R2"
    C  entered values: C=37138  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.69  fmt 0%
[58] A="Cote d'Ivoire" | B="Koun Fao" | E="R2"
    C  entered values: C=38608  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.97  fmt 0%
[59] A="Cote d'Ivoire" | B="KOUNAHIRI" | E="R2"
    C  entered values: C=15757  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.95  fmt 0%
[60] A="Cote d'Ivoire" | B="Kouto" | E="R2"
    C  entered values: C=45333  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.02  fmt 0%
[61] A="Cote d'Ivoire" | B="Lakota" | E="R2"
    C  entered values: C=80730  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.01  fmt 0%
[62] A="Cote d'Ivoire" | B="Madinani" | E="R2"
    C  entered values: C=20568  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.01  fmt 0%
[63] A="Cote d'Ivoire" | B="Man" | E="R2"
    C  entered values: C=107895  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.98  fmt 0%
[64] A="Cote d'Ivoire" | B="MANKONO" | E="R2"
    C  entered values: C=40186  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.03  fmt 0%
[65] A="Cote d'Ivoire" | B="M'BAHIAKRO" | E="R2"
    C  entered values: C=8951  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.03  fmt 0%
[66] A="Cote d'Ivoire" | B="M'BATTO" | E="R2"
    C  entered values: C=16432  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.04  fmt 0%
[67] A="Cote d'Ivoire" | B="M'BENGUE" | E="R2"
    C  entered values: C=17581  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.93  fmt 0%
[68] A="Cote d'Ivoire" | B="MEAGUI" | E="R2"
    C  entered values: C=38693  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.98  fmt 0%
[69] A="Cote d'Ivoire" | B="MINIGNAN" | E="R2"
    C  entered values: C=9715  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.53  fmt 0%
[70] A="Cote d'Ivoire" | B="NIAKARAMADOUGOU" | E="R2"
    C  entered values: C=25597  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.55  fmt 0%
[71] A="Cote d'Ivoire" | B="Odienné" | E="R2"
    C  entered values: C=54775  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.99  fmt 0%
[72] A="Cote d'Ivoire" | B="Ouaninou" | E="R2"
    C  entered values: C=14581  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.02  fmt 0%
[73] A="Cote d'Ivoire" | B="Oumé" | E="R2"
    C  entered values: C=65598  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.01  fmt 0%
[74] A="Cote d'Ivoire" | B="PORT-BOUET-VRIDI" | E="R2"
    C  entered values: C=65228  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.04  fmt 0%
[75] A="Cote d'Ivoire" | B="PRIKRO" | E="R2"
    C  entered values: C=12523  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.97  fmt 0%
[76] A="Cote d'Ivoire" | B="Sakassou" | E="R2"
    C  entered values: C=27492  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.97  fmt 0%
[77] A="Cote d'Ivoire" | B="Sandegue" | E="R2"
    C  entered values: C=13252  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.99  fmt 0%
[78] A="Cote d'Ivoire" | B="SAN-PEDRO" | E="R2"
    C  entered values: C=97882  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.76  fmt 0%
[79] A="Cote d'Ivoire" | B="SASSANDRA" | E="R2"
    C  entered values: C=47635  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.03  fmt 0%
[80] A="Cote d'Ivoire" | B="Séguéla" | E="R2"
    C  entered values: C=69510  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.02  fmt 0%
[81] A="Cote d'Ivoire" | B="SIKENSI" | E="R2"
    C  entered values: C=14313  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.95  fmt 0%
[82] A="Cote d'Ivoire" | B="SINEMATIALI" | E="R2"
    C  entered values: C=10140  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.01  fmt 0%
[83] A="Cote d'Ivoire" | B="SINFRA" | E="R2"
    C  entered values: C=29516  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.81  fmt 0%
[84] A="Cote d'Ivoire" | B="SOUBRE" | E="R2"
    C  entered values: C=74803  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.03  fmt 0%
[85] A="Cote d'Ivoire" | B="TABOU" | E="R2"
    C  entered values: C=38245  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.95  fmt 0%
[86] A="Cote d'Ivoire" | B="Tanda" | E="R2"
    C  entered values: C=27156  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.01  fmt 0%
[87] A="Cote d'Ivoire" | B="TENGRELA" | E="R2"
    C  entered values: C=22354  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.9  fmt 0%
[88] A="Cote d'Ivoire" | B="TIAPOUM" | E="R2"
    C  entered values: C=9203  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.89  fmt 0%
[89] A="Cote d'Ivoire" | B="TIASSALE" | E="R2"
    C  entered values: C=41995  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.74  fmt 0%
[90] A="Cote d'Ivoire" | B="TIEBISSOU" | E="R2"
    C  entered values: C=15036  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.04  fmt 0%
[91] A="Cote d'Ivoire" | B="Touba" | E="R2"
    C  entered values: C=25183  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.99  fmt 0%
[92] A="Cote d'Ivoire" | B="Toulepleu" | E="R2"
    C  entered values: C=19884  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.11  fmt 0%
[93] A="Cote d'Ivoire" | B="TOUMODI" | E="R2"
    C  entered values: C=24778  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.88  fmt 0%
[94] A="Cote d'Ivoire" | B="Transua" | E="R2"
    C  entered values: C=26058  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1  fmt 0%
[95] A="Cote d'Ivoire" | B="TREICHVILLE-MARCORY" | E="R2"
    C  entered values: C=26110  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.07  fmt 0%
[96] A="Cote d'Ivoire" | B="VAVOUA" | E="R2"
    C  entered values: C=61561  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.97  fmt 0%
[97] A="Cote d'Ivoire" | B="Yakassé Attobrou" | E="R2"
    C  entered values: C=24019  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.03  fmt 0%
[98] A="Cote d'Ivoire" | B="YAMOUSSOUKRO" | E="R2"
    C  entered values: C=44279  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.38  fmt 0%
[99] A="Cote d'Ivoire" | B="YOPOUGON-EST" | E="R2"
    C  entered values: C=64206  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.63  fmt 0%
[100] A="Cote d'Ivoire" | B="YOPOUGON-OUEST SONGON" | E="R2"
    C  entered values: C=96179  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=1.12  fmt 0%
[101] A="Cote d'Ivoire" | B="ZOUAN-HOUNIEN" | E="R2"
    C  entered values: C=20808  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.96  fmt 0%
[102] A="Cote d'Ivoire" | B="ZOUKOUGBEU" | E="R2"
    C  entered values: C=19652  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.8  fmt 0%
[103] A="Cote d'Ivoire" | B="ZUENOULA" | E="R2"
    C  entered values: C=38491  fmt #,##0
    D  entered values: D=2023
    F  entered values: F=0.87  fmt 0%
[104] A="Cote d'Ivoire" | B="ABENGOUROU" | E="R1"
    C  entered values: C=144054  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.99  fmt 0%
[105] A="Cote d'Ivoire" | B="ABOBO EST" | E="R1"
    C  entered values: C=92422  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.7  fmt 0%
[106] A="Cote d'Ivoire" | B="ABOBO OUEST" | E="R1"
    C  entered values: C=79249  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.89  fmt 0%
[107] A="Cote d'Ivoire" | B="ABOISSO" | E="R1"
    C  entered values: C=50307  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.34  fmt 0%
[108] A="Cote d'Ivoire" | B="ADIAKE" | E="R1"
    C  entered values: C=11795  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.46  fmt 0%
[109] A="Cote d'Ivoire" | B="ADJAME-PLATEAU-ATTECOUBE" | E="R1"
    C  entered values: C=74069  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.43  fmt 0%
[110] A="Cote d'Ivoire" | B="ADZOPE" | E="R1"
    C  entered values: C=62376  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.01  fmt 0%
[111] A="Cote d'Ivoire" | B="AGBOVILLE" | E="R1"
    C  entered values: C=50947  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.53  fmt 0%
[112] A="Cote d'Ivoire" | B="AGNIBILEKROU" | E="R1"
    C  entered values: C=57760  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.01  fmt 0%
[113] A="Cote d'Ivoire" | B="AKOUPE" | E="R1"
    C  entered values: C=53698  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.97  fmt 0%
[114] A="Cote d'Ivoire" | B="ALEPE" | E="R1"
    C  entered values: C=32895  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.04  fmt 0%
[115] A="Cote d'Ivoire" | B="ANYAMA" | E="R1"
    C  entered values: C=56761  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.95  fmt 0%
[116] A="Cote d'Ivoire" | B="ARRAH" | E="R1"
    C  entered values: C=12375  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.91  fmt 0%
[117] A="Cote d'Ivoire" | B="BANGOLO" | E="R1"
    C  entered values: C=96358  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.97  fmt 0%
[118] A="Cote d'Ivoire" | B="BEOUMI" | E="R1"
    C  entered values: C=50701  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.99  fmt 0%
[119] A="Cote d'Ivoire" | B="BETTIE" | E="R1"
    C  entered values: C=23318  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.97  fmt 0%
[120] A="Cote d'Ivoire" | B="BIANKOUMA" | E="R1"
    C  entered values: C=69303  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.04  fmt 0%
[121] A="Cote d'Ivoire" | B="BLOLEQUIN" | E="R1"
    C  entered values: C=43725  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.07  fmt 0%
[122] A="Cote d'Ivoire" | B="BOCANDA" | E="R1"
    C  entered values: C=19594  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.53  fmt 0%
[123] A="Cote d'Ivoire" | B="BONDOUKOU" | E="R1"
    C  entered values: C=73977  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.04  fmt 0%
[124] A="Cote d'Ivoire" | B="BONGOUANOU" | E="R1"
    C  entered values: C=22177  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.79  fmt 0%
[125] A="Cote d'Ivoire" | B="BOTRO" | E="R1"
    C  entered values: C=26093  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1  fmt 0%
[126] A="Cote d'Ivoire" | B="BOUAFLE" | E="R1"
    C  entered values: C=65408  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.68  fmt 0%
[127] A="Cote d'Ivoire" | B="BOUAKE NORD-EST" | E="R1"
    C  entered values: C=108786  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.98  fmt 0%
[128] A="Cote d'Ivoire" | B="BOUAKE NORD-OUEST" | E="R1"
    C  entered values: C=97460  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1  fmt 0%
[129] A="Cote d'Ivoire" | B="BOUAKE-SUD" | E="R1"
    C  entered values: C=54066  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.99  fmt 0%
[130] A="Cote d'Ivoire" | B="BOUNDIALI" | E="R1"
    C  entered values: C=48136  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1  fmt 0%
[131] A="Cote d'Ivoire" | B="BUYO" | E="R1"
    C  entered values: C=28051  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.1  fmt 0%
[132] A="Cote d'Ivoire" | B="COCODY BINGERVILLE" | E="R1"
    C  entered values: C=96538  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.85  fmt 0%
[133] A="Cote d'Ivoire" | B="DABAKALA" | E="R1"
    C  entered values: C=40115  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.1  fmt 0%
[134] A="Cote d'Ivoire" | B="DABOU" | E="R1"
    C  entered values: C=27363  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.97  fmt 0%
[135] A="Cote d'Ivoire" | B="DALOA" | E="R1"
    C  entered values: C=94890  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.31  fmt 0%
[136] A="Cote d'Ivoire" | B="DANANE" | E="R1"
    C  entered values: C=106970  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.96  fmt 0%
[137] A="Cote d'Ivoire" | B="DAOUKRO" | E="R1"
    C  entered values: C=29312  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.79  fmt 0%
[138] A="Cote d'Ivoire" | B="DIANRA" | E="R1"
    C  entered values: C=22430  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.68  fmt 0%
[139] A="Cote d'Ivoire" | B="DIDIEVI" | E="R1"
    C  entered values: C=13430  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.66  fmt 0%
[140] A="Cote d'Ivoire" | B="DIKODOUGOU" | E="R1"
    C  entered values: C=16584  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.78  fmt 0%
[141] A="Cote d'Ivoire" | B="DIMBOKRO" | E="R1"
    C  entered values: C=12647  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.55  fmt 0%
[142] A="Cote d'Ivoire" | B="DIVO" | E="R1"
    C  entered values: C=157968  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.02  fmt 0%
[143] A="Cote d'Ivoire" | B="DUEKOUE" | E="R1"
    C  entered values: C=156403  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.95  fmt 0%
[144] A="Cote d'Ivoire" | B="FERKESSEDOUGOU" | E="R1"
    C  entered values: C=28101  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.79  fmt 0%
[145] A="Cote d'Ivoire" | B="FRESCO" | E="R1"
    C  entered values: C=17069  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.46  fmt 0%
[146] A="Cote d'Ivoire" | B="GAGNOA1" | E="R1"
    C  entered values: C=112731  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.03  fmt 0%
[147] A="Cote d'Ivoire" | B="GAGNOA2" | E="R1"
    C  entered values: C=54547  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.96  fmt 0%
[148] A="Cote d'Ivoire" | B="GRAND-BASSAM" | E="R1"
    C  entered values: C=30252  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.68  fmt 0%
[149] A="Cote d'Ivoire" | B="GRAND-LAHOU" | E="R1"
    C  entered values: C=22501  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.54  fmt 0%
[150] A="Cote d'Ivoire" | B="GUIGLO" | E="R1"
    C  entered values: C=38990  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.69  fmt 0%
[151] A="Cote d'Ivoire" | B="GUITRY" | E="R1"
    C  entered values: C=62163  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.02  fmt 0%
[152] A="Cote d'Ivoire" | B="ISSIA" | E="R1"
    C  entered values: C=56568  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.69  fmt 0%
[153] A="Cote d'Ivoire" | B="JACQUEVILLE" | E="R1"
    C  entered values: C=11353  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.86  fmt 0%
[154] A="Cote d'Ivoire" | B="KANI" | E="R1"
    C  entered values: C=28741  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.02  fmt 0%
[155] A="Cote d'Ivoire" | B="KANIASSO" | E="R1"
    C  entered values: C=15834  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.53  fmt 0%
[156] A="Cote d'Ivoire" | B="KATIOLA" | E="R1"
    C  entered values: C=19071  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.41  fmt 0%
[157] A="Cote d'Ivoire" | B="KONG" | E="R1"
    C  entered values: C=23223  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.8  fmt 0%
[158] A="Cote d'Ivoire" | B="KORHOGO 1" | E="R1"
    C  entered values: C=92386  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.63  fmt 0%
[159] A="Cote d'Ivoire" | B="KORHOGO 2" | E="R1"
    C  entered values: C=17870  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.55  fmt 0%
[160] A="Cote d'Ivoire" | B="KORO" | E="R1"
    C  entered values: C=17009  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.04  fmt 0%
[161] A="Cote d'Ivoire" | B="KOUASSI KOUASSIKRO" | E="R1"
    C  entered values: C=4712  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.44  fmt 0%
[162] A="Cote d'Ivoire" | B="KOUIBLY" | E="R1"
    C  entered values: C=38363  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.77  fmt 0%
[163] A="Cote d'Ivoire" | B="KOUMASSI" | E="R1"
    C  entered values: C=43211  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.96  fmt 0%
[164] A="Cote d'Ivoire" | B="KOUNAHIRI" | E="R1"
    C  entered values: C=18197  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.74  fmt 0%
[165] A="Cote d'Ivoire" | B="KOUN-FAO" | E="R1"
    C  entered values: C=39728  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.97  fmt 0%
[166] A="Cote d'Ivoire" | B="KOUTO" | E="R1"
    C  entered values: C=46647  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.99  fmt 0%
[167] A="Cote d'Ivoire" | B="LAKOTA" | E="R1"
    C  entered values: C=83071  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1  fmt 0%
[168] A="Cote d'Ivoire" | B="MADINANI" | E="R1"
    C  entered values: C=21164  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.01  fmt 0%
[169] A="Cote d'Ivoire" | B="MAN" | E="R1"
    C  entered values: C=111024  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.01  fmt 0%
[170] A="Cote d'Ivoire" | B="MANKONO" | E="R1"
    C  entered values: C=46230  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.97  fmt 0%
[171] A="Cote d'Ivoire" | B="MBAHIAKRO" | E="R1"
    C  entered values: C=10312  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.11  fmt 0%
[172] A="Cote d'Ivoire" | B="M'BATTO" | E="R1"
    C  entered values: C=18897  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.06  fmt 0%
[173] A="Cote d'Ivoire" | B="M'BENGUE" | E="R1"
    C  entered values: C=20262  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1  fmt 0%
[174] A="Cote d'Ivoire" | B="MINIGNAN" | E="R1"
    C  entered values: C=11169  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.85  fmt 0%
[175] A="Cote d'Ivoire" | B="NIAKARAMADOUGOU" | E="R1"
    C  entered values: C=29536  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.35  fmt 0%
[176] A="Cote d'Ivoire" | B="ODIENNE" | E="R1"
    C  entered values: C=56364  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.98  fmt 0%
[177] A="Cote d'Ivoire" | B="OUANGOLODOUGOU" | E="R1"
    C  entered values: C=46872  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.11  fmt 0%
[178] A="Cote d'Ivoire" | B="OUANINOU" | E="R1"
    C  entered values: C=15004  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1  fmt 0%
[179] A="Cote d'Ivoire" | B="OUME" | E="R1"
    C  entered values: C=67501  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.01  fmt 0%
[180] A="Cote d'Ivoire" | B="PORT-BOUET-VRIDI" | E="R1"
    C  entered values: C=76102  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.42  fmt 0%
[181] A="Cote d'Ivoire" | B="PRIKRO" | E="R1"
    C  entered values: C=14499  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.81  fmt 0%
[182] A="Cote d'Ivoire" | B="SAKASSOU" | E="R1"
    C  entered values: C=28289  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.97  fmt 0%
[183] A="Cote d'Ivoire" | B="SANDEGUE" | E="R1"
    C  entered values: C=13637  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.03  fmt 0%
[184] A="Cote d'Ivoire" | B="SAN-PEDRO" | E="R1"
    C  entered values: C=113006  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.23  fmt 0%
[185] A="Cote d'Ivoire" | B="SASSANDRA" | E="R1"
    C  entered values: C=54655  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.09  fmt 0%
[186] A="Cote d'Ivoire" | B="SEGUELA" | E="R1"
    C  entered values: C=71526  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.04  fmt 0%
[187] A="Cote d'Ivoire" | B="SIKENSI" | E="R1"
    C  entered values: C=16535  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.53  fmt 0%
[188] A="Cote d'Ivoire" | B="SINEMATIALI" | E="R1"
    C  entered values: C=11574  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.41  fmt 0%
[189] A="Cote d'Ivoire" | B="SINFRA" | E="R1"
    C  entered values: C=33795  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.78  fmt 0%
[190] A="Cote d'Ivoire" | B="TABOU" | E="R1"
    C  entered values: C=44412  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.52  fmt 0%
[191] A="Cote d'Ivoire" | B="TAI" | E="R1"
    C  entered values: C=18067  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.58  fmt 0%
[192] A="Cote d'Ivoire" | B="TANDA" | E="R1"
    C  entered values: C=27943  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.01  fmt 0%
[193] A="Cote d'Ivoire" | B="TIAPOUM" | E="R1"
    C  entered values: C=10643  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.67  fmt 0%
[194] A="Cote d'Ivoire" | B="TIASSALE" | E="R1"
    C  entered values: C=48692  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.22  fmt 0%
[195] A="Cote d'Ivoire" | B="TIEBISSOU" | E="R1"
    C  entered values: C=17572  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.86  fmt 0%
[196] A="Cote d'Ivoire" | B="TOUBA" | E="R1"
    C  entered values: C=25913  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.97  fmt 0%
[197] A="Cote d'Ivoire" | B="TOULEUPLEU" | E="R1"
    C  entered values: C=20460  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.21  fmt 0%
[198] A="Cote d'Ivoire" | B="TOUMODI" | E="R1"
    C  entered values: C=29083  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.84  fmt 0%
[199] A="Cote d'Ivoire" | B="TRANSUA" | E="R1"
    C  entered values: C=26814  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1  fmt 0%
[200] A="Cote d'Ivoire" | B="TREICHVILLE-MARCORY" | E="R1"
    C  entered values: C=30051  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.73  fmt 0%
[201] A="Cote d'Ivoire" | B="VAVOUA" | E="R1"
    C  entered values: C=69553  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.17  fmt 0%
[202] A="Cote d'Ivoire" | B="YAKASSE-ATTOBROU" | E="R1"
    C  entered values: C=24716  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.01  fmt 0%
[203] A="Cote d'Ivoire" | B="YAMOUSSOUKRO" | E="R1"
    C  entered values: C=51765  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.74  fmt 0%
[204] A="Cote d'Ivoire" | B="YOPOUGON-EST" | E="R1"
    C  entered values: C=75158  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.79  fmt 0%
[205] A="Cote d'Ivoire" | B="YOPOUGON-OUEST SONGON" | E="R1"
    C  entered values: C=112736  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.83  fmt 0%
[206] A="Cote d'Ivoire" | B="ZOUKOUGBEU" | E="R1"
    C  entered values: C=22475  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=1.12  fmt 0%
[207] A="Cote d'Ivoire" | B="ZUENOULA" | E="R1"
    C  entered values: C=44052  fmt #,##0
    D  entered values: D=2024
    F  entered values: F=0.87  fmt 0%
```
