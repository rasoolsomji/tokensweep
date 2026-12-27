# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="de" | F="unit" | G="type" | H="Overall" | I="Andhra Pradesh" | J="Madhya Pradesh" | K="Rajasthan" | L="Odisha" | M="Jharkhand" | N="Assam" | O="Telangana" | P="Gujarat" | Q="Tamil Nadu" | R="Kerala" | S="Uttarakhand" | T="Maharashtra" | U="Himachal Pradesh" | V="Arunachal Pradesh" | W="Bihar" | X="Chhattisgarh" | Y="Goa" | Z="Haryana" | AA="Karnataka" | AB="Manipur" | AC="Meghalaya" | AD="Mizoram" | AE="Nagaland" | AF="Punjab" | AG="Sikkim" | AH="Tripura" | AI="Uttar Pradesh" | AJ="West Bengal" | AL="Source" | AM="GW analysis and discussion"
[2] A="Costs"
[4] C="Evidence Action costs"
[5] E="Year 1 budget for a five-year program in Andhra Pradesh and Madhya Pradesh" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget"
    H  entered values: H=12066356  fmt "$"#,##0
[6] E="Year 2 budget for a five-year program in Andhra Pradesh and Madhya Pradesh" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget"
    H  entered values: H=11904190  fmt "$"#,##0
[7] E="Year 3 budget for a five-year program in Andhra Pradesh and Madhya Pradesh" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget"
    H  entered values: H=9258834  fmt "$"#,##0
[8] E="Year 4 budget for a five-year program in Andhra Pradesh and Madhya Pradesh" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget"
    H  entered values: H=10896261  fmt "$"#,##0
[9] E="Year 5 budget for a five-year program in Andhra Pradesh and Madhya Pradesh" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget"
    H  entered values: H=11747412  fmt "$"#,##0
[10] E="Actual grant size supported by GiveWell" [note] | F="$" | G="input" | AL="Evidence Action, Implementation budget"
    H  entered values: H=38803510  fmt "$"#,##0
[11] E="Proportion of five-year program supported by GiveWell funding" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget"
    H  =38803510/sum(H5:H9)   <- as written in H11  fmt 0%
        values: H=0.6944941777
[12] E="Proportion of five-year program supported by Evidence Action unrestricted funding" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget"
    H  =1-H11   <- as written in H12  fmt 0%
        values: H=0.3055058223
[13] E="Year 1 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget at scale"
    H  entered values: H=16860252  fmt "$"#,##0
[14] E="Year 2 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget at scale"
    H  entered values: H=19450249  fmt "$"#,##0
[15] E="Year 3 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget at scale"
    H  entered values: H=12587683  fmt "$"#,##0
[16] E="Year 4 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget at scale"
    H  entered values: H=15059984  fmt "$"#,##0
[17] E="Year 5 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget at scale"
    H  entered values: H=20078166  fmt "$"#,##0
[18] E="Year 6 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget at scale"
    H  entered values: H=26278586  fmt "$"#,##0
[19] E="Year 7 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | I:AJ="-" | AL="Evidence Action, Implementation budget at scale"
    H  entered values: H=28508852  fmt "$"#,##0
[20] E="Year 8 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" [note] | F="$" | G="input" | I:AJ="-" | AL="Call with Evidence Action, May 22, 2023"
    H  entered values: H=8073393  fmt "$"#,##0
[21] E="Year 9 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" [note] | F="$" | G="input" | I:AJ="-" | AL="Call with Evidence Action, May 22, 2023"
    H  entered values: H=8073393  fmt "$"#,##0
[22] E="Year 10 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" [note] | F="$" | G="input" | I:AJ="-" | AL="Call with Evidence Action, May 22, 2023"
    H  entered values: H=8073393  fmt "$"#,##0
[23] E="Year 11 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" [note] | F="$" | G="input" | I:AJ="-" | AL="Call with Evidence Action, May 22, 2023"
    H  entered values: H=7441562  fmt "$"#,##0
[24] E="Year 12 budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" [note] | F="$" | G="input" | I:AJ="-" | AL="Call with Evidence Action, May 22, 2023"
    H  entered values: H=7441562  fmt "$"#,##0
[25] E="Fixed national/global costs, as a percentage of total budget" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Fixed & Variable Cost Breakdown"
    H  entered values: H=0.32  fmt 0%
[26] E="Fixed state-level costs, as a percentage of total budget" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Fixed & Variable Cost Breakdown"
    H  entered values: H=0.09  fmt 0%
[27] E="Variable national costs, as a percentage of total budget" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Fixed & Variable Cost Breakdown"
    H  entered values: H=0.21  fmt 0%
[28] E="Variable state-level costs, as a percentage of total budget" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Fixed & Variable Cost Breakdown"
    H  entered values: H=0.21  fmt 0%
[29] E="Global indirect expenses, as a percentage of total budget" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Fixed & Variable Cost Breakdown"
    H  entered values: H=0.17  fmt 0%
[30] E="Adjustment for efficiency gains in future program implementation" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, RFMF estimates (unpublished)"
    H  entered values: H=-0.25  fmt 0%
[32] A="Program reach"
[34] D="Households reached with piped water via JJM"
[35] E="Total number of households" [note] | F="#" | G="input" | H="-" | AL="JJM"
    I:AJ  entered values: I=9554758, J=11978200, K=10799458, L=8866298, M=6120293, N=6801534, O=5398219, P=9118449, Q=12552782, R=7078787, S=1494278, T=14673332, U=1708721, V=230275, W=16630102, X=5009644, Y=263013, Z=3041314, AA=10116656, AB=451566, AC=651566, AD=133060, AE=369295, AF=3425723, AG=131880, AH=742498, AI=26622323, AJ=18420636  fmt #,##0
[36] E="Total number of villages" | F="#" | G="input" | H="-" | AL="JJM"
    I:AJ  entered values: I=18357, J=51416, K=43249, L=47274, M=29595, N=25243, O=10452, P=18152, Q=12525, R=1578, S=15030, T=40327, U=18066, V=5509, W=38903, X=19678, Y=378, Z=6713, AA=28333, AB=2551, AC=6493, AD=677, AE=1548, AF=11900, AG=439, AH=1176, AI=98455, AJ=39158  fmt #,##0
[37] E="Average rural household size" | F="#" | G="input" | H="-" | AL="NFHS-5" [note]
    I:AJ  entered values: I=3.5, J=4.6, K=5.1, L=4, M=4.5, N=4.4, O=3.5, P=4.6, Q=3.4, R=3.7, S=4.4, T=4.4, U=3.9, V=4, W=4.8, X=4.4, Y=3.9, Z=5, AA=4.4, AB=4.3, AC=4.9, AD=4, AE=3.6, AF=4.7, AG=3.5, AH=3.7, AI=5.2, AJ=4  fmt #,##0.0
[38] E="Rural population estimate, accounting for population growth, January 2023" | F="#" | G="input" | H="-" | AL="JJM"
    I:AJ  entered values: I=38059344, J=60276827, K=58850320, L=38404882, M=31599953, N=33104480, O=20696907, P=43729964, Q=49290143, R=28895631, S=7198769, T=68633797, U=7559615, V=1334171, W=95065781, X=22630061, Y=1137274, Z=17782877, AA=44516534, AB=2424223, AC=3584484, AD=665884, AE=1880620, AF=18232210, AG=547938, AH=3256608, AI=168704222, AJ=80381657  fmt #,##0
[39] E="Proportion of rural population reachable with ILC devices installed at JJM's SVS sites" [note] | F="%" | G="input" | H="-" | AL="JJM"
    I:J,M:N,P:AJ  =sum(filter('Source data'!$BA$4:$BF$35,'Source data'!$AZ$4:$AZ$35=Inputs!I1))/(sum(filter('Source data'!$BA$4:$BL$35,'Source data'!$AZ$4:$AZ$35=Inputs!I1)))   <- Google-only formula recovered from the export wrapper, as in I39; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: I=0.8998980563, J=0.7220294997, M=0.5408156625, N=0.5841292533, P=8.792521506e-05, Q=0.6611251301, R=0.179471569, S=0.5656947515, T=0.8150715888, U=0.03121504403, V=0.7640347905, W=0.2914846931, X=0.8464166469, Y=0, Z=0.7879113167, AA=0.6898064822, AB=0.6752017538, AC=0.5024662732, AD=0.8049805297, AE=0.9650107983, AF=0.4924844586, AG=0.886616544, AH=0.8675485681, AI=0.4035315297, AJ=0.05750035126
    K  =sum(filter('Source data'!$BA$4:$BF$35,'Source data'!$AZ$4:$AZ$35=Inputs!K1))/(sum(filter('Source data'!$BA$4:$BL$35,'Source data'!$AZ$4:$AZ$35=Inputs!K1)))+(0.5*(1-sum(filter('Source data'!$BA$4:$BF$35,'Source data'!$AZ$4:$AZ$35=Inputs!K1))/(sum(filter('Source data'!$BA$4:$BL$35,'Source data'!$AZ$4:$AZ$35=Inputs!K1)))))   <- Google-only formula recovered from the export wrapper, as in K39; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6648703855
    L  entered values: L=0.35  fmt 0%
    O  =average(I39:N39,P39:AJ39)   <- as written in O39  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.5573853186
[40] E="Proportion of rural population reachable with ILC devices installed at JJM's MVS sites" [note] | F="%" | G="input" | H="-"
    I:AJ  =if((90%-I39)<0,0%,(90%-I39))   <- as written in I40  fmt 0%
        values: I=0.0001019437425, J=0.1779705003, K=0.2351296145, L=0.55, M=0.3591843375, N=0.3158707467, O=0.3426146814, P=0.8999120748, Q=0.2388748699, R=0.720528431, S=0.3343052485, T=0.08492841115, U=0.868784956, V=0.1359652095, W=0.6085153069, X=0.05358335315, Y=0.9, Z=0.1120886833, AA=0.2101935178, AB=0.2247982462, AC=0.3975337268, AD=0.09501947026, AE=0, AF=0.4075155414, AG=0.013383456, AH=0.03245143194, AI=0.4964684703, AJ=0.8424996487
[41] E="% of rural population with household tap connnections, updated estimate through May 31 2023" | F="%" | G="input" | H="-" | AL="JJM"
    I:N,Q:T,V:X,AA:AE,AG:AJ  entered values: I=0.698, J=0.4966, K=0.3902, L=0.6108, M=0.366, N=0.5041, Q=0.6768, R=0.4927, S=0.7762, T=0.7663, V=0.8104, W=0.9634, X=0.4781, AA=0.6857, AB=0.766, AC=0.5137, AD=0.8747, AE=0.7018, AG=0.8538, AH=0.6369, AI=0.4763, AJ=0.3375  fmt 0.00%
    O:P,U,Y:Z,AF  entered values: O=1, P=1, U=0.99, Y=1, Z=1, AF=1  fmt 0%
[42] E="% of communities without existing treatment" [note] | F="%" | G="input" | H="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:AJ  entered values: I=0.8, J=0.85, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9, V=0.9, W=0.9, X=0.9, Y=0.9, Z=0.9, AA=0.9, AB=0.9, AC=0.9, AD=0.9, AE=0.9, AF=0.9, AG=0.9, AH=0.9, AI=0.9, AJ=0.9  fmt 0%
[43] E="Adjustment for skeptical prior (discount)" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.25  fmt 0%
[44] E="Additional number of households covered by JJM from 2020-2021" [note] | F="#" | G="input" | H="-" | AL="JJM"
    I:K,N:AJ  entered values: I=1276628, J=1986546, K=680883, N=507217, O=1819651, P=1094588, Q=1613190, R=404464, S=432301, T=3708868, U=378579, V=65087, W=10345628, X=150928, Y=32827, Z=791155, AA=343077, AB=196153, AC=87355, AD=33790, AE=47595, AF=818020, AG=10278, AH=142211, AI=1915850, AJ=1247860  fmt #,##0
    L:M  entered values: L=1547352, M=299731  fmt #,##0.00
[45] E="Additional number of households covered by JJM from 2021-2022" [note] | F="#" | G="input" | H="-" | AL="JJM"
    I:K,N:AJ  entered values: I=959256, J=1089412, K=538030, N=1652387, O=0, P=898641, Q=1489972, R=663874, S=274958, T=1065501, U=286547, V=41964, W=1985975, X=445107, Y=0, Z=348579, AA=1870487, AB=69908, AC=133670, AD=21493, AE=92132, AF=840379, AG=7909, AH=165207, AI=580816, AJ=2330522  fmt #,##0
    L:M  entered values: L=1747458, M=418618  fmt #,##0.00
