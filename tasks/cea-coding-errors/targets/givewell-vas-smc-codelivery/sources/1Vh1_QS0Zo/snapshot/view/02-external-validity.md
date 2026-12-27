# External validity

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="Democratic Republic of the Congo" | G="Guinea" | H="Kenya" | I="Mali" | J="Niger" | K="Nigeria" | L="Anambra" | M="Delta" | N="Ebonyi" | O="Edo" | P="Imo" | Q="Kogi" | R="Ogun" | S="Osun" | T="Rivers" | V="Adamawa" | W="Akwa Ibom" | X="Benue" | Y="Ekiti" | Z="Nasarawa" | AA="Taraba" | AB="Angola" [note] | AC="Togo" [note] | AD="Uganda" [note] | AE="Ghana" [note] | AF="Zambia" [note] | AG="Baseline / control group in populations studied in trials included in Imdad et al. 2017" | AH="Source" | AI="Archive" | AJ="Notes"
[2] A="Changes in rates of vitamin A deficiency (GBD 2017)"
[3] B="VAD prevalence among "post-neonatal" (28-364 days of age) children, GBD 2017 data" [note]
    C:K,AE:AF  entered values: C=0.3874, D=0.3795, E=0.3397, F=0.4768, G=0.3389, H=0.6011, I=0.3945, J=0.4698, K=0.235, AE=0.4475, AF=0.4005  fmt 0%
    L:T,V:AA  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match("Vitamin A deficiency"&"28 to 364 days (post neonatal)"&L$1&"Prevalence"&"Rate (per 100,000)",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))/100000   <- as written in L3  (pattern 1 of 4 in this row)  fmt 0%
        values: L=0.02898002468, M=0.02312585539, N=0.04145442586, O=0.02290674291, P=0.02667937741, Q=0.02840846616, R=0.03538785276, S=0.01878179843, T=0.01973504219, V=0.06595465041, W=0.02727320321, X=0.0573549411, Y=0.01959949381, Z=0.04464844361, AA=0.07291738959
    AB  =30720.49/100000   <- as written in AB3  (pattern 2 of 4 in this row)  fmt 0%
        values: AB=0.3072049
    AC  =30037.16/100000   <- as written in AC3  (pattern 3 of 4 in this row)  fmt 0%
        values: AC=0.3003716
    AD  =23783.14/100000   <- as written in AD3  (pattern 4 of 4 in this row)  fmt 0%
        values: AD=0.2378314
    U  EMPTY (no value, no formula)
[4] B="VAD prevalence among one- to four-year-old children, GBD 2017 data" [note]
    C:K,AE:AF  entered values: C=0.2968, D=0.2995, E=0.2956, F=0.3094, G=0.2698, H=0.334, I=0.2944, J=0.3044, K=0.2476, AE=0.3221, AF=0.2951  fmt 0%
    L:T  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match("Vitamin A deficiency"&"1 to 4"&L$1&"Prevalence"&"Rate (per 100,000)",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))/100000   <- as written in L4  (pattern 1 of 5 in this row)  fmt 0%
        values: L=0.02627549636, M=0.02122686553, N=0.03783940995, O=0.02109041023, P=0.02376619979, Q=0.02658037631, R=0.03303219485, S=0.01723110302, T=0.01779765145
    V:AA  =index('GBD 2019 state-level Nigeria da'!$A$1:$K$2273,match("Vitamin A deficiency"&"28 to 364 days (post neonatal)"&V$1&"Prevalence"&"Rate (per 100,000)",'GBD 2019 state-level Nigeria da'!$A$1:$A$2273&'GBD 2019 state-level Nigeria da'!$C$1:$C$2273&'GBD 2019 state-level Nigeria da'!$D$1:$D$2273&'GBD 2019 state-level Nigeria da'!$E$1:$E$2273&'GBD 2019 state-level Nigeria da'!$F$1:$F$2273,0),match("Value",'GBD 2019 state-level Nigeria da'!$A$1:$K$1,0))/100000   <- as written in V4  (pattern 2 of 5 in this row)  fmt 0%
        values: V=0.06595465041, W=0.02727320321, X=0.0573549411, Y=0.01959949381, Z=0.04464844361, AA=0.07291738959
    AB  =25906.64/100000   <- as written in AB4  (pattern 3 of 5 in this row)  fmt 0%
        values: AB=0.2590664
    AC  =25899.95/100000   <- as written in AC4  (pattern 4 of 5 in this row)  fmt 0%
        values: AC=0.2589995
    AD  =23396.25/100000   <- as written in AD4  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.2339625
    U  EMPTY (no value, no formula)
