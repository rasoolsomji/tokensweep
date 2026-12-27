# Malaria simple model

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="For more information on how and why we developed the simple cost of illness averted (COIA) model, and how to use it, see this write-up."
[3] B="Simple model: units of value from cost of illness averted, per DALY averted"
[5] C="Against Malaria Foundation (AMF) geographies"
[6] C="DRC" | D="Guinea" | E="Togo" | F="Uganda" | G="Nigeria (PMI states)" | H="Nigeria (Global Fund states)" | I="Chad" | J="Mean"
[7] B="Total units of value from costs averted, per $100,000 to AMF"
    C:I  ='Malaria full model'!C57   <- as written in C7  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1193.838571, D=1256.044783, E=1584.717936, F=1983.424375, G=1426.883736, H=1426.883736, I=747.985383
    J  =AVERAGE(C7:I7)   <- as written in J7  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=1374.254074
[8] B="Coverage-years per $100,000 donation"
    C:I  ='Malaria full model'!C44   <- as written in C8  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=123423.42, D=161417.11, E=158323.85, F=142384.91, G=140247.48, H=140247.48, I=161417.11
    J  =AVERAGE(C8:I8)   <- as written in J8  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=146780.1943
[9] B="Malaria DALYs per 100,000 people"
    C:I  ='Malaria full model'!C6   <- as written in C9  (pattern 1 of 2 in this row)  fmt 0
        values: C=5485.589, D=7017.713, E=4283.32, F=4641.883, G=6027.553, H=6027.553, I=3258.957
    J  =AVERAGE(C9:I9)   <- as written in J9  (pattern 2 of 2 in this row)  fmt 0
        values: J=5248.938286
[10] B="Malaria DALYs per AMF cohort"
    C:I  =(C9/100000)*C8   <- as written in C10  (pattern 1 of 2 in this row)  fmt 0
        values: C=6770.501551, D=11327.78951, E=6781.517132, F=6609.340932, G=8453.491188, H=8453.491188, I=5260.514206
    J  =AVERAGE(C10:I10)   <- as written in J10  (pattern 2 of 2 in this row)  fmt 0
        values: J=7665.235101
[11] B="Reduction in malaria DALYs due to intervention"
    C:I  ='Malaria full model'!C15   <- as written in C11  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.34, D=0.24, E=0.24, F=0.31, G=0.31, H=0.31, I=0.26
    J  =AVERAGE(C11:I11)   <- as written in J11  (pattern 2 of 2 in this row)  fmt 0%
        values: J=0.2871428571
[12] B="Multiplier for non-malarial illness averted due to intervention" [note]
    C:I  entered values: C=1.5, D=1.5, E=1.5, F=1.5, G=1.5, H=1.5, I=1.5
    J  =AVERAGE(C12:I12)   <- as written in J12
        values: J=1.5
[13] B="DALYs averted per $100,000 to AMF"
    C:I  =C10*C11*C12   <- as written in C13  (pattern 1 of 2 in this row)  fmt 0
        values: C=3452.955791, D=4078.004225, E=2441.346167, F=3073.343533, G=3930.873402, H=3930.873402, I=2051.60054
    J  =AVERAGE(C13:I13)   <- as written in J13  (pattern 2 of 2 in this row)  fmt 0
        values: J=3279.856723
[14] B="Units of value from costs averted, per DALY averted"
    C:I  =C7/C13   <- as written in C14  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.345743949, D=0.3080047773, E=0.6491164412, F=0.6453637067, G=0.3629940702, H=0.3629940702, I=0.3645862673
    J  =AVERAGE(C14:I14)   <- as written in J14  (pattern 2 of 2 in this row)  fmt 0.00
        values: J=0.4341147546
[17] B="Validation of simple model"
[19] B="First, we estimate units of value from costs averted for AMF and MC using the simple model (units of value per DALY averted). Then we compare that with the output of the full model to see how close the simple model comes for 1) the intervention average, and 2) within-intervention differences by location."
[21] C="Against Malaria Foundation (AMF) geographies (targeting all ages)" | J="Malaria Consortium (MC) geographies (targeting children under 5)"
[22] C="DRC" | D="Guinea" | E="Togo" | F="Uganda" | G="Nigeria (PMI states)" | H="Nigeria (Global Fund states)" | I="Chad" | J="Burkina Faso" | K="Nigeria" | L="Togo" | M="Chad" | N="FCT, Nigeria" | O="Oyo, Nigeria" | P="Mozambique" | Q="AMF mean" | R="MC mean"
[23] B="Malaria DALYs per 100,000 people in targeted population"
    C:I  ='Malaria full model'!C6   <- as written in C23  (pattern 1 of 4 in this row)  fmt 0
        values: C=5485.589, D=7017.713, E=4283.32, F=4641.883, G=6027.553, H=6027.553, I=3258.957
    J:P  ='Malaria full model'!J7   <- as written in J23  (pattern 2 of 4 in this row)  fmt 0
        values: J=35938.63, K=25206.53, L=15261.27, M=12008.83, N=25206.53, O=25206.53, P=15866.4
    Q  =average(C23:I23)   <- as written in Q23  (pattern 3 of 4 in this row)  fmt 0
        values: Q=5248.938286
    R  =average(J23:P23)   <- as written in R23  (pattern 4 of 4 in this row)  fmt 0
        values: R=22099.24571