[46] E="Additional number of households covered by JJM from 2022-2023" [note] | F="#" | G="input" | H="-" | AL="JJM"
    I:K,N:AJ  entered values: I=1212182, J=906802, K=1413246, N=878701, O=0, P=503399, Q=2652454, R=529487, S=223645, T=822396, U=92872, V=33918, W=363023, X=1081248, Y=0, Z=0, AA=2056621, AB=48767, AC=80305, AD=30213, AE=87199, AF=12602, AG=19409, AH=80688, AI=6032640, AJ=2076714  fmt #,##0
    L:M  entered values: L=1222183, M=877110  fmt #,##0.00
[47] E="Annual average number of additonal people covered by JJM and reachable by ILC devices installed at SVS sites, 2020-2023" | F="#" | G="input" | H="-"
    I:AJ  =average(I44:I46)*I39*I42*(1+$H$43)*I37   <- as written in I47  fmt #,##0
        values: I=2172035.524, J=2810967.631, K=2008176.143, L=1422852.795, M=873634.8313, N=1757015.203, O=798719.3175, P=227.1996332, Q=2910964.518, R=238731.163, S=521341.4319, T=4516146.5, U=20762.47568, V=96934.69834, W=3996312.297, X=1405483.45, Y=0, Z=1010260.481, AA=2916145.28, AB=205663.8142, AC=166927.4987, AD=61940.35383, AE=177378.6927, AF=870261.1891, AG=26249.92303, AH=280303.4198, AI=4026957.36, AJ=292653.0058
[48] E="Annual average number of additonal people covered by JJM and reachable by ILC devices installed at MVS sites, 2020-2023" | F="#" | G="input" | H="-"
    I:AJ  =average(I44:I46)*I40*I42*(1+$H$43)*I37   <- as written in I48  fmt #,##0
        values: I=246.0561267, J=692865.4793, K=710186.0642, L=2235911.535, M=580227.1825, N=950114.5524, O=490958.3288, P=2325381.782, Q=1051777.098, R=958439.2182, S=308094.0321, T=470571.1154, U=577866.4448, V=17250.19166, W=8342864.175, X=88975.70284, Y=25925.12325, Z=143720.1938, AA=888589.5546, AB=68472.66682, AC=132067.1938, AD=7311.406167, AE=0, AF=720114.0126, AG=396.2419742, AH=10485.00071, AI=4954401.858, AJ=4287974.754
[50] C="People reached by chlorination with Evidence Action's support during grant period"
[51] E="Cumulative number of ILC device installations by end of year 1" | F="#" | G="input" | H="-" | K:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:J  entered values: I=98, J=145  fmt #,##0
[52] E="Cumulative number of ILC device installations by end of year 2" | F="#" | G="input" | H="-" | K:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:J  entered values: I=655, J=1113  fmt #,##0
[53] E="Cumulative number of ILC device installations by end of year 3" | F="#" | G="input" | H="-" | K:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:J  entered values: I=2136, J=4612  fmt #,##0
[54] E="Cumulative number of ILC device installations by end of year 4" | F="#" | G="input" | H="-" | K:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:J  entered values: I=4272, J=9224  fmt #,##0
[55] E="Cumulative number of ILC device installations by end of year 5, assuming no follow-up grant" | F="#" | G="input" | H="-" | K:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:J  entered values: I=4272, J=9224  fmt #,##0
[56] E="Cumulative number of ILC device installations by end of year 5, assuming a follow-up grant" | F="#" | G="input" | H="-" | K:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:J  entered values: I=7120, J=15373  fmt #,##0
[57] E="Cumulative number of ILC device installations by end of year 6, assuming a follow-up grant" | F="#" | G="input" | H="-" | K:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:J  entered values: I=10253, J=22138  fmt #,##0
[58] E="Expected coverage of ILC with Evidence Action support by end of year 1" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    H  entered values: H=0.01  fmt 0%
[59] E="Expected coverage of ILC with Evidence Action support by end of year 2" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    H  entered values: H=0.05  fmt 0%
[60] E="Expected coverage of ILC with Evidence Action support by end of year 3" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    H  entered values: H=0.15  fmt 0%
[61] E="Expected coverage of ILC with Evidence Action support by end of year 4" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    H  entered values: H=0.3  fmt 0%
[62] E="Expected coverage of ILC with Evidence Action support by end of year 5, assuming a follow-up grant" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    H  entered values: H=0.5  fmt 0%
[63] E="Expected coverage of ILC with Evidence Action support by end of year 6, assuming a follow-up grant" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    H  entered values: H=0.72  fmt 0%
[64] E="Expected number of people reached with ILC with Evidence Action support over grant period assuming a five-year two-state grant, Evidence Action estimate" | F="#" | G="input" | H="-" | K:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I  =177058+1177439+3840747+7681495+7681495   <- as written in I64  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=20558234
    J  =155485+1189462+4930820+9861641+9861641   <- as written in J64  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=25999049
[65] E="Expected number of people reached with ILC with Evidence Action support over grant period assuming a seven-year three-state grant, Evidence Action estimate" | F="#" | G="input" | H="-" | L:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I  =sum(177058,1177439,3840747,7681495,12802491,18435587,18435587)   <- as written in I65  (pattern 1 of 3 in this row)  fmt #,##0
        values: I=62550404
    J  =sum(155485,1189462,4930820,9861641,16436068,23667938,23667938)   <- as written in J65  (pattern 2 of 3 in this row)  fmt #,##0
        values: J=79909352
    K  =sum(101205,698317,2891031,7979246,15681022,22580672,22580672)   <- as written in K65  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=72512165
[66] E="Maximum plausible coverage of ILC among the target population during initial grant period" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    H  entered values: H=0.3  fmt 0%
[67] E="Maximum plausible coverage of ILC among the target population during follow-up grant period" [note] | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    H  entered values: H=0.72  fmt 0%
[68] C="Probability of program success"
[69] E="Probability the program is successful, years 1-2" [note] | F="%" | G="input" | H="-" | L:AJ="-" | AL="GW guesstimate"
    I:J  entered values: I=0.7, J=0.6  fmt 0%
    K  =average(I69:J69)   <- as written in K69  fmt 0%
        values: K=0.65
[70] E="Probability the program is successful, years 3-7" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, N=0.95, O=0.95, P=0.95, Q=0.95, R=0.95, S=0.95, T=0.95, U=0.95, V=0.95, W=0.95, X=0.95, Y=0.95, Z=0.95, AA=0.95, AB=0.95, AC=0.95, AD=0.95, AE=0.95, AF=0.95, AG=0.95, AH=0.95, AI=0.95, AJ=0.95  fmt 0%
[71] E="Cumulative probability the program is successful, years 3-7" | F="%" | G="input" | H="-"
    I:K  =I69-(1-I70)   <- as written in I71  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.65, J=0.55, K=0.6
    L:AJ  =L70   <- as written in L71  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.95, M=0.95, N=0.95, O=0.95, P=0.95, Q=0.95, R=0.95, S=0.95, T=0.95, U=0.95, V=0.95, W=0.95, X=0.95, Y=0.95, Z=0.95, AA=0.95, AB=0.95, AC=0.95, AD=0.95, AE=0.95, AF=0.95, AG=0.95, AH=0.95, AI=0.95, AJ=0.95
[72] E="Probability the program is successful, year 8 onwards" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  entered values: I=0.8, J=0.75, K=0.7, L=0.75, M=0.75, N=0.75, O=0.75, P=0.75, Q=0.75, R=0.75, S=0.75, T=0.75, U=0.75, V=0.75, W=0.75, X=0.75, Y=0.75, Z=0.75, AA=0.75, AB=0.75, AC=0.75, AD=0.75, AE=0.75, AF=0.75, AG=0.75, AH=0.75, AI=0.75, AJ=0.75  fmt 0%
[73] E="Cumulative probability the program is successful, year 8 onwards" | F="%" | G="input" | H="-"
    I:AJ  =I71-(1-I72)   <- as written in I73  fmt 0%
        values: I=0.45, J=0.3, K=0.3, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.7, AC=0.7, AD=0.7, AE=0.7, AF=0.7, AG=0.7, AH=0.7, AI=0.7, AJ=0.7
[74] E="Cumulative probability the program is successful, year 8 onwards (excluding risk that Evidence Action's program is discontinued in years 1-2)" | F="%" | G="input" | H="-"
    I:AJ  =I70-(1-I72)   <- as written in I74  fmt 0%
        values: I=0.75, J=0.7, K=0.65, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.7, AC=0.7, AD=0.7, AE=0.7, AF=0.7, AG=0.7, AH=0.7, AI=0.7, AJ=0.7
[75] E="Likelihood of additional states being interested in Evidence Action support for ILC scale-up" [note] | F="%" | G="input" | H:J="-" | AL="Evidence Action estimate"
    K:AJ  entered values: K=0.85, L=0.85, M=0.85, N=0.5, O=0.85, P=0.85, Q=0.85, R=0.85, S=0.85, T=0.85, U=0.85, V=0.85, W=0.35, X=0.75, Y=0.85, Z=0.75, AA=0.85, AB=0.85, AC=0.85, AD=0.85, AE=0.85, AF=0.85, AG=0.85, AH=0.85, AI=0.8, AJ=0.35  fmt 0%
[76] E="Probability that we believe Evidence Action's program in Andhra Pradesh and Madhya Pradesh continues to be above our cost-effectiveness bar for funding by end of year 4" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0.85  fmt 0%
[77] E="Probability that we believe Evidence Action's program in additional states is above our cost-effectiveness bar for funding by end of year 2" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0.9  fmt 0%
[79] C="People reached by chlorination with Evidence Action's support after grant period"
[80] E="Number of years after grant period during which program benefits continue to persist" [note] | F="#" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=5
[81] E="Expected decline in ILC device coverage after a five-year grant" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.1  fmt 0%
[82] E="Expected decline in ILC device coverage after a seven-year grant" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.2  fmt 0%
[84] C="People reached by chlorination due to the indirect effect of Evidence Action's support"
[85] E="Under Scenario 1 (zero indirect impact), expected increase in ILC coverage in non-focal states compared to coverage in the absence of Evidence Action's program" | F="ppt" | G="input" | I:AJ="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    H  entered values: H=0  fmt 0%
[86] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 1" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:AJ  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[87] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 2" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:AJ  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[88] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 3" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.015, L=0.015, M=0.015, N=0.015, O=0.015, P=0.015, Q=0.015, V=0.015, W=0.015, X=0.015, Y=0.015, Z=0.015, AA=0.015, AB=0.015, AC=0.015, AD=0.015, AE=0.015, AG=0.015, AI=0.015, AJ=0.015  fmt 0%
    R:U,AF,AH  =(0.4/7)+0.015   <- as written in R88  fmt 0%
        values: R=0.07214285714, S=0.07214285714, T=0.07214285714, U=0.07214285714, AF=0.07214285714, AH=0.07214285714
[89] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 4" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.03, L=0.03, M=0.03, N=0.03, O=0.03, P=0.03, Q=0.03, V=0.03, W=0.03, X=0.03, Y=0.03, Z=0.03, AA=0.03, AB=0.03, AC=0.03, AD=0.03, AE=0.03, AG=0.03, AI=0.03, AJ=0.03  fmt 0%
    R:U,AF,AH  =R88+(0.4/7)+0.015   <- as written in R89  fmt 0%
        values: R=0.1442857143, S=0.1442857143, T=0.1442857143, U=0.1442857143, AF=0.1442857143, AH=0.1442857143
[90] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 5" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.045, L=0.045, M=0.045, N=0.045, O=0.045, P=0.045, Q=0.045, V=0.045, W=0.045, X=0.045, Y=0.045, Z=0.045, AA=0.045, AB=0.045, AC=0.045, AD=0.045, AE=0.045, AG=0.045, AI=0.045, AJ=0.045  fmt 0%
    R:U,AF,AH  =R89+(0.4/7)+0.015   <- as written in R90  fmt 0%
        values: R=0.2164285714, S=0.2164285714, T=0.2164285714, U=0.2164285714, AF=0.2164285714, AH=0.2164285714
[91] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 6" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, V=0.06, W=0.06, X=0.06, Y=0.06, Z=0.06, AA=0.06, AB=0.06, AC=0.06, AD=0.06, AE=0.06, AG=0.06, AI=0.06, AJ=0.06  fmt 0%
    R:U,AF,AH  =R90+(0.4/7)+0.015   <- as written in R91  fmt 0%
        values: R=0.2885714286, S=0.2885714286, T=0.2885714286, U=0.2885714286, AF=0.2885714286, AH=0.2885714286
