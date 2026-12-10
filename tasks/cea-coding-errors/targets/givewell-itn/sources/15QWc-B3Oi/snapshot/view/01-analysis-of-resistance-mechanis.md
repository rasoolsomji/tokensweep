# Analysis of resistance mechanis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GiveWell analysis of mono-oxygenase based resistance mechanisms in WHO malaria threat mapper data" [note]
[2] A="WHO country code" | B="(TG)" | C="(NG)" | D="(UG)" | E="(TD)" | F="(CD)" | G="(GN)" | H="(CM)" | I="(MG)" | J="(MW)" | K="(SS)" | L="(ZM)"
[3] A="Country" | B="Togo" | C="Nigeria" | D="Uganda" | E="Chad" | F="DRC" | G="Guinea" | H="Cameroon" | I="Madagascar" | J="Malawi" | K="South Sudan" | L="Zambia"
[4] A="Total number of mono-oxygenase molecular resistance tests recorded"
    B,F:H,J:K  entered values: B=0, F=0, G=0, H=0, J=0, K=0
    C  ='Resistance mechanism detection '!F11   <- as written in C4  (pattern 1 of 5 in this row)
        values: C=6
    D  ='Resistance mechanism detection '!F23   <- as written in D4  (pattern 2 of 5 in this row)
        values: D=1
    E  ='Resistance mechanism detection '!F19   <- as written in E4  (pattern 3 of 5 in this row)
        values: E=2
    I  ='Resistance mechanism detection '!F5   <- as written in I4  (pattern 4 of 5 in this row)
        values: I=1
    L  ='Resistance mechanism detection '!F29   <- as written in L4  (pattern 5 of 5 in this row)
        values: L=3
[5] A="Total number of molecular resistance tests with mono-oxygenase based resistance detected"
    B,F:H,J:K  entered values: B=0, F=0, G=0, H=0, J=0, K=0
    C  ='Resistance mechanism detection '!F7   <- as written in C5  (pattern 1 of 5 in this row)
        values: C=3
    D  ='Resistance mechanism detection '!F23-'Resistance mechanism detection '!F21   <- as written in D5  (pattern 2 of 5 in this row)
        values: D=0
    E  ='Resistance mechanism detection '!F19-'Resistance mechanism detection '!F17   <- as written in E5  (pattern 3 of 5 in this row)
        values: E=0
    I  ='Resistance mechanism detection '!F3   <- as written in I5  (pattern 4 of 5 in this row)
        values: I=1
    L  ='Resistance mechanism detection '!F25+'Resistance mechanism detection '!F27   <- as written in L5  (pattern 5 of 5 in this row)
        values: L=3
[6] A="Total number of synergist bioassay tests for mono-oxygenase based resistance recorded"
    B,G,K:L  entered values: B=0, G=0, K=0, L=0
    C  =Sheet7!F79   <- as written in C6  (pattern 1 of 7 in this row)
        values: C=18
    D  =Sheet7!F95   <- as written in D6  (pattern 2 of 7 in this row)
        values: D=5
    E  =Sheet7!F87   <- as written in E6  (pattern 3 of 7 in this row)
        values: E=5
    F  =Sheet7!F13   <- as written in F6  (pattern 4 of 7 in this row)
        values: F=9
    H  =Sheet7!F38   <- as written in H6  (pattern 5 of 7 in this row)
        values: H=21
    I  =Sheet7!F49   <- as written in I6  (pattern 6 of 7 in this row)
        values: I=3
    J  =Sheet7!F57   <- as written in J6  (pattern 7 of 7 in this row)
        values: J=6
[7] A="Number of synergist bioassay tests: mono-oxygenase mechanism fully involved"
    B,G,K:L  entered values: B=0, G=0, K=0, L=0
    C  =Sheet7!F65   <- as written in C7  (pattern 1 of 7 in this row)
        values: C=7
    D  =Sheet7!F90   <- as written in D7  (pattern 2 of 7 in this row)
        values: D=2
    E  =Sheet7!F84   <- as written in E7  (pattern 3 of 7 in this row)
        values: E=4
    F  =Sheet7!F5   <- as written in F7  (pattern 4 of 7 in this row)
        values: F=3
    H  =Sheet7!F19   <- as written in H7  (pattern 5 of 7 in this row)
        values: H=5
    I  =Sheet7!F46   <- as written in I7  (pattern 6 of 7 in this row)
        values: I=2
    J  =Sheet7!F56   <- as written in J7  (pattern 7 of 7 in this row)
        values: J=6
[8] A="Number of synergist bioassay tests: mono-oxygenase mechanism partially involved"
    B,G,K:L  entered values: B=0, G=0, K=0, L=0
    C  =Sheet7!F78   <- as written in C8  (pattern 1 of 7 in this row)
        values: C=9
    D  =Sheet7!F94   <- as written in D8  (pattern 2 of 7 in this row)
        values: D=3
    E  =Sheet7!F86   <- as written in E8  (pattern 3 of 7 in this row)
        values: E=1
    F  =Sheet7!F12   <- as written in F8  (pattern 4 of 7 in this row)
        values: F=6
    H  =Sheet7!F37   <- as written in H8  (pattern 5 of 7 in this row)
        values: H=14
    I  =Sheet7!F48   <- as written in I8  (pattern 6 of 7 in this row)
        values: I=1
    J  =Sheet7!F57-Sheet7!F56   <- as written in J8  (pattern 7 of 7 in this row)
        values: J=0
[9] A="Number of synergist bioassay tests: mono-oxygenase mechanism not involved"
    B,G,K:L  entered values: B=0, G=0, K=0, L=0
    C:F,H:J  =C6-C7-C8   <- as written in C9
        values: C=2, D=0, E=0, F=0, H=2, I=0, J=0
[11] A="Percent of total mono-oxygenase resistance tests where relevant mechanism was fully involved" | B="N/A" | G="N/A" | K="N/A"
    C:F,H:J,L  =(C5+C7)/sum(C4+C6)   <- as written in C11  fmt 0%
        values: C=0.4166666667, D=0.3333333333, E=0.5714285714, F=0.3333333333, H=0.2380952381, I=0.75, J=1, L=1
[12] A="Percent of total mono-oxygenase resistance tests where relevant mechanism was detected in any degree" | B="N/A" | G="N/A" | K="N/A"
    C:F,H:J,L  =sum(C5,C7:C8)/sum(C4+C6)   <- as written in C12  fmt 0%
        values: C=0.7916666667, D=0.8333333333, E=0.7142857143, F=1, H=0.9047619048, I=1, J=1, L=1
[14] A="Alternative: manual weight on degree of mechanism involvement"
[15] A="Assumed weight on partial mechanism involvement" [note] | M="Assumption"
    B:L  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5
[16] A="Percent of total mono-oxygenase resistance tests where relevant mechanism was detected, weighted for degree of resistance" | B="N/A" | G="N/A" | K="N/A"
    C:F,H:J,L  =(C5+C7+C15*C8)/sum(C4+C6)   <- as written in C16  fmt 0%
        values: C=0.6041666667, D=0.5833333333, E=0.6428571429, F=0.6666666667, H=0.5714285714, I=0.875, J=1, L=1
```
