# RCT evidence on net effectivene

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Evidence on next-generation nets"
[2] C="Time since distribution (points differ across studies; see cell notes for details)"
[3] B="Trial" | C="0-6 mos" | D="7-12 mos" | E="13-18 mos" | F="19-24 mos" | G="25-30mos" | H="31-36mos"
[4] B="(Protopopoff et al. 2018, Protopopoff et al 2023) - Muleba, Tanzania, 2015 distribution" [note]
[5] B="Control group malaria prevalence (standard LLINs), ITT"
    C:F  entered values: C=0.55, D=0.55, E=0.53, F=0.68
    G:H  entered values: G=0.827, H=0.648  fmt 0.00
[6] B="Odds ratio for malaria risk, PBO vs. standard LLINs, ITT"
    C:H  entered values: C=0.68, D=0.37, E=0.47, F=0.4, G=0.45, H=0.52
[7] B="Relative risk of malaria, PBO vs. standard LLINs, ITT" [note]
    C:H  =C6/((1-C5)+(C5*C6))   <- as written in C7  fmt 0.00
        values: C=0.8252427184, D=0.5661820964, E=0.6535947712, F=0.6756756757, G=0.8254608823, H=0.7547607989
[8] B="Usage (study nets, roughly eyeballed average across groups from Fig. 2 of Protopopoff et al 2023)"
    C:H  entered values: C=0.72, D=0.72, E=0.6, F=0.5, G=0.5, H=0.33  fmt 0%
[9] B="Reduction in malaria prevalence for PBO group, "treatment-on-treated (TOT)"" [note]
    C:H  =(1-C7)/C8   <- as written in C9  fmt 0%
        values: C=0.2427184466, D=0.6025248661, E=0.5773420479, F=0.6486486486, G=0.3490782353, H=0.7431490943
[11] B="(Staedke et al. 2020, Maiteki-Sebuguzi et al 2023) - Uganda" [note]
[12] B="Control group malaria prevalence (standard LLINs), ITT"
    C:E,G  entered values: C=0.14, D=0.13, E=0.14, G=0.196
    F  EMPTY (no value, no formula)
[13] B="Control group malaria prevalence (standard LLINs), as treated"
    C:E,G  entered values: C=0.15, D=0.13, E=0.14, G=0.198
    F  EMPTY (no value, no formula)
[14] B="Relative risk of malaria, PBO vs. standard LLINs, ITT" [note]
    C:E,G  entered values: C=0.78, D=0.8, E=0.94, G=0.86
    F  EMPTY (no value, no formula)
[15] B="Relative risk of malaria, PBO vs. standard LLINs, as treated" [note]
    C:E,G  entered values: C=0.74, D=0.73, E=0.84, G=0.8
    F  EMPTY (no value, no formula)
[16] B="Usage (roughly eyeballed average across treatment groups from appendix to Maiteki-Sebuguzi et al 2023)"
    C:E,G  entered values: C=0.85, D=0.8, E=0.75, G=0.6  fmt 0%
    F  EMPTY (no value, no formula)
[17] B="Reduction in malaria prevalence for PBO group, TOT" [note]
    C:E,G  =(1-C15)/C16   <- as written in C17  fmt 0%
        values: C=0.3058823529, D=0.3375, E=0.2133333333, G=0.3333333333
    F  EMPTY (no value, no formula)
[19] B="(Mosha et al. 2022, Mosha et al 2024) - Misungwi, Tanzania, 2018 distribution" [note]
[20] B="Control group malaria prevalence (standard LLINs)" | C="n/a"
    D:H  entered values: D=0.312, E=0.523, F=0.458, G=0.53, H=0.374
[21] B="Relative risk of malaria, chlorfenapyr vs. standard LLINs" | C="n/a"
    D:F  entered values: D=0.57, E=0.85, F=0.63
    G  =0.69/((1-G20)+0.69*G20)   <- as written in G21  (pattern 1 of 2 in this row)  fmt 0.00
        values: G=0.8256551394
    H  =0.57/(1-H20+H20*0.57)   <- as written in H21  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.6792344908