[92] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 7" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.075, L=0.075, M=0.075, N=0.075, O=0.075, P=0.075, Q=0.075, V=0.075, W=0.075, X=0.075, Y=0.075, Z=0.075, AA=0.075, AB=0.075, AC=0.075, AD=0.075, AE=0.075, AG=0.075, AI=0.075, AJ=0.075  fmt 0%
    R:U,AF,AH  =R91+(0.4/7)+0.015   <- as written in R92  fmt 0%
        values: R=0.3607142857, S=0.3607142857, T=0.3607142857, U=0.3607142857, AF=0.3607142857, AH=0.3607142857
[93] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 8" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.075, L=0.075, M=0.075, N=0.075, O=0.075, P=0.075, Q=0.075, V=0.075, W=0.075, X=0.075, Y=0.075, Z=0.075, AA=0.075, AB=0.075, AC=0.075, AD=0.075, AE=0.075, AG=0.075, AI=0.075, AJ=0.075  fmt 0%
    R:U,AF,AH  =R92+(0.4/7)   <- as written in R93  fmt 0%
        values: R=0.4178571429, S=0.4178571429, T=0.4178571429, U=0.4178571429, AF=0.4178571429, AH=0.4178571429
[94] E="Under Scenario 2 (small indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 9" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.075, L=0.075, M=0.075, N=0.075, O=0.075, P=0.075, Q=0.075, V=0.075, W=0.075, X=0.075, Y=0.075, Z=0.075, AA=0.075, AB=0.075, AC=0.075, AD=0.075, AE=0.075, AG=0.075, AI=0.075, AJ=0.075  fmt 0%
    R:U,AF,AH  =R93+(0.4/7)   <- as written in R94  fmt 0%
        values: R=0.475, S=0.475, T=0.475, U=0.475, AF=0.475, AH=0.475
[95] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 1" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:AJ  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[96] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 2" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:AJ  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[97] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 3" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.025, L=0.025, M=0.025, N=0.025, O=0.025, P=0.025, Q=0.025, V=0.025, W=0.025, X=0.025, Y=0.025, Z=0.025, AA=0.025, AB=0.025, AC=0.025, AD=0.025, AE=0.025, AG=0.025, AI=0.025, AJ=0.025  fmt 0%
    R:U,AF,AH  =0.4/7   <- as written in R97  fmt 0%
        values: R=0.05714285714, S=0.05714285714, T=0.05714285714, U=0.05714285714, AF=0.05714285714, AH=0.05714285714
[98] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 4" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.05, AE=0.05, AG=0.05, AI=0.05, AJ=0.05  fmt 0%
    R:U,AF,AH  =R97+(0.4/7)   <- as written in R98  fmt 0%
        values: R=0.1142857143, S=0.1142857143, T=0.1142857143, U=0.1142857143, AF=0.1142857143, AH=0.1142857143
[99] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 5" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.075, L=0.075, M=0.075, N=0.075, O=0.075, P=0.075, Q=0.075, V=0.075, W=0.075, X=0.075, Y=0.075, Z=0.075, AA=0.075, AB=0.075, AC=0.075, AD=0.075, AE=0.075, AG=0.075, AI=0.075, AJ=0.075  fmt 0%
    R:U,AF,AH  =R98+(0.4/7)   <- as written in R99  fmt 0%
        values: R=0.1714285714, S=0.1714285714, T=0.1714285714, U=0.1714285714, AF=0.1714285714, AH=0.1714285714
[100] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 6" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AG=0.1, AI=0.1, AJ=0.1  fmt 0%
    R:U,AF,AH  =R99+(0.4/7)   <- as written in R100  fmt 0%
        values: R=0.2285714286, S=0.2285714286, T=0.2285714286, U=0.2285714286, AF=0.2285714286, AH=0.2285714286
[101] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 7" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.125, L=0.125, M=0.125, N=0.125, O=0.125, P=0.125, Q=0.125, V=0.125, W=0.125, X=0.125, Y=0.125, Z=0.125, AA=0.125, AB=0.125, AC=0.125, AD=0.125, AE=0.125, AG=0.125, AI=0.125, AJ=0.125  fmt 0%
    R:U,AF,AH  =R100+(0.4/7)   <- as written in R101  fmt 0%
        values: R=0.2857142857, S=0.2857142857, T=0.2857142857, U=0.2857142857, AF=0.2857142857, AH=0.2857142857
[102] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 8" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AG=0.15, AI=0.15, AJ=0.15  fmt 0%
    R:U,AF,AH  =R101+(0.4/7)   <- as written in R102  fmt 0%
        values: R=0.3428571429, S=0.3428571429, T=0.3428571429, U=0.3428571429, AF=0.3428571429, AH=0.3428571429
[103] E="Under Scenario 3 (moderate indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 9" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AG=0.15, AI=0.15, AJ=0.15  fmt 0%
    R:U,AF,AH  =R102+(0.4/7)   <- as written in R103  fmt 0%
        values: R=0.4, S=0.4, T=0.4, U=0.4, AF=0.4, AH=0.4
[104] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 1" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:AJ  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[105] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 2" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:AJ  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0  fmt 0%
[106] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 3" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.05, AE=0.05, AG=0.05, AI=0.05, AJ=0.05  fmt 0%
    R:U,AF,AH  =0.5/7   <- as written in R106  fmt 0%
        values: R=0.07142857143, S=0.07142857143, T=0.07142857143, U=0.07142857143, AF=0.07142857143, AH=0.07142857143
[107] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 4" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AG=0.1, AI=0.1, AJ=0.1  fmt 0%
    R:U,AF,AH  =R106+ 0.5/7   <- as written in R107  fmt 0%
        values: R=0.1428571429, S=0.1428571429, T=0.1428571429, U=0.1428571429, AF=0.1428571429, AH=0.1428571429
[108] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 5" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AG=0.15, AI=0.15, AJ=0.15  fmt 0%
    R:U,AF,AH  =R107+ 0.5/7   <- as written in R108  fmt 0%
        values: R=0.2142857143, S=0.2142857143, T=0.2142857143, U=0.2142857143, AF=0.2142857143, AH=0.2142857143
[109] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 6" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.2, AA=0.2, AB=0.2, AC=0.2, AD=0.2, AE=0.2, AG=0.2, AI=0.2, AJ=0.2  fmt 0%
    R:U,AF,AH  =R108+ 0.5/7   <- as written in R109  fmt 0%
        values: R=0.2857142857, S=0.2857142857, T=0.2857142857, U=0.2857142857, AF=0.2857142857, AH=0.2857142857
[110] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 7" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AG=0.25, AI=0.25, AJ=0.25  fmt 0%
    R:U,AF,AH  =R109+ 0.5/7   <- as written in R110  fmt 0%
        values: R=0.3571428571, S=0.3571428571, T=0.3571428571, U=0.3571428571, AF=0.3571428571, AH=0.3571428571
[111] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 8" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, V=0.3, W=0.3, X=0.3, Y=0.3, Z=0.3, AA=0.3, AB=0.3, AC=0.3, AD=0.3, AE=0.3, AG=0.3, AI=0.3, AJ=0.3  fmt 0%
    R:U,AF,AH  =R110+ 0.5/7   <- as written in R111  fmt 0%
        values: R=0.4285714286, S=0.4285714286, T=0.4285714286, U=0.4285714286, AF=0.4285714286, AH=0.4285714286
[112] E="Under Scenario 4 (high indirect impact), expected increase in ILC coverage compared to coverage in the absence of Evidence Action's program by end of year 9" [note] | F="ppt" | G="input" | H:J="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    K:Q,V:AE,AG,AI:AJ  entered values: K=0.35, L=0.35, M=0.35, N=0.35, O=0.35, P=0.35, Q=0.35, V=0.35, W=0.35, X=0.35, Y=0.35, Z=0.35, AA=0.35, AB=0.35, AC=0.35, AD=0.35, AE=0.35, AG=0.35, AI=0.35, AJ=0.35  fmt 0%
    R:U,AF,AH  =R111+ 0.5/7   <- as written in R112  fmt 0%
        values: R=0.5, S=0.5, T=0.5, U=0.5, AF=0.5, AH=0.5
[113] E="Likelihood of Scenario 1" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    H  entered values: H=0.2  fmt 0%
[114] E="Likelihood of Scenario 2" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    H  entered values: H=0.4  fmt 0%
[115] E="Likelihood of Scenario 3" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    H  entered values: H=0.35  fmt 0%
[116] E="Likelihood of Scenario 4" | F="%" | G="input" | I:AJ="-" | AL="Evidence Action, Policy upside for SVS coverage/reach estimates (unpublished)"
    H  entered values: H=0.05  fmt 0%
[117] E="Adjustment for reduced effect of Evidence Action's support on scale-up of ILC in MVS sites" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[118] E="Adjustment for reduced indirect impact from ILC scale-up in two instead of three states" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0.6  fmt 0%
[120] C="People reached by chlorination without Evidence Action's support"
[121] E="Expected yearly increase in coverage of water chlorination without Evidence Action support after year 7" [note] | F="ppt" | G="input" | H="-" | AL="GW guesstimate"
    I:K  entered values: I=0.02, J=0.03, K=0.01  fmt 0%
    L:Q,V:AE,AG,AI:AJ  =average($J121:$K121)   <- as written in L121  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, V=0.02, W=0.02, X=0.02, Y=0.02, Z=0.02, AA=0.02, AB=0.02, AC=0.02, AD=0.02, AE=0.02, AG=0.02, AI=0.02, AJ=0.02
    R:U,AF,AH  =$I121*1.5   <- as written in R121  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.03, S=0.03, T=0.03, U=0.03, AF=0.03, AH=0.03
[122] E="Maximum plausible coverage of water chlorination without Evidence Action support" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0.3  fmt 0%
[123] E="Maximum plausible coverage of water chlorination without Evidence Action support, as a percentage of coverage with Evidence Action support" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0.8  fmt 0%
[124] E="Expected coverage of water treatment without Evidence Action support by end of year 1" [note] | F="%" | G="input" | H="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:K  entered values: I=0, J=0, K=0  fmt 0%
    L:Q,V:AE,AG,AI:AJ  =average($J124:$K124)   <- as written in L124  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0, M=0, N=0, O=0, P=0, Q=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AG=0, AI=0, AJ=0
    R:U,AF,AH  =$I124*1.5   <- as written in R124  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0, S=0, T=0, U=0, AF=0, AH=0
[125] E="Expected coverage of water treatment without Evidence Action support by end of year 2" [note] | F="%" | G="input" | H="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:K  entered values: I=0, J=0, K=0  fmt 0%
    L:Q,V:AE,AG,AI:AJ  =average($J125:$K125)   <- as written in L125  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0, M=0, N=0, O=0, P=0, Q=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AG=0, AI=0, AJ=0
    R:U,AF,AH  =$I125*1.5   <- as written in R125  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0, S=0, T=0, U=0, AF=0, AH=0
[126] E="Expected coverage of water treatment without Evidence Action support by end of year 3" [note] | F="%" | G="input" | H="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:K  entered values: I=0.03, J=0, K=0  fmt 0%
    L:Q,V:AE,AG,AI:AJ  =average($J126:$K126)   <- as written in L126  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0, M=0, N=0, O=0, P=0, Q=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AG=0, AI=0, AJ=0
    R:U,AF,AH  =$I126*1.5   <- as written in R126  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.045, S=0.045, T=0.045, U=0.045, AF=0.045, AH=0.045
[127] E="Expected coverage of water treatment without Evidence Action support by end of year 4" [note] | F="%" | G="input" | H="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:K  entered values: I=0.06, J=0.01, K=0.02  fmt 0%
    L:Q,V:AE,AG,AI:AJ  =average($J127:$K127)   <- as written in L127  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.015, M=0.015, N=0.015, O=0.015, P=0.015, Q=0.015, V=0.015, W=0.015, X=0.015, Y=0.015, Z=0.015, AA=0.015, AB=0.015, AC=0.015, AD=0.015, AE=0.015, AG=0.015, AI=0.015, AJ=0.015
    R:U,AF,AH  =$I127*1.5   <- as written in R127  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.09, S=0.09, T=0.09, U=0.09, AF=0.09, AH=0.09
[128] E="Expected coverage of water treatment without Evidence Action support by end of year 5" [note] | F="%" | G="input" | H="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:K  entered values: I=0.1, J=0.06, K=0.04  fmt 0%
    L:Q,V:AE,AG,AI:AJ  =average($J128:$K128)   <- as written in L128  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.05, AE=0.05, AG=0.05, AI=0.05, AJ=0.05
    R:U,AF,AH  =$I128*1.5   <- as written in R128  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.15, S=0.15, T=0.15, U=0.15, AF=0.15, AH=0.15
