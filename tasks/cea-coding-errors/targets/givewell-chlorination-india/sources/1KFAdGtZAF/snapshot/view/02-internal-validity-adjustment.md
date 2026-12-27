# Internal validity adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="unit" | G="type" | H="Overall" | I="Andhra Pradesh" | J="Madhya Pradesh" | K="Rajasthan" | L="Odisha" | M="Jharkhand" | N="Assam" | O="Telangana" | P="Gujarat" | Q="Tamil Nadu" | R="Kerala" | S="Uttarakhand" | T="Maharashtra" | U="Himachal Pradesh" | V="Arunachal Pradesh" | W="Bihar" | X="Chhattisgarh" | Y="Goa" | Z="Haryana" | AA="Karnataka" | AB="Manipur" | AC="Meghalaya" | AD="Mizoram" | AE="Nagaland" | AF="Punjab" | AG="Sikkim" | AH="Tripura" | AI="Uttar Pradesh" | AJ="West Bengal"
[2] E="Internal validity adjustment for the effect of chlorination on under-five mortality" | F="%" | G="feed" | I:AJ="-"
    H  =H25   <- as written in H2  fmt 0%
        values: H=-0.2490627007
[3] E="Internal validity adjustment for the effect of chlorination on over-five mortality" | F="%" | G="feed"
    H:AJ  =H26   <- as written in H3
        values: H=-, I=-0.5052820212, J=-0.5052820212, K=-0.5052820212, L=-0.5052820212, M=-0.5052820212, N=-0.5052820212, O=-0.5052820212, P=-0.5052820212, Q=-0.5052820212, R=-0.5052820212, S=-0.5052820212, T=-0.5052820212, U=-0.5052820212, V=-0.5052820212, W=-0.5052820212, X=-0.5052820212, Y=-0.5052820212, Z=-0.5052820212, AA=-0.5052820212, AB=-0.5052820212, AC=-0.5052820212, AD=-0.5052820212, AE=-0.5052820212, AF=-0.5052820212, AG=-0.5052820212, AH=-0.5052820212, AI=-0.5052820212, AJ=-0.5052820212
[4] E="Internal validity adjustment for the effect of chlorination on morbidity" [note] | F="%" | G="input" | I:AJ="-"
    H  entered values: H=-0.1  fmt 0%
[5] A="Internal validity adjustment for mortality effect size"
[7] C="Adjustment for bundling of interventions in Kremer et al. 2022 meta-analysis"
[8] E="Reduction in all-cause mortality for children under age 5 receiving water chlorination in Kremer et al. 2022 meta-analysis" | F="%" | G="calc" | I:AJ="-"
    H  =1-'Mortality effect size'!B11   <- as written in H8  fmt 0%
        values: H=0.1152947011
[9] E="Reduction in all-cause mortality for children under age 5 receiving water chlorination in Kremer et al. 2022 meta-analysis, adjusted for bundling of chlorination with other interventions" [note] | F="%" | G="calc" | I:AJ="-"
    H  =1-0.9134209085   <- as written in H9  fmt 0%
        values: H=0.0865790915
[10] E="Adjustment to mortality reduction from Kremer et al. 2022 for bundling of chlorination with other interventions" | F="%" | G="calc"
    H  =H9/H8-1   <- as written in H10  fmt 0%
        values: H=-0.2490627007
[12] C="Adjustment for smaller Mills-Reincke effect among individuals over five" [note]
[13] E="Percent of all-cause mortality caused by enteric infections in under-5s" [note] | F="#" | G="input" | H="-"
    I:AJ  =filter('GBD estimates'!$J$4:$J$561,'GBD estimates'!$B$4:$B$561="Enteric infections",'GBD estimates'!$E$4:$E$561=I1,'GBD estimates'!$G$4:$G$561="Number")/filter('GBD estimates'!$J$4:$J$561,'GBD estimates'!$B$4:$B$561="All causes",'GBD estimates'!$E$4:$E$561=I1,'GBD estimates'!$G$4:$G$561="Number")   <- Google-only formula recovered from the export wrapper, as in I13; the stored result is all the export keeps  fmt 0.00%
        values: I=0.0571046407, J=0.06363314064, K=0.05790671353, L=0.0572574924, M=0.07760427809, N=0.09297294443, O=0.0736255305, P=0.05227264361, Q=0.04364253938, R=0.010950904, S=0.06251682088, T=0.04191353662, U=0.04297768505, V=0.08189641791, W=0.1229455925, X=0.04559390429, Y=0.03510248326, Z=0.06406569469, AA=0.03576360547, AB=0.07927973443, AC=0.06127077807, AD=0.05023664373, AE=0.05289837862, AF=0.08372971109, AG=0.07826960578, AH=0.04391735531, AI=0.09386384443, AJ=0.0395689621
