# Conventional Education Charitie

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] B="Winning Start" | F="Educational Initiatives"
[4] A="Test score benefits" | B="Pessimistic (10%)" | C="Middle (50%)" | D="Optimistic (90%)" | E="Note:" | I="Note:"
    F  =$B$4   <- as written in F4  (pattern 1 of 3 in this row)
        values: F=Pessimistic (10%)
    G  =$C$4   <- as written in G4  (pattern 2 of 3 in this row)
        values: G=Middle (50%)
    H  =$D$4   <- as written in H4  (pattern 3 of 3 in this row)
        values: H=Optimistic (90%)
[5] A="Effect per beneficiary (SD's)" | E="Based on TaRL evidence base Intervention spec: daily remedial sessions in literacy for 1 hour. More details here: https://drive.google.com/file/d/15Qd0-ZGkg-BUkgevkC61sW_Gi2VE-Lq-/view?usp=sharing" | I="Based on midline RCT results"
    B:D,F:H  entered values: B=0.05, C=0.15, D=0.3, F=0.1, G=0.2, H=0.3
[6] A="Replicability adjustment"
    B:D,F:H  entered values: B=1, C=1, D=1, F=1, G=1, H=1
    E  EMPTY (no value, no formula)
[7] A="Effect per beneficiary (SD's)"
    B:D,F:H  =B5*B6   <- as written in B7
        values: B=0.05, C=0.15, D=0.3, F=0.1, G=0.2, H=0.3
    E  EMPTY (no value, no formula)
[9] A="Cost per beneficiary ($'s)"
    B:D,F:H  entered values: B=8, C=10.92, D=12, F=50, G=37.5, H=25
    E  EMPTY (no value, no formula)
[10] A="Govt cost per beneficiary ($'s)" | E="2M total govt investment expected for 18/19."
    B:D,F:H  entered values: B=0, C=50, D=0, F=0, G=0, H=0
[11] A="Relative value of govt $'s"
    B:D,F:H  entered values: B=0, C=0, D=0, F=1, G=1, H=1
    E  EMPTY (no value, no formula)
[12] A="Total cost"
    B:D,F:H  =B9+B10*B11   <- as written in B12
        values: B=8, C=10.92, D=12, F=50, G=37.5, H=25
    E  EMPTY (no value, no formula)
[14] A="SD's/$"
    B:D,F:H  =B7/B12*1   <- as written in B14
        values: B=0.00625, C=0.01373626374, D=0.025, F=0.002, G=0.005333333333, H=0.012
    E  EMPTY (no value, no formula)
[15] A="SD's/$100"
    B:D,F:H  =B14*100   <- as written in B15
        values: B=0.625, C=1.373626374, D=2.5, F=0.2, G=0.5333333333, H=1.2
    E  EMPTY (no value, no formula)
[16] A="Income benefits"
[17] A="Annual salary increase per SD" | E="Context-dependent: should consider education-level, test type, persistence of test score increase, country, labor market"
    B:D,F:H  entered values: B=0.01, C=0.1, D=0.25, F=0.01, G=0.1, H=0.25  fmt 0%
[18] A="Proportion of increase that is additional"
    B:D,F:H  entered values: B=0.5, C=0.8, D=1, F=0.5, G=0.8, H=1  fmt 0%
    E  EMPTY (no value, no formula)
[19] A="Net increase per SD"
    B:D,F:H  =B17*B18   <- as written in B19  fmt 0%
        values: B=0.005, C=0.08, D=0.25, F=0.005, G=0.08, H=0.25
    E  EMPTY (no value, no formula)
[20] A="ln(income)"
    B:D,F:H  =ln(1+B19)   <- as written in B20
        values: B=0.004987541511, C=0.07696104114, D=0.2231435513, F=0.004987541511, G=0.07696104114, H=0.2231435513
    E  EMPTY (no value, no formula)
[21] A="Years till benefit"
    B:D,F:H  entered values: B=8, C=8, D=8, F=8, G=8, H=8
    E  EMPTY (no value, no formula)
[22] A="Duration of benefits"
    B:D,F:H  entered values: B=2, C=5, D=20, F=2, G=5, H=20
    E  EMPTY (no value, no formula)
[23] A="Discount rate"
    B:D,F:H  entered values: B=0.05, C=0.05, D=0.05, F=0.05, G=0.05, H=0.05  fmt 0%
    E  EMPTY (no value, no formula)
[24] A="PV of ln(income), per SD"
    B:D,F:H  =(-PV(B23,B22,B20,0,1)) * 1/(1+B21*B23)   <- as written in B24  fmt #,##0.000000
        values: B=0.006955415032, C=0.2499007741, D=2.085646405, F=0.006955415032, G=0.2499007741, H=2.085646405
    E  EMPTY (no value, no formula)
[25] A="PV of ln(income), per $"
    B:D,F:H  =B24*B14   <- as written in B25
        values: B=4.347134395e-05, C=0.003432702941, D=0.05214116012, F=1.391083006e-05, G=0.001332804129, H=0.02502775686
    E  EMPTY (no value, no formula)
[27] A="Cost per unit of ln(income)"
    B:D,F:H  =1/B25   <- as written in B27
        values: B=23003.65963, C=291.3156242, D=19.17870638, F=71886.43635, G=750.2977959, H=39.95563828
    E  EMPTY (no value, no formula)
[28] A="Cost to double income"
    B:D,F:H  =B27*ln(2)   <- as written in B28
        values: B=15944.92182, C=201.9246036, D=13.29366625, F=49827.88068, G=520.0668018, H=27.69513802
    E  EMPTY (no value, no formula)
[46] L="tarl org cost-effectiveness at scale"
```
