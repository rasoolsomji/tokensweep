# Trial effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Weaker annual dose (<400k I.U.)"
[2] C="Same annual dose (400k I.U.)"
[3] C="Greater annual dose (>400k I.U.)"
[5] B="Imdad et al. (2017)" [note]
[6] B="Risk ratio" [note] | C="Fixed effect weight" [note] | D="Random effects weight" [note] | E="Treatment schedule" | F="Length of follow up (one-off trials only)" | G="Dose-per-frequency" [note] | H="Estimated annual dose (I.U.)"
[7] A="Agarwal et al. (1995)" | E="Every 4 months" [note] | F="n/a"
    B  entered values: B=1.218  fmt 0.00
    C:D  entered values: C=0.009, D=0.04  fmt 0.0%
    G  entered values: G=100000  fmt #,##0
    H  =G7*3   <- as written in H7  fmt #,##0
        values: H=300000
[8] A="Barreto et al. (1994)" | E="Every 4 months" [note] | F="n/a"
    B  entered values: B=1  fmt 0.00
    C:D  entered values: C=0.001, D=0.005  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G8*3   <- as written in H8  fmt #,##0
        values: H=600000
[9] A="Benn et al. (1997)" | E="Varied" [note] | F="n/a" | H="Varied"
    B  entered values: B=0.4601  fmt 0.00
    C:D  entered values: C=0.002, D=0.014  fmt 0.0%
    G  entered values: G=100000  fmt #,##0
[10] A="Chowdhury et al. (2002)" | E="Every 4-6 months" [note] | F="n/a"
    B  entered values: B=0.1434  fmt 0.00
    C:D  entered values: C=0.002, D=0.009  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G10*2.5   <- as written in H10  fmt #,##0
        values: H=500000
[11] A="Daulaire et al. (1992)" | E="One-off" [note] | F="5 months" [note]
    B  entered values: B=0.74  fmt 0.00
    C:D  entered values: C=0.038, D=0.089  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G11*1   <- as written in H11  fmt #,##0
        values: H=200000
[12] A="DEVTA trial (2013)" | E="Every 6 months" [note] | F="n/a"
    B  entered values: B=0.96  fmt 0.00
    C:D  entered values: C=0.617, D=0.136  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G12*2   <- as written in H12  fmt #,##0
        values: H=400000
[13] A="Dibley et al. (1996)" | E="Every 4 months" [note] | F="n/a"
    B  entered values: B=0.3255  fmt 0.00
    C:D  entered values: C=0, D=0.002  fmt 0.0%
    G  entered values: G=206000  fmt #,##0
    H  =G13*3   <- as written in H13  fmt #,##0
        values: H=618000
[14] A="Donnen et al. (1998)" | E="Every 6 months" [note] | F="n/a"
    B  entered values: B=0.6  fmt 0.00
    C:D  entered values: C=0.004, D=0.02  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G14*2   <- as written in H14  fmt #,##0
        values: H=400000
[15] A="Fisker et al. (2014)" | E="One-off" [note] | F="1 year" [note]
    B  entered values: B=0.93  fmt 0.00
    C:D  entered values: C=0.028, D=0.079  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G15*1   <- as written in H15  fmt #,##0
        values: H=200000
[16] A="Herrera et al. (1992)" | E="Every 6 months" [note] | F="n/a"
    B  entered values: B=1.06  fmt 0.00
    C:D  entered values: C=0.05, D=0.098  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G16*2   <- as written in H16  fmt #,##0
        values: H=400000
[17] A="Pant et al. (1996)" | E="Every 6 months" [note] | F="n/a"
    B  entered values: B=0.57  fmt 0.00
    C:D  entered values: C=0.017, D=0.062  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G17*2   <- as written in H17  fmt #,##0
        values: H=400000
[18] A="Rahmathullah et al. (1990)" | E="Every week" [note] | F="n/a"
    B  entered values: B=0.46  fmt 0.00
    C:D  entered values: C=0.018, D=0.063  fmt 0.0%
    G  entered values: G=8333  fmt #,##0
    H  =G18*52   <- as written in H18  fmt #,##0
        values: H=433316
[19] A="Ross HEALTH (1993)" | E="Every 4 months" [note] | F="n/a"
    B  entered values: B=0.2965  fmt 0.00
    C:D  entered values: C=0.004, D=0.021  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G19*3   <- as written in H19  fmt #,##0
        values: H=600000
