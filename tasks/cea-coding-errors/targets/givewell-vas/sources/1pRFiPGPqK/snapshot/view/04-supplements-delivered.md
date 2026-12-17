# Supplements delivered

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Year" | C="Supplementation round" | D="Geographic locations of Helen Keller-supported areas (see note for Burkina Faso)" | E="Size of targeted populations in Helen Keller-supported areas" | F="Administrative coverage" | G="Estimated number of children receiving VAS in Helen Keller-supported areas, according to administrative data" | H="Coverage estimate based on coverage surveys" [note] | I="Estimated coverage (using national median coverage rates for campaigns without coverage surveys)" [note] | J="Estimated number of children receiving VAS in Helen Keller-supported areas, using coverage estimate" | L="Sources"
[2] A="Burkina Faso" | D="Centre-Est" | H="No coverage survey" | L="Helen Keller, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=287006  fmt #,##0
    F  entered values: F=0.9941  fmt 0%
    G  =E2*F2   <- as written in G2  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=285312.6646
    I  =IF(H2="No coverage survey",MEDIAN(H$2:H$66),H2)   <- as written in I2  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E2*I2   <- as written in J2  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=235631.926
[3] D="Centre-Ouest" | H="No coverage survey"
    E  entered values: E=292491  fmt #,##0
    F  entered values: F=1.0101  fmt 0%
    G  =E3*F3   <- as written in G3  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=295445.1591
    I  =IF(H3="No coverage survey",MEDIAN(H$2:H$66),H3)   <- as written in I3  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E3*I3   <- as written in J3  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=240135.111
[4] D="Centre-Sud" | H="No coverage survey"
    E  entered values: E=128861  fmt #,##0
    F  entered values: F=1.0348  fmt 0%
    G  =E4*F4   <- as written in G4  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=133345.3628
    I  =IF(H4="No coverage survey",MEDIAN(H$2:H$66),H4)   <- as written in I4  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E4*I4   <- as written in J4  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=105794.881
[5] D="Haut-Bassins" | H="No coverage survey"
    E  entered values: E=344195  fmt #,##0
    F  entered values: F=1.0687  fmt 0%
    G  =E5*F5   <- as written in G5  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=367841.1965
    I  =IF(H5="No coverage survey",MEDIAN(H$2:H$66),H5)   <- as written in I5  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E5*I5   <- as written in J5  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=282584.095
[6] D="Sud-Ouest" | H="No coverage survey"
    E  entered values: E=150013  fmt #,##0
    F  entered values: F=1.0356  fmt 0%
    G  =E6*F6   <- as written in G6  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=155353.4628
    I  =IF(H6="No coverage survey",MEDIAN(H$2:H$66),H6)   <- as written in I6  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E6*I6   <- as written in J6  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=123160.673
[7] D="Boucle du Mouhoun" [note] | H="No coverage survey"
    E  entered values: E=336184  fmt #,##0
    F  entered values: F=1.0117  fmt 0%
    G  =E7*F7   <- as written in G7  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=340117.3528
    I  =IF(H7="No coverage survey",MEDIAN(H$2:H$66),H7)   <- as written in I7  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E7*I7   <- as written in J7  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=276007.064
[8] D="Cascades" | H="No coverage survey"
    E  entered values: E=147173  fmt #,##0
    F  entered values: F=1.0293  fmt 0%
    G  =E8*F8   <- as written in G8  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=151485.1689
    I  =IF(H8="No coverage survey",MEDIAN(H$2:H$66),H8)   <- as written in I8  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E8*I8   <- as written in J8  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=120829.033
[9] D="Centre" | H="No coverage survey"
    E  entered values: E=440461  fmt #,##0
    F  entered values: F=1.0239  fmt 0%
    G  =E9*F9   <- as written in G9  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=450988.0179
    I  =IF(H9="No coverage survey",MEDIAN(H$2:H$66),H9)   <- as written in I9  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E9*I9   <- as written in J9  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=361618.481
[10] D="Centre-Nord" | H="No coverage survey"
    E  entered values: E=361307  fmt #,##0
    F  entered values: F=1.0212  fmt 0%
    G  =E10*F10   <- as written in G10  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=368966.7084
    I  =IF(H10="No coverage survey",MEDIAN(H$2:H$66),H10)   <- as written in I10  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E10*I10   <- as written in J10  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=296633.047
[11] D="Est" | H="No coverage survey"
    E  entered values: E=402722  fmt #,##0
    F  entered values: F=1.0477  fmt 0%
    G  =E11*F11   <- as written in G11  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=421931.8394
    I  =IF(H11="No coverage survey",MEDIAN(H$2:H$66),H11)   <- as written in I11  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E11*I11   <- as written in J11  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=330634.762
[12] D="Nord" | H="No coverage survey"
    E  entered values: E=318981  fmt #,##0
    F  entered values: F=1.024  fmt 0%
    G  =E12*F12   <- as written in G12  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=326636.544
    I  =IF(H12="No coverage survey",MEDIAN(H$2:H$66),H12)   <- as written in I12  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E12*I12   <- as written in J12  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=261883.401
[13] D="Plateau-Central" | H="No coverage survey"
    E  entered values: E=174678  fmt #,##0
    F  entered values: F=1.0236  fmt 0%
    G  =E13*F13   <- as written in G13  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=178800.4008
    I  =IF(H13="No coverage survey",MEDIAN(H$2:H$66),H13)   <- as written in I13  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E13*I13   <- as written in J13  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=143410.638
[14] D="Sahel" | H="No coverage survey"
    E  entered values: E=197050  fmt #,##0
    F  entered values: F=0.7744  fmt 0%
    G  =E14*F14   <- as written in G14  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=152595.52
    I  =IF(H14="No coverage survey",MEDIAN(H$2:H$66),H14)   <- as written in I14  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E14*I14   <- as written in J14  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=161778.05
[15] D="Centre-Est" | F="No data available" [note] | G="-" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=287006  fmt #,##0
    I  =IF(H15="No coverage survey",MEDIAN(H$2:H$66),H15)   <- as written in I15  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E15*I15   <- as written in J15  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=235631.926
[16] D="Centre-Ouest" | G="-" | H="No coverage survey"
    E  entered values: E=292491  fmt #,##0
    I  =IF(H16="No coverage survey",MEDIAN(H$2:H$66),H16)   <- as written in I16  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E16*I16   <- as written in J16  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=240135.111
    F  EMPTY (no value, no formula)
[17] D="Haut-Bassins" | G="-" | H="No coverage survey"
    E  entered values: E=344195  fmt #,##0
    I  =IF(H17="No coverage survey",MEDIAN(H$2:H$66),H17)   <- as written in I17  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E17*I17   <- as written in J17  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=282584.095
    F  EMPTY (no value, no formula)
[18] D="Sud-Ouest" | G="-" | H="No coverage survey"
    E  entered values: E=150013  fmt #,##0
    I  =IF(H18="No coverage survey",MEDIAN(H$2:H$66),H18)   <- as written in I18  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E18*I18   <- as written in J18  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=123160.673
    F  EMPTY (no value, no formula)
[19] D="Boucle du Mouhoun" [note] | G="-" | H="No coverage survey"
    E  entered values: E=336184  fmt #,##0
    I  =IF(H19="No coverage survey",MEDIAN(H$2:H$66),H19)   <- as written in I19  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E19*I19   <- as written in J19  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=276007.064
    F  EMPTY (no value, no formula)
[20] D="Cascades" | G="-" | H="No coverage survey"
    E  entered values: E=147173  fmt #,##0
    I  =IF(H20="No coverage survey",MEDIAN(H$2:H$66),H20)   <- as written in I20  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E20*I20   <- as written in J20  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=120829.033
    F  EMPTY (no value, no formula)
[21] D="Centre" | G="-" | H="No coverage survey"
    E  entered values: E=440461  fmt #,##0
    I  =IF(H21="No coverage survey",MEDIAN(H$2:H$66),H21)   <- as written in I21  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E21*I21   <- as written in J21  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=361618.481
    F  EMPTY (no value, no formula)
[22] D="Centre-Nord" | G="-" | H="No coverage survey"
    E  entered values: E=361307  fmt #,##0
    I  =IF(H22="No coverage survey",MEDIAN(H$2:H$66),H22)   <- as written in I22  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E22*I22   <- as written in J22  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=296633.047
    F  EMPTY (no value, no formula)
[23] D="Centre-Sud" | G="-" | H="No coverage survey"
    E  entered values: E=128861  fmt #,##0
    I  =IF(H23="No coverage survey",MEDIAN(H$2:H$66),H23)   <- as written in I23  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E23*I23   <- as written in J23  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=105794.881
    F  EMPTY (no value, no formula)
[24] D="Est" | G="-" | H="No coverage survey"
    E  entered values: E=402722  fmt #,##0
    I  =IF(H24="No coverage survey",MEDIAN(H$2:H$66),H24)   <- as written in I24  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E24*I24   <- as written in J24  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=330634.762
    F  EMPTY (no value, no formula)
[25] D="Nord" | G="-" | H="No coverage survey"
    E  entered values: E=318981  fmt #,##0
    I  =IF(H25="No coverage survey",MEDIAN(H$2:H$66),H25)   <- as written in I25  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E25*I25   <- as written in J25  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=261883.401
    F  EMPTY (no value, no formula)
[26] D="Plateau-Central" | G="-" | H="No coverage survey"
    E  entered values: E=174678  fmt #,##0
    I  =IF(H26="No coverage survey",MEDIAN(H$2:H$66),H26)   <- as written in I26  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E26*I26   <- as written in J26  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=143410.638
    F  EMPTY (no value, no formula)
[27] D="Sahel" | G="-" | H="No coverage survey"
    E  entered values: E=197050  fmt #,##0
    I  =IF(H27="No coverage survey",MEDIAN(H$2:H$66),H27)   <- as written in I27  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.821
    J  =E27*I27   <- as written in J27  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=161778.05
    F  EMPTY (no value, no formula)
[28] D="Centre-Est" | M="Helen Keller Intl, Post-event coverage survey (PECS) Burkina Faso, S1 2023, p. 12"
    B:C  entered values: B=2023, C=1
    E  entered values: E=291849  fmt #,##0
    F  entered values: F=0.947  fmt 0.0%
    G  =E28*F28   <- as written in G28  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=276381.003
    H  entered values: H=0.821  fmt 0%
    I  =IF(H28="No coverage survey",MEDIAN(H$2:H$66),H28)   <- as written in I28  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E28*I28   <- as written in J28  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=239608.029
[29] D="Centre-Ouest"
    E  entered values: E=297360  fmt #,##0
    F  entered values: F=0.9  fmt 0.0%
    G  =E29*F29   <- as written in G29  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=267624
    H  entered values: H=0.821  fmt 0%
    I  =IF(H29="No coverage survey",MEDIAN(H$2:H$66),H29)   <- as written in I29  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E29*I29   <- as written in J29  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=244132.56
[30] D="Hauts-Bassins"
    E  entered values: E=350742  fmt #,##0
    F  entered values: F=1.049  fmt 0.0%
    G  =E30*F30   <- as written in G30  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=367928.358
    H  entered values: H=0.821  fmt 0%
    I  =IF(H30="No coverage survey",MEDIAN(H$2:H$66),H30)   <- as written in I30  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E30*I30   <- as written in J30  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=287959.182
[31] D="Sud-Ouest"
    E  entered values: E=152537  fmt #,##0
    F  entered values: F=1.044  fmt 0.0%
    G  =E31*F31   <- as written in G31  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=159248.628
    H  entered values: H=0.821  fmt 0%
    I  =IF(H31="No coverage survey",MEDIAN(H$2:H$66),H31)   <- as written in I31  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E31*I31   <- as written in J31  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=125232.877
[32] D="Boucle du Mouhoun" [note] | H="No coverage survey"
    E  entered values: E=341041  fmt #,##0
    F  entered values: F=0.813  fmt 0.0%
    G  =E32*F32   <- as written in G32  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=277266.333
    I  =IF(H32="No coverage survey",MEDIAN(H$2:H$66),H32)   <- as written in I32  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E32*I32   <- as written in J32  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=279994.661
[33] D="Cascades" | H="No coverage survey"
    E  entered values: E=150050  fmt #,##0
    F  entered values: F=0.911  fmt 0.0%
    G  =E33*F33   <- as written in G33  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=136695.55
    I  =IF(H33="No coverage survey",MEDIAN(H$2:H$66),H33)   <- as written in I33  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E33*I33   <- as written in J33  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=123191.05
[34] D="Centre" | H="No coverage survey"
    E  entered values: E=451054  fmt #,##0
    F  entered values: F=1.124  fmt 0.0%
    G  =E34*F34   <- as written in G34  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=506984.696
    I  =IF(H34="No coverage survey",MEDIAN(H$2:H$66),H34)   <- as written in I34  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E34*I34   <- as written in J34  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=370315.334
[35] D="Centre-Nord" | H="No coverage survey"
    E  entered values: E=368810  fmt #,##0
    F  entered values: F=0.83  fmt 0.0%
    G  =E35*F35   <- as written in G35  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=306112.3
    I  =IF(H35="No coverage survey",MEDIAN(H$2:H$66),H35)   <- as written in I35  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E35*I35   <- as written in J35  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=302793.01
