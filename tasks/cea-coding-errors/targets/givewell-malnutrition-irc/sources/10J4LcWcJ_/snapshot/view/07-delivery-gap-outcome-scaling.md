# Delivery Gap + Outcome Scaling 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This was created in a wonky way to preserve comments - original sheet here: https://docs.google.com/spreadsheets/d/1xsFICcCJj2mcRpDQAUnQssZ7Qy80ACRKZ3dc5c8MKXE/edit#gid=964681977"
[2] B="BURKINA FASO" | E="CHAD" | H="ETHIOPIA (Tigray only)" | K="KENYA (Turkana only)" | N="MALI" | Q="NIGERIA (Borno, Yobe, & Adawama)" | T="SOMALIA" | W="SOUTH SUDAN"
[3] A="TOTAL NEED" | B="Estimate" | C="CI: High Value" | D="CI: Low Value" | E="Estimate" | F="CI: High Value" | G="CI: Low Value" | H="Estimate" | I="CI: High Value" | J="CI: Low Value" | K="Estimate" | L="CI: High Value" | M="CI: Low Value" | N="Estimate" | O="CI: High Value" | P="CI: Low Value" | Q="Estimate" | R="CI: High Value" | S="CI: Low Value" | T="Estimate" | U="CI: High Value" | V="CI: Low Value" | W="Estimate" | X="CI: High Value" | Y="CI: Low Value"
[4] A="Total number of children under 5"
    B,E,H,K,N,T,W  entered values: B=3344616, E=2633013, H=690424, K=156598, N=3460191, T=2217124, W=1583166  fmt #,##0
    C:D,F:G,I:J,L:M,O:S,U:V  EMPTY (no value, no formula)
[5] A="Estimated prevalence of GAM"
    B  entered values: B=0.086  fmt 0.00%
    E,H,K,N,W  entered values: E=0.129, H=0.243, K=0.256, N=0.086, W=0.0635  fmt 0.0%
    L:M  entered values: L=28, M=23.4
    T  =average(0.143,0.149)   <- as written in T5  fmt 0.0%
        values: T=0.146
    C:D,F:G,I:J,O:S,U:V  EMPTY (no value, no formula)
[6] A="Estimated prevalenceof SAM"
    B,E,H,K,N,W  entered values: B=0.024, E=0.029, H=0.027, K=0.059, N=0.01, W=0.0102  fmt 0.0%
    L:M  entered values: L=7.1, M=4.9
    T  =average(0.03,0.029)   <- as written in T6  fmt 0%
        values: T=0.0295
    C:D,F:G,I:J,O:S,U:V  EMPTY (no value, no formula)
[7] A="Estimated prevalence of MAM"
    B,E,K,T,W  =B5-B6   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.062, E=0.1, K=0.197, T=0.1165, W=0.0533
    H  entered values: H=0.216  fmt 0%
    L  =L5-M6   <- as written in L7  (pattern 2 of 3 in this row)
        values: L=23.1
    M  =M5-L6   <- as written in M7  (pattern 3 of 3 in this row)
        values: M=16.3
    N  entered values: N=0.076  fmt 0.0%
    C:D,F:G,I:J,O:S,U:V  EMPTY (no value, no formula)
