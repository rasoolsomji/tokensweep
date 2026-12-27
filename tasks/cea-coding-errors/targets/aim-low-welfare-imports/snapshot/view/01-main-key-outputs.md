# Main - Key Outputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effectiveness" | C="All countries" | D="Lower-welfare countries" | E="Non-agreement countries" | F="Lower-welfare, non-agreement countries" | N="All countries" | O="Lower-welfare countries" | P="Non-agreement countries" | Q="Lower-welfare, non-agreement countries"
[2] C="Scenario 1" | D="Scenario 2" | E="Scenario 3" | F="Scenario 4" | J="Probability of success"
[3] C="Animal-years improved annually (in expectation)" | J="(increase due to one extra organisation)" | N="Animal-years improved annually (if ask successful)"
[4] H="=" | L="x"
    C:F  ='Main - Effectiveness'!G90   <- as written in C4  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=3860114.091, D=808199.0011, E=923253.2129, F=670544.4265
    J  ='Main - Effectiveness'!B77   <- as written in J4  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.05
    N:Q  ='Main - Effectiveness'!G85   <- as written in N4  (pattern 3 of 3 in this row)  fmt #,##0
        values: N=77202281.82, O=16163980.02, P=18465064.26, Q=13410888.53
    G,I,K,M  EMPTY (no value, no formula)
[7] C="Breakdown by species"
[8] B="Chickens and other birds (meat)"
    C:F  ='Main - Effectiveness'!G95   <- as written in C8  fmt 0.0%
        values: C=0.7121401898, D=0.8746736577, E=0.8131201362, F=0.9112640031
[9] B="Sheep (wool)"
    C:F  ='Main - Effectiveness'!G96   <- as written in C9  fmt 0.0%
        values: C=0.06469506631, D=0.07809012318, E=0.1202392089, F=0.07855431381
[10] B="Sheep (meat)"
    C:F  ='Main - Effectiveness'!G97   <- as written in C10  fmt 0.0%
        values: C=0.03549455744, D=0.02674399478, E=0.003504427518, F=0.00153129142
[11] B="Chickens (eggs)"
    C:F  ='Main - Effectiveness'!G98   <- as written in C11  fmt 0.0%
        values: C=0.07223533011, D=0.007526798445, E=0.001544502015, F=0.00211026365
[12] B="Other"
    C:F  ='Main - Effectiveness'!G99   <- as written in C12  fmt 0.0%
        values: C=0.01659427969, D=0.00492070953, E=0.05192706932, F=0.005525447345
[13] B="Pigs"
    C:F  ='Main - Effectiveness'!G100   <- as written in C13  fmt 0.0%
        values: C=0.06664194911, D=0.003759577546, E=0.0005145992793, F=0.0006833651493
[14] B="Cows (dairy)"
    C:F  ='Main - Effectiveness'!G101   <- as written in C14  fmt 0.0%
        values: C=0.008758903565, D=0.003147919117, E=0.0001569299774, F=5.557200394e-06
[15] B="Cows (meat)"
    C:F  ='Main - Effectiveness'!G102   <- as written in C15  fmt 0.0%
        values: C=0.02343972394, D=0.001137219728, E=0.008993126758, F=0.0003257583089
[17] A="Cost"
[18] C="Cost of running this campaign for 18 months (GBP)"
[19]
    D  ='Main - Cost'!B28   <- as written in D19  fmt #,##0.00
        values: D=626103.11
[23] A="Cost-effectiveness" | C="Animal-years improved per year, per GBP"
[24]
    C:F  =C4/$D$19   <- as written in C24  fmt #,##0.00
        values: C=6.165300937, D=1.2908401, E=1.474602503, F=1.070980827
[30] C="Corporate campaigns: An illustrative comparison"
[31] C="Animal-years improved per year, per GBP"
[32] C="in corporate campaigns"
[33] C="Mean"
    D  ='Main - Cost'!G20   <- as written in D33  fmt #,##0.00
        values: D=3.693693694
[34] C="Lower"
    D  ='Main - Cost'!H20   <- as written in D34  fmt #,##0.00
        values: D=0.8738738739
[35] C="Upper"
    D  ='Main - Cost'!I20   <- as written in D35  fmt #,##0.00
        values: D=10.81081081
```