[20] A="Ross SURVIVAL (1993)" | E="Every 4 months" [note] | F="n/a"
    B  entered values: B=0.81  fmt 0.00
    C:D  entered values: C=0.099, D=0.115  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G20*3   <- as written in H20  fmt #,##0
        values: H=600000
[21] A="Sommer et al. (1986)" | E="Every 6 months" [note] | F="n/a"
    B  entered values: B=0.735  fmt 0.00
    C:D  entered values: C=0.036, D=0.087  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G21*2   <- as written in H21  fmt #,##0
        values: H=400000
[22] A="Venkataro et al. (1996)" | E="One-off" [note] | F="1 year" [note]
    B  entered values: B=0.367  fmt 0.00
    C:D  entered values: C=0.002, D=0.011  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G22*1   <- as written in H22  fmt #,##0
        values: H=200000
[23] A="Vijaravaghavan et al. (1990)" | E="Every 6 months" [note] | F="n/a"
    B  entered values: B=1.017  fmt 0.00
    C:D  entered values: C=0.01, D=0.043  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G23*2   <- as written in H23  fmt #,##0
        values: H=400000
[24] A="West et al. (1991)" | E="Every 4 months" [note] | F="n/a"
    B  entered values: B=0.7  fmt 0.00
    C:D  entered values: C=0.064, D=0.105  fmt 0.0%
    G  entered values: G=200000  fmt #,##0
    H  =G24*3   <- as written in H24  fmt #,##0
        values: H=600000
[25]
    C:D  =SUM(C7:C24)   <- as written in C25  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1.001, D=0.999
    H  =SUMPRODUCT(D7:D24,H7:H24)   <- as written in H25  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=406834.908
    E:G  EMPTY (no value, no formula)
[27] A="Reported overall TE"
    C:D  entered values: C=0.88, D=0.76
[28] A="Calculated TE"
    C:D  =SUMPRODUCT($B$7:$B$24,C7:C24)   <- as written in C28  fmt #,##0.00
        values: C=0.896559, D=0.7967825
[29] A="Note: taking sum products of the weights & RRs doesn't lead to exactly the same aggregate TE as those reported, I think due to rounding errors. This adjustment tries to take account of this"
    C:D  =C27/C28   <- as written in C29  fmt 0%
        values: C=0.981530496, D=0.95383621
[32] A="Disaggregated results"
[33] A="Every 4 month trials"
    D  =AVERAGE.WEIGHTED(B7,D7,B8,D8,B13,D13,B19,D19,B20,D20,B24,D24)*$D$29   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  fmt 0.00
        values: D=0.7526281046
[34] A="Every 6 months trials"
    D  =AVERAGE.WEIGHTED(B12,D12,B14,D14,B16,D16,B21,D21,B23,D23, B17, D17)*$D$29   <- Google-only formula recovered from the export wrapper, as in D34; the stored result is all the export keeps  fmt 0.00
        values: D=0.8329085987
[35] A="One-off trials"
    D  =AVERAGE.WEIGHTED(B15, D15, B22, D22, B11, D11)*$D$29   <- Google-only formula recovered from the export wrapper, as in D35; the stored result is all the export keeps  fmt 0.00
        values: D=0.7639588599
[36] A="One-off trials with 1 year follow ups"
    D  =AVERAGE.WEIGHTED(B15, D15, B22, D22)*$D$29   <- Google-only formula recovered from the export wrapper, as in D36; the stored result is all the export keeps  fmt 0.00
        values: D=0.8214331459
[38] A="<400k I.U."
    D  =AVERAGE.WEIGHTED(B7,D7,B9,D9,B11,D11,B15,D15,B22,D22)*$D$29   <- Google-only formula recovered from the export wrapper, as in D38; the stored result is all the export keeps  fmt 0.00
        values: D=0.812719213
[39] A="~400k I.U."
    D  =AVERAGE.WEIGHTED(B12,D12,B14,D14,B16,D16,B17, D17, B18, D18, B21,D21,B23,D23)*$D$29   <- Google-only formula recovered from the export wrapper, as in D39; the stored result is all the export keeps  fmt 0.00
        values: D=0.7841245744
[40] A=">400k I.U."
    D  =AVERAGE.WEIGHTED(B8,D8,B10,D10,B13,D13,B19,D19,B20,D20,B24,D24)*$D$29   <- Google-only formula recovered from the export wrapper, as in D40; the stored result is all the export keeps  fmt 0.00
        values: D=0.6673813813
```
