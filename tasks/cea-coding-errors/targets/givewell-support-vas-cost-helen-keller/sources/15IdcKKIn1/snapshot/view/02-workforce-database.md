# Workforce database

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Region" | C="Year" | D="Round" | E="Natl / Regional actors planning" | F="district actors planning" | G="district actors training" | H="Health workers trained" | I="mobilisers supported" | J="Nb distributors supported" | K="Regional actors supervision" | L="district actors supervision" | M="Health workers supervision" | N="District actors evaluation" | O="Health workers evaluation"
[2] A="Burkina Faso" | B="Centre-Est"
    C:D  entered values: C=2024, D=1
    E:F,I:M  entered values: E=7, F=265, I=402, J=1384, K=14, L=75, M=196  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G:H  EMPTY (no value, no formula)
[3] A="Burkina Faso" | B="Centre-Ouest"
    C:D  entered values: C=2024, D=1
    E:F,I:M  entered values: E=15, F=335, I=667, J=1045, K=11, L=72, M=310  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G:H  EMPTY (no value, no formula)
[4] A="Burkina Faso" | B="Centre-Sud"
    C:D  entered values: C=2024, D=1
    E:F,I:M  entered values: E=12, F=188, I=210, J=210, K=9, L=36, M=179  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G:H  EMPTY (no value, no formula)
[5] A="Burkina Faso" | B="Hauts-Bassins"
    C:D  entered values: C=2024, D=1
    E:F,I:M  entered values: E=13, F=313, I=1026, J=1458, K=8, L=86, M=243  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G:H  EMPTY (no value, no formula)
[6] A="Burkina Faso" | B="Sud-Ouest"
    C:D  entered values: C=2024, D=1
    E:F,I:M  entered values: E=7, F=195, I=1406, J=1120, K=17, L=66, M=173  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G:H  EMPTY (no value, no formula)
