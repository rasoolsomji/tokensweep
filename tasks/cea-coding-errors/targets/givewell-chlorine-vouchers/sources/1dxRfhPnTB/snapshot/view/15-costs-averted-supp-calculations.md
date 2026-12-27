# Costs averted supp calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Kenya under-5 annual diarrhea incidence"
[3] A="Kenya DSW Counties" | B="Children <5 per household" [note] | C="Households per dispenser" [note] | D="# of dispensers" [note] | E="Children <5 served" | F="U5 diarrhea prevalence" [note] | G="U5 diarrhea annual incidence" [note]
[4] A="Bungoma"
    B  entered values: B=0.7
    C  entered values: C=29.09  fmt 0.00
    D  entered values: D=1351  fmt #,##0
    E  =B4*C4*D4   <- as written in E4  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=27510.413
    F  entered values: F=0.195  fmt 0.0%
    G  =(F4*365)/(14+D$52-1)   <- as written in G4  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=3.943388073
[5] A="Busia"
    B  entered values: B=0.73
    C  entered values: C=22.73  fmt 0.00
    D  entered values: D=3021  fmt #,##0
    E  =B5*C5*D5   <- as written in E5  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=50127.1509
    F  entered values: F=0.182  fmt 0.0%
    G  =(F5*365)/(14+D$52-1)   <- as written in G5  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=3.680495534
[6] A="Homa Bay"
    B  entered values: B=0.58
    C  entered values: C=21.83  fmt 0.00
    D  entered values: D=1511  fmt #,##0
    E  =B6*C6*D6   <- as written in E6  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=19131.3754
    F  entered values: F=0.235  fmt 0.0%
    G  =(F6*365)/(14+D$52-1)   <- as written in G6  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=4.75228819
[7] A="Kakamega"
    B  entered values: B=0.6
    C  entered values: C=24.99  fmt 0.00
    D  entered values: D=4058  fmt #,##0
    E  =B7*C7*D7   <- as written in E7  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=60845.652
    F  entered values: F=0.208  fmt 0.0%
    G  =(F7*365)/(14+D$52-1)   <- as written in G7  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=4.206280611
[8] A="Migori"
    B  entered values: B=0.64
    C  entered values: C=21.74  fmt 0.00
    D  entered values: D=2359  fmt #,##0
    E  =B8*C8*D8   <- as written in E8  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=32822.1824
    F  entered values: F=0.279  fmt 0.0%
    G  =(F8*365)/(14+D$52-1)   <- as written in G8  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=5.642078319
[9] A="Siaya"
    B  entered values: B=0.61
    C  entered values: C=22.87  fmt 0.00
    D  entered values: D=2876  fmt #,##0
    E  =B9*C9*D9   <- as written in E9  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=40122.2132
    F  entered values: F=0.141  fmt 0.0%
    G  =(F9*365)/(14+D$52-1)   <- as written in G9  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=2.851372914
[10] A="Trans Nzoia"
    B  entered values: B=0.79
    C  entered values: C=15.5  fmt 0.00
    D  entered values: D=1079  fmt #,##0
    E  =B10*C10*D10   <- as written in E10  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=13212.355
    F  entered values: F=0.149  fmt 0.0%
    G  =(F10*365)/(14+D$52-1)   <- as written in G10  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=3.013152938
[11] A="Uasin Gishu"
    B,D  entered values: B=0.81, D=374
    C  entered values: C=17.21  fmt 0.00
    E  =B11*C11*D11   <- as written in E11  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=5213.5974
    F  entered values: F=0.093  fmt 0.0%
    G  =(F11*365)/(14+D$52-1)   <- as written in G11  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=1.880692773
[12] A="Vihiga"
    B  entered values: B=0.56
    C  entered values: C=23.59  fmt 0.00
    D  entered values: D=1125  fmt #,##0
    E  =B12*C12*D12   <- as written in E12  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=14861.7
    F  entered values: F=0.236  fmt 0.0%
    G  =(F12*365)/(14+D$52-1)   <- as written in G12  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=4.772510693