[24] B="Beneficiary-years per $100,000 donation"
    C:P  ='Malaria full model'!C44   <- as written in C24  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=123423.42, D=161417.11, E=158323.85, F=142384.91, G=140247.48, H=140247.48, I=161417.11, J=17632, K=14899, L=16925, M=13969, N=12680, O=12680, P=13969
    Q  =average(C24:I24)   <- as written in Q24  (pattern 2 of 3 in this row)  fmt #,##0
        values: Q=146780.1943
    R  =average(J24:P24)   <- as written in R24  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=14679.14286
[25] B="Adjusted reduction in malaria DALYs due to intervention"
    C:P  ='Malaria full model'!C15   <- as written in C25  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.34, D=0.24, E=0.24, F=0.31, G=0.31, H=0.31, I=0.26, J=0.5895022053, K=0.5881658354, L=0.6562266667, M=0.5889545455, N=0.608822314, O=0.6086664118, P=0.4227066161
    Q  =average(C25:I25)   <- as written in Q25  (pattern 2 of 3 in this row)  fmt 0%
        values: Q=0.2871428571
    R  =average(J25:P25)   <- as written in R25  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.5804349421
[26] B="Malaria DALYs averted"
    C:P  =(C23/100000)*C24*C25   <- as written in C26  (pattern 1 of 3 in this row)  fmt 0
        values: C=2301.970527, D=2718.669483, E=1627.564112, F=2048.895689, G=2620.582268, H=2620.582268, I=1367.733693, J=3735.498177, K=2208.86909, L=1695.013759, M=987.9791789, N=1945.910577, O=1945.412284, P=936.8773974
    Q  =average(C26:I26)   <- as written in Q26  (pattern 2 of 3 in this row)  fmt 0
        values: Q=2186.571149
    R  =average(J26:P26)   <- as written in R26  (pattern 3 of 3 in this row)  fmt 0
        values: R=1922.222923
[27] B="Multiplier for non-malarial illness averted due to intervention" [note]
    C:P  ='Malaria full model'!C28   <- as written in C27  (pattern 1 of 3 in this row)  fmt 0.0
        values: C=1.5, D=1.5, E=1.5, F=1.5, G=1.5, H=1.5, I=1.5, J=1.5, K=1.5, L=1.5, M=1.5, N=1.5, O=1.5, P=1.5
    Q  =average(C27:I27)   <- as written in Q27  (pattern 2 of 3 in this row)  fmt 0.0
        values: Q=1.5
    R  =average(J27:P27)   <- as written in R27  (pattern 3 of 3 in this row)  fmt 0.0
        values: R=1.5
[28] B="Total DALYs averted"
    C:P  =C26*C27   <- as written in C28  (pattern 1 of 3 in this row)  fmt 0
        values: C=3452.955791, D=4078.004225, E=2441.346167, F=3073.343533, G=3930.873402, H=3930.873402, I=2051.60054, J=5603.247266, K=3313.303635, L=2542.520638, M=1481.968768, N=2918.865865, O=2918.118426, P=1405.316096
    Q  =average(C28:I28)   <- as written in Q28  (pattern 2 of 3 in this row)  fmt 0
        values: Q=3279.856723
    R  =average(J28:P28)   <- as written in R28  (pattern 3 of 3 in this row)  fmt 0
        values: R=2883.334385
[29] B="Units of value from costs averted, per DALY averted (AMF)"
    C:P  =$J14   <- as written in C29  (pattern 1 of 3 in this row)  fmt 0.00
        values: C=0.4341147546, D=0.4341147546, E=0.4341147546, F=0.4341147546, G=0.4341147546, H=0.4341147546, I=0.4341147546, J=0.4341147546, K=0.4341147546, L=0.4341147546, M=0.4341147546, N=0.4341147546, O=0.4341147546, P=0.4341147546
    Q  =average(C29:I29)   <- as written in Q29  (pattern 2 of 3 in this row)  fmt 0.00
        values: Q=0.4341147546
    R  =average(J29:P29)   <- as written in R29  (pattern 3 of 3 in this row)  fmt 0.00
        values: R=0.4341147546
