# Chad

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="color key:" | B="original data" | C="GiveWell guess" | D="GiveWell calculation"
[3] B="National burden analysis" | H="Subnational burden analysis"
[4] A="Location" | B="Chad" | H="Bahr El Ghazal" | I="Mayo-Kebbi Est" | J="Bahr El Ghazal" | K="Mayo-Kebbi Est" | L="Bahr El Ghazal" | M="Mayo-Kebbi Est"
[5] A="Data source" | B="UN IGME (2021)" | C="GBD (2021)" | D="MAP (2021)" [note] | E="Djaskano et al. 2023" | F="National (weighted average)" | H="UN IGME (2021)" | J="MAP (2021)" [note] | L="Djaskano et al. 2023" | N="Targeted subnational areas (weighted average)"
[6] A="Population in areas eligible for SMC (subnational analysis only)" [note] | B:F="-"
    H,J,L  =sum(22919,12653,48262,12188)   <- as written in H6  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=96022, J=96022, L=96022
    I,K,M  =sum(20571,69886,20769,46388,13405,19461)   <- as written in I6  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=190480, K=190480, M=190480
    N  =average(J6)+average(K6)   <- as written in N6  (pattern 3 of 3 in this row)  fmt #,##0
        values: N=286502
[7] A="Weight assigned to each region (subnational analysis only)" | B:F="-" | N="-"
    H:M  =H6/sum($J$6,$K$6)   <- as written in H7  fmt 0%
        values: H=0.3351529832, I=0.6648470168, J=0.3351529832, K=0.6648470168, L=0.3351529832, M=0.6648470168
[8] A="Weight assigned to each data source" | F="-" | N="-"
    B:E,H,J,L:M  entered values: B=0.35, C=0.65, D=0, E=0, H=0.2, J=0.8, L=0, M=0  fmt 0%
    I,K  =H8   <- as written in I8  fmt 0%
        values: I=0.2, K=0.8
    G  EMPTY (no value, no formula)
[10] A="Malaria deaths per year, all-ages" [note] | B="-" | E="-" | H:I="-" | L:M="-"
    C:D,J  entered values: C=8817.919032, D=8934.512, J=163.6819  fmt #,##0
    F  =C10   <- as written in F10  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=8817.919032
    K  entered values: K=762.8168  fmt 0
    N  =average.weighted(J10:K10,$J$7:$K$7)   <- Google-only formula recovered from the export wrapper, as in N10; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=562.0149509
    G  EMPTY (no value, no formula)
[11] A="Malaria deaths per year, early neonatal" [note] | B="-" | D:E="-" | H:I="-" | L:M="-"
    C  entered values: C=0  fmt #,##0
    F  =C11   <- as written in F11  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=0
    J:K  =$C11/$C$10*J$10   <- as written in J11  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=0, K=0
    N  =average.weighted(J11:K11,$J$7:$K$7)   <- Google-only formula recovered from the export wrapper, as in N11; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: N=0
    G  EMPTY (no value, no formula)
[12] A="Malaria deaths per year, late neonatal" [note] | B="-" | D:E="-" | H:I="-" | L:M="-"
    C  entered values: C=233.11761  fmt #,##0
    F  =C12   <- as written in F12  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=233.11761
    J:K  =$C12/$C$10*J$10   <- as written in J12  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=4.327226547, K=20.16643934
    N  =average.weighted(J12:K12,$J$7:$K$7)   <- Google-only formula recovered from the export wrapper, as in N12; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: N=14.85787992
    G  EMPTY (no value, no formula)
[13] A="Malaria deaths per year, post neonatal" [note] | B="-" | D:E="-" | H:I="-" | L:M="-"
    C  entered values: C=1631.601807  fmt #,##0
    F  =C13   <- as written in F13  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=1631.601807
    J:K  =$C13/$C$10*J$10   <- as written in J13  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=30.28647495, K=141.1459172
    N  =average.weighted(J13:K13,$J$7:$K$7)   <- Google-only formula recovered from the export wrapper, as in N13; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: N=103.9910444
    G  EMPTY (no value, no formula)
