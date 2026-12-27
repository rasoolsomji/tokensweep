# Baseline water treatment and di

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="District" | C="Date" | D="Baseline water treatment" | L="Diarrhea rates"
[2] D="Sample size" | E="Number of dispensers (as of December 2023)" [note] | F="# using any non-chlorine treatment (self-reported)" | G="# using any chlorine and non-chlorine treatment (self-reported)" | H="# using any chlorine treatment (self-reported)" | I="Total % treating water (self-reported)" [note] | J="Adjustment for self-report bias" [note] | K="Adjusted % treating water" | L="Diarrhea in last 7 days - Caretaker defined" | M="Diarrhea in last 14 days - Caretaker defined" | N="Diarrhea in last 7 days - WHO defined" | O="Diarrhea in last 14 days - WHO defined"
[3] A="Uganda" [note] | B="Bugiri"
    C  entered values: C=44866  fmt m/yyyy
    D:E  entered values: D=1740, E=1410  fmt #,##0
    F:H  entered values: F=115, G=0, H=6
    I  =sum(F3:H3)/D3   <- as written in I3  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.06954022989
    J,L:O  entered values: J=-0.04, L=0.1856, M=0.2084, N=0.1791, O=0.1968  fmt 0%
    K  =sum(I3*(1+J3))   <- as written in K3  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.06675862069
[4] B="Iganga"
    C  entered values: C=44866  fmt m/yyyy
    D:E  entered values: D=1762, E=1221  fmt #,##0
    F:H  entered values: F=163, G=0, H=0
    I  =sum(F4:H4)/D4   <- as written in I4  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.09250851305
    J,L:O  entered values: J=-0.04, L=0.1961, M=0.2474, N=0.2015, O=0.254  fmt 0%
    K  =sum(I4*(1+J4))   <- as written in K4  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.08880817253
[5] B="Kamuli"
    C  entered values: C=44866  fmt m/yyyy
    D:E  entered values: D=1904, E=1935  fmt #,##0
    F:H  entered values: F=126, G=1, H=4
    I  =sum(F5:H5)/D5   <- as written in I5  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.06880252101
    J,L:O  entered values: J=-0.04, L=0.2276, M=0.2887, N=0.2421, O=0.3053  fmt 0%
    K  =sum(I5*(1+J5))   <- as written in K5  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.06605042017
[6] A="Malawi" [note] | B="Balaka"
    C  entered values: C=44958  fmt mm/yyyy
    D:E,G  entered values: D=2011, E=2435, G=0  fmt #,##0
    F,H  entered values: F=76, H=13
    I  =sum(F6:H6)/D6   <- as written in I6  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.04425658876
    J,L:O  entered values: J=-0.06, L=0.1041, M=0.1472, N=0.0892, O=0.1152  fmt 0%
    K  =sum(I6*(1+J6))   <- as written in K6  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.04160119344
[7] B="Blantyre"
    C  entered values: C=44958  fmt mm/yyyy
    D:E  entered values: D=2048, E=2099  fmt #,##0
    F:H  entered values: F=69, G=2, H=44
    I  =sum(F7:H7)/D7   <- as written in I7  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.05615234375
    J,L:O  entered values: J=-0.06, L=0.1043, M=0.1504, N=0.107, O=0.1357  fmt 0%
    K  =sum(I7*(1+J7))   <- as written in K7  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.05278320313
[8] B="Mangochi"
    C  entered values: C=44958  fmt mm/yyyy
    D:E  entered values: D=2018, E=3098  fmt #,##0
    F:H  entered values: F=59, G=1, H=11
    I  =sum(F8:H8)/D8   <- as written in I8  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.03518334985
    J,L:O  entered values: J=-0.06, L=0.1301, M=0.1781, N=0.1268, O=0.1721  fmt 0%
    K  =sum(I8*(1+J8))   <- as written in K8  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.03307234886
[9] A="Uganda" [note] | B="Bugweri"
    C  entered values: C=45078  fmt mm/yyyy
    D  entered values: D=1565  fmt #,##0
    E:H  entered values: E=811, F=111, G=0, H=1
    I  =sum(F9:H9)/D9   <- as written in I9  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.07156549521
    J,L:O  entered values: J=-0.04, L=0.1566, M=0.1997, N=0.1804, O=0.2165  fmt 0%
    K  =sum(I9*(1+J9))   <- as written in K9  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.0687028754
[10] B="Busia"
    C  entered values: C=45079  fmt mm/yyyy
    D:E  entered values: D=1765, E=1439  fmt #,##0
    F:H  entered values: F=203, G=1, H=5
    I  =sum(F10:H10)/D10   <- as written in I10  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.1184135977
    J,L:O  entered values: J=-0.04, L=0.1964, M=0.2614, N=0.2309, O=0.2802  fmt 0%
    K  =sum(I10*(1+J10))   <- as written in K10  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.1136770538
[11] B="Buyende"
    C  entered values: C=45080  fmt mm/yyyy
    D  entered values: D=1583  fmt #,##0
    E:H  entered values: E=821, F=57, G=0, H=0
    I  =sum(F11:H11)/D11   <- as written in I11  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.03600758054
    J,L:O  entered values: J=-0.04, L=0.241, M=0.2566, N=0.2392, O=0.2458  fmt 0%
    K  =sum(I11*(1+J11))   <- as written in K11  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.03456727732
[12] B="Jinja"
    C  entered values: C=45081  fmt mm/yyyy
    D  entered values: D=1618  fmt #,##0
    E:H  entered values: E=856, F=125, G=1, H=2
    I  =sum(F12:H12)/D12   <- as written in I12  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.07911001236
    J,L:O  entered values: J=-0.04, L=0.2296, M=0.2711, N=0.2493, O=0.2792  fmt 0%
    K  =sum(I12*(1+J12))   <- as written in K12  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.07594561187
