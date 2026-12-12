# YLL per death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Year of Life Lost (YLL) Per Death Sheet"
[2] A="Explanatory note: This sheet calculates the number of years of life lost due to a death at different ages. Three factors are usually taken into account: the age of the person when s/he died (and the implied expected number of years longer that s/he would have lived), the discount rate, and the age-weighting. Uniform age weights imply that all years of life are equally valuable and the 'standard' a…"
[5] B="Input name" | C="Value" | D="Explanation" | H="Age of death" | I="Life expectancy (years)" | K="YLL incorporating discount and age-weighting" [note] | Q="Below are constants for use in calculations - do not change these."
[6] B="Discount rate" | D="This is the discount rate per year." | I="Females" | J="Males" | K="Females" | L="Males" | M="Average" | Q="Age-weight constant C" | S="This is a constant that helps to scale the age weights. It was originally chosen to ensure that total global DALYs remain the same with or without age-weighting." [note]
    C  entered values: C=0.03  fmt 0.00
    R  =VLOOKUP(C7,B15:C20,2)   <- as written in R6
        values: R=0.1658
[7] B="Age-weight parameter beta" | D="This parameter defines the age-weighting. 0.04 is parameter for 'standard' age weights, which imply that the middle of life is more valuable than early childhood or older age. 0.00 gives uniform age weights, implying that all years are equally valuable. For more information on possible age weights, see the table below, and pages 401-403 in Lopez et al. 2006."
    C,H:J  entered values: C=0.04, H=0, I=82.5, J=80
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H7)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I7+$H7))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I7+$H7)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H7)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H7-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I7))   <- as written in K7  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=33.12511639, L=33.01091871
    M  =AVERAGE(K7:L7)   <- as written in M7  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=33.06801755
    E:G  EMPTY (no value, no formula)
[8]
    H:J  entered values: H=5, I=77.95, J=75.38
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H8)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I8+$H8))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I8+$H8)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H8)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H8-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I8))   <- as written in K8  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=36.59441696, L=36.46124515
    M  =AVERAGE(K8:L8)   <- as written in M8  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=36.52783105
[9]
    H:J  entered values: H=15, I=68.02, J=65.41
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H9)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I9+$H9))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I9+$H9)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H9)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H9-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I9))   <- as written in K9  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=36.98655905, L=36.80451944
    M  =AVERAGE(K9:L9)   <- as written in M9  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=36.89553925
[10] Q="Age-weight modulation constant K" | S="This is equal to 1 if some non-uniform age-weighting system is in use, and equal to 0 if not. This is for the purpose of the equation calculating YLL."
    H:J  entered values: H=30, I=53.27, J=50.51
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H10)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I10+$H10))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I10+$H10)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H10)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H10-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I10))   <- as written in K10  (pattern 1 of 3 in this row)  fmt 0.00
        values: K=29.92177965, L=29.62288172
    M  =AVERAGE(K10:L10)   <- as written in M10  (pattern 2 of 3 in this row)  fmt 0.00
        values: M=29.77233069
    R  =IF(C7>0, 1, 0)   <- as written in R10  (pattern 3 of 3 in this row)
        values: R=1
    N:P  EMPTY (no value, no formula)
[11]
    H:J  entered values: H=45, I=38.72, J=35.77
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H11)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I11+$H11))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I11+$H11)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H11)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H11-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I11))   <- as written in K11  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=20.6595843, L=20.16865548
    M  =AVERAGE(K11:L11)   <- as written in M11  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=20.41411989
[12]
    H:J  entered values: H=60, I=24.83, J=21.81
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H12)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I12+$H12))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I12+$H12)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H12)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H12-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I12))   <- as written in K12  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=12.21671653, L=11.47604976
    M  =AVERAGE(K12:L12)   <- as written in M12  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=11.84638314
[13] B="Table below from Lopez et al. 2006, p 403"
    H:J  entered values: H=70, I=16.2, J=13.58
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H13)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I13+$H13))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I13+$H13)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H13)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H13-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I13))   <- as written in K13  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=7.48324316, L=6.691733244
    M  =AVERAGE(K13:L13)   <- as written in M13  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=7.087488202
[14] B="Age-weight parameter beta" | C="Age-weight constant C" | D="Maximum age weight" | E="Age of maximum age weight" | F="Age range for which age weight is >1"
    H:J  entered values: H=80, I=8.9, J=7.45
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H14)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I14+$H14))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I14+$H14)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H14)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H14-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I14))   <- as written in K14  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=3.759954265, L=3.272249897
    M  =AVERAGE(K14:L14)   <- as written in M14  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=3.516102081
[15] E="all equal" | F="none. All years = 1"
    B:D,H:J  entered values: B=0, C=0, D=1, H=90, I=4.25, J=3.54
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H15)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I15+$H15))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I15+$H15)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H15)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H15-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I15))   <- as written in K15  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=1.532475894, L=1.302519277
    M  =AVERAGE(K15:L15)   <- as written in M15  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=1.417497586
    G  EMPTY (no value, no formula)
[16] F="27.2–83.1"
    B:E,H:J  entered values: B=0.02, C=0.0634, D=1.17, E=50, H=100, I=2, J=1.46
    K:L  =('YLL per death'!K*'YLL per death'!Const*EXP('YLL per death'!discount*$H16)/('YLL per death'!discount+'YLL per death'!B)^2)*(EXP(-1*('YLL per death'!discount+'YLL per death'!B)*(I16+$H16))*(-1*('YLL per death'!discount + 'YLL per death'!B)*(I16+$H16)-1)-EXP(-1*('YLL per death'!discount+'YLL per death'!B)*$H16)*(-1*('YLL per death'!discount+'YLL per death'!B)*$H16-1))+((1-'YLL per death'!K)/'YLL per death'!discount)*(1-EXP(-1*'YLL per death'!discount*I16))   <- as written in K16  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=0.5722840729, L=0.4244839024
    M  =AVERAGE(K16:L16)   <- as written in M16  (pattern 2 of 2 in this row)  fmt 0.00
        values: M=0.4983839877
    G  EMPTY (no value, no formula)
[17] F="14.9–63.0"
    B:E  entered values: B=0.03, C=0.1051, D=1.29, E=33.3
[18] F="8.4–54.2"
    B:E  entered values: B=0.04, C=0.1658, D=1.52, E=25
[19] F="5.2–50.7"
    B:E  entered values: B=0.05, C=0.2487, D=1.83, E=20
[20] F="3.5–46.9"
    B:E  entered values: B=0.06, C=0.356, D=2.18, E=16.7
```