[36] D="Centre-Sud" | H="No coverage survey"
    E  entered values: E=130468  fmt #,##0
    F  entered values: F=0.894  fmt 0.0%
    G  =E36*F36   <- as written in G36  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=116638.392
    I  =IF(H36="No coverage survey",MEDIAN(H$2:H$66),H36)   <- as written in I36  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E36*I36   <- as written in J36  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=107114.228
[37] D="Est" | H="No coverage survey"
    E  entered values: E=411490  fmt #,##0
    F  entered values: F=0.689  fmt 0.0%
    G  =E37*F37   <- as written in G37  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=283516.61
    I  =IF(H37="No coverage survey",MEDIAN(H$2:H$66),H37)   <- as written in I37  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E37*I37   <- as written in J37  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=337833.29
[38] D="Nord" | H="No coverage survey"
    E  entered values: E=324784  fmt #,##0
    F  entered values: F=0.877  fmt 0.0%
    G  =E38*F38   <- as written in G38  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=284835.568
    I  =IF(H38="No coverage survey",MEDIAN(H$2:H$66),H38)   <- as written in I38  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E38*I38   <- as written in J38  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=266647.664
[39] D="Plateau-Central" | H="No coverage survey"
    E  entered values: E=177672  fmt #,##0
    F  entered values: F=1.046  fmt 0.0%
    G  =E39*F39   <- as written in G39  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=185844.912
    I  =IF(H39="No coverage survey",MEDIAN(H$2:H$66),H39)   <- as written in I39  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E39*I39   <- as written in J39  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=145868.712
[40] D="Sahel" | H="No coverage survey"
    E  entered values: E=198934  fmt #,##0
    F  entered values: F=0.338  fmt 0.0%
    G  =E40*F40   <- as written in G40  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=67239.692
    I  =IF(H40="No coverage survey",MEDIAN(H$2:H$66),H40)   <- as written in I40  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E40*I40   <- as written in J40  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=163324.814
[41] D="Centre Est" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=291849  fmt #,##0
    F  entered values: F=0.98  fmt 0.0%
    G  =E41*F41   <- as written in G41  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=286012.02
    I  =IF(H41="No coverage survey",MEDIAN(H$2:H$66),H41)   <- as written in I41  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E41*I41   <- as written in J41  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=239608.029
[42] D="Centre-Ouest" | H="No coverage survey"
    E  entered values: E=297360  fmt #,##0
    F  entered values: F=0.99  fmt 0.0%
    G  =E42*F42   <- as written in G42  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=294386.4
    I  =IF(H42="No coverage survey",MEDIAN(H$2:H$66),H42)   <- as written in I42  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E42*I42   <- as written in J42  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=244132.56
[43] D="Hauts-Bassins" | H="No coverage survey"
    E  entered values: E=350742  fmt #,##0
    F  entered values: F=1.07  fmt 0.0%
    G  =E43*F43   <- as written in G43  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=375293.94
    I  =IF(H43="No coverage survey",MEDIAN(H$2:H$66),H43)   <- as written in I43  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E43*I43   <- as written in J43  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=287959.182
[44] D="Sud-Ouest" | H="No coverage survey"
    E  entered values: E=152537  fmt #,##0
    F  entered values: F=1.06  fmt 0.0%
    G  =E44*F44   <- as written in G44  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=161689.22
    I  =IF(H44="No coverage survey",MEDIAN(H$2:H$66),H44)   <- as written in I44  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E44*I44   <- as written in J44  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=125232.877
[45] D="Boucle du Mouhoun" [note] | H="No coverage survey" | L="Helen Keller Intl, Program database annual report, October 2024"
    E  entered values: E=341041  fmt #,##0
    F  entered values: F=0.95  fmt 0.0%
    G  =E45*F45   <- as written in G45  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=323988.95
    I  =IF(H45="No coverage survey",MEDIAN(H$2:H$66),H45)   <- as written in I45  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E45*I45   <- as written in J45  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=279994.661
[46] D="Cascades" | H="No coverage survey"
    E  entered values: E=150050  fmt #,##0
    F  entered values: F=0.91  fmt 0.0%
    G  =E46*F46   <- as written in G46  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=136545.5
    I  =IF(H46="No coverage survey",MEDIAN(H$2:H$66),H46)   <- as written in I46  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E46*I46   <- as written in J46  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=123191.05
[47] D="Centre" | H="No coverage survey"
    E  entered values: E=451054  fmt #,##0
    F  entered values: F=1.14  fmt 0.0%
    G  =E47*F47   <- as written in G47  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=514201.56
    I  =IF(H47="No coverage survey",MEDIAN(H$2:H$66),H47)   <- as written in I47  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E47*I47   <- as written in J47  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=370315.334
[48] D="Centre-Nord" | H="No coverage survey"
    E  entered values: E=368810  fmt #,##0
    F  entered values: F=0.88  fmt 0.0%
    G  =E48*F48   <- as written in G48  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=324552.8
    I  =IF(H48="No coverage survey",MEDIAN(H$2:H$66),H48)   <- as written in I48  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E48*I48   <- as written in J48  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=302793.01
[49] D="Centre-Sud" | H="No coverage survey"
    E  entered values: E=130468  fmt #,##0
    F  entered values: F=1.03  fmt 0.0%
    G  =E49*F49   <- as written in G49  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=134382.04
    I  =IF(H49="No coverage survey",MEDIAN(H$2:H$66),H49)   <- as written in I49  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E49*I49   <- as written in J49  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=107114.228
[50] D="Est" | H="No coverage survey"
    E  entered values: E=411490  fmt #,##0
    F  entered values: F=0.99  fmt 0.0%
    G  =E50*F50   <- as written in G50  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=407375.1
    I  =IF(H50="No coverage survey",MEDIAN(H$2:H$66),H50)   <- as written in I50  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E50*I50   <- as written in J50  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=337833.29
[51] D="Nord" | H="No coverage survey"
    E  entered values: E=324784  fmt #,##0
    F  entered values: F=0.95  fmt 0.0%
    G  =E51*F51   <- as written in G51  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=308544.8
    I  =IF(H51="No coverage survey",MEDIAN(H$2:H$66),H51)   <- as written in I51  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E51*I51   <- as written in J51  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=266647.664
[52] D="Plateau-Central" | H="No coverage survey"
    E  entered values: E=177672  fmt #,##0
    F  entered values: F=1.08  fmt 0.0%
    G  =E52*F52   <- as written in G52  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=191885.76
    I  =IF(H52="No coverage survey",MEDIAN(H$2:H$66),H52)   <- as written in I52  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E52*I52   <- as written in J52  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=145868.712
[53] D="Sahel" | H="No coverage survey"
    E  entered values: E=198934  fmt #,##0
    F  entered values: F=0.89  fmt 0.0%
    G  =E53*F53   <- as written in G53  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=177051.26
    I  =IF(H53="No coverage survey",MEDIAN(H$2:H$66),H53)   <- as written in I53  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E53*I53   <- as written in J53  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=163324.814
[54] D="Centre-Est" | H="No coverage survey"
    B:C  entered values: B=2024, C=1
    E  entered values: E=296060  fmt #,##0
    F  entered values: F=1  fmt 0.0%
    G  =E54*F54   <- as written in G54  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=296060
    I  =IF(H54="No coverage survey",MEDIAN(H$2:H$66),H54)   <- as written in I54  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E54*I54   <- as written in J54  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=243065.26
[55] D="Centre-Ouest" | H="No coverage survey"
    E  entered values: E=301584  fmt #,##0
    F  entered values: F=1.03  fmt 0.0%
    G  =E55*F55   <- as written in G55  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=310631.52
    I  =IF(H55="No coverage survey",MEDIAN(H$2:H$66),H55)   <- as written in I55  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E55*I55   <- as written in J55  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=247600.464
[56] D="Centre-Sud" | H="No coverage survey"
    E  entered values: E=131785  fmt #,##0
    F  entered values: F=1.04  fmt 0.0%
    G  =E56*F56   <- as written in G56  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=137056.4
    I  =IF(H56="No coverage survey",MEDIAN(H$2:H$66),H56)   <- as written in I56  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E56*I56   <- as written in J56  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=108195.485
[57] D="Hauts-Bassins" | H="No coverage survey"
    E  entered values: E=356505  fmt #,##0
    F  entered values: F=1.16  fmt 0.0%
    G  =E57*F57   <- as written in G57  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=413545.8
    I  =IF(H57="No coverage survey",MEDIAN(H$2:H$66),H57)   <- as written in I57  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E57*I57   <- as written in J57  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=292690.605
[58] D="Sud-Ouest" | H="No coverage survey"
    E  entered values: E=154719  fmt #,##0
    F  entered values: F=1.05  fmt 0.0%
    G  =E58*F58   <- as written in G58  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=162454.95
    I  =IF(H58="No coverage survey",MEDIAN(H$2:H$66),H58)   <- as written in I58  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E58*I58   <- as written in J58  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=127024.299
[59] D="Boucle du Mouhoun" [note] | H="No coverage survey"
    E  entered values: E=345182  fmt #,##0
    F  entered values: F=0.59  fmt 0.0%
    G  =E59*F59   <- as written in G59  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=203657.38
    I  =IF(H59="No coverage survey",MEDIAN(H$2:H$66),H59)   <- as written in I59  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E59*I59   <- as written in J59  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=283394.422
[60] D="Cascades" | H="No coverage survey"
    E  entered values: E=152605  fmt #,##0
    F  entered values: F=1.07  fmt 0.0%
    G  =E60*F60   <- as written in G60  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=163287.35
    I  =IF(H60="No coverage survey",MEDIAN(H$2:H$66),H60)   <- as written in I60  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E60*I60   <- as written in J60  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=125288.705
[61] D="Centre" | H="No coverage survey"
    E  entered values: E=460665  fmt #,##0
    F  entered values: F=1.05  fmt 0.0%
    G  =E61*F61   <- as written in G61  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=483698.25
    I  =IF(H61="No coverage survey",MEDIAN(H$2:H$66),H61)   <- as written in I61  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E61*I61   <- as written in J61  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=378205.965
[62] D="Centre-Nord" | H="No coverage survey"
    E  entered values: E=375546  fmt #,##0
    F  entered values: F=0.99  fmt 0.0%
    G  =E62*F62   <- as written in G62  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=371790.54
    I  =IF(H62="No coverage survey",MEDIAN(H$2:H$66),H62)   <- as written in I62  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E62*I62   <- as written in J62  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=308323.266
[63] D="Est" | H="No coverage survey"
    E  entered values: E=419403  fmt #,##0
    F  entered values: F=0.61  fmt 0.0%
    G  =E63*F63   <- as written in G63  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=255835.83
    I  =IF(H63="No coverage survey",MEDIAN(H$2:H$66),H63)   <- as written in I63  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E63*I63   <- as written in J63  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=344329.863
[64] D="Nord" | H="No coverage survey"
    E  entered values: E=329899  fmt #,##0
    F  entered values: F=0.99  fmt 0.0%
    G  =E64*F64   <- as written in G64  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=326600.01
    I  =IF(H64="No coverage survey",MEDIAN(H$2:H$66),H64)   <- as written in I64  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E64*I64   <- as written in J64  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=270847.079
[65] D="Plateau Central" | H="No coverage survey"
    E  entered values: E=180290  fmt #,##0
    F  entered values: F=1.06  fmt 0.0%
    G  =E65*F65   <- as written in G65  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=191107.4
    I  =IF(H65="No coverage survey",MEDIAN(H$2:H$66),H65)   <- as written in I65  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E65*I65   <- as written in J65  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=148018.09
[66] D="Sahel" | H="No coverage survey"
    E  entered values: E=200413  fmt #,##0
    F  entered values: F=0.89  fmt 0.0%
    G  =E66*F66   <- as written in G66  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=178367.57
    I  =IF(H66="No coverage survey",MEDIAN(H$2:H$66),H66)   <- as written in I66  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E66*I66   <- as written in J66  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=164539.073
[68] A="Guinea" | D="Faranah" | L="Helen Keller Intl, GiveWell Annual Report: Coverage Data, October 2023" | M="Guinea National Directorate of Family Health and Nutrition, National Assessment of the Nutritional Situation using the SMART Methodology, Final Report 2022 (translation)"
    B:C  entered values: B=2022, C=1
    E  entered values: E=225729  fmt #,##0
    F,H  entered values: F=0.98, H=0.49  fmt 0%
    G  =F68*E68   <- as written in G68  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=221214.42
    I  =IF(H68="No coverage survey",MEDIAN(H$68:H$95),H68)   <- as written in I68  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.49
    J  =E68*I68   <- as written in J68  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=110607.21
[69] D="Kankan"
    E  entered values: E=470441  fmt #,##0
    F,H  entered values: F=1.01, H=0.446  fmt 0%
    G  =F69*E69   <- as written in G69  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=475145.41
    I  =IF(H69="No coverage survey",MEDIAN(H$68:H$95),H69)   <- as written in I69  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.446
    J  =E69*I69   <- as written in J69  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=209816.686
[70] D="Kindia"
    E  entered values: E=374085  fmt #,##0
    F,H  entered values: F=1.01, H=0.787  fmt 0%
    G  =F70*E70   <- as written in G70  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=377825.85
    I  =IF(H70="No coverage survey",MEDIAN(H$68:H$95),H70)   <- as written in I70  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.787
    J  =E70*I70   <- as written in J70  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=294404.895