[13] B="Kaliro"
    C  entered values: C=45082  fmt mm/yyyy
    D  entered values: D=1539  fmt #,##0
    E:H  entered values: E=772, F=109, G=1, H=0
    I  =sum(F13:H13)/D13   <- as written in I13  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.07147498376
    J,L:O  entered values: J=-0.04, L=0.1989, M=0.237, N=0.2245, O=0.2577  fmt 0%
    K  =sum(I13*(1+J13))   <- as written in K13  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.06861598441
[14] B="Luuka"
    C  entered values: C=45083  fmt mm/yyyy
    D:E  entered values: D=1755, E=1249  fmt #,##0
    F:H  entered values: F=93, G=0, H=2
    I  =sum(F14:H14)/D14   <- as written in I14  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.05413105413
    J,L:O  entered values: J=-0.04, L=0.1906, M=0.2238, N=0.1948, O=0.225  fmt 0%
    K  =sum(I14*(1+J14))   <- as written in K14  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.05196581197
[15] B="Mayuge"
    C  entered values: C=45084  fmt mm/yyyy
    D:E  entered values: D=1720, E=1189  fmt #,##0
    F:H  entered values: F=164, G=0, H=1
    I  =sum(F15:H15)/D15   <- as written in I15  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.09593023256
    J,L:O  entered values: J=-0.04, L=0.196, M=0.2267, N=0.1915, O=0.2116  fmt 0%
    K  =sum(I15*(1+J15))   <- as written in K15  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.09209302326
[16] B="Namayingo"
    C  entered values: C=45085  fmt mm/yyyy
    D  entered values: D=1132  fmt #,##0
    E:H  entered values: E=458, F=107, G=1, H=16
    I  =sum(F16:H16)/D16   <- as written in I16  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.109540636
    J,L:O  entered values: J=-0.04, L=0.2083, M=0.2398, N=0.2164, O=0.2398  fmt 0%
    K  =sum(I16*(1+J16))   <- as written in K16  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.1051590106
[17] A="Malawi" [note] | B="Chiradzulu"
    C  entered values: C=45078  fmt mm/yyyy
    D:E  entered values: D=1619, E=1421  fmt #,##0
    F:H  entered values: F=55, G=0, H=108
    I  =sum(F17:H17)/D17   <- as written in I17  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.1006794317
    J,L:O  entered values: J=-0.06, L=0.1011, M=0.1406, N=0.0974, O=0.1282  fmt 0%
    K  =sum(I17*(1+J17))   <- as written in K17  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.09463866584
[18] B="Machinga"
    C  entered values: C=45078  fmt mm/yyyy
    D:E  entered values: D=1945, E=1786  fmt #,##0
    F:H  entered values: F=93, G=2, H=76
    I  =sum(F18:H18)/D18   <- as written in I18  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.08791773779
    J,L:O  entered values: J=-0.06, L=0.1401, M=0.1808, N=0.1236, O=0.1588  fmt 0%
    K  =sum(I18*(1+J18))   <- as written in K18  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.08264267352
[19] B="Mwanza"
    C  entered values: C=45078  fmt mm/yyyy
    D,G  entered values: D=1541, G=2  fmt #,##0
    E:F,H  entered values: E=680, F=61, H=175
    I  =sum(F19:H19)/D19   <- as written in I19  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.1544451655
    J,L:O  entered values: J=-0.06, L=0.0773, M=0.105, N=0.0796, O=0.0969  fmt 0%
    K  =sum(I19*(1+J19))   <- as written in K19  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.1451784555
[20] B="Neno"
    C  entered values: C=45078  fmt mm/yyyy
    D  entered values: D=1562  fmt #,##0
    E:H  entered values: E=646, F=53, G=8, H=357
    I  =sum(F20:H20)/D20   <- as written in I20  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.2676056338
    J,L:O  entered values: J=-0.06, L=0.0638, M=0.0915, N=0.0662, O=0.0854  fmt 0%
    K  =sum(I20*(1+J20))   <- as written in K20  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.2515492958
[22] A="Weighted average baseline water treatment rates by country" | K="Weighted average diarrhea rates"
    L:O  =AVERAGE.WEIGHTED(L3:L20, $E$3:$E$20)   <- Google-only formula recovered from the export wrapper, as in L22; the stored result is all the export keeps  fmt 0%
        values: L=0.1573927485, M=0.1996360314, N=0.1598895421, O=0.1942249239
[23] A="Uganda"
    B  =AVERAGE.WEIGHTED(K3:K5, E3:E5, K9:K16, E9:E16)   <- Google-only formula recovered from the export wrapper, as in B23; the stored result is all the export keeps  fmt 0.0%
        values: B=0.07553644917
[24] A="Malawi"
    B  =AVERAGE.WEIGHTED(K6:K8, E6:E8, K17:K20, E17:E20)   <- Google-only formula recovered from the export wrapper, as in B24; the stored result is all the export keeps  fmt 0.0%
        values: B=0.07051808796
[26] A="Weighted average baseline water treatment rates by country, without self report bias adjustment"
[27] A="Uganda"
    B  =AVERAGE.WEIGHTED(I3:I5, E3:E5, I9:I16, E9:E16)   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  fmt 0.0%
        values: B=0.07868380121
[28] A="Malawi"
    B  =AVERAGE.WEIGHTED(I6:I8, E6:E8, I17:I20, E17:E20)   <- Google-only formula recovered from the export wrapper, as in B28; the stored result is all the export keeps  fmt 0.0%
        values: B=0.07501924251
```
