# Supplements delivered

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Year" | C="Supplementation round" | D="Geographic locations of HKI-supported areas (see note for Burkina Faso)" | E="Size of targeted populations in HKI-supported areas" | F="Administrative coverage" | G="Estimated number of children receiving VAS in HKI-supported areas, according to administrative data" | H="Coverage estimate based on coverage surveys" [note] | I="Estimated coverage (using national median coverage rates for campaigns without coverage surveys)" [note] | J="Estimated number of children receiving VAS in HKI-supported areas, using coverage estimate" | L="Sources"
[2] A="Burkina Faso" | D="Centre-Est" | H="No coverage survey" | L="HKI, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=287006  fmt #,##0
    F  entered values: F=0.9941  fmt 0%
    G  =E2*F2   <- as written in G2  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=285312.6646
    I  =87%   <- as written in I2  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E2*I2   <- as written in J2  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=249695.22
[3] D="Centre-Ouest" | H="No coverage survey"
    E  entered values: E=292491  fmt #,##0
    F  entered values: F=1.0101  fmt 0%
    G  =E3*F3   <- as written in G3  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=295445.1591
    I  =87%   <- as written in I3  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E3*I3   <- as written in J3  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=254467.17
[4] D="Centre-Sud" | H="No coverage survey"
    E  entered values: E=128861  fmt #,##0
    F  entered values: F=1.0348  fmt 0%
    G  =E4*F4   <- as written in G4  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=133345.3628
    I  =87%   <- as written in I4  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E4*I4   <- as written in J4  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=112109.07
[5] D="Haut-Bassins" | H="No coverage survey"
    E  entered values: E=344195  fmt #,##0
    F  entered values: F=1.0687  fmt 0%
    G  =E5*F5   <- as written in G5  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=367841.1965
    I  =87%   <- as written in I5  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E5*I5   <- as written in J5  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=299449.65
[6] D="Sud-Ouest" | H="No coverage survey"
    E  entered values: E=150013  fmt #,##0
    F  entered values: F=1.0356  fmt 0%
    G  =E6*F6   <- as written in G6  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=155353.4628
    I  =87%   <- as written in I6  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E6*I6   <- as written in J6  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=130511.31
[7] D="Boucle du Mouhoun" [note] | H="No coverage survey"
    E  entered values: E=336184  fmt #,##0
    F  entered values: F=1.0117  fmt 0%
    G  =E7*F7   <- as written in G7  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=340117.3528
    I  =87%   <- as written in I7  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E7*I7   <- as written in J7  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=292480.08
[8] D="Cascades" | H="No coverage survey"
    E  entered values: E=147173  fmt #,##0
    F  entered values: F=1.0293  fmt 0%
    G  =E8*F8   <- as written in G8  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=151485.1689
    I  =87%   <- as written in I8  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E8*I8   <- as written in J8  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=128040.51
[9] D="Centre" | H="No coverage survey"
    E  entered values: E=440461  fmt #,##0
    F  entered values: F=1.0239  fmt 0%
    G  =E9*F9   <- as written in G9  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=450988.0179
    I  =87%   <- as written in I9  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E9*I9   <- as written in J9  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=383201.07
[10] D="Centre-Nord" | H="No coverage survey"
    E  entered values: E=361307  fmt #,##0
    F  entered values: F=1.0212  fmt 0%
    G  =E10*F10   <- as written in G10  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=368966.7084
    I  =87%   <- as written in I10  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E10*I10   <- as written in J10  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=314337.09
[11] D="Est" | H="No coverage survey"
    E  entered values: E=402722  fmt #,##0
    F  entered values: F=1.0477  fmt 0%
    G  =E11*F11   <- as written in G11  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=421931.8394
    I  =87%   <- as written in I11  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E11*I11   <- as written in J11  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=350368.14
[12] D="Nord" | H="No coverage survey"
    E  entered values: E=318981  fmt #,##0
    F  entered values: F=1.024  fmt 0%
    G  =E12*F12   <- as written in G12  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=326636.544
    I  =87%   <- as written in I12  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E12*I12   <- as written in J12  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=277513.47
[13] D="Plateau-Central" | H="No coverage survey"
    E  entered values: E=174678  fmt #,##0
    F  entered values: F=1.0236  fmt 0%
    G  =E13*F13   <- as written in G13  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=178800.4008
    I  =87%   <- as written in I13  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E13*I13   <- as written in J13  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=151969.86
[14] D="Sahel" | H="No coverage survey"
    E  entered values: E=197050  fmt #,##0
    F  entered values: F=0.7744  fmt 0%
    G  =E14*F14   <- as written in G14  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=152595.52
    I  =87%   <- as written in I14  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E14*I14   <- as written in J14  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=171433.5
[15] D="Centre-Est" | F="No data available" [note] | G="-" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=287006  fmt #,##0
    I  =87%   <- as written in I15  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E15*I15   <- as written in J15  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=249695.22
[16] D="Centre-Ouest" | G="-" | H="No coverage survey"
    E  entered values: E=292491  fmt #,##0
    I  =87%   <- as written in I16  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E16*I16   <- as written in J16  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=254467.17
    F  EMPTY (no value, no formula)
[17] D="Haut-Bassins" | G="-" | H="No coverage survey"
    E  entered values: E=344195  fmt #,##0
    I  =87%   <- as written in I17  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E17*I17   <- as written in J17  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=299449.65
    F  EMPTY (no value, no formula)
[18] D="Sud-Ouest" | G="-" | H="No coverage survey"
    E  entered values: E=150013  fmt #,##0
    I  =87%   <- as written in I18  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E18*I18   <- as written in J18  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=130511.31
    F  EMPTY (no value, no formula)
[19] D="Boucle du Mouhoun" [note] | G="-" | H="No coverage survey"
    E  entered values: E=336184  fmt #,##0
    I  =87%   <- as written in I19  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E19*I19   <- as written in J19  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=292480.08
    F  EMPTY (no value, no formula)
[20] D="Cascades" | G="-" | H="No coverage survey"
    E  entered values: E=147173  fmt #,##0
    I  =87%   <- as written in I20  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E20*I20   <- as written in J20  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=128040.51
    F  EMPTY (no value, no formula)
[21] D="Centre" | G="-" | H="No coverage survey"
    E  entered values: E=440461  fmt #,##0
    I  =87%   <- as written in I21  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E21*I21   <- as written in J21  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=383201.07
    F  EMPTY (no value, no formula)
[22] D="Centre-Nord" | G="-" | H="No coverage survey"
    E  entered values: E=361307  fmt #,##0
    I  =87%   <- as written in I22  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E22*I22   <- as written in J22  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=314337.09
    F  EMPTY (no value, no formula)
[23] D="Centre-Sud" | G="-" | H="No coverage survey"
    E  entered values: E=128861  fmt #,##0
    I  =87%   <- as written in I23  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E23*I23   <- as written in J23  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=112109.07
    F  EMPTY (no value, no formula)
