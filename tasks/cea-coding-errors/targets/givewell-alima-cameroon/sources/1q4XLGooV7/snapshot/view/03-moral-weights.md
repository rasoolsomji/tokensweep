# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone" | N="Notes"
    A  =importrange(Notes!A9,"'Moral weights'!A1:17")   <- Google-only formula recovered from the export wrapper, as in A1; the stored result is all the export keeps
        values: A=Moral Weights
[2] A="Consumption Increases"
[3] A="Value assigned to doubling consumption for one person for one year" [note]
    B:L  entered values: B=0.2666666667, C=0.5, D=1, E=0.5, F=0.2310490602, G=0.3333333333, H=1, I=0.5, J=0.3, K=1, L=0.01818181818  fmt 0.00
[5] A="Deworming"
[6] A="Value assigned to short-term health benefits from one year of deworming" [note] | G="0.0018" | N="See David Roodman's blog post that discusses meta-analyses on the short-term health effects of deworming"
    B:F,H:L  entered values: B=0.001761, C=0.001761, D=0.001827, E=0.005, F=0.0018, H=0.0036, I=0.0018, J=0.0018, K=0.0018, L=0  fmt 0.0000
[8] A="AMF"
[9] A="Value assigned to averting the death of an individual under 5 — AMF" [note] | N="Chart from Carneiro et al. 2010 showing malaria deaths by age"
    B  entered values: B=8  fmt 0.0
    C:K  entered values: C=40, D=80, E=50, F=15, G=10, H=36, I=30.52, J=10, K=50  fmt 0
    L  entered values: L=0.1428571429  fmt 0.00
[10] A="Value assigned to averting the death of an individual 5 or older — AMF" | N="Malaria deaths by age based on 2015 Global Burden of Disease estimates"
    B:K  entered values: B=32, C=40, D=120, E=100, F=60, G=38.020419, H=72, I=38.020419, J=30, K=100  fmt 0
    L  entered values: L=0.5  fmt 0.00
[12] A="Malaria Consortium"
[13] A="Value assigned to averting the death of a 3- to 59-month old child— SMC" [note] | N="Chart from Carneiro et al. 2010 showing malaria deaths by age"
    B  entered values: B=9  fmt 0.0
    C:K  entered values: C=40, D=80, E=52, F=15, G=10, H=40, I=32.73, J=11, K=50  fmt 0
    L  entered values: L=0.1428571429  fmt 0.00
[15] A="Helen Keller International (HKI)"
[16] A="Value assigned to averting the death of a 6- to 59-month old child — HKI"
    B  entered values: B=9  fmt 0.0
    C:F,H:K  entered values: C=40, D=80, E=54, F=20, H=40, I=33, J=11, K=50  fmt 0
    G  entered values: G=10
    L  entered values: L=0.14  fmt 0.00
[18] A="Amoxicillin procurement"
[19] A="Value assigned to averting a death of an under-5 — Amoxicillin procurement"
    B:M,O:P  =B9   <- as written in B19  fmt 0.0
        values: B=8, C=40, D=80, E=50, F=15, G=10, H=36, I=30.52, J=10, K=50, L=0.1428571429, M=, O=, P=
    N  EMPTY (no value, no formula)
```
