# GW adjustments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="ITNs" | B="average" | C="individual countries >>"
[2] A="Adjustment for additional program benefits and downsides"
    B  =average(C2:J2)   <- as written in B2  fmt 0%
        values: B=0.43625
    C:J  entered values: C=0.53, D=0.48, E=0.38, F=0.48, G=0.48, H=0.38, I=0.38, J=0.38  fmt 0%
[3] A="Adjustment for grantee-level factors"
    B  =average(C3:J3)   <- as written in B3  fmt 0%
        values: B=-0.04
    C:J  entered values: C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04  fmt 0%
[4] A="Adjustment for leverage"
    B  =average(C4:J4)   <- as written in B4  fmt 0%
        values: B=-0.0025
    C:J  entered values: C=-0.01, D=0, E=0, F=0, G=0, H=-0.01, I=0, J=0  fmt 0%
[5] A="Adjustment for funging"
    B  =average(C5:J5)   <- as written in B5  fmt 0%
        values: B=-0.2125
    C:J  entered values: C=-0.03, D=-0.15, E=-0.3, F=-0.28, G=-0.14, H=-0.06, I=-0.42, J=-0.32  fmt 0%
[7] A="SMC"
[8] A="Adjustment for additional program benefits and downsides"
    B  =AVERAGE(C8:T8)   <- as written in B8  fmt 0%
        values: B=0.3033333333
    C:T  entered values: C=0.19, D=0.24, E=0.28, F=0.28, G=0.28, H=0.28, I=0.28, J=0.34, K=0.34, L=0.34, M=0.34, N=0.34, O=0.34, P=0.34, Q=0.34, R=0.34, S=0.29, T=0.28  fmt 0%
[9] A="Adjustment for grantee-level factors" | C:T="-"
    B  entered values: B=-0.08  fmt 0%
[10] A="Adjustment for leverage"
    B  =AVERAGE(C10:T10)   <- as written in B10  fmt 0%
        values: B=-0.008333333333
    C:T  entered values: C=0, D=-0.01, E=-0.02, F=-0.01, G=-0.02, H=-0.01, I=-0.01, J=-0.01, K=-0.01, L=-0.01, M=0, N=-0.01, O=-0.01, P=0, Q=-0.01, R=0, S=0, T=-0.01  fmt 0%
[11] A="Adjustment for funging"
    B  =AVERAGE(C11:T11)   <- as written in B11  fmt 0%
        values: B=-0.1705555556
    C:T  entered values: C=-0.43, D=-0.26, E=-0.07, F=-0.08, G=-0.08, H=-0.1, I=-0.13, J=-0.16, K=-0.08, L=-0.07, M=-0.17, N=-0.08, O=-0.17, P=-0.17, Q=-0.15, R=-0.17, S=-0.51, T=-0.19  fmt 0%
[13] A="VAS"
[14] A="Adjustment for additional program benefits and downsides"
    B  =average(C14:AD14)   <- as written in B14  fmt 0%
        values: B=0.67
    C:AD  entered values: C=0.67, D=0.67, E=0.67, F=0.67, G=0.67, H=0.67, I=0.67, J=0.67, K=0.67, L=0.67, M=0.67, N=0.67, O=0.67, P=0.67, Q=0.67, R=0.67, S=0.67, T=0.67, U=0.67, V=0.67, W=0.67, X=0.67, Y=0.67, Z=0.67, AA=0.67, AB=0.67, AC=0.67, AD=0.67  fmt 0%
[15] A="Adjustment for grantee-level factors"
    B  =average(C15:AD15)   <- as written in B15  fmt 0%
        values: B=-0.2228571429
    C:AD  entered values: C=-0.22, D=-0.22, E=-0.22, F=-0.22, G=-0.22, H=-0.22, I=-0.22, J=-0.22, K=-0.22, L=-0.22, M=-0.22, N=-0.22, O=-0.22, P=-0.22, Q=-0.22, R=-0.22, S=-0.22, T=-0.22, U=-0.22, V=-0.22, W=-0.22, X=-0.22, Y=-0.22, Z=-0.22, AA=-0.24, AB=-0.24, AC=-0.24, AD=-0.24  fmt 0%