[71] D="Labé"
    E  entered values: E=238043  fmt #,##0
    F,H  entered values: F=0.99, H=0.715  fmt 0%
    G  =F71*E71   <- as written in G71  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=235662.57
    I  =IF(H71="No coverage survey",MEDIAN(H$68:H$95),H71)   <- as written in I71  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E71*I71   <- as written in J71  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=170200.745
[72] D="N'Zérekoré"
    E  entered values: E=378370  fmt #,##0
    F,H  entered values: F=1, H=0.759  fmt 0%
    G  =F72*E72   <- as written in G72  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=378370
    I  =IF(H72="No coverage survey",MEDIAN(H$68:H$95),H72)   <- as written in I72  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.759
    J  =E72*I72   <- as written in J72  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=287182.83
[73] D="Faranah" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=225729  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =F73*E73   <- as written in G73  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=221214.42
    I  =IF(H73="No coverage survey",MEDIAN(H$68:H$95),H73)   <- as written in I73  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E73*I73   <- as written in J73  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=186226.425
[74] D="Kankan" | H="No coverage survey"
    E  entered values: E=476606  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =F74*E74   <- as written in G74  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=452775.7
    I  =IF(H74="No coverage survey",MEDIAN(H$68:H$95),H74)   <- as written in I74  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E74*I74   <- as written in J74  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=393199.95
[75] D="Kindia" | H="No coverage survey"
    E  entered values: E=386344  fmt #,##0
    F  entered values: F=0.9  fmt 0%
    G  =F75*E75   <- as written in G75  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=347709.6
    I  =IF(H75="No coverage survey",MEDIAN(H$68:H$95),H75)   <- as written in I75  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E75*I75   <- as written in J75  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=318733.8
[76] D="Labé" | H="No coverage survey"
    E  entered values: E=241606  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =F76*E76   <- as written in G76  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=231941.76
    I  =IF(H76="No coverage survey",MEDIAN(H$68:H$95),H76)   <- as written in I76  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E76*I76   <- as written in J76  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=199324.95
[77] D="N'Zérekoré" | H="No coverage survey"
    E  entered values: E=378370  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =F77*E77   <- as written in G77  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=370802.6
    I  =IF(H77="No coverage survey",MEDIAN(H$68:H$95),H77)   <- as written in I77  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E77*I77   <- as written in J77  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=312155.25
[78] D="Faranah" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=231970  fmt #,##0
    F  entered values: F=1.12  fmt 0%
    G  =F78*E78   <- as written in G78  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=259806.4
    I  =IF(H78="No coverage survey",MEDIAN(H$68:H$95),H78)   <- as written in I78  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E78*I78   <- as written in J78  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=191375.25
[79] D="Kankan" | H="No coverage survey"
    E  entered values: E=486140  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =F79*E79   <- as written in G79  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=471555.8
    I  =IF(H79="No coverage survey",MEDIAN(H$68:H$95),H79)   <- as written in I79  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E79*I79   <- as written in J79  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=401065.5
[80] D="Kindia" | H="No coverage survey"
    E  entered values: E=349986  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =F80*E80   <- as written in G80  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=346486.14
    I  =IF(H80="No coverage survey",MEDIAN(H$68:H$95),H80)   <- as written in I80  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E80*I80   <- as written in J80  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=288738.45
[81] D="Labé" | H="No coverage survey"
    E  entered values: E=245201  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =F81*E81   <- as written in G81  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=240296.98
    I  =IF(H81="No coverage survey",MEDIAN(H$68:H$95),H81)   <- as written in I81  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E81*I81   <- as written in J81  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=202290.825
[82] D="N'Zérekoré" | H="No coverage survey"
    E  entered values: E=391556  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =F82*E82   <- as written in G82  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=387640.44
    I  =IF(H82="No coverage survey",MEDIAN(H$68:H$95),H82)   <- as written in I82  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E82*I82   <- as written in J82  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=323033.7
[83] D="Conakry" | H="No coverage survey" | L="Helen Keller Intl, Program database annual report, October 2024"
    C  entered values: C=2
    E  entered values: E=409016  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =F83*E83   <- as written in G83  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=417196.32
    I  =IF(H83="No coverage survey",MEDIAN(H$68:H$95),H83)   <- as written in I83  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E83*I83   <- as written in J83  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=337438.2
[84] D="Boké" | H="No coverage survey"
    E  entered values: E=263303  fmt #,##0
    F  entered values: F=0.83  fmt 0%
    G  =F84*E84   <- as written in G84  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=218541.49
    I  =IF(H84="No coverage survey",MEDIAN(H$68:H$95),H84)   <- as written in I84  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E84*I84   <- as written in J84  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=217224.975
[85] D="Faranah" | M="Helen Keller Intl, PECS Guinea, 2023 S2, p. 74"
    E  entered values: E=231869  fmt #,##0
    F,H  entered values: F=0.98, H=0.8  fmt 0%
    G  =F85*E85   <- as written in G85  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=227231.62
    I  =IF(H85="No coverage survey",MEDIAN(H$68:H$95),H85)   <- as written in I85  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.8
    J  =E85*I85   <- as written in J85  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=185495.2
[86] D="Kankan"
    E  entered values: E=495030  fmt #,##0
    F,H  entered values: F=0.96, H=0.707  fmt 0%
    G  =F86*E86   <- as written in G86  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=475228.8
    I  =IF(H86="No coverage survey",MEDIAN(H$68:H$95),H86)   <- as written in I86  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.707
    J  =E86*I86   <- as written in J86  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=349986.21
[87] D="Kindia" | H="No coverage survey"
    E  entered values: E=381216  fmt #,##0
    F  entered values: F=1.18  fmt 0%
    G  =F87*E87   <- as written in G87  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=449834.88
    I  =IF(H87="No coverage survey",MEDIAN(H$68:H$95),H87)   <- as written in I87  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E87*I87   <- as written in J87  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=314503.2
[88] D="Labé" | M="Helen Keller Intl, PECS Guinea, 2023 S2, p. 74"
    E  entered values: E=244518  fmt #,##0
    F,H  entered values: F=1, H=0.876  fmt 0%
    G  =F88*E88   <- as written in G88  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=244518
    I  =IF(H88="No coverage survey",MEDIAN(H$68:H$95),H88)   <- as written in I88  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.876
    J  =E88*I88   <- as written in J88  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=214197.768
[89] D="Nzérékoré" | H="No coverage survey"
    E  entered values: E=388663  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =F89*E89   <- as written in G89  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=373116.48
    I  =IF(H89="No coverage survey",MEDIAN(H$68:H$95),H89)   <- as written in I89  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.825
    J  =E89*I89   <- as written in J89  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=320646.975
[90] D="Conakry" | M="Helen Keller Intl, PECS Guinea, 2024 S1, p. 46"
    B:C  entered values: B=2024, C=1
    E  entered values: E=420047  fmt #,##0
    F,H  entered values: F=1.05, H=0.85  fmt 0%
    G  =F90*E90   <- as written in G90  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=441049.35
    I  =IF(H90="No coverage survey",MEDIAN(H$68:H$95),H90)   <- as written in I90  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.85
    J  =E90*I90   <- as written in J90  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=357039.95
[91] D="Faranah"
    E  entered values: E=239121  fmt #,##0
    F,H  entered values: F=1.02, H=0.85  fmt 0%
    G  =F91*E91   <- as written in G91  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=243903.42
    I  =IF(H91="No coverage survey",MEDIAN(H$68:H$95),H91)   <- as written in I91  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.85
    J  =E91*I91   <- as written in J91  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=203252.85
[92] D="Kankan"
    E  entered values: E=496272  fmt #,##0
    F,H  entered values: F=1.1, H=0.85  fmt 0%
    G  =F92*E92   <- as written in G92  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=545899.2
    I  =IF(H92="No coverage survey",MEDIAN(H$68:H$95),H92)   <- as written in I92  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.85
    J  =E92*I92   <- as written in J92  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=421831.2
[93] D="Kindia"
    E  entered values: E=394454  fmt #,##0
    F,H  entered values: F=1.1, H=0.85  fmt 0%
    G  =F93*E93   <- as written in G93  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=433899.4
    I  =IF(H93="No coverage survey",MEDIAN(H$68:H$95),H93)   <- as written in I93  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.85
    J  =E93*I93   <- as written in J93  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=335285.9
[94] D="Labé"
    E  entered values: E=251161  fmt #,##0
    F,H  entered values: F=1, H=0.85  fmt 0%
    G  =F94*E94   <- as written in G94  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=251161
    I  =IF(H94="No coverage survey",MEDIAN(H$68:H$95),H94)   <- as written in I94  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.85
    J  =E94*I94   <- as written in J94  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=213486.85
[95] D="Nzérékoré"
    E  entered values: E=436397  fmt #,##0
    F,H  entered values: F=1, H=0.85  fmt 0%
    G  =F95*E95   <- as written in G95  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=436397
    I  =IF(H95="No coverage survey",MEDIAN(H$68:H$95),H95)   <- as written in I95  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.85
    J  =E95*I95   <- as written in J95  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=370937.45
[97] A="Mali" | D="Kayes" | H="No coverage survey" | L="Helen Keller Intl, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=817712  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E97*F97   <- as written in G97  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=801357.76
    I  =IF(H97="No coverage survey",MEDIAN(H$97:H$111),H97)   <- as written in I97  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E97*I97   <- as written in J97  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=673794.688
[98] D="Koulikoro" | H="No coverage survey"
    E  entered values: E=1035973  fmt #,##0
    F  entered values: F=0.92  fmt 0%
    G  =E98*F98   <- as written in G98  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=953095.16
    I  =IF(H98="No coverage survey",MEDIAN(H$97:H$111),H98)   <- as written in I98  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E98*I98   <- as written in J98  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=853641.752
[99] D="Segou" | H="No coverage survey"
    E  entered values: E=981775  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E99*F99   <- as written in G99  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=873779.75
    I  =IF(H99="No coverage survey",MEDIAN(H$97:H$111),H99)   <- as written in I99  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E99*I99   <- as written in J99  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=808982.6
[100] D="Kayes" | M="Helen Keller Intl, post-event coverage survey report, Mali round 2 2022 (translation)"
    C  entered values: C=2
    E  entered values: E=817712  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E100*F100   <- as written in G100  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=768649.28
    H  entered values: H=0.824  fmt 0.00%
    I  =IF(H100="No coverage survey",MEDIAN(H$97:H$111),H100)   <- as written in I100  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E100*I100   <- as written in J100  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=673794.688
[101] D="Koulikoro"
    E  entered values: E=1035973  fmt #,##0
    F  entered values: F=0.81  fmt 0%
    G  =E101*F101   <- as written in G101  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=839138.13
    H  entered values: H=0.487  fmt 0.00%
    I  =IF(H101="No coverage survey",MEDIAN(H$97:H$111),H101)   <- as written in I101  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.487
    J  =E101*I101   <- as written in J101  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=504518.851
[102] D="Segou"
    E  entered values: E=981775  fmt #,##0
    F  entered values: F=0.82  fmt 0%
    G  =E102*F102   <- as written in G102  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=805055.5
    H  entered values: H=0.849  fmt 0.00%
    I  =IF(H102="No coverage survey",MEDIAN(H$97:H$111),H102)   <- as written in I102  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.849
    J  =E102*I102   <- as written in J102  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=833526.975
[103] D="Kayes" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=611797  fmt #,##0
    F  entered values: F=1.56  fmt 0%
    G  =E103*F103   <- as written in G103  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=954403.32
    I  =IF(H103="No coverage survey",MEDIAN(H$97:H$111),H103)   <- as written in I103  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E103*I103   <- as written in J103  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=504120.728
[104] D="Koulikoro" | H="No coverage survey"
    E  entered values: E=665217  fmt #,##0
    F  entered values: F=1.08  fmt 0%
    G  =E104*F104   <- as written in G104  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=718434.36
    I  =IF(H104="No coverage survey",MEDIAN(H$97:H$111),H104)   <- as written in I104  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E104*I104   <- as written in J104  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=548138.808
[105] D="Segou" | H="No coverage survey"
    E  entered values: E=717612  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E105*F105   <- as written in G105  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=710435.88
    I  =IF(H105="No coverage survey",MEDIAN(H$97:H$111),H105)   <- as written in I105  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E105*I105   <- as written in J105  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=591312.288
[106] D="Kayes" | L="Helen Keller Intl, Program database annual report, October 2024" | M="Helen Keller Intl, PECS Mali, 2023 S2, p. 42"
    C  entered values: C=2
    E  entered values: E=627024  fmt #,##0
    F  entered values: F=0.82  fmt 0%
    G  =E106*F106   <- as written in G106  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=514159.68
    H  entered values: H=0.931  fmt 0.00%
    I  =IF(H106="No coverage survey",MEDIAN(H$97:H$111),H106)   <- as written in I106  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.931
    J  =E106*I106   <- as written in J106  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=583759.344
[107] D="Segou"
    E  entered values: E=718892  fmt #,##0
    F  entered values: F=1.03  fmt 0%
    G  =E107*F107   <- as written in G107  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=740458.76
    H  entered values: H=0.931  fmt 0.00%
    I  =IF(H107="No coverage survey",MEDIAN(H$97:H$111),H107)   <- as written in I107  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.931
    J  =E107*I107   <- as written in J107  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=669288.452