[14] A="Malaria deaths per year, 1 to 4 years of age" [note] | B="-" | D:E="-" | H:I="-" | L:M="-"
    C  entered values: C=3675.901552  fmt #,##0
    F  =C14   <- as written in F14  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=3675.901552
    J:K  =$C14/$C$10*J$10   <- as written in J14  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=68.23362157, K=317.9933325
    N  =average.weighted(J14:K14,$J$7:$K$7)   <- Google-only formula recovered from the export wrapper, as in N14; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: N=234.2856203
    G  EMPTY (no value, no formula)
[16] A="Malaria deaths per year, under 5 years of age" | D:E="-" | H:I="-" | L:M="-"
    B  entered values: B=10921  fmt #,##0
    C,J:K,N  =sum(C11:C14)   <- as written in C16  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=5540.620969, J=102.8473231, K=479.3056891, N=353.1345447
    F  =C16   <- as written in F16  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=5540.620969
    G  EMPTY (no value, no formula)
[17] A="Malaria deaths per year, 5 years of age and older" | B="-" | D:E="-" | H:I="-" | L:M="-"
    C,J:K,N  =C10-sum(C11:C14)   <- as written in C17  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=3277.298063, J=60.83457693, K=283.5111109, N=208.8804063
    F  =C17   <- as written in F17  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=3277.298063
    G  EMPTY (no value, no formula)
[19] A="Under-5 all-cause mortality rate, per 100,000 people per year" [note] | D:E="-" | J:N="-"
    B,H:I  =$C$19*(B20/$C$20)   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2563.680107, H=1912.758884, I=3365.221754
    C  entered values: C=2695.165712  fmt #,##0
    F  =average.weighted(B19:C19,$B$8:$C$8)   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=2649.14575
    G  EMPTY (no value, no formula)
[20] A="Under-5 all-cause probability of death, per 1,000 livebirths" | D="-" | J:K="-" | L="50 - 100" [note] | M="100 - 150" [note] | N="-"
    B,E,H:I  entered values: B=106.38, E=122, H=79.37, I=139.64  fmt #,##0
    C  =0.111836*1000   <- as written in C20  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=111.836
    F  =average.weighted(B20:C20,$B$8:$C$8)   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=109.9264
    G  EMPTY (no value, no formula)
[21] A="Under-5 malaria probability of death, per 1,000 livebirths" [note] | D:E="-" | J:N="-"
    B  entered values: B=16.42  fmt #,##0
    C,H:I  =C20*C22   <- as written in C21  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=6.323953012, H=11.334036, I=19.940592
    F  =average.weighted(B21:C21,$B$8:$C$8)   <- Google-only formula recovered from the export wrapper, as in F21; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=9.857569458
    G  EMPTY (no value, no formula)
[22] A="Fraction of under-5 all-cause mortality due to malaria" [note] | D:E="-" | J:N="-"
    B  entered values: B=0.1428  fmt 0%
    C  =C24/C19   <- as written in C22  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.05654666666
    F  =average.weighted(B22:C22,$B$8:$C$8)   <- Google-only formula recovered from the export wrapper, as in F22; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0.08673533333
    H  =B22   <- as written in H22  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.1428
    I  =B22   <- as written in I22  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.1428
    G  EMPTY (no value, no formula)
[23] A="All-ages malaria mortality rate per 100,000 people per year" [note] | B="-" | E="-" | H:I="-" | L:N="-"
    C:D,J:K  entered values: C=49.6802122, D=50.97211, J=34.6583, K=66.8041  fmt #,##0
    F  =C23   <- as written in F23  fmt #,##0
        values: F=49.6802122
    G  EMPTY (no value, no formula)
