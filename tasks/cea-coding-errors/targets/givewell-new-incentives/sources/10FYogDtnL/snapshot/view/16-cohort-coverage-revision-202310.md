# Cohort Coverage Revision_202310

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="Maximum Absolute Difference"
    F  =MAX(I1:Y1)   <- as written in F1  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.046
    I,K,M,O,Q,S,U,W,Y  =MAX(ABS(I6:I33))   <- as written in I1  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.0378, K=0.0352, M=0.0305, O=0.030324595, Q=0.0385, S=0.043, U=0.046, W=0.0294, Y=0.0258
    H,J,L,N,P,R,T,V,X  EMPTY (no value, no formula)
[2] G="Maximum Increase"
    F  =MAX(I2:Y2)   <- as written in F2  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.046
    I,K,M,O,Q,S,U,W,Y  =MAX(I6:I33)   <- as written in I2  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.0226, K=0.0352, M=0.0305, O=0.0301, Q=0.035, S=0.0141, U=0.046, W=0.0184, Y=0.0193
    H,J,L,N,P,R,T,V,X  EMPTY (no value, no formula)
[3] G="Maximum Decrease"
    F  =MAX(I3:Y3)   <- as written in F3  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.043
    I,K,M,O,Q,S,U,W,Y  =ABS(MIN(I6:I33))   <- as written in I3  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.0378, K=0.0251, M=0.0254, O=0.030324595, Q=0.0385, S=0.043, U=0.0115, W=0.0294, Y=0.0258
    H,J,L,N,P,R,T,V,X  EMPTY (no value, no formula)
[4] A="Revised values" | AA="Original values before change"
[5] A="Cohort" | B="Identifier" | C="Data_Partition" | D="Type" | E="PSUs" | F="EAs" | G="Surveys" | H="BCG" | I="Difference" | J="PENTA1" | K="Difference" | L="PENTA2" | M="Difference" | N="PENTA3" | O="Difference" | P="MEASLES" | Q="Difference" | R="VitaminA" | S="Difference" | T="Scar_Validation" | U="Difference" | V="Scar_Presence" | W="Difference" | X="Incentive_Aware" | Y="Difference" | AA="Cohort" | AB="Identifier" | AC="Data_Partition" | AD="Type" | AE="PSUs" | AF="EAs" | AG="Surveys" | AH="BCG" | AI="PENTA1" | AJ="PENTA2" | AK="PENTA3" | AL="MEASLES" | AM="VitaminA" | AN="Scar_Validation" | AO="Scar_Presence" | AP="Incentive_Aware"
[6] B="1B" | C="Weighted 3/15" | D="Qualified" | AB="1B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=1, E=164, F=171, G=440, AA=1, AE=164, AF=171, AG=425
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.5141, J=0.4505, L=0.4208, N=0.3061, P=0.2842, R=0.545, T=0.8505, V=0.404, X=0.2976, AH=0.5068, AI=0.4416, AJ=0.4106, AK=0.295, AL=0.2825, AM=0.5415, AN=0.8475, AO=0.3984, AP=0.3006  fmt 0.00%
    I  =AH6-H6   <- as written in I6  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0073
    K  =AI6-J6   <- as written in K6  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0089
    M  =AJ6-L6   <- as written in M6  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0102
    O  =AK6-N6   <- as written in O6  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0111
    Q  =AL6-P6   <- as written in Q6  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0017
    S  =AM6-R6   <- as written in S6  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.0035
    U  =AN6-T6   <- as written in U6  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.003
    W  =AO6-V6   <- as written in W6  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0056
    Y  =AP6-X6   <- as written in Y6  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.003
    Z  EMPTY (no value, no formula)
[7] B="2B" | C="Weighted 3/15" | D="Qualified" | AB="2B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=2, E=164, F=173, G=382, AA=2, AE=164, AF=173, AG=358
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.4763, J=0.4097, L=0.3912, N=0.3003, P=0.2667, R=0.3202, T=0.798, V=0.3548, X=0.1695, AH=0.4984, AI=0.4449, AJ=0.4217, AK=0.3304, AL=0.2827, AM=0.3277, AN=0.8262, AO=0.3732, AP=0.1515  fmt 0.00%
    I  =AH7-H7   <- as written in I7  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.0221
    K  =AI7-J7   <- as written in K7  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0352
    M  =AJ7-L7   <- as written in M7  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0305
    O  =AK7-N7   <- as written in O7  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0301
    Q  =AL7-P7   <- as written in Q7  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.016
    S  =AM7-R7   <- as written in S7  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0075
    U  =AN7-T7   <- as written in U7  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0282
    W  =AO7-V7   <- as written in W7  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0184
    Y  =AP7-X7   <- as written in Y7  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.018
    Z  EMPTY (no value, no formula)