[13] A="Population-weighted average"
    F  =AVERAGE.WEIGHTED(F4:F12,E4:E12)   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.1986567977
    G  =AVERAGE.WEIGHTED(G4:G12,E4:E12)   <- Google-only formula recovered from the export wrapper, as in G13; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=4.017337674
[14] A="Adjusted for time trend"
    G  =G13*B62   <- as written in G14  fmt 0.0
        values: G=3.81877389
[17] A="Uganda under-5 annual diarrhea incidence"
[19] A="Uganda DSW Districts" | B="Children <5 per household" [note] | C="Households per dispenser" [note] | D="# of dispensers" [note] | E="Children <5 served" | F="U5 diarrhea prevalence" [note] | G="Corresponding region" [note] | H="U5 diarrhea annual incidence" [note]
[20] A="Budaka" | G="Bukedi"
    B:C  entered values: B=0.95, C=41.42
    D  entered values: D=414  fmt 0
    E  =B20*C20*D20   <- as written in E20  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=16290.486
    F  entered values: F=0.179  fmt 0.0%
    H  =(F20*365)/(14+D$52-1)   <- as written in H20  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=3.619828026
[21] A="Butaleja" | G="Bukedi"
    B:C  entered values: B=0.98, C=58.84
    D  entered values: D=379  fmt 0
    E  =B21*C21*D21   <- as written in E21  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=21854.3528
    F  entered values: F=0.179  fmt 0.0%
    H  =(F21*365)/(14+D$52-1)   <- as written in H21  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=3.619828026
[22] A="Butebo" | G="Bukedi"
    B:C  entered values: B=0.59, C=56.06
    D  entered values: D=310  fmt 0
    E  =B22*C22*D22   <- as written in E22  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=10253.374
    F  entered values: F=0.179  fmt 0.0%
    H  =(F22*365)/(14+D$52-1)   <- as written in H22  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=3.619828026
[23] A="Kibuku" | G="Bukedi"
    B:C  entered values: B=1.03, C=42.92
    D  entered values: D=357  fmt 0
    E  =B23*C23*D23   <- as written in E23  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=15782.1132
    F  entered values: F=0.179  fmt 0.0%
    H  =(F23*365)/(14+D$52-1)   <- as written in H23  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=3.619828026
[24] A="Manafwa" | G="Bugisu"
    B  entered values: B=0.69
    C  entered values: C=46.3  fmt 0.00
    D  entered values: D=384  fmt 0
    E  =B24*C24*D24   <- as written in E24  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=12267.648
    F  entered values: F=0.143  fmt 0.0%
    H  =(F24*365)/(14+D$52-1)   <- as written in H24  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=2.89181792
[25] A="Mbale" | G="Bugisu"
    B:C  entered values: B=0.75, C=35.92
    D  entered values: D=862  fmt 0
    E  =B25*C25*D25   <- as written in E25  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=23222.28
    F  entered values: F=0.143  fmt 0.0%
    H  =(F25*365)/(14+D$52-1)   <- as written in H25  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=2.89181792
[26] A="Namisindwa" | G="Bugisu"
    B:C  entered values: B=0.65, C=47.84
    D  entered values: D=555  fmt 0
    E  =B26*C26*D26   <- as written in E26  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=17258.28
    F  entered values: F=0.143  fmt 0.0%
    H  =(F26*365)/(14+D$52-1)   <- as written in H26  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=2.89181792
[27] A="Namutumba" | G="Busoga"
    B:C  entered values: B=0.93, C=54.57
    D  entered values: D=407  fmt 0
    E  =B27*C27*D27   <- as written in E27  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=20655.2907
    F  entered values: F=0.273  fmt 0.0%
    H  =(F27*365)/(14+D$52-1)   <- as written in H27  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=5.520743302
