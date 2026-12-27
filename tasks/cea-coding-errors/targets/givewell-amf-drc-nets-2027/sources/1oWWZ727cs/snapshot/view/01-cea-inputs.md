# CEA Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="All countries" | C="Chad" | D="DRC" | E="Guinea" | F="Nigeria" | G="South Sudan" | H="Togo" | I="Uganda"
[2] A="Attrition"
[3] A="Average share of nets lost..."
[4] A="...6 months after distribution" | J="from durability studies"
    B  =Summary!E12   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09275437038
    C:I  =IFERROR(AVERAGE(FILTER(Attrition!$F$5:$F$43,Attrition!$A$5:$A$43=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C4; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.0605, E=-, F=0.083, G=-, H=-, I=-
[5] A="...12 months after distribution" | J="from durability studies"
    B  =Summary!E13   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2341750814
    C:I  =IFERROR(AVERAGE(FILTER(Attrition!$G$5:$G$43,Attrition!$A$5:$A$43=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C5; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.2695, E=-, F=0.1973333333, G=-, H=-, I=-
[6] A="...24 months after distribution" | J="from durability studies"
    B  =Summary!E14   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4473101639
    C:I  =IFERROR(AVERAGE(FILTER(Attrition!$H$5:$H$43,Attrition!$A$5:$A$43=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C6; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.506, E=-, F=0.3313333333, G=-, H=-, I=-
[7] A="...36 months after distribution" | J="from durability studies"
    B  =Summary!E15   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6472001904
    C:I  =IFERROR(AVERAGE(FILTER(Attrition!$I$5:$I$43,Attrition!$A$5:$A$43=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C7; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.667, E=-, F=0.402, G=-, H=-, I=-
[9] A="Average share of nets still in use by initial recipient..."
[10] A="...immediately after distribution" | J="assumption"
    B  entered values: B=1  fmt 0%
    C:I  =IF(C4="-","-",1)   <- as written in C10  fmt 0%
        values: C=-, D=1, E=-, F=1, G=-, H=-, I=-
[11] A="...6 months after distribution" | J="calc"
    B  =1-B4   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9072456296
    C:I  =IFERROR(1-C4,"-")   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.9395, E=-, F=0.917, G=-, H=-, I=-
[12] A="...12 months after distribution" | J="calc"
    B  =1-B5   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7658249186
    C:I  =IFERROR(1-C5,"-")   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.7305, E=-, F=0.8026666667, G=-, H=-, I=-
[13] A="...24 months after distribution" | J="calc"
    B  =1-B6   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5526898361
    C:I  =IFERROR(1-C6,"-")   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.494, E=-, F=0.6686666667, G=-, H=-, I=-
[14] A="...36 months after distribution" | J="calc"
    B  =1-B7   <- as written in B14  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3527998096
    C:I  =IFERROR(1-C7,"-")   <- as written in C14  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.333, E=-, F=0.598, G=-, H=-, I=-
[16] A="Of nets lost, share that has been given away..."
[17] A="...6 months after distribution" | J="from durability studies"
    B  =CauseOfLoss!F41   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7895977098
    C:I  =IFERROR(AVERAGE(FILTER(CauseOfLoss!$F$26:$F$40,CauseOfLoss!$A$26:$A$40=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.9871794872, E=-, F=0.9277108434, G=-, H=-, I=-
[18] A="...12 months after distribution" | J="from durability studies"
    B  =CauseOfLoss!G41   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6564310752
    C:I  =IFERROR(AVERAGE(FILTER(CauseOfLoss!$G$26:$G$40,CauseOfLoss!$A$26:$A$40=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.5936204147, E=-, F=0.8872112061, G=-, H=-, I=-
[19] A="...24 months after distribution" | J="from durability studies"
    B  =CauseOfLoss!H41   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6063705844
    C:I  =IFERROR(AVERAGE(FILTER(CauseOfLoss!$H$26:$H$40,CauseOfLoss!$A$26:$A$40=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C19; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.4758658439, E=-, F=0.7407035176, G=-, H=-, I=-
[20] A="...36 months after distribution" | J="from durability studies"
    B  =CauseOfLoss!I41   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5556501321
    C:I  =IFERROR(AVERAGE(FILTER(CauseOfLoss!$I$26:$I$40,CauseOfLoss!$A$26:$A$40=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C20; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.3827201051, E=-, F=0.6267166042, G=-, H=-, I=-
[22] A="Share of nets given away that are not being repurposed" | J="rough guess"
    B:I  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5  fmt 0%
[24] A="Average share of nets that are used as intended..." [note]
[25] A="...immediately after distribution" | J="calc"
    B:I  =B10   <- as written in B25  fmt 0%
        values: B=1, C=-, D=1, E=-, F=1, G=-, H=-, I=-
[26] A="...6 months after distribution" | J="calc"
    B  =B11+((1-B11)*B17*B$22)   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9438649488
    C:I  =IFERROR(C11+((1-C11)*C17*C$22),"-")   <- as written in C26  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.9693621795, E=-, F=0.9555, G=-, H=-, I=-
[27] A="...12 months after distribution" | J="calc"
    B  =B12+((1-B12)*B18*B$22)   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8426848188
    C:I  =IFERROR(C12+((1-C12)*C18*C$22),"-")   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.8104903509, E=-, F=0.890204839, G=-, H=-, I=-
[28] A="...24 months after distribution" | J="calc"
    B  =B13+((1-B13)*B19*B$22)   <- as written in B28  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6883076988
    C:I  =IFERROR(C13+((1-C13)*C19*C$22),"-")   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.6143940585, E=-, F=0.7913765494, G=-, H=-, I=-
[29] A="...36 months after distribution" | J="calc"
    B  =B14+((1-B14)*B20*B$22)   <- as written in B29  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5326082452
    C:I  =IFERROR(C14+((1-C14)*C20*C$22),"-")   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.4606371551, E=-, F=0.7239700375, G=-, H=-, I=-
[31] A="Initial estimated share of nets that are used as intended..."
[32] A="...at midpoint during the first year" [note] | J="calc"
    B  =AVERAGE(B25:B27)   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9288499226
    C:I  =IFERROR(AVERAGE(C25:C27),"-")   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.9266175101, E=-, F=0.9485682797, G=-, H=-, I=-
[33] A="...at midpoint during the second year" | J="calc"
    B  =B27+((B28-B27)/2)   <- as written in B33  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7654962588
    C:I  =IFERROR(C27+((C28-C27)/2),"-")   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.7124422047, E=-, F=0.8407906942, G=-, H=-, I=-
[34] A="...at midpoint during the third year" | J="calc"
    B  =B28+((B29-B28)/2)   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.610457972
    C:I  =IFERROR(C28+((C29-C28)/2),"-")   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.5375156068, E=-, F=0.7576732934, G=-, H=-, I=-
[36] A="Weight placed on country-specific differences"
    B:I  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5  fmt 0%
[37] A="Weight placed on cross-country averages"
    B:I  =1-B36   <- as written in B37  fmt 0%
        values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5
[39] A="Final estimated share of nets that are used as intended..."
[40] A="...at midpoint during the first year" | J="calc"
    B  =B32   <- as written in B40  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9288499226
    C:I  =IF(C$32="-","-",SUMPRODUCT({C32,$B32},{C$36,C$37}))   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.9277337163, E=-, F=0.9387091011, G=-, H=-, I=-
[41] A="...at midpoint during the second year" | J="calc"
    B  =B33   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7654962588
    C:I  =IF(C$32="-","-",SUMPRODUCT({C33,$B33},{C$36,C$37}))   <- as written in C41  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.7389692318, E=-, F=0.8031434765, G=-, H=-, I=-
[42] A="...at midpoint during the third year" | J="calc"
    B  =B34   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.610457972
    C:I  =IF(C$32="-","-",SUMPRODUCT({C34,$B34},{C$36,C$37}))   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.5739867894, E=-, F=0.6840656327, G=-, H=-, I=-
[44] A="Physical durability"
[45] A="Share of surviving nets in good condition..."
[46] A="...immediately after distribution" | J="assumption"
    B:I  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1  fmt 0%
[47] A="...6 months after distribution" | J="from durability studies"
    B  =Summary!H3   <- as written in B47  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8993290916
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$F$6:$F$42,PhysicalDecay!$A$6:$A$42=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C47; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.976, E=-, F=0.9783333333, G=-, H=-, I=-
[48] A="...12 months after distribution" | J="from durability studies"
    B  =Summary!I3   <- as written in B48  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7340132175
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$G$6:$G$42,PhysicalDecay!$A$6:$A$42=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C48; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.6955, E=-, F=0.8646666667, G=-, H=-, I=-
[49] A="...24 months after distribution" | J="from durability studies"
    B  =Summary!J3   <- as written in B49  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5275355624
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$H$6:$H$42,PhysicalDecay!$A$6:$A$42=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C49; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.416, E=-, F=0.654, G=-, H=-, I=-
[50] A="...36 months after distribution" | J="from durability studies"
    B  =Summary!K3   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4028286055
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$I$6:$I$42,PhysicalDecay!$A$6:$A$42=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C50; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.263, E=-, F=0.4035, G=-, H=-, I=-
[52] A="Share of surviving nets in moderately damaged condition"
[53] A="...immediately after distribution" | J="assumption"
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[54] A="...6 months after distribution" | J="from durability studies"
    B  =Summary!L3-Summary!H3   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.06371625862
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$J$6:$J$42,PhysicalDecay!$A$6:$A$42=C$1))-C47,"-")   <- Google-only formula recovered from the export wrapper, as in C54; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.0185, E=-, F=0.02066666667, G=-, H=-, I=-
[55] A="...12 months after distribution" | J="from durability studies"
    B  =Summary!M3-Summary!I3   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1537461061
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$K$6:$K$42,PhysicalDecay!$A$6:$A$42=C$1))-C48,"-")   <- Google-only formula recovered from the export wrapper, as in C55; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.2065, E=-, F=0.1066666667, G=-, H=-, I=-
[56] A="...24 months after distribution" | J="from durability studies"
    B  =Summary!N3-Summary!J3   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2248966577
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$L$6:$L$42,PhysicalDecay!$A$6:$A$42=C$1))-C49,"-")   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.23, E=-, F=0.2496666667, G=-, H=-, I=-
[57] A="...36 months after distribution" | J="from durability studies"
    B  =Summary!O3-Summary!K3   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2712513485
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$M$6:$M$42,PhysicalDecay!$A$6:$A$42=C$1))-C50,"-")   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.2925, E=-, F=0.434, G=-, H=-, I=-
[59] A="Share of surviving nets too torn to be used..."
[60] A="...immediately after distribution" | J="assumption"
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[61] A="...6 months after distribution" | J="from durability studies"
    B  =Summary!P3   <- as written in B61  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.03695464978
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$N$6:$N$42,PhysicalDecay!$A$6:$A$42=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.0055, E=-, F=0.001, G=-, H=-, I=-
[62] A="...12 months after distribution" | J="from durability studies"
    B  =Summary!Q3   <- as written in B62  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1122406764
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$O$6:$O$42,PhysicalDecay!$A$6:$A$42=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.098, E=-, F=0.02866666667, G=-, H=-, I=-
[63] A="...24 months after distribution" | J="from durability studies"
    B  =Summary!R3   <- as written in B63  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2475677799
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$P$6:$P$42,PhysicalDecay!$A$6:$A$42=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C63; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.354, E=-, F=0.09633333333, G=-, H=-, I=-
[64] A="...36 months after distribution" | J="from durability studies"
    B  =Summary!S3   <- as written in B64  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3259200461
    C:I  =IFERROR(AVERAGE(FILTER(PhysicalDecay!$Q$6:$Q$42,PhysicalDecay!$A$6:$A$42=C$1)),"-")   <- Google-only formula recovered from the export wrapper, as in C64; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.4445, E=-, F=0.1625, G=-, H=-, I=-
[66] A="Initial proportion of surviving nets..."
[67] A="That are in good condition..."
[68] A="...at midpoint during the first year" [note] | J="calc"
    B  =Average(B46:B48)   <- as written in B68  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8777807697
    C:I  =IFERROR(AVERAGE(C46:C48),"-")   <- as written in C68  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=0.8905, E=1, F=0.9476666667, G=1, H=1, I=1
[69] A="...at midpoint during the second year" | J="calc"
    B  =B48+((B49-B48)/2)   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6307743899
    C:I  =IFERROR(C48+((C49-C48)/2),"-")   <- as written in C69  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.55575, E=-, F=0.7593333333, G=-, H=-, I=-
[70] A="...at midpoint during the third year" | J="calc"
    B  =B49+((B50-B49)/2)   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4651820839
    C:I  =IFERROR(C49+((C50-C49)/2),"-")   <- as written in C70  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.3395, E=-, F=0.52875, G=-, H=-, I=-
[72] A="That are in serviceable (but not good) condition..."
[73] A="...at midpoint during the first year" | J="calc"
    B  =average(B53:B55)   <- as written in B73  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07248745491
    C:I  =IFERROR(AVERAGE(C53:C55),"-")   <- as written in C73  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0.075, E=0, F=0.04244444444, G=0, H=0, I=0
[74] A="...at midpoint during the second year" | J="calc"
    B  =B55+((B56-B55)/2)   <- as written in B74  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1893213819
    C:I  =IFERROR(C55+((C56-C55)/2),"-")   <- as written in C74  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.21825, E=-, F=0.1781666667, G=-, H=-, I=-
[75] A="...at midpoint during the third year" | J="calc"
    B  =B56+((B57-B56)/2)   <- as written in B75  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2480740031
    C:I  =IFERROR(C56+((C57-C56)/2),"-")   <- as written in C75  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.26125, E=-, F=0.3418333333, G=-, H=-, I=-
[77] A="That are severely damaged..."
[78] A="...at midpoint during the first year" | J="calc"
    B  =average(B60:B62)   <- as written in B78  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.0497317754
    C:I  =IFERROR(AVERAGE(C60:C62),"-")   <- as written in C78  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0.0345, E=0, F=0.009888888889, G=0, H=0, I=0
[79] A="...at midpoint during the second year" | J="calc"
    B  =B62+((B63-B62)/2)   <- as written in B79  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1799042282
    C:I  =IFERROR(C62+((C63-C62)/2),"-")   <- as written in C79  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.226, E=-, F=0.0625, G=-, H=-, I=-
[80] A="...at midpoint during the third year" | J="calc"
    B  =B63+((B64-B63)/2)   <- as written in B80  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.286743913
    C:I  =IFERROR(C63+((C64-C63)/2),"-")   <- as written in C80  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.39925, E=-, F=0.1294166667, G=-, H=-, I=-
[82] A="Weight placed on country-specific differences"
    B:I  =B36   <- as written in B82  fmt 0%
        values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5
[83] A="Weight placed on cross-country averages"
    B:I  =B37   <- as written in B83  fmt 0%
        values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5
[85] A="Final proportion of surviving nets..."
[86] A="That are in good condition..."
[87] A="...at midpoint during the first year" | J="calc"
    B  =B68   <- as written in B87  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8777807697
    C:I  =IF(C$32="-","-",SUMPRODUCT({C68,$B68},{C$82,C$83}))   <- as written in C87  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.8841403848, E=-, F=0.9127237182, G=-, H=-, I=-
[88] A="...at midpoint during the second year" | J="calc"
    B  =B69   <- as written in B88  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6307743899
    C:I  =IF(C$32="-","-",SUMPRODUCT({C69,$B69},{C$82,C$83}))   <- as written in C88  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.593262195, E=-, F=0.6950538616, G=-, H=-, I=-
[89] A="...at midpoint during the third year" | J="calc"
    B  =B70   <- as written in B89  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4651820839
    C:I  =IF(C$32="-","-",SUMPRODUCT({C70,$B70},{C$82,C$83}))   <- as written in C89  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.402341042, E=-, F=0.496966042, G=-, H=-, I=-
[91] A="That are in serviceable (but not good) condition..."
[92] A="...at midpoint during the first year" | J="calc"
    B  =B73   <- as written in B92  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07248745491
    C:I  =IF(C$32="-","-",SUMPRODUCT({C73,$B73},{C$82,C$83}))   <- as written in C92  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.07374372746, E=-, F=0.05746594968, G=-, H=-, I=-
[93] A="...at midpoint during the second year" | J="calc"
    B  =B74   <- as written in B93  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1893213819
    C:I  =IF(C$32="-","-",SUMPRODUCT({C74,$B74},{C$82,C$83}))   <- as written in C93  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.203785691, E=-, F=0.1837440243, G=-, H=-, I=-
[94] A="...at midpoint during the third year" | J="calc"
    B  =B75   <- as written in B94  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2480740031
    C:I  =IF(C$32="-","-",SUMPRODUCT({C75,$B75},{C$82,C$83}))   <- as written in C94  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.2546620015, E=-, F=0.2949536682, G=-, H=-, I=-
[96] A="That are severely damaged..."
[97] A="...at midpoint during the first year" | J="calc"
    B  =B78   <- as written in B97  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.0497317754
    C:I  =IF(C$32="-","-",SUMPRODUCT({C78,$B78},{C$82,C$83}))   <- as written in C97  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.0421158877, E=-, F=0.02981033214, G=-, H=-, I=-
[98] A="...at midpoint during the second year" | J="calc"
    B  =B79   <- as written in B98  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1799042282
    C:I  =IF(C$32="-","-",SUMPRODUCT({C79,$B79},{C$82,C$83}))   <- as written in C98  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.2029521141, E=-, F=0.1212021141, G=-, H=-, I=-
[99] A="...at midpoint during the third year" | J="calc"
    B  =B80   <- as written in B99  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.286743913
    C:I  =IF(C$32="-","-",SUMPRODUCT({C80,$B80},{C$82,C$83}))   <- as written in C99  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-, D=0.3429969565, E=-, F=0.2080802898, G=-, H=-, I=-
```