[8] B="3B" | C="Weighted 3/15" | D="Qualified" | AB="3B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=3, E=164, F=168, G=462, AA=3, AE=164, AF=168, AG=449
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.4777, J=0.4669, L=0.4289, N=0.3473, P=0.2979, R=0.4535, T=0.8109, V=0.3449, X=0.2538, AH=0.4559, AI=0.4484, AJ=0.4094, AK=0.326, AL=0.2787, AM=0.455, AN=0.8117, AO=0.3249, AP=0.2601  fmt 0.00%
    I  =AH8-H8   <- as written in I8  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0218
    K  =AI8-J8   <- as written in K8  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0185
    M  =AJ8-L8   <- as written in M8  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0195
    O  =AK8-N8   <- as written in O8  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0213
    Q  =AL8-P8   <- as written in Q8  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0192
    S  =AM8-R8   <- as written in S8  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0015
    U  =AN8-T8   <- as written in U8  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0008
    W  =AO8-V8   <- as written in W8  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.02
    Y  =AP8-X8   <- as written in Y8  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0063
    Z  EMPTY (no value, no formula)
[9] B="4B" | C="Weighted 3/15" | D="Qualified" | AB="4B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=4, E=140, F=156, G=407, AA=4, AE=140, AF=159, AG=355
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.4692, J=0.3718, L=0.3618, N=0.2546, P=0.2351, R=0.4045, T=0.6618, V=0.483, X=0.2005, AH=0.4668, AI=0.3709, AJ=0.3613, AK=0.2555, AL=0.2557, AM=0.3711, AN=0.6827, AO=0.4835, AP=0.2132  fmt 0.00%
    I  =AH9-H9   <- as written in I9  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0024
    K  =AI9-J9   <- as written in K9  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0009
    M  =AJ9-L9   <- as written in M9  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0005
    O  =AK9-N9   <- as written in O9  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0009
    Q  =AL9-P9   <- as written in Q9  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0206
    S  =AM9-R9   <- as written in S9  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.0334
    U  =AN9-T9   <- as written in U9  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0209
    W  =AO9-V9   <- as written in W9  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0005
    Y  =AP9-X9   <- as written in Y9  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0127
    Z  EMPTY (no value, no formula)
[10] B="5B" | C="Weighted 3/15" | D="Qualified" | AB="5B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=5, E=140, F=181, G=408, AA=5, AE=140, AF=181, AG=308
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.3765, J=0.3754, L=0.3585, N=0.2927, P=0.2596, R=0.394, T=0.7784, V=0.3398, X=0.143, AH=0.3991, AI=0.4042, AJ=0.3834, AK=0.3184, AL=0.2946, AM=0.4038, AN=0.8244, AO=0.3439, AP=0.1172  fmt 0.00%
    I  =AH10-H10   <- as written in I10  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.0226
    K  =AI10-J10   <- as written in K10  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0288
    M  =AJ10-L10   <- as written in M10  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0249
    O  =AK10-N10   <- as written in O10  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0257
    Q  =AL10-P10   <- as written in Q10  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.035
    S  =AM10-R10   <- as written in S10  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0098
    U  =AN10-T10   <- as written in U10  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.046
    W  =AO10-V10   <- as written in W10  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0041
    Y  =AP10-X10   <- as written in Y10  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0258
    Z  EMPTY (no value, no formula)