[129] E="Expected coverage of water treatment without Evidence Action support by end of year 6" [note] | F="%" | G="input" | H="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:K  entered values: I=0.14, J=0.11, K=0.06  fmt 0%
    L:Q,V:AE,AG,AI:AJ  =average($J129:$K129)   <- as written in L129  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.085, M=0.085, N=0.085, O=0.085, P=0.085, Q=0.085, V=0.085, W=0.085, X=0.085, Y=0.085, Z=0.085, AA=0.085, AB=0.085, AC=0.085, AD=0.085, AE=0.085, AG=0.085, AI=0.085, AJ=0.085
    R:U,AF,AH  =$I129*1.5   <- as written in R129  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.21, S=0.21, T=0.21, U=0.21, AF=0.21, AH=0.21
[130] E="Expected coverage of water treatment without Evidence Action support by end of year 7" [note] | F="%" | G="input" | H="-" | AL="Evidence Action, coverage/reach estimates, unpublished"
    I:K  entered values: I=0.18, J=0.17, K=0.08  fmt 0%
    L:Q,V:AE,AG,AI:AJ  =average($J130:$K130)   <- as written in L130  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.125, M=0.125, N=0.125, O=0.125, P=0.125, Q=0.125, V=0.125, W=0.125, X=0.125, Y=0.125, Z=0.125, AA=0.125, AB=0.125, AC=0.125, AD=0.125, AE=0.125, AG=0.125, AI=0.125, AJ=0.125
    R:U,AF,AH  =$I130*1.5   <- as written in R130  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.27, S=0.27, T=0.27, U=0.27, AF=0.27, AH=0.27
[131] E="Expected coverage of water treatment without Evidence Action support by end of year 8" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I130+I$121,$H$122)   <- as written in I131  fmt 0%
        values: I=0.2, J=0.2, K=0.09, L=0.145, M=0.145, N=0.145, O=0.145, P=0.145, Q=0.145, R=0.3, S=0.3, T=0.3, U=0.3, V=0.145, W=0.145, X=0.145, Y=0.145, Z=0.145, AA=0.145, AB=0.145, AC=0.145, AD=0.145, AE=0.145, AF=0.3, AG=0.145, AH=0.3, AI=0.145, AJ=0.145
[132] E="Expected coverage of water treatment without Evidence Action support by end of year 9" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I131+I$121,$H$122)   <- as written in I132  fmt 0%
        values: I=0.22, J=0.23, K=0.1, L=0.165, M=0.165, N=0.165, O=0.165, P=0.165, Q=0.165, R=0.3, S=0.3, T=0.3, U=0.3, V=0.165, W=0.165, X=0.165, Y=0.165, Z=0.165, AA=0.165, AB=0.165, AC=0.165, AD=0.165, AE=0.165, AF=0.3, AG=0.165, AH=0.3, AI=0.165, AJ=0.165
[133] E="Expected coverage of water treatment without Evidence Action support by end of year 10" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I132+I$121,$H$122)   <- as written in I133  fmt 0%
        values: I=0.24, J=0.26, K=0.11, L=0.185, M=0.185, N=0.185, O=0.185, P=0.185, Q=0.185, R=0.3, S=0.3, T=0.3, U=0.3, V=0.185, W=0.185, X=0.185, Y=0.185, Z=0.185, AA=0.185, AB=0.185, AC=0.185, AD=0.185, AE=0.185, AF=0.3, AG=0.185, AH=0.3, AI=0.185, AJ=0.185
[134] E="Expected coverage of water treatment without Evidence Action support by end of year 11" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I133+I$121,$H$122)   <- as written in I134  fmt 0%
        values: I=0.26, J=0.29, K=0.12, L=0.205, M=0.205, N=0.205, O=0.205, P=0.205, Q=0.205, R=0.3, S=0.3, T=0.3, U=0.3, V=0.205, W=0.205, X=0.205, Y=0.205, Z=0.205, AA=0.205, AB=0.205, AC=0.205, AD=0.205, AE=0.205, AF=0.3, AG=0.205, AH=0.3, AI=0.205, AJ=0.205
[135] E="Expected coverage of water treatment without Evidence Action support by end of year 12" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I134+I$121,$H$122)   <- as written in I135  fmt 0%
        values: I=0.28, J=0.3, K=0.13, L=0.225, M=0.225, N=0.225, O=0.225, P=0.225, Q=0.225, R=0.3, S=0.3, T=0.3, U=0.3, V=0.225, W=0.225, X=0.225, Y=0.225, Z=0.225, AA=0.225, AB=0.225, AC=0.225, AD=0.225, AE=0.225, AF=0.3, AG=0.225, AH=0.3, AI=0.225, AJ=0.225
[136] E="Expected coverage of water treatment without Evidence Action support by end of year 13" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I135+I$121,$H$122)   <- as written in I136  fmt 0%
        values: I=0.3, J=0.3, K=0.14, L=0.245, M=0.245, N=0.245, O=0.245, P=0.245, Q=0.245, R=0.3, S=0.3, T=0.3, U=0.3, V=0.245, W=0.245, X=0.245, Y=0.245, Z=0.245, AA=0.245, AB=0.245, AC=0.245, AD=0.245, AE=0.245, AF=0.3, AG=0.245, AH=0.3, AI=0.245, AJ=0.245
[137] E="Expected coverage of water treatment without Evidence Action support by end of year 14" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I136+I$121,$H$122)   <- as written in I137  fmt 0%
        values: I=0.3, J=0.3, K=0.15, L=0.265, M=0.265, N=0.265, O=0.265, P=0.265, Q=0.265, R=0.3, S=0.3, T=0.3, U=0.3, V=0.265, W=0.265, X=0.265, Y=0.265, Z=0.265, AA=0.265, AB=0.265, AC=0.265, AD=0.265, AE=0.265, AF=0.3, AG=0.265, AH=0.3, AI=0.265, AJ=0.265
[138] E="Expected coverage of water treatment without Evidence Action support by end of year 15" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I137+I$121,$H$122)   <- as written in I138  fmt 0%
        values: I=0.3, J=0.3, K=0.16, L=0.285, M=0.285, N=0.285, O=0.285, P=0.285, Q=0.285, R=0.3, S=0.3, T=0.3, U=0.3, V=0.285, W=0.285, X=0.285, Y=0.285, Z=0.285, AA=0.285, AB=0.285, AC=0.285, AD=0.285, AE=0.285, AF=0.3, AG=0.285, AH=0.3, AI=0.285, AJ=0.285
[139] E="Expected coverage of water treatment without Evidence Action support by end of year 16" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I138+I$121,$H$122)   <- as written in I139  fmt 0%
        values: I=0.3, J=0.3, K=0.17, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3, Z=0.3, AA=0.3, AB=0.3, AC=0.3, AD=0.3, AE=0.3, AF=0.3, AG=0.3, AH=0.3, AI=0.3, AJ=0.3
[140] E="Expected coverage of water treatment without Evidence Action support by end of year 17" [note] | F="%" | G="input" | H="-" | AL="GW guesstimate"
    I:AJ  =MIN(I139+I$121,$H$122)   <- as written in I140  fmt 0%
        values: I=0.3, J=0.3, K=0.18, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3, Z=0.3, AA=0.3, AB=0.3, AC=0.3, AD=0.3, AE=0.3, AF=0.3, AG=0.3, AH=0.3, AI=0.3, AJ=0.3
[141] E="Adjustment for water treatment in the absence of ILC supported by Evidence Action, adjustment group 1 states" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.2  fmt 0%
[142] E="Adjustment for water treatment in the absence of ILC supported by Evidence Action, adjustment group 2 states" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.5  fmt 0%
[144] A="Outputs"
[146] C="Proportion of target population under and over age five"
[147] E="Proportion of population under five" | F="%" | G="input" | H="-" | AL="NFHS-5" [note]
    I  entered values: I=0.07  fmt 0%
    J:AJ  entered values: J=0.086, K=0.094, L=0.081, M=0.103, N=0.085, O=0.073, P=0.078, Q=0.071, R=0.062, S=0.078, T=0.074, U=0.065, V=0.083, W=0.121, X=0.079, Y=0.049, Z=0.083, AA=0.073, AB=0.097, AC=0.131, AD=0.088, AE=0.081, AF=0.068, AG=0.051, AH=0.079, AI=0.1, AJ=0.083  fmt 0.0%
[148] E="Proportion of population 5-14" | F="%" | G="input" | H="-" | AL="NFHS-5" [note]
    I  =0.082+0.073   <- as written in I148  (pattern 1 of 28 in this row)  fmt 0%
        values: I=0.155
    J  =0.092+0.097   <- as written in J148  (pattern 2 of 28 in this row)  fmt 0%
        values: J=0.189
    K  =0.098+0.101   <- as written in K148  (pattern 3 of 28 in this row)  fmt 0%
        values: K=0.199
    L  =0.088+0.086   <- as written in L148  (pattern 4 of 28 in this row)  fmt 0%
        values: L=0.174
    M  =0.113+0.116   <- as written in M148  (pattern 5 of 28 in this row)  fmt 0%
        values: M=0.229
    N  =0.103+0.107   <- as written in N148  (pattern 6 of 28 in this row)  fmt 0%
        values: N=0.21
    O  =0.079+0.068   <- as written in O148  (pattern 7 of 28 in this row)  fmt 0%
        values: O=0.147
    P  =0.085+0.089   <- as written in P148  (pattern 8 of 28 in this row)  fmt 0%
        values: P=0.174
    Q  =0.072+0.077   <- as written in Q148  (pattern 9 of 28 in this row)  fmt 0%
        values: Q=0.149
    R  =0.07+0.074   <- as written in R148  (pattern 10 of 28 in this row)  fmt 0%
        values: R=0.144
    S  =0.091+0.101   <- as written in S148  (pattern 11 of 28 in this row)  fmt 0%
        values: S=0.192
    T  =0.083+0.079   <- as written in T148  (pattern 12 of 28 in this row)  fmt 0%
        values: T=0.162
    U  =0.072+0.083   <- as written in U148  (pattern 13 of 28 in this row)  fmt 0%
        values: U=0.155
    V  =0.095+0.094   <- as written in V148  (pattern 14 of 28 in this row)  fmt 0%
        values: V=0.189
    W  =0.127+0.124   <- as written in W148  (pattern 15 of 28 in this row)  fmt 0%
        values: W=0.251
    X  =0.086+0.095   <- as written in X148  (pattern 16 of 28 in this row)  fmt 0%
        values: X=0.181
    Y  =0.064+0.068   <- as written in Y148  (pattern 17 of 28 in this row)  fmt 0%
        values: Y=0.132
    Z  =0.089+0.091   <- as written in Z148  (pattern 18 of 28 in this row)  fmt 0%
        values: Z=0.18
    AA  =0.083+0.076   <- as written in AA148  (pattern 19 of 28 in this row)  fmt 0%
        values: AA=0.159
    AB  =0.108+0.089   <- as written in AB148  (pattern 20 of 28 in this row)  fmt 0%
        values: AB=0.197
    AC  =0.142+0.119   <- as written in AC148  (pattern 21 of 28 in this row)  fmt 0%
        values: AC=0.261
    AD  =0.11+0.107   <- as written in AD148  (pattern 22 of 28 in this row)  fmt 0%
        values: AD=0.217
    AE  =0.088+0.089   <- as written in AE148  (pattern 23 of 28 in this row)  fmt 0%
        values: AE=0.177
    AF  =0.076+0.082   <- as written in AF148  (pattern 24 of 28 in this row)  fmt 0%
        values: AF=0.158
    AG  =0.066+0.08   <- as written in AG148  (pattern 25 of 28 in this row)  fmt 0%
        values: AG=0.146
    AH  =0.086+0.089   <- as written in AH148  (pattern 26 of 28 in this row)  fmt 0%
        values: AH=0.175
    AI  =0.11+0.114   <- as written in AI148  (pattern 27 of 28 in this row)  fmt 0%
        values: AI=0.224
    AJ  =0.087+0.081   <- as written in AJ148  (pattern 28 of 28 in this row)  fmt 0%
        values: AJ=0.168
[149] E="Proportion of population over five" | F="%" | G="input" | H="-" | AL="NFHS-5" [note]
    I:AJ  =1-I147   <- as written in I149  fmt 0%
        values: I=0.93, J=0.914, K=0.906, L=0.919, M=0.897, N=0.915, O=0.927, P=0.922, Q=0.929, R=0.938, S=0.922, T=0.926, U=0.935, V=0.917, W=0.879, X=0.921, Y=0.951, Z=0.917, AA=0.927, AB=0.903, AC=0.869, AD=0.912, AE=0.919, AF=0.932, AG=0.949, AH=0.921, AI=0.9, AJ=0.917