[108] D="Koulikoro"
    E  entered values: E=665217  fmt #,##0
    F  entered values: F=1.12  fmt 0%
    G  =E108*F108   <- as written in G108  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=745043.04
    H  entered values: H=0.931  fmt 0.00%
    I  =IF(H108="No coverage survey",MEDIAN(H$97:H$111),H108)   <- as written in I108  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.931
    J  =E108*I108   <- as written in J108  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=619317.027
[109] D="Kayes" | M="Helen Keller Intl, PECS Mali, 2024 S1, p. 46"
    B:C  entered values: B=2024, C=1
    E  entered values: E=628482  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =E109*F109   <- as written in G109  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=641051.64
    H  entered values: H=0.821  fmt 0.00%
    I  =IF(H109="No coverage survey",MEDIAN(H$97:H$111),H109)   <- as written in I109  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E109*I109   <- as written in J109  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=515983.722
[110] D="Segou"
    E  entered values: E=737159  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E110*F110   <- as written in G110  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=729787.41
    H  entered values: H=0.821  fmt 0.00%
    I  =IF(H110="No coverage survey",MEDIAN(H$97:H$111),H110)   <- as written in I110  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E110*I110   <- as written in J110  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=605207.539
[111] D="Koulikoro"
    E  entered values: E=763600  fmt #,##0
    F  entered values: F=1.05  fmt 0%
    G  =E111*F111   <- as written in G111  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=801780
    H  entered values: H=0.821  fmt 0.00%
    I  =IF(H111="No coverage survey",MEDIAN(H$97:H$111),H111)   <- as written in I111  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.821
    J  =E111*I111   <- as written in J111  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=626915.6
[113] A="Cote D'Ivoire" | D="63 health districts" [note] | H="No coverage survey" | L="Helen Keller, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=5728033  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =F113*E113   <- as written in G113  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=5670752.67
    I  =IF(H113="No coverage survey",MEDIAN(H$113:H$120),H113)   <- as written in I113  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E113*I113   <- as written in J113  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=4439225.575
[114] C="Routine (R1)" [note] | D="14 health districts" [note] | H="No coverage survey"
    E  entered values: E=484743  fmt #,##0
    F  entered values: F=0.59  fmt 0%
    G  =F114*E114   <- as written in G114  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=285998.37
    I  =IF(H114="No coverage survey",MEDIAN(H$113:H$120),H114)   <- as written in I114  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E114*I114   <- as written in J114  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=375675.825
[115] D="40 health districts" [note] | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=2287614  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =F115*E115   <- as written in G115  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=2287614
    I  =IF(H115="No coverage survey",MEDIAN(H$113:H$120),H115)   <- as written in I115  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E115*I115   <- as written in J115  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1772900.85
[116] C="Routine (R2)" [note] | D="54 health districts" [note] | H="No coverage survey"
    E  entered values: E=1708884  fmt #,##0
    F  entered values: F=0.5  fmt 0%
    G  =F114*E116   <- as written in G116  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1008241.56
    I  =IF(H116="No coverage survey",MEDIAN(H$113:H$120),H116)   <- as written in I116  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E116*I116   <- as written in J116  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1324385.1
[117] D="40 health districts" [note] | M="Helen Keller, post-event coverage survey report, Cote d'Ivoire round 1 2023 (translation)"
    B:C  entered values: B=2023, C=1
    E  entered values: E=2353955  fmt #,##0
    F,H  entered values: F=0.999, H=0.775  fmt 0%
    G  =F117*E117   <- as written in G117  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=2351601.045
    I  =IF(H117="No coverage survey",MEDIAN(H$113:H$120),H117)   <- as written in I117  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E117*I117   <- as written in J117  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1824315.125
[118] C="Routine" | D="60 health districts" [note] | H="No coverage survey"
    E  entered values: E=2051754  fmt #,##0
    F  entered values: F=0.77  fmt 0%
    G  =F118*E118   <- as written in G118  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1579850.58
    I  =IF(H118="No coverage survey",MEDIAN(H$113:H$120),H118)   <- as written in I118  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E118*I118   <- as written in J118  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1590109.35
[119] D="102 health districts" | H="No coverage survey" | L="Helen Keller Intl, Program database annual report, October 2024"
    C  entered values: C=2
    E:F  ='Calcs for Supplements Delivered'!H2   <- as written in E119  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=4508401, F=0.9346978186
    G  =F119*E119   <- as written in G119  (pattern 2 of 4 in this row)  fmt #,##0
        values: G=4213992.58
    I  =IF(H119="No coverage survey",MEDIAN(H$113:H$120),H119)   <- as written in I119  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0.775
    J  =E119*I119   <- as written in J119  (pattern 4 of 4 in this row)  fmt #,##0
        values: J=3494010.775
[120] D="104 health districts" | H="No coverage survey"
    B:C  entered values: B=2024, C=1
    E:F  ='Calcs for Supplements Delivered'!H3   <- as written in E120  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=4890907, F=0.8525444381
    G  =F120*E120   <- as written in G120  (pattern 2 of 4 in this row)  fmt #,##0
        values: G=4169715.56
    I  =IF(H120="No coverage survey",MEDIAN(H$113:H$120),H120)   <- as written in I120  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0.775
    J  =E120*I120   <- as written in J120  (pattern 4 of 4 in this row)  fmt #,##0
        values: J=3790452.925
[122] A="Niger" | D="Agadez" | H="No coverage survey" | L="Helen Keller Intl, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=184712  fmt #,##0
    F  entered values: F=0.986  fmt 0%
    G  =E122*F122   <- as written in G122  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=182126.032
    I  =IF(H122="No coverage survey",MEDIAN(H$122:H$159),H122)   <- as written in I122  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E122*I122   <- as written in J122  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=158852.32
[123] D="Dosso" | H="No coverage survey"
    E  entered values: E=814131  fmt #,##0
    F  entered values: F=0.952  fmt 0%
    G  =E123*F123   <- as written in G123  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=775052.712
    I  =IF(H123="No coverage survey",MEDIAN(H$122:H$159),H123)   <- as written in I123  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E123*I123   <- as written in J123  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=700152.66
[124] D="Maradi" | H="No coverage survey"
    E  entered values: E=1345034  fmt #,##0
    F  entered values: F=1.053  fmt 0%
    G  =E124*F124   <- as written in G124  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1416320.802
    I  =IF(H124="No coverage survey",MEDIAN(H$122:H$159),H124)   <- as written in I124  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E124*I124   <- as written in J124  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1156729.24
[125] D="Niamey" | H="No coverage survey"
    E  entered values: E=388645  fmt #,##0
    F  entered values: F=1.093  fmt 0%
    G  =E125*F125   <- as written in G125  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=424788.985
    I  =IF(H125="No coverage survey",MEDIAN(H$122:H$159),H125)   <- as written in I125  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E125*I125   <- as written in J125  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=334234.7
[126] D="Tillabéry" | H="No coverage survey"
    E  entered values: E=1077782  fmt #,##0
    F  entered values: F=0.914  fmt 0%
    G  =E126*F126   <- as written in G126  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=985092.748
    I  =IF(H126="No coverage survey",MEDIAN(H$122:H$159),H126)   <- as written in I126  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E126*I126   <- as written in J126  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=926892.52
[127] D="Zinder" | H="No coverage survey"
    E  entered values: E=1401285  fmt #,##0
    F  entered values: F=1.05  fmt 0%
    G  =E127*F127   <- as written in G127  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1471349.25
    I  =IF(H127="No coverage survey",MEDIAN(H$122:H$159),H127)   <- as written in I127  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E127*I127   <- as written in J127  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1205105.1
[128] D="Agadez" | M="Helen Keller Intl, post-event coverage survey report, Niger round 2 2022 (translation)"
    C  entered values: C=2
    E  entered values: E=184712  fmt #,##0
    F,H  entered values: F=0.79, H=0.913  fmt 0%
    G  =E128*F128   <- as written in G128  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=145922.48
    I  =IF(H128="No coverage survey",MEDIAN(H$122:H$159),H128)   <- as written in I128  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E128*I128   <- as written in J128  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=168642.056
[129] D="Diffa" | H="No coverage survey"
    E  entered values: E=225110  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E129*F129   <- as written in G129  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=200347.9
    I  =IF(H129="No coverage survey",MEDIAN(H$122:H$159),H129)   <- as written in I129  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E129*I129   <- as written in J129  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=193594.6
[130] D="Dosso"
    E  entered values: E=814131  fmt #,##0
    F,H  entered values: F=0.79, H=0.913  fmt 0%
    G  =E130*F130   <- as written in G130  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=643163.49
    I  =IF(H130="No coverage survey",MEDIAN(H$122:H$159),H130)   <- as written in I130  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E130*I130   <- as written in J130  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=743301.603
[131] D="Maradi"
    E  entered values: E=1345034  fmt #,##0
    F,H  entered values: F=0.91, H=0.913  fmt 0%
    G  =E131*F131   <- as written in G131  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1223980.94
    I  =IF(H131="No coverage survey",MEDIAN(H$122:H$159),H131)   <- as written in I131  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E131*I131   <- as written in J131  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1228016.042
[132] D="Niamey"
    E  entered values: E=388645  fmt #,##0
    F,H  entered values: F=0.81, H=0.913  fmt 0%
    G  =E132*F132   <- as written in G132  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=314802.45
    I  =IF(H132="No coverage survey",MEDIAN(H$122:H$159),H132)   <- as written in I132  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E132*I132   <- as written in J132  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=354832.885
[133] D="Tahoua"
    E  entered values: E=1318854  fmt #,##0
    F,H  entered values: F=0.84, H=0.913  fmt 0%
    G  =E133*F133   <- as written in G133  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1107837.36
    I  =IF(H133="No coverage survey",MEDIAN(H$122:H$159),H133)   <- as written in I133  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E133*I133   <- as written in J133  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1204113.702
[134] D="Tillabéry"
    E  entered values: E=1077782  fmt #,##0
    F,H  entered values: F=0.79, H=0.913  fmt 0%
    G  =E134*F134   <- as written in G134  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=851447.78
    I  =IF(H134="No coverage survey",MEDIAN(H$122:H$159),H134)   <- as written in I134  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E134*I134   <- as written in J134  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=984014.966
[135] D="Zinder"
    E  entered values: E=1401285  fmt #,##0
    F,H  entered values: F=0.97, H=0.913  fmt 0%
    G  =E135*F135   <- as written in G135  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1359246.45
    I  =IF(H135="No coverage survey",MEDIAN(H$122:H$159),H135)   <- as written in I135  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E135*I135   <- as written in J135  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1279373.205
[136] D="Agadez" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=173405  fmt #,##0
    F  entered values: F=1.1051  fmt 0%
    G  =E136*F136   <- as written in G136  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=191629.8655
    I  =IF(H136="No coverage survey",MEDIAN(H$122:H$159),H136)   <- as written in I136  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E136*I136   <- as written in J136  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=149128.3
[137] D="Diffa" | H="No coverage survey"
    E  entered values: E=211517  fmt #,##0
    F  entered values: F=1.1863  fmt 0%
    G  =E137*F137   <- as written in G137  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=250922.6171
    I  =IF(H137="No coverage survey",MEDIAN(H$122:H$159),H137)   <- as written in I137  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E137*I137   <- as written in J137  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=181904.62
[138] D="Dosso" | H="No coverage survey"
    E  entered values: E=766338  fmt #,##0
    F  entered values: F=1.0062  fmt 0%
    G  =E138*F138   <- as written in G138  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=771089.2956
    I  =IF(H138="No coverage survey",MEDIAN(H$122:H$159),H138)   <- as written in I138  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E138*I138   <- as written in J138  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=659050.68
[139] D="Maradi" | H="No coverage survey"
    E  entered values: E=1267920  fmt #,##0
    F  entered values: F=1.1239  fmt 0%
    G  =E139*F139   <- as written in G139  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1425015.288
    I  =IF(H139="No coverage survey",MEDIAN(H$122:H$159),H139)   <- as written in I139  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E139*I139   <- as written in J139  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1090411.2
[140] D="Niamey" | H="No coverage survey"
    E  entered values: E=363667  fmt #,##0
    F  entered values: F=1.1903  fmt 0%
    G  =E140*F140   <- as written in G140  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=432872.8301
    I  =IF(H140="No coverage survey",MEDIAN(H$122:H$159),H140)   <- as written in I140  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E140*I140   <- as written in J140  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=312753.62
[141] D="Tahoua" | H="No coverage survey"
    E  entered values: E=1242224  fmt #,##0
    F  entered values: F=1.0284  fmt 0%
    G  =E141*F141   <- as written in G141  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1277503.162
    I  =IF(H141="No coverage survey",MEDIAN(H$122:H$159),H141)   <- as written in I141  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E141*I141   <- as written in J141  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1068312.64
[142] D="Tillabéry" | H="No coverage survey"
    E  entered values: E=1015632  fmt #,##0
    F  entered values: F=1.0067  fmt 0%
    G  =E142*F142   <- as written in G142  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1022436.734
    I  =IF(H142="No coverage survey",MEDIAN(H$122:H$159),H142)   <- as written in I142  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E142*I142   <- as written in J142  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=873443.52
