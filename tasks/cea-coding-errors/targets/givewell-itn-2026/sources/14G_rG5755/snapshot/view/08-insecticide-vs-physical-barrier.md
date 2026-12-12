# Insecticide vs Physical Barrier

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Bednets Insecticide Resistance Sheet"
[2] B="Controls with no nets" | G="Controls with untreated nets"
[3] A="Outcome" | B="Protective Efficacy" | C="Control rate as % of ITN rate" | D="Number of studies" | E="Endemicity" | F="Type" | G="Protective Efficacy" | H="Control rate as % of ITN rate" | I="Number of studies" | J="Endemicity" | K="Type" | L="Source (all Lengeler 2004)" | M="Proportion of effect attributable to insecticide" | N="Number of studies"
[4] A="Mortality" | E="10-500" | J="1-10" | L="Comparison 1, pg 42"
    B  =1-0.83   <- as written in B4  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.17
    C,H  =1/(1-B4)   <- as written in C4  (pattern 2 of 5 in this row)  fmt 0%
        values: C=1.204819277, H=1.298701299
    D,I  entered values: D=4, I=1
    G  =1-0.77   <- as written in G4  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.23
    M  =(H4-1)/(C4-1)   <- as written in M4  (pattern 4 of 5 in this row)  fmt 0.00%
        values: M=1.458365164
    N  =I4+D4   <- as written in N4  (pattern 5 of 5 in this row)
        values: N=5
    F,K  EMPTY (no value, no formula)
[5] A="Uncomplicated clinical episodes" | E=">1" | F="p. falciparum" | J=">1" | K="p. falciparum" | L="Appendix 7, pg 49"
    B,G  entered values: B=0.5, G=0.39  fmt 0%
    C,H  =1/(1-B5)   <- as written in C5  (pattern 1 of 3 in this row)  fmt 0%
        values: C=2, H=1.639344262
    D,I  entered values: D=5, I=3
    M  =(H5-1)/(C5-1)   <- as written in M5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: M=0.6393442623
    N  =I5+D5   <- as written in N5  (pattern 3 of 3 in this row)
        values: N=8
[6] A="Uncomplicated clinical episodes" | E="<1" | F="p. falciparum" | J="<1" | K="p. falciparum" | L="Appendix 7, pg 49"
    B,G  entered values: B=0.62, G=0.39  fmt 0%
    C,H  =1/(1-B6)   <- as written in C6  (pattern 1 of 3 in this row)  fmt 0%
        values: C=2.631578947, H=1.639344262
    D,I  entered values: D=1, I=4
    M  =(H6-1)/(C6-1)   <- as written in M6  (pattern 2 of 3 in this row)  fmt 0.00%
        values: M=0.3918561608
    N  =I6+D6   <- as written in N6  (pattern 3 of 3 in this row)
        values: N=5
[7] A="Uncomplicated clinical episodes" | E="<1" | F="p. vivax" | J="<1" | K="p. vivax" | L="Appendix 7, pg 49"
    B,G  entered values: B=0.52, G=0.11  fmt 0%
    C,H  =1/(1-B7)   <- as written in C7  (pattern 1 of 3 in this row)  fmt 0%
        values: C=2.083333333, H=1.123595506
    D,I  entered values: D=2, I=5
    M  =(H7-1)/(C7-1)   <- as written in M7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: M=0.114088159
    N  =I7+D7   <- as written in N7  (pattern 3 of 3 in this row)
        values: N=7
[8] A="Parasite prevalence" | E=">1" | F="p. falciparum" | J=">1" | K="p. falciparum" | L="Appendix 10, pgs 50-1"
    B,G  entered values: B=0.13, G=0.1  fmt 0%
    C,H  =1/(1-B8)   <- as written in C8  (pattern 1 of 3 in this row)  fmt 0%
        values: C=1.149425287, H=1.111111111
    D,I  entered values: D=7, I=3
    M  =(H8-1)/(C8-1)   <- as written in M8  (pattern 2 of 3 in this row)  fmt 0.00%
        values: M=0.7435897436
    N  =I8+D8   <- as written in N8  (pattern 3 of 3 in this row)
        values: N=10
[9] A="Parasite prevalence" | E="<1" | F="p. falciparum" | J="<1" | K="p. falciparum" | L="Appendix 10, pgs 50-1" | N="Outlier"
    B,G  entered values: B=0.42, G=-0.08  fmt 0%
    C,H  =1/(1-B9)   <- as written in C9  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1.724137931, H=0.9259259259
    D,I  entered values: D=1, I=1
    M  =(H9-1)/(C9-1)   <- as written in M9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: M=-0.102292769
[10] A="Parasite prevalence" | E="<1" | F="p. vivax" | J="<1" | K="p. vivax" | L="Appendix 10, pgs 50-1" | N="Outlier"
    B  =-10%   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.1
    C,H  =1/(1-B10)   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.9090909091, H=1.470588235
    D,I  entered values: D=1, I=1
    G  entered values: G=0.32  fmt 0%
    M  =(H10-1)/(C10-1)   <- as written in M10  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-5.176470588
[11] A="High parasitaemia" | E=">1" | F="p. falciparum" | J=">1" | K="p. falciparum" | L="Appendix 11, 12, pg 51"
    B  =1-(0.76+0.69)/2   <- as written in B11  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.275
    C,H  =1/(1-B11)   <- as written in C11  (pattern 2 of 5 in this row)  fmt 0%
        values: C=1.379310345, H=1.5
    D,I  entered values: D=2, I=3
    G  =1-(0.88+0.48+0.64)/3   <- as written in G11  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.3333333333
    M  =(H11-1)/(C11-1)   <- as written in M11  (pattern 4 of 5 in this row)  fmt 0.00%
        values: M=1.318181818
    N  =I11+D11   <- as written in N11  (pattern 5 of 5 in this row)
        values: N=5
[13] A="Proportion of effect attributable to physical barrier:" | M="Average:"
[14]
    A  =1-M14   <- as written in A14  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=0.2702178909
    M  =SUMPRODUCT(M4:M11,N4:N11)/SUM(N4:N11)   <- as written in M14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: M=0.7297821091
[17] A="Notes from a conversation with Abraham Mnzava state: "An experimental hut study by Mark Rowland in western Africa found 30-40% of the protective effect of nets to be due to factors other than the mosquitoes being killed. These effects have been documented in numerous studies.""
```
