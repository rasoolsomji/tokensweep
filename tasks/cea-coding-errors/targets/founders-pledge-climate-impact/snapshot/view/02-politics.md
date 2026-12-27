# Politics

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Year" | B="BEST GUESS"
[4] B="Probabilities"
[5] B="Executive Control" | D="Legislative Politics"
[6] A="Year" | B="Democratic Presidency" | C="Republican Presidency" | D="D Trifecta" | E="Divided Gov - cooperative" | F="Divided Gov - obstruction" | G="R Trifecta" | I="Math Check" | K="Probability of divided government" | L="Probability of first term President" | M="Equates to"
[7] M="Biden"
    A:B,G,L  entered values: A=2021, B=1, G=0, L=1
    C  =1-B7   <- as written in C7  (pattern 1 of 6 in this row)
        values: C=0
    D  =$B$23   <- as written in D7  (pattern 2 of 6 in this row)
        values: D=0.16
    E  =(1-$D7-$G7)*(1-$B$51)   <- as written in E7  (pattern 3 of 6 in this row)  fmt 0.00
        values: E=0.21
    F  =(1-$D7-$G7)*$B$51   <- as written in F7  (pattern 4 of 6 in this row)  fmt 0.00
        values: F=0.63
    I  =D7+E7+F7+G7   <- as written in I7  (pattern 5 of 6 in this row)  fmt 0.00
        values: I=1
    K  =E7+F7   <- as written in K7  (pattern 6 of 6 in this row)  fmt 0.00
        values: K=0.84
    H,J  EMPTY (no value, no formula)
[8] M="Biden"
    A:B,G,L  entered values: A=2022, B=1, G=0, L=1
    C  =1-B8   <- as written in C8  (pattern 1 of 6 in this row)
        values: C=0
    D  =$B$23   <- as written in D8  (pattern 2 of 6 in this row)
        values: D=0.16
    E  =(1-$D8-$G8)*(1-$B$51)   <- as written in E8  (pattern 3 of 6 in this row)  fmt 0.00
        values: E=0.21
    F  =(1-$D8-$G8)*$B$51   <- as written in F8  (pattern 4 of 6 in this row)  fmt 0.00
        values: F=0.63
    I  =D8+E8+F8+G8   <- as written in I8  (pattern 5 of 6 in this row)  fmt 0.00
        values: I=1
    K  =E8+F8   <- as written in K8  (pattern 6 of 6 in this row)  fmt 0.00
        values: K=0.84
    H,J  EMPTY (no value, no formula)
[9] M="Biden"
    A:B,G,L  entered values: A=2023, B=1, G=0, L=1
    C  =1-B9   <- as written in C9  (pattern 1 of 6 in this row)
        values: C=0
    D  =$B$26   <- as written in D9  (pattern 2 of 6 in this row)
        values: D=0.125
    E  =(1-$D9-$G9)*(1-$B$51)   <- as written in E9  (pattern 3 of 6 in this row)  fmt 0.00
        values: E=0.21875
    F  =(1-$D9-$G9)*$B$51   <- as written in F9  (pattern 4 of 6 in this row)  fmt 0.00
        values: F=0.65625
    I  =D9+E9+F9+G9   <- as written in I9  (pattern 5 of 6 in this row)  fmt 0.00
        values: I=1
    K  =E9+F9   <- as written in K9  (pattern 6 of 6 in this row)  fmt 0.00
        values: K=0.875
    H,J  EMPTY (no value, no formula)
[10] M="Biden"
    A:B,G,L  entered values: A=2024, B=1, G=0, L=1
    C  =1-B10   <- as written in C10  (pattern 1 of 6 in this row)
        values: C=0
    D  =$B$26   <- as written in D10  (pattern 2 of 6 in this row)
        values: D=0.125
    E  =(1-$D10-$G10)*(1-$B$51)   <- as written in E10  (pattern 3 of 6 in this row)  fmt 0.00
        values: E=0.21875
    F  =(1-$D10-$G10)*$B$51   <- as written in F10  (pattern 4 of 6 in this row)  fmt 0.00
        values: F=0.65625
    I  =D10+E10+F10+G10   <- as written in I10  (pattern 5 of 6 in this row)  fmt 0.00
        values: I=1
    K  =E10+F10   <- as written in K10  (pattern 6 of 6 in this row)  fmt 0.00
        values: K=0.875
    H,J  EMPTY (no value, no formula)
