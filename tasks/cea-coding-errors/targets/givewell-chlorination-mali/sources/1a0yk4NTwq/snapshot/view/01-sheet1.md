# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source: Dispensers for Safe Water 2019 monitoring data analysis, shared with GiveWell in July and Oct 2021 (public)"
[2] B="Data shared with Givewell to Estimate the 'Number of People/Children U5 with access to DSW' per county/district in 2019 The data compiled in this worksheet comes from various sources, including both Program and Monitoring data, and we note the source for visibility."
[3] B="Data" | C="Avg. No. of PEOPLE per Household (including <5 children)" | D="Avg. No. of Children <5 per Household" | E="Avg. No. of Housholds per Dispenser" [note] | F="Number of Dispensers Present"
[4] B="Data source" | C:D="Community Monitoring Survey (2017, 2018, 2019)" [note] | E="Program's 'SpotChlo' Survey (2019)" [note] | F="Dispenser Database (End of Dec 2019)" [note] | G="Target population" | H="Region" [note] | I="DHS 2014 - Households using an appropriate treatment method (region-specific data)" [note]
[5] B="County" | C="Kenya"
[6] B="Bungoma" | H="Western"
    C:D  entered values: C=5.71, D=0.7
    E  entered values: E=29.09  fmt 0.00
    F  entered values: F=1351  fmt #,##0
    G  =C6*E6*F6   <- as written in G6  fmt 0
        values: G=224406.3689
    I  entered values: I=0.652  fmt 0%
[7] B="Busia" | H="Western"
    C:D  entered values: C=5.34, D=0.73
    E  entered values: E=22.73  fmt 0.00
    F  entered values: F=3021  fmt #,##0
    G  =C7*E7*F7   <- as written in G7  fmt 0
        values: G=366683.5422
    I  entered values: I=0.652  fmt 0%
[8] B="Homabay" | H="Nyanza"
    C:D  entered values: C=5.2, D=0.58
    E  entered values: E=21.83  fmt 0.00
    F  entered values: F=1511  fmt #,##0
    G  =C8*E8*F8   <- as written in G8  (pattern 1 of 2 in this row)  fmt 0
        values: G=171522.676
    I  =63.8%   <- as written in I8  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.638
[9] B="Kakamega" | H="Western"
    C:D  entered values: C=5.02, D=0.6
    E  entered values: E=24.99  fmt 0.00
    F  entered values: F=4058  fmt #,##0
    G  =C9*E9*F9   <- as written in G9  fmt 0
        values: G=509075.2884
    I  entered values: I=0.652  fmt 0%
[10] B="Migori" | H="Nyanza"
    C:D  entered values: C=5.39, D=0.64
    E  entered values: E=21.74  fmt 0.00
    F  entered values: F=2359  fmt #,##0
    G  =C10*E10*F10   <- as written in G10  (pattern 1 of 2 in this row)  fmt 0
        values: G=276424.3174
    I  =63.8%   <- as written in I10  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.638
[11] B="Siaya" | H="Nyanza"
    C:D  entered values: C=4.63, D=0.61
    E  entered values: E=22.87  fmt 0.00
    F  entered values: F=2876  fmt #,##0
    G  =C11*E11*F11   <- as written in G11  (pattern 1 of 2 in this row)  fmt 0
        values: G=304534.1756
    I  =63.8%   <- as written in I11  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.638
[12] B="Trans Nzoia" | H="Rift Valley"
    C:D  entered values: C=5.77, D=0.79
    E  entered values: E=15.5  fmt 0.00
    F  entered values: F=1079  fmt #,##0
    G  =C12*E12*F12   <- as written in G12  fmt 0
        values: G=96500.365
    I  entered values: I=0.36  fmt 0%
[13] B="Uasin Gishu" | H="Rift Valley"
    C:D,F  entered values: C=5.92, D=0.81, F=374
    E  entered values: E=17.21  fmt 0.00
    G  =C13*E13*F13   <- as written in G13  fmt 0
        values: G=38104.3168
    I  entered values: I=0.36  fmt 0%
[14] B="Vihiga" | H="Western"
    C:D  entered values: C=4.8, D=0.56
    E  entered values: E=23.59  fmt 0.00
    F  entered values: F=1125  fmt #,##0
    G  =C14*E14*F14   <- as written in G14  fmt 0
        values: G=127386
    I  entered values: I=0.652  fmt 0%
[15] B="Country Program Weighted Average (weighted by dispensers per county)" [note]
    C:E  entered values: C=5.18, D=0.65, E=23.06
    F  entered values: F=17754  fmt #,##0
[16] H="Weighted average based on target population:"
    I  =AVERAGE.WEIGHTED(I6:I14,G6:G14)   <- Google-only formula recovered from the export wrapper, as in I16; the stored result is all the export keeps  fmt 0.0%
        values: I=0.6284312729
[17] H="Weighted average based on # devices (sense-check):"
    I  =AVERAGE.WEIGHTED(I6:I14,F6:F14)   <- Google-only formula recovered from the export wrapper, as in I17; the stored result is all the export keeps  fmt 0.0%
        values: I=0.6227829222
```
