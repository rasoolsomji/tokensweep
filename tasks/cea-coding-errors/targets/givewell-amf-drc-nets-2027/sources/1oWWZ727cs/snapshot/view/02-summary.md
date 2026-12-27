# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Average attrition (weighted) ..." [note] | H="Share of surviving nets (weighted average) in good condition..." [note] | L="Share of surviving nets (weighted average) in serviceable condition..." [note] | P="Share of surviving nets (weighted average) too torn to be used..."
[2] A="Category" | B="Total nets recruited" | C="Number of arms" | D="after ~6 months" [note] | E="after 12 months" | F="after 24 months" | G="after 36 months" | H="after ~6 months" [note] | I="after 12 months" | J="after 24 months" | K="after 36 months" | L="after ~6 months" [note] | M="after 12 months" | N="after 24 months" | O="after 36 months" | P="after ~6 months" [note] | Q="after 12 months" | R="after 24 months" | S="after 36 months"
[3] A="All nets"
    B  =SUM(Attrition!E:E)   <- as written in B3  (pattern 1 of 5 in this row)  fmt 0
        values: B=26824
    C  =count(Attrition!E:E)   <- as written in C3  (pattern 2 of 5 in this row)
        values: C=41
    D:G  =SUMPRODUCT(Attrition!F:F,Attrition!$E:$E)/SUMIFS(Attrition!$E:$E,Attrition!F:F, ">0")   <- as written in D3  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.09275437038, E=0.2341750814, F=0.4473101639, G=0.6472001904
    H:O  =SUMPRODUCT(PhysicalDecay!F:F,PhysicalDecay!$E:$E)/SUMIFS(PhysicalDecay!$E:$E, PhysicalDecay!F:F,">0")   <- as written in H3  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.8993290916, I=0.7340132175, J=0.5275355624, K=0.4028286055, L=0.9630453502, M=0.8877593236, N=0.7524322201, O=0.6740799539
    P:S  =1-L3   <- as written in P3  (pattern 5 of 5 in this row)  fmt 0%
        values: P=0.03695464978, Q=0.1122406764, R=0.2475677799, S=0.3259200461
[4] A="By net type"
[5] A="Standard"
    B  =SUMIFS(Attrition!E:E, Attrition!C:C,A5 )   <- as written in B5  (pattern 1 of 5 in this row)
        values: B=19724
    C  =COUNTIFS(Attrition!C:C, A5, Attrition!C:C,"<>" )   <- as written in C5  (pattern 2 of 5 in this row)
        values: C=28
    D:G  =SUMPRODUCT((Attrition!$C:$C = $A5) * N(Attrition!F:F), N(Attrition!$E:$E)) / SUMIFS(Attrition!$E:$E, Attrition!$C:$C, $A5, Attrition!F:F, ">0")   <- as written in D5  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.08322857532, E=0.2257049982, F=0.4326486431, G=0.6306227136
    H:O  =SUMPRODUCT((PhysicalDecay!$C:$C = $A5) * N(PhysicalDecay!F:F), N(PhysicalDecay!$E:$E)) / SUMIFS(PhysicalDecay!$E:$E, PhysicalDecay!$C:$C, $A5, PhysicalDecay!F:F, ">0")   <- as written in H5  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.9289317541, I=0.7637534066, J=0.5557036789, K=0.4239698701, L=0.9791533114, M=0.9142261867, N=0.775339753, O=0.7069689175
    P:S  =1-L5   <- as written in P5  (pattern 5 of 5 in this row)  fmt 0%
        values: P=0.02084668861, Q=0.08577381331, R=0.224660247, S=0.2930310825
