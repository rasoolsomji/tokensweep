# Pure Earth budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Pure Earth, Project budget, June 7, 2021" [note]
[3] A="GiveWell"
[4] D="YEAR 1 (7/1/2021 - 6/30/2022)" | I="YEAR 2 (7/1/2022 - 6/30/2023)" | N="YEAR 3 (7/1/2023 - 6/30/2024)" | S="TOTAL"
[5] D="DIRECT COSTS" | F="INDIRECT" | G="TOTAL" | H="%" | I="DIRECT COSTS" | K="INDIRECT" | L="TOTAL" | M="%" | N="DIRECT COSTS" | P="INDIRECT" | Q="TOTAL" | R="%" | S="DIRECT COSTS" | U="INDIRECT" | V="TOTAL" | W="%" | Y="Original budget total" | Z="Change" | AA="Revised budget total"
[6] A="Country" | B="Months" | D="In-country" | E="HQ staff" | I="In-country" | J="HQ staff" | N="In-country" | O="HQ staff" | S="In-country" | T="HQ staff" | AB="Country" | AC="Months"
[7] A="Bangladesh" | AB="Bangladesh"
    B,AC  entered values: B=44214, AC=44214  fmt m-d
    D:G,I:L,S:V,Y:Z  entered values: D=351193, E=42838, F=70926, G=464956, I=307255, J=26964, K=60159, L=394379, S=658449, T=69801, U=131085, V=859335, Y=827435, Z=31901  fmt "$"#,##0
    H,M,W  entered values: H=0.16, M=0.14, W=0.11  fmt 0%
    AA  =sum(Y7:Z7)   <- as written in AA7  fmt "$"#,##0
        values: AA=859336
    C,N:R,X  EMPTY (no value, no formula)
[8] A="India/Bihar" | AB="India/Bihar"
    B,AC  entered values: B=44226, AC=44226  fmt m-d
    D:G,I:L,N:Q,S:V,Y:Z  entered values: D=395320, E=42838, F=78868, G=517026, I=245318, J=53928, K=53864, L=353110, N=313939, O=49991, P=65507, Q=429437, S=954577, T=146756, U=198240, V=1299573, Y=745588, Z=553985  fmt "$"#,##0
    H,M,R,W  entered values: H=0.17, M=0.13, R=0.19, W=0.16  fmt 0%
    AA  =sum(Y8:Z8)   <- as written in AA8  fmt "$"#,##0
        values: AA=1299573
    C,X  EMPTY (no value, no formula)
[9] A="India/other" | AB="India/other"
    B,AC  entered values: B=44226, AC=44226  fmt m-d
    D:G,I:L,N:Q,S:V,Y:Z  entered values: D=311499, E=42838, F=63781, G=418117, I=320806, J=53928, K=67452, L=442185, N=347272, O=49991, P=71507, Q=468770, S=979577, T=146756, U=202740, V=1329073, Y=905997, Z=423076  fmt "$"#,##0
    H,M,R,W  entered values: H=0.14, M=0.16, R=0.21, W=0.17  fmt 0%
    AA  =sum(Y9:Z9)   <- as written in AA9  fmt "$"#,##0
        values: AA=1329073
    C,X  EMPTY (no value, no formula)
[10] A="Philippines" | AB="Philippines"
    B,AC  entered values: B=44226, AC=44226  fmt m-d
    D:G,I:L,N:Q,S:V,Y:Z  entered values: D=212533, E=42838, F=45967, G=301337, I=309636, J=53928, K=65441, L=429005, N=175505, O=49991, P=40589, Q=266086, S=697674, T=146756, U=151997, V=996427, Y=996045, Z=383  fmt "$"#,##0
    H,M,R,W  entered values: H=0.1, M=0.15, R=0.12, W=0.12  fmt 0%
    AA  =sum(Y10:Z10)   <- as written in AA10  fmt "$"#,##0
        values: AA=996428
    C,X  EMPTY (no value, no formula)
[11] A="RMS" | AB="RMS"
    B,AC  entered values: B=44208, AC=44208  fmt m-d
    D:G,Q,S:V,Y:Z  entered values: D=331591, E=42838, F=67397, G=441826, Q=0, S=331591, T=42838, U=67397, V=441826, Y=499384, Z=-57558  fmt "$"#,##0
    H,R,W  entered values: H=0.15, R=0, W=0.06  fmt 0%
    AA  =sum(Y11:Z11)   <- as written in AA11  fmt "$"#,##0
        values: AA=441826
    C,I:P,X  EMPTY (no value, no formula)