[151] C="Yearly discount rate for people reached in future years" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0.005  fmt 0.00%
[153] A="External validity"
[155] C="Proportion of all-cause mortality among children under five due to enteric infection during trials"
[156] E="Proportion of all-cause mortality among children under five due to enteric infection during Reller 2003" | F="%" | G="input" | I:AJ="-" | AL="GBD 2019"
    H  =average(filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="Guatemala",'Source data'!$AU$4:$AU$363=2001),filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="Guatemala",'Source data'!$AU$4:$AU$363=2002))   <- Google-only formula recovered from the export wrapper, as in H156; the stored result is all the export keeps  fmt 0.00%
        values: H=0.1624941045
[157] E="Proportion of all-cause mortality among children under five due to enteric infection during Boisson 2013" | F="%" | G="input" | I:AJ="-" | AL="GBD 2019"
    H  =average(filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="India",'Source data'!$AU$4:$AU$363=2010),filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="India",'Source data'!$AU$4:$AU$363=2011))   <- Google-only formula recovered from the export wrapper, as in H157; the stored result is all the export keeps  fmt 0.00%
        values: H=0.1108883375
[158] E="Proportion of all-cause mortality among children under five due to enteric infection during Luby 2018" | F="%" | G="input" | I:AJ="-" | AL="GBD 2019"
    H  =average(filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="Bangladesh",'Source data'!$AU$4:$AU$363=2013),filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="Bangladesh",'Source data'!$AU$4:$AU$363=2014))   <- Google-only formula recovered from the export wrapper, as in H158; the stored result is all the export keeps  fmt 0.00%
        values: H=0.051885721
[159] E="Proportion of all-cause mortality among children under five due to enteric infection during Null 2018" | F="%" | G="input" | I:AJ="-" | AL="GBD 2019"
    H  =average(filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="Kenya",'Source data'!$AU$4:$AU$363=2015))   <- Google-only formula recovered from the export wrapper, as in H159; the stored result is all the export keeps  fmt 0.00%
        values: H=0.191857031
[160] E="Proportion of all-cause mortality among children under five due to enteric infection during Humphrey 2019" | F="%" | G="input" | I:AJ="-" | AL="GBD 2019"
    H  =average(filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="Zimbabwe",'Source data'!$AU$4:$AU$363=2013),filter('Source data'!$AV$4:$AV$363,'Source data'!$AP$4:$AP$363="Zimbabwe",'Source data'!$AU$4:$AU$363=2016))   <- Google-only formula recovered from the export wrapper, as in H160; the stored result is all the export keeps  fmt 0.00%
        values: H=0.057726903
[161] E="Proportion of all-cause mortality among children under five due to enteric infection in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GBD 2019"
    H  =average.weighted(H156:H160,H203:H207)   <- Google-only formula recovered from the export wrapper, as in H161; the stored result is all the export keeps  fmt 0.00%
        values: H=0.1162476841
[163] C="Current proportion of all-cause mortality among children under five due to enteric infection"
[164] E="Total number of under-five deaths due to enteric disease" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="Under 5",'Source data'!$R$4:$R$25826=I1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")   <- Google-only formula recovered from the export wrapper, as in I164; the stored result is all the export keeps  fmt #,##0.00
        values: I=1257.43301, J=4718.995899, K=3723.951669, L=1720.534948, M=1887.270203, N=2706.865852, O=1087.977864, P=1830.6012, Q=737.5170676, R=47.42037138, S=297.4841372, T=1494.699391, U=108.7014923, V=71.23657393, W=12351.71232, X=1074.46673, Y=9.922338652, Z=906.0171747, AA=869.2494417, AB=112.2999861, AC=130.8400661, AD=36.26666381, AE=58.71646466, AF=809.8275834, AG=11.34347701, AH=62.63800759, AI=24102.07227, AJ=1293.178517
[165] E="Total number of under-five deaths" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$J$4:$J$25826,'Source data'!$D$4:$D$25826="Under 5",'Source data'!$E$4:$E$25826=I1,'Source data'!$G$4:$G$25826="Number",'Source data'!$I$4:$I$25826="2019")   <- Google-only formula recovered from the export wrapper, as in I165; the stored result is all the export keeps  fmt #,##0.00
        values: I=22019.80425, J=74159.4058, K=64309.49785, L=30049.07962, M=24319.15159, N=29114.55444, O=14777.182, P=35020.25292, Q=16899.04112, R=4330.27003, S=4758.46553, T=35661.49534, U=2529.254244, V=869.8374819, W=100464.8647, X=23566.01714, Y=282.6677127, Z=14142.00188, AA=24305.41972, AB=1416.503056, AC=2135.439931, AD=721.9165357, AE=1109.986094, AF=9671.926164, AG=144.9282502, AH=1426.270028, AI=256776.9562, AJ=32681.63855
[166] E="Current proportion of all-cause mortality among children under five due to enteric infection" | F="%" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =I164/I165   <- as written in I166  fmt 0.00%
        values: I=0.0571046407, J=0.06363314064, K=0.05790671353, L=0.0572574924, M=0.07760427809, N=0.09297294443, O=0.0736255305, P=0.05227264361, Q=0.04364253938, R=0.010950904, S=0.06251682088, T=0.04191353662, U=0.04297768505, V=0.08189641791, W=0.1229455925, X=0.04559390429, Y=0.03510248326, Z=0.06406569469, AA=0.03576360547, AB=0.07927973443, AC=0.06127077807, AD=0.05023664373, AE=0.05289837862, AF=0.08372971109, AG=0.07826960578, AH=0.04391735531, AI=0.09386384443, AJ=0.0395689621
[168] C="Current proportion of all-cause mortality among people over five due to enteric infection"
[169] E="Total number of over-five deaths due to enteric disease" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="5 to 19",'Source data'!$R$4:$R$25826=I1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")+filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="20 and above",'Source data'!$R$4:$R$25826=I1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")   <- Google-only formula recovered from the export wrapper, as in I169; the stored result is all the export keeps  fmt #,##0.00
        values: I=29905.15363, J=50573.71087, K=35740.31822, L=39762.65415, M=22650.66219, N=15000.76868, O=15160.06337, P=19588.9947, Q=23805.49123, R=7314.963921, S=4184.031469, T=37740.76814, U=1968.737636, V=353.4043481, W=75175.78147, X=19571.3212, Y=251.2621442, Z=8823.383722, AA=26579.6901, AB=1102.623716, AC=1004.731786, AD=284.5367658, AE=420.5350708, AF=8794.704408, AG=136.4543121, AH=1278.537943, AI=149398.8268, AJ=34628.54166
[170] E="Total number of over-five deaths" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$J$4:$J$25826,'Source data'!$D$4:$D$25826="5 to 19",'Source data'!$E$4:$E$25826=I1,'Source data'!$G$4:$G$25826="Number",'Source data'!$I$4:$I$25826="2019")+filter('Source data'!$J$4:$J$25826,'Source data'!$D$4:$D$25826="20 and above",'Source data'!$E$4:$E$25826=I1,'Source data'!$G$4:$G$25826="Number",'Source data'!$I$4:$I$25826="2019")   <- Google-only formula recovered from the export wrapper, as in I170; the stored result is all the export keeps  fmt #,##0.00
        values: I=380043.1778, J=524552.7372, K=470234.4765, L=312467.5854, M=174064.6273, N=213909.1786, O=212720.4533, P=429232.5302, Q=597020.1675, R=250505.923, S=86438.14084, T=794847.843, U=53637.33212, V=6281.135135, W=572120.1168, X=221579.4326, Y=10238.2637, Z=165767.2332, AA=513158.2096, AB=18433.86621, AC=13846.76791, AD=6104.913433, AE=9088.834665, AF=208648.2514, AG=3239.292711, AH=24455.03686, AI=1539194.675, AJ=557813.9338
[171] E="Current proportion of all-cause mortality among people over five due to enteric infection" | F="%" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =I169/I170   <- as written in I171  fmt 0.00%
        values: I=0.07868883163, J=0.09641301491, K=0.07600531225, L=0.1272536929, M=0.1301278872, N=0.07012681168, O=0.07126753979, P=0.04563725561, Q=0.03987384769, R=0.02920076233, S=0.04840492205, T=0.04748175198, U=0.03670461521, V=0.0562644077, W=0.1313985984, X=0.08832643429, Y=0.02454148004, Z=0.05322755018, AA=0.05179628738, AB=0.05981510895, AC=0.07256074429, AD=0.04660782973, AE=0.04626941587, AF=0.04215086563, AG=0.04212472423, AH=0.05228117015, AI=0.09706298317, AJ=0.06207901876
[172] E="Adjustment for IHME misclassification of over-5 mortality due to enteric infections" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell, Report on possible IHME misclassification of enteric infection mortality"
    H  =0.69-1   <- as written in H172  fmt 0%
        values: H=-0.31
[174] C="Baseline water contamination" [note]
[175] E="Level of water contamination during trials from Kremer et al. 2022 meta-analysis" | F="arbitrary units" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell, Water quality in selected Indian states vs. chlorination RCTs (unpublished)"
    H  entered values: H=2.141414141  fmt 0.0
[176] E="Percentage of rural households using an improved source of drinking water from DHS surveys" | F="%" | G="input" | H="-" | AL="NFHS-5" [note]
    I:AJ  entered values: I=0.954, J=0.855, K=0.956, L=0.895, M=0.842, N=0.852, O=0.984, P=0.96, Q=0.982, R=0.934, S=0.935, T=0.889, U=0.961, V=0.934, W=0.991, X=0.947, Y=0.974, Z=0.982, AA=0.943, AB=0.685, AC=0.752, AD=0.926, AE=0.898, AF=0.985, AG=0.909, AH=0.844, AI=0.991, AJ=0.97  fmt 0.00%
[177] E="Current level of water contamination in program setting" | F="arbitrary units" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell, Water quality in selected Indian states vs. chlorination RCTs (unpublished)"
    I:K  entered values: I=2, J=2.5, K=2  fmt 0.0
    L:AJ  =if(L176>90%,$I$177,$J$177)   <- as written in L177  fmt 0.0
        values: L=2.5, M=2.5, N=2.5, O=2, P=2, Q=2, R=2, S=2, T=2.5, U=2, V=2, W=2, X=2, Y=2, Z=2, AA=2, AB=2.5, AC=2.5, AD=2, AE=2.5, AF=2, AG=2, AH=2.5, AI=2, AJ=2
[179] C="Increase in water chlorination during trials from Kremer et al. 2022 meta-analysis"
[180] E="Increase in water chlorination due to intervention observed in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="Water quality cost-effectiveness analysis [Nov 2022]"
    H  entered values: H=0.4680983008  fmt 0%
[181] E="Percentage of rural households using an "appropriate" water treatment method from DHS surveys" [note] | F="%" | G="input" | H="-" | AL="NFHS-5" [note]
    I:K  entered values: I=0.129, J=0.096, K=0.102  fmt 0.0%
    L:S,U:AJ  entered values: L=0.239, M=0.271, N=0.497, O=0.08, P=0.129, Q=0.492, R=0.949, S=0.207, U=0.306, V=0.773, W=0.045, X=0.335, Y=0.92, Z=0.1974, AA=0.282, AB=0.629, AC=0.625, AD=0.697, AE=0.958, AF=0.364, AG=0.903, AH=0.698, AI=0.061, AJ=0.056  fmt 0.00%
    T  entered values: T=0.31  fmt 0%
[182] E="Adjustment for self-report bias in DHS surveys" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="Water quality cost-effectiveness analysis [Nov 2022]"
    H  =0.58/(0.87)-1   <- as written in H182  fmt 0.00%
        values: H=-0.3333333333
[183] E="Percentage of rural households using a non-chlorination water treatment method, adjusted for self-report bias" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="Water quality cost-effectiveness analysis [Nov 2022]"
    H  =average(3.220135966%,2.51364366%,0.669228538%)   <- as written in H183  fmt 0.0%
        values: H=0.02134336055
[184] E="Household-level adherence to water chlorination in Pickering et al. 2019" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="Water quality cost-effectiveness analysis [Nov 2022]"
    H  entered values: H=0.656  fmt 0%
[185] E="Household-level adherence to water chlorination in ILC Kenya pilot" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="Water quality cost-effectiveness analysis [Nov 2022]"
    H  entered values: H=0.68  fmt 0%