[6] A="PBO"
    B  =SUMIFS(Attrition!E:E, Attrition!C:C,A6 )   <- as written in B6  (pattern 1 of 5 in this row)
        values: B=3063
    C  =COUNTIFS(Attrition!C:C, A6, Attrition!C:C,"<>" )   <- as written in C6  (pattern 2 of 5 in this row)
        values: C=7
    D:G  =SUMPRODUCT((Attrition!$C:$C = $A6) * N(Attrition!F:F), N(Attrition!$E:$E)) / SUMIFS(Attrition!$E:$E, Attrition!$C:$C, $A6, Attrition!F:F, ">0")   <- as written in D6  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.1034973743, E=0.2319347045, F=0.4427682011, G=0.6059668508
    H:O  =SUMPRODUCT((PhysicalDecay!$C:$C = $A6) * N(PhysicalDecay!F:F), N(PhysicalDecay!$E:$E)) / SUMIFS(PhysicalDecay!$E:$E, PhysicalDecay!$C:$C, $A6, PhysicalDecay!F:F, ">0")   <- as written in H6  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.7272557895, I=0.5113284211, J=0.3506042105, K=0.2718925, L=0.88355093, M=0.7459601417, N=0.6360761736, O=0.5576853933
    P:S  =1-L6   <- as written in P6  (pattern 5 of 5 in this row)  fmt 0%
        values: P=0.11644907, Q=0.2540398583, R=0.3639238264, S=0.4423146067
[7] A="Dual AI"
    B  =SUMIFS(Attrition!E:E, Attrition!C:C,A7 )   <- as written in B7  (pattern 1 of 5 in this row)
        values: B=4037
    C  =COUNTIFS(Attrition!C:C, A7, Attrition!C:C,"<>" )   <- as written in C7  (pattern 2 of 5 in this row)
        values: C=6
    D:G  =SUMPRODUCT((Attrition!$C:$C = $A7) * N(Attrition!F:F), N(Attrition!$E:$E)) / SUMIFS(Attrition!$E:$E, Attrition!$C:$C, $A7, Attrition!F:F, ">0")   <- as written in D7  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.1203249938, E=0.2772581125, F=0.5223896458, G=0.7485665098
    H:O  =SUMPRODUCT((PhysicalDecay!$C:$C = $A7) * N(PhysicalDecay!F:F), N(PhysicalDecay!$E:$E)) / SUMIFS(PhysicalDecay!$E:$E, PhysicalDecay!$C:$C, $A7, PhysicalDecay!F:F, ">0")   <- as written in H7  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.8787651309, I=0.7119445391, J=0.4905039532, K=0.3724472122, L=0.9510718546, M=0.8520987316, N=0.717972139, O=0.5999166383
    P:S  =1-L7   <- as written in P7  (pattern 5 of 5 in this row)  fmt 0%
        values: P=0.04892814538, Q=0.1479012684, R=0.282027861, S=0.4000833617
[9] A="Attrition over time" | H="Nets too torn over time"
[10] A="Duration" | B="Standard" | C="PBO" | D="Dual AI" | E="All" | H="Duration" | I="Standard" | J="PBO" | K="Dual AI" | L="All"
[11]
    A,H  entered values: A=0, H=0
    B:E,I:L  entered values: B=0, C=0, D=0, E=0, I=0, J=0, K=0, L=0  fmt 0%
    F:G  EMPTY (no value, no formula)
[12]
    A,H  entered values: A=6, H=6
    B  =D5   <- as written in B12  (pattern 1 of 8 in this row)  fmt 0%
        values: B=0.08322857532
    C  =D6   <- as written in C12  (pattern 2 of 8 in this row)  fmt 0%
        values: C=0.1034973743
    D  =D7   <- as written in D12  (pattern 3 of 8 in this row)  fmt 0%
        values: D=0.1203249938
    E  =D3   <- as written in E12  (pattern 4 of 8 in this row)  fmt 0%
        values: E=0.09275437038
    I  =P5   <- as written in I12  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.02084668861
    J  =P6   <- as written in J12  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.11644907
    K  =P7   <- as written in K12  (pattern 7 of 8 in this row)  fmt 0%
        values: K=0.04892814538
    L  =P3   <- as written in L12  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.03695464978
    F:G  EMPTY (no value, no formula)