[24] D="Est" | G="-" | H="No coverage survey"
    E  entered values: E=402722  fmt #,##0
    I  =87%   <- as written in I24  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E24*I24   <- as written in J24  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=350368.14
    F  EMPTY (no value, no formula)
[25] D="Nord" | G="-" | H="No coverage survey"
    E  entered values: E=318981  fmt #,##0
    I  =87%   <- as written in I25  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E25*I25   <- as written in J25  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=277513.47
    F  EMPTY (no value, no formula)
[26] D="Plateau-Central" | G="-" | H="No coverage survey"
    E  entered values: E=174678  fmt #,##0
    I  =87%   <- as written in I26  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E26*I26   <- as written in J26  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=151969.86
    F  EMPTY (no value, no formula)
[27] D="Sahel" | G="-" | H="No coverage survey"
    E  entered values: E=197050  fmt #,##0
    I  =87%   <- as written in I27  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.87
    J  =E27*I27   <- as written in J27  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=171433.5
    F  EMPTY (no value, no formula)
[28] D="Centre-Est" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=291849  fmt #,##0
    F  entered values: F=0.947  fmt 0.0%
    G  =E28*F28   <- as written in G28  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=276381.003
    I  =87%   <- as written in I28  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E28*I28   <- as written in J28  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=253908.63
[29] D="Centre-Ouest" | H="No coverage survey"
    E  entered values: E=297360  fmt #,##0
    F  entered values: F=0.9  fmt 0.0%
    G  =E29*F29   <- as written in G29  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=267624
    I  =87%   <- as written in I29  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E29*I29   <- as written in J29  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=258703.2
[30] D="Hauts-Bassins" | H="No coverage survey"
    E  entered values: E=350742  fmt #,##0
    F  entered values: F=1.049  fmt 0.0%
    G  =E30*F30   <- as written in G30  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=367928.358
    I  =87%   <- as written in I30  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E30*I30   <- as written in J30  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=305145.54
[31] D="Sud-Ouest" | H="No coverage survey"
    E  entered values: E=152537  fmt #,##0
    F  entered values: F=1.044  fmt 0.0%
    G  =E31*F31   <- as written in G31  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=159248.628
    I  =87%   <- as written in I31  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E31*I31   <- as written in J31  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=132707.19
[32] D="Boucle du Mouhoun" [note] | H="No coverage survey"
    E  entered values: E=341041  fmt #,##0
    F  entered values: F=0.813  fmt 0.0%
    G  =E32*F32   <- as written in G32  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=277266.333
    I  =87%   <- as written in I32  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E32*I32   <- as written in J32  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=296705.67
[33] D="Cascades" | H="No coverage survey"
    E  entered values: E=150050  fmt #,##0
    F  entered values: F=0.911  fmt 0.0%
    G  =E33*F33   <- as written in G33  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=136695.55
    I  =87%   <- as written in I33  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E33*I33   <- as written in J33  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=130543.5
[34] D="Centre" | H="No coverage survey"
    E  entered values: E=451054  fmt #,##0
    F  entered values: F=1.124  fmt 0.0%
    G  =E34*F34   <- as written in G34  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=506984.696
    I  =87%   <- as written in I34  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E34*I34   <- as written in J34  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=392416.98
[35] D="Centre-Nord" | H="No coverage survey"
    E  entered values: E=368810  fmt #,##0
    F  entered values: F=0.83  fmt 0.0%
    G  =E35*F35   <- as written in G35  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=306112.3
    I  =87%   <- as written in I35  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E35*I35   <- as written in J35  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=320864.7
[36] D="Centre-Sud" | H="No coverage survey"
    E  entered values: E=130468  fmt #,##0
    F  entered values: F=0.894  fmt 0.0%
    G  =E36*F36   <- as written in G36  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=116638.392
    I  =87%   <- as written in I36  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E36*I36   <- as written in J36  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=113507.16
[37] D="Est" | H="No coverage survey"
    E  entered values: E=411490  fmt #,##0
    F  entered values: F=0.689  fmt 0.0%
    G  =E37*F37   <- as written in G37  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=283516.61
    I  =87%   <- as written in I37  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E37*I37   <- as written in J37  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=357996.3
[38] D="Nord" | H="No coverage survey"
    E  entered values: E=324784  fmt #,##0
    F  entered values: F=0.877  fmt 0.0%
    G  =E38*F38   <- as written in G38  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=284835.568
    I  =87%   <- as written in I38  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E38*I38   <- as written in J38  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=282562.08
[39] D="Plateau-Central" | H="No coverage survey"
    E  entered values: E=177672  fmt #,##0
    F  entered values: F=1.046  fmt 0.0%
    G  =E39*F39   <- as written in G39  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=185844.912
    I  =87%   <- as written in I39  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E39*I39   <- as written in J39  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=154574.64
[40] D="Sahel" | H="No coverage survey"
    E  entered values: E=198934  fmt #,##0
    F  entered values: F=0.338  fmt 0.0%
    G  =E40*F40   <- as written in G40  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=67239.692
    I  =87%   <- as written in I40  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.87
    J  =E40*I40   <- as written in J40  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=173072.58
[42] A="Guinea" | D="Faranah" | L="HKI, GiveWell Annual Report: Coverage Data, October 2023" | M="Guinea National Directorate of Family Health and Nutrition, National Assessment of the Nutritional Situation using the SMART Methodology, Final Report 2022 (translation)"
    B:C  entered values: B=2022, C=1
    E  entered values: E=225729  fmt #,##0
    F,H  entered values: F=0.98, H=0.49  fmt 0%
    G  =F42*E42   <- as written in G42  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=221214.42
    I  =IF(H42="No coverage survey",MEDIAN(H$42:H$56),H42)   <- as written in I42  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.49
    J  =E42*I42   <- as written in J42  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=110607.21
[43] D="Kankan"
    E  entered values: E=470441  fmt #,##0
    F,H  entered values: F=1.01, H=0.446  fmt 0%
    G  =F43*E43   <- as written in G43  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=475145.41
    I  =IF(H43="No coverage survey",MEDIAN(H$42:H$56),H43)   <- as written in I43  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.446
    J  =E43*I43   <- as written in J43  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=209816.686
[44] D="Kindia"
    E  entered values: E=374085  fmt #,##0
    F,H  entered values: F=1.01, H=0.787  fmt 0%
    G  =F44*E44   <- as written in G44  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=377825.85
    I  =IF(H44="No coverage survey",MEDIAN(H$42:H$56),H44)   <- as written in I44  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.787
    J  =E44*I44   <- as written in J44  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=294404.895
[45] D="Labé"
    E  entered values: E=238043  fmt #,##0
    F,H  entered values: F=0.99, H=0.715  fmt 0%
    G  =F45*E45   <- as written in G45  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=235662.57
    I  =IF(H45="No coverage survey",MEDIAN(H$42:H$56),H45)   <- as written in I45  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E45*I45   <- as written in J45  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=170200.745
[46] D="N'Zérekoré"
    E  entered values: E=378370  fmt #,##0
    F,H  entered values: F=1, H=0.759  fmt 0%
    G  =F46*E46   <- as written in G46  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=378370
    I  =IF(H46="No coverage survey",MEDIAN(H$42:H$56),H46)   <- as written in I46  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.759
    J  =E46*I46   <- as written in J46  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=287182.83