[14] E="External validity adjustment for the effect of chlorination on morbidity" [note] | F="%" | G="feed" | H="-"
    I,P  =+20.3806829096%   <- as written in I14  (pattern 1 of 13 in this row)  fmt 0.0%
        values: I=0.2038068291, P=0.2038068291
    J  =+55.9627272756%   <- as written in J14  (pattern 2 of 13 in this row)  fmt 0.0%
        values: J=0.5596272728
    K  =+23.9720911094%   <- as written in K14  (pattern 3 of 13 in this row)  fmt 0.0%
        values: K=0.2397209111
    L  =+32.1862748417%   <- as written in L14  (pattern 4 of 13 in this row)  fmt 0.00%
        values: L=0.3218627484
    M  =+26.8656701012%   <- as written in M14  (pattern 5 of 13 in this row)  fmt 0.00%
        values: M=0.268656701
    N,Q:R,U:V,X:Y,AB:AH  entered values: N=-0.1071110088, Q=-0.2790380511, R=-0.8869171427, U=-0.03162993067, V=-0.6528105341, X=-0.07020431504, Y=-0.8483427583, AB=-0.3265859543, AC=-0.3199351984, AD=-0.5517190441, AE=-0.8736106292, AF=-0.1087786994, AG=-0.8257301882, AH=-0.441311494  fmt 0.00%
    O  =+26.8984237167%   <- as written in O14  (pattern 6 of 13 in this row)  fmt 0.00%
        values: O=0.2689842372
    S  =+10.0055036657%   <- as written in S14  (pattern 7 of 13 in this row)  fmt 0.00%
        values: S=0.1000550367
    T  =+20.3811830737%   <- as written in T14  (pattern 8 of 13 in this row)  fmt 0.00%
        values: T=0.2038118307
    W  =+31.5539528646%   <- as written in W14  (pattern 9 of 13 in this row)  fmt 0.00%
        values: W=0.3155395286
    Z  =+11.2824488034%   <- as written in Z14  (pattern 10 of 13 in this row)  fmt 0.00%
        values: Z=0.112824488
    AA  =+0.0293697773%   <- as written in AA14  (pattern 11 of 13 in this row)  fmt 0.00%
        values: AA=0.000293697773
    AI  =+29.4257109684%   <- as written in AI14  (pattern 12 of 13 in this row)  fmt 0.00%
        values: AI=0.2942571097
    AJ  =+30.090786561%   <- as written in AJ14  (pattern 13 of 13 in this row)  fmt 0.00%
        values: AJ=0.3009078656
[15] E="Reduction in diarrhea morbidity caused by chlorination" | F="#" | G="input" | H="-"
    I:AJ  =(1-'Morbidity effect size'!$C$6)*(1+I14)*(1+$H$4)   <- as written in I15  fmt 0.0%
        values: I=0.2847526545, J=0.3689196599, K=0.2932478964, L=0.3126780123, M=0.3000924688, N=0.2112070677, O=0.3001699453, P=0.2847526545, Q=0.1705388471, R=0.0267490124, S=0.2602108446, T=0.2847538376, U=0.2290616244, V=0.08212540387, W=0.3111822959, X=0.2199371054, Y=0.03587353145, Z=0.2632313751, AA=0.2366129506, AB=0.1592917007, AC=0.1608648936, AD=0.1060379366, AE=0.02989658138, AF=0.2108125863, AG=0.04122238744, AH=0.1321541225, AI=0.3061480785, AJ=0.3077212714
[16] E="Reduction in all-cause mortality implied by enteric infection mortality data" | F="#" | G="input" | H="-"
    I:AJ  =I13*I15   <- as written in I16  fmt 0.0%
        values: I=0.01626069802, J=0.0234755166, K=0.01698102193, L=0.01790315891, M=0.0232884594, N=0.01963654297, O=0.02210017146, P=0.01488477403, Q=0.00744274835, R=0.0002929258668, S=0.01626755477, T=0.0119350404, U=0.009844538351, V=0.006725776397, W=0.03825849176, X=0.01002779133, Y=0.001259250037, Z=0.01686410091, AA=0.008462132213, AB=0.01262860373, AC=0.009856317196, AD=0.005326990041, AE=0.001581480681, AF=0.01765127695, AG=0.003226460015, AH=0.005803859552, AI=0.02873623561, AJ=0.01217621133
[17] E="Reduction in all-cause mortality among children under 5 implied by our CEA" [note] | F="%" | G="feed" | H="-"
    I:AJ  entered values: I=0.05119846272, J=0.07391505332, K=0.05346647584, L=0.05636991799, M=0.07332608469, N=0.06182765411, O=0.06958463917, P=0.04686622597, Q=0.02343425069, R=0.0009223069051, S=0.05122005187, T=0.03757868943, U=0.03099653096, V=0.02117679152, W=0.1204607552, X=0.03157352163, Y=0.003964876906, Z=0.05309833811, AA=0.02664388454, AB=0.03976244415, AC=0.03103361785, AD=0.01677257032, AE=0.004979452886, AF=0.05557684199, AG=0.01015883774, AH=0.01827404251, AI=0.09047896255, AJ=0.03833804063  fmt 0.00%