[143] D="Zinder" | H="No coverage survey"
    E  entered values: E=1320938  fmt #,##0
    F  entered values: F=1.0979  fmt 0%
    G  =E143*F143   <- as written in G143  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1450257.83
    I  =IF(H143="No coverage survey",MEDIAN(H$122:H$159),H143)   <- as written in I143  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E143*I143   <- as written in J143  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1136006.68
[144] D="Agadez" | L="Helen Keller Intl, Program database annual report, October 2024" | M="Helen Keller Intl, PECS Niger, S2 2023, Table 16, p. 37"
    C  entered values: C=2
    E  entered values: E=173405  fmt #,##0
    F,H  entered values: F=0.9409, H=0.86  fmt 0%
    G  =E144*F144   <- as written in G144  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=163156.7645
    I  =IF(H144="No coverage survey",MEDIAN(H$122:H$159),H144)   <- as written in I144  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E144*I144   <- as written in J144  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=149128.3
[145] D="Diffa"
    E  entered values: E=211517  fmt #,##0
    F,H  entered values: F=0.9, H=0.86  fmt 0%
    G  =E145*F145   <- as written in G145  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=190365.3
    I  =IF(H145="No coverage survey",MEDIAN(H$122:H$159),H145)   <- as written in I145  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E145*I145   <- as written in J145  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=181904.62
[146] D="Dosso"
    E  entered values: E=766338  fmt #,##0
    F,H  entered values: F=0.9837, H=0.86  fmt 0%
    G  =E146*F146   <- as written in G146  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=753846.6906
    I  =IF(H146="No coverage survey",MEDIAN(H$122:H$159),H146)   <- as written in I146  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E146*I146   <- as written in J146  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=659050.68
[147] D="Maradi"
    E  entered values: E=1267920  fmt #,##0
    F,H  entered values: F=1.014, H=0.86  fmt 0%
    G  =E147*F147   <- as written in G147  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1285670.88
    I  =IF(H147="No coverage survey",MEDIAN(H$122:H$159),H147)   <- as written in I147  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E147*I147   <- as written in J147  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1090411.2
[148] D="Tahoua"
    E  entered values: E=1242224  fmt #,##0
    F,H  entered values: F=0.9716, H=0.86  fmt 0%
    G  =E148*F148   <- as written in G148  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1206944.838
    I  =IF(H148="No coverage survey",MEDIAN(H$122:H$159),H148)   <- as written in I148  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E148*I148   <- as written in J148  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1068312.64
[149] D="Tillabéry"
    E  entered values: E=1015632  fmt #,##0
    F,H  entered values: F=0.9531, H=0.86  fmt 0%
    G  =E149*F149   <- as written in G149  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=967998.8592
    I  =IF(H149="No coverage survey",MEDIAN(H$122:H$159),H149)   <- as written in I149  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E149*I149   <- as written in J149  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=873443.52
[150] D="Zinder"
    E  entered values: E=1320938  fmt #,##0
    F,H  entered values: F=0.9983, H=0.86  fmt 0%
    G  =E150*F150   <- as written in G150  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1318692.405
    I  =IF(H150="No coverage survey",MEDIAN(H$122:H$159),H150)   <- as written in I150  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E150*I150   <- as written in J150  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1136006.68
[151] D="Niamey"
    E  entered values: E=363667  fmt #,##0
    F,H  entered values: F=0.9707, H=0.77  fmt 0%
    G  =E151*F151   <- as written in G151  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=353011.5569
    I  =IF(H151="No coverage survey",MEDIAN(H$122:H$159),H151)   <- as written in I151  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.77
    J  =E151*I151   <- as written in J151  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=280023.59
[152] D="Agadez" | H="No coverage survey"
    B:C  entered values: B=2024, C=1
    E  entered values: E=188465  fmt #,##0
    F  entered values: F=1.12  fmt 0%
    G  =E152*F152   <- as written in G152  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=211080.8
    I  =IF(H152="No coverage survey",MEDIAN(H$122:H$159),H152)   <- as written in I152  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E152*I152   <- as written in J152  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=162079.9
[153] D="Diffa" | H="No coverage survey"
    E  entered values: E=230813  fmt #,##0
    F  entered values: F=1.09  fmt 0%
    G  =E153*F153   <- as written in G153  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=251586.17
    I  =IF(H153="No coverage survey",MEDIAN(H$122:H$159),H153)   <- as written in I153  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E153*I153   <- as written in J153  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=198499.18
[154] D="Dosso" | H="No coverage survey"
    E  entered values: E=840882  fmt #,##0
    F  entered values: F=0.92  fmt 0%
    G  =E154*F154   <- as written in G154  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=773611.44
    I  =IF(H154="No coverage survey",MEDIAN(H$122:H$159),H154)   <- as written in I154  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E154*I154   <- as written in J154  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=723158.52
[155] D="Maradi" | H="No coverage survey"
    E  entered values: E=1391253  fmt #,##0
    F  entered values: F=1.01  fmt 0%
    G  =E155*F155   <- as written in G155  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1405165.53
    I  =IF(H155="No coverage survey",MEDIAN(H$122:H$159),H155)   <- as written in I155  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E155*I155   <- as written in J155  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1196477.58
[156] D="Tahoua" | H="No coverage survey"
    E  entered values: E=1317221  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E156*F156   <- as written in G156  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1304048.79
    I  =IF(H156="No coverage survey",MEDIAN(H$122:H$159),H156)   <- as written in I156  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E156*I156   <- as written in J156  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1132810.06
[157] D="Tillabéry" | H="No coverage survey"
    E  entered values: E=1113534  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E157*F157   <- as written in G157  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1068992.64
    I  =IF(H157="No coverage survey",MEDIAN(H$122:H$159),H157)   <- as written in I157  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E157*I157   <- as written in J157  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=957639.24
[158] D="Zinder" | H="No coverage survey"
    E  entered values: E=1449429  fmt #,##0
    F  entered values: F=1.05  fmt 0%
    G  =E158*F158   <- as written in G158  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1521900.45
    I  =IF(H158="No coverage survey",MEDIAN(H$122:H$159),H158)   <- as written in I158  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E158*I158   <- as written in J158  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1246508.94
[159] D="Niamey" | H="No coverage survey"
    E  entered values: E=393364  fmt #,##0
    F  entered values: F=1.07  fmt 0%
    G  =E159*F159   <- as written in G159  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=420899.48
    I  =IF(H159="No coverage survey",MEDIAN(H$122:H$159),H159)   <- as written in I159  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.86
    J  =E159*I159   <- as written in J159  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=338293.04
[161] A="Nigeria" | D="Adamawa" | L="Helen Keller Intl, Post-event coverage survey report, Mali round 2 2022 (translation)" | M="Helen Keller Intl, post-event coverage survey report, Nigeria round 1 2022"
    B:C  entered values: B=2022, C=1
    E  entered values: E=900985  fmt #,##0
    F,H  entered values: F=0.96, H=0.96  fmt 0%
    G  =E161*F161   <- as written in G161  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=864945.6
    I  =IF(H161="No coverage survey",MEDIAN(H$161:H$191),H161)   <- as written in I161  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.96
    J  =E161*I161   <- as written in J161  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=864945.6
[162] D="Akwa Ibom" | H="No coverage survey"
    E  entered values: E=1217358  fmt #,##0
    F  entered values: F=0.87  fmt 0%
    G  =E162*F162   <- as written in G162  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1059101.46
    I  =IF(H162="No coverage survey",MEDIAN(H$161:H$191),H162)   <- as written in I162  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E162*I162   <- as written in J162  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1151620.668
[163] D="Benue"
    E  entered values: E=1218716  fmt #,##0
    F,H  entered values: F=0.93, H=0.931  fmt 0%
    G  =E163*F163   <- as written in G163  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1133405.88
    I  =IF(H163="No coverage survey",MEDIAN(H$161:H$191),H163)   <- as written in I163  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.931
    J  =E163*I163   <- as written in J163  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1134624.596
[164] D="Ekiti" | H="No coverage survey"
    E  entered values: E=699275  fmt #,##0
    F  entered values: F=0.9  fmt 0%
    G  =E164*F164   <- as written in G164  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=629347.5
    I  =IF(H164="No coverage survey",MEDIAN(H$161:H$191),H164)   <- as written in I164  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E164*I164   <- as written in J164  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=661514.15
[165] D="Nasarawa"
    E  entered values: E=1136577  fmt #,##0
    F,H  entered values: F=0.9, H=0.901  fmt 0%
    G  =E165*F165   <- as written in G165  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1022919.3
    I  =IF(H165="No coverage survey",MEDIAN(H$161:H$191),H165)   <- as written in I165  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.901
    J  =E165*I165   <- as written in J165  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1024055.877
[166] D="Taraba" | H="No coverage survey"
    E  entered values: E=648553  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E166*F166   <- as written in G166  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=648553
    I  =IF(H166="No coverage survey",MEDIAN(H$161:H$191),H166)   <- as written in I166  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E166*I166   <- as written in J166  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=613531.138
[167] D="Adamawa" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=900985  fmt #,##0
    F  entered values: F=0.958  fmt 0%
    G  =E167*F167   <- as written in G167  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=863143.63
    I  =IF(H167="No coverage survey",MEDIAN(H$161:H$191),H167)   <- as written in I167  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E167*I167   <- as written in J167  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=852331.81
[168] D="Akwa Ibom" | H="No coverage survey"
    E  entered values: E=1217358  fmt #,##0
    F  entered values: F=0.911  fmt 0%
    G  =E168*F168   <- as written in G168  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1109013.138
    I  =IF(H168="No coverage survey",MEDIAN(H$161:H$191),H168)   <- as written in I168  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E168*I168   <- as written in J168  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1151620.668
[169] D="Benue" | H="No coverage survey"
    E  entered values: E=1218716  fmt #,##0
    F  entered values: F=0.949  fmt 0%
    G  =E169*F169   <- as written in G169  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1156561.484
    I  =IF(H169="No coverage survey",MEDIAN(H$161:H$191),H169)   <- as written in I169  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E169*I169   <- as written in J169  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1152905.336
[170] D="Ebonyi" | H="No coverage survey"
    E  entered values: E=608586  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E170*F170   <- as written in G170  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=541641.54
    I  =IF(H170="No coverage survey",MEDIAN(H$161:H$191),H170)   <- as written in I170  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E170*I170   <- as written in J170  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=575722.356
[171] D="Ekiti" | H="No coverage survey"
    E  entered values: E=699275  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E171*F171   <- as written in G171  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=678296.75
    I  =IF(H171="No coverage survey",MEDIAN(H$161:H$191),H171)   <- as written in I171  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E171*I171   <- as written in J171  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=661514.15
[172] D="Nasarawa" | H="No coverage survey"
    E  entered values: E=1136577  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E172*F172   <- as written in G172  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1068382.38
    I  =IF(H172="No coverage survey",MEDIAN(H$161:H$191),H172)   <- as written in I172  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E172*I172   <- as written in J172  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1075201.842
[173] D="Taraba" | M="Helen Keller Intl, post-event coverage survey report, Nigeria round 2 2022"
    E  entered values: E=648553  fmt #,##0
    F,H  entered values: F=0.93, H=0.946  fmt 0%
    G  =E173*F173   <- as written in G173  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=603154.29
    I  =IF(H173="No coverage survey",MEDIAN(H$161:H$191),H173)   <- as written in I173  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E173*I173   <- as written in J173  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=613531.138
[174] D="Adamawa" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=924370  fmt #,##0
    F  entered values: F=0.91  fmt 0%
    G  =E174*F174   <- as written in G174  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=841176.7
    I  =IF(H174="No coverage survey",MEDIAN(H$161:H$191),H174)   <- as written in I174  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E174*I174   <- as written in J174  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=874454.02
[175] D="Benue" | H="No coverage survey"
    E  entered values: E=1255278  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E175*F175   <- as written in G175  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1179961.32
    I  =IF(H175="No coverage survey",MEDIAN(H$161:H$191),H175)   <- as written in I175  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E175*I175   <- as written in J175  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1187492.988
[176] D="Ebonyi" | H="No coverage survey"
    E  entered values: E=625627  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E176*F176   <- as written in G176  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=600601.92
    I  =IF(H176="No coverage survey",MEDIAN(H$161:H$191),H176)   <- as written in I176  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E176*I176   <- as written in J176  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=591843.142
[177] D="FCT" | H="No coverage survey"
    E  entered values: E=1112840  fmt #,##0
    F  entered values: F=0.81  fmt 0%
    G  =E177*F177   <- as written in G177  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=901400.4
    I  =IF(H177="No coverage survey",MEDIAN(H$161:H$191),H177)   <- as written in I177  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E177*I177   <- as written in J177  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1052746.64
[178] D="Nasarawa" | H="No coverage survey"
    E  entered values: E=1205795  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E178*F178   <- as written in G178  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1073157.55
    I  =IF(H178="No coverage survey",MEDIAN(H$161:H$191),H178)   <- as written in I178  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E178*I178   <- as written in J178  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1140682.07
[179] D="Taraba" | H="No coverage survey"
    E  entered values: E=667361  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =E179*F179   <- as written in G179  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=633992.95
    I  =IF(H179="No coverage survey",MEDIAN(H$161:H$191),H179)   <- as written in I179  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E179*I179   <- as written in J179  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=631323.506