[187] A="Outcomes"
[189] C="All-cause mortality rate among the ILC-eligible population"
[190] E="All-cause mortality rate among children under five" | F="%" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$J$4:$J$25826,'Source data'!$D$4:$D$25826="Under 5",'Source data'!$E$4:$E$25826=I1,'Source data'!$G$4:$G$25826="Rate (per 100,000)",'Source data'!$I$4:$I$25826="2019")/100000   <- Google-only formula recovered from the export wrapper, as in I190; the stored result is all the export keeps  fmt 0.00%
        values: I=0.006080777652, J=0.009130672492, K=0.008600257292, L=0.008045147769, M=0.007095514466, N=0.008681540686, O=0.005270210931, P=0.006118775479, Q=0.003241268647, R=0.001924785822, S=0.005196619973, T=0.004052648936, U=0.00506899526, V=0.0049399614, W=0.007938941643, X=0.008032472011, Y=0.003064630761, Z=0.006115144483, AA=0.004866807327, AB=0.00474121554, AC=0.006400319044, AD=0.005966386799, AE=0.006056644387, AF=0.004585784481, AG=0.00380546874, AH=0.005386894085, AI=0.01021228075, AJ=0.004864530924
[191] E="Total population 5-19" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$J$4:$J$25826,'Source data'!$D$4:$D$25826="5 to 19",'Source data'!$E$4:$E$25826=I1,'Source data'!$G$4:$G$25826="Number",'Source data'!$I$4:$I$25826="2019")*100000/filter('Source data'!$J$4:$J$25826,'Source data'!$D$4:$D$25826="5 to 19",'Source data'!$E$4:$E$25826=I1,'Source data'!$G$4:$G$25826="Rate (per 100,000)",'Source data'!$I$4:$I$25826="2019")   <- Google-only formula recovered from the export wrapper, as in I191; the stored result is all the export keeps  fmt #,##0
        values: I=12909088.26, J=27183078.53, K=25057248.12, L=12295858.62, M=11843492.47, N=10793606.56, O=9770209.319, P=18729911.53, Q=17774551.02, R=7524546.566, S=3323786.167, T=30885617.01, U=1831612.763, V=562234.6542, W=43290200.88, X=9174132.987, Y=312141.7888, Z=7987604.35, AA=16931707.85, AB=985509.3946, AC=1180051.365, AD=378208.1403, AE=643466.9609, AF=7502911.368, AG=167008.6364, AH=1035762.838, AI=78545416.88, AJ=24679705.42
[192] E="Total population 20 and above" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$J$4:$J$25826,'Source data'!$D$4:$D$25826="20 and above",'Source data'!$E$4:$E$25826=I1,'Source data'!$G$4:$G$25826="Number",'Source data'!$I$4:$I$25826="2019")*100000/filter('Source data'!$J$4:$J$25826,'Source data'!$D$4:$D$25826="20 and above",'Source data'!$E$4:$E$25826=I1,'Source data'!$G$4:$G$25826="Rate (per 100,000)",'Source data'!$I$4:$I$25826="2019")   <- Google-only formula recovered from the export wrapper, as in I192; the stored result is all the export keeps  fmt #,##0
        values: I=37659204.01, J=53410137.97, K=47858322.49, L=30611493.08, M=22611834.41, N=21895246.85, O=26346465.95, P=44777295.85, Q=56831316.58, R=25191045.17, S=7586314.896, T=85025960.01, U=5282138.167, V=982869.5043, W=66183658.85, X=19603551.7, Y=1124738.445, Z=18834747.79, AA=46072738.34, AB=2225960.604, AC=1902364.155, AD=775947.8215, AE=1128607.228, AF=21465727.72, AG=455678.8195, AH=2725294.303, AI=139114358.9, AJ=68148565.31
[193] E="Total number of deaths among people over five" | F="#" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =I170   <- as written in I193  fmt #,##0.00
        values: I=380043.1778, J=524552.7372, K=470234.4765, L=312467.5854, M=174064.6273, N=213909.1786, O=212720.4533, P=429232.5302, Q=597020.1675, R=250505.923, S=86438.14084, T=794847.843, U=53637.33212, V=6281.135135, W=572120.1168, X=221579.4326, Y=10238.2637, Z=165767.2332, AA=513158.2096, AB=18433.86621, AC=13846.76791, AD=6104.913433, AE=9088.834665, AF=208648.2514, AG=3239.292711, AH=24455.03686, AI=1539194.675, AJ=557813.9338
[194] E="All-cause mortality rate among people over five" | F="%" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =I193/sum(I191:I192)   <- as written in I194  fmt 0.00%
        values: I=0.007515444179, J=0.006508646261, K=0.006449026903, L=0.00728237873, M=0.005051893077, N=0.006543795708, O=0.005889812716, P=0.006758800267, Q=0.008002321891, R=0.007657080605, S=0.007922762616, T=0.00685736372, U=0.007539950816, V=0.004065185574, W=0.005226088841, X=0.007699696312, Y=0.007125342435, Z=0.006180190025, AA=0.008144793593, AB=0.00574000885, AC=0.004492180831, AD=0.005289504742, AE=0.005128924466, AF=0.007202556211, AG=0.005202116535, AH=0.00650217105, AI=0.007071562348, AJ=0.006009095391
[196] C="Annual years of life lived with disability (YLDs) attributed to enteric infections"
[197] E="Annual years of life lived with disability (YLDs) attributed to enteric infections among all people" | F="per 100k" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$AJ$4:$AJ$96,'Source data'!$AD$4:$AD$96="All Ages",'Source data'!$AE$4:$AE$96=I$1)   <- Google-only formula recovered from the export wrapper, as in I197; the stored result is all the export keeps  fmt 0
        values: I=201.8328263, J=230.3982463, K=211.4326085, L=248.7395384, M=205.7038163, N=171.0835661, O=160.8034174, P=185.8052705, Q=171.7897978, R=169.6437397, S=214.0661834, T=191.7734987, U=160.1494002, V=173.6196987, W=227.8487103, X=187.0510485, Y=174.271613, Z=179.4459086, AA=179.4623202, AB=180.1819927, AC=180.3285954, AD=204.4542382, AE=152.5420134, AF=172.419766, AG=184.7974973, AH=180.8666393, AI=232.5670123, AJ=175.6458816
[198] E="Annual years of life lived with disability (YLDs) attributed to enteric infections among children under five" | F="per 100k" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$AJ$4:$AJ$96,'Source data'!$AD$4:$AD$96="Under 5",'Source data'!$AE$4:$AE$96=I$1)   <- Google-only formula recovered from the export wrapper, as in I198; the stored result is all the export keeps  fmt 0
        values: I=129.9271739, J=143.6193323, K=137.8914248, L=162.0148222, M=154.5276434, N=147.5267869, O=102.4097544, P=121.8275375, Q=119.454598, R=117.9080361, S=146.3928213, T=127.0592942, U=114.4397719, V=128.6403523, W=166.2454384, X=116.7586733, Y=123.2674383, Z=116.6829731, AA=109.3256895, AB=151.8809943, AC=135.6294423, AD=147.5462493, AE=112.5025925, AF=112.26972, AG=143.2440511, AH=123.4042775, AI=170.6271909, AJ=103.0371031
[199] E="Annual years of life lived with disability (YLDs) attributed to enteric infections among children 5-14" | F="per 100k" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$AJ$4:$AJ$96,'Source data'!$AD$4:$AD$96="5 to 14",'Source data'!$AE$4:$AE$96=I$1)   <- Google-only formula recovered from the export wrapper, as in I199; the stored result is all the export keeps  fmt 0
        values: I=188.9791433, J=245.9143379, K=225.4089468, L=231.2037128, M=205.6121202, N=178.490099, O=162.6822114, P=191.8122924, Q=172.9531378, R=170.006907, S=213.6496955, T=188.6527633, U=171.2881544, V=185.5121662, W=239.8144508, X=191.6360548, Y=183.8124661, Z=184.4632445, AA=182.4345936, AB=188.595277, AC=184.8875718, AD=235.5470185, AE=169.1157254, AF=174.1456119, AG=209.0955643, AH=185.3257991, AI=245.8211598, AJ=179.8015399
[201] C="Mortality reduction among children under five due to water chlorination"
[202] E="Reduction in all-cause mortality for children under age 5 receiving water chlorination in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  =1-0.884705298860644   <- as written in H202  fmt 0%
        values: H=0.1152947011
[203] E="Study weight for Reller 2003 in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  entered values: H=0.02053813472  fmt 0%
[204] E="Study weight for Boisson 2013 in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  entered values: H=0.0129467747  fmt 0%
[205] E="Study weight for Luby 2018 in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  entered values: H=0.2860315298  fmt 0%
[206] E="Study weight for Null 2018 in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  entered values: H=0.4275814251  fmt 0%
[207] E="Study weight for Humphrey 2019 in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  entered values: H=0.2529021356  fmt 0%
[208] E="Internal validity adjustment for the effect of water chlorination on mortality among children under five" | F="%" | G="input" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  entered values: H=-0.2490627003  fmt 0%
[209] E="Maximum plausible mortality reduction among children under five from water chlorination" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    I:AJ  entered values: I=0.0905, J=0.1775, K=0.1512, L=0.1486, M=0.1463, N=0.1001, O=0.1003, P=0.1084, Q=0.0539, R=0.007, S=0.1249, T=0.1033, U=0.0858, V=0.0408, W=0.1629, X=0.0972, Y=0.0159, Z=0.1176, AA=0.0771, AB=0.0724, AC=0.0832, AD=0.0634, AE=0.0161, AF=0.0873, AG=0.0214, AH=0.0595, AI=0.1491, AJ=0.1201  fmt 0.00%
[211] C="Mortality reduction among people over five due to water chlorination"
[212] E="Reduction in all-cause mortality for children under age 5 receiving water chlorination in Kremer et al. 2022 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  =1-0.884705298860644   <- as written in H212  fmt 0%
        values: H=0.1152947011
[213] E="Internal validity adjustment for the effect of water chlorination on mortality among people over five" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    I:AJ  entered values: I=-0.505282021, J=-0.505282021, K=-0.505282021, L=-0.505282021, M=-0.505282021, N=-0.505282021, O=-0.505282021, P=-0.505282021, Q=-0.505282021, R=-0.505282021, S=-0.505282021, T=-0.505282021, U=-0.505282021, V=-0.505282021, W=-0.505282021, X=-0.505282021, Y=-0.505282021, Z=-0.505282021, AA=-0.505282021, AB=-0.505282021, AC=-0.505282021, AD=-0.505282021, AE=-0.505282021, AF=-0.505282021, AG=-0.505282021, AH=-0.505282021, AI=-0.505282021, AJ=-0.505282021  fmt 0%
[214] E="Maximum plausible mortality reduction among people over five from water chlorination" | F="%" | G="input" | H="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    I:AJ  entered values: I=0.0502, J=0.0798, K=0.0624, L=0.0886, M=0.0758, N=0.0413, O=0.0478, P=0.0484, Q=0.0217, R=0.0021, S=0.0447, T=0.0426, U=0.0289, V=0.0152, W=0.0746, X=0.0516, Y=0.0037, Z=0.0409, AA=0.0309, AB=0.0331, AC=0.0374, AD=0.0223, AE=0.0069, AF=0.0245, AG=0.0069, AH=0.0196, AI=0.0725, AJ=0.0428  fmt 0.00%
[216] C="Morbidity reduction due to water chlorination"
[217] E="Reduction in morbidity for children under age 5 receiving water chlorination in 2022 update to Clasen et al. 2015 meta-analysis" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  =1-0.73717391304348   <- as written in H217  fmt 0%
        values: H=0.262826087
[218] E="Internal validity adjustment for the effect of water chlorination on mortality among children under five" | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  entered values: H=-0.1  fmt 0%
[220] C="Long-term income increases for people under age 15"
[221] E="Units of value generated from long-term income increases per treatment year for people under age 15 receiving seasonal malaria chemoprevention (SMC)" [note] | F="UoV" | G="input" | I:AJ="-" | AL="GW's SMC CEA" | AM="GiveWell's CEA of seasonal malaria chemoprevention [2020]"
    H  entered values: H=0.126  fmt 0.00
[222] E="Ratio of units of value generated from long-term income increases among children under five receiving ILC compared to those receiving SMC" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's development effects estimation model for ILC in India"
    H  entered values: H=0.4  fmt 0%
[223] E="Internal validity adjustment for the effect of water chlorination on long-term income increases among children under five" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  =$H$208   <- as written in H223  fmt 0%
        values: H=-0.2490627003
