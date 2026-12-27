# Effect Size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study" | B="months" | C="math sd" | D="reading sd" | E="n" | F="average sd" | G="weights" | H="notes" | I="source"
[2] A="Non Malawi OneBillion studies"
[3] A="Outhwaite et al 2020 - Brazil" | H="We consider this less relevant than Pitchford 2015 because of smaller sample size, and the implementation being in a different country."
    B:E,G  entered values: B=2, C=0.5, D=0.5, E=61, G=0.03
    F  =average(C3:D3)   <- as written in F3
        values: F=0.5
[5] A="Malawi Implementations"
[6] A="Pitchford 2015" | H="We consider this only a third as relevant as Pitchford 2019 because of the smaller sample size, and single subject focus"
    B:C,E,G  entered values: B=2, C=0.63, E=318, G=0.05
    F  =average(C6:D6)   <- as written in F6
        values: F=0.63
    D  EMPTY (no value, no formula)
[7] A="Pitchford, Hubber, and Chigeda 2017" | H="We consider this only a third as relevant as Pitchford 2019 because of the smaller sample size, and single subject focus"
    B,D,G  entered values: B=3, D=0.42, G=0.05
    E  =E6   <- as written in E7  (pattern 1 of 2 in this row)
        values: E=318
    F  =average(C7:D7)   <- as written in F7  (pattern 2 of 2 in this row)
        values: F=0.42
    C  EMPTY (no value, no formula)
[8] A="Pitchford, Hubber, and Chigeda 2019" | H="We consider this only half as relevant as the Levesque studies because it was not implemented by IW, and was a shorter time period."
    B,E,G  entered values: B=4, E=2017, G=0.17
    C  =average(0.186,0.619)   <- as written in C8  (pattern 1 of 3 in this row)
        values: C=0.4025
    D  =average(0.325,0.46)   <- as written in D8  (pattern 2 of 3 in this row)
        values: D=0.3925
    F  =average(C8:D8)   <- as written in F8  (pattern 3 of 3 in this row)
        values: F=0.3975
[9] A="Levesque, Bardack, and Chigeda 2020" | H="Most similar to the expected context of implementation (IW in Malawi), and large effect size."
    B:C,E,G  entered values: B=8, C=0.34, E=674, G=0.4
    D  =average(0.15,0.29)   <- as written in D9  (pattern 1 of 2 in this row)
        values: D=0.22
    F  =average(C9:D9)   <- as written in F9  (pattern 2 of 2 in this row)
        values: F=0.28
[10] A="Levesque et al 2022" | H="Longer time than planned due to covid, and smaller sample size than Levesque et al. 2020. We discount the effect for there being a longer treatment, 13 instead of 8 months. We assume that effects are additive."
    B:E,G  entered values: B=13, C=0.54, D=0.37, E=578, G=0.3
    F  =average(C10:D10)*8/13   <- as written in F10
        values: F=0.28
[12] A="Final Estimated Effect"
    F  =sumproduct(F3:F10,G3:G10)   <- as written in F12  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.331075
    G  =sum(G3:G10)   <- as written in G12  (pattern 2 of 2 in this row)
        values: G=1
[14] A="Learning gains adjusted for sample size" | H="Even though our general recommendation would be only a 25% weight on the prior of 0.1 given the adjusted sample size >2000, we increase the weight on the prior to 50% because this is a national scale-up with government involvement." | I="Section III.A of education recommendations"
    F  =0.5*0.1+0.5*F12   <- as written in F14  fmt 0.00
        values: F=0.2155375
[15] A="Implied discount factor"
    F  =F14/F12   <- as written in F15  fmt 0.00%
        values: F=0.6510231821
```
