# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Intervention" | B="Measured effect size (annual reduction IPV)" | C="Adjustments for effect size" | D="Annual typical reach for $500,000" | E="Of reach, % experiencing IPV within year" | F="Chance of success" [note] | G="Risk of deleterious effect" | H="Expected reduction IPV" | I="Expected increase IPV" [note] | J="Net expected reduction in IPV, annual" | K="Expected years of impact" | L="Total reductions IPV (all years)" | M="WELLBY-equivalent benefits" [note] | N="Rough $/WELLBY-equivalent" | O="GD X (just for IPV, and not including potential economic growth benefits)" | P="Notes"
[2] A="Community Activist Social Empowerment"
    B:C  entered values: B=0.52, C=0.53  fmt 0.00%
    D,K  entered values: D=43402, K=1.5
    E:G  entered values: E=0.3, F=1, G=0.2  fmt 0%
    H  =(B2*C2)*(D2*E2)*F2   <- as written in H2  (pattern 1 of 6 in this row)  fmt 0.00
        values: H=3588.47736
    I,L  =G2*H2   <- as written in I2  (pattern 2 of 6 in this row)  fmt 0.00
        values: I=717.695472, L=4306.172832
    J  =H2-I2   <- as written in J2  (pattern 3 of 6 in this row)  fmt 0.00
        values: J=2870.781888
    M  =L2*1.214   <- as written in M2  (pattern 4 of 6 in this row)
        values: M=5227.693818
    N  =500000/M2   <- as written in N2  (pattern 5 of 6 in this row)
        values: N=95.64446913
    O  =171/N2   <- as written in O2  (pattern 6 of 6 in this row)  fmt 0.00
        values: O=1.787871286
[3] A="Edutainment"
    B:C,E:G  entered values: B=0.05, C=0.26, E=1, F=1, G=0.25  fmt 0%
    D,K  entered values: D=2500000, K=1.25
    H  =(B3*C3)*(D3*E3)*F3   <- as written in H3  (pattern 1 of 6 in this row)  fmt 0.00
        values: H=32500
    I,L  =G3*H3   <- as written in I3  (pattern 2 of 6 in this row)
        values: I=8125, L=30468.75
    J  =H3-I3   <- as written in J3  (pattern 3 of 6 in this row)  fmt 0.00
        values: J=24375
    M  =L3*1.214   <- as written in M3  (pattern 4 of 6 in this row)
        values: M=36989.0625
    N  =500000/M3   <- as written in N3  (pattern 5 of 6 in this row)
        values: N=13.5175094
    O  =171/N3   <- as written in O3  (pattern 6 of 6 in this row)  fmt 0.00
        values: O=12.65025938
[4] A="Legal land ownership reform" | P="I still have uncertainty about tractability, costings and potential for negative impact here; this rating could change significantly."
    B:C,E:G  entered values: B=0.229, C=0.42, E=1, F=0.1, G=0.15  fmt 0%
    D  entered values: D=13784
    H  =(B4*C4)*(D4*E4)*F4   <- as written in H4  (pattern 1 of 7 in this row)  fmt 0.00
        values: H=132.574512
    I,L  =G4*H4   <- as written in I4  (pattern 2 of 7 in this row)  fmt 0.000
        values: I=19.8861768, L=16903.25028
    J  =H4-I4   <- as written in J4  (pattern 3 of 7 in this row)  fmt 0.00
        values: J=112.6883352
    K  =30*5   <- as written in K4  (pattern 4 of 7 in this row)
        values: K=150
    M  =L4*1.214   <- as written in M4  (pattern 5 of 7 in this row)
        values: M=20520.54584
    N  =500000/M4   <- as written in N4  (pattern 6 of 7 in this row)
        values: N=24.36582359
    O  =171/N4   <- as written in O4  (pattern 7 of 7 in this row)  fmt 0.00
        values: O=7.018026677
[5] A="Cash transfers"
    B:C,E:G  entered values: B=0.3175, C=0.8, E=0.2, F=1, G=0.05  fmt 0%
    D,K  entered values: D=2202, K=1
    H  =(B5*C5)*(D5*E5)*F5   <- as written in H5  (pattern 1 of 6 in this row)  fmt 0.00
        values: H=111.8616
    I,L  =G5*H5   <- as written in I5  (pattern 2 of 6 in this row)  fmt 0.00
        values: I=5.59308, L=106.26852
    J  =H5-I5   <- as written in J5  (pattern 3 of 6 in this row)  fmt 0.00
        values: J=106.26852
    M  =L5*1.214   <- as written in M5  (pattern 4 of 6 in this row)
        values: M=129.0099833
    N  =500000/M5   <- as written in N5  (pattern 5 of 6 in this row)
        values: N=3875.669055
    O  =171/N5   <- as written in O5  (pattern 6 of 6 in this row)  fmt 0.00
        values: O=0.04412141428
[6] A="Alcohol tax"
    B  entered values: B=9e-05  fmt 0.00%
    C,E:G  entered values: C=0.7, E=0.2, F=0.1, G=0.1  fmt 0%
    D,K  entered values: D=19200000, K=5
    H  =(B6*C6)*(D6*E6)*F6   <- as written in H6  (pattern 1 of 6 in this row)  fmt 0.00
        values: H=24.192
    I,L  =G6*H6   <- as written in I6  (pattern 2 of 6 in this row)
        values: I=2.4192, L=108.864
    J  =H6-I6   <- as written in J6  (pattern 3 of 6 in this row)  fmt 0.00
        values: J=21.7728
    M  =L6*1.214   <- as written in M6  (pattern 4 of 6 in this row)
        values: M=132.160896
    N  =500000/M6   <- as written in N6  (pattern 5 of 6 in this row)
        values: N=3783.267329
    O  =171/N6   <- as written in O6  (pattern 6 of 6 in this row)  fmt 0.00
        values: O=0.04519902643
```