[180] D="Adamawa" | H="No coverage survey" | L="Helen Keller Intl, Program database annual report, October 2024"
    C  entered values: C=2
    E  entered values: E=927114  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E180*F180   <- as written in G180  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=890029.44
    I  =IF(H180="No coverage survey",MEDIAN(H$161:H$191),H180)   <- as written in I180  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E180*I180   <- as written in J180  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=877049.844
[181] D="Benue" | H="No coverage survey"
    E  entered values: E=1255278  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E181*F181   <- as written in G181  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1205066.88
    I  =IF(H181="No coverage survey",MEDIAN(H$161:H$191),H181)   <- as written in I181  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E181*I181   <- as written in J181  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1187492.988
[182] D="Ebonyi" | M="Helen Keller Intl, PECS Ebonyi, S2 2023, p. 12"
    E  entered values: E=625627  fmt #,##0
    F,H  entered values: F=0.97, H=0.961  fmt 0%
    G  =E182*F182   <- as written in G182  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=606858.19
    I  =IF(H182="No coverage survey",MEDIAN(H$161:H$191),H182)   <- as written in I182  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.961
    J  =E182*I182   <- as written in J182  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=601227.547
[183] D="FCT" | H="No coverage survey"
    E  entered values: E=1212595  fmt #,##0
    F  entered values: F=0.83  fmt 0%
    G  =E183*F183   <- as written in G183  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1006453.85
    I  =IF(H183="No coverage survey",MEDIAN(H$161:H$191),H183)   <- as written in I183  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E183*I183   <- as written in J183  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1147114.87
[184] D="Nasarawa" | H="No coverage survey"
    E  entered values: E=1205795  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E184*F184   <- as written in G184  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1181679.1
    I  =IF(H184="No coverage survey",MEDIAN(H$161:H$191),H184)   <- as written in I184  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E184*I184   <- as written in J184  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1140682.07
[185] D="Taraba" | H="No coverage survey"
    E  entered values: E=667361  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E185*F185   <- as written in G185  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=654013.78
    I  =IF(H185="No coverage survey",MEDIAN(H$161:H$191),H185)   <- as written in I185  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E185*I185   <- as written in J185  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=631323.506
[186] D="Adamawa" | H="No coverage survey"
    B:C  entered values: B=2024, C=1
    E  entered values: E=957149  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E186*F186   <- as written in G186  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=899720.06
    I  =IF(H186="No coverage survey",MEDIAN(H$161:H$191),H186)   <- as written in I186  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E186*I186   <- as written in J186  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=905462.954
[187] D="Benue" | H="No coverage survey"
    E  entered values: E=1292937  fmt #,##0
    F  entered values: F=0.92  fmt 0%
    G  =E187*F187   <- as written in G187  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1189502.04
    I  =IF(H187="No coverage survey",MEDIAN(H$161:H$191),H187)   <- as written in I187  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E187*I187   <- as written in J187  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1223118.402
[188] D="Ebonyi" | H="No coverage survey"
    E  entered values: E=632310  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E188*F188   <- as written in G188  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=594371.4
    I  =IF(H188="No coverage survey",MEDIAN(H$161:H$191),H188)   <- as written in I188  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E188*I188   <- as written in J188  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=598165.26
[189] D="FCT" | H="No coverage survey"
    E  entered values: E=1253643  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =E189*F189   <- as written in G189  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1190960.85
    I  =IF(H189="No coverage survey",MEDIAN(H$161:H$191),H189)   <- as written in I189  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E189*I189   <- as written in J189  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1185946.278
[190] D="Nasarawa" | H="No coverage survey"
    E  entered values: E=1241969  fmt #,##0
    F  entered values: F=0.91  fmt 0%
    G  =E190*F190   <- as written in G190  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1130191.79
    I  =IF(H190="No coverage survey",MEDIAN(H$161:H$191),H190)   <- as written in I190  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E190*I190   <- as written in J190  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1174902.674
[191] D="Taraba" | H="No coverage survey"
    E  entered values: E=686871  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E191*F191   <- as written in G191  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=645658.74
    I  =IF(H191="No coverage survey",MEDIAN(H$161:H$191),H191)   <- as written in I191  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E191*I191   <- as written in J191  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=649779.966
[193] A="Cameroon" | D="Adamaoua" [note] | H="No coverage survey" | L="Helen Keller Intl, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=351632  fmt #,##0
    F  entered values: F=0.9785  fmt 0%
    G  =E193*F193   <- as written in G193  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=344071.912
    I  =IF(H193="No coverage survey",MEDIAN(H$193:H$236),H193)   <- as written in I193  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E193*I193   <- as written in J193  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=262669.104
[194] D="Est" [note] | H="No coverage survey"
    E  entered values: E=317742  fmt #,##0
    F  entered values: F=1.0844  fmt 0%
    G  =E194*F194   <- as written in G194  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=344559.4248
    I  =IF(H194="No coverage survey",MEDIAN(H$193:H$236),H194)   <- as written in I194  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E194*I194   <- as written in J194  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=237353.274
[195] D="Sud" [note] | H="No coverage survey"
    E  entered values: E=125265  fmt #,##0
    F  entered values: F=0.9335  fmt 0%
    G  =E195*F195   <- as written in G195  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=116934.8775
    I  =IF(H195="No coverage survey",MEDIAN(H$193:H$236),H195)   <- as written in I195  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E195*I195   <- as written in J195  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=93572.955
[196] D="Littoral" [note] | M="Helen Keller Intl, post-event coverage survey report, Cameroon round 1 2022 (translation)"
    E  entered values: E=548488  fmt #,##0
    F,H  entered values: F=0.9588, H=0.677  fmt 0%
    G  =E196*F196   <- as written in G196  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=525890.2944
    I  =IF(H196="No coverage survey",MEDIAN(H$193:H$236),H196)   <- as written in I196  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.677
    J  =E196*I196   <- as written in J196  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=371326.376
[197] D="Ouest" [note] | H="No coverage survey"
    E  entered values: E=438293  fmt #,##0
    F  entered values: F=0.9947  fmt 0%
    G  =E197*F197   <- as written in G197  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=435970.0471
    I  =IF(H197="No coverage survey",MEDIAN(H$193:H$236),H197)   <- as written in I197  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E197*I197   <- as written in J197  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=327404.871
[198] D="Centre" [note]
    E  entered values: E=991169  fmt #,##0
    F,H  entered values: F=0.9192, H=0.677  fmt 0%
    G  =E198*F198   <- as written in G198  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=911082.5448
    I  =IF(H198="No coverage survey",MEDIAN(H$193:H$236),H198)   <- as written in I198  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.677
    J  =E198*I198   <- as written in J198  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=671021.413
[199] D="Adamaoua" [note] | M="Helen Keller Intl, post-event coverage survey report, Cameroon round 2 2022 (translation)"
    C  entered values: C=2
    E  entered values: E=351632  fmt #,##0
    F,H  entered values: F=0.91, H=0.817  fmt 0%
    G  =E199*F199   <- as written in G199  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=319985.12
    I  =IF(H199="No coverage survey",MEDIAN(H$193:H$236),H199)   <- as written in I199  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.817
    J  =E199*I199   <- as written in J199  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=287283.344
[200] D="Est" [note] | H="No coverage survey"
    E  entered values: E=317742  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E200*F200   <- as written in G200  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=282790.38
    I  =IF(H200="No coverage survey",MEDIAN(H$193:H$236),H200)   <- as written in I200  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E200*I200   <- as written in J200  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=237353.274
[201] D="Sud" [note] | H="No coverage survey"
    E  entered values: E=125265  fmt #,##0
    F  entered values: F=1.08  fmt 0%
    G  =E201*F201   <- as written in G201  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=135286.2
    I  =IF(H201="No coverage survey",MEDIAN(H$193:H$236),H201)   <- as written in I201  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E201*I201   <- as written in J201  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=93572.955
[202] D="Littoral" [note] | H="No coverage survey"
    E  entered values: E=548488  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E202*F202   <- as written in G202  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=526548.48
    I  =IF(H202="No coverage survey",MEDIAN(H$193:H$236),H202)   <- as written in I202  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E202*I202   <- as written in J202  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=409720.536
[203] D="Ouest" [note]
    E  entered values: E=438293  fmt #,##0
    F,H  entered values: F=0.99, H=0.91  fmt 0%
    G  =E203*F203   <- as written in G203  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=433910.07
    I  =IF(H203="No coverage survey",MEDIAN(H$193:H$236),H203)   <- as written in I203  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.91
    J  =E203*I203   <- as written in J203  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=398846.63
[204] D="Centre" [note] | H="No coverage survey"
    E  entered values: E=991169  fmt #,##0
    F  entered values: F=0.84  fmt 0%
    G  =E204*F204   <- as written in G204  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=832581.96
    I  =IF(H204="No coverage survey",MEDIAN(H$193:H$236),H204)   <- as written in I204  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E204*I204   <- as written in J204  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=740403.243
[205] C="Routine" | D="Kaele and Guidiguis (Extreme-Nord)" [note] | M="Helen Keller Intl, post-event coverage survey report, Kaele and Guidiguis health districts 2022 (translation)"
    E  entered values: E=90389  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E205*F205   <- as written in G205  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=88581.22
    H  entered values: H=0.889  fmt 0.0%
    I  =IF(H205="No coverage survey",MEDIAN(H$193:H$236),H205)   <- as written in I205  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.889
    J  =E205*I205   <- as written in J205  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=80355.821
[206] D="Adamaoua" [note] | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=402760  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E206*F206   <- as written in G206  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=394704.8
    I  =IF(H206="No coverage survey",MEDIAN(H$193:H$236),H206)   <- as written in I206  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E206*I206   <- as written in J206  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=300861.72
[207] D="Est" [note] | M="Helen Keller Intl, post-event coverage survey report, Cameroon round 1 2023 (translation)"
    E  entered values: E=366491  fmt #,##0
    F  entered values: F=1.08  fmt 0%
    G  =E207*F207   <- as written in G207  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=395810.28
    H  entered values: H=0.947  fmt 0.0%
    I  =IF(H207="No coverage survey",MEDIAN(H$193:H$236),H207)   <- as written in I207  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.947
    J  =E207*I207   <- as written in J207  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=347066.977
[208] D="Extreme-Nord" [note] | H="No coverage survey"
    E  entered values: E=1491328  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E208*F208   <- as written in G208  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1491328
    I  =IF(H208="No coverage survey",MEDIAN(H$193:H$236),H208)   <- as written in I208  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E208*I208   <- as written in J208  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1114022.016
[209] D="Nord-Ouest" [note] | H="No coverage survey"
    E  entered values: E=264932  fmt #,##0
    F  entered values: F=0.57  fmt 0%
    G  =E209*F209   <- as written in G209  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=151011.24
    I  =IF(H209="No coverage survey",MEDIAN(H$193:H$236),H209)   <- as written in I209  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E209*I209   <- as written in J209  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=197904.204
[210] D="Centre" [note] | M="Helen Keller Intl, post-event coverage survey report, Cameroon round 1 2023 (translation)"
    E  entered values: E=958963  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E210*F210   <- as written in G210  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=901425.22
    H  entered values: H=0.601  fmt 0.0%
    I  =IF(H210="No coverage survey",MEDIAN(H$193:H$236),H210)   <- as written in I210  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.601
    J  =E210*I210   <- as written in J210  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=576336.763
[211] D="Littoral" [note]
    E  entered values: E=524189  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E211*F211   <- as written in G211  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=508463.33
    H  entered values: H=0.651  fmt 0.0%
    I  =IF(H211="No coverage survey",MEDIAN(H$193:H$236),H211)   <- as written in I211  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.651
    J  =E211*I211   <- as written in J211  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=341247.039
[212] D="Nord" [note] | H="No coverage survey"
    E  entered values: E=832636  fmt #,##0
    F  entered values: F=1.04  fmt 0%
    G  =E212*F212   <- as written in G212  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=865941.44
    I  =IF(H212="No coverage survey",MEDIAN(H$193:H$236),H212)   <- as written in I212  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E212*I212   <- as written in J212  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=621979.092
[213] D="Ouest" [note] | H="No coverage survey"
    E  entered values: E=462333  fmt #,##0
    F  entered values: F=1.08  fmt 0%
    G  =E213*F213   <- as written in G213  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=499319.64
    I  =IF(H213="No coverage survey",MEDIAN(H$193:H$236),H213)   <- as written in I213  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E213*I213   <- as written in J213  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=345362.751
[214] D="Sud" [note] | H="No coverage survey"
    E  entered values: E=133439  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E214*F214   <- as written in G214  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=129435.83
    I  =IF(H214="No coverage survey",MEDIAN(H$193:H$236),H214)   <- as written in I214  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E214*I214   <- as written in J214  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=99678.933
[215] D="Sud-Ouest" [note] | H="No coverage survey"
    E  entered values: E=259964  fmt #,##0
    F  entered values: F=0.66  fmt 0%
    G  =E215*F215   <- as written in G215  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=171576.24
    I  =IF(H215="No coverage survey",MEDIAN(H$193:H$236),H215)   <- as written in I215  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E215*I215   <- as written in J215  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=194193.108
[216] C="Routine" | D="Kaele and Guidiguis (Extreme-Nord)" [note] | H="No coverage survey"
    E  entered values: E=83292  fmt #,##0
    F  entered values: F=0.21  fmt 0%
    G  =E216*F216   <- as written in G216  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=17491.32
    I  =IF(H216="No coverage survey",MEDIAN(H$193:H$236),H216)   <- as written in I216  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E216*I216   <- as written in J216  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=62219.124