[11] B="6B" | C="Weighted 3/15" | D="Qualified" | AB="6B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=6, E=140, F=126, G=352, AA=6, AE=140, AF=126, AG=389
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.214, J=0.1376, L=0.1256, N=0.0876, P=0.1405, R=0.2555, T=0.5811, V=0.2138, X=0.0804, AH=0.2221, AI=0.144, AJ=0.131, AK=0.092, AL=0.1482, AM=0.2676, AN=0.5814, AO=0.226, AP=0.0852  fmt 0.00%
    I  =AH11-H11   <- as written in I11  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.0081
    K  =AI11-J11   <- as written in K11  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0064
    M  =AJ11-L11   <- as written in M11  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0054
    O  =AK11-N11   <- as written in O11  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0044
    Q  =AL11-P11   <- as written in Q11  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0077
    S  =AM11-R11   <- as written in S11  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0121
    U  =AN11-T11   <- as written in U11  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0003
    W  =AO11-V11   <- as written in W11  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0122
    Y  =AP11-X11   <- as written in Y11  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0048
    Z  EMPTY (no value, no formula)
[12] B="7B" | C="Weighted 3/15" | D="Qualified" | AB="7B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=7, E=170, F=145, G=408, AA=7, AE=170, AF=145, AG=480
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.6745, J=0.6393, L=0.5532, N=0.4229, P=0.4389, R=0.5697, T=0.8113, V=0.5068, X=0.2111, AH=0.6769, AI=0.6484, AJ=0.5569, AK=0.4264, AL=0.4448, AM=0.5709, AN=0.8139, AO=0.5143, AP=0.2197  fmt 0.00%
    I  =AH12-H12   <- as written in I12  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.0024
    K  =AI12-J12   <- as written in K12  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0091
    M  =AJ12-L12   <- as written in M12  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0037
    O  =AK12-N12   <- as written in O12  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0035
    Q  =AL12-P12   <- as written in Q12  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0059
    S  =AM12-R12   <- as written in S12  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0012
    U  =AN12-T12   <- as written in U12  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0026
    W  =AO12-V12   <- as written in W12  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0075
    Y  =AP12-X12   <- as written in Y12  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0086
    Z  EMPTY (no value, no formula)
[13] B="8B" | C="Weighted 3/15" | D="Qualified" | AB="8B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=8, E=140, F=144, G=418, AA=8, AE=140, AF=144, AG=407
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.4065, J=0.3167, L=0.2721, N=0.2029, P=0.2013, R=0.4125, T=0.7714, V=0.3252, X=0.1656, AH=0.4158, AI=0.3241, AJ=0.2795, AK=0.2083, AL=0.204, AM=0.4164, AN=0.7729, AO=0.3319, AP=0.1679  fmt 0.00%
    I  =AH13-H13   <- as written in I13  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.0093
    K  =AI13-J13   <- as written in K13  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0074
    M  =AJ13-L13   <- as written in M13  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0074
    O  =AK13-N13   <- as written in O13  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0054
    Q  =AL13-P13   <- as written in Q13  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0027
    S  =AM13-R13   <- as written in S13  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0039
    U  =AN13-T13   <- as written in U13  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0015
    W  =AO13-V13   <- as written in W13  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0067
    Y  =AP13-X13   <- as written in Y13  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0023
    Z  EMPTY (no value, no formula)
[14] B="9B" | C="Weighted 3/15" | D="Qualified" | AB="9B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=9, E=164, F=163, G=432, AA=9, AE=164, AF=163, AG=432
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.2481, J=0.2071, L=0.1957, N=0.1553, P=0.173, R=0.386, T=0.651, V=0.1944, X=0.0805, AH=0.2558, AI=0.2134, AJ=0.2002, AK=0.1579, AL=0.1678, AM=0.3974, AN=0.6639, AO=0.2058, AP=0.0802  fmt 0.00%
    I  =AH14-H14   <- as written in I14  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.0077
    K  =AI14-J14   <- as written in K14  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0063
    M  =AJ14-L14   <- as written in M14  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0045
    O  =AK14-N14   <- as written in O14  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0026
    Q  =AL14-P14   <- as written in Q14  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0052
    S  =AM14-R14   <- as written in S14  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0114
    U  =AN14-T14   <- as written in U14  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0129
    W  =AO14-V14   <- as written in W14  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0114
    Y  =AP14-X14   <- as written in Y14  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0003
    Z  EMPTY (no value, no formula)
