# Baseline mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Under-5 mortality"
[3] A="See this document for an explanation of how we selected data for these estimates. https://docs.google.com/document/d/1Y72rwA9ClqXF0e47xGY4xeilAT_1645wK7PXq9V6Vf4/edit?usp=sharing"
[6] A="Kenya DSW Counties" | B="Children <5 per household" [note] | C="Households per dispenser" [note] | D="# of dispensers" [note] | E="Children <5 served" | F="Under-5 mortality rate (GBD)" [note]
[7] A="Busia"
    B  entered values: B=0.7  fmt 0.00
    C  entered values: C=29.09  fmt 0
    D  entered values: D=1351  fmt #,##0
    E  =B7*C7*D7   <- as written in E7  fmt #,##0
        values: E=27510.413
    F  entered values: F=1126
[8] A="Siaya"
    B  entered values: B=0.73  fmt 0.00
    C  entered values: C=22.73  fmt 0
    D  entered values: D=3021  fmt #,##0
    E  =B8*C8*D8   <- as written in E8  fmt #,##0
        values: E=50127.1509
    F  entered values: F=1282
[9] A="Homa Bay"
    B  entered values: B=0.58  fmt 0.00
    C  entered values: C=21.83  fmt 0
    D  entered values: D=1511  fmt #,##0
    E  =B9*C9*D9   <- as written in E9  fmt #,##0
        values: E=19131.3754
    F  entered values: F=1477
[10] A="Migori"
    B  entered values: B=0.6  fmt 0.00
    C  entered values: C=24.99  fmt 0
    D  entered values: D=4058  fmt #,##0
    E  =B10*C10*D10   <- as written in E10  fmt #,##0
        values: E=60845.652
    F  entered values: F=1593
[11] A="Vihiga"
    B  entered values: B=0.64  fmt 0.00
    C  entered values: C=21.74  fmt 0
    D  entered values: D=2359  fmt #,##0
    E  =B11*C11*D11   <- as written in E11  fmt #,##0
        values: E=32822.1824
    F  entered values: F=987
[12] A="Kakamega"
    B  entered values: B=0.61  fmt 0.00
    C  entered values: C=22.87  fmt 0
    D  entered values: D=2876  fmt #,##0
    E  =B12*C12*D12   <- as written in E12  fmt #,##0
        values: E=40122.2132
    F  entered values: F=1025
[13] A="Bungoma"
    B  entered values: B=0.79  fmt 0.00
    C  entered values: C=15.5  fmt 0
    D  entered values: D=1079  fmt #,##0
    E  =B13*C13*D13   <- as written in E13  fmt #,##0
        values: E=13212.355
    F  entered values: F=753
[14] A="Uasin Gishu"
    B  entered values: B=0.81  fmt 0.00
    C  entered values: C=17.21  fmt 0
    D,F  entered values: D=374, F=502
    E  =B14*C14*D14   <- as written in E14  fmt #,##0
        values: E=5213.5974
[15] A="Trans Nzoia"
    B  entered values: B=0.56  fmt 0.00
    C  entered values: C=23.59  fmt 0
    D  entered values: D=1125  fmt #,##0
    E  =B15*C15*D15   <- as written in E15  fmt #,##0
        values: E=14861.7
    F  entered values: F=471
[16] A="Population-weighted average"
    F  =AVERAGE.WEIGHTED(F7:F15,E7:E15)   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  fmt 0.0
        values: F=1188.230598
[17] A="Annualized rate"
    F  =F16/100000   <- as written in F17  fmt 0.00%
        values: F=0.01188230598
[20] A="Uganda DSW Districts" | B="Children <5 per household" [note] | C="Households per dispenser" [note] | D="# of dispensers" [note] | E="Children <5 served" | F="Under-5 mortality rate (GBD)" [note]
[21] A="Budaka"
    B,F  entered values: B=0.95, F=51.8
    C:D  entered values: C=41.42, D=414  fmt 0
    E  =B21*C21*D21   <- as written in E21  fmt #,##0
        values: E=16290.486
[22] A="Butaleja"
    B  entered values: B=0.98
    C:D  entered values: C=58.84, D=379  fmt 0
    E  =B22*C22*D22   <- as written in E22  fmt #,##0
        values: E=21854.3528
    F  entered values: F=55  fmt 0.0
[23] A="Butebo"
    B  entered values: B=0.59
    C:D  entered values: C=56.06, D=310  fmt 0
    E  =B23*C23*D23   <- as written in E23  fmt #,##0
        values: E=10253.374
    F  entered values: F=52  fmt 0.0
[24] A="Kibuku"
    B,F  entered values: B=1.03, F=54.3
    C:D  entered values: C=42.92, D=357  fmt 0
    E  =B24*C24*D24   <- as written in E24  fmt #,##0
        values: E=15782.1132
