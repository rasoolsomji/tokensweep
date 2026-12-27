# Effects in SDs WHO Step-by-Step

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Purpose of sheet: To calculate the DALYs per person reached in this intervention. Methods: This used a conversion from SMDs to WELLBYs following HLI's methods. Results in "Effects" tab" | O="Sample size" | Q="Overall Weight of Study" | R="Weight due to Sample Size" | S="Weight due to External Validity" [note]
[2] A="Study" | B="Url" | C="Outcome Measure" | D="Follow up (months)" | F="Country" | G="Population" | H="SD (SMD, Cohen's d, or Hedges g)" | I:J="CI 95%" | K="Type" | L="P value" | M="outcome"
[3] G="Refugees" | K="SMD" | L="<0.001" | M="PHQ-9"
    A  ='HLI data on Kaya Guides'!A4   <- as written in A3  (pattern 1 of 7 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H4   <- as written in B3  (pattern 2 of 7 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:D  ='HLI data on Kaya Guides'!B4   <- as written in C3  (pattern 3 of 7 in this row)
        values: C=PHQ-9, D=0
    F  ='HLI data on Kaya Guides'!R4   <- as written in F3  (pattern 4 of 7 in this row)
        values: F=Lebanon
    H:J  entered values: H=0.48, I=0.26, J=0.7
    O  ='HLI data on Kaya Guides'!BA4+'HLI data on Kaya Guides'!BB4   <- as written in O3  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=569
    Q  =R3*0.65+S3*0.35   <- as written in Q3  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.2023529412
    R  =O3/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R3  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.2574660633
    S  entered values: S=0.1  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[4] A="Cuijpers et al. 2022a" | B="https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1004025" | C="PHQ-9" | F="Lebanon" | G="Refugees" | K="SMD" | L="<0.001" | M="PHQ-9"
    D  entered values: D=3  fmt 0.0
    H:J  entered values: H=0.61, I=0.37, J=0.85
    O  entered values: O=569  fmt #,##0
    Q  =R4*0.65+S4*0.35   <- as written in Q4  (pattern 1 of 2 in this row)  fmt 0.00%
        values: Q=0.2023529412
    R  =O4/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R4  (pattern 2 of 2 in this row)  fmt 0.00%
        values: R=0.2574660633
    S  entered values: S=0.1  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[5] G="Refugees" | K="SMD" | L="<0.001" | M="PHQ-11"
    A  ='HLI data on Kaya Guides'!A5   <- as written in A5  (pattern 1 of 7 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H5   <- as written in B5  (pattern 2 of 7 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:D  ='HLI data on Kaya Guides'!B5   <- as written in C5  (pattern 3 of 7 in this row)
        values: C=WHOQOL-BREF-psychological, D=0
    F  ='HLI data on Kaya Guides'!R5   <- as written in F5  (pattern 4 of 7 in this row)
        values: F=Lebanon
    H:J  entered values: H=0.35, I=0.14, J=0.56
    O  ='HLI data on Kaya Guides'!BA5+'HLI data on Kaya Guides'!BB5   <- as written in O5  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=569
    Q  =R5*0.65+S5*0.35   <- as written in Q5  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.2023529412
    R  =O5/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R5  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.2574660633
    S  entered values: S=0.1  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[6] G="Refugees" | K="SMD" | L="<0.001" | M="PHQ-12"
    A  ='HLI data on Kaya Guides'!A5   <- as written in A6  (pattern 1 of 7 in this row)
        values: A=Cuijpers et al. 2022a
    B  ='HLI data on Kaya Guides'!H5   <- as written in B6  (pattern 2 of 7 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C  ='HLI data on Kaya Guides'!B5   <- as written in C6  (pattern 3 of 7 in this row)
        values: C=WHOQOL-BREF-psychological
    D,H:J  entered values: D=3, H=0.45, I=0.22, J=0.68
    F  ='HLI data on Kaya Guides'!R5   <- as written in F6  (pattern 4 of 7 in this row)
        values: F=Lebanon
    O  ='HLI data on Kaya Guides'!BA5+'HLI data on Kaya Guides'!BB5   <- as written in O6  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=569
    Q  =R6*0.65+S6*0.35   <- as written in Q6  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.2023529412
    R  =O6/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R6  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.2574660633
    S  entered values: S=0.1  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[7] A="Cuijpers et al. 2022b" | B="https://pubmed.ncbi.nlm.nih.gov/35577536/" | C="PHQ-9" | F="Lebanon" | G="General Population" | K="SMD" | L="<0.01" | M="PHQ-9"
    D  entered values: D=0  fmt 0.0
    H:J  entered values: H=0.71, I=0.45, J=0.97
    O  entered values: O=680  fmt #,##0
    Q  =R7*0.65+S7*0.35   <- as written in Q7  (pattern 1 of 2 in this row)  fmt 0.00%
        values: Q=0.3225
    R  =O7/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R7  (pattern 2 of 2 in this row)  fmt 0.00%
        values: R=0.3076923077
    S  entered values: S=0.35  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[8] G="General Population" | K="SMD" | L="<0.01" | M="PHQ-9"
    A  ='HLI data on Kaya Guides'!A16   <- as written in A8  (pattern 1 of 7 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H16   <- as written in B8  (pattern 2 of 7 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:D  ='HLI data on Kaya Guides'!B16   <- as written in C8  (pattern 3 of 7 in this row)
        values: C=PHQ-9, D=3
    F  ='HLI data on Kaya Guides'!R16   <- as written in F8  (pattern 4 of 7 in this row)
        values: F=Lebanon
    H:J  entered values: H=0.52, I=0.22, J=0.82
    O  ='HLI data on Kaya Guides'!BA16+'HLI data on Kaya Guides'!BB16   <- as written in O8  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=680
    Q  =R8*0.65+S8*0.35   <- as written in Q8  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.3225
    R  =O8/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R8  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.3076923077
    S  entered values: S=0.35  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[9] A="Cuijpers et al. 2022b" | C="WHOQOL-BREF-psychological" | F="Lebanon" | K="SMD" | L="<0.01"
    B  ='HLI data on Kaya Guides'!H16   <- as written in B9  (pattern 1 of 3 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    D  entered values: D=0  fmt 0.0
    H:J  entered values: H=0.43, I=0.21, J=0.65
    O  entered values: O=680  fmt #,##0
    Q  =R9*0.65+S9*0.35   <- as written in Q9  (pattern 2 of 3 in this row)  fmt 0.00%
        values: Q=0.3225
    R  =O9/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R9  (pattern 3 of 3 in this row)  fmt 0.00%
        values: R=0.3076923077
    S  entered values: S=0.35  fmt 0%
    E,G,M:N,P  EMPTY (no value, no formula)
[10] K="SMD"
    A  ='HLI data on Kaya Guides'!A17   <- as written in A10  (pattern 1 of 7 in this row)
        values: A=Cuijpers et al. 2022b
    B  ='HLI data on Kaya Guides'!H17   <- as written in B10  (pattern 2 of 7 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/35577536…
    C:D  ='HLI data on Kaya Guides'!B17   <- as written in C10  (pattern 3 of 7 in this row)
        values: C=WHOQOL-BREF-psychological, D=3
    F  ='HLI data on Kaya Guides'!R17   <- as written in F10  (pattern 4 of 7 in this row)
        values: F=Lebanon
    H:J,L  entered values: H=0.17, I=-0.09, J=0.43, L=0.2
    O  ='HLI data on Kaya Guides'!BA17+'HLI data on Kaya Guides'!BB17   <- as written in O10  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=680
    Q  =R10*0.65+S10*0.35   <- as written in Q10  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.3225
    R  =O10/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R10  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.3076923077
    S  entered values: S=0.35  fmt 0%
    E,G,M:N,P  EMPTY (no value, no formula)
[11] K="Had effects but for complete cases. Confused by this, I'm unsure how to proceed, so for now will skip and come back if time."
    A  ='HLI data on Kaya Guides'!A28   <- as written in A11  (pattern 1 of 7 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H28   <- as written in B11  (pattern 2 of 7 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C  ='HLI data on Kaya Guides'!B28   <- as written in C11  (pattern 3 of 7 in this row)
        values: C=PHQ-9
    D  entered values: D=0
    F  ='HLI data on Kaya Guides'!R28   <- as written in F11  (pattern 4 of 7 in this row)
        values: F=Lebanon
    O  ='HLI data on Kaya Guides'!BA28+'HLI data on Kaya Guides'!BB28   <- as written in O11  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=138
    Q  =R11*0.65+S11*0.35   <- as written in Q11  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.1630882353
    R  =O11/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R11  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.06244343891
    S  entered values: S=0.35  fmt 0%
    E,G:J,L:N,P  EMPTY (no value, no formula)
[12] K="Had effects but for complete cases. Confused by this, I'm unsure how to proceed, so for now will skip and come back if time."
    A  ='HLI data on Kaya Guides'!A29   <- as written in A12  (pattern 1 of 7 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H29   <- as written in B12  (pattern 2 of 7 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:D  ='HLI data on Kaya Guides'!B29   <- as written in C12  (pattern 3 of 7 in this row)
        values: C=WHOQOL-BREF-psychological, D=3
    F  ='HLI data on Kaya Guides'!R29   <- as written in F12  (pattern 4 of 7 in this row)
        values: F=Lebanon
    O  ='HLI data on Kaya Guides'!BA29+'HLI data on Kaya Guides'!BB29   <- as written in O12  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=138
    Q  =R12*0.65+S12*0.35   <- as written in Q12  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.1630882353
    R  =O12/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R12  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.06244343891
    S  entered values: S=0.35  fmt 0%
    E,G:J,L:N,P  EMPTY (no value, no formula)
[13] A="Heim et al. 2021" | C="WHOQOL-BREF-psychological" | F="Lebanon" | K="Had effects but for complete cases. Confused by this, I'm unsure how to proceed, so for now will skip and come back if time."
    B  ='HLI data on Kaya Guides'!H28   <- as written in B13  (pattern 1 of 3 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    D  entered values: D=0  fmt 0.0
    O  entered values: O=138  fmt #,##0
    Q  =R13*0.65+S13*0.35   <- as written in Q13  (pattern 2 of 3 in this row)  fmt 0.00%
        values: Q=0.1630882353
    R  =O13/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: R=0.06244343891
    S  entered values: S=0.35  fmt 0%
    E,G:J,L:N,P  EMPTY (no value, no formula)
[14] K="Had effects but for complete cases. Confused by this, I'm unsure how to proceed, so for now will skip and come back if time."
    A  ='HLI data on Kaya Guides'!A29   <- as written in A14  (pattern 1 of 7 in this row)
        values: A=Heim et al. 2021
    B  ='HLI data on Kaya Guides'!H29   <- as written in B14  (pattern 2 of 7 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/33747798…
    C:D  ='HLI data on Kaya Guides'!B29   <- as written in C14  (pattern 3 of 7 in this row)
        values: C=WHOQOL-BREF-psychological, D=3
    F  ='HLI data on Kaya Guides'!R29   <- as written in F14  (pattern 4 of 7 in this row)
        values: F=Lebanon
    O  ='HLI data on Kaya Guides'!BA29+'HLI data on Kaya Guides'!BB29   <- as written in O14  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=138
    Q  =R14*0.65+S14*0.35   <- as written in Q14  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.1630882353
    R  =O14/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R14  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.06244343891
    S  entered values: S=0.35  fmt 0%
    E,G:J,L:N,P  EMPTY (no value, no formula)
[15] B="https://pubmed.ncbi.nlm.nih.gov/38378687/" | G="Students" | K="g" | M="PHQ-9"
    A  ='HLI data on Kaya Guides'!A40   <- as written in A15  (pattern 1 of 6 in this row)
        values: A=Li et al. 2024
    C  ='HLI data on Kaya Guides'!B40   <- as written in C15  (pattern 2 of 6 in this row)
        values: C=PHQ-9
    D,H:J,L  entered values: D=0, H=0.35, I=0.12, J=0.59, L=0.004
    F  ='HLI data on Kaya Guides'!R40   <- as written in F15  (pattern 3 of 6 in this row)
        values: F=China
    O  ='HLI data on Kaya Guides'!BA40+'HLI data on Kaya Guides'!BB40   <- as written in O15  (pattern 4 of 6 in this row)  fmt #,##0
        values: O=285
    Q  =R15*0.65+S15*0.35   <- as written in Q15  (pattern 5 of 6 in this row)  fmt 0.00%
        values: Q=0.1188235294
    R  =O15/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R15  (pattern 6 of 6 in this row)  fmt 0.00%
        values: R=0.128959276
    S  entered values: S=0.1  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[16] A="Li et al. 2024" | B="https://pubmed.ncbi.nlm.nih.gov/38378687/" | C="PHQ-9" | F="China" | G="Students" | K="g" | M="PHQ-9"
    D  entered values: D=3  fmt 0.0
    H:J,L  entered values: H=0.16, I=-0.07, J=0.4, L=0.179
    O  entered values: O=285  fmt #,##0
    Q  =R16*0.65+S16*0.35   <- as written in Q16  (pattern 1 of 2 in this row)  fmt 0.00%
        values: Q=0.1188235294
    R  =O16/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R16  (pattern 2 of 2 in this row)  fmt 0.00%
        values: R=0.128959276
    S  entered values: S=0.1  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[17] A="Li et al. 2024" | C="WhO-5" | F="China" | G="Students" | K="Hedges' g" | M="WHO-5"
    B  ='HLI data on Kaya Guides'!H40   <- as written in B17  (pattern 1 of 3 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/38378687…
    D  entered values: D=0  fmt 0.0
    H:J,L  entered values: H=0.31, I=0.08, J=0.54, L=0.01
    O  entered values: O=285  fmt #,##0
    Q  =R17*0.65+S17*0.35   <- as written in Q17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: Q=0.1188235294
    R  =O17/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: R=0.128959276
    S  entered values: S=0.1  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[18] C="WHO-5" | G="Students" | K="Hedges' g" | M="WHO-5"
    A  ='HLI data on Kaya Guides'!A41   <- as written in A18  (pattern 1 of 7 in this row)
        values: A=Li et al. 2024
    B  ='HLI data on Kaya Guides'!H41   <- as written in B18  (pattern 2 of 7 in this row)
        values: B=https://pubmed.ncbi.nlm.nih.gov/38378687…
    D  ='HLI data on Kaya Guides'!C41   <- as written in D18  (pattern 3 of 7 in this row)  fmt 0.0
        values: D=3
    F  ='HLI data on Kaya Guides'!R41   <- as written in F18  (pattern 4 of 7 in this row)
        values: F=China
    H:J,L  entered values: H=0.3, I=0.07, J=0.54, L=0.011
    O  ='HLI data on Kaya Guides'!BA41+'HLI data on Kaya Guides'!BB41   <- as written in O18  (pattern 5 of 7 in this row)  fmt #,##0
        values: O=285
    Q  =R18*0.65+S18*0.35   <- as written in Q18  (pattern 6 of 7 in this row)  fmt 0.00%
        values: Q=0.1188235294
    R  =O18/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R18  (pattern 7 of 7 in this row)  fmt 0.00%
        values: R=0.128959276
    S  entered values: S=0.1  fmt 0%
    E,N,P  EMPTY (no value, no formula)
[19] G="Refugees" | K="g"
    A  ='HLI data on Kaya Guides'!A46   <- as written in A19  (pattern 1 of 8 in this row)
        values: A=Buchert et al. 2024
    B  ='HLI data on Kaya Guides'!H46   <- as written in B19  (pattern 2 of 8 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:D  ='HLI data on Kaya Guides'!B46   <- as written in C19  (pattern 3 of 8 in this row)
        values: C=HSCL-25-depression, D=0
    F  ='HLI data on Kaya Guides'!R46   <- as written in F19  (pattern 4 of 8 in this row)
        values: F=Egypt
    H,L  entered values: H=0.23, L=0.021
    M  =C19   <- as written in M19  (pattern 5 of 8 in this row)
        values: M=HSCL-25-depression
    O  ='HLI data on Kaya Guides'!BA46+'HLI data on Kaya Guides'!BB46   <- as written in O19  (pattern 6 of 8 in this row)  fmt #,##0
        values: O=538
    Q  =R19*0.65+S19*0.35   <- as written in Q19  (pattern 7 of 8 in this row)  fmt 0.00%
        values: Q=0.1932352941
    R  =O19/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R19  (pattern 8 of 8 in this row)  fmt 0.00%
        values: R=0.243438914
    S  entered values: S=0.1  fmt 0%
    E,I:J,N,P  EMPTY (no value, no formula)
[20] G="Refugees" | K="g"
    A  ='HLI data on Kaya Guides'!A47   <- as written in A20  (pattern 1 of 8 in this row)
        values: A=Buchert et al. 2024
    B  ='HLI data on Kaya Guides'!H47   <- as written in B20  (pattern 2 of 8 in this row)
        values: B=https://journals.plos.org/plosmedicine/a…
    C:D  ='HLI data on Kaya Guides'!B47   <- as written in C20  (pattern 3 of 8 in this row)
        values: C=HSCL-25-depression, D=3
    F  ='HLI data on Kaya Guides'!R47   <- as written in F20  (pattern 4 of 8 in this row)
        values: F=Egypt
    H,L  entered values: H=0.22, L=0.022
    M  =C20   <- as written in M20  (pattern 5 of 8 in this row)
        values: M=HSCL-25-depression
    O  ='HLI data on Kaya Guides'!BA47+'HLI data on Kaya Guides'!BB47   <- as written in O20  (pattern 6 of 8 in this row)  fmt #,##0
        values: O=538
    Q  =R20*0.65+S20*0.35   <- as written in Q20  (pattern 7 of 8 in this row)  fmt 0.00%
        values: Q=0.1932352941
    R  =O20/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R20  (pattern 8 of 8 in this row)  fmt 0.00%
        values: R=0.243438914
    S  entered values: S=0.1  fmt 0%
    E,I:J,N,P  EMPTY (no value, no formula)
[21] A="Buchert et al. 2024" | B="https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1004460" | C="WHO-DAS" | F="Egypt" | G="Refugees" | K="Hedges' g"
    D  entered values: D=0  fmt 0.0
    H,L  entered values: H=0.25, L=0.011
    O  entered values: O=538  fmt #,##0
    Q  =R21*0.65+S21*0.35   <- as written in Q21  (pattern 1 of 2 in this row)  fmt 0.00%
        values: Q=0.1932352941
    R  =O21/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R21  (pattern 2 of 2 in this row)  fmt 0.00%
        values: R=0.243438914
    S  entered values: S=0.1  fmt 0%
    E,I:J,M:N,P  EMPTY (no value, no formula)
[22] A="Buchert et al. 2024" | B="https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1004460" | C="WHO-DAS" | F="Egypt" | G="Refugees" | K="Hedges' g"
    D  entered values: D=3  fmt 0.0
    H,L  entered values: H=0.22, L=0.023
    O  entered values: O=538  fmt #,##0
    Q  =R22*0.65+S22*0.35   <- as written in Q22  (pattern 1 of 2 in this row)  fmt 0.00%
        values: Q=0.1932352941
    R  =O22/($O$3+$O$8+$O$11+$O$15+$O$22)   <- as written in R22  (pattern 2 of 2 in this row)  fmt 0.00%
        values: R=0.243438914
    S  entered values: S=0.1  fmt 0%
    E,I:J,M:N,P  EMPTY (no value, no formula)
[23] A="Heim et al. 2024" | B="https://cpe.psychopen.eu/index.php/cpe/article/view/2743/2743.pdf" | F="Switzerland and Germany" | G="Refugees" | M="Kessler Psychological Distress Scale"
[24] B="https://cpe.psychopen.eu/index.php/cpe/article/view/2743/2743.pdf" | F="Switzerland and Germany" | M="Kessler Psychological Distress Scale"
```