[47] D="Faranah" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=225729  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =F47*E47   <- as written in G47  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=221214.42
    I  =IF(H47="No coverage survey",MEDIAN(H$42:H$56),H47)   <- as written in I47  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E47*I47   <- as written in J47  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=161396.235
[48] D="Kankan" | H="No coverage survey"
    E  entered values: E=476606  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =F48*E48   <- as written in G48  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=452775.7
    I  =IF(H48="No coverage survey",MEDIAN(H$42:H$56),H48)   <- as written in I48  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E48*I48   <- as written in J48  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=340773.29
[49] D="Kindia" | H="No coverage survey"
    E  entered values: E=386344  fmt #,##0
    F  entered values: F=0.9  fmt 0%
    G  =F49*E49   <- as written in G49  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=347709.6
    I  =IF(H49="No coverage survey",MEDIAN(H$42:H$56),H49)   <- as written in I49  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E49*I49   <- as written in J49  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=276235.96
[50] D="Labé" | H="No coverage survey"
    E  entered values: E=241606  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =F50*E50   <- as written in G50  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=231941.76
    I  =IF(H50="No coverage survey",MEDIAN(H$42:H$56),H50)   <- as written in I50  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E50*I50   <- as written in J50  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=172748.29
[51] D="N'Zérekoré" | H="No coverage survey"
    E  entered values: E=378370  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =F51*E51   <- as written in G51  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=370802.6
    I  =IF(H51="No coverage survey",MEDIAN(H$42:H$56),H51)   <- as written in I51  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E51*I51   <- as written in J51  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=270534.55
[52] D="Faranah" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=231970  fmt #,##0
    F  entered values: F=1.12  fmt 0%
    G  =F52*E52   <- as written in G52  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=259806.4
    I  =IF(H52="No coverage survey",MEDIAN(H$42:H$56),H52)   <- as written in I52  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E52*I52   <- as written in J52  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=165858.55
[53] D="Kankan" | H="No coverage survey"
    E  entered values: E=486140  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =F53*E53   <- as written in G53  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=471555.8
    I  =IF(H53="No coverage survey",MEDIAN(H$42:H$56),H53)   <- as written in I53  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E53*I53   <- as written in J53  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=347590.1
[54] D="Kindia" | H="No coverage survey"
    E  entered values: E=349986  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =F54*E54   <- as written in G54  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=346486.14
    I  =IF(H54="No coverage survey",MEDIAN(H$42:H$56),H54)   <- as written in I54  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E54*I54   <- as written in J54  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=250239.99
[55] D="Labé" | H="No coverage survey"
    E  entered values: E=245201  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =F55*E55   <- as written in G55  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=240296.98
    I  =IF(H55="No coverage survey",MEDIAN(H$42:H$56),H55)   <- as written in I55  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E55*I55   <- as written in J55  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=175318.715
[56] D="N'Zérekoré" | H="No coverage survey"
    E  entered values: E=391556  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =F56*E56   <- as written in G56  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=387640.44
    I  =IF(H56="No coverage survey",MEDIAN(H$42:H$56),H56)   <- as written in I56  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.715
    J  =E56*I56   <- as written in J56  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=279962.54
[58] A="Mali" | D="Kayes" | H="No coverage survey" | L="HKI, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=817712  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E58*F58   <- as written in G58  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=801357.76
    I  =IF(H58="No coverage survey",MEDIAN(H$58:H$66),H58)   <- as written in I58  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E58*I58   <- as written in J58  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=673794.688
[59] D="Koulikoro" | H="No coverage survey"
    E  entered values: E=1035973  fmt #,##0
    F  entered values: F=0.92  fmt 0%
    G  =E59*F59   <- as written in G59  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=953095.16
    I  =IF(H59="No coverage survey",MEDIAN(H$58:H$66),H59)   <- as written in I59  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E59*I59   <- as written in J59  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=853641.752
[60] D="Segou" | H="No coverage survey"
    E  entered values: E=981775  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E60*F60   <- as written in G60  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=873779.75
    I  =IF(H60="No coverage survey",MEDIAN(H$58:H$66),H60)   <- as written in I60  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E60*I60   <- as written in J60  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=808982.6
[61] D="Kayes" | M="HKI, post-event coverage survey report, Mali round 2 2022 (translation)"
    C  entered values: C=2
    E  entered values: E=817712  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E61*F61   <- as written in G61  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=768649.28
    H  entered values: H=0.824  fmt 0.00%
    I  =IF(H61="No coverage survey",MEDIAN(H$58:H$66),H61)   <- as written in I61  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E61*I61   <- as written in J61  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=673794.688
[62] D="Koulikoro"
    E  entered values: E=1035973  fmt #,##0
    F  entered values: F=0.81  fmt 0%
    G  =E62*F62   <- as written in G62  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=839138.13
    H  entered values: H=0.487  fmt 0.00%
    I  =IF(H62="No coverage survey",MEDIAN(H$58:H$66),H62)   <- as written in I62  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.487
    J  =E62*I62   <- as written in J62  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=504518.851
[63] D="Segou"
    E  entered values: E=981775  fmt #,##0
    F  entered values: F=0.82  fmt 0%
    G  =E63*F63   <- as written in G63  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=805055.5
    H  entered values: H=0.849  fmt 0.00%
    I  =IF(H63="No coverage survey",MEDIAN(H$58:H$66),H63)   <- as written in I63  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.849
    J  =E63*I63   <- as written in J63  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=833526.975
[64] D="Kayes" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=611797  fmt #,##0
    F  entered values: F=1.56  fmt 0%
    G  =E64*F64   <- as written in G64  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=954403.32
    I  =IF(H64="No coverage survey",MEDIAN(H$58:H$66),H64)   <- as written in I64  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E64*I64   <- as written in J64  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=504120.728
[65] D="Koulikoro" | H="No coverage survey"
    E  entered values: E=665217  fmt #,##0
    F  entered values: F=1.08  fmt 0%
    G  =E65*F65   <- as written in G65  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=718434.36
    I  =IF(H65="No coverage survey",MEDIAN(H$58:H$66),H65)   <- as written in I65  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E65*I65   <- as written in J65  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=548138.808
[66] D="Segou" | H="No coverage survey"
    E  entered values: E=717612  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =E66*F66   <- as written in G66  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=710435.88
    I  =IF(H66="No coverage survey",MEDIAN(H$58:H$66),H66)   <- as written in I66  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.824
    J  =E66*I66   <- as written in J66  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=591312.288
[68] A="Cote D'Ivoire" | D="63 health districts" [note] | H="No coverage survey" | L="HKI, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=5728033  fmt #,##0
    F  entered values: F=0.99  fmt 0%
    G  =F68*E68   <- as written in G68  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=5670752.67
    I  =IF(H68="No coverage survey",MEDIAN(H$68:H$73),H68)   <- as written in I68  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E68*I68   <- as written in J68  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=4439225.575
