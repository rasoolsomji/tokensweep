# Counterfactual coverage estimat

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Best guess of the proportion of people under age 5 who receive VAS in the absence of campaigns"
[2] B="Weight assigned (if PECS available)" | C="Weight assigned (if PECS unavailable)" | D="Burkina Faso" | E="Cameroon" | F="Côte d'Ivoire" | G="DRC" | H="Guinea" | I="Mali" | J="Niger"
[3] A="Helen Keller guess of routine VAS coverage"
    B:J  entered values: B=0.4, C=0.5, D=0.28, E=0.15, F=0.4, G=0.15, H=0.15, I=0.25, J=0.05  fmt 0%
[4] A="GW prior"
    B:D  entered values: B=0.4, C=0.5, D=0.3  fmt 0%
    E,H  =30%   <- as written in E4  (pattern 1 of 3 in this row)  fmt 0%
        values: E=0.3, H=0.3
    F  =30%+10%   <- as written in F4  (pattern 2 of 3 in this row)  fmt 0%
        values: F=0.4
    G,I:J  =30%-5%   <- as written in G4  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.25, I=0.25, J=0.25
[5] A="2023 S2/2024 S1 PECS outside-of-campaign coverage (if available)" [note] | D:G="-"
    B:C  entered values: B=0.2, C=0  fmt 0%
    H  =8.3%*(1-82.5%)   <- as written in H5  (pattern 1 of 3 in this row)  fmt 0.0%
        values: H=0.014525
    I  =12.5%*(1-45.1%)   <- as written in I5  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.068625
    J  =(AVERAGE(10.5%,13.5%))*(1-(AVERAGE(26.6%,13.8%)))   <- as written in J5  (pattern 3 of 3 in this row)  fmt 0.0%
        values: J=0.09576
[6] A="Best guess"
    D:G  =AVERAGE.WEIGHTED(D3,$C$3,D4,$C$4)   <- Google-only formula recovered from the export wrapper, as in D6; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.29, E=0.225, F=0.4, G=0.2
    H:J  =AVERAGE.WEIGHTED(H3,$B$3,H4,$B$4,H5,$B$5)   <- Google-only formula recovered from the export wrapper, as in H6; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.182905, I=0.213725, J=0.139152
[7] A="Best guess with applied plausibility cap - lower bound of 15%" [note]
    D:J  =IF(D6<15%,15%,D6)   <- as written in D7  fmt 0.0%
        values: D=0.29, E=0.225, F=0.4, G=0.2, H=0.182905, I=0.213725, J=0.15
[9] C="Average:"
    D  =average(D7,E7,F7,G7,H7,I7,J7)   <- as written in D9  fmt 0.0%
        values: D=0.2373757143
```