[15] B="10B" | C="Weighted 3/15" | D="Qualified" | AB="10B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=10, E=164, F=158, G=408, AA=10, AE=164, AF=158, AG=425
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.5967, J=0.5779, L=0.532, N=0.451, P=0.441, R=0.5335, T=0.7881, V=0.5859, X=0.138, AH=0.5865, AI=0.5652, AJ=0.5258, AK=0.4442, AL=0.4429, AM=0.5274, AN=0.7858, AO=0.572, AP=0.1469  fmt 0.00%
    I  =AH15-H15   <- as written in I15  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0102
    K  =AI15-J15   <- as written in K15  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0127
    M  =AJ15-L15   <- as written in M15  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0062
    O  =AK15-N15   <- as written in O15  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0068
    Q  =AL15-P15   <- as written in Q15  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0019
    S  =AM15-R15   <- as written in S15  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.0061
    U  =AN15-T15   <- as written in U15  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.0023
    W  =AO15-V15   <- as written in W15  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0139
    Y  =AP15-X15   <- as written in Y15  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0089
    Z  EMPTY (no value, no formula)
[16] B="11B" | C="Weighted 3/15" | D="Qualified" | AB="11B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=11, E=200, F=163, G=457, AA=11, AE=200, AF=163, AG=556
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.6934, J=0.689, L=0.6269, N=0.4755, P=0.3934, R=0.5565, T=0.8496, V=0.5314, X=0.2497, AH=0.6818, AI=0.6904, AJ=0.6351, AK=0.4889, AL=0.4032, AM=0.5663, AN=0.848, AO=0.5115, AP=0.2539  fmt 0.00%
    I  =AH16-H16   <- as written in I16  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0116
    K  =AI16-J16   <- as written in K16  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0014
    M  =AJ16-L16   <- as written in M16  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0082
    O  =AK16-N16   <- as written in O16  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0134
    Q  =AL16-P16   <- as written in Q16  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0098
    S  =AM16-R16   <- as written in S16  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0098
    U  =AN16-T16   <- as written in U16  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.0016
    W  =AO16-V16   <- as written in W16  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0199
    Y  =AP16-X16   <- as written in Y16  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0042
    Z  EMPTY (no value, no formula)
[17] B="12B" | C="Weighted 3/15" | D="Qualified" | AB="12B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=12, E=164, F=167, G=323, AA=12, AE=164, AF=167, AG=319
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.6809, J=0.6226, L=0.5907, N=0.4661, P=0.4555, R=0.452, T=0.8328, V=0.6238, X=0.1522, AH=0.6605, AI=0.5975, AJ=0.5653, AK=0.4463, AL=0.4205, AM=0.4234, AN=0.8333, AO=0.601, AP=0.1457  fmt 0.00%
    I  =AH17-H17   <- as written in I17  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0204
    K  =AI17-J17   <- as written in K17  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0251
    M  =AJ17-L17   <- as written in M17  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0254
    O  =AK17-N17   <- as written in O17  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0198
    Q  =AL17-P17   <- as written in Q17  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.035
    S  =AM17-R17   <- as written in S17  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.0286
    U  =AN17-T17   <- as written in U17  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0005
    W  =AO17-V17   <- as written in W17  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0228
    Y  =AP17-X17   <- as written in Y17  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0065
    Z  EMPTY (no value, no formula)
[18] B="13B" | C="Weighted 3/15" | D="Qualified" | AB="13B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=13, E=164, F=155, G=307, AA=13, AE=164, AF=155, AG=327
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.6726, J=0.6009, L=0.5533, N=0.4163, P=0.4256, R=0.5703, T=0.8156, V=0.5997, X=0.111, AH=0.6594, AI=0.6113, AJ=0.5445, AK=0.3941, AL=0.4118, AM=0.5612, AN=0.8421, AO=0.5832, AP=0.1107  fmt 0.00%
    I  =AH18-H18   <- as written in I18  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0132
    K  =AI18-J18   <- as written in K18  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0104
    M  =AJ18-L18   <- as written in M18  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0088
    O  =AK18-N18   <- as written in O18  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0222
    Q  =AL18-P18   <- as written in Q18  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0138
    S  =AM18-R18   <- as written in S18  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.0091
    U  =AN18-T18   <- as written in U18  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0265
    W  =AO18-V18   <- as written in W18  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0165
    Y  =AP18-X18   <- as written in Y18  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0003
    Z  EMPTY (no value, no formula)