[5] B="VAD prevalence among children aged 6 to 59 months" [note]
    C:K,AB:AD  =(6/54)*C3+(48/54)*C4   <- as written in C5  fmt 0%
        values: C=0.3068666667, D=0.3083888889, E=0.3005, F=0.328, G=0.2774777778, H=0.3636777778, I=0.3055222222, J=0.3227777778, K=0.2462, AB=0.2644151222, AC=0.2635964, AD=0.2343923778
    L:T,V:AA,AE:AG  entered values: L=0.1165035, M=0.1123331, N=0.2390721, O=0.11623, P=0.1637379, Q=0.1467581, R=0.1417154, S=0.1256207, T=0.1675274, V=0.233671, W=0.1549627, X=0.1844781, Y=0.1509698, Z=0.2179519, AA=0.2733775, AE=0.152, AF=0.351, AG=0.5892  fmt 0%
    U  EMPTY (no value, no formula)
[6] B="External validity adjustment, based on changes in VAD rates" | AG="-" | AH="Calculation"
    C:T,V:AF  =C5/$AG$5   <- as written in C6  fmt 0%
        values: C=0.5208191899, D=0.5234027306, E=0.5100135777, F=0.5566870333, G=0.4709398808, H=0.6172399487, I=0.5185373765, J=0.5478237912, K=0.4178547183, L=0.1977316701, M=0.1906535981, N=0.4057571283, O=0.1972674813, P=0.2778986762, Q=0.2490802783, R=0.2405217244, S=0.2132055329, T=0.2843302783, V=0.3965902919, W=0.2630052614, X=0.3130992872, Y=0.2562284453, Z=0.369911575, AA=0.4639808215, AB=0.4487697254, AC=0.4473801765, AD=0.3978146262, AE=0.2579769179, AF=0.5957230143
    U  EMPTY (no value, no formula)
[7] A="Changes in causes of child mortality (GBD 2019)"
[8] B="% of deaths in children aged 6-59 months due to measles" [note]
    C:K  ='Supplementary calculations for '!C11/'Child mortality rates'!C11   <- as written in C8  (pattern 1 of 7 in this row)  fmt 0%
        values: C=0.03110313613, D=0.05074152089, E=0.005731594337, F=0.03016837351, G=0.03479462835, H=0.01536958316, I=0.03641441441, J=0.1120774833, K=0.01389358256
    L,T  =Sheet17!D11/'Child mortality rates'!L11   <- as written in L8  (pattern 2 of 7 in this row)  fmt 0%
        values: L=0.005367645216, T=0.002804393729
    M  =Sheet17!K11/'Child mortality rates'!S11   <- as written in M8  (pattern 3 of 7 in this row)  fmt 0%
        values: M=0.004796654816
    N,V:AA  =Sheet17!E11/'Child mortality rates'!M11   <- as written in N8  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.00608805052, V=0.009068327762, W=0.003124236384, X=0.00899896874, Y=0.00323505534, Z=0.00741270715, AA=0.00861920427
    O  =Sheet17!J11/'Child mortality rates'!R11   <- as written in O8  (pattern 5 of 7 in this row)  fmt 0%
        values: O=0.004637964117
    P:S  =Sheet17!F11/'Child mortality rates'!N11   <- as written in P8  (pattern 6 of 7 in this row)  fmt 0%
        values: P=0.003242087927, Q=0.007289905909, R=0.005976623377, S=0.003656804402
    AB:AF  entered values: AB=0.03, AC=0.01, AD=0.08, AE=0.02, AF=0.01  fmt 0%
    AG  =sumproduct('Supplementary calcs for studies'!C23:T23/'Supplementary calcs for studies'!$C$14:$T$14,'Supplementary calcs for studies'!$C$4:$T$4 )   <- as written in AG8  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.1351563337
    U  EMPTY (no value, no formula)