[28] A="Pallisa" | G="Bukedi"
    B:C  entered values: B=0.58, C=61.69
    D  entered values: D=422  fmt 0
    E  =B28*C28*D28   <- as written in E28  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=15099.2444
    F  entered values: F=0.179  fmt 0.0%
    H  =(F28*365)/(14+D$52-1)   <- as written in H28  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=3.619828026
[29] A="Sironko" | G="Bugisu"
    B:C  entered values: B=0.82, C=24.16
    D  entered values: D=734  fmt 0
    E  =B29*C29*D29   <- as written in E29  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=14541.4208
    F  entered values: F=0.143  fmt 0.0%
    H  =(F29*365)/(14+D$52-1)   <- as written in H29  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=2.89181792
[30] A="Tororo" | G="Bukedi"
    B:C  entered values: B=0.82, C=46.55
    D  entered values: D=565  fmt 0
    E  =B30*C30*D30   <- as written in E30  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=21566.615
    F  entered values: F=0.179  fmt 0.0%
    H  =(F30*365)/(14+D$52-1)   <- as written in H30  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=3.619828026
[31] A="Population-weighted average"
    F  =sumproduct(E20:E30,F20:F30)/SUM(E20:E30)   <- as written in F31  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.1764531146
    H  =AVERAGE.WEIGHTED(H20:H30,E20:E30)   <- Google-only formula recovered from the export wrapper, as in H31; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=3.568323628
[32] A="Adjusted for time trend"
    H  =H31*B63   <- as written in H32  fmt 0.0
        values: H=3.460366952
[35] A="Malawi under-5 annual diarrhea incidence"
[37] A="Malawi DSW health clusters" | B="Children <5 per household" [note] | C="Households per dispenser" [note] | D="# of dispensers" [note] | E="Children <5 served" | F="U5 diarrhea prevalence" [note] | G="Corresponding region" [note] | H="U5 diarrhea annual incidence" [note]
[38] A="Chingale" | G="Southern"
    B:C  entered values: B=0.57, C=48.72
    D  entered values: D=509  fmt 0
    E  =B38*C38*D38   <- as written in E38  (pattern 1 of 2 in this row)  fmt 0
        values: E=14135.1336
    F  entered values: F=0.204  fmt 0.0%
    H  =(F38*365)/(14+D$52-1)   <- as written in H38  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=4.125390599
[39] A="Zomba City" | G="Southern"
    B:C  entered values: B=0.56, C=34.04
    D  entered values: D=229  fmt 0
    E  =B39*C39*D39   <- as written in E39  (pattern 1 of 2 in this row)  fmt 0
        values: E=4365.2896
    F  entered values: F=0.204  fmt 0.0%
    H  =(F39*365)/(14+D$52-1)   <- as written in H39  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=4.125390599
[40] A="Domasi" | G="Southern"
    B:C  entered values: B=0.7, C=23.03
    D  entered values: D=717  fmt 0
    E  =B40*C40*D40   <- as written in E40  (pattern 1 of 2 in this row)  fmt 0
        values: E=11558.757
    F  entered values: F=0.204  fmt 0.0%
    H  =(F40*365)/(14+D$52-1)   <- as written in H40  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=4.125390599
[41] A="Likangala" | G="Southern"
    B:C  entered values: B=0.67, C=49.09
    D  entered values: D=668  fmt 0
    E  =B41*C41*D41   <- as written in E41  (pattern 1 of 2 in this row)  fmt 0
        values: E=21970.7204
    F  entered values: F=0.204  fmt 0.0%
    H  =(F41*365)/(14+D$52-1)   <- as written in H41  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=4.125390599
[42] A="Matawale" | G="Southern"
    B:C  entered values: B=0.65, C=26.32
    D  entered values: D=223  fmt 0
    E  =B42*C42*D42   <- as written in E42  (pattern 1 of 2 in this row)  fmt 0
        values: E=3815.084
    F  entered values: F=0.204  fmt 0.0%
    H  =(F42*365)/(14+D$52-1)   <- as written in H42  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=4.125390599
