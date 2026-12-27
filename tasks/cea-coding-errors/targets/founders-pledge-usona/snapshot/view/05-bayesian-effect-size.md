# Bayesian effect size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Psilocybin-assisted therapy for Major Depressive Disorder Bayesian analysis of effect size of treatment"
[2] A="All calculations except the summary statistics and the destandardisation were computed in R" [note] | E="Griffiths et al. 2016" [note] | I="Carhart-Harris et al. 2018" [note]
[3] A="Prior" [note] | B="Mean" | C="Variance" | D="Prob of effect >= 0.3" [note] | E="Undiscounted posterior mean" [note] | F="Undiscounted prob of effect >= 0.3" | G="Discounted posterior mean" [note] | H="Discounted prob of effect >= 0.3" | I="Undiscounted posterior mean" [note] | J="Undiscounted prob of effect >= 0.3" | K="Discounted posterior mean" [note] | L="Discounted posterior variance" | M="Discounted prob of effect >= 0.3" | N="Discounted posterior mean, given effect >= 0.3" | O="Discounted posterior 90% CI LB, given effect >= 0.3" | P="Discounted posterior 90% CI UB, given effect >= 0.3"
[4] A="Aggregate prior" [note]
    B:P  entered values: B=0.231, C=0.089, D=0.251, E=0.743, F=0.869, G=0.379, H=0.451, I=0.742, J=0.91, K=0.448, L=0.109, M=0.548, N=0.682, O=0.319, P=1.131  fmt 0.00
[5] A="AG prior"
    B:D  entered values: B=0.183, C=0.112, D=0.25  fmt 0.00
[6] A="JH prior"
    B:D  entered values: B=0.206, C=0.053, D=0.1  fmt 0.00
[7] A="SC prior"
    B:D  entered values: B=0.107, C=0.067, D=0.101  fmt 0.00
[8] A="SH prior"
    B:D  entered values: B=0.341, C=0.244, D=0.334  fmt 0.00
[9] A="R1 prior"
    B:D  entered values: B=0.711, C=0.413, D=0.751  fmt 0.00
[10] A="R2 prior"
    B:D  entered values: B=1.26, C=0.065, D=0.999  fmt 0.00
[11] A="R3 prior"
    B:D  entered values: B=0.176, C=0.07, D=0.196  fmt 0.00
[13] A="Sensitivity analysis"
[14] A="Conservative aggregate prior" [note]
    B:N  entered values: B=0.159, C=0.085, D=0.25, E=0.668, F=0.873, G=0.307, H=0.443, I=0.694, J=0.924, K=0.381, L=0.097, M=0.549, N=0.598  fmt 0.00
[15] A="Optimistic aggregate prior" [note]
    B:N  entered values: B=0.319, C=0.11, D=0.25, E=0.783, F=0.87, G=0.454, H=0.435, I=0.745, J=0.89, K=0.509, L=0.118, M=0.525, N=0.779  fmt 0.00
[17] A="Summary statistics for "pure" (i.e. non-aggregated) priors"
[18] A="Min"
    B:D  =min(B5:B11)   <- as written in B18  fmt 0.00
        values: B=0.107, C=0.053, D=0.1
[19] A="Max"
    B:D  =max(B5:B11)   <- as written in B19  fmt 0.00
        values: B=1.26, C=0.413, D=0.999
[20] A="Mean"
    B:D  =average(B5:B11)   <- as written in B20  fmt 0.00
        values: B=0.4262857143, C=0.1462857143, D=0.3901428571
[21] A="Median"
    B:D  =median(B5:B11)   <- as written in B21  fmt 0.00
        values: B=0.206, C=0.07, D=0.25
[23] A="Destandardising"
[24] A="Studies updated on" | B="Estimated standardised effect size" | C="Griffiths et al. 2016 pooled pre-intervention SD" | D="Carhart-Harris et al. 2018 pooled SD" | E="Griffiths et al. 2016 sample size" | F="Carhart-Harris et al. 2018 sample size" | G="Pooled pre-intervention SD" | H="Estimated HAM-D point reduction" [note]
[25] A="Griffiths et al. 2016, Carhart-Harris et al. 2018"
    B  =K4   <- as written in B25  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.448
    C  =sqrt(((25-1)*(sqrt(25)*0.88)^2+(26-1)*(sqrt(26)*0.97)^2)/(25+26-2))   <- as written in C25  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=4.686552625
    D  entered values: D=5.4  fmt 0.00
    E:F  entered values: E=51, F=20  fmt 0
    G  =sqrt((($E25-1)*$C25^2+($F25-1)*$D25^2)/($E25+$F25-2))   <- as written in G25  (pattern 3 of 4 in this row)  fmt 0.00
        values: G=4.89339806
    H  =$B25*$G25   <- as written in H25  (pattern 4 of 4 in this row)  fmt 0.00
        values: H=2.192242331
```