[9] B="% of deaths in children aged 6-59 months due to diarrheal diseases" [note]
    C:K  ='Supplementary calculations for '!C20/'Child mortality rates'!C11   <- as written in C9  (pattern 1 of 7 in this row)  fmt 0%
        values: C=0.1155304274, D=0.2922870165, E=0.1031171522, F=0.1550358371, G=0.08162651548, H=0.2202048737, I=0.07925904615, J=0.2380198322, K=0.2431418402
    L,T  =Sheet17!D20/'Child mortality rates'!L11   <- as written in L9  (pattern 2 of 7 in this row)  fmt 0%
        values: L=0.110990024, T=0.1514727669
    M  =Sheet17!K20/'Child mortality rates'!S11   <- as written in M9  (pattern 3 of 7 in this row)  fmt 0%
        values: M=0.1813795139
    N,V:AA  =Sheet17!E20/'Child mortality rates'!M11   <- as written in N9  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.1598298355, V=0.176652012, W=0.09813341873, X=0.1408091307, Y=0.1539611928, Z=0.1654119909, AA=0.1999691333
    O  =Sheet17!J20/'Child mortality rates'!R11   <- as written in O9  (pattern 5 of 7 in this row)  fmt 0%
        values: O=0.1577992608
    P:S  =Sheet17!F20/'Child mortality rates'!N11   <- as written in P9  (pattern 6 of 7 in this row)  fmt 0%
        values: P=0.09735300111, Q=0.1611970033, R=0.1539573087, S=0.1260432417
    AB:AF  entered values: AB=0.19, AC=0.42, AD=0.08, AE=0.1, AF=0.18  fmt 0%
    AG  =sumproduct('Supplementary calcs for studies'!C32:T32/'Supplementary calcs for studies'!$C$14:$T$14,'Supplementary calcs for studies'!$C$4:$T$4 )   <- as written in AG9  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.2015843883
    U  EMPTY (no value, no formula)
[10] B="% of deaths in children aged 6-59 months due to all infectious diseases" [note]
    C:K  ='Supplementary calculations for '!C56/'Child mortality rates'!C11   <- as written in C10  (pattern 1 of 7 in this row)  fmt 0%
        values: C=0.7054485052, D=0.8315360864, E=0.8325398371, F=0.8207933169, G=0.7692179529, H=0.7769274901, I=0.6288427683, J=0.8424244404, K=0.8396932605
    L,T  =Sheet17!D56/'Child mortality rates'!L11   <- as written in L10  (pattern 2 of 7 in this row)  fmt 0%
        values: L=0.8918046725, T=0.8896561831
    M  =Sheet17!K56/'Child mortality rates'!S11   <- as written in M10  (pattern 3 of 7 in this row)  fmt 0%
        values: M=0.8440244359
    N,V:AA  =Sheet17!E56/'Child mortality rates'!M11   <- as written in N10  (pattern 4 of 7 in this row)  fmt 0%
        values: N=0.8499272189, V=0.8389964024, W=0.9254903074, X=0.8520891613, Y=0.879842631, Z=0.839374342, AA=0.8333086889
    O  =Sheet17!J56/'Child mortality rates'!R11   <- as written in O10  (pattern 5 of 7 in this row)  fmt 0%
        values: O=0.8631131061
    P:S  =Sheet17!F56/'Child mortality rates'!N11   <- as written in P10  (pattern 6 of 7 in this row)  fmt 0%
        values: P=0.9182104942, Q=0.8546630219, R=0.8663357588, S=0.8954700156
    AB:AF  entered values: AB=0.73, AC=0.85, AD=0.76, AE=0.76, AF=0.75  fmt 0%
    AG  =sumproduct('Supplementary calcs for studies'!C68:T68/'Supplementary calcs for studies'!$C$14:$T$14,'Supplementary calcs for studies'!$C$4:$T$4 )   <- as written in AG10  (pattern 7 of 7 in this row)  fmt 0%
        values: AG=0.7512943929
    U  EMPTY (no value, no formula)
[11] B="Change in proportion of VA-susceptible mortality, measles and diarrhea only" | AG="-"
    C:T,V:AF  =sum(C8,C9)/sum($AG$8,$AG$9)   <- as written in C11  fmt 0%
        values: C=0.4354494541, D=1.018672572, E=0.3232420064, F=0.5499905373, G=0.3457293289, H=0.6995722272, I=0.343508976, J=1.039664325, K=0.7633036519, L=0.3455408318, M=0.5528769067, N=0.4927170229, O=0.4823806991, P=0.2987315833, Q=0.5003461067, R=0.4749468113, S=0.3851629389, T=0.4581482149, V=0.5515232571, W=0.3006991686, X=0.4448766951, Y=0.4668168651, Z=0.5132277945, AA=0.6194330652, AB=0.6533216379, AC=1.276946838, AD=0.4751430094, AE=0.356357257, AF=0.5642323236
    U  EMPTY (no value, no formula)