[11] M="not biden"
    A  entered values: A=2025
    B  =$B$37   <- as written in B11  (pattern 1 of 9 in this row)
        values: B=0.625
    C  =1-B11   <- as written in C11  (pattern 2 of 9 in this row)
        values: C=0.375
    D  =$B30*B$39+$B$35*B$40   <- as written in D11  (pattern 3 of 9 in this row)
        values: D=0.084375
    E  =(1-$D11-$G11)*(1-$B$51)   <- as written in E11  (pattern 4 of 9 in this row)  fmt 0.00
        values: E=0.20078125
    F  =(1-$D11-$G11)*$B$51   <- as written in F11  (pattern 5 of 9 in this row)  fmt 0.00
        values: F=0.60234375
    G  =B46   <- as written in G11  (pattern 6 of 9 in this row)  fmt 0.00
        values: G=0.1125
    I  =D11+E11+F11+G11   <- as written in I11  (pattern 7 of 9 in this row)  fmt 0.00
        values: I=1
    K  =E11+F11   <- as written in K11  (pattern 8 of 9 in this row)  fmt 0.00
        values: K=0.803125
    L  =1-B30   <- as written in L11  (pattern 9 of 9 in this row)
        values: L=0.675
    H,J  EMPTY (no value, no formula)
[12] M="not biden"
    A  entered values: A=2026
    B  =$B$37   <- as written in B12  (pattern 1 of 7 in this row)
        values: B=0.625
    C  =1-B12   <- as written in C12  (pattern 2 of 7 in this row)
        values: C=0.375
    D,G,L  =D11   <- as written in D12  (pattern 3 of 7 in this row)
        values: D=0.084375, G=0.1125, L=0.675
    E  =(1-$D12-$G12)*(1-$B$51)   <- as written in E12  (pattern 4 of 7 in this row)  fmt 0.00
        values: E=0.20078125
    F  =(1-$D12-$G12)*$B$51   <- as written in F12  (pattern 5 of 7 in this row)  fmt 0.00
        values: F=0.60234375
    I  =D12+E12+F12+G12   <- as written in I12  (pattern 6 of 7 in this row)  fmt 0.00
        values: I=1
    K  =E12+F12   <- as written in K12  (pattern 7 of 7 in this row)  fmt 0.00
        values: K=0.803125
    H,J  EMPTY (no value, no formula)
[13] M="not biden"
    A  entered values: A=2027
    B  =$B$37   <- as written in B13  (pattern 1 of 9 in this row)
        values: B=0.625
    C  =1-B13   <- as written in C13  (pattern 2 of 9 in this row)
        values: C=0.375
    D  =B30*B42+B35*B43   <- as written in D13  (pattern 3 of 9 in this row)  fmt 0.00
        values: D=0.06125
    E  =(1-$D13-$G13)*(1-$B$51)   <- as written in E13  (pattern 4 of 9 in this row)  fmt 0.00
        values: E=0.220625
    F  =(1-$D13-$G13)*$B$51   <- as written in F13  (pattern 5 of 9 in this row)  fmt 0.00
        values: F=0.661875
    G  =B49   <- as written in G13  (pattern 6 of 9 in this row)  fmt 0.00
        values: G=0.05625
    I  =D13+E13+F13+G13   <- as written in I13  (pattern 7 of 9 in this row)  fmt 0.00
        values: I=1
    K  =E13+F13   <- as written in K13  (pattern 8 of 9 in this row)  fmt 0.00
        values: K=0.8825
    L  =L12   <- as written in L13  (pattern 9 of 9 in this row)
        values: L=0.675
    H,J  EMPTY (no value, no formula)
[14] M="not biden"
    A  entered values: A=2028
    B  =$B$37   <- as written in B14  (pattern 1 of 7 in this row)
        values: B=0.625
    C  =1-B14   <- as written in C14  (pattern 2 of 7 in this row)
        values: C=0.375
    D,G,L  =D13   <- as written in D14  (pattern 3 of 7 in this row)  fmt 0.00
        values: D=0.06125, G=0.05625, L=0.675
    E  =(1-$D14-$G14)*(1-$B$51)   <- as written in E14  (pattern 4 of 7 in this row)  fmt 0.00
        values: E=0.220625
    F  =(1-$D14-$G14)*$B$51   <- as written in F14  (pattern 5 of 7 in this row)  fmt 0.00
        values: F=0.661875
    I  =D14+E14+F14+G14   <- as written in I14  (pattern 6 of 7 in this row)  fmt 0.00
        values: I=1
    K  =E14+F14   <- as written in K14  (pattern 7 of 7 in this row)  fmt 0.00
        values: K=0.8825
    H,J  EMPTY (no value, no formula)
