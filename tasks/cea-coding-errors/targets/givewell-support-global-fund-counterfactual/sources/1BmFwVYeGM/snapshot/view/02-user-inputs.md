# User inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="User inputs" | B="Active" | C="Staff aggregate" | D="Alex" [note] | E="Andrew" | F="Caitlin" | G="Dan" [note] | H="Isabel" | I="James" | J="Josh" | K="Marinella" | L="Michael" | M="Natalie" | N="Nicole" | O="Olivia" | P="Stephan" | Q="Tom" [note] | R="Anyone" | S="Relevant links" | T="comments"
[2] A="Shared"
[3] A="Discount rate" [note]
    B  =index($A$1:$Y$30,match($A3,$A$1:$A$30,0),match($A$14,$A$1:$Y$1,0))   <- as written in B3  (pattern 1 of 8 in this row)  fmt 0.0%
        values: B=0.03995
    C  =median(D3:Q3)   <- as written in C3  (pattern 2 of 8 in this row)  fmt 0%
        values: C=0.03995
    D,F:G,I,K:L,N:P  entered values: D=0.05, F=0.06, G=0.0325, I=0.03, K=0.024, L=0.045, N=0.03, O=0.045, P=0.0349  fmt 0.0%
    E  =average(F3,I3)   <- as written in E3  (pattern 3 of 8 in this row)  fmt 0.0%
        values: E=0.045
    H  =(I3+F3)/2   <- as written in H3  (pattern 4 of 8 in this row)  fmt 0.0%
        values: H=0.045
    J  =I3   <- as written in J3  (pattern 5 of 8 in this row)  fmt 0.0%
        values: J=0.03
    M  =(I3+F3)/2   <- as written in M3  (pattern 6 of 8 in this row)  fmt 0.0%
        values: M=0.045
    Q  =J3   <- as written in Q3  (pattern 7 of 8 in this row)  fmt 0.0%
        values: Q=0.03
    S  =HYPERLINK("https://docs.google.com/document/d/1_NhuiqbcdITySX8_fuU_RTJ3fXfQWoiLFL6_yIw97SQ/edit?usp=sharing","Former Research Analyst Emma Trefethen wrote an internal document about discount rates that many staff found very helpful. You can view it here.")   <- as written in S3  (pattern 8 of 8 in this row)
        values: S=Former Research Analyst Emma Trefethen w…
    R  EMPTY (no value, no formula)
[5] A="Deworming — General"
[6] A="Replicability adjustment for deworming" [note]
    B  =index($A$1:$Y$30,match($A6,$A$1:$A$30,0),match($A$14,$A$1:$Y$1,0))   <- as written in B6  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.13
    C  =median(D6:Q6)   <- as written in C6  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.13
    D,F:G,J:L,N:P  entered values: D=0.13, F=0.12, G=0.13, J=0.13, K=0.13, L=0.13, N=0.13, O=0.13, P=0.13  fmt 0%
    E  =J6   <- as written in E6  (pattern 3 of 7 in this row)  fmt 0%
        values: E=0.13
    H  =(F6+J6)/2   <- as written in H6  (pattern 4 of 7 in this row)  fmt 0%
        values: H=0.125
    I  =J6   <- as written in I6  (pattern 5 of 7 in this row)  fmt 0%
        values: I=0.13
    M  =J6   <- as written in M6  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.13
    Q  =J6   <- as written in Q6  (pattern 7 of 7 in this row)  fmt 0.0%
        values: Q=0.13
[8] A="Cash — GiveDirectly"
[9] A="Percentage of transfers invested"
    B  =index($A$1:$Y$30,match($A9,$A$1:$A$30,0),match($A$14,$A$1:$Y$1,0))   <- as written in B9  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.39
    C  =median(D9:Q9)   <- as written in C9  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.39
    D:G,I:L,N:P  entered values: D=0.39, E=0.39, F=0.39, G=0.39, I=0.39, J=0.39, K=0.39, L=0.39, N=0.39, O=0.39, P=0.39  fmt 0%
    H  =F9   <- as written in H9  (pattern 3 of 5 in this row)  fmt 0%
        values: H=0.39
    M,Q  =F9   <- as written in M9  (pattern 4 of 5 in this row)  fmt 0%
        values: M=0.39, Q=0.39
    S  =HYPERLINK("https://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/haushofer_shapiro_uct_2013.11.16.pdf","Haushofer & Shapiro 2013")   <- as written in S9  (pattern 5 of 5 in this row)
        values: S=Haushofer & Shapiro 2013
    R  EMPTY (no value, no formula)
[10] A="Return on investment" [note] | T="Chris Smith, a former GiveWell Research Analyst, wrote up the following reasoning for the value he chose for this parameter. Since some current staff members have based their decisions on Chris's logic, we are including his reasoning here I would guess that roofs are an unusually good investment item. I expect that most other assets GiveDirectly's recipients invest in offer lower returns for fewer…"
    B  =index($A$1:$Y$30,match($A10,$A$1:$A$30,0),match($A$14,$A$1:$Y$1,0))   <- as written in B10  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.1
    C  =median(D10:Q10)   <- as written in C10  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1
    D:G,I:P  entered values: D=0.1, E=0.1, F=0.1, G=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1  fmt 0%
    H  =F10   <- as written in H10  (pattern 3 of 5 in this row)  fmt 0%
        values: H=0.1
    Q  =J10   <- as written in Q10  (pattern 4 of 5 in this row)  fmt 0%
        values: Q=0.1
    S  =HYPERLINK("http://www.givewell.org/international/technical/programs/cash-transfers#What_return_on_investment_do_cash-transfer_recipients_earn","Cash Transfers — What return on investment do cash-transfer recipients earn?")   <- as written in S10  (pattern 5 of 5 in this row)
        values: S=Cash Transfers — What return on investme…
    R  EMPTY (no value, no formula)
[11] A="Duration of investment benefits (in years)" [note]
    B  =index($A$1:$Y$30,match($A11,$A$1:$A$30,0),match($A$14,$A$1:$Y$1,0))   <- as written in B11  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=10
    C  =median(D11:Q11)   <- as written in C11  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=10
    D:G,I:L,N:P  entered values: D=10, E=15, F=10, G=10, I=5, J=10, K=10, L=5, N=10, O=10, P=10  fmt #,##0
    H  =F11   <- as written in H11  (pattern 3 of 4 in this row)  fmt #,##0
        values: H=10
    M,Q  =F11   <- as written in M11  (pattern 4 of 4 in this row)  fmt #,##0
        values: M=10, Q=10
[13] A="Active column pulls from:" [note]
[14]
    A  =Results!B6   <- as written in A14  fmt 0.0
        values: A=Staff aggregate
```