[22] B="Relative risk of malaria, PBO vs. standard LLINs" | C="n/a"
    D:F  entered values: D=0.73, E=0.9, F=1.02
    G  =0.99/((1-G20)+0.99*G20)   <- as written in G22  (pattern 1 of 2 in this row)  fmt 0.00
        values: G=0.9952749573
    H  =0.95/(1-H20+H20*0.95)   <- as written in H22  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.9681035361
[23] B="Ratio of PBO reduction to chlorfenapyr reduction"
    D:H  =max(0,1-D22)/max(0,1-D21)   <- as written in D23  fmt 0.00%
        values: D=0.6279069767, E=0.6666666667, F=0, G=0.02710170354, H=0.09943857105
[24] B="Usage (roughly eyeballed average from supplementary figure S2 in Mosha et al 2024)" [note]
    C  =0.7   <- as written in C24  fmt 0%
        values: C=0.7
    D:H  entered values: D=0.6, E=0.5, F=0.5, G=0.3, H=0.25  fmt 0%
[25] B="Reduction in malaria prevalence for PBO group, TOT" [note]
    D:H  =(1-D22)/D24   <- as written in D25  fmt 0%
        values: D=0.45, E=0.2, F=-0.04, G=0.01575014242, H=0.1275858555
[27] B="Summary Results"
[28] B="Average cross-study relative risk of malaria, PBO vs. standard LLINs, ITT"
    C  =average(C7,C15)   <- as written in C28  (pattern 1 of 4 in this row)  fmt 0.00
        values: C=0.7826213592
    D:E,G  =average(D7,D15,D22)   <- as written in D28  (pattern 2 of 4 in this row)  fmt 0.00
        values: D=0.6753940321, E=0.7978649237, G=0.8735786132
    F  =average(F7,G15,F22)   <- as written in F28  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.8318918919
    H  =average(H7,H22)   <- as written in H28  (pattern 4 of 4 in this row)  fmt 0.00
        values: H=0.8614321675
[29] B="Fraction of initial PBO relative risk reduction persisting after X months , ITT"
    C:H  =(1-C28)/(1-$C$28)   <- as written in C29  fmt 0%
        values: C=1, D=1.493274439, E=0.9298755183, F=0.7733423464, G=0.5815722573, H=0.6374491624
[30] B="Average PBO relative risk reduction in year two relative to year one, ITT"
    C  =(1-average(E28:F28))/(1-average(C28:D28))   <- as written in C30  fmt 0%
        values: C=0.6831249051
[31] B="Average PBO relative risk reduction in year three relative to year one, ITT"
    C  =(1-average(G28:H28))/(1-average(C28:D28))   <- as written in C31  fmt 0%
        values: C=0.4889238828
[32] B="Average PBO relative risk reduction in year three relative to year two, ITT"
    C  =(1-average(G28:H28))/(1-average(E28:F28))   <- as written in C32  fmt 0%
        values: C=0.7157166708
[34] B="Average cross-study reduction in relative risk of malaria, PBO vs standard LLINs, TOT"
    C:H  =average(C9,C17,C25)   <- as written in C34  fmt 0%
        values: C=0.2743003998, D=0.463341622, E=0.3302251271, F=0.3043243243, G=0.2327205704, H=0.4353674749
[35] B="Fraction of initial PBO reduction persisting after X months , TOT"
    C:H  =C34/$C$34   <- as written in C35  fmt 0%
        values: C=1, D=1.68917589, E=1.203881319, F=1.109456365, G=0.848414988, H=1.587192273
[36] B="Average PBO relative risk reduction in year two relative to year one, TOT"
    C  =average(E34:F34)/average(C34:D34)   <- as written in C36  fmt 0%
        values: C=0.8602403777
[37] B="Average PBO relative risk reduction in year three relative to year one, TOT"
    C  =average(G34:H34)/average(C34:D34)   <- as written in C37  fmt 0%
        values: C=0.9057076814
[38] B="Average PBO relative risk reduction in year three relative to year two, TOT"
    C  =average(G34:H34)/average(E34:F34)   <- as written in C38  fmt 0%
        values: C=1.052854185
```
