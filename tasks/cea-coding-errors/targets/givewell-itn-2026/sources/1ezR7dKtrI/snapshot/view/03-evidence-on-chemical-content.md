# Evidence on chemical content

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Chemical content of PBOs"
[2] B="Follow-up point (months)"
[3] A="Chemical content of nets, Lukole et al. 2022 - Muleba distribution" [note] | B="0 (baseline)"
    C:E  entered values: C=12, D=24, E=36
[4] A="Permethrin content of standard LLIN (Olyset), % target concentration" [note]
    B  entered values: B=1  fmt 0%
    C  =B4   <- as written in C4  (pattern 1 of 3 in this row)  fmt 0%
        values: C=1
    D  =B4-23.8%   <- as written in D4  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.762
    E  =B4-53.3%   <- as written in E4  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.467
[5] A="Permethrin content of PBO net (Olyset Plus), % target concentration" [note]
    B  entered values: B=1  fmt 0%
    C  =B5-29.8%   <- as written in C5  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.702
    D  =B5-73.4%   <- as written in D5  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.266
    E  =B5-56.9%   <- as written in E5  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.431
[6] A="PBO content of PBO net (Olyset Plus), % target concentration" [note]
    B  entered values: B=1  fmt 0%
    C  =B6-0.695   <- as written in C6  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.305
    D  =1.4/10   <- as written in D6  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.14
    E  =B6-0.96   <- as written in E6  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.04
[8] A="Chemical content of nets, Mechan et al 2022 - Uganda distribution" | B="0 (baseline)"
    C:E  entered values: C=12, D=25, E=36
[9] A="Insecticide content of standard LLIN , % initial concentration" [note]
    B  entered values: B=1  fmt 0%
    C  =average(1.1/1.3, 17/19.5)   <- as written in C9  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.858974359
    D  =average(0.7/1.3, 18.2/19.5)   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.7358974359
[10] A="Insecticide content of PBO net , % initial concentration" [note]
    B  entered values: B=1  fmt 0%
    C  =average(4.2/5,14.5/16.1)   <- as written in C10  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.870310559
    D  =average(3.5/5,17.4/16.1)   <- as written in D10  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.8903726708
[11] A="PBO content of PBO net, % initial concentration" [note]
    B  entered values: B=1  fmt 0%
    C  =average(15.3/26.8,5/8.2)   <- as written in C11  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.59032581
    D  =average(11/26.8,3.7/8.2)   <- as written in D11  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.4308336367
[13] A="Chemical content of nets, Mosha et al 2024 - Misungwi distribution" | B="0 (baseline)"
    C:E  entered values: C=12, D=24, E=36
[14] A="Alpha cypermethrin content of standard LLIN , % initial concentration" [note]
    B  entered values: B=1  fmt 0%
    E  =0.8/4.7   <- as written in E14  fmt 0%
        values: E=0.170212766
[15] A="Permethrin content of PBO net, % initial concentration" [note]
    B  entered values: B=1  fmt 0%
    E  =8.3/19.4   <- as written in E15  fmt 0%
        values: E=0.4278350515
[16] A="PBO content of PBO net, % initial concentration" [note]
    B  entered values: B=1  fmt 0%
    D  =29%   <- as written in D16  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.29
    E  =0.7/9.6   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.07291666667
    C  EMPTY (no value, no formula)
[19] A="Average standard LLIN insecticide remaining"
    B:E  =average(B4,B9,B14)   <- as written in B19  fmt 0%
        values: B=1, C=0.9294871795, D=0.7489487179, E=0.318606383
[20] A="Average PBO net insecticide remaining"
    B:E  =average(B5,B10,B15)   <- as written in B20  fmt 0%
        values: B=1, C=0.7861552795, D=0.5781863354, E=0.4294175258
[21] A="Average PBO % remaining"
    B,D:E  =average(B6,B11,B16)   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1, D=0.2869445456, E=0.05645833333
    C  =average(C6,C11)   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.447662905
```
