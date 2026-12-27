# Baseline vaccination coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="2019 vaccination coverage in Nigeria"
[2] B="Coverage according to UNICEF/WHO data" [note]
    C:G  entered values: C=2015, D=2016, E=2017, F=2018, G=2019
[3] A="BCG"
    B  =average(C3:G3)   <- as written in B3  fmt 0%
        values: B=0.636
    C:G  entered values: C=0.53, D=0.64, E=0.67, F=0.67, G=0.67  fmt 0%
[4] A="DTP1"
    B  =average(C4:G4)   <- as written in B4  fmt 0%
        values: B=0.612
    C:G  entered values: C=0.49, D=0.62, E=0.65, F=0.65, G=0.65  fmt 0%
[5] A="DTP3"
    B  =average(C5:G5)   <- as written in B5  fmt 0%
        values: B=0.526
    C:G  entered values: C=0.42, D=0.53, E=0.55, F=0.56, G=0.57  fmt 0%
[6] A="MCV1"
    B  =average(C6:G6)   <- as written in B6  fmt 0%
        values: B=0.51
    C:G  entered values: C=0.42, D=0.51, E=0.54, F=0.54, G=0.54  fmt 0%
[7] A="HiB3"
    B  =average(C7:G7)   <- as written in B7  fmt 0%
        values: B=0.526
    C:G  entered values: C=0.42, D=0.53, E=0.55, F=0.56, G=0.57  fmt 0%
[8] A="Rotavirus" [note]
    B  =average(C8:G8)   <- as written in B8  fmt 0%
        values: B=0
    C:G  entered values: C=0, D=0, E=0, F=0, G=0  fmt 0%
[9] A="PCV3"
    B  =average(C9:G9)   <- as written in B9  fmt 0%
        values: B=0.5
    C:G  entered values: C=0.36, D=0.49, E=0.53, F=0.55, G=0.57  fmt 0%
[11] A="Source:" | B="https://www.who.int/immunization/monitoring_surveillance/data/nga.pdf" [note]
[13] A="Vaccination coverage in Jigawa, Katsina, and Zamfara"
[14] B="Katsina" | C="Zamfara" | D="Jigawa" | E="3 NW States Average" | F="Nigeria" | G="Ratio"
[15] A="DPT1 coverage, 2016" [note]
    B:D,F  entered values: B=0.227, C=0.128, D=0.18, F=0.488  fmt 0.0%
    E  =AVERAGE(B15:D15)   <- as written in E15  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.1783333333
    G  =E15/F15   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.3654371585
[16] A="DPT3 coverage, 2016" [note]
    B:D,F  entered values: B=0.151, C=0.088, D=0.094, F=0.375  fmt 0.0%
    E  =AVERAGE(B16:D16)   <- as written in E16  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.111
    G  =E16/F16   <- as written in G16  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.296
[17] A="Weighted DPT coverage" [note]
    B:D,F  =(B16+($B47*(B15-B16)))   <- as written in B17  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.2023, C=0.115, D=0.15205, F=0.451275
    E  =AVERAGE(B17:D17)   <- as written in E17  (pattern 2 of 3 in this row)  fmt 0.0%
        values: E=0.15645
    G  =E17/F17   <- as written in G17  (pattern 3 of 3 in this row)  fmt 0.00
        values: G=0.3466843942
[19] A="Estimated adjustment for lower vaccination coverage in Jigawa, Katsina and Zamfara"
    B  =G17   <- as written in B19  fmt 0.00
        values: B=0.3466843942
[21] B="Estimated coverage in Jigawa, Katsina, and Zamfara" [note]
    C:G  entered values: C=2015, D=2016, E=2017, F=2018, G=2019
[22] A="BCG"
    B  =average(C22:G22)   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2204912747
    C:G  =C3*$B$19   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1837427289, D=0.2218780123, E=0.2322785441, F=0.2322785441, G=0.2322785441
[23] A="DTP1"
    B  =average(C23:G23)   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2121708493
    C:G  =C4*$B$19   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1698753532, D=0.2149443244, E=0.2253448562, F=0.2253448562, G=0.2253448562
[24] A="DTP3"
    B  =average(C24:G24)   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1823559914
    C:G  =C5*$B$19   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1456074456, D=0.1837427289, E=0.1906764168, F=0.1941432608, G=0.1976101047
[25] A="MCV1"
    B  =average(C25:G25)   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1768090411
    C:G  =C6*$B$19   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1456074456, D=0.1768090411, E=0.1872095729, F=0.1872095729, G=0.1872095729
