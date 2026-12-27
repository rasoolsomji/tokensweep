# Salt Iodization

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] B="Salt Iodization"
[4] A="IQ Benefits" | B="Pessimistic (10%)" | C="Middle (50%)" | D="Optimistic (90%)" | E="Note:"
[5] A="IQ effect per beneficiary (SD's)"
    B:C  =4/15   <- as written in B5  (pattern 1 of 2 in this row)
        values: B=0.2666666667, C=0.2666666667
    D  =3.6/15   <- as written in D5  (pattern 2 of 2 in this row)
        values: D=0.24
[6] A="Replicability adjustment"
    B:D  entered values: B=1, C=1, D=1
[7] A="External validity adjustment"
    B:D  entered values: B=1, C=1, D=1
[8] A="%ge of beneficiaries who wouldn't otherwise recieve"
    B:C  entered values: B=1, C=1
    D  =0.66*0.43   <- as written in D8
        values: D=0.2838
[9] A="Adjusted effect per beneficiary (SD's)"
    B:D  =B5*B6*B7*B8   <- as written in B9
        values: B=0.2666666667, C=0.2666666667, D=0.068112
[11] A="Total cost per beneficiary ($'s) per year"
    B:D  entered values: B=4, C=0.5, D=0.075
[12] A="Years of treatment required"
    B:D  entered values: B=15, C=15, D=15
[13] A="Total cost per beneficiary ($'s)"
    B:D  =B11*B12   <- as written in B13
        values: B=60, C=7.5, D=1.125
[15] A="SD's/$"
    B:D  =B9/B13   <- as written in B15  (pattern 1 of 2 in this row)
        values: B=0.004444444444, C=0.03555555556, D=0.060544
    I  =exp(-0.05*J15)   <- as written in I15  (pattern 2 of 2 in this row)
        values: I=0.6065306597
    J  entered values: J=10
    E:H  EMPTY (no value, no formula)
[16] A="SD's/$100"
    B:D  =B15*100   <- as written in B16  (pattern 1 of 2 in this row)
        values: B=0.4444444444, C=3.555555556, D=6.0544
    I  =1/(1+0.05*J15)   <- as written in I16  (pattern 2 of 2 in this row)
        values: I=0.6666666667
    E:H  EMPTY (no value, no formula)
[17]
    I  =I15/I16   <- as written in I17
        values: I=0.9097959896
[18] A="Income benefits"
    I  =I15-I16   <- as written in I18
        values: I=-0.06013600695
[19] A="Annual salary increase per SD"
    B:D  entered values: B=0.01, C=0.1, D=0.25  fmt 0%
[20] A="Proportion of increase that is additional" [note]
    B:D  entered values: B=0.5, C=0.8, D=1  fmt 0%
    I  =exp(-D25*D23)   <- as written in I20
        values: I=0.5488116361
    E:H  EMPTY (no value, no formula)
[21] A="Net increase per SD"
    B:D  =B19*B20   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.005, C=0.08, D=0.25
    I  =1+D24*D25   <- as written in I21  (pattern 2 of 2 in this row)
        values: I=2
    E:H  EMPTY (no value, no formula)
[22] A="ln(income)"
    B:D  =ln(1+B21)   <- as written in B22  (pattern 1 of 2 in this row)
        values: B=0.004987541511, C=0.07696104114, D=0.2231435513
    I  =1/I21   <- as written in I22  (pattern 2 of 2 in this row)
        values: I=0.5
    E:H  EMPTY (no value, no formula)
[23] A="Years till benefit"
    B:D  entered values: B=12, C=12, D=12
    I  =1/(1+D23*D25)   <- as written in I23  fmt 0%
        values: I=0.625
    E:H  EMPTY (no value, no formula)
[24] A="Duration of benefits"
    B:D  entered values: B=2, C=5, D=20
    I  =I23/I20   <- as written in I24
        values: I=1.13882425
    E:H  EMPTY (no value, no formula)
[25] A="Discount rate"
    B:D  entered values: B=0.05, C=0.05, D=0.05  fmt 0%
[26] A="PV of ln(income), per SD"
    B:D  =(-PV(B25,B24,B22,0,1)) * 1/(1+B23*B25)   <- as written in B26  fmt #,##0.000000
        values: B=0.006085988153, C=0.2186631773, D=1.824940604
[27] A="PV of ln(income), per $"
    B:D  =B26*B15   <- as written in B27  (pattern 1 of 2 in this row)
        values: B=2.704883624e-05, C=0.00777469075, D=0.1104892039
    I  =D22*D24   <- as written in I27  (pattern 2 of 2 in this row)
        values: I=4.462871026
    E:H  EMPTY (no value, no formula)
[28] A="PV of ln(income), per treatment"
    B:D  =B27*B13   <- as written in B28  (pattern 1 of 2 in this row)
        values: B=0.001622930174, C=0.05831018063, D=0.1243003544
    I  =(-PV(D25,D24,D21,0,1)) * exp(-D25*D23)   <- as written in I28  (pattern 2 of 2 in this row)  fmt #,##0.000000
        values: I=1.795344087
    E:H  EMPTY (no value, no formula)
[29]
    I  =I28*D15   <- as written in I29
        values: I=0.1086973124
[30]
    I  =I29*D13   <- as written in I30
        values: I=0.1222844765
[32] A="GiveWell CEA:"
[33] A="https://www.givewell.org/international/technical/programs/salt-iodization"
```