[24] A="Under-5 malaria mortality rate per 100,000 people per year" [note] | E="-" | L:M="-"
    B,H:I  =B19*B22   <- as written in B24  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=366.0935193, H=273.1419687, I=480.5536664
    C  entered values: C=152.4026371  fmt #,##0
    D  =$C24*(D23/$C$23)   <- as written in D24  (pattern 2 of 5 in this row)  fmt #,##0
        values: D=156.3657569
    F  =average.weighted(B24:C24,$B$8:$C$8)   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=227.1944459
    J:K  =$D24/$D$23*J$23   <- as written in J24  (pattern 4 of 5 in this row)  fmt #,##0
        values: J=106.3203252, K=204.9331224
    N  =F24* average.weighted(sumproduct($H$24:$I$24,$H$7:$I$7)/B24,H8,sumproduct($J$24:$K$24,$J$7:$K$7)/D24,J8)   <- Google-only formula recovered from the export wrapper, as in N24; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0
        values: N=250.8095578
    G  EMPTY (no value, no formula)
[26] A="Malaria incidence rate, all ages, per 100k" [note] | B="-" | H:I="-" | L="1,000 - 25,000" [note] | M="25,100 - 45,000" [note]
    C  entered values: C=20403.075  fmt #,##0
    D  =201.2172*100   <- as written in D26  (pattern 1 of 6 in this row)  fmt #,##0
        values: D=20121.72
    E  =374*100   <- as written in E26  (pattern 2 of 6 in this row)  fmt #,##0
        values: E=37400
    F  =C26   <- as written in F26  (pattern 3 of 6 in this row)  fmt #,##0
        values: F=20403.075
    J  =178.8904*100   <- as written in J26  (pattern 4 of 6 in this row)  fmt #,##0
        values: J=17889.04
    K  =243.1586*100   <- as written in K26  (pattern 5 of 6 in this row)  fmt #,##0
        values: K=24315.86
    N  =sumproduct(J26:K26,$J$7:$K$7)   <- as written in N26  (pattern 6 of 6 in this row)  fmt #,##0
        values: N=22161.8921
    G  EMPTY (no value, no formula)
[27] A="Malaria incidence rate, under 5, per 100k" [note] | B="-" | D="-" | H:I="-" | L:M="-"
    C  entered values: C=44073.43  fmt #,##0
    E  =788*100   <- as written in E27  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=78800
    F  =C27   <- as written in F27  (pattern 2 of 4 in this row)  fmt #,##0
        values: F=44073.43
    J:K  =($C27/$C$26)*J$26   <- as written in J27  (pattern 3 of 4 in this row)  fmt #,##0
        values: J=38642.77087, K=52525.58027
    N  =sumproduct(J27:K27,$J$7:$K$7)   <- as written in N27  (pattern 4 of 4 in this row)  fmt #,##0
        values: N=47872.71528
    G  EMPTY (no value, no formula)
[28] A="Malaria incidence rate, 5-14, per 100k" [note] | B="-" | D:E="-" | H:I="-" | L:M="-"
    C  entered values: C=20074.652  fmt #,##0
    F  =C28   <- as written in F28  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=20074.652
    J:K  =($C28/$C$26)*J$26   <- as written in J28  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=17601.08477, K=23924.45392
    N  =sumproduct(J28:K28,$J$7:$K$7)   <- as written in N28  (pattern 3 of 3 in this row)  fmt #,##0
        values: N=21805.15788
    G  EMPTY (no value, no formula)
[30] A="All-ages malaria prevalence rate" | B:D="-" | F="-" | H:K="-" | L="1% - 5%" [note] | M="50% - 85%" [note] | N="-"
    E  entered values: E=0.408  fmt 0.00%
[31] A="Under-5 malaria prevalence rate" | B:D="-" | F="-" | H:K="-" | L="0% - 1%" [note] | N="-"
    E  entered values: E=0.409  fmt 0.00%
    M  entered values: M=0.509  fmt 0%
```