[26] A="HiB3"
    B  =average(C26:G26)   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1823559914
    C:G  =C7*$B$19   <- as written in C26  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1456074456, D=0.1837427289, E=0.1906764168, F=0.1941432608, G=0.1976101047
[27] A="Rotavirus"
    B  =average(C27:G27)   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:G  =C8*$B$19   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0
[28] A="PCV3"
    B  =average(C28:G28)   <- as written in B28  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1733421971
    C:G  =C9*$B$19   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1248063819, D=0.1698753532, E=0.1837427289, F=0.1906764168, G=0.1976101047
[30] E="Coverage according to UNICEF/WHO data, with adjustments for vaccines with multiple doses" [note]
    A:C  ='Vaccine efficacy data'!A16   <- as written in A30  (pattern 1 of 2 in this row)
        values: A=Vaccine, B=Vaccine efficacy (VE), C=Relative risk (RR, equals 1 - VE)
    D  ='Vaccine efficacy data'!G16   <- as written in D30  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: D=Percent of all vaccine-preventable death…
[31]
    A:C  ='Vaccine efficacy data'!A17   <- as written in A31  (pattern 1 of 3 in this row)
        values: A=PCV vaccine (three doses), B=0.58, C=0.42
    D  ='Vaccine efficacy data'!G17   <- as written in D31  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.3972733753
    E  =B28+($B$47*(B23-B28))   <- as written in E31  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.1995515373
[32]
    A:C  ='Vaccine efficacy data'!A18   <- as written in A32  (pattern 1 of 3 in this row)
        values: A=DTP vaccine (3 doses), B=0.84, C=0.16
    D  ='Vaccine efficacy data'!G18   <- as written in D32  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.1785209909
    E  =B24+($B$47*(B23-B24))   <- as written in E32  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.2024810204
[33]
    A:C  ='Vaccine efficacy data'!A19   <- as written in A33  (pattern 1 of 3 in this row)
        values: A=HiB vaccine (3 doses), B=0.82, C=0.18
    D  ='Vaccine efficacy data'!G19   <- as written in D33  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.02600204507
    E  =B26+($B$47*(B23-B26))   <- as written in E33  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.2024810204
[34]
    A:C  ='Vaccine efficacy data'!A20   <- as written in A34  (pattern 1 of 3 in this row)
        values: A=Measles vaccine, B=0.85, C=0.15
    D  ='Vaccine efficacy data'!G20   <- as written in D34  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.04895460633
    E  =B25   <- as written in E34  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.1768090411
[35]
    A:C  ='Vaccine efficacy data'!A21   <- as written in A35  (pattern 1 of 3 in this row)
        values: A=BCG vaccine, B=0.85, C=0.15
    D  ='Vaccine efficacy data'!G21   <- as written in D35  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.06268114498
    E  =B22   <- as written in E35  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.2204912747
[36]
    A:C  ='Vaccine efficacy data'!A22   <- as written in A36  (pattern 1 of 3 in this row)
        values: A=Rotavirus vaccine, B=0.46, C=0.54
    D  ='Vaccine efficacy data'!G22   <- as written in D36  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.2865678374
    E  =B27   <- as written in E36  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0
[37]
    A  ='Vaccine efficacy data'!A23   <- as written in A37
        values: A=
[38] A="VE weighted by coverage"
    B  =sumproduct(B31:B36,D31:D36,E31:E36)   <- as written in B38  fmt 0.00
        values: B=0.09976600992
[39] A="VE with 100% coverage"
    B  =sumproduct(B31:B36,D31:D36)   <- as written in B39  fmt 0.00
        values: B=0.6284094608
[40] A="Effective coverage rate"
    B  =B38/B39   <- as written in B40  fmt 0%
        values: B=0.1587595607
[43] A="Percent of vaccine efficacy from 1 dose" | C="Guess" [note]
    B  entered values: B=0.4  fmt 0%
[44] A="Percent of vacine efficacy from 2 doses" | C="Guess" [note]
    B  entered values: B=0.95  fmt 0%
[45] A="Percent of vaccine efficacy from 3 doses" | C="Guess" [note]
    B  entered values: B=1  fmt 0%
[47] A="Percent of vaccine efficacy for those receiving 1 but not 3 doses" | C="Assumes half of those receiving 1 but not 3 only receive 1 and half of those receiving 1 but not 3 also receive 2"
    B  =average(B43:B44)   <- as written in B47  fmt 0%
        values: B=0.675
```