[18] E="Percent of all-cause mortality reduction not directly attributable to enteric mortality reduction" | F="%" | G="calc" | H="-"
    I:AJ  =1-I16/I17   <- as written in I18  fmt 0.0%
        values: I=0.6823987057, J=0.6823987057, K=0.6823987057, L=0.6823987057, M=0.6823987057, N=0.6823987057, O=0.6823987057, P=0.6823987057, Q=0.6823987057, R=0.6823987057, S=0.6823987057, T=0.6823987057, U=0.6823987057, V=0.6823987057, W=0.6823987057, X=0.6823987057, Y=0.6823987057, Z=0.6823987057, AA=0.6823987057, AB=0.6823987057, AC=0.6823987057, AD=0.6823987057, AE=0.6823987057, AF=0.6823987057, AG=0.6823987057, AH=0.6823987057, AI=0.6823987057, AJ=0.6823987057
[19] E="All-cause mortality reduction is X fold greater than expected" | F="%" | G="calc" | H="-"
    I:AJ  =I17/I16   <- as written in I19  fmt #,##0.0
        values: I=3.148601778, J=3.148601778, K=3.148601778, L=3.148601778, M=3.148601778, N=3.148601778, O=3.148601778, P=3.148601778, Q=3.148601778, R=3.148601778, S=3.148601778, T=3.148601778, U=3.148601778, V=3.148601778, W=3.148601778, X=3.148601778, Y=3.148601778, Z=3.148601778, AA=3.148601778, AB=3.148601778, AC=3.148601778, AD=3.148601778, AE=3.148601778, AF=3.148601778, AG=3.148601778, AH=3.148601778, AI=3.148601778, AJ=3.148601778
[20] E="Estimated non-enteric deaths averted per enteric death averted, for illustration only" | F="%" | G="calc" | H="-"
    I:AJ  =I19-1   <- as written in I20  fmt #,##0.0
        values: I=2.148601778, J=2.148601778, K=2.148601778, L=2.148601778, M=2.148601778, N=2.148601778, O=2.148601778, P=2.148601778, Q=2.148601778, R=2.148601778, S=2.148601778, T=2.148601778, U=2.148601778, V=2.148601778, W=2.148601778, X=2.148601778, Y=2.148601778, Z=2.148601778, AA=2.148601778, AB=2.148601778, AC=2.148601778, AD=2.148601778, AE=2.148601778, AF=2.148601778, AG=2.148601778, AH=2.148601778, AI=2.148601778, AJ=2.148601778
[21] E="Impact of Mills-Reincke effect in over-5s relative to under-5s" [note] | F="%" | G="calc" | I:AJ="-"
    H  entered values: H=0.5  fmt #,##0.0
[22] E="Adjustment for smaller Mills-Reincke effect in over-5s" | F="%" | G="calc"
    I:AJ  =(1-I18*$H$21)-1   <- as written in I22  fmt 0%
        values: I=-0.3411993529, J=-0.3411993529, K=-0.3411993529, L=-0.3411993529, M=-0.3411993529, N=-0.3411993529, O=-0.3411993529, P=-0.3411993529, Q=-0.3411993529, R=-0.3411993529, S=-0.3411993529, T=-0.3411993529, U=-0.3411993529, V=-0.3411993529, W=-0.3411993529, X=-0.3411993529, Y=-0.3411993529, Z=-0.3411993529, AA=-0.3411993529, AB=-0.3411993529, AC=-0.3411993529, AD=-0.3411993529, AE=-0.3411993529, AF=-0.3411993529, AG=-0.3411993529, AH=-0.3411993529, AI=-0.3411993529, AJ=-0.3411993529
[24] C="Internal validity adjustment for mortality effect size"
[25] E="Internal validity adjustment for the effect of chlorination on under-five mortality" | F="%" | G="calc" | I:AJ="-"
    H  =H10   <- as written in H25  fmt 0%
        values: H=-0.2490627007
[26] E="Internal validity adjustment for the effect of chlorination on over-five mortality" | F="%" | G="calc" | H="-"
    I:AJ  =((1+$H$10)*(1+I22))-1   <- as written in I26  fmt 0%
        values: I=-0.5052820212, J=-0.5052820212, K=-0.5052820212, L=-0.5052820212, M=-0.5052820212, N=-0.5052820212, O=-0.5052820212, P=-0.5052820212, Q=-0.5052820212, R=-0.5052820212, S=-0.5052820212, T=-0.5052820212, U=-0.5052820212, V=-0.5052820212, W=-0.5052820212, X=-0.5052820212, Y=-0.5052820212, Z=-0.5052820212, AA=-0.5052820212, AB=-0.5052820212, AC=-0.5052820212, AD=-0.5052820212, AE=-0.5052820212, AF=-0.5052820212, AG=-0.5052820212, AH=-0.5052820212, AI=-0.5052820212, AJ=-0.5052820212
```