[12] A="Additional 2 countries" | B="7-36" | AB="Additional 2 countries" | AC="7-36"
    E:G,I:L,N:Q,S:V,Y:Z  entered values: E=91508, F=16471, G=107979, I=426533, J=53928, K=86483, L=566943, N=345459, O=99982, P=80179, Q=525620, S=771992, T=245417, U=183134, V=1200543, Y=1035386, Z=165157  fmt "$"#,##0
    H,M,R,W  entered values: H=0.04, M=0.2, R=0.24, W=0.15  fmt 0%
    AA  =sum(Y12:Z12)   <- as written in AA12  fmt "$"#,##0
        values: AA=1200543
    X  EMPTY (no value, no formula)
[13] A="GAHP" | B="1-36" | AB="GAHP" | AC="1-36"
    D,F:G,I,K:L,N,P:Q,S,U:V,Y:Z  entered values: D=150000, F=27000, G=177000, I=150000, K=27000, L=177000, N=150000, P=27000, Q=177000, S=450000, U=81000, V=531000, Y=708000, Z=-177000  fmt "$"#,##0
    H,M,R,W  entered values: H=0.06, M=0.06, R=0.08, W=0.07  fmt 0%
    AA  =sum(Y13:Z13)   <- as written in AA13  fmt "$"#,##0
        values: AA=531000
    E,J,O,T,X  EMPTY (no value, no formula)
[14] A="MEL" | B="1-36" | AB="MEL" | AC="1-36"
    D:G,I:L,N:Q,S:V,Y:Z  entered values: D=151650, E=121440, F=49156, G=322246, I=122685, J=125083, K=44598, L=292366, N=83621, O=128836, P=38242, Q=250699, S=357956, T=375359, U=131997, V=865312, Y=1093162, Z=-227850  fmt "$"#,##0
    H,M,R,W  entered values: H=0.11, M=0.1, R=0.11, W=0.11  fmt 0%
    AA  =sum(Y14:Z14)   <- as written in AA14  fmt "$"#,##0
        values: AA=865312
    X  EMPTY (no value, no formula)
[15] A="Comms" | B="1-36" | AB="Comms" | AC="1-36"
    D:G,I:L,N:Q,S:V,Y:Z  entered values: D=108000, E=65464, F=31223, G=204687, I=62882, J=67428, K=23456, L=153765, N=30616, O=69450, P=18012, Q=118078, S=201497, T=202342, U=72691, V=476530, Y=772942, Z=-296411  fmt "$"#,##0
    H,M,R,W  entered values: H=0.07, M=0.05, R=0.05, W=0.06  fmt 0%
    AA  =sum(Y15:Z15)   <- as written in AA15  fmt "$"#,##0
        values: AA=476531
    X  EMPTY (no value, no formula)
[16] A="TOTAL" | X="Total"
    D:G,I:L,N:Q,S:V,Y:AA  entered values: D=2011786, E=492599, F=450789, G=2955175, I=1945115, J=435185, K=428454, L=2808754, N=1446412, O=448241, P=341037, Q=2235690, S=5403313, T=1376025, U=1220281, V=7999619, Y=7583937, Z=415682, AA=7999619  fmt "$"#,##0
    H,M,R,W  entered values: H=1, M=1, R=1, W=1  fmt 0%
[17] X="Mexico"
    D:G,I:K,N:P,S:V  entered values: D=0.68, E=0.17, F=0.15, G=1, I=0.69, J=0.15, K=0.15, N=0.65, O=0.2, P=0.15, S=0.68, T=0.17, U=0.15, V=1  fmt 0%
    Y  entered values: Y=836243  fmt "$"#,##0
    H,L:M,Q:R,W  EMPTY (no value, no formula)
[18] X="Peru"
    Y  entered values: Y=957206  fmt "$"#,##0
[19]
    Y  entered values: Y=9377386  fmt "$"#,##0
[21] A="BLL Testing Assumptions"
[22] B="Y1" | C="Y2" | D="Y3"
[23] A="India/Bihar" | E="Vital Strategies, baseline and endline"
    B,D  entered values: B=1500, D=1500
[24] A="India/other" | E="Vital Strategies, baseline and endline"
    B:D  entered values: B=1005, C=495, D=1500
[25] A="Philippines" | E="natl survey + VS at 50% rate, endline"
    C:D  entered values: C=495, D=1005
[26] A="Add1" | E="natl survey + VS at 50% rate, baseline"
    B:C  entered values: B=495, C=1005
[27] A="Add2" | E="natl survey + VS at 50% rate, baseline"
    C  entered values: C=1500
[28] A="TOTAL"
    B:D  entered values: B=3000, C=3495, D=4005
```
