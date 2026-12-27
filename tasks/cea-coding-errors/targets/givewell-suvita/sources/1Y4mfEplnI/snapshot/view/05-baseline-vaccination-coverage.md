# Baseline vaccination coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="2019 Nigeria vaccination coverage"
[2] B="Coverage according to UNICEF/WHO data" [note]
    D:J  entered values: D=2013, E=2014, F=2015, G=2016, H=2017, I=2018, J=2019
[3] A="BCG"
    B  =average(F3:J3)   <- as written in B3  fmt 0%
        values: B=0.636
    C  entered values: C=0.636
    D:J  entered values: D=0.51, E=0.51, F=0.53, G=0.64, H=0.67, I=0.67, J=0.67  fmt 0%
[4] A="DTP1"
    B  =average(F4:J4)   <- as written in B4  fmt 0%
        values: B=0.612
    C  entered values: C=0.612
    D:J  entered values: D=0.5, E=0.48, F=0.49, G=0.62, H=0.65, I=0.65, J=0.65  fmt 0%
[5] A="DTP3"
    B  =average(F5:J5)   <- as written in B5  fmt 0%
        values: B=0.526
    C  entered values: C=0.526
    D:J  entered values: D=0.43, E=0.43, F=0.42, G=0.53, H=0.55, I=0.56, J=0.57  fmt 0%
[6] A="MCV1"
    B  =average(F6:J6)   <- as written in B6  fmt 0%
        values: B=0.51
    C  entered values: C=0.51
    D:J  entered values: D=0.43, E=0.44, F=0.42, G=0.51, H=0.54, I=0.54, J=0.54  fmt 0%
[7] A="HiB3"
    B  =average(F7:J7)   <- as written in B7  fmt 0%
        values: B=0.526
    C  entered values: C=0.526
    D:J  entered values: D=0.27, E=0.43, F=0.42, G=0.53, H=0.55, I=0.56, J=0.57  fmt 0%
[8] A="Rotavirus" [note]
    B  =average(F8:J8)   <- as written in B8  fmt 0%
        values: B=0
    C  entered values: C=0
    D:J  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0  fmt 0%
[9] A="PCV3"
    B  =average(F9:J9)   <- as written in B9  fmt 0%
        values: B=0.5
    C  entered values: C=0.5
    D:J  entered values: D=0, E=0, F=0.36, G=0.49, H=0.53, I=0.55, J=0.57  fmt 0%
[11] A="Source:" | B="https://www.who.int/immunization/monitoring_surveillance/data/nga.pdf" [note]
[13] E="Coverage according to UNICEF/WHO data, with adjustments for vaccines with multiple doses" [note]
    A:C  ='Vaccine efficacy data'!A16   <- as written in A13  (pattern 1 of 2 in this row)
        values: A=Vaccine, B=Vaccine efficacy (VE), C=Relative risk (RR, equals 1 - VE)
    D  ='Vaccine efficacy data'!G16   <- as written in D13  (pattern 2 of 2 in this row)
        values: D=Percent of all vaccine-preventable death…
[14]
    A:C  ='Vaccine efficacy data'!A17   <- as written in A14  (pattern 1 of 3 in this row)
        values: A=PCV vaccine (three doses), B=0.58, C=0.42
    D  ='Vaccine efficacy data'!G17   <- as written in D14  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.4154776284
    E  =B9+($B$30*(B4-B9))   <- as written in E14  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.5756
[15]
    A:C  ='Vaccine efficacy data'!A18   <- as written in A15  (pattern 1 of 3 in this row)
        values: A=DTP vaccine (3 doses), B=0.84, C=0.16
    D  ='Vaccine efficacy data'!G18   <- as written in D15  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.2161211197
    E  =B5+($B$30*(B4-B5))   <- as written in E15  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.58405
[16]
    A:C  ='Vaccine efficacy data'!A19   <- as written in A16  (pattern 1 of 3 in this row)
        values: A=HiB vaccine (3 doses), B=0.82, C=0.18
    D  ='Vaccine efficacy data'!G19   <- as written in D16  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.03260379874
    E  =B7+($B$30*(B4-B7))   <- as written in E16  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.58405
[17]
    A:C  ='Vaccine efficacy data'!A20   <- as written in A17  (pattern 1 of 3 in this row)
        values: A=Measles vaccine, B=0.85, C=0.15
    D  ='Vaccine efficacy data'!G20   <- as written in D17  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.05155106559
    E  =B6   <- as written in E17  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.51
[18]
    A:C  ='Vaccine efficacy data'!A21   <- as written in A18  (pattern 1 of 3 in this row)
        values: A=BCG vaccine, B=0.85, C=0.15
    D  ='Vaccine efficacy data'!G21   <- as written in D18  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.08590367902
    E  =B3   <- as written in E18  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.636
[19]
    A:C  ='Vaccine efficacy data'!A22   <- as written in A19  (pattern 1 of 3 in this row)
        values: A=Rotavirus vaccine, B=0.46, C=0.54
    D  ='Vaccine efficacy data'!G22   <- as written in D19  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.1983427085
    E  =B8   <- as written in E19  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0
[20]
    A  ='Vaccine efficacy data'!A23   <- as written in A20
        values: A=
[21] A="VE weighted by coverage"
    B  =sumproduct(B14:B19,D14:D19,E14:E19)   <- as written in B21  fmt 0.00
        values: B=0.3291373886
[22] A="VE with 100% coverage"
    B  =sumproduct(B14:B19,D14:D19)   <- as written in B22  fmt 0.00
        values: B=0.6573280588
[23] A="Effective coverage rate"
    B  =B21/B22   <- as written in B23  fmt 0%
        values: B=0.5007201262
[26] A="Percent of vaccine efficacy from 1 dose" | C="Guess" [note]
    B  entered values: B=0.4  fmt 0%
[27] A="Percent of vacine efficacy from 2 doses" | C="Guess" [note]
    B  entered values: B=0.95  fmt 0%
[28] A="Percent of vaccine efficacy from 3 doses" | C="Guess" [note]
    B  entered values: B=1  fmt 0%
[30] A="Percent of vaccine efficacy for those receiving 1 but not 3 doses" | C="Assumes half of those receiving 1 but not 3 only receive 1 and half of those receiving 1 but not 3 also receive 2"
    B  =average(B26:B27)   <- as written in B30  fmt 0%
        values: B=0.675
```