[69] C="Routine (R1)" [note] | D="14 health districts" [note] | H="No coverage survey"
    E  entered values: E=484743  fmt #,##0
    F  entered values: F=0.59  fmt 0%
    G  =F69*E69   <- as written in G69  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=285998.37
    I  =IF(H69="No coverage survey",MEDIAN(H$68:H$73),H69)   <- as written in I69  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E69*I69   <- as written in J69  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=375675.825
[70] D="40 health districts" [note] | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=2287614  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =F70*E70   <- as written in G70  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=2287614
    I  =IF(H70="No coverage survey",MEDIAN(H$68:H$73),H70)   <- as written in I70  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E70*I70   <- as written in J70  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1772900.85
[71] C="Routine (R2)" [note] | D="54 health districts" [note] | H="No coverage survey"
    E  entered values: E=1708884  fmt #,##0
    F  entered values: F=0.5  fmt 0%
    G  =F69*E71   <- as written in G71  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1008241.56
    I  =IF(H71="No coverage survey",MEDIAN(H$68:H$73),H71)   <- as written in I71  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E71*I71   <- as written in J71  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1324385.1
[72] D="40 health districts" [note] | M="HKI, post-event coverage survey report, Cote d'Ivoire round 1 2023 (translation)"
    B:C  entered values: B=2023, C=1
    E  entered values: E=2353955  fmt #,##0
    F,H  entered values: F=0.999, H=0.775  fmt 0%
    G  =F72*E72   <- as written in G72  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=2351601.045
    I  =IF(H72="No coverage survey",MEDIAN(H$68:H$73),H72)   <- as written in I72  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E72*I72   <- as written in J72  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1824315.125
[73] C="Routine" | D="60 health districts" [note] | H="No coverage survey"
    E  entered values: E=2051754  fmt #,##0
    F  entered values: F=0.77  fmt 0%
    G  =F73*E73   <- as written in G73  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1579850.58
    I  =IF(H73="No coverage survey",MEDIAN(H$68:H$73),H73)   <- as written in I73  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.775
    J  =E73*I73   <- as written in J73  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1590109.35
[75] A="Niger" | D="Agadez" | H="No coverage survey" | L="HKI, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=184712  fmt #,##0
    F  entered values: F=0.986  fmt 0%
    G  =E75*F75   <- as written in G75  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=182126.032
    I  =IF(H75="No coverage survey",MEDIAN(H$75:H$96),H75)   <- as written in I75  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E75*I75   <- as written in J75  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=168642.056
[76] D="Dosso" | H="No coverage survey"
    E  entered values: E=814131  fmt #,##0
    F  entered values: F=0.952  fmt 0%
    G  =E76*F76   <- as written in G76  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=775052.712
    I  =IF(H76="No coverage survey",MEDIAN(H$75:H$96),H76)   <- as written in I76  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E76*I76   <- as written in J76  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=743301.603
[77] D="Maradi" | H="No coverage survey"
    E  entered values: E=1345034  fmt #,##0
    F  entered values: F=1.053  fmt 0%
    G  =E77*F77   <- as written in G77  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1416320.802
    I  =IF(H77="No coverage survey",MEDIAN(H$75:H$96),H77)   <- as written in I77  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E77*I77   <- as written in J77  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1228016.042
[78] D="Niamey" | H="No coverage survey"
    E  entered values: E=388645  fmt #,##0
    F  entered values: F=1.093  fmt 0%
    G  =E78*F78   <- as written in G78  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=424788.985
    I  =IF(H78="No coverage survey",MEDIAN(H$75:H$96),H78)   <- as written in I78  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E78*I78   <- as written in J78  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=354832.885
[79] D="Tillabéry" | H="No coverage survey"
    E  entered values: E=1077782  fmt #,##0
    F  entered values: F=0.914  fmt 0%
    G  =E79*F79   <- as written in G79  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=985092.748
    I  =IF(H79="No coverage survey",MEDIAN(H$75:H$96),H79)   <- as written in I79  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E79*I79   <- as written in J79  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=984014.966
[80] D="Zinder" | H="No coverage survey"
    E  entered values: E=1401285  fmt #,##0
    F  entered values: F=1.05  fmt 0%
    G  =E80*F80   <- as written in G80  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1471349.25
    I  =IF(H80="No coverage survey",MEDIAN(H$75:H$96),H80)   <- as written in I80  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E80*I80   <- as written in J80  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1279373.205
[81] D="Agadez" | M="HKI, post-event coverage survey report, Niger round 2 2022 (translation)"
    C  entered values: C=2
    E  entered values: E=184712  fmt #,##0
    F,H  entered values: F=0.79, H=0.913  fmt 0%
    G  =E81*F81   <- as written in G81  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=145922.48
    I  =IF(H81="No coverage survey",MEDIAN(H$75:H$96),H81)   <- as written in I81  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E81*I81   <- as written in J81  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=168642.056
[82] D="Diffa" | H="No coverage survey"
    E  entered values: E=225110  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E82*F82   <- as written in G82  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=200347.9
    I  =IF(H82="No coverage survey",MEDIAN(H$75:H$96),H82)   <- as written in I82  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E82*I82   <- as written in J82  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=205525.43
[83] D="Dosso"
    E  entered values: E=814131  fmt #,##0
    F,H  entered values: F=0.79, H=0.913  fmt 0%
    G  =E83*F83   <- as written in G83  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=643163.49
    I  =IF(H83="No coverage survey",MEDIAN(H$75:H$96),H83)   <- as written in I83  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E83*I83   <- as written in J83  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=743301.603
[84] D="Maradi"
    E  entered values: E=1345034  fmt #,##0
    F,H  entered values: F=0.91, H=0.913  fmt 0%
    G  =E84*F84   <- as written in G84  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1223980.94
    I  =IF(H84="No coverage survey",MEDIAN(H$75:H$96),H84)   <- as written in I84  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E84*I84   <- as written in J84  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1228016.042
[85] D="Niamey"
    E  entered values: E=388645  fmt #,##0
    F,H  entered values: F=0.81, H=0.913  fmt 0%
    G  =E85*F85   <- as written in G85  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=314802.45
    I  =IF(H85="No coverage survey",MEDIAN(H$75:H$96),H85)   <- as written in I85  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E85*I85   <- as written in J85  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=354832.885
[86] D="Tahoua"
    E  entered values: E=1318854  fmt #,##0
    F,H  entered values: F=0.84, H=0.913  fmt 0%
    G  =E86*F86   <- as written in G86  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1107837.36
    I  =IF(H86="No coverage survey",MEDIAN(H$75:H$96),H86)   <- as written in I86  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E86*I86   <- as written in J86  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1204113.702
[87] D="Tillabéry"
    E  entered values: E=1077782  fmt #,##0
    F,H  entered values: F=0.79, H=0.913  fmt 0%
    G  =E87*F87   <- as written in G87  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=851447.78
    I  =IF(H87="No coverage survey",MEDIAN(H$75:H$96),H87)   <- as written in I87  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E87*I87   <- as written in J87  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=984014.966