[19] B="14B" | C="Weighted 3/15" | D="Qualified" | AB="14B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=14, E=164, F=171, G=347, AA=14, AE=164, AF=171, AG=336
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.5931, J=0.5504, L=0.4859, N=0.3464, P=0.2734, R=0.439, T=0.8552, V=0.4933, X=0.1589, AH=0.5965, AI=0.5446, AJ=0.485, AK=0.3524, AL=0.2732, AM=0.4221, AN=0.8437, AO=0.5065, AP=0.1457  fmt 0.00%
    I  =AH19-H19   <- as written in I19  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.0034
    K  =AI19-J19   <- as written in K19  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0058
    M  =AJ19-L19   <- as written in M19  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0009
    O  =AK19-N19   <- as written in O19  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.006
    Q  =AL19-P19   <- as written in Q19  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0002
    S  =AM19-R19   <- as written in S19  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.0169
    U  =AN19-T19   <- as written in U19  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.0115
    W  =AO19-V19   <- as written in W19  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0132
    Y  =AP19-X19   <- as written in Y19  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0132
    Z  EMPTY (no value, no formula)
[20] B="15B" | C="Weighted 3/15" | D="Qualified" | AB="15B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=15, E=164, F=163, G=274, AA=15, AE=164, AF=163, AG=279
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.8175, J=0.7773, L=0.7129, N=0.568, P=0.5507, R=0.7144, T=0.777, V=0.7495, X=0.1146, AH=0.7797, AI=0.7537, AJ=0.693, AK=0.5455, AL=0.5122, AM=0.6714, AN=0.7685, AO=0.7201, AP=0.1339  fmt 0.00%
    I  =AH20-H20   <- as written in I20  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0378
    K  =AI20-J20   <- as written in K20  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0236
    M  =AJ20-L20   <- as written in M20  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0199
    O  =AK20-N20   <- as written in O20  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0225
    Q  =AL20-P20   <- as written in Q20  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0385
    S  =AM20-R20   <- as written in S20  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.043
    U  =AN20-T20   <- as written in U20  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.0085
    W  =AO20-V20   <- as written in W20  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0294
    Y  =AP20-X20   <- as written in Y20  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0193
    Z  EMPTY (no value, no formula)
[21] B="16B" | C="Weighted 3/15" | D="Qualified" | AB="16B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=16, E=164, F=160, G=341, AA=16, AE=164, AF=160, AG=357
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.6033, J=0.5713, L=0.5142, N=0.3698, P=0.3596, R=0.4295, T=0.9167, V=0.5117, X=0.2754, AH=0.6015, AI=0.5638, AJ=0.5059, AK=0.3715, AL=0.355, AM=0.4244, AN=0.911, AO=0.4949, AP=0.2642  fmt 0.00%
    I  =AH21-H21   <- as written in I21  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0018
    K  =AI21-J21   <- as written in K21  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0075
    M  =AJ21-L21   <- as written in M21  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0083
    O  =AK21-N21   <- as written in O21  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0017
    Q  =AL21-P21   <- as written in Q21  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0046
    S  =AM21-R21   <- as written in S21  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.0051
    U  =AN21-T21   <- as written in U21  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.0057
    W  =AO21-V21   <- as written in W21  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0168
    Y  =AP21-X21   <- as written in Y21  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0112
    Z  EMPTY (no value, no formula)
[22] B="17B" | C="Weighted 3/15" | D="Qualified" | AB="17B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=17, E=164, F=162, G=355, AA=17, AE=164, AF=162, AG=357
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.6377, J=0.5973, L=0.507, N=0.4094, P=0.323, R=0.4459, T=0.7343, V=0.5794, X=0.1064, AH=0.6255, AI=0.5908, AJ=0.4997, AK=0.4056, AL=0.3138, AM=0.46, AN=0.7481, AO=0.5567, AP=0.1112  fmt 0.00%
    I  =AH22-H22   <- as written in I22  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0122
    K  =AI22-J22   <- as written in K22  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0065
    M  =AJ22-L22   <- as written in M22  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0073
    O  =AK22-N22   <- as written in O22  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0038
    Q  =AL22-P22   <- as written in Q22  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0092
    S  =AM22-R22   <- as written in S22  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0141
    U  =AN22-T22   <- as written in U22  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0138
    W  =AO22-V22   <- as written in W22  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0227
    Y  =AP22-X22   <- as written in Y22  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0048
    Z  EMPTY (no value, no formula)