[15] M="After full Biden term, or re-election loss of new president of 2024"
    A  entered values: A=2029
    B  =B58   <- as written in B15  (pattern 1 of 9 in this row)
        values: B=0.3625
    C  =1-B15   <- as written in C15  (pattern 2 of 9 in this row)
        values: C=0.6375
    D  =B64   <- as written in D15  (pattern 3 of 9 in this row)  fmt 0.00
        values: D=0.09609375
    E  =(1-$D15-$G15)*(1-$B$51)   <- as written in E15  (pattern 4 of 9 in this row)  fmt 0.00
        values: E=0.1600585938
    F  =(1-$D15-$G15)*$B$51   <- as written in F15  (pattern 5 of 9 in this row)  fmt 0.00
        values: F=0.4801757813
    G  =B74   <- as written in G15  (pattern 6 of 9 in this row)  fmt 0.00
        values: G=0.263671875
    I  =D15+E15+F15+G15   <- as written in I15  (pattern 7 of 9 in this row)  fmt 0.00
        values: I=1
    K  =E15+F15   <- as written in K15  (pattern 8 of 9 in this row)  fmt 0.00
        values: K=0.640234375
    L  =B30+B35*(1-B53)+(1-B37)*B56   <- as written in L15  (pattern 9 of 9 in this row)
        values: L=0.60625
    H,J  EMPTY (no value, no formula)
[16] M="After full Biden term, or re-election loss of new president of 2024"
    A  entered values: A=2030
    B,D,G,L  =B15   <- as written in B16  (pattern 1 of 6 in this row)
        values: B=0.3625, D=0.09609375, G=0.263671875, L=0.60625
    C  =1-B16   <- as written in C16  (pattern 2 of 6 in this row)
        values: C=0.6375
    E  =(1-$D16-$G16)*(1-$B$51)   <- as written in E16  (pattern 3 of 6 in this row)  fmt 0.00
        values: E=0.1600585938
    F  =(1-$D16-$G16)*$B$51   <- as written in F16  (pattern 4 of 6 in this row)  fmt 0.00
        values: F=0.4801757813
    I  =D16+E16+F16+G16   <- as written in I16  (pattern 5 of 6 in this row)  fmt 0.00
        values: I=1
    K  =E16+F16   <- as written in K16  (pattern 6 of 6 in this row)  fmt 0.00
        values: K=0.640234375
    H,J  EMPTY (no value, no formula)
[20] A="INPUT VALUES"
[21] B="Probability" | C="Reasoning" | D="Reference year"
[22] A="EVENTS"
[23] A="Democrats win both Georgia elections" | C="https://docs.google.com/spreadsheets/d/1HvpEF5nU85_koFhJm4Ezd7KtQZGLslBpT_KqtGDOPXs/edit?usp=sharing"
    B,D  entered values: B=0.16, D=2021
[25] A="2022 - Legislative Politics"
[26] A="Democrats win/maintain trifecta in mid-terms" | C="See main text, also https://docs.google.com/document/d/1aNQOCq_Cfce49qnX35A_KS0Xa3MPC-bwB002M0sPIWY/edit?usp=sharing"
    B,D  entered values: B=0.125, D=2022
[27] A="2024 - Executive control"
[28] A="Biden is the candidate in 2024" | C="Best guess, would be grateful for a better grounded estimate"
    B,D  entered values: B=0.5, D=2024
[29] A="Biden wins reelection" | C="General prior for re-election, usually difficult to unseat incumbement President (incumbency advantage)"
    B,D  entered values: B=0.65, D=2024
[30] A="Biden is President from 2024" | C="Derived"
    B  =B28*B29   <- as written in B30
        values: B=0.325
    D  entered values: D=2024
[33] A="Another Democrat is candidate in 2024" | C="Derived"
    B  =1-B28   <- as written in B33
        values: B=0.5
    D  entered values: D=2024
[34] A="This Democrat wins election in 2024" | C="Somewhat more risky than a re-election effort, albeit -- if Biden perceives there to be no strong alternative candidate and he is in good health he will likely run again, so this probability includes an "observed" strong Democratic candidate"
    B,D  entered values: B=0.6, D=2024
[35] A="Another Democrat is President from 2024" | C="Derived"
    B  =B33*B34   <- as written in B35
        values: B=0.3
    D  entered values: D=2024
[37] A="Democratic President in 2024" | C="Derived"
    B  =B30+B35   <- as written in B37
        values: B=0.625
    D  entered values: D=2024
[38] A="2024- Legislative Politics / Democratic angle"
[39] A="Democratic Trifecta under Biden from 2024" | C="Overall quite unlikely, no President in recent history held a trifecta after re-election"
    B,D  entered values: B=0.075, D=2024
[40] A="Democratic Trifecta under other Dem from 2024" | C="Somewhat more likely than the base prior (15%) for a newly elected President as the win in 2024 is a bit of a higher bar and included as "observation"."
    B,D  entered values: B=0.2, D=2024
[41] A="2026 - Legislative Politics"
[42] A="Democratic Trifecta under Biden from 2026" | C="Based on historical track record, this is very unlikely"
    B,D  entered values: B=0.05, D=2026
