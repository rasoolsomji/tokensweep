# Vouchers Kenya

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD causes of death in under-5s in Kenya 2019 (https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/5ef0e5c5dc4f9389d6a58f5c91940a95)"
[2] A="Morbidity reduction input" [note] | D="Assumption 4 is currently in use"
    B  entered values: B=0.13802  fmt 0.0%
[4] B="GBD share of all-cause mortality" | C="Assumption 1" | D="Assumption 2" | E="Assumption 3" | F="Assumption 4" | G="1 and 5" | H="1 and 6" | I="1 and 7" | J="2 and 5" | K="2 and 6" | L="2 and 7" | M="3 and 5" | N="3 and 6" | O="3 and 7" | P="4 and 5" | Q="4 and 6" | R="4 and 7"
[5] A="Neonatal sepsis"
    B  entered values: B=0.0621  fmt 0.0%
    E  =B5*B$2/2   <- as written in E5  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.004285521
    F  =$B5*B$2   <- as written in F5  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.008571042
    M  =E5*1.5   <- as written in M5  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.0064282815
    N  =E5*2   <- as written in N5  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.008571042
    O  =E5*3   <- as written in O5  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.012856563
    P  =F5*1.5   <- as written in P5  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.012856563
    Q  =F5*2   <- as written in Q5  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.017142084
    R  =F5*3   <- as written in R5  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.025713126
    C:D,G:L  EMPTY (no value, no formula)
[6] A="Other neonatal disorders"
    B  entered values: B=0.0701  fmt 0.00%
    E  =B6*B$2/4   <- as written in E6  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.0024188005
    F  =$B6*B2/2   <- as written in F6  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.004837601
    M  =E6*1.5   <- as written in M6  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.00362820075
    N  =E6*2   <- as written in N6  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.004837601
    O  =E6*3   <- as written in O6  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.0072564015
    P  =F6*1.5   <- as written in P6  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.0072564015
    Q  =F6*2   <- as written in Q6  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.009675202
    R  =F6*3   <- as written in R6  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.014512803
    C:D,G:L  EMPTY (no value, no formula)
[7] A="Respiratory infections, incl TB"
    B  entered values: B=0.1253  fmt 0.0%
    D  =B7*B$2   <- as written in D7  (pattern 1 of 12 in this row)  fmt 0.0%
        values: D=0.017293906
    E  =B7*B2   <- as written in E7  (pattern 2 of 12 in this row)  fmt 0.0%
        values: E=0.017293906
    F  =$B7*B$2   <- as written in F7  (pattern 3 of 12 in this row)  fmt 0.0%
        values: F=0.017293906
    J  =$B7*B2*1.5   <- as written in J7  (pattern 4 of 12 in this row)  fmt 0.0%
        values: J=0.025940859
    K  =$B7*B$2*2   <- as written in K7  (pattern 5 of 12 in this row)  fmt 0.0%
        values: K=0.034587812
    L  =$B7*B2*3   <- as written in L7  (pattern 6 of 12 in this row)  fmt 0.0%
        values: L=0.051881718
    M  =E7*1.5   <- as written in M7  (pattern 7 of 12 in this row)  fmt 0.0%
        values: M=0.025940859
    N  =E7*2   <- as written in N7  (pattern 8 of 12 in this row)  fmt 0.0%
        values: N=0.034587812
    O  =E7*3   <- as written in O7  (pattern 9 of 12 in this row)  fmt 0.0%
        values: O=0.051881718
    P  =F7*1.5   <- as written in P7  (pattern 10 of 12 in this row)  fmt 0.0%
        values: P=0.025940859
    Q  =F7*2   <- as written in Q7  (pattern 11 of 12 in this row)  fmt 0.0%
        values: Q=0.034587812
    R  =F7*3   <- as written in R7  (pattern 12 of 12 in this row)  fmt 0.0%
        values: R=0.051881718
    C,G:I  EMPTY (no value, no formula)
[8] A="Enteric infections"
    B  entered values: B=0.1735  fmt 0.0%
    C  =B8*B2   <- as written in C8  (pattern 1 of 16 in this row)  fmt 0.0%
        values: C=0.02394647
    D  =B8*B$2   <- as written in D8  (pattern 2 of 16 in this row)  fmt 0.0%
        values: D=0.02394647
    E  =B8*B2   <- as written in E8  (pattern 3 of 16 in this row)  fmt 0.0%
        values: E=0.02394647
    F  =$B8*B$2   <- as written in F8  (pattern 4 of 16 in this row)  fmt 0.0%
        values: F=0.02394647
    G  =$B8*B2*1.5   <- as written in G8  (pattern 5 of 16 in this row)  fmt 0.0%
        values: G=0.035919705
    H  =$B8*B2*2   <- as written in H8  (pattern 6 of 16 in this row)  fmt 0.0%
        values: H=0.04789294
    I  =$B8*B2*3   <- as written in I8  (pattern 7 of 16 in this row)  fmt 0.0%
        values: I=0.07183941
    J  =$B8*B2*1.5   <- as written in J8  (pattern 8 of 16 in this row)  fmt 0.0%
        values: J=0.035919705
    K  =$B8*B$2*2   <- as written in K8  (pattern 9 of 16 in this row)  fmt 0.0%
        values: K=0.04789294
    L  =$B8*B2*3   <- as written in L8  (pattern 10 of 16 in this row)  fmt 0.0%
        values: L=0.07183941
    M  =E8*1.5   <- as written in M8  (pattern 11 of 16 in this row)  fmt 0.0%
        values: M=0.035919705
    N  =E8*2   <- as written in N8  (pattern 12 of 16 in this row)  fmt 0.0%
        values: N=0.04789294
    O  =E8*3   <- as written in O8  (pattern 13 of 16 in this row)  fmt 0.0%
        values: O=0.07183941
    P  =F8*1.5   <- as written in P8  (pattern 14 of 16 in this row)  fmt 0.0%
        values: P=0.035919705
    Q  =F8*2   <- as written in Q8  (pattern 15 of 16 in this row)  fmt 0.0%
        values: Q=0.04789294
    R  =F8*3   <- as written in R8  (pattern 16 of 16 in this row)  fmt 0.0%
        values: R=0.07183941