[23] B="18B" | C="Weighted 3/15" | D="Qualified" | AB="18B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=18, E=247, F=236, G=424, AA=18, AE=247, AF=236, AG=443
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.8049, J=0.778, L=0.6758, N=0.5746, P=0.4554, R=0.6617, T=0.879, V=0.779, X=0.116, AH=0.7905, AI=0.7678, AJ=0.6615, AK=0.5595, AL=0.4687, AM=0.6487, AN=0.8763, AO=0.7582, AP=0.116  fmt 0.00%
    I  =AH23-H23   <- as written in I23  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0144
    K  =AI23-J23   <- as written in K23  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0102
    M  =AJ23-L23   <- as written in M23  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0143
    O  =AK23-N23   <- as written in O23  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0151
    Q  =AL23-P23   <- as written in Q23  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0133
    S  =AM23-R23   <- as written in S23  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.013
    U  =AN23-T23   <- as written in U23  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.0027
    W  =AO23-V23   <- as written in W23  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0208
    Y  =AP23-X23   <- as written in Y23  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0
    Z  EMPTY (no value, no formula)
[24] B="19B" | C="Weighted 3/15" | D="Qualified" | AB="19B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=19, E=164, F=173, G=348, AA=19, AE=164, AF=173, AG=327
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.5314, J=0.4876, L=0.4542, N=0.3762, P=0.2214, R=0.4434, T=0.8392, V=0.4705, X=0.1196, AH=0.5293, AI=0.482, AJ=0.4465, AK=0.3734, AL=0.2149, AM=0.4471, AN=0.8436, AO=0.4685, AP=0.1222  fmt 0.00%
    I  =AH24-H24   <- as written in I24  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0021
    K  =AI24-J24   <- as written in K24  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0056
    M  =AJ24-L24   <- as written in M24  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0077
    O  =AK24-N24   <- as written in O24  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0028
    Q  =AL24-P24   <- as written in Q24  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0065
    S  =AM24-R24   <- as written in S24  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0037
    U  =AN24-T24   <- as written in U24  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0044
    W  =AO24-V24   <- as written in W24  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.002
    Y  =AP24-X24   <- as written in Y24  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0026
    Z  EMPTY (no value, no formula)
[25] B="20B" | C="Weighted 3/15" | D="Qualified" | AB="20B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=20, E=164, F=165, G=331, AA=20, AE=164, AF=165, AG=337
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.2811, J=0.2598, L=0.2092, N=0.1445, P=0.1259, R=0.434, T=0.822, V=0.2681, X=0.0927, AH=0.2558, AI=0.2516, AJ=0.2059, AK=0.1431, AL=0.137, AM=0.4473, AN=0.8297, AO=0.2454, AP=0.0829  fmt 0.00%
    I  =AH25-H25   <- as written in I25  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0253
    K  =AI25-J25   <- as written in K25  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0082
    M  =AJ25-L25   <- as written in M25  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0033
    O  =AK25-N25   <- as written in O25  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.0014
    Q  =AL25-P25   <- as written in Q25  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0111
    S  =AM25-R25   <- as written in S25  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0133
    U  =AN25-T25   <- as written in U25  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0077
    W  =AO25-V25   <- as written in W25  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0227
    Y  =AP25-X25   <- as written in Y25  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0098
    Z  EMPTY (no value, no formula)
[26] B="21B" | C="Weighted 3/15" | D="Qualified" | AB="21B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=21, E=164, F=139, G=408, AA=21, AE=164, AF=139, AG=399
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.7134, J=0.6972, L=0.6057, N=0.5095, P=0.4661, R=0.6753, T=0.7131, V=0.757, X=0.0574, AH=0.7128, AI=0.6936, AJ=0.6066, AK=0.5112, AL=0.4637, AM=0.6709, AN=0.7116, AO=0.7501, AP=0.0551  fmt 0.00%
    I  =AH26-H26   <- as written in I26  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0006
    K  =AI26-J26   <- as written in K26  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0036
    M  =AJ26-L26   <- as written in M26  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0009
    O  =AK26-N26   <- as written in O26  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0017
    Q  =AL26-P26   <- as written in Q26  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0024
    S  =AM26-R26   <- as written in S26  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.0044
    U  =AN26-T26   <- as written in U26  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.0015
    W  =AO26-V26   <- as written in W26  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0069
    Y  =AP26-X26   <- as written in Y26  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0023
    Z  EMPTY (no value, no formula)