[43] A="Mayaka" | G="Southern"
    B  entered values: B=0.64
    C  entered values: C=47.2  fmt 0.00
    D  entered values: D=738  fmt 0
    E  =B43*C43*D43   <- as written in E43  (pattern 1 of 2 in this row)  fmt 0
        values: E=22293.504
    F  entered values: F=0.204  fmt 0.0%
    H  =(F43*365)/(14+D$52-1)   <- as written in H43  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=4.125390599
[44] A="Thondwe" | G="Southern"
    B:C  entered values: B=0.56, C=37.85
    D  entered values: D=659  fmt 0
    E  =B44*C44*D44   <- as written in E44  (pattern 1 of 2 in this row)  fmt 0
        values: E=13968.164
    F  entered values: F=0.204  fmt 0.0%
    H  =(F44*365)/(14+D$52-1)   <- as written in H44  (pattern 2 of 2 in this row)  fmt 0.0
        values: H=4.125390599
[45] A="Population-weighted average"
    F  =sumproduct(E38:E44,F38:F44)/SUM(E38:E44)   <- as written in F45  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.204
    H  =AVERAGE.WEIGHTED(H38:H44,E38:E44)   <- Google-only formula recovered from the export wrapper, as in H45; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=4.125390599
[46] A="Adjusted for time trend"
    H  =H45*B64   <- as written in H46  fmt 0.0
        values: H=3.980509156
[49] A="Diarrhea case duration"
[51] A="Diarrhea case duration data from Lamberti et al. 2012" [note] | B="% of cases" | C="Duration (days)" | D="Mean duration (days)"
[52] A="Severity"
    D  =AVERAGE.WEIGHTED(C53:C55,B53:B55)   <- Google-only formula recovered from the export wrapper, as in D52; the stored result is all the export keeps  fmt 0.0
        values: D=5.0492
[53] A="Mild"
    B:C  entered values: B=0.648, C=4.3
[54] A="Moderate"
    B:C  entered values: B=0.347, C=6.4
[55] A="Severe"
    B:C  entered values: B=0.005, C=8.4
[58] A="Adjustment for time trend in diarrhea incidence" [note]
[60] A="Slope of change in diarrhea incidence in sub-Saharan Africa, 1999-2019"
    B  =SLOPE(H91:H,G91:G)   <- as written in B60  fmt 0
        values: B=-2082.016878
[61] A="Intercept of change in diarrhea incidence in sub-Saharan Africa, 1999-2019"
    B  =INTERCEPT(H91:H,G91:G)   <- as written in B61  fmt 0
        values: B=4403798.568
[62] A="Adjustment for diarrhea incidence change, 2014-2019"
    B  =(B$60*2019+B$61)/(B$60*2014+B$61)   <- as written in B62  fmt 0.00
        values: B=0.9505732899
[63] A="Adjustment for diarrhea incidence change, 2016-2019"
    B  =(B$60*2019+B$61)/(B$60*2016+B$61)   <- as written in B63  fmt 0.00
        values: B=0.9697458283
[64] A="Adjustment for diarrhea incidence change, 2015.5-2019"
    B  =(B$60*2019+B$61)/(B$60*2015.5+B$61)   <- as written in B64  fmt 0.00
        values: B=0.9648805513
[69] A="Cost of diarrhea illness averted" | B="Kenya ILC" | C="Kenya DSW" | D="Uganda DSW" | E="Malawi DSW"
[70] A="% of children under 5 with diarrhea who seek care"
    B:E  entered values: B=0.576, C=0.576, D=0.705, E=0.658  fmt 0.0%
[71] A="% of total diarrhea cases that receive inpatient care"
    B:E  =$C85   <- as written in B71  fmt 0.0%
        values: B=0.05825, C=0.05825, D=0.05825, E=0.05825