[217] D="Adamaoua" | H="No coverage survey" | L="Helen Keller Intl, Program database annual report, October 2024"
    C  entered values: C=2
    E  entered values: E=404048  fmt #,##0
    F  entered values: F=1.03  fmt 0%
    G  =E217*F217   <- as written in G217  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=416169.44
    I  =IF(H217="No coverage survey",MEDIAN(H$193:H$236),H217)   <- as written in I217  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E217*I217   <- as written in J217  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=301823.856
[218] D="Centre" | H="No coverage survey"
    E  entered values: E=1133138  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E218*F218   <- as written in G218  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1065149.72
    I  =IF(H218="No coverage survey",MEDIAN(H$193:H$236),H218)   <- as written in I218  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E218*I218   <- as written in J218  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=846454.086
[219] D="Est" | H="No coverage survey"
    E  entered values: E=386026  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =E219*F219   <- as written in G219  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=393746.52
    I  =IF(H219="No coverage survey",MEDIAN(H$193:H$236),H219)   <- as written in I219  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E219*I219   <- as written in J219  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=288361.422
[220] D="Extrême-Nord" | H="No coverage survey"
    E  entered values: E=1485254  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =E220*F220   <- as written in G220  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1410991.3
    I  =IF(H220="No coverage survey",MEDIAN(H$193:H$236),H220)   <- as written in I220  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E220*I220   <- as written in J220  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1109484.738
[221] D="Littoral" | H="No coverage survey"
    E  entered values: E=533404  fmt #,##0
    F  entered values: F=1.04  fmt 0%
    G  =E221*F221   <- as written in G221  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=554740.16
    I  =IF(H221="No coverage survey",MEDIAN(H$193:H$236),H221)   <- as written in I221  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E221*I221   <- as written in J221  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=398452.788
[222] D="Nord" | H="No coverage survey"
    E  entered values: E=814410  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E222*F222   <- as written in G222  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=798121.8
    I  =IF(H222="No coverage survey",MEDIAN(H$193:H$236),H222)   <- as written in I222  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E222*I222   <- as written in J222  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=608364.27
[223] D="Nord-Ouest" | H="No coverage survey"
    E  entered values: E=263354  fmt #,##0
    F  entered values: F=1.03  fmt 0%
    G  =E223*F223   <- as written in G223  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=271254.62
    I  =IF(H223="No coverage survey",MEDIAN(H$193:H$236),H223)   <- as written in I223  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E223*I223   <- as written in J223  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=196725.438
[224] D="Ouest" | H="No coverage survey"
    E  entered values: E=420759  fmt #,##0
    F  entered values: F=1.1  fmt 0%
    G  =E224*F224   <- as written in G224  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=462834.9
    I  =IF(H224="No coverage survey",MEDIAN(H$193:H$236),H224)   <- as written in I224  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E224*I224   <- as written in J224  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=314306.973
[225] D="Sud" | H="No coverage survey"
    E  entered values: E=133464  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E225*F225   <- as written in G225  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=133464
    I  =IF(H225="No coverage survey",MEDIAN(H$193:H$236),H225)   <- as written in I225  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E225*I225   <- as written in J225  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=99697.608
[226] D="Sud-Ouest" | H="No coverage survey"
    E  entered values: E=259994  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E226*F226   <- as written in G226  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=252194.18
    I  =IF(H226="No coverage survey",MEDIAN(H$193:H$236),H226)   <- as written in I226  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E226*I226   <- as written in J226  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=194215.518
[227] D="Adamaoua" | H="No coverage survey"
    B:C  entered values: B=2024, C=1
    E  entered values: E=480298  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E227*F227   <- as written in G227  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=461086.08
    I  =IF(H227="No coverage survey",MEDIAN(H$193:H$236),H227)   <- as written in I227  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E227*I227   <- as written in J227  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=358782.606
[228] D="Centre" | H="No coverage survey"
    E  entered values: E=1199892  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =E228*F228   <- as written in G228  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1223889.84
    I  =IF(H228="No coverage survey",MEDIAN(H$193:H$236),H228)   <- as written in I228  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E228*I228   <- as written in J228  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=896319.324
[229] D="Est" | H="No coverage survey"
    E  entered values: E=443474  fmt #,##0
    F  entered values: F=1.03  fmt 0%
    G  =E229*F229   <- as written in G229  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=456778.22
    I  =IF(H229="No coverage survey",MEDIAN(H$193:H$236),H229)   <- as written in I229  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E229*I229   <- as written in J229  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=331275.078
[230] D="Extrême-Nord" | H="No coverage survey"
    E  entered values: E=1518555  fmt #,##0
    F  entered values: F=1.01  fmt 0%
    G  =E230*F230   <- as written in G230  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1533740.55
    I  =IF(H230="No coverage survey",MEDIAN(H$193:H$236),H230)   <- as written in I230  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E230*I230   <- as written in J230  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1134360.585
[231] D="Littoral" | H="No coverage survey"
    E  entered values: E=638722  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E231*F231   <- as written in G231  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=638722
    I  =IF(H231="No coverage survey",MEDIAN(H$193:H$236),H231)   <- as written in I231  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E231*I231   <- as written in J231  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=477125.334
[232] D="Nord" | H="No coverage survey"
    E  entered values: E=880973  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E232*F232   <- as written in G232  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=872163.27
    I  =IF(H232="No coverage survey",MEDIAN(H$193:H$236),H232)   <- as written in I232  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E232*I232   <- as written in J232  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=658086.831
[233] D="Nord-Ouest" | H="No coverage survey"
    E  entered values: E=303634  fmt #,##0
    F  entered values: F=0.86  fmt 0%
    G  =E233*F233   <- as written in G233  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=261125.24
    I  =IF(H233="No coverage survey",MEDIAN(H$193:H$236),H233)   <- as written in I233  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E233*I233   <- as written in J233  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=226814.598
[234] D="Ouest" | H="No coverage survey"
    E  entered values: E=465318  fmt #,##0
    F  entered values: F=1.04  fmt 0%
    G  =E234*F234   <- as written in G234  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=483930.72
    I  =IF(H234="No coverage survey",MEDIAN(H$193:H$236),H234)   <- as written in I234  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E234*I234   <- as written in J234  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=347592.546
[235] D="Sud" | H="No coverage survey"
    E  entered values: E=147918  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E235*F235   <- as written in G235  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=146438.82
    I  =IF(H235="No coverage survey",MEDIAN(H$193:H$236),H235)   <- as written in I235  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E235*I235   <- as written in J235  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=110494.746
[236] D="Sud-Ouest" | H="No coverage survey"
    E  entered values: E=284875  fmt #,##0
    F  entered values: F=0.72  fmt 0%
    G  =E236*F236   <- as written in G236  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=205110
    I  =IF(H236="No coverage survey",MEDIAN(H$193:H$236),H236)   <- as written in I236  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E236*I236   <- as written in J236  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=212801.625
[238] A="DRC" | D="Kinshasa" | H="No coverage survey" | L="Helen Keller Intl, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=1745775  fmt #,##0
    F  entered values: F=0.907  fmt 0%
    G  =E238*F238   <- as written in G238  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1583417.925
    I  =IF(H238="No coverage survey",MEDIAN(H$238:H$274),H238)   <- as written in I238  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E238*I238   <- as written in J238  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1590401.025
[239] D="Kongo Central" | H="No coverage survey"
    E  entered values: E=739193  fmt #,##0
    F  entered values: F=1.006  fmt 0%
    G  =E239*F239   <- as written in G239  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=743628.158
    I  =IF(H239="No coverage survey",MEDIAN(H$238:H$274),H239)   <- as written in I239  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E239*I239   <- as written in J239  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=673404.823
[240] D="Kasai Oriental" | M="Helen Keller Intl, post-event coverage survey report, DRC round 1 2022 (translation)"
    E  entered values: E=924543  fmt #,##0
    F  entered values: F=0.987  fmt 0%
    G  =E240*F240   <- as written in G240  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=912523.941
    H  entered values: H=0.911  fmt 0.0%
    I  =IF(H240="No coverage survey",MEDIAN(H$238:H$274),H240)   <- as written in I240  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E240*I240   <- as written in J240  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=842258.673
[241] D="Kinshasa" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=1745775  fmt #,##0
    F  entered values: F=0.981  fmt 0%
    G  =E241*F241   <- as written in G241  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1712605.275
    I  =IF(H241="No coverage survey",MEDIAN(H$238:H$274),H241)   <- as written in I241  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E241*I241   <- as written in J241  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1590401.025
[242] D="Kongo Central" | M="Helen Keller Intl, post-event coverage survey report, DRC round 2 2022 (translation)"
    E  entered values: E=739193  fmt #,##0
    F  entered values: F=1.022  fmt 0%
    G  =E242*F242   <- as written in G242  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=755455.246
    H  entered values: H=0.875  fmt 0.0%
    I  =IF(H242="No coverage survey",MEDIAN(H$238:H$274),H242)   <- as written in I242  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.875
    J  =E242*I242   <- as written in J242  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=646793.875
[243] D="Kasai Oriental" | H="No coverage survey"
    E  entered values: E=924543  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E243*F243   <- as written in G243  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=906052.14
    I  =IF(H243="No coverage survey",MEDIAN(H$238:H$274),H243)   <- as written in I243  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E243*I243   <- as written in J243  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=842258.673
[244] D="Kwilu" | H="No coverage survey"
    E  entered values: E=990478  fmt #,##0
    F  entered values: F=1.021  fmt 0%
    G  =E244*F244   <- as written in G244  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1011278.038
    I  =IF(H244="No coverage survey",MEDIAN(H$238:H$274),H244)   <- as written in I244  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E244*I244   <- as written in J244  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=902325.458
[245] D="Kasai" | H="No coverage survey"
    E  entered values: E=855151  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E245*F245   <- as written in G245  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=829496.47
    I  =IF(H245="No coverage survey",MEDIAN(H$238:H$274),H245)   <- as written in I245  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E245*I245   <- as written in J245  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=779042.561
[246] D="Lomami" | H="No coverage survey"
    E  entered values: E=696391  fmt #,##0
    F  entered values: F=0.983  fmt 0%
    G  =E246*F246   <- as written in G246  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=684552.353
    I  =IF(H246="No coverage survey",MEDIAN(H$238:H$274),H246)   <- as written in I246  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E246*I246   <- as written in J246  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=634412.201
[247] D="Kinshasa" | M="Helen Keller Intl, post-event coverage survey report, DRC round 1 2023 (translation)"
    B:C  entered values: B=2023, C=1
    E  entered values: E=2020328  fmt #,##0
    F  entered values: F=0.978  fmt 0%
    G  =E247*F247   <- as written in G247  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1975880.784
    H  entered values: H=0.717  fmt 0.0%
    I  =IF(H247="No coverage survey",MEDIAN(H$238:H$274),H247)   <- as written in I247  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.717
    J  =E247*I247   <- as written in J247  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1448575.176
[248] D="Kongo Central" | H="No coverage survey"
    E  entered values: E=784781  fmt #,##0
    F  entered values: F=1.023  fmt 0%
    G  =E248*F248   <- as written in G248  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=802830.963
    I  =IF(H248="No coverage survey",MEDIAN(H$238:H$274),H248)   <- as written in I248  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E248*I248   <- as written in J248  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=714935.491
[249] D="Kasai Oriental" | H="No coverage survey"
    E  entered values: E=985780  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E249*F249   <- as written in G249  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=966064.4
    I  =IF(H249="No coverage survey",MEDIAN(H$238:H$274),H249)   <- as written in I249  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E249*I249   <- as written in J249  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=898045.58
[250] D="Kwilu"
    E  entered values: E=1051679  fmt #,##0
    F  entered values: F=1.006  fmt 0%
    G  =E250*F250   <- as written in G250  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1057989.074
    H  entered values: H=0.936  fmt 0.0%
    I  =IF(H250="No coverage survey",MEDIAN(H$238:H$274),H250)   <- as written in I250  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.936
    J  =E250*I250   <- as written in J250  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=984371.544
[251] D="Kasai"
    E  entered values: E=973599  fmt #,##0
    F  entered values: F=0.941  fmt 0%
    G  =E251*F251   <- as written in G251  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=916156.659
    H  entered values: H=0.936  fmt 0.0%
    I  =IF(H251="No coverage survey",MEDIAN(H$238:H$274),H251)   <- as written in I251  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.936
    J  =E251*I251   <- as written in J251  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=911288.664
[252] D="Lomami" | H="No coverage survey"
    E  entered values: E=788600  fmt #,##0
    F  entered values: F=1.019  fmt 0%
    G  =E252*F252   <- as written in G252  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=803583.4
    I  =IF(H252="No coverage survey",MEDIAN(H$238:H$274),H252)   <- as written in I252  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E252*I252   <- as written in J252  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=718414.6
[253] D="Kasaï" | H="No coverage survey" | L="Helen Keller Intl, Program database annual report, October 2024"
    C  entered values: C=2
    E  entered values: E=973599  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E253*F253   <- as written in G253  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=954127.02
    I  =IF(H253="No coverage survey",MEDIAN(H$238:H$274),H253)   <- as written in I253  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E253*I253   <- as written in J253  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=886948.689