[88] D="Zinder"
    E  entered values: E=1401285  fmt #,##0
    F,H  entered values: F=0.97, H=0.913  fmt 0%
    G  =E88*F88   <- as written in G88  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1359246.45
    I  =IF(H88="No coverage survey",MEDIAN(H$75:H$96),H88)   <- as written in I88  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E88*I88   <- as written in J88  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1279373.205
[89] D="Agadez" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=173405  fmt #,##0
    F  entered values: F=1.1051  fmt 0%
    G  =E89*F89   <- as written in G89  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=191629.8655
    I  =IF(H89="No coverage survey",MEDIAN(H$75:H$96),H89)   <- as written in I89  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E89*I89   <- as written in J89  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=158318.765
[90] D="Diffa" | H="No coverage survey"
    E  entered values: E=211517  fmt #,##0
    F  entered values: F=1.1863  fmt 0%
    G  =E90*F90   <- as written in G90  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=250922.6171
    I  =IF(H90="No coverage survey",MEDIAN(H$75:H$96),H90)   <- as written in I90  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E90*I90   <- as written in J90  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=193115.021
[91] D="Dosso" | H="No coverage survey"
    E  entered values: E=766338  fmt #,##0
    F  entered values: F=1.0062  fmt 0%
    G  =E91*F91   <- as written in G91  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=771089.2956
    I  =IF(H91="No coverage survey",MEDIAN(H$75:H$96),H91)   <- as written in I91  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E91*I91   <- as written in J91  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=699666.594
[92] D="Maradi" | H="No coverage survey"
    E  entered values: E=1267920  fmt #,##0
    F  entered values: F=1.1239  fmt 0%
    G  =E92*F92   <- as written in G92  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1425015.288
    I  =IF(H92="No coverage survey",MEDIAN(H$75:H$96),H92)   <- as written in I92  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E92*I92   <- as written in J92  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1157610.96
[93] D="Niamey" | H="No coverage survey"
    E  entered values: E=363667  fmt #,##0
    F  entered values: F=1.1903  fmt 0%
    G  =E93*F93   <- as written in G93  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=432872.8301
    I  =IF(H93="No coverage survey",MEDIAN(H$75:H$96),H93)   <- as written in I93  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E93*I93   <- as written in J93  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=332027.971
[94] D="Tahoua" | H="No coverage survey"
    E  entered values: E=1242224  fmt #,##0
    F  entered values: F=1.0284  fmt 0%
    G  =E94*F94   <- as written in G94  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1277503.162
    I  =IF(H94="No coverage survey",MEDIAN(H$75:H$96),H94)   <- as written in I94  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E94*I94   <- as written in J94  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1134150.512
[95] D="Tillabéry" | H="No coverage survey"
    E  entered values: E=1015632  fmt #,##0
    F  entered values: F=1.0067  fmt 0%
    G  =E95*F95   <- as written in G95  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1022436.734
    I  =IF(H95="No coverage survey",MEDIAN(H$75:H$96),H95)   <- as written in I95  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E95*I95   <- as written in J95  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=927272.016
[96] D="Zinder" | H="No coverage survey"
    E  entered values: E=1320938  fmt #,##0
    F  entered values: F=1.0979  fmt 0%
    G  =E96*F96   <- as written in G96  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1450257.83
    I  =IF(H96="No coverage survey",MEDIAN(H$75:H$96),H96)   <- as written in I96  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.913
    J  =E96*I96   <- as written in J96  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1206016.394
[98] A="Kenya" | D="Twenty-four counties" [note] | L="HKI, GiveWell Annual Report: Coverage Data, October 2023" | M="HKI, post-event coverage survey report, Taita-Taveta round 1 2022"
    B:C  entered values: B=2022, C=1
    E  entered values: E=3476491  fmt #,##0
    F,H  entered values: F=1.018, H=0.805  fmt 0%
    G  =E98*F98   <- as written in G98  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=3539067.838
    I  =IF(H98="No coverage survey",MEDIAN(H$98:H$100),H98)   <- as written in I98  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.805
    J  =E98*I98   <- as written in J98  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=2798575.255
[99] D="Twenty-five counties" [note] | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=3644270  fmt #,##0
    F  entered values: F=0.941  fmt 0%
    G  =E99*F99   <- as written in G99  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=3429258.07
    I  =IF(H99="No coverage survey",MEDIAN(H$98:H$100),H99)   <- as written in I99  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.805
    J  =E99*I99   <- as written in J99  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=2933637.35
[100] D="Twenty-five counties" [note] | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=3716143  fmt #,##0
    F  entered values: F=0.918  fmt 0%
    G  =E100*F100   <- as written in G100  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=3411419.274
    I  =IF(H100="No coverage survey",MEDIAN(H$98:H$100),H100)   <- as written in I100  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.805
    J  =E100*I100   <- as written in J100  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=2991495.115
[102] A="Nigeria" | D="Adamawa" | L="HKI, GiveWell Annual Report: Coverage Data, October 2023" | M="HKI, post-event coverage survey report, Nigeria round 1 2022"
    B:C  entered values: B=2022, C=1
    E  entered values: E=900985  fmt #,##0
    F,H  entered values: F=0.96, H=0.96  fmt 0%
    G  =E102*F102   <- as written in G102  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=864945.6
    I  =IF(H102="No coverage survey",MEDIAN(H$102:H$120),H102)   <- as written in I102  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.96
    J  =E102*I102   <- as written in J102  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=864945.6
[103] D="Akwa Ibom" | H="No coverage survey"
    E  entered values: E=1217358  fmt #,##0
    F  entered values: F=0.87  fmt 0%
    G  =E103*F103   <- as written in G103  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1059101.46
    I  =IF(H103="No coverage survey",MEDIAN(H$102:H$120),H103)   <- as written in I103  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E103*I103   <- as written in J103  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1142490.483
[104] D="Benue"
    E  entered values: E=1218716  fmt #,##0
    F,H  entered values: F=0.93, H=0.931  fmt 0%
    G  =E104*F104   <- as written in G104  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1133405.88
    I  =IF(H104="No coverage survey",MEDIAN(H$102:H$120),H104)   <- as written in I104  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.931
    J  =E104*I104   <- as written in J104  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1134624.596
[105] D="Ekiti" | H="No coverage survey"
    E  entered values: E=699275  fmt #,##0
    F  entered values: F=0.9  fmt 0%
    G  =E105*F105   <- as written in G105  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=629347.5
    I  =IF(H105="No coverage survey",MEDIAN(H$102:H$120),H105)   <- as written in I105  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E105*I105   <- as written in J105  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=656269.5875
[106] D="Nasarawa"
    E  entered values: E=1136577  fmt #,##0
    F,H  entered values: F=0.9, H=0.901  fmt 0%
    G  =E106*F106   <- as written in G106  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1022919.3
    I  =IF(H106="No coverage survey",MEDIAN(H$102:H$120),H106)   <- as written in I106  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.901
    J  =E106*I106   <- as written in J106  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1024055.877
