# Vouchers low SDI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD causes of death in U5s in low SDI countries 2019 (https://vizhub.healthdata.org/gbd-results/?params=gbd-api-2019-permalink/b648ff29805fddc79d771689a107f5e8)"
[2] A="Morbidity reduction input" [note] | D="Assumption 4 is currently in use"
    B  entered values: B=0.13802  fmt 0.00%
[4] B="GBD share of all-cause mortality" | C="Assumption 1" | D="Assumption 2" | E="Assumption 3" | F="Assumption 4" | G="1 and 5" | H="1 and 6" | I="1 and 7" | J="2 and 5" | K="2 and 6" | L="2 and 7" | M="3 and 5" | N="3 and 6" | O="3 and 7" | P="4 and 5" | Q="4 and 6" | R="4 and 7"
[5] A="Neonatal sepsis"
    B  entered values: B=0.0418  fmt 0.0%
    E  =B5*B$2/2   <- as written in E5  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.002884618
    F  =$B5*B$2   <- as written in F5  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.005769236
    M  =E5*1.5   <- as written in M5  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.004326927
    N  =E5*2   <- as written in N5  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.005769236
    O  =E5*3   <- as written in O5  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.008653854
    P  =F5*1.5   <- as written in P5  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.008653854
    Q  =F5*2   <- as written in Q5  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.011538472
    R  =F5*3   <- as written in R5  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.017307708
    C:D,G:L  EMPTY (no value, no formula)
[6] A="Other neonatal disorders"
    B  entered values: B=0.0581  fmt 0.00%
    E  =B6*B$2/4   <- as written in E6  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.0020047405
    F  =$B6*B2/2   <- as written in F6  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.004009481
    M  =E6*1.5   <- as written in M6  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.00300711075
    N  =E6*2   <- as written in N6  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.004009481
    O  =E6*3   <- as written in O6  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.0060142215
    P  =F6*1.5   <- as written in P6  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.0060142215
    Q  =F6*2   <- as written in Q6  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.008018962
    R  =F6*3   <- as written in R6  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.012028443
    C:D,G:L  EMPTY (no value, no formula)
[7] A="Respiratory infections, incl TB"
    B  entered values: B=0.1524  fmt 0.0%
    D  =B7*B$2   <- as written in D7  (pattern 1 of 12 in this row)  fmt 0.0%
        values: D=0.021034248
    E  =B7*B2   <- as written in E7  (pattern 2 of 12 in this row)  fmt 0.0%
        values: E=0.021034248
    F  =$B7*B$2   <- as written in F7  (pattern 3 of 12 in this row)  fmt 0.0%
        values: F=0.021034248
    J  =$B7*B2*1.5   <- as written in J7  (pattern 4 of 12 in this row)  fmt 0.0%
        values: J=0.031551372
    K  =$B7*B$2*2   <- as written in K7  (pattern 5 of 12 in this row)  fmt 0.0%
        values: K=0.042068496
    L  =$B7*B2*3   <- as written in L7  (pattern 6 of 12 in this row)  fmt 0.0%
        values: L=0.063102744
    M  =E7*1.5   <- as written in M7  (pattern 7 of 12 in this row)  fmt 0.0%
        values: M=0.031551372
    N  =E7*2   <- as written in N7  (pattern 8 of 12 in this row)  fmt 0.0%
        values: N=0.042068496
    O  =E7*3   <- as written in O7  (pattern 9 of 12 in this row)  fmt 0.0%
        values: O=0.063102744
    P  =F7*1.5   <- as written in P7  (pattern 10 of 12 in this row)  fmt 0.0%
        values: P=0.031551372
    Q  =F7*2   <- as written in Q7  (pattern 11 of 12 in this row)  fmt 0.0%
        values: Q=0.042068496
    R  =F7*3   <- as written in R7  (pattern 12 of 12 in this row)  fmt 0.0%
        values: R=0.063102744
    C,G:I  EMPTY (no value, no formula)
[8] A="Enteric infections"
    B  entered values: B=0.1449  fmt 0.0%
    C  =B8*B2   <- as written in C8  (pattern 1 of 16 in this row)  fmt 0.0%
        values: C=0.019999098
    D  =B8*B$2   <- as written in D8  (pattern 2 of 16 in this row)  fmt 0.0%
        values: D=0.019999098
    E  =B8*B2   <- as written in E8  (pattern 3 of 16 in this row)  fmt 0.0%
        values: E=0.019999098
    F  =$B8*B$2   <- as written in F8  (pattern 4 of 16 in this row)  fmt 0.0%
        values: F=0.019999098
    G  =$B8*B2*1.5   <- as written in G8  (pattern 5 of 16 in this row)  fmt 0.0%
        values: G=0.029998647
    H  =$B8*B2*2   <- as written in H8  (pattern 6 of 16 in this row)  fmt 0.0%
        values: H=0.039998196
    I  =$B8*B2*3   <- as written in I8  (pattern 7 of 16 in this row)  fmt 0.0%
        values: I=0.059997294
    J  =$B8*B2*1.5   <- as written in J8  (pattern 8 of 16 in this row)  fmt 0.0%
        values: J=0.029998647
    K  =$B8*B$2*2   <- as written in K8  (pattern 9 of 16 in this row)  fmt 0.0%
        values: K=0.039998196
    L  =$B8*B2*3   <- as written in L8  (pattern 10 of 16 in this row)  fmt 0.0%
        values: L=0.059997294
    M  =E8*1.5   <- as written in M8  (pattern 11 of 16 in this row)  fmt 0.0%
        values: M=0.029998647
    N  =E8*2   <- as written in N8  (pattern 12 of 16 in this row)  fmt 0.0%
        values: N=0.039998196
    O  =E8*3   <- as written in O8  (pattern 13 of 16 in this row)  fmt 0.0%
        values: O=0.059997294
    P  =F8*1.5   <- as written in P8  (pattern 14 of 16 in this row)  fmt 0.0%
        values: P=0.029998647
    Q  =F8*2   <- as written in Q8  (pattern 15 of 16 in this row)  fmt 0.0%
        values: Q=0.039998196
    R  =F8*3   <- as written in R8  (pattern 16 of 16 in this row)  fmt 0.0%
        values: R=0.059997294