[254] D="Kasaï-Oriental" | H="No coverage survey"
    E  entered values: E=985780  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E254*F254   <- as written in G254  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=985780
    I  =IF(H254="No coverage survey",MEDIAN(H$238:H$274),H254)   <- as written in I254  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E254*I254   <- as written in J254  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=898045.58
[255] D="Kinshasa" | H="No coverage survey"
    E  entered values: E=2020328  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E255*F255   <- as written in G255  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=2020328
    I  =IF(H255="No coverage survey",MEDIAN(H$238:H$274),H255)   <- as written in I255  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E255*I255   <- as written in J255  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1840518.808
[256] D="Kongo-Central" | H="No coverage survey"
    E  entered values: E=784781  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =E256*F256   <- as written in G256  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=800476.62
    I  =IF(H256="No coverage survey",MEDIAN(H$238:H$274),H256)   <- as written in I256  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E256*I256   <- as written in J256  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=714935.491
[257] D="Kwilu" | H="No coverage survey"
    E  entered values: E=1051679  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E257*F257   <- as written in G257  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1041162.21
    I  =IF(H257="No coverage survey",MEDIAN(H$238:H$274),H257)   <- as written in I257  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E257*I257   <- as written in J257  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=958079.569
[258] D="Lomami" | H="No coverage survey"
    E  entered values: E=788600  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E258*F258   <- as written in G258  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=780714
    I  =IF(H258="No coverage survey",MEDIAN(H$238:H$274),H258)   <- as written in I258  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E258*I258   <- as written in J258  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=718414.6
[259] D="Nord-Ubangi" | H="No coverage survey"
    E  entered values: E=312386  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E259*F259   <- as written in G259  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=299890.56
    I  =IF(H259="No coverage survey",MEDIAN(H$238:H$274),H259)   <- as written in I259  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E259*I259   <- as written in J259  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=284583.646
[260] D="Sankuru" | H="No coverage survey"
    E  entered values: E=459856  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =E260*F260   <- as written in G260  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=469053.12
    I  =IF(H260="No coverage survey",MEDIAN(H$238:H$274),H260)   <- as written in I260  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E260*I260   <- as written in J260  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=418928.816
[261] D="Sud-Ubangi" | H="No coverage survey"
    E  entered values: E=629192  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E261*F261   <- as written in G261  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=604024.32
    I  =IF(H261="No coverage survey",MEDIAN(H$238:H$274),H261)   <- as written in I261  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E261*I261   <- as written in J261  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=573193.912
[262] D="Kasai" | H="No coverage survey"
    B:C  entered values: B=2024, C=1
    E  entered values: E=1083304  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E262*F262   <- as written in G262  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1083304
    I  =IF(H262="No coverage survey",MEDIAN(H$238:H$274),H262)   <- as written in I262  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E262*I262   <- as written in J262  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=986889.944
[263] D="Kasai Oriental" | H="No coverage survey"
    E  entered values: E=1028232  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E263*F263   <- as written in G263  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1028232
    I  =IF(H263="No coverage survey",MEDIAN(H$238:H$274),H263)   <- as written in I263  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E263*I263   <- as written in J263  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=936719.352
[264] D="Kinshasa" | H="No coverage survey"
    E  entered values: E=2154144  fmt #,##0
    F  entered values: F=1.04  fmt 0%
    G  =E264*F264   <- as written in G264  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=2240309.76
    I  =IF(H264="No coverage survey",MEDIAN(H$238:H$274),H264)   <- as written in I264  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E264*I264   <- as written in J264  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1962425.184
[265] D="Kongo Central" | H="No coverage survey"
    E  entered values: E=804143  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =E265*F265   <- as written in G265  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=820225.86
    I  =IF(H265="No coverage survey",MEDIAN(H$238:H$274),H265)   <- as written in I265  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E265*I265   <- as written in J265  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=732574.273
[266] D="Kwango" | H="No coverage survey"
    E  entered values: E=517565  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =E266*F266   <- as written in G266  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=527916.3
    I  =IF(H266="No coverage survey",MEDIAN(H$238:H$274),H266)   <- as written in I266  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E266*I266   <- as written in J266  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=471501.715
[267] D="Kwilu" | H="No coverage survey"
    E  entered values: E=1103320  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E267*F267   <- as written in G267  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1092286.8
    I  =IF(H267="No coverage survey",MEDIAN(H$238:H$274),H267)   <- as written in I267  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E267*I267   <- as written in J267  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1005124.52
[268] D="Lomami" | H="No coverage survey"
    E  entered values: E=845680  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E268*F268   <- as written in G268  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=837223.2
    I  =IF(H268="No coverage survey",MEDIAN(H$238:H$274),H268)   <- as written in I268  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E268*I268   <- as written in J268  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=770414.48
[269] D="Mai Ndombe" | H="No coverage survey"
    E  entered values: E=408820  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E269*F269   <- as written in G269  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=408820
    I  =IF(H269="No coverage survey",MEDIAN(H$238:H$274),H269)   <- as written in I269  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E269*I269   <- as written in J269  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=372435.02
[270] D="Mongala" | H="No coverage survey"
    E  entered values: E=591861  fmt #,##0
    F  entered values: F=1.01  fmt 0%
    G  =E270*F270   <- as written in G270  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=597779.61
    I  =IF(H270="No coverage survey",MEDIAN(H$238:H$274),H270)   <- as written in I270  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E270*I270   <- as written in J270  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=539185.371
[271] D="Nord Ubangi" | H="No coverage survey"
    E  entered values: E=350493  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E271*F271   <- as written in G271  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=343483.14
    I  =IF(H271="No coverage survey",MEDIAN(H$238:H$274),H271)   <- as written in I271  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E271*I271   <- as written in J271  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=319299.123
[272] D="Sankuru" | H="No coverage survey"
    E  entered values: E=507148  fmt #,##0
    F  entered values: F=1.03  fmt 0%
    G  =E272*F272   <- as written in G272  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=522362.44
    I  =IF(H272="No coverage survey",MEDIAN(H$238:H$274),H272)   <- as written in I272  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E272*I272   <- as written in J272  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=462011.828
[273] D="Sud Ubangi" | H="No coverage survey"
    E  entered values: E=708268  fmt #,##0
    F  entered values: F=1.03  fmt 0%
    G  =E273*F273   <- as written in G273  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=729516.04
    I  =IF(H273="No coverage survey",MEDIAN(H$238:H$274),H273)   <- as written in I273  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E273*I273   <- as written in J273  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=645232.148
[274] D="Tshuapa" | H="No coverage survey"
    E  entered values: E=428694  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E274*F274   <- as written in G274  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=424407.06
    I  =IF(H274="No coverage survey",MEDIAN(H$238:H$274),H274)   <- as written in I274  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E274*I274   <- as written in J274  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=390540.234
[276] A="Madagascar" | D="Ihorombe" | L="Helen Keller Intl, Program database annual report, October 2024" | M="Helen Keller Intl, PECS Madagascar, S1 2024, p. 49"
    B:C  entered values: B=2024, C=1
    E  entered values: E=74198  fmt #,##0
    F,H  entered values: F=0.83, H=0.767  fmt 0%
    G  =E276*F276   <- as written in G276  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=61584.34
    I  =IF(H276="No coverage survey",MEDIAN(H$276:H$291),H276)   <- as written in I276  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E276*I276   <- as written in J276  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=56909.866
[277] D="Menabe"
    E  entered values: E=115582  fmt #,##0
    F,H  entered values: F=0.99, H=0.767  fmt 0%
    G  =E277*F277   <- as written in G277  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=114426.18
    I  =IF(H277="No coverage survey",MEDIAN(H$276:H$291),H277)   <- as written in I277  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E277*I277   <- as written in J277  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=88651.394
[278] D="Sava"
    E  entered values: E=202395  fmt #,##0
    F,H  entered values: F=0.89, H=0.767  fmt 0%
    G  =E278*F278   <- as written in G278  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=180131.55
    I  =IF(H278="No coverage survey",MEDIAN(H$276:H$291),H278)   <- as written in I278  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E278*I278   <- as written in J278  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=155236.965
[279] D="Sofia"
    E  entered values: E=263318  fmt #,##0
    F,H  entered values: F=0.84, H=0.767  fmt 0%
    G  =E279*F279   <- as written in G279  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=221187.12
    I  =IF(H279="No coverage survey",MEDIAN(H$276:H$291),H279)   <- as written in I279  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E279*I279   <- as written in J279  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=201964.906
[280] D="Alaotra Mangoro" | H="No coverage survey"
    E  entered values: E=220782  fmt #,##0
    F  entered values: F=0.83  fmt 0%
    G  =E280*F280   <- as written in G280  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=183249.06
    I  =IF(H280="No coverage survey",MEDIAN(H$276:H$291),H280)   <- as written in I280  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E280*I280   <- as written in J280  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=169339.794
[281] D="Amoron'I Mania" | H="No coverage survey"
    E  entered values: E=138520  fmt #,##0
    F  entered values: F=0.9  fmt 0%
    G  =E281*F281   <- as written in G281  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=124668
    I  =IF(H281="No coverage survey",MEDIAN(H$276:H$291),H281)   <- as written in I281  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E281*I281   <- as written in J281  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=106244.84
[282] D="Analamanga" | H="No coverage survey"
    E  entered values: E=630231  fmt #,##0
    F  entered values: F=0.88  fmt 0%
    G  =E282*F282   <- as written in G282  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=554603.28
    I  =IF(H282="No coverage survey",MEDIAN(H$276:H$291),H282)   <- as written in I282  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E282*I282   <- as written in J282  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=483387.177
[283] D="Atsinanana" | H="No coverage survey"
    E  entered values: E=259171  fmt #,##0
    F  entered values: F=0.88  fmt 0%
    G  =E283*F283   <- as written in G283  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=228070.48
    I  =IF(H283="No coverage survey",MEDIAN(H$276:H$291),H283)   <- as written in I283  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E283*I283   <- as written in J283  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=198784.157
[284] D="Betsiboka" | H="No coverage survey"
    E  entered values: E=75213  fmt #,##0
    F  entered values: F=0.91  fmt 0%
    G  =E284*F284   <- as written in G284  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=68443.83
    I  =IF(H284="No coverage survey",MEDIAN(H$276:H$291),H284)   <- as written in I284  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E284*I284   <- as written in J284  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=57688.371
[285] D="Boeni" | H="No coverage survey"
    E  entered values: E=167843  fmt #,##0
    F  entered values: F=0.9  fmt 0%
    G  =E285*F285   <- as written in G285  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=151058.7
    I  =IF(H285="No coverage survey",MEDIAN(H$276:H$291),H285)   <- as written in I285  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E285*I285   <- as written in J285  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=128735.581
[286] D="Bongolava" | H="No coverage survey"
    E  entered values: E=127206  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =E286*F286   <- as written in G286  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=120845.7
    I  =IF(H286="No coverage survey",MEDIAN(H$276:H$291),H286)   <- as written in I286  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E286*I286   <- as written in J286  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=97567.002
[287] D="Diana" | H="No coverage survey"
    E  entered values: E=162804  fmt #,##0
    F  entered values: F=0.93  fmt 0%
    G  =E287*F287   <- as written in G287  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=151407.72
    I  =IF(H287="No coverage survey",MEDIAN(H$276:H$291),H287)   <- as written in I287  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E287*I287   <- as written in J287  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=124870.668
[288] D="Haute Matsiatra" | H="No coverage survey"
    E  entered values: E=256486  fmt #,##0
    F  entered values: F=0.9  fmt 0%
    G  =E288*F288   <- as written in G288  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=230837.4
    I  =IF(H288="No coverage survey",MEDIAN(H$276:H$291),H288)   <- as written in I288  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E288*I288   <- as written in J288  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=196724.762
[289] D="Itasy" | H="No coverage survey"
    E  entered values: E=157302  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =E289*F289   <- as written in G289  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=149436.9
    I  =IF(H289="No coverage survey",MEDIAN(H$276:H$291),H289)   <- as written in I289  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E289*I289   <- as written in J289  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=120650.634
[290] D="Melaky" | H="No coverage survey"
    E  entered values: E=56716  fmt #,##0
    F  entered values: F=1.02  fmt 0%
    G  =E290*F290   <- as written in G290  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=57850.32
    I  =IF(H290="No coverage survey",MEDIAN(H$276:H$291),H290)   <- as written in I290  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E290*I290   <- as written in J290  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=43501.172
[291] D="Vakinankaratra" | H="No coverage survey"
    E  entered values: E=351345  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E291*F291   <- as written in G291  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=337291.2
    I  =IF(H291="No coverage survey",MEDIAN(H$276:H$291),H291)   <- as written in I291  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.767
    J  =E291*I291   <- as written in J291  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=269481.615
[293] G="Average in all locations in which we have surveys"
    H  =IF(NOT(ISTEXT(H2:H291)),AVERAGE(H2:H291))   <- as written in H293  fmt 0.00%
        values: H=0.8253384615
[294] G="Locations with no coverage surveys"
    H  =COUNTIF(H2:H291,"No coverage survey")   <- as written in H294  fmt 0
        values: H=217
[296] G="Median in all locations in which we have surveys"
    H  =IF(NOT(ISTEXT(H5:H291)),MEDIAN(H5:H291))   <- as written in H296  fmt 0.00%
        values: H=0.85
```