[107] D="Taraba" | H="No coverage survey"
    E  entered values: E=648553  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E107*F107   <- as written in G107  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=648553
    I  =IF(H107="No coverage survey",MEDIAN(H$102:H$120),H107)   <- as written in I107  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E107*I107   <- as written in J107  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=608666.9905
[108] D="Adamawa" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=900985  fmt #,##0
    F  entered values: F=0.958  fmt 0%
    G  =E108*F108   <- as written in G108  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=863143.63
    I  =IF(H108="No coverage survey",MEDIAN(H$102:H$120),H108)   <- as written in I108  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E108*I108   <- as written in J108  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=845574.4225
[109] D="Akwa Ibom" | H="No coverage survey"
    E  entered values: E=1217358  fmt #,##0
    F  entered values: F=0.911  fmt 0%
    G  =E109*F109   <- as written in G109  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1109013.138
    I  =IF(H109="No coverage survey",MEDIAN(H$102:H$120),H109)   <- as written in I109  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E109*I109   <- as written in J109  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1142490.483
[110] D="Benue" | H="No coverage survey"
    E  entered values: E=1218716  fmt #,##0
    F  entered values: F=0.949  fmt 0%
    G  =E110*F110   <- as written in G110  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1156561.484
    I  =IF(H110="No coverage survey",MEDIAN(H$102:H$120),H110)   <- as written in I110  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E110*I110   <- as written in J110  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1143764.966
[111] D="Ebonyi" | H="No coverage survey"
    E  entered values: E=608586  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E111*F111   <- as written in G111  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=541641.54
    I  =IF(H111="No coverage survey",MEDIAN(H$102:H$120),H111)   <- as written in I111  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E111*I111   <- as written in J111  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=571157.961
[112] D="Ekiti" | H="No coverage survey"
    E  entered values: E=699275  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E112*F112   <- as written in G112  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=678296.75
    I  =IF(H112="No coverage survey",MEDIAN(H$102:H$120),H112)   <- as written in I112  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E112*I112   <- as written in J112  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=656269.5875
[113] D="Nasarawa" | H="No coverage survey"
    E  entered values: E=1136577  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E113*F113   <- as written in G113  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1068382.38
    I  =IF(H113="No coverage survey",MEDIAN(H$102:H$120),H113)   <- as written in I113  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E113*I113   <- as written in J113  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1066677.515
[114] D="Taraba" | M="HKI, post-event coverage survey report, Nigeria round 2 2022"
    E  entered values: E=648553  fmt #,##0
    F,H  entered values: F=0.93, H=0.946  fmt 0%
    G  =E114*F114   <- as written in G114  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=603154.29
    I  =IF(H114="No coverage survey",MEDIAN(H$102:H$120),H114)   <- as written in I114  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.946
    J  =E114*I114   <- as written in J114  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=613531.138
[115] D="Adamawa" | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=924370  fmt #,##0
    F  entered values: F=0.91  fmt 0%
    G  =E115*F115   <- as written in G115  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=841176.7
    I  =IF(H115="No coverage survey",MEDIAN(H$102:H$120),H115)   <- as written in I115  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E115*I115   <- as written in J115  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=867521.245
[116] D="Benue" | H="No coverage survey"
    E  entered values: E=1255278  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E116*F116   <- as written in G116  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1179961.32
    I  =IF(H116="No coverage survey",MEDIAN(H$102:H$120),H116)   <- as written in I116  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E116*I116   <- as written in J116  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1178078.403
[117] D="Ebonyi" | H="No coverage survey"
    E  entered values: E=625627  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E117*F117   <- as written in G117  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=600601.92
    I  =IF(H117="No coverage survey",MEDIAN(H$102:H$120),H117)   <- as written in I117  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E117*I117   <- as written in J117  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=587150.9395
[118] D="FCT" | H="No coverage survey"
    E  entered values: E=1112840  fmt #,##0
    F  entered values: F=0.81  fmt 0%
    G  =E118*F118   <- as written in G118  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=901400.4
    I  =IF(H118="No coverage survey",MEDIAN(H$102:H$120),H118)   <- as written in I118  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E118*I118   <- as written in J118  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1044400.34
[119] D="Nasarawa" | H="No coverage survey"
    E  entered values: E=1205795  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E119*F119   <- as written in G119  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1073157.55
    I  =IF(H119="No coverage survey",MEDIAN(H$102:H$120),H119)   <- as written in I119  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E119*I119   <- as written in J119  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1131638.608
[120] D="Taraba" | H="No coverage survey"
    E  entered values: E=667361  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =E120*F120   <- as written in G120  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=633992.95
    I  =IF(H120="No coverage survey",MEDIAN(H$102:H$120),H120)   <- as written in I120  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.9385
    J  =E120*I120   <- as written in J120  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=626318.2985
[122] A="Cameroon" | D="Adamaoua" [note] | H="No coverage survey" | L="HKI, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=351632  fmt #,##0
    F  entered values: F=0.9785  fmt 0%
    G  =E122*F122   <- as written in G122  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=344071.912
    I  =IF(H122="No coverage survey",MEDIAN(H$122:H$145),H122)   <- as written in I122  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E122*I122   <- as written in J122  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=262669.104
[123] D="Est" [note] | H="No coverage survey"
    E  entered values: E=317742  fmt #,##0
    F  entered values: F=1.0844  fmt 0%
    G  =E123*F123   <- as written in G123  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=344559.4248
    I  =IF(H123="No coverage survey",MEDIAN(H$122:H$145),H123)   <- as written in I123  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E123*I123   <- as written in J123  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=237353.274
[124] D="Sud" [note] | H="No coverage survey"
    E  entered values: E=125265  fmt #,##0
    F  entered values: F=0.9335  fmt 0%
    G  =E124*F124   <- as written in G124  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=116934.8775
    I  =IF(H124="No coverage survey",MEDIAN(H$122:H$145),H124)   <- as written in I124  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E124*I124   <- as written in J124  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=93572.955
[125] D="Littoral" [note] | M="HKI, post-event coverage survey report, Cameroon round 1 2022 (translation)"
    E  entered values: E=548488  fmt #,##0
    F,H  entered values: F=0.9588, H=0.677  fmt 0%
    G  =E125*F125   <- as written in G125  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=525890.2944
    I  =IF(H125="No coverage survey",MEDIAN(H$122:H$145),H125)   <- as written in I125  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.677
    J  =E125*I125   <- as written in J125  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=371326.376
[126] D="Ouest" [note] | H="No coverage survey"
    E  entered values: E=438293  fmt #,##0
    F  entered values: F=0.9947  fmt 0%
    G  =E126*F126   <- as written in G126  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=435970.0471
    I  =IF(H126="No coverage survey",MEDIAN(H$122:H$145),H126)   <- as written in I126  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E126*I126   <- as written in J126  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=327404.871
[127] D="Centre" [note]
    E  entered values: E=991169  fmt #,##0
    F,H  entered values: F=0.9192, H=0.677  fmt 0%
    G  =E127*F127   <- as written in G127  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=911082.5448
    I  =IF(H127="No coverage survey",MEDIAN(H$122:H$145),H127)   <- as written in I127  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.677
    J  =E127*I127   <- as written in J127  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=671021.413