[27] B="22B" | C="Weighted 3/15" | D="Qualified" | AB="22B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=22, E=164, F=154, G=410, AA=22, AE=164, AF=154, AG=434
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.9126, J=0.89, L=0.8329, N=0.7349, P=0.6945, R=0.7885, T=0.8578, V=0.8497, X=0.0661, AH=0.926, AI=0.9027, AJ=0.8534, AK=0.7567, AL=0.7094, AM=0.7939, AN=0.8607, AO=0.8665, AP=0.0649  fmt 0.00%
    I  =AH27-H27   <- as written in I27  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.0134
    K  =AI27-J27   <- as written in K27  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.0127
    M  =AJ27-L27   <- as written in M27  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.0205
    O  =AK27-N27   <- as written in O27  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.0218
    Q  =AL27-P27   <- as written in Q27  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.0149
    S  =AM27-R27   <- as written in S27  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.0054
    U  =AN27-T27   <- as written in U27  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0029
    W  =AO27-V27   <- as written in W27  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.0168
    Y  =AP27-X27   <- as written in Y27  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.0012
    Z  EMPTY (no value, no formula)
[28] B="24A" | C="Weighted 3/15" | D="Qualified" | AB="24A" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=24, E=164, F=163, G=387, AA=24, AE=164, AF=163, AG=389
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.4005, J=0.3264, L=0.3108, N=0.2116, P=0.2145, R=0.4391, T=0.8254, V=0.3133, X=0.0518, AH=0.3864, AI=0.3101, AJ=0.2936, AK=0.1926, AL=0.2086, AM=0.3981, AN=0.8262, AO=0.3095, AP=0.0523  fmt 0.00%
    I  =AH28-H28   <- as written in I28  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.0141
    K  =AI28-J28   <- as written in K28  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.0163
    M  =AJ28-L28   <- as written in M28  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.0172
    O  =AK28-N28   <- as written in O28  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.019
    Q  =AL28-P28   <- as written in Q28  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.0059
    S  =AM28-R28   <- as written in S28  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.041
    U  =AN28-T28   <- as written in U28  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.0008
    W  =AO28-V28   <- as written in W28  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.0038
    Y  =AP28-X28   <- as written in Y28  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.0005
    Z  EMPTY (no value, no formula)
[29] B="25B" | C="Weighted 3/15" | D="Qualified" | AB="25B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=25, E=164, F=176, G=480, AA=25, AE=164, AF=176, AG=447
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.421807591, J=0.360765002, L=0.267004811, N=0.171712158, P=0.243984274, R=0.454545469, T=0.681705668, V=0.343432998, X=0.123396655, AH=0.4115, AI=0.3527, AJ=0.2677, AK=0.1772, AL=0.2455, AM=0.4593, AN=0.6924, AO=0.3327, AP=0.1304  fmt 0.00%
    I  =AH29-H29   <- as written in I29  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.010307591
    K  =AI29-J29   <- as written in K29  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.008065002
    M  =AJ29-L29   <- as written in M29  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.000695189
    O  =AK29-N29   <- as written in O29  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.005487842
    Q  =AL29-P29   <- as written in Q29  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.001515726
    S  =AM29-R29   <- as written in S29  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.004754531
    U  =AN29-T29   <- as written in U29  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.010694332
    W  =AO29-V29   <- as written in W29  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.010732998
    Y  =AP29-X29   <- as written in Y29  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.007003345
    Z  EMPTY (no value, no formula)