[25] A="Mbale"
    B,F  entered values: B=0.69, F=47.9
    C:D  entered values: C=46.3, D=384  fmt 0
    E  =B25*C25*D25   <- as written in E25  fmt #,##0
        values: E=12267.648
[26] A="Manafwa"
    B,F  entered values: B=0.75, F=55.3
    C:D  entered values: C=35.92, D=862  fmt 0
    E  =B26*C26*D26   <- as written in E26  fmt #,##0
        values: E=23222.28
[27] A="Namisindwa"
    B,F  entered values: B=0.65, F=55.3
    C:D  entered values: C=47.84, D=555  fmt 0
    E  =B27*C27*D27   <- as written in E27  fmt #,##0
        values: E=17258.28
[28] A="Namutumba"
    B,F  entered values: B=0.93, F=59.2
    C:D  entered values: C=54.57, D=407  fmt 0
    E  =B28*C28*D28   <- as written in E28  fmt #,##0
        values: E=20655.2907
[29] A="Pallisa"
    B  entered values: B=0.58
    C:D  entered values: C=61.69, D=422  fmt 0
    E  =B29*C29*D29   <- as written in E29  fmt #,##0
        values: E=15099.2444
    F  entered values: F=54  fmt 0.0
[30] A="Sironko"
    B,F  entered values: B=0.82, F=47.9
    C:D  entered values: C=24.16, D=734  fmt 0
    E  =B30*C30*D30   <- as written in E30  fmt #,##0
        values: E=14541.4208
[31] A="Tororo"
    B,F  entered values: B=0.82, F=61.5
    C:D  entered values: C=46.55, D=565  fmt 0
    E  =B31*C31*D31   <- as written in E31  fmt #,##0
        values: E=21566.615
[32] A="Population-weighted average"
    F  =AVERAGE.WEIGHTED(F21:F31,E21:E31)   <- Google-only formula recovered from the export wrapper, as in F32; the stored result is all the export keeps  fmt 0.0
        values: F=54.68059193
[33] A="Annualized rate"
    F  =(F32/1000)/5   <- as written in F33  fmt 0.00%
        values: F=0.01093611839
[36] A="Malawi DSW Districts" | F="Under-5 mortality rate" [note]
[37] A="Zomba"
    F  entered values: F=67.1
[38] A="Annualized rate"
    F  =(F37/1000)/5   <- as written in F38  fmt 0.00%
        values: F=0.01342
[41] A="Over-5 mortality"
[43] D="Low SDI countries" | E="Kenya" | F="Uganda" | G="Malawi"
[45] A="Annual mortality rate, 2019, age 5-14"
    D  entered values: D=87.90619159  fmt #,##0.00
    E:G  entered values: E=63.09, F=77.49, G=92.23
[46] A="Annual mortality rate, 2019, age 15-49"
    D  entered values: D=267.5402625  fmt #,##0.00
    E:G  entered values: E=336.64, F=271.83, G=324.93
[47] A="Annual mortality rate, 2019, age 50-69"
    D:E  entered values: D=1732.49051, E=1844.62  fmt #,##0.00
    F:G  entered values: F=1706.55, G=2017.29
[48] A="Annual mortality rate, 2019, age 70+"
    D:E  entered values: D=7789.129506, E=7744.32  fmt #,##0.00
    F:G  entered values: F=7839.23, G=7988.33
[50] A="Total population 5-14 in 2019"
    D:G  entered values: D=302020370.9, E=12744043.1, F=11987722.1, G=5291885.59
[51] A="Total population 15-49 in 2019"
    D:G  entered values: D=540356275.7, E=26047768.5, F=18880758.4, G=8999476.38
[52] A="Total population 50-69 in 2019"
    D:G  entered values: D=92907546.62, E=4134770.05, F=2563429.11, G=1243971.29
[53] A="Total population 70+ in 2019"
    D:G  entered values: D=22537088.69, E=885085.038, F=596196.792, G=320894.418
[54] A="Total population over 5"
    D:G  =sum(D50:D53)   <- as written in D54
        values: D=957821281.9, E=43811666.69, F=34028106.4, G=15856227.68
[56] A="Annual mortality rate, 2019, over 5 (per 100k)"
    D:G  =average.weighted(D45:D48,D50:D53)   <- Google-only formula recovered from the export wrapper, as in D56; the stored result is all the export keeps  fmt 0.00
        values: D=529.9759729, E=549.0364913, F=444.0337846, G=535.1292874
[57] A="Percent"
    D:G  =D56/100000   <- as written in D57  fmt 0.00%
        values: D=0.005299759729, E=0.005490364913, F=0.004440337846, G=0.005351292874
[60] A="Source for annual mortality" | B="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/b4cc7fd1591a9154d182e4726ba43436"
[61] A="Source for population" [note] | B="https://docs.google.com/spreadsheets/d/1MsFXeSfBx1tA2_hLikyeNRvy2YKEtM53XyOfxw_XtVg/edit#gid=0"
```