[224] E="Internal validity adjustment for the effect of water chlorination on long-term income increases among children 5-14" [note] | F="%" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GiveWell's analysis of the effect of water chlorination"
    H  =((1+$H$208)*0.5)-1   <- as written in H224  fmt 0%
        values: H=-0.6245313502
[226] A="Value of outcomes"
[228] C="GiveWell moral weights for averting deaths at different ages"
[229] E="Value assigned to averting a death in the age bracket: Early Neonatal" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=83.6
[230] E="Value assigned to averting a death in the age bracket: Late Neonatal" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=84.5
[231] E="Value assigned to averting a death in the age bracket: Post Neonatal" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=100.7
[232] E="Value assigned to averting a death in the age bracket: 1 to 4" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=127.3
[233] E="Value assigned to averting a death in the age bracket: 5 to 9" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=134.3
[234] E="Value assigned to averting a death in the age bracket: 10 to 14" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=133.1
[235] E="Value assigned to averting a death in the age bracket: 15 to 19" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=126.3
[236] E="Value assigned to averting a death in the age bracket: 20 to 24" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=118
[237] E="Value assigned to averting a death in the age bracket: 25 to 29" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=112.7
[238] E="Value assigned to averting a death in the age bracket: 30 to 34" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=106.3
[239] E="Value assigned to averting a death in the age bracket: 35 to 39" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=99.7
[240] E="Value assigned to averting a death in the age bracket: 40 to 44" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=86.4
[241] E="Value assigned to averting a death in the age bracket: 45 to 49" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=75.7
[242] E="Value assigned to averting a death in the age bracket: 50 to 54" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=65.2
[243] E="Value assigned to averting a death in the age bracket: 55 to 59" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=54.8
[244] E="Value assigned to averting a death in the age bracket: 60 to 64" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=39.6
[245] E="Value assigned to averting a death in the age bracket: 65 to 69" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=31.4
[246] E="Value assigned to averting a death in the age bracket: 70 to 74" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=21.2
[247] E="Value assigned to averting a death in the age bracket: 75 to 79" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=16.5
[248] E="Value assigned to averting a death in the age bracket: 80 to 84" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=12.4
[249] E="Value assigned to averting a death in the age bracket: 85 and above" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=12.4
[251] C="Proportion of enteric deaths occurring at different ages"
[252] E="Proportion of enteric deaths of children under five occurring in age bracket: Early Neonatal" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="0 to 6 days (early neonatal)",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$164   <- Google-only formula recovered from the export wrapper, as in I252; the stored result is all the export keeps  fmt 0.00%
        values: I=0.07725456754, J=0.03609936723, K=0.049106039, L=0.05703766553, M=0.0874801576, N=0.04851590894, O=0.06211912475, P=0.05991277144, Q=0.05382051158, R=0.06014584819, S=0.04939922723, T=0.07161260889, U=0.05181431234, V=0.05084962655, W=0.06689348036, X=0.08020792878, Y=0.05135422393, Z=0.04780943556, AA=0.06595349224, AB=0.05037043541, AC=0.05528050522, AD=0.03249996526, AE=0.02913828893, AF=0.03883570496, AG=0.05397525983, AH=0.09870468528, AI=0.06340384884, AJ=0.06261849503
[253] E="Proportion of enteric deaths of children under five occurring in age bracket: Late Neonatal" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="7 to 27 days (late neonatal)",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$164   <- Google-only formula recovered from the export wrapper, as in I253; the stored result is all the export keeps  fmt 0.00%
        values: I=0.07429375274, J=0.06247513181, K=0.06409054747, L=0.1040617779, M=0.1109560723, N=0.08203790215, O=0.09452447885, P=0.08632203125, Q=0.07598912924, R=0.1102886084, S=0.07188693414, T=0.08948358841, U=0.08590389195, V=0.07320678764, W=0.08615772319, X=0.08725930849, Y=0.135290459, Z=0.08049923778, AA=0.08390861741, AB=0.05333103427, AC=0.08230432024, AD=0.06412069674, AE=0.03968228975, AF=0.06175273476, AG=0.06956060265, AH=0.1321989468, AI=0.09428739009, AJ=0.1055040338
[254] E="Proportion of enteric deaths of children under five occurring in age bracket: Post Neonatal" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="28 to 364 days (post neonatal)",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$164   <- Google-only formula recovered from the export wrapper, as in I254; the stored result is all the export keeps  fmt 0.00%
        values: I=0.3820241384, J=0.3899537873, K=0.4073103638, L=0.4138402444, M=0.4077969892, N=0.4397183725, O=0.5287143298, P=0.4508418855, Q=0.4230290545, R=0.4201502825, S=0.3863203534, T=0.3501538166, U=0.4131950539, V=0.4493501585, W=0.4537552428, X=0.417699829, Y=0.4437101186, Z=0.446405921, AA=0.4399076949, AB=0.3883730009, AC=0.4853183332, AD=0.3078114742, AE=0.3415254131, AF=0.4214542326, AG=0.3037606969, AH=0.4744805972, AI=0.4961644599, AJ=0.4208785113
[255] E="Proportion of enteric deaths of children under five occurring in age bracket: 1 to 4" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="1 to 4",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$164   <- Google-only formula recovered from the export wrapper, as in I255; the stored result is all the export keeps  fmt 0.00%
        values: I=0.466427541, J=0.5114717136, K=0.4794930498, L=0.4250603119, M=0.3937667808, N=0.4297278164, O=0.3146420665, P=0.4029233117, Q=0.4471613047, R=0.4094152611, S=0.4923934855, T=0.488749986, U=0.4490867419, V=0.4265934273, W=0.3931935536, X=0.4148329336, Y=0.3696451984, Z=0.4252854057, AA=0.4102301954, AB=0.5079255297, AC=0.3770968413, AD=0.5955678637, AE=0.5896540081, AF=0.4779573276, AG=0.5727034402, AH=0.2946157707, AI=0.3461443011, AJ=0.4109989601
[256] E="Proportion of enteric deaths of people over five occurring in age bracket: 5 to 9" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="5 to 9",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I256; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01439284582, J=0.05280676047, K=0.07400815448, L=0.02124541057, M=0.01959234482, N=0.05627114009, O=0.02808715889, P=0.04323189355, Q=0.02980193833, R=0.008165145763, S=0.06289183732, T=0.0321826345, U=0.03064674547, V=0.06118878924, W=0.04426800303, X=0.02675400789, Y=0.00759147277, Z=0.05463518402, AA=0.0235720744, AB=0.04212411416, AC=0.05649142455, AD=0.08084323516, AE=0.06876300757, AF=0.03850571267, AG=0.04621782734, AH=0.02073671097, AI=0.04663516579, AJ=0.02601598537
[257] E="Proportion of enteric deaths of people over five occurring in age bracket: 10 to 14" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="10 to 14",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I257; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01131916484, J=0.04218106449, K=0.05807998687, L=0.01702519821, M=0.01545844272, N=0.03519723789, O=0.02017139621, P=0.03878065634, Q=0.02385529185, R=0.005228468234, S=0.04178919217, T=0.02479289912, U=0.02347349045, V=0.04576659132, W=0.03179963904, X=0.02215351473, Y=0.005374127488, Z=0.05588915558, AA=0.01767240946, AB=0.03472648299, AC=0.05267880025, AD=0.07033085437, AE=0.06401620827, AF=0.03484836672, AG=0.0459013481, AH=0.01715101033, AI=0.04069661979, AJ=0.02135424113
[258] E="Proportion of enteric deaths of people over five occurring in age bracket: 15 to 19" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="15 to 19",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I258; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01113056947, J=0.02881449359, K=0.04951571959, L=0.01575484296, M=0.01576306112, N=0.02500164169, O=0.01805207452, P=0.0271036028, Q=0.01617957929, R=0.0039834666, S=0.02962588456, T=0.01861889947, U=0.0144131841, V=0.03464986296, W=0.02503268255, X=0.02176496969, Y=0.005106493841, Z=0.03793845415, AA=0.01429068202, AB=0.02960920232, AC=0.05393872847, AD=0.0627624284, AE=0.04764526618, AF=0.02500118722, AG=0.04140886071, AH=0.01524712875, AI=0.03103780414, AJ=0.0167009897
[259] E="Proportion of enteric deaths of people over five occurring in age bracket: 20 to 24" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="20 to 24",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I259; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01081208796, J=0.02318762503, K=0.03879552033, L=0.01486513617, M=0.01369027556, N=0.02755851859, O=0.01464921515, P=0.02346261395, Q=0.01317097069, R=0.004157715475, S=0.01744467943, T=0.01757395488, U=0.01125918795, V=0.02534249508, W=0.02076002284, X=0.01805287618, Y=0.004917223897, Z=0.03237632306, AA=0.01399665848, AB=0.02008234412, AC=0.03593485353, AD=0.04340635729, AE=0.02885573568, AF=0.02012417088, AG=0.0299808881, AH=0.01269576818, AI=0.02264647203, AJ=0.01605089523
[260] E="Proportion of enteric deaths of people over five occurring in age bracket: 25 to 29" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="25 to 29",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I260; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01020534664, J=0.017838491, K=0.02706223855, L=0.01290082147, M=0.01191139841, N=0.02094031409, O=0.01458412599, P=0.01831068632, Q=0.01126356434, R=0.004215508303, S=0.01499014214, T=0.01353934126, U=0.01015158428, V=0.01724420158, W=0.01539973229, X=0.01467244769, Y=0.004214045619, Z=0.02351996878, AA=0.01117327959, AB=0.0144637379, AC=0.02426431403, AD=0.03209601509, AE=0.01898077559, AF=0.0170547028, AG=0.02174953873, AH=0.01095020734, AI=0.01573183132, AJ=0.01374160669
[261] E="Proportion of enteric deaths of people over five occurring in age bracket: 30 to 34" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="30 to 34",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I261; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01037313629, J=0.01450605506, K=0.01914271065, L=0.01206126867, M=0.01182691249, N=0.01901184439, O=0.01608970777, P=0.01596583163, Q=0.01134563513, R=0.004393418358, S=0.02144177331, T=0.01232991187, U=0.01026374988, V=0.01411466334, W=0.01454026936, X=0.01407107131, Y=0.004517381727, Z=0.01870777069, AA=0.01076309879, AB=0.01230382181, AC=0.0185384057, AD=0.02272905066, AE=0.01468284456, AF=0.01580642465, AG=0.01694868224, AH=0.01061895954, AI=0.01507623333, AJ=0.01353971033
[262] E="Proportion of enteric deaths of people over five occurring in age bracket: 35 to 39" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="35 to 39",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I262; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01028150867, J=0.01548812882, K=0.01657998213, L=0.01270354519, M=0.01184849391, N=0.02024638387, O=0.01568325746, P=0.01582920391, Q=0.01212840193, R=0.005703276477, S=0.01705693261, T=0.01193509038, U=0.01034667868, V=0.01451645494, W=0.01564085953, X=0.01434783379, Y=0.005568482289, Z=0.01394207558, AA=0.01095646482, AB=0.01235832463, AC=0.01561330204, AD=0.01718666927, AE=0.01269017807, AF=0.01473834977, AG=0.0150713411, AH=0.01136989271, AI=0.01579606443, AJ=0.01366188679
[263] E="Proportion of enteric deaths of people over five occurring in age bracket: 40 to 44" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="40 to 44",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I263; the stored result is all the export keeps  fmt 0.00%
        values: I=0.0103437325, J=0.0141004918, K=0.01530691564, L=0.01228847986, M=0.01140898653, N=0.02301959329, O=0.01378192638, P=0.01380897311, Q=0.0122296995, R=0.005986236023, S=0.01421858891, T=0.01047320786, U=0.01159805063, V=0.01531657795, W=0.01613313461, X=0.01463213618, Y=0.006814158059, Z=0.01333834785, AA=0.009496279011, AB=0.01269828629, AC=0.01353621132, AD=0.01510876902, AE=0.01206832344, AF=0.01349406982, AG=0.01343492756, AH=0.01203905206, AI=0.01647718313, AJ=0.01408756243