[30] B="26B" | C="Weighted 3/15" | D="Qualified" | AB="26B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=26, E=164, F=181, G=495, AA=26, AE=164, AF=181, AG=448
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.791889688, J=0.724786125, L=0.599547301, N=0.460497957, P=0.449460548, R=0.588896353, T=0.863154653, V=0.729078577, X=0.129932342, AH=0.793, AI=0.7271, AJ=0.6018, AK=0.4613, AL=0.4439, AM=0.5947, AN=0.8601, AO=0.7324, AP=0.1275  fmt 0.00%
    I  =AH30-H30   <- as written in I30  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.001110312
    K  =AI30-J30   <- as written in K30  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.002313875
    M  =AJ30-L30   <- as written in M30  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.002252699
    O  =AK30-N30   <- as written in O30  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.000802043
    Q  =AL30-P30   <- as written in Q30  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.005560548
    S  =AM30-R30   <- as written in S30  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.005803647
    U  =AN30-T30   <- as written in U30  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.003054653
    W  =AO30-V30   <- as written in W30  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=0.003321423
    Y  =AP30-X30   <- as written in Y30  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.002432342
    Z  EMPTY (no value, no formula)
[31] B="28B" | C="Weighted 3/15" | D="Qualified" | AB="28B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=28, E=200, F=208, G=568, AA=28, AE=200, AF=208, AG=501
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.784195231, J=0.755452926, L=0.685495753, N=0.598024595, P=0.589096953, R=0.668108402, T=0.738121102, V=0.787207198, X=0.082436253, AH=0.7614, AI=0.741, AJ=0.6687, AK=0.5677, AL=0.578, AM=0.6542, AN=0.7374, AO=0.7585, AP=0.0901  fmt 0.00%
    I  =AH31-H31   <- as written in I31  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=-0.022795231
    K  =AI31-J31   <- as written in K31  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=-0.014452926
    M  =AJ31-L31   <- as written in M31  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=-0.016795753
    O  =AK31-N31   <- as written in O31  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=-0.030324595
    Q  =AL31-P31   <- as written in Q31  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=-0.011096953
    S  =AM31-R31   <- as written in S31  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=-0.013908402
    U  =AN31-T31   <- as written in U31  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=-0.000721102
    W  =AO31-V31   <- as written in W31  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=-0.028707198
    Y  =AP31-X31   <- as written in Y31  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=0.007663747
    Z  EMPTY (no value, no formula)
[32] B="30B" | C="Weighted 3/15" | D="Qualified" | AB="30B" | AC="Weighted" | AD="Qualified"
    A,E:G,AA,AE:AG  entered values: A=30, E=164, F=169, G=505, AA=30, AE=164, AF=169, AG=491
    H,J,L,N,P,R,T,V,X,AH:AP  entered values: H=0.470277378, J=0.408655659, L=0.335271691, N=0.263773101, P=0.243083492, R=0.364754776, T=0.845997419, V=0.395931613, X=0.104356853, AH=0.4714, AI=0.4097, AJ=0.3369, AK=0.2642, AL=0.2457, AM=0.3658, AN=0.847, AO=0.396, AP=0.1029  fmt 0.00%
    I  =AH32-H32   <- as written in I32  (pattern 1 of 9 in this row)  fmt 0.00%
        values: I=0.001122622
    K  =AI32-J32   <- as written in K32  (pattern 2 of 9 in this row)  fmt 0.00%
        values: K=0.001044341
    M  =AJ32-L32   <- as written in M32  (pattern 3 of 9 in this row)  fmt 0.00%
        values: M=0.001628309
    O  =AK32-N32   <- as written in O32  (pattern 4 of 9 in this row)  fmt 0.00%
        values: O=0.000426899
    Q  =AL32-P32   <- as written in Q32  (pattern 5 of 9 in this row)  fmt 0.00%
        values: Q=0.002616508
    S  =AM32-R32   <- as written in S32  (pattern 6 of 9 in this row)  fmt 0.00%
        values: S=0.001045224
    U  =AN32-T32   <- as written in U32  (pattern 7 of 9 in this row)  fmt 0.00%
        values: U=0.001002581
    W  =AO32-V32   <- as written in W32  (pattern 8 of 9 in this row)  fmt 0.00%
        values: W=6.8387e-05
    Y  =AP32-X32   <- as written in Y32  (pattern 9 of 9 in this row)  fmt 0.00%
        values: Y=-0.001456853
    Z  EMPTY (no value, no formula)
```
