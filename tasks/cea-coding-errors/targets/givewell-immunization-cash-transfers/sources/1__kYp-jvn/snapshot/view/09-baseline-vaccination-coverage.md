# Baseline vaccination coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Vaccination coverage from Sindh"
[2] B="Coverage based on IRD data for Sindh (among those enrolled in ZM-EIR)" [note] | C="Percent of birth cohort enrolled in ZM-EIR" [note] | D="Coverage among those not enrolled in ZM-EIR" [note] | E="Coverage in Sindh" [note]
[3] A="PCV1"
    B,D  entered values: B=0.93, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B3*C3)+((1-C3)*D3)   <- as written in E3  fmt 0%
        values: E=0.93
[4] A="PCV2"
    B,D  entered values: B=0.84, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B4*C4)+((1-C4)*D4)   <- as written in E4  fmt 0%
        values: E=0.84
[5] A="PCV3"
    B,D  entered values: B=0.76, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B5*C5)+((1-C5)*D5)   <- as written in E5  fmt 0%
        values: E=0.76
[6] A="DTP1"
    B,D  entered values: B=0.94, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B6*C6)+((1-C6)*D6)   <- as written in E6  fmt 0%
        values: E=0.94
[7] A="DTP2"
    B,D  entered values: B=0.84, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B7*C7)+((1-C7)*D7)   <- as written in E7  fmt 0%
        values: E=0.84
[8] A="DTP3"
    B,D  entered values: B=0.76, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B8*C8)+((1-C8)*D8)   <- as written in E8  fmt 0%
        values: E=0.76
[9] A="HiB1"
    B,D  entered values: B=0.94, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B9*C9)+((1-C9)*D9)   <- as written in E9  fmt 0%
        values: E=0.94
[10] A="HiB2"
    B,D  entered values: B=0.84, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B10*C10)+((1-C10)*D10)   <- as written in E10  fmt 0%
        values: E=0.84
[11] A="HiB3"
    B,D  entered values: B=0.76, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B11*C11)+((1-C11)*D11)   <- as written in E11  fmt 0%
        values: E=0.76
[12] A="MCV1"
    B,D  entered values: B=0.74, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B12*C12)+((1-C12)*D12)   <- as written in E12  fmt 0%
        values: E=0.74
[13] A="MCV2"
    B,D  entered values: B=0.68, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B13*C13)+((1-C13)*D13)   <- as written in E13  fmt 0%
        values: E=0.68
[14] A="BCG"
    B,D  entered values: B=0.95, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B14*C14)+((1-C14)*D14)   <- as written in E14  fmt 0%
        values: E=0.95
[15] A="Rota1"
    B,D  entered values: B=0.82, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B15*C15)+((1-C15)*D15)   <- as written in E15  fmt 0%
        values: E=0.82
[16] A="Rota2"
    B,D  entered values: B=0.71, D=0  fmt 0%
    C  entered values: C=1  fmt 0.0%
    E  =(B16*C16)+((1-C16)*D16)   <- as written in E16  fmt 0%
        values: E=0.71
[18] E="Coverage according to IRD data for Sindh, with adjustments for partial vaccination"
    A:C  ='Vaccine efficacy data'!A16   <- as written in A18  (pattern 1 of 2 in this row)
        values: A=Vaccine, B=Vaccine efficacy (VE), C=Relative risk (RR, equals 1 - VE)
    D  ='Vaccine efficacy data'!G16   <- as written in D18  (pattern 2 of 2 in this row)
        values: D=Percent of all vaccine-preventable death…
[19] A="PCV vaccine (3 doses)"
    B:C  ='Vaccine efficacy data'!B17   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.58, C=0.42
    D  ='Vaccine efficacy data'!G17   <- as written in D19  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.2748542005
    E  =(E5*B35)+((E4-E5)*B34)+((E3-E4)*B33)   <- as written in E19  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.872
[20] A="DTP vaccine (3 doses)"
    B:C  ='Vaccine efficacy data'!B18   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.84, C=0.16
    D  ='Vaccine efficacy data'!G18   <- as written in D20  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.158602092
    E  =(E8*B35)+((E7-E8)*B34)+((E6-E7)*B33)   <- as written in E20  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.876
[21] A="HiB vaccine (3 doses)"
    B:C  ='Vaccine efficacy data'!B19   <- as written in B21  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.82, C=0.18
    D  ='Vaccine efficacy data'!G19   <- as written in D21  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.04336175154
    E  =(E11*B35)+((E10-E11)*B34)+((E9-E10)*B33)   <- as written in E21  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.876
[22] A="Measles vaccine (2 doses)"
    B:C  ='Vaccine efficacy data'!B20   <- as written in B22  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.9, C=0.1
    D  ='Vaccine efficacy data'!G20   <- as written in D22  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.3206690477
    E  =(E13*B40)+((E12-E13)*B39)   <- as written in E22  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.7208
[23] A="BCG vaccine"
    B:C  ='Vaccine efficacy data'!B21   <- as written in B23  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.85, C=0.15
    D  ='Vaccine efficacy data'!G21   <- as written in D23  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.07447999556
    E  =E14   <- as written in E23  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.95
[24] A="Rotavirus vaccine (2 doses)"
    B:C  ='Vaccine efficacy data'!B22   <- as written in B24  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.46, C=0.54
    D  ='Vaccine efficacy data'!G22   <- as written in D24  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.1280329126
    E  =(E16*B40)+((E15-E16)*B39)   <- as written in E24  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.7848
[25]
    A  ='Vaccine efficacy data'!A23   <- as written in A25
        values: A=
[26] A="Effective coverage rate"
    B  =sumproduct(D19:D24,E19:E24)   <- as written in B26  fmt 0.0%
        values: B=0.818967665
[29] A="Partial vaccination efficacy"
[31] A="Vaccines with three doses"
[32] A="Doses" | B="Value" | C="Notes"
[33] A="Percent of vaccine efficacy from 1 dose" | C="Guess" [note]
    B  entered values: B=0.4  fmt 0%
[34] A="Percent of vacine efficacy from 2 doses" | C="Guess" [note]
    B  entered values: B=0.95  fmt 0%
[35] A="Percent of vaccine efficacy from 3 doses" | C="Guess" [note]
    B  entered values: B=1  fmt 0%
[37] A="Vaccines with two doses"
[38] A="Doses" | B="Value" | C="Notes"
[39] A="Percent of vaccine efficacy from 1 dose" | C="Guess" [note]
    B  entered values: B=0.68  fmt 0%
[40] A="Percent of vacine efficacy from 2 doses" | C="Guess" [note]
    B  entered values: B=1  fmt 0%
```