[128] D="Adamaoua" [note] | M="HKI, post-event coverage survey report, Cameroon round 2 2022 (translation)"
    C  entered values: C=2
    E  entered values: E=351632  fmt #,##0
    F,H  entered values: F=0.91, H=0.817  fmt 0%
    G  =E128*F128   <- as written in G128  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=319985.12
    I  =IF(H128="No coverage survey",MEDIAN(H$122:H$145),H128)   <- as written in I128  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.817
    J  =E128*I128   <- as written in J128  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=287283.344
[129] D="Est" [note] | H="No coverage survey"
    E  entered values: E=317742  fmt #,##0
    F  entered values: F=0.89  fmt 0%
    G  =E129*F129   <- as written in G129  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=282790.38
    I  =IF(H129="No coverage survey",MEDIAN(H$122:H$145),H129)   <- as written in I129  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E129*I129   <- as written in J129  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=237353.274
[130] D="Sud" [note] | H="No coverage survey"
    E  entered values: E=125265  fmt #,##0
    F  entered values: F=1.08  fmt 0%
    G  =E130*F130   <- as written in G130  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=135286.2
    I  =IF(H130="No coverage survey",MEDIAN(H$122:H$145),H130)   <- as written in I130  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E130*I130   <- as written in J130  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=93572.955
[131] D="Littoral" [note] | H="No coverage survey"
    E  entered values: E=548488  fmt #,##0
    F  entered values: F=0.96  fmt 0%
    G  =E131*F131   <- as written in G131  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=526548.48
    I  =IF(H131="No coverage survey",MEDIAN(H$122:H$145),H131)   <- as written in I131  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E131*I131   <- as written in J131  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=409720.536
[132] D="Ouest" [note]
    E  entered values: E=438293  fmt #,##0
    F,H  entered values: F=0.99, H=0.91  fmt 0%
    G  =E132*F132   <- as written in G132  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=433910.07
    I  =IF(H132="No coverage survey",MEDIAN(H$122:H$145),H132)   <- as written in I132  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.91
    J  =E132*I132   <- as written in J132  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=398846.63
[133] D="Centre" [note] | H="No coverage survey"
    E  entered values: E=991169  fmt #,##0
    F  entered values: F=0.84  fmt 0%
    G  =E133*F133   <- as written in G133  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=832581.96
    I  =IF(H133="No coverage survey",MEDIAN(H$122:H$145),H133)   <- as written in I133  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E133*I133   <- as written in J133  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=740403.243
[134] C="Routine" | D="Kaele and Guidiguis (Extreme-Nord)" [note] | M="HKI, post-event coverage survey report, Kaele and Guidiguis health districts 2022 (translation)"
    E  entered values: E=90389  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E134*F134   <- as written in G134  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=88581.22
    H  entered values: H=0.889  fmt 0.0%
    I  =IF(H134="No coverage survey",MEDIAN(H$122:H$145),H134)   <- as written in I134  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.889
    J  =E134*I134   <- as written in J134  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=80355.821
[135] D="Adamaoua" [note] | H="No coverage survey"
    B:C  entered values: B=2023, C=1
    E  entered values: E=402760  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E135*F135   <- as written in G135  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=394704.8
    I  =IF(H135="No coverage survey",MEDIAN(H$122:H$145),H135)   <- as written in I135  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E135*I135   <- as written in J135  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=300861.72
[136] D="Est" [note] | M="HKI, post-event coverage survey report, Cameroon round 1 2023 (translation)"
    E  entered values: E=366491  fmt #,##0
    F  entered values: F=1.08  fmt 0%
    G  =E136*F136   <- as written in G136  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=395810.28
    H  entered values: H=0.947  fmt 0.0%
    I  =IF(H136="No coverage survey",MEDIAN(H$122:H$145),H136)   <- as written in I136  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.947
    J  =E136*I136   <- as written in J136  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=347066.977
[137] D="Extreme-Nord" [note] | H="No coverage survey"
    E  entered values: E=1491328  fmt #,##0
    F  entered values: F=1  fmt 0%
    G  =E137*F137   <- as written in G137  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1491328
    I  =IF(H137="No coverage survey",MEDIAN(H$122:H$145),H137)   <- as written in I137  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E137*I137   <- as written in J137  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1114022.016
[138] D="Nord-Ouest" [note] | H="No coverage survey"
    E  entered values: E=264932  fmt #,##0
    F  entered values: F=0.57  fmt 0%
    G  =E138*F138   <- as written in G138  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=151011.24
    I  =IF(H138="No coverage survey",MEDIAN(H$122:H$145),H138)   <- as written in I138  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E138*I138   <- as written in J138  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=197904.204
[139] D="Centre" [note] | M="HKI, post-event coverage survey report, Cameroon round 1 2023 (translation)"
    E  entered values: E=958963  fmt #,##0
    F  entered values: F=0.94  fmt 0%
    G  =E139*F139   <- as written in G139  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=901425.22
    H  entered values: H=0.601  fmt 0.0%
    I  =IF(H139="No coverage survey",MEDIAN(H$122:H$145),H139)   <- as written in I139  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.601
    J  =E139*I139   <- as written in J139  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=576336.763
[140] D="Littoral" [note]
    E  entered values: E=524189  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E140*F140   <- as written in G140  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=508463.33
    H  entered values: H=0.651  fmt 0.0%
    I  =IF(H140="No coverage survey",MEDIAN(H$122:H$145),H140)   <- as written in I140  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.651
    J  =E140*I140   <- as written in J140  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=341247.039
[141] D="Nord" [note] | H="No coverage survey"
    E  entered values: E=832636  fmt #,##0
    F  entered values: F=1.04  fmt 0%
    G  =E141*F141   <- as written in G141  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=865941.44
    I  =IF(H141="No coverage survey",MEDIAN(H$122:H$145),H141)   <- as written in I141  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E141*I141   <- as written in J141  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=621979.092
[142] D="Ouest" [note] | H="No coverage survey"
    E  entered values: E=462333  fmt #,##0
    F  entered values: F=1.08  fmt 0%
    G  =E142*F142   <- as written in G142  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=499319.64
    I  =IF(H142="No coverage survey",MEDIAN(H$122:H$145),H142)   <- as written in I142  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E142*I142   <- as written in J142  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=345362.751
[143] D="Sud" [note] | H="No coverage survey"
    E  entered values: E=133439  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E143*F143   <- as written in G143  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=129435.83
    I  =IF(H143="No coverage survey",MEDIAN(H$122:H$145),H143)   <- as written in I143  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E143*I143   <- as written in J143  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=99678.933
[144] D="Sud-Ouest" [note] | H="No coverage survey"
    E  entered values: E=259964  fmt #,##0
    F  entered values: F=0.66  fmt 0%
    G  =E144*F144   <- as written in G144  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=171576.24
    I  =IF(H144="No coverage survey",MEDIAN(H$122:H$145),H144)   <- as written in I144  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E144*I144   <- as written in J144  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=194193.108