[43] A="Democratic Trifecta under other Dem from 2026" | C="A bit higher than 2022 probability given that a Democratic win in 2024 with a new candidate would likely be in a somewhat more Democratic environment, overall"
    B,D  entered values: B=0.15, D=2026
[44] A="2024 - Legislative Politics / Republican angle"
[45] A="Republican trifecta conditional on 2024 Presidential victory" | C="Somewhat higher than for a first-term Democrat winning, as a Republican win would be more surprising -- would be a "strong backlash" scenario."
    B,D  entered values: B=0.3, D=2024
[46] A="Overall probability of Republican trifecta in 2024" | C="Derived"
    B  =(1-B37)*B45   <- as written in B46
        values: B=0.1125
    D  entered values: D=2024
[47] A="2026 - Legislative politics / Republican angle"
[48] A="Republican trifecta after first mid-term" | C="Same as first-term Democrat"
    B,D  entered values: B=0.15, D=2026
[49] A="Republican trifecta from 2026" | C="Derived"
    B  =(1-B37)*B48   <- as written in B49
        values: B=0.05625
    D  entered values: D=2026
[50] A="Timeless"
[51] A="Obstruction probability under divided government" | C="https://docs.google.com/document/d/1mPdRFypA9fz5Ha6TJLo-n-9ueDrfBYrfQDIAkq4Gpuw/edit?usp=sharing"
    B  entered values: B=0.75
[52] A="2028 - Executive Control"
[53] A="Probability that a newly elected Democrat President would win in 2028" | C="On the one hand, re-election is significantly more likely for a first-time President when partisan control switched (0.65 throughout the rest of this model). On the other hand, because this Democrat would follow a 1-term Democrat (Biden) in this scenario, we also need to integrate the probabilities for a 12-year control by party, which has been quite rare in recent history (last time between 1980-…"
    B,D  entered values: B=0.5, D=2028
[54] A="Probability that a Democrat after Biden would win in 2028" | C="Has been somewhat unlikely over the past decades"
    B,D  entered values: B=0.25, D=2028
[56] A="Probability Democrats win in 2028 if losing in 2024" | C="General prior on unseating incumbent"
    B,D  entered values: B=0.35, D=2028
[58] A="Overall probability of a Democratic President in 2028" | C="Derived"
    B  =(1-B37)*B56 + B35*B53+B30*B54   <- as written in B58
        values: B=0.3625
    D  entered values: D=2028
[59] A="2028 - Legislative Politics / Democratic angle"
[60] A="Dem Trifecta in 2nd term of non-Biden Democrat in 2028" | C="Overall quite unlikely, no President in recent history held a trifecta after re-election"
    B,D  entered values: B=0.075, D=2028
[61] A="Dem Trifecta in 1st term of Dem after 8 year Biden term" | C="Overall quite unlikely, no President in recent history held a trifecta after re-election"
    B,D  entered values: B=0.075, D=2028
[62] A="Dem Trifecta in 1st term of new Democrat after 2024 loss" | C="General high likelihood of trifecta upon first election"
    B,D  entered values: B=0.6, D=2028
[64] A="Overall probability of Dem trifecta in 2028" | C="Derived"
    B  =B30*B54*B61+B35*B53*B60+(1-B37)*B56*B62   <- as written in B64
        values: B=0.09609375
    D  entered values: D=2028
[65] A="2028 - Legislative Politics / Republican angle"
[66] A="Republican who won in 2024 wins re-election in 2028" | C="General prior for re-election, usually difficult to unseat incumbement President (incumbency advantage)"
    B,D  entered values: B=0.65, D=2028
[67] A="Republican wins after 8 years of Biden in 2028" | C="Derived"
    B  =1-B54   <- as written in B67
        values: B=0.75
    D  entered values: D=2028
[68] A="Republican wins against 1st term Democrat in 2028" | C="Derived"
    B  =1-B53   <- as written in B68
        values: B=0.5
    D  entered values: D=2028
[70] A="Republican trifecta in second-term of Republican elected in 2024" | C="General prior for this being unlikely, adjusted upward somewhat (by 50%) given that a 2024 win of Republicans would be an upsert that would be indicative of a more Republican-leaning environment"
    B  =0.075*1.5   <- as written in B70
        values: B=0.1125
    D  entered values: D=2028
[71] A="Republicans win trifecta after 8 years of Biden conditional on presidency" | C="General high likelihood of trifecta upon first election"
    B,D  entered values: B=0.6, D=2028
[72] A="Republicans win trifecta after defeating first-term Democrat" | C="General high likelihood of trifecta upon first election"
    B,D  entered values: B=0.6, D=2028
[74] A="Overall probability of Republican trifecta in 2028" | C="Derived"
    B  =(1-B37)*B66*B70+B30*B67*B71+B35*B68*B72   <- as written in B74
        values: B=0.263671875
    D  entered values: D=2028
```