[13]
    A,H  entered values: A=12, H=12
    B  =E5   <- as written in B13  (pattern 1 of 8 in this row)  fmt 0%
        values: B=0.2257049982
    C  =E6   <- as written in C13  (pattern 2 of 8 in this row)  fmt 0%
        values: C=0.2319347045
    D  =E7   <- as written in D13  (pattern 3 of 8 in this row)  fmt 0%
        values: D=0.2772581125
    E  =E3   <- as written in E13  (pattern 4 of 8 in this row)  fmt 0%
        values: E=0.2341750814
    I  =Q5   <- as written in I13  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.08577381331
    J  =Q6   <- as written in J13  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.2540398583
    K  =Q7   <- as written in K13  (pattern 7 of 8 in this row)  fmt 0%
        values: K=0.1479012684
    L  =Q3   <- as written in L13  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.1122406764
    F:G  EMPTY (no value, no formula)
[14]
    A,H  entered values: A=24, H=24
    B  =F5   <- as written in B14  (pattern 1 of 8 in this row)  fmt 0%
        values: B=0.4326486431
    C  =F6   <- as written in C14  (pattern 2 of 8 in this row)  fmt 0%
        values: C=0.4427682011
    D  =F7   <- as written in D14  (pattern 3 of 8 in this row)  fmt 0%
        values: D=0.5223896458
    E  =F3   <- as written in E14  (pattern 4 of 8 in this row)  fmt 0%
        values: E=0.4473101639
    I  =R5   <- as written in I14  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.224660247
    J  =R6   <- as written in J14  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.3639238264
    K  =R7   <- as written in K14  (pattern 7 of 8 in this row)  fmt 0%
        values: K=0.282027861
    L  =R3   <- as written in L14  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.2475677799
    F:G  EMPTY (no value, no formula)
[15]
    A,H  entered values: A=36, H=36
    B  =G5   <- as written in B15  (pattern 1 of 8 in this row)  fmt 0%
        values: B=0.6306227136
    C  =G6   <- as written in C15  (pattern 2 of 8 in this row)  fmt 0%
        values: C=0.6059668508
    D  =G7   <- as written in D15  (pattern 3 of 8 in this row)  fmt 0%
        values: D=0.7485665098
    E  =G3   <- as written in E15  (pattern 4 of 8 in this row)  fmt 0%
        values: E=0.6472001904
    I  =S5   <- as written in I15  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.2930310825
    J  =S6   <- as written in J15  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.4423146067
    K  =S7   <- as written in K15  (pattern 7 of 8 in this row)  fmt 0%
        values: K=0.4000833617
    L  =S3   <- as written in L15  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.3259200461
    F:G  EMPTY (no value, no formula)
[38] A="Nets merely serviceable (but not good)"
[39] A="Duration" | B="Standard" | C="PBO" | D="Dual AI" | E="All"
[40]
    A  entered values: A=0
    B:E  entered values: B=0, C=0, D=0, E=0  fmt 0%
[41]
    A  entered values: A=6
    B  =L5-H5   <- as written in B41  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.05022155732
    C  =L6-H6   <- as written in C41  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.1562951406
    D  =L7-H7   <- as written in D41  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.07230672367
    E  =L3-H3   <- as written in E41  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.06371625862
[42]
    A  entered values: A=12
    B  =M5-I5   <- as written in B42  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.1504727801
    C  =M6-I6   <- as written in C42  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2346317207
    D  =M7-I7   <- as written in D42  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.1401541925
    E  =M3-I3   <- as written in E42  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.1537461061
[43]
    A  entered values: A=24
    B  =N5-J5   <- as written in B43  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.219636074
    C  =N6-J6   <- as written in C43  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2854719631
    D  =N7-J7   <- as written in D43  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.2274681858
    E  =N3-J3   <- as written in E43  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2248966577
[44]
    A  entered values: A=36
    B  =O5-K5   <- as written in B44  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.2829990474
    C  =O6-K6   <- as written in C44  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2857928933
    D  =O7-K7   <- as written in D44  (pattern 3 of 4 in this row)  fmt 0%
        values: D=0.2274694261
    E  =O3-K3   <- as written in E44  (pattern 4 of 4 in this row)  fmt 0%
        values: E=0.2712513485
```