[264] E="Proportion of enteric deaths of people over five occurring in age bracket: 45 to 49" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="45 to 49",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I264; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01298005554, J=0.01754705756, K=0.01639534221, L=0.0153868091, M=0.01407448656, N=0.02168816062, O=0.01489133563, P=0.01706629792, Q=0.01596025504, R=0.009787239741, S=0.02131776873, T=0.01384321643, U=0.013753877, V=0.01948781074, W=0.01865335932, X=0.01913428056, Y=0.01056491718, Z=0.01397354849, AA=0.01348854048, AB=0.01681095026, AC=0.01585163879, AD=0.01679477075, AE=0.01382903597, AF=0.01697237961, AG=0.01627598054, AH=0.01599603291, AI=0.01966951957, AJ=0.0179492817
[265] E="Proportion of enteric deaths of people over five occurring in age bracket: 50 to 54" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="50 to 54",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I265; the stored result is all the export keeps  fmt 0.00%
        values: I=0.01893905977, J=0.0259530448, K=0.02438964088, L=0.02663989496, M=0.02178696484, N=0.03686859474, O=0.0202957474, P=0.02570746326, Q=0.02439929374, R=0.01828145082, S=0.02361673829, T=0.02136923886, U=0.02023625726, V=0.02701204427, W=0.02701104985, X=0.03065124795, Y=0.01787790228, Z=0.01968896747, AA=0.01904470795, AB=0.02574752776, AC=0.02255340128, AD=0.02246538046, AE=0.01775473057, AF=0.02291446946, AG=0.02298075465, AH=0.02512942683, AI=0.02854629557, AJ=0.02803226844
[266] E="Proportion of enteric deaths of people over five occurring in age bracket: 55 to 59" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="55 to 59",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I266; the stored result is all the export keeps  fmt 0.00%
        values: I=0.02418882798, J=0.03237988181, K=0.02681501007, L=0.03479093346, M=0.03085984696, N=0.04349261513, O=0.02651405045, P=0.03481535746, Q=0.03381193881, R=0.02700349287, S=0.03422150136, T=0.02715338083, U=0.0271573759, V=0.03322539749, W=0.036297567, X=0.03817394063, Y=0.02704769659, Z=0.02614530617, AA=0.02772127223, AB=0.03454916965, AC=0.02883155543, AD=0.02845410648, AE=0.02124548064, AF=0.03046351752, AG=0.03138923014, AH=0.03197407094, AI=0.03715070577, AJ=0.03760585657
[267] E="Proportion of enteric deaths of people over five occurring in age bracket: 60 to 64" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="60 to 64",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I267; the stored result is all the export keeps  fmt 0.00%
        values: I=0.04475427194, J=0.05272939017, K=0.04725959469, L=0.06458478069, M=0.05950521656, N=0.06266902343, O=0.05046332346, P=0.05916053784, Q=0.05810956346, R=0.04868485641, S=0.05699650924, T=0.04663458773, U=0.04541373855, V=0.04829519309, W=0.06521384361, X=0.06304274543, Y=0.04982877934, Z=0.04631660555, AA=0.0441397091, AB=0.05539421504, AC=0.04472464161, AD=0.04280266719, AE=0.03448645346, AF=0.05193935275, AG=0.04974545833, AH=0.05098745249, AI=0.06061569612, AJ=0.06290155079
[268] E="Proportion of enteric deaths of people over five occurring in age bracket: 65 to 69" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="65 to 69",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I268; the stored result is all the export keeps  fmt 0.00%
        values: I=0.07171639961, J=0.07980033789, K=0.06407178294, L=0.1009966256, M=0.09320284958, N=0.08216435424, O=0.07608288937, P=0.08111606158, Q=0.08640041105, R=0.06870846503, S=0.09021712886, T=0.0718026698, U=0.06662180596, V=0.0616032982, W=0.1017147141, X=0.08538687997, Y=0.07740073397, Z=0.06476383666, AA=0.07399691892, AB=0.07519014498, AC=0.06107704783, AD=0.05434798834, AE=0.04775217829, AF=0.07588252913, AG=0.0640827482, AH=0.06911469481, AI=0.09177713694, AJ=0.08904228158
[269] E="Proportion of enteric deaths of people over five occurring in age bracket: 70 to 74" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="70 to 74",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I269; the stored result is all the export keeps  fmt 0.00%
        values: I=0.1297768108, J=0.1200182115, K=0.09801545559, L=0.127224468, M=0.1395405642, N=0.1032651701, O=0.1278804835, P=0.1116561827, Q=0.1279659433, R=0.09704611163, S=0.1059799811, T=0.1095331119, U=0.1036128977, V=0.09277549826, W=0.140715043, X=0.1291356379, Y=0.1256306395, Z=0.09727611766, AA=0.1139260269, AB=0.1117539551, AC=0.09208307658, AD=0.08189797608, AE=0.08225556057, AF=0.1025784851, AG=0.09500728998, AH=0.1124701365, AI=0.1272955017, AJ=0.1191937969
[270] E="Proportion of enteric deaths of people over five occurring in age bracket: 75 to 79" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="75 to 79",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I270; the stored result is all the export keeps  fmt 0.00%
        values: I=0.1611657764, J=0.1387306043, K=0.1104669136, L=0.140846324, M=0.159644565, N=0.1235503935, O=0.1686352857, P=0.1174106013, Q=0.1376117948, R=0.1199141895, S=0.1321440927, T=0.1356277318, U=0.1336611138, V=0.1174433421, W=0.1356673583, X=0.1515522612, Y=0.1513001748, Z=0.1013430875, AA=0.1476326773, AB=0.1291172739, AC=0.1215644831, AD=0.1069386832, AE=0.1227229575, AF=0.10712928, AG=0.1340796033, AH=0.1457425513, AI=0.1343284762, AJ=0.1339469667
[271] E="Proportion of enteric deaths of people over five occurring in age bracket: 80 to 84" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="80 to 84",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I271; the stored result is all the export keeps  fmt 0.00%
        values: I=0.2203132606, J=0.1611153803, K=0.1394509315, L=0.1730894658, M=0.1929348148, N=0.1623928948, O=0.2105203781, P=0.162803843, Q=0.189742259, R=0.2219214664, S=0.1438276115, T=0.1895839509, U=0.2050578515, V=0.1727049802, W=0.1375076754, X=0.1961741092, Y=0.2262458134, Z=0.1338904555, AA=0.2138488229, AB=0.1718797554, AC=0.167115591, AD=0.145837072, AE=0.1837786321, AF=0.1621255716, AG=0.1718099744, AH=0.2056293766, AI=0.1541346164, AJ=0.1750114705
[272] E="Proportion of enteric deaths of people over five occurring in age bracket: 85 and above" | F="UoV" | G="input" | H="-" | AL="GBD 2019"
    I:AJ  =filter('Source data'!$W$4:$W$25826,'Source data'!$Q$4:$Q$25826="85 and above",'Source data'!$R$4:$R$25826=I$1,'Source data'!$T$4:$T$25826="Number",'Source data'!$V$4:$V$25826="2019")/I$169   <- Google-only formula recovered from the export wrapper, as in I272; the stored result is all the export keeps  fmt 0.00%
        values: I=0.2273071453, J=0.1628029813, K=0.1746441002, L=0.1975959953, M=0.1769507758, N=0.1366621194, O=0.1636176441, P=0.1937701932, Q=0.1960234596, R=0.3468194923, S=0.1722196376, T=0.2430061723, U=0.262332411, V=0.1993127994, W=0.1536450462, X=0.1403000396, Y=0.2699999571, Z=0.246254795, AA=0.2342803776, AB=0.2011906936, AC=0.1752025246, AD=0.1559979762, AE=0.2084726314, AF=0.2504214302, AG=0.1839155465, AH=0.2321475274, AI=0.142384678, AJ=0.2011636492
[274] C="Value of outcomes"
[275] E="Value assigned to averting a death of a person under age 5 with ILC" | F="UoV" | G="input" | H="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    I:AJ  =sumproduct($H$229:$H$232,I252:I255)   <- as written in I275  fmt #,##0
        values: I=110.5823607, J=112.6757513, K=111.576535, L=109.3454594, M=107.8807973, N=109.9721239, O=106.4759454, P=108.9948348, Q=110.4431361, R=108.7752765, S=111.7883716, T=111.0265399, U=110.3680396, V=109.9919066, W=108.6193149, X=108.9493996, Y=107.4626996, Z=109.8909628, AA=109.1249989, AB=112.4855219, AC=108.4521493, AD=114.9476005, AE=115.2436788, AF=111.7491801, AG=113.8840528, AH=104.7073064, AI=107.2957769, AJ=108.8526308
[276] E="Value assigned to averting a death of a person over age 5 with ILC" | F="UoV" | G="input" | H="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    I:AJ  =sumproduct($H$233:$H$249,I256:I272)   <- as written in I276  fmt 0
        values: I=28.82085472, J=43.63520993, K=52.54131294, L=34.08225871, M=32.70076546, N=46.46672958, O=34.9975859, P=42.18320392, Q=34.94948614, R=23.40049782, S=45.17137174, T=34.93334514, U=32.5946509, V=45.31200666, W=41.79407297, X=37.39195284, Y=24.22354525, Z=46.66039827, AA=31.55196215, AB=40.18083484, AC=49.22457134, AD=57.25974003, AE=48.05229995, AF=39.5251489, AG=45.07056558, AH=32.03656347, AI=43.90642565, AJ=35.8424422
[277] E="Value assigned to averting a year of life lived with disability (YLD)" | F="UoV" | G="input" | I:AJ="-" | AL="GW value judgment" | AM="GW's moral weights and discount rate"
    H  entered values: H=2.3  fmt 0.0
[278] E="Value assigned to development benefits produced from receiving one year of seasonal malaria chemoprevention" | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis" | AM="2020 GiveWell cost-effectiveness analysis — version 2"
    H  =2035.6879665534/16098.070014064   <- as written in H278  fmt #,##0.00
        values: H=0.1264554052
[280] C="Counterfactual value of spending from non-philanthropic actors"
[281] E="Counterfactual value per dollar spent by GiveWell" [note] | F="UoV" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  =average.weighted(8,0.15,10,0.5,12,0.35)*0.00335   <- Google-only formula recovered from the export wrapper, as in H281; the stored result is all the export keeps  fmt 0.000
        values: H=0.03484
[282] E="Counterfactual value per dollar spent by domestic government" [note] | F="UoV" | G="input" | I:AJ="-" | AL="Evidence Action estimate"
    H  entered values: H=0.00123  fmt 0.000
[283] E="Counterfactual value per dollar spent by Evidence Action" [note] | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis"
    H  =H289*8.2   <- as written in H283  fmt 0.000
        values: H=0.0275069
[284] E="Counterfactual value per dollar spent by other philanthropic actors" [note] | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis"
    H  =H282*1.2   <- as written in H284  fmt 0.000
        values: H=0.001476
[286] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[288] C="Cost-effectiveness of GiveDirectly"
[289] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | F="UoV" | G="input" | I:AJ="-" | AL="GW analysis" | AM="GW's GiveDirectly CEA"
    H  entered values: H=0.0033545  fmt 0.000
[291] A="Adjustments"
[293] C="Supplemental charity-level adjustments"
[294] D="Risk of wastage" | I:AJ="-"
[295] E="Double treatment" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[296] E="Ineffective goods" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[297] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[298] D="Quality of monitoring and evaluation" | I:AJ="-"
[299] E="Misappropriation without monitoring results" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[300] E="False monitoring results" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[301] D="Confidence in funds being used for intended purpose" | I:AJ="-"
[302] E="Change of priorities" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[303] E="Non-funding bottlenecks" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[304] E="Within-org fungibility" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0  fmt 0%
[305] D="Probability that other philanthropic actors would replace the grantee's costs" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.075  fmt 0%
[307] C="Supplemental intervention-level adjustments"
[308] E="Treatment costs averted from prevention" | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate" | AM="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[309] E="Spillover effects on neighbouring communities" [note] | F="%" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=0.05  fmt 0%
[310] E="Average expected annual decline in mortality avertable by ILC" [note] | F="ppt" | G="input" | I:AJ="-" | AL="GW guesstimate"
    H  entered values: H=-0.025  fmt 0.0%
[311] E="Expected decline in mortality avertable by ILC during and after initial grant in Andhra Pradesh and Madhya Pradesh" [note] | F="%" | G="input" | I:AJ="-"
    H  =H310*10   <- as written in H311  fmt 0%
        values: H=-0.25
[312] E="Expected decline in mortality avertable by ILC during and after follow-up grant in Andhra Pradesh and Madhya Pradesh" [note] | F="%" | G="input" | I:AJ="-"
    H  =H310*17   <- as written in H312  fmt 0%
        values: H=-0.425
[313] E="Expected decline in mortality avertable by ILC over period during which Evidence Action's program will have an indirect impact on coverage of water treatment" [note] | F="%" | G="input" | I:AJ="-"
    H  =H310*14   <- as written in H313  fmt 0%
        values: H=-0.35
[314] E="Expected decline in mortality avertable by ILC during and after period during which Evidence Action would support ILC scale-up in additional states" [note] | F="%" | G="input" | I:AJ="-"
    H  =H310*14   <- as written in H314  fmt 0%
        values: H=-0.35
```