[16] A="Adjustment for leverage"
    B  =average(C16:AD16)   <- as written in B16  fmt 0%
        values: B=-0.06392857143
    C:AD  entered values: C=-0.02, D=-0.02, E=-0.04, F=-0.03, G=-0.03, H=-0.08, I=-0.03, J=-0.01, K=-0.01, L=-0.02, M=-0.11, N=-0.2, O=-0.05, P=-0.09, Q=-0.04, R=-0.13, S=-0.08, T=-0.15, U=-0.11, V=-0.04, W=-0.1, X=-0.2, Y=-0.06, Z=-0.02, AA=-0.05, AB=-0.01, AC=-0.02, AD=-0.04  fmt 0%
[17] A="Adjustment for funging"
    B  =average(C17:AD17)   <- as written in B17  fmt 0%
        values: B=-0.2467857143
    C:AD  entered values: C=-0.27, D=-0.33, E=-0.35, F=-0.18, G=-0.37, H=-0.27, I=-0.21, J=-0.34, K=-0.29, L=-0.24, M=-0.19, N=-0.13, O=-0.22, P=-0.19, Q=-0.23, R=-0.18, S=-0.2, T=-0.16, U=-0.18, V=-0.23, W=-0.19, X=-0.13, Y=-0.21, Z=-0.24, AA=-0.24, AB=-0.46, AC=-0.35, AD=-0.33  fmt 0%
[19] A="New Incentives"
[20] A="Adjustment for additional program benefits and downsides"
    B  entered values: B=0.33  fmt 0%
[21] A="Adjustment for grantee-level factors"
    B  entered values: B=-0.07  fmt 0%
[22] A="Adjustment for leverage"
    B  =average(C22:AM22)   <- as written in B22  fmt 0%
        values: B=-0.09918918919
    C:AM  entered values: C=-0.04, D=-0.06, E=-0.04, F=-0.08, G=-0.07, H=-0.06, I=-0.05, J=-0.04, K=-0.03, L=-0.1, M=-0.06, N=-0.14, O=-0.14, P=-0.12, Q=-0.1, R=-0.12, S=-0.09, T=-0.13, U=-0.02, V=-0.1, W=-0.08, X=-0.06, Y=-0.1, Z=-0.1, AA=-0.13, AB=-0.2, AC=-0.13, AD=-0.12, AE=-0.09, AF=-0.18, AG=-0.15, AH=-0.16, AI=-0.21, AJ=-0.13, AK=-0.11, AL=-0.06, AM=-0.07  fmt 0%
[23] A="Adjustment for funging"
    B  =average(C23:AM23)   <- as written in B23  fmt 0%
        values: B=-0.04702702703
    C:AM  entered values: C=-0.09, D=-0.09, E=-0.09, F=-0.08, G=-0.09, H=-0.09, I=-0.1, J=-0.1, K=-0.1, L=-0.03, M=-0.07, N=-0.03, O=-0.04, P=-0.06, Q=-0.07, R=-0.08, S=-0.01, T=-0.05, U=0.08, V=-0.02, W=0.02, X=0.06, Y=-0.01, Z=0.02, AA=-0.05, AB=-0.06, AC=0.03, AD=-0.07, AE=-0.09, AF=-0.07, AG=-0.06, AH=0.02, AI=-0.04, AJ=-0.05, AK=-0.02, AL=-0.08, AM=-0.08  fmt 0%
[25] A="Overall"
[26] A="Adjustment for additional program benefits and downsides"
    B  =B2*B$33+B8*B$34+B14*B$35+B20*B$36   <- as written in B26  fmt 0%
        values: B=0.3918541667
[27] A="Adjustment for grantee-level factors"
    B  =B3*B$33+B9*B$34+B15*B$35+B21*B$36   <- as written in B27  fmt 0%
        values: B=-0.07828571429
[28] A="Adjustment for leverage"
    B  =B4*B$33+B10*B$34+B16*B$35+B22*B$36   <- as written in B28  fmt 0%
        values: B=-0.03002236165
[29] A="Adjustment for funging"
    B  =B5*B$33+B11*B$34+B17*B$35+B23*B$36   <- as written in B29  fmt 0%
        values: B=-0.1681534213
[30] A="Overall adjustment"
    B  =(1+B26)*(1+B27)*(1+SUM(B28:B29))-1   <- as written in B30  fmt 0%
        values: B=0.02865376849
[32] A="Weights (subjective, based roughly on how much money we granted for different areas)"
[33] A="ITNs"
    B  entered values: B=0.35
[34] A="SMC"
    B  entered values: B=0.35
[35] A="VAS"
    B  =0.1   <- as written in B35
        values: B=0.1
[36] A="New Incentives"
    B  entered values: B=0.2
```