[9] A="NTDs and malaria"
    B  entered values: B=0.0878  fmt 0.0%
    E  =B9*B$2/2   <- as written in E9  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.006059078
    F  =$B9*B$2   <- as written in F9  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.012118156
    M  =E9*1.5   <- as written in M9  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.009088617
    N  =E9*2   <- as written in N9  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.012118156
    O  =E9*3   <- as written in O9  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.018177234
    P  =F9*1.5   <- as written in P9  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.018177234
    Q  =F9*2   <- as written in Q9  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.024236312
    R  =F9*3   <- as written in R9  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.036354468
    C:D,G:L  EMPTY (no value, no formula)
[10] A="HIV/AIDS and STDs"
    B  entered values: B=0.0646  fmt 0.0%
    E  =B10*B$2/2   <- as written in E10  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.004458046
    F  =$B10*B$2   <- as written in F10  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.008916092
    M  =E10*1.5   <- as written in M10  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.006687069
    N  =E10*2   <- as written in N10  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.008916092
    O  =E10*3   <- as written in O10  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.013374138
    P  =F10*1.5   <- as written in P10  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.013374138
    Q  =F10*2   <- as written in Q10  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.017832184
    R  =F10*3   <- as written in R10  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.026748276
    C:D,G:L  EMPTY (no value, no formula)
[11] A="Other infectious diseases"
    B  entered values: B=0.061  fmt 0.0%
    E  =B11*B$2/2   <- as written in E11  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.00420961
    F  =$B11*B$2   <- as written in F11  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.00841922
    M  =E11*1.5   <- as written in M11  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.006314415
    N  =E11*2   <- as written in N11  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.00841922
    O  =E11*3   <- as written in O11  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.01262883
    P  =F11*1.5   <- as written in P11  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.01262883
    Q  =F11*2   <- as written in Q11  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.01683844
    R  =F11*3   <- as written in R11  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.02525766
    C:D,G:L  EMPTY (no value, no formula)
[12] A="Nutritional deficiencies"
    B  entered values: B=0.0418  fmt 0.0%
    E  =B12*B$2/2   <- as written in E12  (pattern 1 of 8 in this row)  fmt 0.0%
        values: E=0.002884618
    F  =$B12*B$2   <- as written in F12  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.005769236
    M  =E12*1.5   <- as written in M12  (pattern 3 of 8 in this row)  fmt 0.0%
        values: M=0.004326927
    N  =E12*2   <- as written in N12  (pattern 4 of 8 in this row)  fmt 0.0%
        values: N=0.005769236
    O  =E12*3   <- as written in O12  (pattern 5 of 8 in this row)  fmt 0.0%
        values: O=0.008653854
    P  =F12*1.5   <- as written in P12  (pattern 6 of 8 in this row)  fmt 0.0%
        values: P=0.008653854
    Q  =F12*2   <- as written in Q12  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.011538472
    R  =F12*3   <- as written in R12  (pattern 8 of 8 in this row)  fmt 0.0%
        values: R=0.017307708
    C:D,G:L  EMPTY (no value, no formula)
[13] A="Total definitely infectious"
    B  =sum(B5,B7:B11)   <- as written in B13  fmt 0.0%
        values: B=0.5743
[14] A="Total possibly infectious"
    B  =SUM(B5:B11)   <- as written in B14  fmt 0.0%
        values: B=0.6444
[15] A="Total all-cause mortality explained"
    B  =sum(B5:B12)   <- as written in B15  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.6862
    C:R  =SUM(C5:C12)   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.02394647, D=0.041240376, E=0.0655560495, F=0.089871723, G=0.035919705, H=0.04789294, I=0.07183941, J=0.061860564, K=0.082480752, L=0.123721128, M=0.09833407425, N=0.131112099, O=0.1966681485, P=0.1348075845, Q=0.179743446, R=0.269615169
[18] A="Assumption 1" | B="Only enteric diseases are affected. X% reduction in enteric disease mortality."
[19] A="Assumption 2" | B="Only enteric and respiratory diseases are affected. X% reduction in mortality."
[20] A="Assumption 3" | B="Enteric and respiratory diseases are affected; X% reduction in mortality. All other conditions are affected X/2% as much, except "other neonatal disorders (X/4% reduction; this is under the very rough assumption that half of this category is due to infectious diseases)."
[21] A="Assumption 4" | B="All infectious diseases and nutritional deficiencies are affected. X% reduction in mortality. Half of "other nonatal disorders" are directly or indirectly related to infection (my very rough assumption), so these are reduced by X/2%."
[22] A="Assumption 5" | B="Water quality interventions impact mortality 50% more than morbidity, such that the X% reduction in diarrhea prevalence would equate to a 1.5X% reduction in diarrhea mortality, and correspondingly larger effects on other diseases."
[23] A="Assumption 6" | B="Water quality interventions impact mortality 2 times as much as morbidity, such that the X% reduction in diarrhea prevalence would equate to a 2X% reduction in diarrhea mortality, and correspondingly larger effects on other diseases."
[24] A="Assumption 7" | B="Water quality interventions impact mortality 3 times as much as morbidity, such that the X% reduction in diarrhea prevalence would equate to a 3X% reduction in diarrhea mortality, and correspondingly larger effects on other diseases."
```
