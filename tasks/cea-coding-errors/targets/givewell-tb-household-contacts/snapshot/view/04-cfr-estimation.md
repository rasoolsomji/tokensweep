# CFR estimation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This sheet shows calculations which adjust the untreated TB case fatality ratio (CFR) from pretreatment-era studies to account for widespread coverage of BCG vaccine today"
[3] B="TBM and MTB" [note] | C="Other TB" | D="All TB" | E="Notes"
[4] A="Pre-BCG proportion of cases" | E="Simple average of proportions for 1-year age bands from Marais et al 2004; see below"
    B  =sum(B14+B15+B16*3)/5   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1425454545
    C  =1-B4   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.8574545455
    D  =SUM(B4:C4)   <- as written in D4  (pattern 3 of 3 in this row)  fmt 0%
        values: D=1
[5] A="Pre-BCG untreated CFR" | E="We did not conduct a systematic search for the CFR for TBM and MTB but were informed by external and internal contacts that a value of 90% seemed reasonable."
    B  entered values: B=0.9  fmt 0%
    C  =(0.436-B4*B5)/C4   <- as written in C5  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.3588634436
    D  =B5*B4+C5*C4   <- as written in D5  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.436
[6] A="TB risk reduction conferred by BCG" [note] | E="We have not considered the internal and external validity of these meta-analytic estimates."
    B:C  entered values: B=0.85, C=0.54  fmt 0%
[7] A="Pre-BCG proportion of cases with BCG risk reduction applied" | E="This is just an intermediate calculation step; values aren't interpretable"
    B:C  =B4*(1-B6)   <- as written in B7  fmt 0%
        values: B=0.02138181818, C=0.3944290909
[8] A="Post-BCG proportion of cases"
    B:C  =B7/sum($B7:$C7)   <- as written in B8  fmt 0%
        values: B=0.05142197502, C=0.948578025
[9] A="Post-BCG untreated CFR" | E="Since BCG has been found to have large effects on reducing child mortality (see Martinez et al 2022), we assume that it reduces the CFR for each type of TB disease by 10%, on top of reducing the proportion of cases that are TBM or MTB" [note]
    B:C  =B5*0.9   <- as written in B9  (pattern 1 of 2 in this row)
        values: B=0.81, C=0.3229770992
    D  =B8*B9+C8*C9   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.3480207787
[10] A="Percentage effect of BCG on untreated U5 TB CFR"
    D  =D9/D5-1   <- as written in D10  fmt 0%
        values: D=-0.2017872049
[13] A="Marais et al 2004 estimates of MTB and TBM proportions from pre-chemotherapy era:" [note]
[14] A="Age 0-1"
    B  =15/(15+35)   <- as written in B14  fmt 0%
        values: B=0.3
[15] A="Age 1-2"
    B  =3.5/(3.5+21.5)   <- as written in B15  fmt 0%
        values: B=0.14
[16] A="Age 2-5"
    B  =0.5/(0.5+5)   <- as written in B16  fmt 0%
        values: B=0.09090909091
```