[145] C="Routine" | D="Kaele and Guidiguis (Extreme-Nord)" [note] | H="No coverage survey"
    E  entered values: E=83292  fmt #,##0
    F  entered values: F=0.21  fmt 0%
    G  =E145*F145   <- as written in G145  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=17491.32
    I  =IF(H145="No coverage survey",MEDIAN(H$122:H$145),H145)   <- as written in I145  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.747
    J  =E145*I145   <- as written in J145  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=62219.124
[147] A="DRC" | D="Kinshasa" | H="No coverage survey" | L="HKI, GiveWell Annual Report: Coverage Data, October 2023"
    B:C  entered values: B=2022, C=1
    E  entered values: E=1745775  fmt #,##0
    F  entered values: F=0.907  fmt 0%
    G  =E147*F147   <- as written in G147  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1583417.925
    I  =IF(H147="No coverage survey",MEDIAN(H$147:H$161),H147)   <- as written in I147  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E147*I147   <- as written in J147  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1590401.025
[148] D="Kongo Central" | H="No coverage survey"
    E  entered values: E=739193  fmt #,##0
    F  entered values: F=1.006  fmt 0%
    G  =E148*F148   <- as written in G148  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=743628.158
    I  =IF(H148="No coverage survey",MEDIAN(H$147:H$161),H148)   <- as written in I148  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E148*I148   <- as written in J148  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=673404.823
[149] D="Kasai Oriental" | M="HKI, post-event coverage survey report, DRC round 1 2022 (translation)"
    E  entered values: E=924543  fmt #,##0
    F  entered values: F=0.987  fmt 0%
    G  =E149*F149   <- as written in G149  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=912523.941
    H  entered values: H=0.911  fmt 0.0%
    I  =IF(H149="No coverage survey",MEDIAN(H$147:H$161),H149)   <- as written in I149  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E149*I149   <- as written in J149  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=842258.673
[150] D="Kinshasa" | H="No coverage survey"
    C  entered values: C=2
    E  entered values: E=1745775  fmt #,##0
    F  entered values: F=0.981  fmt 0%
    G  =E150*F150   <- as written in G150  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1712605.275
    I  =IF(H150="No coverage survey",MEDIAN(H$147:H$161),H150)   <- as written in I150  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E150*I150   <- as written in J150  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1590401.025
[151] D="Kongo Central" | M="HKI, post-event coverage survey report, DRC round 2 2022 (translation)"
    E  entered values: E=739193  fmt #,##0
    F  entered values: F=1.022  fmt 0%
    G  =E151*F151   <- as written in G151  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=755455.246
    H  entered values: H=0.875  fmt 0.0%
    I  =IF(H151="No coverage survey",MEDIAN(H$147:H$161),H151)   <- as written in I151  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.875
    J  =E151*I151   <- as written in J151  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=646793.875
[152] D="Kasai Oriental" | H="No coverage survey"
    E  entered values: E=924543  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E152*F152   <- as written in G152  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=906052.14
    I  =IF(H152="No coverage survey",MEDIAN(H$147:H$161),H152)   <- as written in I152  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E152*I152   <- as written in J152  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=842258.673
[153] D="Kwilu" | H="No coverage survey"
    E  entered values: E=990478  fmt #,##0
    F  entered values: F=1.021  fmt 0%
    G  =E153*F153   <- as written in G153  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1011278.038
    I  =IF(H153="No coverage survey",MEDIAN(H$147:H$161),H153)   <- as written in I153  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E153*I153   <- as written in J153  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=902325.458
[154] D="Kasai" | H="No coverage survey"
    E  entered values: E=855151  fmt #,##0
    F  entered values: F=0.97  fmt 0%
    G  =E154*F154   <- as written in G154  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=829496.47
    I  =IF(H154="No coverage survey",MEDIAN(H$147:H$161),H154)   <- as written in I154  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E154*I154   <- as written in J154  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=779042.561
[155] D="Lomami" | H="No coverage survey"
    E  entered values: E=696391  fmt #,##0
    F  entered values: F=0.983  fmt 0%
    G  =E155*F155   <- as written in G155  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=684552.353
    I  =IF(H155="No coverage survey",MEDIAN(H$147:H$161),H155)   <- as written in I155  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E155*I155   <- as written in J155  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=634412.201
[156] D="Kinshasa" | M="HKI, post-event coverage survey report, DRC round 1 2023 (translation)"
    B:C  entered values: B=2023, C=1
    E  entered values: E=2020328  fmt #,##0
    F  entered values: F=0.978  fmt 0%
    G  =E156*F156   <- as written in G156  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1975880.784
    H  entered values: H=0.717  fmt 0.0%
    I  =IF(H156="No coverage survey",MEDIAN(H$147:H$161),H156)   <- as written in I156  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.717
    J  =E156*I156   <- as written in J156  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=1448575.176
[157] D="Kongo Central" | H="No coverage survey"
    E  entered values: E=784781  fmt #,##0
    F  entered values: F=1.023  fmt 0%
    G  =E157*F157   <- as written in G157  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=802830.963
    I  =IF(H157="No coverage survey",MEDIAN(H$147:H$161),H157)   <- as written in I157  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E157*I157   <- as written in J157  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=714935.491
[158] D="Kasai Oriental" | H="No coverage survey"
    E  entered values: E=985780  fmt #,##0
    F  entered values: F=0.98  fmt 0%
    G  =E158*F158   <- as written in G158  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=966064.4
    I  =IF(H158="No coverage survey",MEDIAN(H$147:H$161),H158)   <- as written in I158  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E158*I158   <- as written in J158  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=898045.58
[159] D="Kwilu"
    E  entered values: E=1051679  fmt #,##0
    F  entered values: F=1.006  fmt 0%
    G  =E159*F159   <- as written in G159  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=1057989.074
    H  entered values: H=0.936  fmt 0.0%
    I  =IF(H159="No coverage survey",MEDIAN(H$147:H$161),H159)   <- as written in I159  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.936
    J  =E159*I159   <- as written in J159  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=984371.544
[160] D="Kasai"
    E  entered values: E=973599  fmt #,##0
    F  entered values: F=0.941  fmt 0%
    G  =E160*F160   <- as written in G160  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=916156.659
    H  entered values: H=0.936  fmt 0.0%
    I  =IF(H160="No coverage survey",MEDIAN(H$147:H$161),H160)   <- as written in I160  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.936
    J  =E160*I160   <- as written in J160  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=911288.664
[161] D="Lomami" | H="No coverage survey"
    E  entered values: E=788600  fmt #,##0
    F  entered values: F=1.019  fmt 0%
    G  =E161*F161   <- as written in G161  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=803583.4
    I  =IF(H161="No coverage survey",MEDIAN(H$147:H$161),H161)   <- as written in I161  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.911
    J  =E161*I161   <- as written in J161  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=718414.6
[163]
    H  =IF(NOT(ISTEXT(H2:H161)),AVERAGE(H2:H161))   <- as written in H163  fmt 0.00%
        values: H=0.8120588235
```