[12] B="Change in proportion of VA-susceptible mortality, all infectious diseases" | AG="-"
    C:T,V:AF  =C10/$AG$10   <- as written in C12  fmt 0%
        values: C=0.9389774659, D=1.106804595, E=1.108140624, F=1.092505581, G=1.023856906, H=1.034118579, I=0.8370124603, J=1.121297388, K=1.117662089, L=1.187024262, M=1.12342704, N=1.131283857, O=1.14883475, P=1.222171366, Q=1.137587382, R=1.153124217, S=1.191902966, T=1.184164545, V=1.116734545, W=1.23186106, X=1.134161481, Y=1.171102352, Z=1.117237597, AA=1.109163993, AB=0.9716563931, AC=1.131380732, AD=1.011587478, AE=1.011587478, AF=0.9982771162
    U  EMPTY (no value, no formula)
[13] B="Weight on measles and diarrhea change" [note]
    C:T,V:AF  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8, Q=0.8, R=0.8, S=0.8, T=0.8, V=0.8, W=0.8, X=0.8, Y=0.8, Z=0.8, AA=0.8, AB=0.8, AC=0.8, AD=0.8, AE=0.8, AF=0.8  fmt 0%
    U  EMPTY (no value, no formula)
[14] B="Weight on change in all infectious diseases" [note]
    C:T,V:AF  =1-C13   <- as written in C14  fmt 0%
        values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, V=0.2, W=0.2, X=0.2, Y=0.2, Z=0.2, AA=0.2, AB=0.2, AC=0.2, AD=0.2, AE=0.2, AF=0.2
    U  EMPTY (no value, no formula)
[15] B="Weighted average of measles and diarrhea only estimate and all infectious diseases estimates" | AG="-"
    C:T,V:AF  =C11*C13+C12*C14   <- as written in C15  fmt 0%
        values: C=0.5361550565, D=1.036298977, E=0.4802217298, F=0.6584935459, G=0.4813548444, H=0.7664814976, I=0.4422096728, J=1.055990938, K=0.8341753393, L=0.5138375179, M=0.6669869333, N=0.6204303898, O=0.6156715093, P=0.4834195398, Q=0.6277943619, R=0.6105822925, S=0.5465109444, T=0.6033514809, V=0.6645655148, W=0.4869315469, X=0.5827336522, Y=0.6076739626, Z=0.634029755, AA=0.7173792508, AB=0.7169885889, AC=1.247833616, AD=0.5824319031, AE=0.4874033012, AF=0.6510412821
    U  EMPTY (no value, no formula)
[16] B="Adjustment for non-independence of changes in rates of VAD and child mortality" [note] | AH="GiveWell's guess"
    C:T,V:AF  entered values: C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25  fmt 0%
    U  EMPTY (no value, no formula)
[17] B="Adjustment for changes in causes of child mortality, adjusted for non-independence"
    C:T,V:AF  =ifs(C15<1,C15+C16*(1-C15),C15>=1,C15)   <- as written in C17  fmt 0%
        values: C=0.6521162924, D=1.036298977, E=0.6101662974, F=0.7438701595, G=0.6110161333, H=0.8248611232, I=0.5816572546, J=1.055990938, K=0.8756315045, L=0.6353781384, M=0.7502402, N=0.7153227924, O=0.711753632, P=0.6125646548, Q=0.7208457714, R=0.7079367194, S=0.6598832083, T=0.7025136107, V=0.7484241361, W=0.6151986602, X=0.6870502392, Y=0.7057554719, Z=0.7255223162, AA=0.7880344381, AB=0.7877414417, AC=1.247833616, AD=0.6868239273, AE=0.6155524759, AF=0.7382809616
    U  EMPTY (no value, no formula)
[18] A="External validity"
[19] B="Final external validity adjustment, including changes in VAD and changes in causes of child mortality" | AH="Calculation"
    C:T,V:AF  =C6*C17   <- as written in C19  fmt 0%
        values: C=0.3396346791, D=0.5424017142, E=0.3111930963, F=0.4141028722, G=0.287751865, H=0.5091372374, I=0.3016110268, J=0.578496959, K=0.3658867556, L=0.1256343804, M=0.1430359936, N=0.290247322, O=0.1404058463, P=0.1702309066, Q=0.1795484654, R=0.1702741605, S=0.1406907511, T=0.1997458905, V=0.2968177466, W=0.1618004844, X=0.2151149401, Y=0.1808346274, Z=0.2683791027, AA=0.3656328659, AB=0.3535145105, AC=0.5582560236, AD=0.2732286039, AE=0.1587983305, AF=0.4398109598
    U  EMPTY (no value, no formula)
```
