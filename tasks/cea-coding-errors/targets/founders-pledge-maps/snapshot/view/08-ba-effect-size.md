# BA effect size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="MDMA-assisted therapy for PTSD Bayesian analysis of effect size of treatment"
[2] A="All calculations except the summary statistics and the destandardisation were computed in R" [note]
    E  =hyperlink("https://www.thelancet.com/journals/lanpsy/article/PIIS2215-0366(18)30135-4/fulltext","Mithoefer et al. 2018")   <- as written in E2  (pattern 1 of 2 in this row)  fmt 0.00
        values: E=Mithoefer et al. 2018
    I  =hyperlink("https://journals.sagepub.com/doi/pdf/10.1177/0269881118806297?utm_source=share&utm_medium=ios_app","Ot'alora et al. 2018")   <- as written in I2  (pattern 2 of 2 in this row)  fmt 0.00
        values: I=Ot'alora et al. 2018
[3] A="Prior" [note] | B="Mean" | C="Variance" | D="Prob of effect >= 0.3" [note] | E="Undiscounted posterior mean" [note] | F="Undiscounted prob of effect >= 0.3" | G="Discounted posterior mean" [note] | H="Discounted prob of effect >= 0.3" | I="Undiscounted posterior mean" [note] | J="Undiscounted prob of effect >= 0.3" | K="Discounted posterior mean" [note] | L="Discounted posterior variance" | M="Discounted prob of effect >= 0.3" | N="Discounted posterior mean, given effect >= 0.3" | O="Discounted posterior 90% CI LB, given effect >= 0.3" | P="Discounted posterior 90% CI UB, given effect >= 0.3"
[4] A="Aggregate prior" [note]
    B:P  entered values: B=0.357, C=0.145, D=0.424, E=1.07, F=0.965, G=0.589, H=0.661, I=0.407, J=0.582, K=0.512, L=0.142, M=0.627, N=0.72, O=0.324, P=1.37  fmt 0.00
[5] A="AG prior"
    B:D  entered values: B=0.26, C=0.15, D=0.34  fmt 0.00
[6] A="JH prior"
    B:D  entered values: B=0.083, C=0.033, D=0.041  fmt 0.00
[7] A="SC prior"
    B:D  entered values: B=0.142, C=0.071, D=0.204  fmt 0.00
[8] A="SH prior"
    B:D  entered values: B=0.426, C=0.198, D=0.501  fmt 0.00
[9] A="R1 prior"
    B:D  entered values: B=0.81, C=0.5, D=0.751  fmt 0.00
[10] A="R2 prior"
    B:D  entered values: B=1.1, C=0.049, D=0.999  fmt 0.00
[12] A="Sensitivity analysis"
[13] A="Conservative aggregate prior" [note]
    B:N  entered values: B=0.263, C=0.121, D=0.25, E=1.01, F=0.935, G=0.489, H=0.494, I=0.351, J=0.406, K=0.431, L=0.134, M=0.458, N=0.754  fmt 0.00
[14] A="Optimistic aggregate prior" [note]
    B:N  entered values: B=0.469, C=0.17, D=0.5, E=1.13, F=0.976, G=0.688, H=0.718, I=0.465, J=0.613, K=0.593, L=0.149, M=0.679, N=0.786  fmt 0.00
[16] A="Summary statistics for "pure" (i.e. non-aggregated) priors"
[17] A="Min"
    B:D  =min(B5:B10)   <- as written in B17  fmt 0.00
        values: B=0.083, C=0.033, D=0.041
[18] A="Max"
    B:D  =max(B5:B10)   <- as written in B18  fmt 0.00
        values: B=1.1, C=0.5, D=0.999
[19] A="Mean"
    B:D  =average(B5:B10)   <- as written in B19  fmt 0.00
        values: B=0.4701666667, C=0.1668333333, D=0.4726666667
[20] A="Median"
    B:D  =median(B5:B10)   <- as written in B20  fmt 0.00
        values: B=0.343, C=0.1105, D=0.4205
[22] A="Destandardising"
[23] A="Studies updated on" | B="Estimated standardised effect size" | C="Mithoefer et al. 2018 pooled pre-intervention SD" | D="Ot'alora et al. 2018 pooled SD" | E="Mithoefer et al. 2016 sample size" | F="Ot'alora et al. 2018 sample size" | G="Pooled pre-intervention SD" | H="Estimated CAPS point reduction" [note]
[24] A="Mithoefer et al. 2018, Ot'alora et al. 2018"
    B  =K4   <- as written in B24  (pattern 1 of 7 in this row)  fmt 0.00
        values: B=0.512
    C  =sqrt((6*14.1^2+6*17.3^2+11*17.3^2)/(6+6+11))   <- as written in C24  (pattern 2 of 7 in this row)  fmt 0.00
        values: C=16.5250666
    D  =sqrt((5*8^2+8*20.2^2+11*20^2)/(5+8+11))   <- as written in D24  (pattern 3 of 7 in this row)  fmt 0.00
        values: D=18.23951754
    E  =7+7+12   <- as written in E24  (pattern 4 of 7 in this row)  fmt 0
        values: E=26
    F  =6+9+12   <- as written in F24  (pattern 5 of 7 in this row)  fmt 0
        values: F=27
    G  =sqrt((($E24-1)*$C24^2+($F24-1)*$D24^2)/($E24+$F24-2))   <- as written in G24  (pattern 6 of 7 in this row)  fmt 0.00
        values: G=17.42019656
    H  =$B24*$G24   <- as written in H24  (pattern 7 of 7 in this row)  fmt 0.00
        values: H=8.919140637
```