[30] B="Units of value from costs averted, per $100,000 donation"
    C:P  =C28*C29   <- as written in C30  (pattern 1 of 3 in this row)  fmt 0
        values: C=1498.979056, D=1770.321803, E=1059.824392, F=1334.183774, G=1706.450142, H=1706.450142, I=890.6300649, J=2432.452312, K=1438.353995, L=1103.745723, M=643.3445082, N=1267.122739, O=1266.798264, P=610.0684521
    Q  =average(C30:I30)   <- as written in Q30  (pattern 2 of 3 in this row)  fmt 0
        values: Q=1423.834196
    R  =average(J30:P30)   <- as written in R30  (pattern 3 of 3 in this row)  fmt 0
        values: R=1251.697999
[33] B="Model performance for estimating the intervention average" [note]
[34] B="AMF mean, full model"
    C  ='Malaria full model'!Q57   <- as written in C34  fmt #,##0
        values: C=1374.254074
[35] B="AMF mean, simple model"
    C  =Q30   <- as written in C35  fmt #,##0
        values: C=1423.834196
[36] B="AMF ratio"
    C  =C35/C34   <- as written in C36  fmt 0.00
        values: C=1.036077843
[38] B="MC mean, full model"
    C  ='Malaria full model'!R57   <- as written in C38  fmt #,##0
        values: C=1156.446259
[39] B="MC mean, simple model"
    C  =R30   <- as written in C39  fmt 0
        values: C=1251.697999
[40] B="MC ratio"
    C  =C39/C38   <- as written in C40  fmt 0.00
        values: C=1.082365902
[43] B="Model performance for estimating between-location differences within an intervention" [note]
[44] C="Full model" | D="Simple model"
[45] B="DRC (AMF)"
    C  ='Malaria full model'!$C$57   <- as written in C45  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1193.838571
    D  =$C$30   <- as written in D45  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1498.979056
[46] B="Guinea (AMF)"
    C  ='Malaria full model'!$D$57   <- as written in C46  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1256.044783
    D  =$D$30   <- as written in D46  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1770.321803
[47] B="Togo (AMF)"
    C  ='Malaria full model'!$E$57   <- as written in C47  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1584.717936
    D  =$E$30   <- as written in D47  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1059.824392
[48] B="Uganda (AMF)"
    C  ='Malaria full model'!$F$57   <- as written in C48  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1983.424375
    D  =$F$30   <- as written in D48  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1334.183774
[49] B="Nigeria (PMI states) (AMF)"
    C  ='Malaria full model'!$G$57   <- as written in C49  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1426.883736
    D  =$G$30   <- as written in D49  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1706.450142
[50] B="Nigeria (Global Fund states) (AMF)"
    C  ='Malaria full model'!$H$57   <- as written in C50  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1426.883736
    D  =$H$30   <- as written in D50  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1706.450142
[51] B="Chad (AMF)"
    C  ='Malaria full model'!$I$57   <- as written in C51  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=747.985383
    D  =$I$30   <- as written in D51  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=890.6300649
[52] B="Burkina Faso (MC)"
    C  ='Malaria full model'!$J$57   <- as written in C52  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1914.203863
    D  =$J$30   <- as written in D52  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2432.452312
[53] B="Nigeria (MC)"
    C  ='Malaria full model'!$K$57   <- as written in C53  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1202.521944
    D  =$K$30   <- as written in D53  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1438.353995
[54] B="Togo (MC)"
    C  ='Malaria full model'!$L$57   <- as written in C54  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1650.304379
    D  =$L$30   <- as written in D54  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1103.745723
[55] B="Chad (MC)"
    C  ='Malaria full model'!$M$57   <- as written in C55  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=320.9918327
    D  =$M$30   <- as written in D55  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=643.3445082
[56] B="FCT, Nigeria (MC)"
    C  ='Malaria full model'!$N$57   <- as written in C56  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1059.351481
    D  =$N$30   <- as written in D56  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1267.122739
[57] B="Oyo, Nigeria (MC)"
    C  ='Malaria full model'!$O$57   <- as written in C57  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1059.080318
    D  =$O$30   <- as written in D57  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1266.798264
[58] B="Mozambique (MC)"
    C  ='Malaria full model'!$P$57   <- as written in C58  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=888.6699956
    D  =$P$30   <- as written in D58  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=610.0684521
```