[7] A="Cameroon" | B="ADAMAOUA"
    C:D  entered values: C=2024, D=1
    E:G,J:O  entered values: E=52, F=18, G=25, J=2573, K=7, L=33, M=129, N=37, O=335  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H  =3077+1327   <- as written in H7  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: H=4404
    I  =1327+23   <- as written in I7  (pattern 2 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=1350
[8] A="Cameroon" | B="CENTRE"
    C:D  entered values: C=2024, D=1
    E:G,J:M,O  entered values: E=19, F=84, G=156, J=6540, K=23, L=136, M=323, O=814  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H  =6540+3265   <- as written in H8  (pattern 1 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: H=9805
    I  =3265+24   <- as written in I8  (pattern 2 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=3289
    N  =43+89   <- as written in N8  (pattern 3 of 3 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=132
[9] A="Cameroon" | B="EST"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=7, F=41, G=86, H=4000, I=1151, J=2304, K=11, L=45, M=176, N=90, O=427  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[10] A="Cameroon" | B="EXTREME-NORD"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=19, F=57, G=67, H=13079, I=3851, J=7845, K=19, L=192, M=765, N=90, O=886  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[11] A="Cameroon" | B="LITTORAL"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=18, F=42, G=66, H=5776, I=1618, J=2838, K=18, L=153, M=284, N=114, O=525  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[12] A="Cameroon" | B="NORD"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=19, F=29, G=78, H=7372, I=2213, J=4422, K=12, L=93, M=162, N=63, O=399  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[13] A="Cameroon" | B="NORD-OUEST"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=19, F=45, G=100, H=2700, I=728, J=1860, K=14, L=63, M=248, N=79, O=601  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[14] A="Cameroon" | B="OUEST"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=21, F=52, G=100, H=4088, I=1161, J=2248, K=15, L=60, M=259, N=79, O=538  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[15] A="Cameroon" | B="SUD"
    C:D  entered values: C=2024, D=1
    E:G,I:O  entered values: E=20, F=37, G=64, I=560, J=1246, K=9, L=36, M=220, N=52, O=286  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H  =319+1246+534   <- as written in H15  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: H=2099
[16] A="Cameroon" | B="SUD-OUEST"
    C:D  entered values: C=2024, D=1
    E:G,I:N  entered values: E=19, F=41, G=95, I=943, J=1178, K=12, L=95, M=118, N=55  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    H  =420+1770+920   <- as written in H16  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: H=3110
[17] A="Cameroon" | B="NATIONAL LEVEL"
    C:D  entered values: C=2024, D=1
[18] A="DR Congo" | B="Kasai"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=28, H=3721, J=3721, K=20, L=18  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[19] A="DR Congo" | B="Kasai Oriental"
    C:D  entered values: C=2024, D=1
    G:H,J:L,N  entered values: G=29, H=2597, J=2597, K=20, L=19, N=19  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I,M  EMPTY (no value, no formula)
[20] A="DR Congo" | B="Kinshasa"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=53, H=6187, J=6187, K=18, L=35  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[21] A="DR Congo" | B="Kongo Central"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=41, H=2662, J=2662, K=10, L=31  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[22] A="DR Congo" | B="Kwango"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=52, H=1849, J=1849, K=10, L=14  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[23] A="DR Congo" | B="Kwilu"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=34, H=3815, J=3815, K=10, L=24  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[24] A="DR Congo" | B="Lomami"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=26, H=3237, J=3237, K=10, L=16  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[25] A="DR Congo" | B="Mai Ndombe"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=24, H=1583, J=1583, K=10, L=14  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[26] A="DR Congo" | B="Mongala"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=22, H=2179, J=2179, K=10, L=12  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[27] A="DR Congo" | B="Nord Ubangi"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=21, H=1286, J=1286, K=10, L=11  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[28] A="DR Congo" | B="Sankuru"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=26, H=1991, J=1991, K=10, L=16  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[29] A="DR Congo" | B="Sud Ubangi"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=26, H=2601, J=2601, K=10, L=16  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[30] A="DR Congo" | B="TSHUAPA"
    C:D  entered values: C=2024, D=1
    G:H,J:L  entered values: G=22, H=1603, J=1603, K=10, L=12  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I  EMPTY (no value, no formula)
[31] A="Guinea" | B="Conakry"
    C:D  entered values: C=2024, D=1
    H:N  entered values: H=1174, I=70, J=1050, K=10, L=33, M=124, N=104  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:G  EMPTY (no value, no formula)
[32] A="Guinea" | B="Faranah"
    C:D  entered values: C=2024, D=1
    H:N  entered values: H=1581, I=259, J=1212, K=8, L=33, M=110, N=132  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:G  EMPTY (no value, no formula)
[33] A="Guinea" | B="Kankan"
    C:D  entered values: C=2024, D=1
    H:N  entered values: H=3307, I=496, J=2575, K=10, L=49, M=236, N=195  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:G  EMPTY (no value, no formula)
[34] A="Guinea" | B="Kindia"
    C:D  entered values: C=2024, D=1
    H:N  entered values: H=2072, I=356, J=1539, K=10, L=36, M=178, N=90  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:G  EMPTY (no value, no formula)
[35] A="Guinea" | B="Labé"
    C:D  entered values: C=2024, D=1
    H:N  entered values: H=1591, I=251, J=1212, K=10, L=37, M=127, N=76  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:G  EMPTY (no value, no formula)
[36] A="Guinea" | B="Nzérékoré"
    C:D  entered values: C=2024, D=1
    H:N  entered values: H=2332, I=399, J=1718, K=12, L=52, M=214, N=197  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:G  EMPTY (no value, no formula)
[37] A="Guinea" | B="National"
    C:D  entered values: C=2024, D=1
    K  entered values: K=12  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:J  EMPTY (no value, no formula)
[38] A="Madagascar" | B="IHOROMBE"
    C:D  entered values: C=2024, D=1
    H,K:L  entered values: H=520, K=12, L=18  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:G,I:J  EMPTY (no value, no formula)
[39] A="Madagascar" | B="MENABE"
    C:D  entered values: C=2024, D=1
    H,L  entered values: H=909, L=30  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:G,I:K  EMPTY (no value, no formula)
[40] A="Madagascar" | B="SAVA"
    C:D  entered values: C=2024, D=1
    G:H,K:L  entered values: G=285, H=1427, K=13, L=24  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I:J  EMPTY (no value, no formula)
[41] A="Madagascar" | B="SOFIA"
    C:D  entered values: C=2024, D=1
    G:H,K:L  entered values: G=424, H=2121, K=14, L=28  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:F,I:J  EMPTY (no value, no formula)
[42] A="Madagascar" | B="ALAOTRA MANGORO"
    C:D  entered values: C=2024, D=1
    J  entered values: J=1618  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[43] A="Madagascar" | B="AMORON'I MANIA"
    C:D  entered values: C=2024, D=1
    J  entered values: J=1209  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[44] A="Madagascar" | B="ANALAMANGA"
    C:D  entered values: C=2024, D=1
    J  entered values: J=3461  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[45] A="Madagascar" | B="ATSINANANA"
    C:D  entered values: C=2024, D=1
    J  entered values: J=1995  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[46] A="Madagascar" | B="BETSIBOKA"
    C:D  entered values: C=2024, D=1
    J  entered values: J=595  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[47] A="Madagascar" | B="BOENI"
    C:D  entered values: C=2024, D=1
    J  entered values: J=1041  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[48] A="Madagascar" | B="BONGOLAVA"
    C:D  entered values: C=2024, D=1
    J  entered values: J=803  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[49] A="Madagascar" | B="DIANA"
    C:D  entered values: C=2024, D=1
    J  entered values: J=1135  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[50] A="Madagascar" | B="HAUTE MATSIATRA"
    C:D  entered values: C=2024, D=1
    J  entered values: J=1729  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[51] A="Madagascar" | B="ITASY"
    C:D  entered values: C=2024, D=1
    J  entered values: J=1084  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[52] A="Madagascar" | B="MELAKY"
    C:D  entered values: C=2024, D=1
    J  entered values: J=541  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[53] A="Madagascar" | B="VAKINANKARATRA"
    C:D  entered values: C=2024, D=1
    J  entered values: J=2326  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:I  EMPTY (no value, no formula)
[54] A="Madagascar" | B="NATIONAL LEVEL"
    C:D  entered values: C=2024, D=1
    K  entered values: K=6  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:J  EMPTY (no value, no formula)
[55] A="Mali" | B="Kayes"
    C:D  entered values: C=2024, D=1
    E:F,H:O  entered values: E=12, F=16, H=3294, I=2782, J=3066, K=24, L=57, M=228, N=28, O=456  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G  EMPTY (no value, no formula)
[56] A="Mali" | B="Segou"
    C:D  entered values: C=2024, D=1
    E:F,H:O  entered values: E=19, F=18, H=3145, I=2095, J=2873, K=18, L=60, M=272, N=36, O=520  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G  EMPTY (no value, no formula)
[57] A="Mali" | B="Koulikoro"
    C:D  entered values: C=2024, D=1
    E:F,H:O  entered values: E=15, F=22, H=2646, I=2301, J=2367, K=30, L=60, M=279, N=36, O=558  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    G  EMPTY (no value, no formula)
[58] A="Niger" | B="Agadez"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=17, F=102, G=144, H=253, I=260, J=775, K=12, L=60, M=40, N=34, O=112  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[59] A="Niger" | B="Diffa"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=14, F=98, G=115, H=250, I=335, J=819, K=6, L=60, M=83, N=17, O=103  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[60] A="Niger" | B="Dosso"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=40, F=200, G=239, H=706, I=906, J=2336, K=8, L=64, M=234, N=42, O=213  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[61] A="Niger" | B="Maradi"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=40, F=239, G=299, H=1170, I=1409, J=3419, K=15, L=135, M=342, N=46, O=251  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[62] A="Niger" | B="Tahoua"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=12, F=66, G=108, H=496, I=416, J=1117, K=7, L=45, M=112, N=3, O=96  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[63] A="Niger" | B="Tillabéry"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=28, F=285, G=84, H=285, I=1677, J=3090, K=23, L=178, M=309, N=55, O=296  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[64] A="Niger" | B="Zinder"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=56, F=281, G=84, H=281, I=700, J=2972, K=26, L=208, M=297, N=58, O=310  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[65] A="Niger" | B="Niamey"
    C:D  entered values: C=2024, D=1
    E:O  entered values: E=48, F=250, G=322, H=950, I=1200, J=3256, K=24, L=165, M=326, N=58, O=247  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[66] A="Niger" | B="National"
    C:D  entered values: C=2024, D=1
    K  entered values: K=38  fmt 0
    E:J  EMPTY (no value, no formula)
[67] A="Kenya" | B="National"
    C:D  entered values: C=2024, D=1
    I:J,L:M  entered values: I=25294, J=6576, L=748, M=71  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:H,K  EMPTY (no value, no formula)
[68] A="Nigeria" | B="National"
    C:D  entered values: C=2024, D=1
    I:M  entered values: I=4082, J=27759, K=165, L=4942, M=877  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    E:H  EMPTY (no value, no formula)
```