[72] A="% of total diarrhea cases that receive outpatient care"
    B:E  =B70-B71   <- as written in B72  fmt 0.0%
        values: B=0.51775, C=0.51775, D=0.64675, E=0.59975
[73] A="Cost per inpatient episode (direct + indirect)" [note]
    B:E  entered values: B=116.59, C=116.59, D=44.23, E=44.23  fmt "$"#,##0.00
[74] A="Cost per outpatient episode (direct + indirect)" [note]
    B:E  entered values: B=32.58, C=32.58, D=13.94, E=13.94  fmt "$"#,##0.00
[75] A="Annual cost of diarrhea illness, per under 5"
    B  =($B$71*$B$73+$B$72*$B$74)*$G$13   <- as written in B75  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=95.04885352
    C  =(B$71*B$73+B$72*B$74)*G$13   <- as written in C75  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: C=95.04885352
    D  =(D71*D73+D72*D74)*H31   <- as written in D75  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: D=41.36433756
    E  =(E71*E73+E72*E74)*H45   <- as written in E75  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: E=45.11903601
[76] A="Annual cost of diarrhea illness averted, per under-5"
    B  =B75*'ILC Kenya'!B33   <- as written in B76  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=15.9491464
    C:E  =C75*DSW!B33   <- as written in C76  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=8.149982753, D=5.700287798, E=8.053742402
[80] A="Publication" [note] | B="Location" | C="Percent of under-5 diarrhea cases that are hospitalized"
[81] A="Burton et al. 2011" | B="Rural Kenya"
    C  entered values: C=0.016  fmt 0.0%
[82] A="Page et al. 2011" | B="Rural Niger"
    C  entered values: C=0.082  fmt 0.0%
[83] A="Breiman et al. 2011" | B="Urban Kenya"
    C  entered values: C=0.068  fmt 0.0%
[84] A="Omore et al. 2013" | B="Western Kenya"
    C  entered values: C=0.067  fmt 0.0%
[85] A="Mean"
    C  =AVERAGE(C81:C84)   <- as written in C85  fmt 0.0%
        values: C=0.05825
[88] A="GBD diarrhea incidence data for time trend" [note]
[90] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[91] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=1999, H=241550.4959, I=269280.3296, J=209228.0228
[92] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2000, H=241321.7454, I=268834.8913, J=208998.2709
[93] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2001, H=240100.8409, I=267282.8982, J=208623.738
[94] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2002, H=237543.6767, I=264589.7224, J=207125.3986
[95] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2003, H=234355.0956, I=261206.0578, J=205233.8388
[96] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2004, H=231257.891, I=257276.2517, J=202825.0396
[97] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2005, H=228996.6726, I=254446.7819, J=200741.5247
[98] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2006, H=226951.6108, I=252480.5577, J=198647.1074
[99] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2007, H=224289.5609, I=250130.0362, J=195958.4389
[100] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2008, H=221433.3508, I=247354.9469, J=193145.0592
[101] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2009, H=218784.0473, I=245089.438, J=190715.035
[102] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2010, H=216744.3659, I=243704.0686, J=188515.4814
[103] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2011, H=215119.598, I=242160.5927, J=186232.3758
[104] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2012, H=213464.7349, I=240967.4547, J=184167.6973
[105] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2013, H=211821.8229, I=239908.614, J=182036.0123
[106] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2014, H=210257.1678, I=239119.3626, J=179760.6807
[107] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2015, H=208833.4469, I=238472.2253, J=177732.8128
[108] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2016, H=206047.1246, I=237068.3316, J=173736.4531
[109] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2017, H=203636.532, I=237772.5471, J=169724.4091
[110] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2018, H=203740.2223, I=238683.6469, J=169097.2843
[111] A="Incidence" | B="Sub-Saharan Africa" | C="Both" | D="Under 5" | E="Diarrheal diseases" | F="Rate"
    G:J  entered values: G=2019, H=205309.8452, I=241138.054, J=169144.5276
```