[8] A="Total number of children with GAM"
    B,E,H,K,N,T,W  =B4*B5   <- as written in B8  fmt #,##0
        values: B=287636.976, E=339658.677, H=167773.032, K=40089.088, N=297576.426, T=323700.104, W=100531.041
    Q  entered values: Q=921618  fmt #,##0
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[10] A="Total number of SAM children"
    B,E,H,K,N,T,W  =B4*B6   <- as written in B10  fmt #,##0
        values: B=80270.784, E=76357.377, H=18641.448, K=9239.282, N=34601.91, T=65405.158, W=16148.2932
    Q  entered values: Q=288299  fmt #,##0
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[11] A="Treated % (i.e. estimated coverage)"
    B,E,H,K,N,Q,T,W  entered values: B=0.52, E=0.3, H=0.35, K=0.35, N=0.5, Q=0.35, T=0.35, W=0.35  fmt 0%
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[12] A="Untreated %"
    B,E,H,K,N,Q,T,W  =1-B11   <- as written in B12  fmt 0%
        values: B=0.48, E=0.7, H=0.65, K=0.65, N=0.5, Q=0.65, T=0.65, W=0.65
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[13] A="Treated #"
    B  =B11*$B$10   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=41740.80768
    E,H,K,N,Q,T,W  =E11*E$10   <- as written in E13  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=22907.2131, H=6524.5068, K=3233.7487, N=17300.955, Q=100904.65, T=22891.8053, W=5651.90262
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[14] A="Untreated #"
    B  =B12*$B$10   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=38529.97632
    E,H,K,N,Q,T,W  =E12*E$10   <- as written in E14  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=53450.1639, H=12116.9412, K=6005.5333, N=17300.955, Q=187394.35, T=42513.3527, W=10496.39058
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[16] A="Total number of MAM children"
    B,E,H,K,N,T,W  =B7*B4   <- as written in B16  fmt #,##0
        values: B=207366.192, E=263301.3, H=149131.584, K=30849.806, N=262974.516, T=258294.946, W=84382.7478
    Q  entered values: Q=633319  fmt #,##0
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[17] A="Treated % (i.e. estimated coverage)"
    B,E,H,K,N,Q,T,W  entered values: B=0.15, E=0.15, H=0.15, K=0.15, N=0.15, Q=0.15, T=0.15, W=0.15  fmt 0%
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[18] A="Untreated %"
    B,E,H,K,N,Q,T,W  =1-B17   <- as written in B18  fmt 0%
        values: B=0.85, E=0.85, H=0.85, K=0.85, N=0.85, Q=0.85, T=0.85, W=0.85
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[19] A="Treated #"
    B  =B17*$B$16   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=31104.9288
    E,H,K,N,Q,T,W  =E17*E$16   <- as written in E19  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=39495.195, H=22369.7376, K=4627.4709, N=39446.1774, Q=94997.85, T=38744.2419, W=12657.41217
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[20] A="Untreated #"
    B  =B18*$B$16   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=176261.2632
    E,H,K,N,Q,T,W  =E18*E$16   <- as written in E20  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=223806.105, H=126761.8464, K=26222.3351, N=223528.3386, Q=538321.15, T=219550.7041, W=71725.33563
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[22] A="Assumed coverage for GAM"
    B,E,H,K,N,Q,T,W  entered values: B=0.2, E=0.2, H=0.2, K=0.2, N=0.2, Q=0.2, T=0.2, W=0.2  fmt 0%
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[23] A="Total treated for SAM"
    B,E,H,K,N,Q,T,W  =B10*B22   <- as written in B23  fmt #,##0
        values: B=16054.1568, E=15271.4754, H=3728.2896, K=1847.8564, N=6920.382, Q=57659.8, T=13081.0316, W=3229.65864
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[24] A="Total untreated for SAM"
    B,E,H,K,N,Q,T,W  =B10-B23   <- as written in B24  fmt #,##0
        values: B=64216.6272, E=61085.9016, H=14913.1584, K=7391.4256, N=27681.528, Q=230639.2, T=52324.1264, W=12918.63456
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[25] A="Total treated for MAM"
    B,E,H,K,N,Q,T,W  =0.2*B16   <- as written in B25  fmt #,##0
        values: B=41473.2384, E=52660.26, H=29826.3168, K=6169.9612, N=52594.9032, Q=126663.8, T=51658.9892, W=16876.54956
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[26] A="Total untreated for MAM"
    B,E,H,K,N,Q,T,W  =B16-B25   <- as written in B26  fmt #,##0
        values: B=165892.9536, E=210641.04, H=119305.2672, K=24679.8448, N=210379.6128, Q=506655.2, T=206635.9568, W=67506.19824
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[28] A="Total Treated"
    B,E,H,K,N,Q,T,W  =B23+B25   <- as written in B28  fmt #,##0
        values: B=57527.3952, E=67931.7354, H=33554.6064, K=8017.8176, N=59515.2852, Q=184323.6, T=64740.0208, W=20106.2082
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[29] A="Total Treated BY IRC DIRECTLY"
    B,E,H,K,N,Q,T,W  entered values: B=0, E=72818, H=119506, K=28697, N=14179, Q=32030, T=13881, W=79372  fmt #,##0
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[30] A="Of total treated, % by IRC"
    B,E,H,K,N,Q,T,W  =B29/B28   <- as written in B30  fmt 0%
        values: B=0, E=1.071929041, H=3.561537828, K=3.579153509, N=0.2382413182, Q=0.1737704776, T=0.2144114232, W=3.947636432
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[31] A="Total Untreated"
    B,E,H,K,N,Q,T,W  =B24+B26   <- as written in B31  fmt #,##0
        values: B=230109.5808, E=271726.9416, H=134218.4256, K=32071.2704, N=238061.1408, Q=737294.4, T=258960.0832, W=80424.8328
    C:D,F:G,I:J,L:M,O:P,R:S,U:V  EMPTY (no value, no formula)