[9] A="NTDs and malaria"
    B  entered values: B=0.1012  fmt 0.0%
    E  =B9*B$2/2   <- as written in E9  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.006983812
    F  =$B9*B$2   <- as written in F9  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.013967624
    M  =E9*1.5   <- as written in M9  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.010475718
    N  =E9*2   <- as written in N9  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.013967624
    O  =E9*3   <- as written in O9  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.020951436
    P  =F9*1.5   <- as written in P9  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.020951436
    Q  =F9*2   <- as written in Q9  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.027935248
    R  =F9*3   <- as written in R9  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.041902872
    C:D,G:L  EMPTY (no value, no formula)
[10] A="HIV/AIDS and STDs"
    B  entered values: B=0.027  fmt 0.0%
    E  =B10*B$2/2   <- as written in E10  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.00186327
    F  =$B10*B$2   <- as written in F10  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.00372654
    M  =E10*1.5   <- as written in M10  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.002794905
    N  =E10*2   <- as written in N10  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.00372654
    O  =E10*3   <- as written in O10  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.00558981
    P  =F10*1.5   <- as written in P10  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.00558981
    Q  =F10*2   <- as written in Q10  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.00745308
    R  =F10*3   <- as written in R10  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.01117962
    C:D,G:L  EMPTY (no value, no formula)
[11] A="Other infectious diseases"
    B  entered values: B=0.0874  fmt 0.0%
    E  =B11*B$2/2   <- as written in E11  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.006031474
    F  =$B11*B$2   <- as written in F11  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.012062948
    M  =E11*1.5   <- as written in M11  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.009047211
    N  =E11*2   <- as written in N11  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.012062948
    O  =E11*3   <- as written in O11  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.018094422
    P  =F11*1.5   <- as written in P11  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.018094422
    Q  =F11*2   <- as written in Q11  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.024125896
    R  =F11*3   <- as written in R11  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.036188844
    C:D,G:L  EMPTY (no value, no formula)
[12] A="Nutritional deficiencies"
    B  entered values: B=0.025  fmt 0.0%
    E  =B12*B$2/2   <- as written in E12  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.00172525
    F  =$B12*B$2   <- as written in F12  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.0034505
    M  =E12*1.5   <- as written in M12  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.002587875
    N  =E12*2   <- as written in N12  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.0034505
    O  =E12*3   <- as written in O12  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.00517575
    P  =F12*1.5   <- as written in P12  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.00517575
    Q  =F12*2   <- as written in Q12  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.006901
    R  =F12*3   <- as written in R12  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.0103515
    C:D,G:L  EMPTY (no value, no formula)
[13] A="Total definitely infectious"
    B  =sum(B5,B7:B11)   <- as written in B13  fmt 0.0%
        values: B=0.5547
[14] A="Total possibly infectious"
    B  =SUM(B5:B11)   <- as written in B14  fmt 0.0%
        values: B=0.6128
[15] A="Total all-cause mortality explained"
    B  =sum(B5:B12)   <- as written in B15  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.6378
    C:R  =SUM(C5:C12)   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.019999098, D=0.041033346, E=0.0625265105, F=0.084019675, G=0.029998647, H=0.039998196, I=0.059997294, J=0.061550019, K=0.082066692, L=0.123100038, M=0.09378976575, N=0.125053021, O=0.1875795315, P=0.1260295125, Q=0.16803935, R=0.252059025
[18] A="Assumption 1" | B="Only enteric diseases are affected. X% reduction in enteric disease mortality."
[19] A="Assumption 2" | B="Only enteric and respiratory diseases are affected. X% reduction in mortality."
[20] A="Assumption 3" | B="Enteric and respiratory diseases are affected; X% reduction in mortality. All other conditions are affected X/2% as much, except "other neonatal disorders (X/4% reduction; this is under the very rough assumption that half of this category is due to infectious diseases)."
[21] A="Assumption 4" | B="All infectious diseases and nutritional deficiencies are affected. X% reduction in mortality. Half of "other nonatal disorders" are directly or indirectly related to infection (my very rough assumption), so these are reduced by X/2%."
[22] A="Assumption 5" | B="Water quality interventions impact mortality 50% more than morbidity, such that the X% reduction in diarrhea prevalence would equate to a 1.5X% reduction in diarrhea mortality, and correspondingly larger effects on other diseases."
[23] A="Assumption 6" | B="Water quality interventions impact mortality 2 times as much as morbidity, such that the X% reduction in diarrhea prevalence would equate to a 2X% reduction in diarrhea mortality, and correspondingly larger effects on other diseases."
[24] A="Assumption 7" | B="Water quality interventions impact mortality 3 times as much as morbidity, such that the X% reduction in diarrhea prevalence would equate to a 3X% reduction in diarrhea mortality, and correspondingly larger effects on other diseases."
```