[33] A="UNTREATED (DELIVERY GAP)" | B="Estimate" | C="CI: High Value" | D="CI: Low Value" | E="Estimate" | F="CI: High Value" | G="CI: Low Value" | H="Estimate" | I="CI: High Value" | J="CI: Low Value" | K="Estimate" | L="CI: High Value" | M="CI: Low Value" | N="Estimate" | O="CI: High Value" | P="CI: Low Value" | Q="Estimate" | R="CI: High Value" | S="CI: Low Value" | T="Estimate" | U="CI: High Value" | V="CI: Low Value" | W="Estimate" | X="CI: High Value" | Y="CI: Low Value"
[34] A="Current total delivery gap by country"
    B:Y  =B31   <- as written in B34  fmt #,##0
        values: B=230109.5808, C=, D=, E=271726.9416, F=, G=, H=134218.4256, I=, J=, K=32071.2704, L=, M=, N=238061.1408, O=, P=, Q=737294.4, R=, S=, T=258960.0832, U=, V=, W=80424.8328, X=, Y=
[35] A="SAM delivery gap"
    B,E,H,K,N,Q,T,W  =B24   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=64216.6272, E=61085.9016, H=14913.1584, K=7391.4256, N=27681.528, Q=230639.2, T=52324.1264, W=12918.63456
    C:D,F:G,I:J,L:M,O:P,R:S,U:V,X:Y  =C14   <- as written in C35  (pattern 2 of 2 in this row)
        values: C=, D=, F=, G=, I=, J=, L=, M=, O=, P=, R=, S=, U=, V=, X=, Y=
[36] A="MAM delivery gap"
    B,E,H,K,N,Q,T,W  =B26   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=165892.9536, E=210641.04, H=119305.2672, K=24679.8448, N=210379.6128, Q=506655.2, T=206635.9568, W=67506.19824
    C:D,F:G,I:J,L:M,O:P,R:S,U:V,X:Y  =C20   <- as written in C36  (pattern 2 of 2 in this row)
        values: C=, D=, F=, G=, I=, J=, L=, M=, O=, P=, R=, S=, U=, V=, X=, Y=
[38] A="Total delivery gap across all selected countries"
    B  =sum(B34:W34)   <- as written in B38  fmt #,##0
        values: B=1982866.675
[39] A="Total SAM gap"
    B  =sum(B35:W35)   <- as written in B39  fmt #,##0
        values: B=471170.6018
[40] A="Total MAM gap"
    B  =sum(B36:W36)   <- as written in B40  fmt #,##0
        values: B=1511696.073
[41] A="Total currently treated by IRC"
    B  =sum(B29:W29)   <- as written in B41  fmt #,##0
        values: B=360483
[46] A="White cells are calculated based on assumptions"
[47] A="Green cells should be entered by user"
[48] A="Yellow cells are estimated data, not based on an external source"
[49] A="Red cells are placeholder data that must be replaced"
[50] A="*All numbers on an annual basis"
```
