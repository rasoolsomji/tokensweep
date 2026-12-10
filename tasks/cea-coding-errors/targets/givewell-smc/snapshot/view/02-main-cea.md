# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Main calculations" | F="unit" | G="type" | H="All locations" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:AB  =F193   <- as written in F4
        values: F=xcash, H=-, I=13.31086766, J=16.35764776, K=8.518485599, L=10.28276323, M=11.28600674, N=12.26736198, O=12.89188529, P=8.470949855, Q=49.5320273, R=55.53456784, S=14.61278558, T=61.52736635, U=27.73213049, V=26.60101901, W=16.51671098, X=25.17766224, Y=55.98446773, Z=5.230381871, AA=8.013238575, AB=6.664536426
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AB  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=-, I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee"
    F:AB  =Inputs!F11   <- as written in F11
        values: F=%, G=input, H=-, I=0.8944838, J=0.90224903, K=0.906659, L=0.5014996177, M=0.5014996177, N=0.5014996177, O=0.5014996177, P=0.8944838, Q=0.81586554, R=0.8944838, S=0.8944838, T=0.8944838, U=0.8944838, V=0.8944838, W=0.8944838, X=0.8944838, Y=0.8944838, Z=0.91399685, AA=0.5014996177, AB=0.89331272
[12] E="Percentage of total costs covered by other philanthropic actors"
    F:AB  =Inputs!F12   <- as written in F12
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0.439374142, M=0.439374142, N=0.439374142, O=0.439374142, P=0, Q=0.08789232, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.439374142, AB=0
[13] E="Percentage of total costs covered by domestic governments"
    F:AB  =Inputs!F13   <- as written in F13
        values: F=%, G=input, H=-, I=0.1055162, J=0.09775097, K=0.093341, L=0.0591262403, M=0.0591262403, N=0.0591262403, O=0.0591262403, P=0.1055162, Q=0.09624214, R=0.1055162, S=0.1055162, T=0.1055162, U=0.1055162, V=0.1055162, W=0.1055162, X=0.1055162, Y=0.1055162, Z=0.08600315, AA=0.0591262403, AB=0.10668728
[15] C="Total costs"
[16] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:AB  =IF(I8="-",$H8/I11,I8/I11)   <- as written in I16  fmt "$"#,##0
        values: I=0.01117963232, J=11556759.45, K=0.01102950503, L=0.01994019466, M=0.01994019466, N=0.01994019466, O=0.01994019466, P=0.01117963232, Q=0.01225692165, R=0.01117963232, S=0.01117963232, T=0.01117963232, U=0.01117963232, V=0.01117963232, W=0.01117963232, X=0.01117963232, Y=0.01117963232, Z=0.01094095674, AA=0.01994019466, AB=0.01119428815
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I11   <- as written in I19  fmt "$"#,##0
        values: I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
[20] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I12   <- as written in I20  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0.008761205921, M=0.008761205921, N=0.008761205921, O=0.008761205921, P=0, Q=0.00107728928, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.008761205921, AB=0
[21] E="Total spending contributed by domestic governments" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I13   <- as written in I21  fmt "$"#,##0
        values: I=0.00117963232, J=1129684.446, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=0.000940956744, AA=0.001178988741, AB=0.001194288155
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AB  =SUM(I19:I20)   <- as written in I24  fmt "$"#,##0
        values: I=0.01, J=10427075, K=0.01, L=0.01876120592, M=0.01876120592, N=0.01876120592, O=0.01876120592, P=0.01, Q=0.01107728928, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01876120592, AB=0.01
[25] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AB  =I21   <- as written in I25  fmt "$"#,##0
        values: I=0.00117963232, J=1129684.446, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=0.000940956744, AA=0.001178988741, AB=0.001194288155
[27] C="Cost per child covered"
[28] E="Cost per seasonal malaria chemoprevention (SMC) cycle administered"
    F:AB  =Inputs!F16   <- as written in F28
        values: F=$, G=input, H=-, I=1.641799, J=1.9298367, K=2.525697, L=1.932602162, M=1.932602162, N=1.932602162, O=1.932602162, P=2.1606606, Q=0.884114, R=0.738607, S=1.517807, T=1.128167, U=1.361817, V=1.151538, W=1.808616, X=1.246252, Y=0.991878, Z=4.6399203, AA=1.932602162, AB=2.030941726
[29] E="Number of SMC cycles per year"
    F:AB  =Inputs!F17   <- as written in F29
        values: F=#, G=input, H=-, I=4.312275, J=4.666167, K=5, L=4, M=4, N=4, O=4, P=4, Q=5, R=4, S=5, T=4, U=5, V=5, W=5, X=5, Y=4, Z=5, AA=4, AB=5
[30] E="Total cost per child treated with all cycles of SMC in a year" | F="$" | G="calc" | H="-"
    I:AB  =I28*I29   <- as written in I30  fmt "$"#,##0.00
        values: I=7.079888783, J=9.004940325, K=12.628485, L=7.73040865, M=7.73040865, N=7.73040865, O=7.73040865, P=8.6426424, Q=4.42057, R=2.954428, S=7.589035, T=4.512668, U=6.809085, V=5.75769, W=9.04308, X=6.23126, Y=3.967512, Z=23.1996015, AA=7.73040865, AB=10.15470863
[31] E="Upstream costs per child treated with all cycles of SMC in a year" | F="$" | G="calc" | H="-"
    I:AB  =(I24/I16)*I30   <- as written in I31  fmt "$"#,##0.00
        values: I=6.332845822, J=8.124698673, K=11.44972958, L=7.27333865, M=7.27333865, N=7.27333865, O=7.27333865, P=7.730703616, Q=3.995124883, R=2.642687984, S=6.788268865, T=4.036508421, U=6.090616225, V=5.15016043, W=8.088888562, X=5.573761124, Y=3.54887521, Z=21.20436269, AA=7.27333865, AB=9.071330388
[33] A="Outputs"
[35] C="Total children covered"
[36] E="Total people under age 5 receiving a year of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I19/I31   <- as written in I36  fmt #,##0
        values: I=0.001579068918, J=1283379.904, K=0.0008733830724, L=0.001374884421, M=0.001374884421, N=0.001374884421, O=0.001374884421, P=0.001293543317, Q=0.002503050666, R=0.003784025984, S=0.00147312963, T=0.002477388614, U=0.00164186999, V=0.001941687086, W=0.001236263786, X=0.001794120663, Y=0.002817794204, Z=0.0004716010637, AA=0.001374884421, AB=0.001102374136
[38] A="Outcomes"
[40] C="Mortality reduction among people under age 5 (treated population)"
[41] E="Reduction in malaria incidence for children under age 5 targeted for SMC found in GiveWell's adjusted version of the Meremikwu et al. 2012 meta-analysis"
    F:AB  =Inputs!F45   <- as written in F41
        values: F=%, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[42] E="Estimated proportion of children targeted for SMC in trials that received SMC" | I:AB="-"
    F:H  =Inputs!F46   <- as written in F42
        values: F=%, G=input, H=0.8977
[43] E="Implied reduction in malaria incidence among children under age 5 receiving SMC" | F="%" | G="calc" | I:AB="-"
    H  =H41/H42   <- as written in H43  fmt 0%
        values: H=0.8354684193
[44] E="Internal validity adjustment"
    F:AB  =Inputs!F47   <- as written in F44
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[45] E="External validity adjustment"
    F:AB  =Inputs!F48   <- as written in F45
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[46] E="Adjustment for lower effectiveness outside the Sahel region of Africa"
    F:AB  =Inputs!F49   <- as written in F46
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=-0.25, M=-0.25, N=-0.25, O=-0.25, P=-0.25, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=-0.25
[47] E="Expected reduction in malaria incidence among children under age 5 receiving SMC" | F="%" | G="calc" | H="-"
    I:AB  =$H43*(1+$H44)*(1+$H45)*(1+I46)   <- as written in I47  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.5952712487, M=0.5952712487, N=0.5952712487, O=0.5952712487, P=0.5952712487, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.5952712487
[48] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence"
    F:AB  =Inputs!F50   <- as written in F48
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[49] E="Expected reduction in malaria mortality among children under age 5 receiving SMC" | F="%" | G="calc" | H="-"
    I:AB  =I47*$H48   <- as written in I49  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.5952712487, M=0.5952712487, N=0.5952712487, O=0.5952712487, P=0.5952712487, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.5952712487
[50] E="Annual malaria mortality rate among 3-59-month-olds" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F30   <- as written in F50
        values: F=%, H=-, I=0.00315503431, J=0.002932651202, K=0.002741628515, L=0.003454895225, M=0.003711160168, N=0.004094440972, O=0.004420467179, P=0.003218223424, Q=0.005189992044, R=0.003201306569, S=0.001986574157, T=0.006613189798, U=0.003276020762, V=0.003227357501, W=0.002548798932, X=0.003213931806, Y=0.005499247076, Z=0.002479145522, AA=0.001846006964, AB=0.002245966688
[51] E="Indirect malaria deaths per direct malaria death"
    F:AB  =Inputs!F52   <- as written in F51
        values: F=#, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[52] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths)" | F="%" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)   <- as written in I52  fmt 0.00%
        values: I=0.005521310042, J=0.005132139603, K=0.004797849902, L=0.006046066643, M=0.006494530294, N=0.007165271701, O=0.007735817564, P=0.005631890992, Q=0.009082486078, R=0.005602286495, S=0.003476504774, T=0.01157308215, U=0.005733036333, V=0.005647875626, W=0.004460398131, X=0.00562438066, Y=0.009623682382, Z=0.004338504664, AA=0.003230512188, AB=0.003930441704
[53] E="Relative reduction in mortality rate due to vaccine rollout"
    F:AB  =Inputs!F51   <- as written in F53
        values: F=%, G=input, H=-, I=-0.14, J=-0.06, K=-0.12, L=-0.11, M=-0.11, N=-0.11, O=-0.11, P=-0.17, Q=-0.11, R=-0.11, S=-0.11, T=-0.11, U=-0.11, V=-0.11, W=-0.11, X=-0.11, Y=-0.11, Z=-0.14, AA=-0.13, AB=-0.17
[54] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths and adjustment for malaria vaccine rollout)" | F="%" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)*(1+I53)   <- as written in I54  fmt 0.00%
        values: I=0.004748326636, J=0.004824211227, K=0.004222107914, L=0.005380999312, M=0.005780131961, N=0.006377091814, O=0.006884877632, P=0.004674469524, Q=0.008083412609, R=0.004986034981, S=0.003094089249, T=0.01030004311, U=0.005102402336, V=0.005026609308, W=0.003969754336, X=0.005005698787, Y=0.00856507732, Z=0.003731114011, AA=0.002810545603, AB=0.003262266614
[55] E="Expected number of annual malaria-attributable mortalities among the target population in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I36*I54   <- as written in I55  fmt #,##0
        values: I=7.497935004e-06, J=6191.295739, K=3.687517582e-06, L=7.398252125e-06, M=7.947013386e-06, N=8.767764187e-06, O=9.465910998e-06, P=6.046628814e-06, Q=2.023319132e-05, R=1.886728592e-05, S=4.55799455e-06, T=2.551720952e-05, U=8.377481272e-06, V=9.76010238e-06, W=4.907663526e-06, X=8.980827625e-06, Y=2.413462523e-05, Z=1.759597336e-06, AA=3.864175365e-06, AB=3.59623834e-06
[56] E="Proportion of annual malaria mortality that occurs during the SMC season"
    F:AB  =Inputs!F53   <- as written in F56
        values: F=%, G=input, H=-, I=0.7, J=0.7, K=0.7, L=0.515, M=0.515, N=0.515, O=0.515, P=0.515, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.62
[57] E="Expected number of malaria-attributable mortalities among the target population during the SMC season in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I55*I56   <- as written in I57  fmt #,##0
        values: I=5.248554503e-06, J=4333.907018, K=2.581262307e-06, L=3.810099844e-06, M=4.092711894e-06, N=4.515398556e-06, O=4.874944164e-06, P=3.114013839e-06, Q=1.416323392e-05, R=1.320710015e-05, S=3.190596185e-06, T=1.786204667e-05, U=5.86423689e-06, V=6.832071666e-06, W=3.435364468e-06, X=6.286579338e-06, Y=1.689423766e-05, Z=1.231718135e-06, AA=2.704922755e-06, AB=2.229667771e-06
[58] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AB  =I49*I57   <- as written in I58  fmt #,##0
        values: I=4.165751457e-06, J=3439.800323, K=2.048734983e-06, L=2.268042892e-06, M=2.43627372e-06, N=2.687886937e-06, O=2.9019141e-06, P=1.853682907e-06, Q=1.124128792e-05, R=1.048240933e-05, S=2.532360233e-06, T=1.41770171e-05, U=4.654415489e-06, V=5.42258111e-06, W=2.726631596e-06, X=4.989626577e-06, Y=1.340887193e-05, Z=9.776085234e-07, AA=2.146883662e-06, AB=1.327257118e-06
[60] C="Mortality reduction among people age 5 and older (untreated population)"
[61] E="Reduction in malaria incidence among the SMC-eligible population found in Cisse et al. 2016"
    F:AB  =Inputs!F56   <- as written in F61
        values: F=%, G=input, H=0.6, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[62] E="Reduction in malaria incidence among the population too old to be eligible for SMC found in Cisse et al. 2016"
    F:AB  =Inputs!F57   <- as written in F62
        values: F=%, G=input, H=0.26, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[63] E="Implied proportion of the protective effect of SMC received by the population too old to be eligible for SMC" | F="%" | G="calc" | I:AB="-"
    H  =H62/H61   <- as written in H63  fmt 0%
        values: H=0.4333333333
[64] E="Adjustment for differences in program coverage and transmission intensity in the populations studied by the Cisse et al. 2016 trial and the populations targeted by grantee programs"
    F:AB  =Inputs!F58   <- as written in F64
        values: F=%, G=input, H=-0.6912579, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[65] E="Expected proportion of the protective effect of SMC received by the population too old to be eligible for SMC" | F="%" | G="calc" | I:AB="-"
    H  =H63*(1+H64)   <- as written in H65  fmt 0%
        values: H=0.1337882433
[66] E="Expected reduction in malaria incidence among people age 5 and older" | F="%" | G="calc" | H="-"
    I:AB  =I49*$H65   <- as written in I66  fmt 0%
        values: I=0.1061870596, J=0.1061870596, K=0.1061870596, L=0.07964029468, M=0.07964029468, N=0.07964029468, O=0.07964029468, P=0.07964029468, Q=0.1061870596, R=0.1061870596, S=0.1061870596, T=0.1061870596, U=0.1061870596, V=0.1061870596, W=0.1061870596, X=0.1061870596, Y=0.1061870596, Z=0.1061870596, AA=0.1061870596, AB=0.07964029468
[67] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | G="feed"
    F,H:AB  =F48   <- as written in F67
        values: F=%, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[68] E="Expected reduction in malaria mortality among people age 5 and older" | F="%" | G="calc" | H="-"
    I:AB  =I66*$H67   <- as written in I68  fmt 0%
        values: I=0.1061870596, J=0.1061870596, K=0.1061870596, L=0.07964029468, M=0.07964029468, N=0.07964029468, O=0.07964029468, P=0.07964029468, Q=0.1061870596, R=0.1061870596, S=0.1061870596, T=0.1061870596, U=0.1061870596, V=0.1061870596, W=0.1061870596, X=0.1061870596, Y=0.1061870596, Z=0.1061870596, AA=0.1061870596, AB=0.07964029468
[69] E="Malaria mortalities among people age 5 and older per malaria mortality among 3-59-month-olds" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F35   <- as written in F69
        values: F=#, H=-, I=0.8140779626, J=0.6528604885, K=1.242231194, L=0.3510949182, M=0.3509261277, N=0.3509727626, O=0.3512156338, P=1.761848739, Q=0.3266375172, R=1.056223916, S=1.315851519, T=0.6158640821, U=1.913091789, V=1.085048929, W=2.286436034, X=1.22226642, Y=0.3819963539, Z=0.4323144105, AA=1.701251157, AB=0.394379845
[70] E="Expected number of malaria-attributable mortalities among the target population during the SMC season in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I57*I69   <- as written in I70  fmt #,##0
        values: I=4.272732556e-06, J=2829.436652, K=3.206524557e-06, L=1.337706693e-06, M=1.436239537e-06, N=1.584781906e-06, O=1.712156604e-06, P=5.486421357e-06, Q=4.626243563e-06, R=1.394965503e-05, S=4.198350835e-06, T=1.100059297e-05, U=1.121882344e-05, V=7.413132045e-06, W=7.854741109e-06, X=7.683874823e-06, Y=6.45353719e-06, Z=5.324894996e-07, AA=4.601752967e-06, AB=8.793360299e-07
[71] E="Total deaths averted among people age 5 and older" | F="#" | G="calc" | H="-"
    I:AB  =I68*I70   <- as written in I71  fmt #,##0
        values: I=4.537089065e-07, J=300.4495584, K=3.404914142e-07, L=1.065353552e-07, M=1.143825399e-07, N=1.26212498e-07, O=1.363566565e-07, P=4.369402136e-07, Q=4.912472008e-07, R=1.48127285e-06, S=4.458105302e-07, T=1.168120621e-06, U=1.191293873e-06, V=7.87178694e-07, W=8.34071862e-07, X=8.159280735e-07, Y=6.85282138e-07, Z=5.654349421e-08, AA=4.886466164e-07, AB=7.003058054e-08
[73] C="Malaria incidence reduction among people under age 15"
[74] E="Adjusted malaria incidence among people under 5" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F43   <- as written in F74
        values: F=%, H=-, I=0.728, J=0.45928, K=0.78599, L=0.76062, M=0.91107, N=0.96207, O=0.93495, P=0.8227, Q=0.87922405, R=0.630293365, S=0.5008935852, T=0.93809308, U=0.85740825, V=0.684172843, W=0.89148589, X=0.739191865, Y=0.663348197, Z=0.46489, AA=0.6333756905, AB=0.90318
[75] E="Adjusted malaria incidence among people age 5 to 14" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F44   <- as written in F75
        values: F=%, H=-, I=0.30179, J=0.20919, K=0.32926, L=0.31197, M=0.37367, N=0.39459, O=0.38347, P=0.3458, Q=0.371553341, R=0.276045965, S=0.2120721375, T=0.3865763085, U=0.3514025775, V=0.288584141, W=0.364023565, X=0.314974913, Y=0.2857283175, Z=0.19498, AA=0.2697999336, AB=0.38439
[76] E="Expected reduction in malaria incidence among people under 5" | F="ppt" | G="calc" | H="-"
    I:AB  =I47*I56*I74   <- as written in I76  fmt 0%
        values: I=0.4044669711, J=0.2551697672, K=0.4366854322, L=0.2331792369, M=0.2793018949, N=0.2949366943, O=0.2866226598, P=0.252210773, Q=0.4884850116, R=0.3501824839, S=0.2782897133, T=0.5211918499, U=0.4763644477, V=0.3801171944, W=0.4952975244, X=0.4106850202, Y=0.3685473023, Z=0.2582866074, AA=0.3518949823, AB=0.3333349936
[77] E="Expected reduction in malaria incidence among people age 5 to 14" | F="ppt" | G="calc" | H="-"
    I:AB  =I66*I56*I75   <- as written in I77  fmt 0%
        values: I=0.0224323349, J=0.01554928969, K=0.02447420586, L=0.01279537211, M=0.01532598229, N=0.0161840109, O=0.01572792686, P=0.01418290116, Q=0.02761790973, R=0.02051875653, S=0.01576352169, T=0.02873458105, U=0.0261200845, V=0.02145073096, W=0.02705821439, X=0.02341238189, Y=0.02123845491, Z=0.01449304701, AA=0.02005448313, AB=0.01898001838
[78] E="National population under 5"
    F:AB  =Inputs!F61   <- as written in F78
        values: F=#, G=input, H=-, I=4106465, J=3635515, K=4354391, L=13560740, M=13560740, N=13560740, O=13560740, P=5179217, Q=37117842, R=37117842, S=37117842, T=37117842, U=37117842, V=37117842, W=37117842, X=37117842, Y=37117842, Z=1562334, AA=1172510, AB=7317718
[79] E="National population age 5 to 14"
    F:AB  =Inputs!F62   <- as written in F79
        values: F=#, G=input, H=-, I=6265702, J=5379382, K=7217393, L=24438179, M=24438179, N=24438179, O=24438179, P=9086792, Q=64471220, R=64471220, S=64471220, T=64471220, U=64471220, V=64471220, W=64471220, X=64471220, Y=64471220, Z=2732617, AA=2136532, AB=12517987
[80] E="Number of 5-14-year-olds exposed to spillover effects per person targeted to receive SMC" | F="#" | G="calc" | H="-"
    I:AB  =I79/I78   <- as written in I80  fmt #,##0.0
        values: I=1.525814052, J=1.479675369, K=1.657497685, L=1.802127244, M=1.802127244, N=1.802127244, O=1.802127244, P=1.754472153, Q=1.736933413, R=1.736933413, S=1.736933413, T=1.736933413, U=1.736933413, V=1.736933413, W=1.736933413, X=1.736933413, Y=1.736933413, Z=1.7490607, AA=1.822186591, AB=1.710640804
[81] E="Total 5-14-year-olds exposed to spillover effects from SMC" | F="#" | G="calc" | H="-"
    I:AB  =I36*I80   <- as written in I81  fmt #,##0
        values: I=0.002409365544, J=1898985.633, K=0.00144763042, L=0.002477716672, M=0.002477716672, N=0.002477716672, O=0.002477716672, P=0.002269485729, Q=0.004347632337, R=0.006572601168, S=0.002558728076, T=0.004303059061, U=0.002851818846, V=0.003372581178, W=0.002147307878, X=0.003116268126, Y=0.004894320906, Z=0.0008248588866, AA=0.002505295957, AB=0.001885766178
[82] E="Malaria cases averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AB  =I36*I76   <- as written in I82  fmt #,##0
        values: I=0.0006386812225, J=327479.7512, K=0.0003813936645, L=0.0003205945001, M=0.0003840078242, N=0.0004055038662, O=0.0003940730297, P=0.00032624556, Q=0.001222702734, R=0.001325099618, S=0.0004099568223, T=0.001291194754, U=0.0007821284909, V=0.0007380686477, W=0.0006123183928, X=0.0007368184806, Y=0.001038490452, Z=0.0001218082388, AA=0.0004838149291, AB=0.0003674598756
[83] E="Malaria cases averted among people age 5 to 14" | F="#" | G="calc" | H="-"
    I:AB  =I77*I81   <- as written in I83  fmt #,##0
        values: I=5.404769476e-05, J=29527.87773, K=3.542960492e-05, L=3.17033068e-05, M=3.797344184e-05, N=4.009939363e-05, O=3.89693466e-05, P=3.218789177e-05, Q=0.0001200725174, R=0.0001348616031, S=4.033456552e-05, T=0.0001236465993, U=7.448974923e-05, V=7.23443315e-05, W=5.810231692e-05, X=7.295925946e-05, Y=0.0001039478139, Z=1.195471862e-05, AA=5.024241551e-05, AB=3.579187672e-05
[85] C="Long-term income increases for people under age 15"
[86] E="Increase in annual income per malaria case averted among people under age 15"
    F:AB  =Inputs!F65   <- as written in F86
        values: F=%, G=input, H=0.0064543, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[87] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AB="-"
    H  =(ln(1+H86)-ln(1))   <- as written in H87  fmt 0.000
        values: H=0.006433560199
[88] E="Average number of years between receiving SMC and the beginning of long-term benefits"
    F:AB  =Inputs!F66   <- as written in F88
        values: F=#, G=input, H=12.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[89] E="Discount rate for future benefits"
    F:AB  =Inputs!F67   <- as written in F89
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[90] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AB="-"
    H  =H87/(1+H89)^H88   <- as written in H90  fmt 0.000
        values: H=0.003940348441
[91] E="Expected number of years the long-term benefits of receiving SMC will last"
    F:AB  =Inputs!F68   <- as written in F91
        values: F=#, G=input, H=40, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[92] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AB="-"
    H  =pv(H89,H91,-H90,,1)   <- as written in H92  fmt #,##0.00
        values: H=0.08111004275
[93] E="Multiplier for resource sharing within households"
    F:AB  =Inputs!F69   <- as written in F93
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[94] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AB="-"
    H  =H92*H93   <- as written in H94  fmt 0.00
        values: H=0.1622200855
[95] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:AB  =I82*$H94   <- as written in I95  fmt #,##0
        values: I=0.0001036069225, J=53123.79324, K=6.186971285e-05, L=5.200686722e-05, M=6.229378206e-05, N=6.578087184e-05, O=6.392656057e-05, P=5.292358263e-05, Q=0.000198346942, R=0.0002149577733, S=6.650323076e-05, T=0.0002094577234, U=0.0001268769507, V=0.0001197295591, W=9.933034203e-05, X=0.0001195267569, Y=0.00016846401, Z=1.975974291e-05, AA=7.848449916e-05, AB=5.960937244e-05
[96] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:AB  =I83*$H94   <- as written in I96  fmt #,##0
        values: I=8.767621665e-06, J=4790.014849, K=5.747393539e-06, L=5.142913139e-06, M=6.160054982e-06, N=6.504927062e-06, O=6.321610736e-06, P=5.221522554e-06, Q=1.947817404e-05, R=2.187726079e-05, S=6.543076666e-06, T=2.005796191e-05, U=1.208373349e-05, V=1.173570364e-05, W=9.425362817e-06, X=1.183545731e-05, Y=1.686242325e-05, Z=1.939295477e-06, AA=8.150328939e-06, AB=5.806161301e-06
[97] E="Total present value of units of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:AB  =SUM(I95:I96)   <- as written in I97  fmt #,##0
        values: I=0.0001123745442, J=57913.80809, K=6.761710639e-05, L=5.714978035e-05, M=6.845383705e-05, N=7.228579891e-05, O=7.024817131e-05, P=5.814510518e-05, Q=0.000217825116, R=0.0002368350341, S=7.304630743e-05, T=0.0002295156854, U=0.0001389606841, V=0.0001314652628, W=0.0001087557048, X=0.0001313622142, Y=0.0001853264332, Z=2.169903839e-05, AA=8.66348281e-05, AB=6.541553374e-05
[99] A="Value of outcomes"
[101] C="Units of value from mortality reduction among people under age 5"
[102] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:AB  =Inputs!F74   <- as written in F102
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[103] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I58*$H102   <- as written in I103  fmt #,##0
        values: I=0.0004842795212, J=399885.7998, K=0.0002381708094, L=0.0002636659285, M=0.000283223203, N=0.0003124738987, O=0.0003373551171, P=0.0002154954945, Q=0.001306829173, R=0.001218607548, S=0.0002943935119, T=0.001648115381, U=0.0005410879952, V=0.0006303892612, W=0.0003169780668, X=0.0005800571624, Y=0.001558816494, Z=0.0001136495522, AA=0.0002495808505, AB=0.0001542971174
[105] C="Units of value from mortality reduction among people age 5 and older"
[106] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:AB  =Inputs!F75   <- as written in F106
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[107] E="Units of value from 5-and-over deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I71*$H106   <- as written in I107  fmt #,##0
        values: I=3.320759006e-05, J=21990.32381, K=2.492104329e-05, L=7.7974718e-06, M=8.371818233e-06, N=9.237669424e-06, O=9.980134587e-06, P=3.198026595e-05, Q=3.595507038e-05, R=0.0001084164337, S=3.262949684e-05, T=8.549638365e-05, U=8.719246638e-05, V=5.761471067e-05, W=6.104688728e-05, X=5.9718918e-05, Y=5.015675907e-05, Z=4.138497502e-06, AA=3.576472996e-05, AB=5.125636232e-06
[109] C="Units of value from long-term income increases for people under age 15"
[110] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:AB  =Inputs!F77   <- as written in F110
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[111] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I97*$H110   <- as written in I111  fmt #,##0
        values: I=0.0001621221976, J=83551.96372, K=9.755086407e-05, L=8.244970471e-05, M=9.875801124e-05, N=0.0001042863636, O=0.0001013466884, P=8.38856549e-05, Q=0.0003142552147, R=0.0003416807293, S=0.0001053835455, T=0.0003311211411, U=0.0002004778899, V=0.0001896642826, W=0.000156901316, X=0.000189515615, Y=0.0002673695262, Z=3.130509508e-05, AA=0.0001249876369, AB=9.437466612e-05
[112] E="Units of value generated from long-term income increases per year of SMC treatment" | F="UoV" | G="calc" | H="-"
    I:AB  =I111/I36   <- as written in I112  fmt #,##0.00
        values: I=0.1026694882, J=0.06510306379, K=0.1116931014, L=0.05996846239, M=0.07183004601, N=0.07585100391, O=0.07371287857, P=0.06484951357, Q=0.1255488828, R=0.09029555577, S=0.07153718407, T=0.1336573274, U=0.1221033889, V=0.09768014835, W=0.1269157261, X=0.1056314767, Y=0.09488610834, Z=0.06638045901, AA=0.090907741, AB=0.08561037766
[114] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[116] C="Summary of outcomes"
[117] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AB  =F58   <- as written in F117
        values: F=#, H=-, I=4.165751457e-06, J=3439.800323, K=2.048734983e-06, L=2.268042892e-06, M=2.43627372e-06, N=2.687886937e-06, O=2.9019141e-06, P=1.853682907e-06, Q=1.124128792e-05, R=1.048240933e-05, S=2.532360233e-06, T=1.41770171e-05, U=4.654415489e-06, V=5.42258111e-06, W=2.726631596e-06, X=4.989626577e-06, Y=1.340887193e-05, Z=9.776085234e-07, AA=2.146883662e-06, AB=1.327257118e-06
[118] E="Total deaths averted among people age 5 and older" | G="feed"
    F,H:AB  =F71   <- as written in F118
        values: F=#, H=-, I=4.537089065e-07, J=300.4495584, K=3.404914142e-07, L=1.065353552e-07, M=1.143825399e-07, N=1.26212498e-07, O=1.363566565e-07, P=4.369402136e-07, Q=4.912472008e-07, R=1.48127285e-06, S=4.458105302e-07, T=1.168120621e-06, U=1.191293873e-06, V=7.87178694e-07, W=8.34071862e-07, X=8.159280735e-07, Y=6.85282138e-07, Z=5.654349421e-08, AA=4.886466164e-07, AB=7.003058054e-08
[119] E="Total malaria cases averted among people under age 15" | F="#" | G="calc" | H="-"
    I:AB  =SUM(I82:I83)   <- as written in I119  fmt #,##0
        values: I=0.0006927289173, J=357007.6289, K=0.0004168232694, L=0.0003522978069, M=0.000421981266, N=0.0004456032598, O=0.0004330423763, P=0.0003584334517, Q=0.001342775251, R=0.001459961221, S=0.0004502913878, T=0.001414841354, U=0.0008566182401, V=0.0008104129792, W=0.0006704207097, X=0.0008097777401, Y=0.001142438266, Z=0.0001337629574, AA=0.0005340573446, AB=0.0004032517523
[121] C="Value of individual outcomes"
[122] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:AB  =Inputs!F74   <- as written in F122
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[123] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:AB  =Inputs!F75   <- as written in F123
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[124] E="Value of increased income through averting a case of malaria in a person under age 15" | F="UoV" | G="calc"
    H  =H94*H110   <- as written in H124  (pattern 1 of 2 in this row)  fmt 0.00
        values: H=0.2340341129
    I:AB  =I110   <- as written in I124  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[126] C="Total value of outcomes"
[127] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I117*$H122   <- as written in I127  fmt #,##0
        values: I=0.0004842795212, J=399885.7998, K=0.0002381708094, L=0.0002636659285, M=0.000283223203, N=0.0003124738987, O=0.0003373551171, P=0.0002154954945, Q=0.001306829173, R=0.001218607548, S=0.0002943935119, T=0.001648115381, U=0.0005410879952, V=0.0006303892612, W=0.0003169780668, X=0.0005800571624, Y=0.001558816494, Z=0.0001136495522, AA=0.0002495808505, AB=0.0001542971174
[128] E="Units of value from over-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I118*$H123   <- as written in I128  fmt #,##0
        values: I=3.320759006e-05, J=21990.32381, K=2.492104329e-05, L=7.7974718e-06, M=8.371818233e-06, N=9.237669424e-06, O=9.980134587e-06, P=3.198026595e-05, Q=3.595507038e-05, R=0.0001084164337, S=3.262949684e-05, T=8.549638365e-05, U=8.719246638e-05, V=5.761471067e-05, W=6.104688728e-05, X=5.9718918e-05, Y=5.015675907e-05, Z=4.138497502e-06, AA=3.576472996e-05, AB=5.125636232e-06
[129] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I119*$H124   <- as written in I129  fmt #,##0
        values: I=0.0001621221976, J=83551.96372, K=9.755086407e-05, L=8.244970471e-05, M=9.875801124e-05, N=0.0001042863636, O=0.0001013466884, P=8.38856549e-05, Q=0.0003142552147, R=0.0003416807293, S=0.0001053835455, T=0.0003311211411, U=0.0002004778899, V=0.0001896642826, W=0.000156901316, X=0.000189515615, Y=0.0002673695262, Z=3.130509508e-05, AA=0.0001249876369, AB=9.437466612e-05
[131] C="Initial cost-effectiveness (before final adjustments)"
[132] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F132
        values: F=$, H=-, I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
[133] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I127:I129)   <- as written in I133  fmt #,##0
        values: I=0.0006796093089, J=505428.0874, K=0.0003606427168, L=0.000353913105, M=0.0003903530324, N=0.0004259979318, O=0.0004486819401, P=0.0003313614154, Q=0.001657039458, R=0.001668704711, S=0.0004324065542, T=0.002064732906, U=0.0008287583514, V=0.0008776682545, W=0.0005349262701, X=0.0008292916954, Y=0.001876342779, Z=0.0001490931448, AA=0.0004103332173, AB=0.0002537974198
[134] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I133/I132   <- as written in I134  fmt #,##0.000
        values: I=0.06796093089, J=0.0484726625, K=0.03606427168, L=0.0353913105, M=0.03903530324, N=0.04259979318, O=0.04486819401, P=0.03313614154, Q=0.1657039458, R=0.1668704711, S=0.04324065542, T=0.2064732906, U=0.08287583514, V=0.08776682545, W=0.05349262701, X=0.08292916954, Y=0.1876342779, Z=0.01490931448, AA=0.04103332173, AB=0.02537974198
[135] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note]
    F:AB  =Inputs!F82   <- as written in F135
        values: F=UoV, G=input, H=0.0033545, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[136] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AB  =I134/$H135   <- as written in I136  fmt 0.0
        values: I=20.25963061, J=14.45004099, K=10.75101257, L=10.55039812, M=11.63669794, N=12.69929741, O=13.37552363, P=9.878116423, Q=49.39750956, R=49.74525894, S=12.89034295, T=61.55113746, U=24.70586828, V=26.16390683, W=15.94652765, X=24.72176764, Y=55.93509551, Z=4.444571315, AA=12.23232128, AB=7.56587926
[138] C="Proportion of impact attributed to different outcomes"
[139] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AB  =I127/I133   <- as written in I139  fmt 0%
        values: I=0.7125851793, J=0.7911823855, K=0.6604065418, L=0.7450018798, M=0.7255565589, N=0.7335103657, O=0.7518803121, P=0.6503336977, Q=0.7886530201, R=0.7302715334, S=0.6808257392, T=0.7982220734, U=0.6528899458, V=0.7182546001, W=0.5925640308, X=0.6994609564, Y=0.830773839, Z=0.7622721512, AA=0.6082394502, AB=0.6079538459
[140] E="Proportion of total units of value attributed to mortality reduction among people over age 5" | F="%" | G="calc" | H="-"
    I:AB  =I128/I133   <- as written in I140  fmt 0%
        values: I=0.04886276516, J=0.04350831376, K=0.06910175121, L=0.02203216465, M=0.02144678672, N=0.02168477529, O=0.02224322776, P=0.09651173753, Q=0.02169837912, R=0.06497041263, S=0.07546022723, T=0.04140796294, U=0.1052085523, V=0.06564520293, W=0.1141220589, X=0.07201195711, Y=0.02673112804, Z=0.02775779872, AA=0.08716021139, AB=0.02019577755
[141] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:AB  =I129/I133   <- as written in I141  fmt 0%
        values: I=0.2385520556, J=0.1653093008, K=0.270491707, L=0.2329659556, M=0.2529966544, N=0.244804859, O=0.2258764602, P=0.2531545648, Q=0.1896486008, R=0.2047580539, S=0.2437140336, T=0.1603699636, U=0.2419015019, V=0.2161001969, W=0.2933139104, X=0.2285270865, Y=0.142495033, Z=0.2099700501, AA=0.3046003384, AB=0.3718503766
[143] C="Cost per life saved (before final adjustments)"
[144] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F144
        values: F=$, H=-, I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
[145] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AB  =SUM(I117:I118)   <- as written in I145  fmt #,##0
        values: I=4.619460364e-06, J=3740.249881, K=2.389226397e-06, L=2.374578247e-06, M=2.55065626e-06, N=2.814099435e-06, O=3.038270756e-06, P=2.29062312e-06, Q=1.173253512e-05, R=1.196368218e-05, S=2.978170764e-06, T=1.534513772e-05, U=5.845709362e-06, V=6.209759804e-06, W=3.560703458e-06, X=5.80555465e-06, Y=1.409415407e-05, Z=1.034152018e-06, AA=2.635530278e-06, AB=1.397287699e-06
[146] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AB  =I144/I145   <- as written in I146  fmt "$"#,##0
        values: I=2164.755017, J=2787.801706, K=4185.455181, L=4211.274154, M=3920.559645, N=3553.534703, O=3291.345901, P=4365.624319, Q=852.3307106, R=835.8630605, S=3357.765821, T=651.6722223, U=1710.656377, V=1610.368245, W=2808.433816, X=1722.488307, Y=709.5140261, Z=9669.758246, AA=3794.302833, AB=7156.722275
[148] A="Adjustments"
[150] C="Supplemental grantee-level adjustments"
[151] D="Risk of wastage"
[152] E="Double treatment"
    F:J,L:AB  =Inputs!F88   <- as written in F152
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[153] E="Ineffective goods"
    F:J,L:AB  =Inputs!F89   <- as written in F153
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[154] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:J,L:AB  =Inputs!F90   <- as written in F154
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[155] D="Quality of monitoring and evaluation"
[156] E="Incomplete or unrepresentative monitoring results"
    F:J,L:AB  =Inputs!F92   <- as written in F156
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[157] E="Biased monitoring results"
    F:J,L:AB  =Inputs!F93   <- as written in F157
        values: F=%, G=input, H=-0.02, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[158] D="Confidence in funds being used for intended purpose"
[159] E="Change of priorities"
    F:J,L:AB  =Inputs!F95   <- as written in F159
        values: F=%, G=input, H=-0.01, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[160] E="Non-funding bottlenecks"
    F:J,L:AB  =Inputs!F96   <- as written in F160
        values: F=%, G=input, H=0, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[161] E="Within-org fungibility"
    F:J,L:AB  =Inputs!F97   <- as written in F161
        values: F=%, G=input, H=-0.05, I=-, J=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
    K  EMPTY (no value, no formula)
[163] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | I:J="-" | L:AB="-"
    H  =SUM(H152:H154,H156:H157,H159:H161)   <- as written in H163  fmt 0%
        values: H=-0.08
[165] C="Supplemental intervention-level adjustments"
[166] D="Adjustments not affecting cost per life saved"
[167] E="Malaria morbidity"
    F:AB  =Inputs!F100   <- as written in F167
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[168] E="Short-term anemia effects"
    F:AB  =Inputs!F101   <- as written in F168
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[169] E="Investment of income increases"
    F:AB  =Inputs!F102   <- as written in F169
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[170] E="Treatment costs averted from prevention"
    F:AB  =Inputs!F103   <- as written in F170
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[171] E="Serious adverse events due to side effects of treatment"
    F:AB  =Inputs!F104   <- as written in F171
        values: F=%, G=input, H=-0.006, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[172] E="Failure to ingest first day of treatment of SMC"
    F:AB  =Inputs!F105   <- as written in F172
        values: F=%, G=input, H=-0.035, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[173] D="Adjustments affecting cost per life saved"
[174] E="Rebound effects / decreased immunity development"
    F:AB  =Inputs!F106   <- as written in F174
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[175] E="Drug resistance"
    F:AB  =Inputs!F107   <- as written in F175
        values: F=%, G=input, H=-, I=-0.04, J=-0.04, K=-0.04, L=-0.2, M=-0.2, N=-0.2, O=-0.2, P=-0.2, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.04, AA=-0.04, AB=-0.2
[176] E="Subnational adjustments"
    F:AB  =Inputs!F108   <- as written in F176
        values: F=%, G=input, H=0.032, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[177] E="Marginal funding goes to lower priority areas"
    F:AB  =Inputs!F109   <- as written in F177
        values: F=%, G=input, H=-, I=-0.15, J=0, K=-0.2, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=-0.05, AB=0
[179] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:AB  =SUM($H167:$H178,I167:I178)   <- as written in I179  fmt 0%
        values: I=0.191, J=0.341, K=0.141, L=0.181, M=0.181, N=0.181, O=0.181, P=0.181, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.181
[181] C="Leverage and funging adjustment"
[182] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:AB  =LeverageFunging!F111   <- as written in F182
        values: F=%, H=-, I=-0.004005444451, J=-0.008245493135, K=-0.008251293564, L=-0.01317914293, M=-0.011948854, N=-0.01094904704, O=-0.01039549618, P=-0.01076994069, Q=-0.002334426295, R=-0.002607870542, S=-0.01006406082, T=-0.001873480249, U=-0.005250946615, V=-0.00440740143, W=-0.007231344834, X=-0.004664506279, Y=-0.002061582971, Z=-0.02198909007, AA=-0.00428173624, AB=-0.01314099958
[183] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:AB  =LeverageFunging!F112   <- as written in F183
        values: F=%, H=-, I=-0.3963757375, J=-0.07419303839, K=-0.2369353924, L=-0.08979850922, M=-0.09541839115, N=-0.09998544608, O=-0.1025140314, P=-0.1999697825, Q=-0.1849016011, R=-0.09250357399, S=-0.07107046302, T=-0.1878828672, U=-0.0849059483, V=-0.1714941919, W=-0.1532297361, X=-0.1698313115, Y=-0.1866662728, Z=-0.0241459097, AA=-0.444167965, AB=-0.1761354018
[185] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H:AB  =LeverageFunging!H113   <- as written in H185
        values: H=-, I=-0.4003811819, J=-0.08243853153, K=-0.2451866859, L=-0.1029776521, M=-0.1073672452, N=-0.1109344931, O=-0.1129095276, P=-0.2107397232, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.1892764014
[187] A="Cost-effectiveness (after final adustments)"
[189] C="Cost-effectiveness after all adjustments"
[190] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F108   <- as written in F190  (pattern 1 of 2 in this row)
        values: F=UOV, H=-
    I:AB  =I133*(1+$H163)*(1+I179)*(1+I185)   <- as written in I190  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0.0004465130556, J=572151.638, K=0.0002857525994, L=0.0003449352927, M=0.0003785890961, N=0.0004115086577, O=0.0004324582922, P=0.0002841580129, Q=0.001661551856, R=0.001862907078, S=0.0004901858921, T=0.002063935504, U=0.0009302743174, V=0.0008923311826, W=0.0005540530699, X=0.0008445846798, Y=0.00187799897, Z=0.0001754531598, AA=0.000268804088, AB=0.0002235618744
[191] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F191
        values: F=$, H=-, I=0.01, J=10427075, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0.01, AA=0.01, AB=0.01
[192] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AB  =I190/I191   <- as written in I192  fmt #,##0.000
        values: I=0.04465130556, J=0.05487172941, K=0.02857525994, L=0.03449352927, M=0.03785890961, N=0.04115086577, O=0.04324582922, P=0.02841580129, Q=0.1661551856, R=0.1862907078, S=0.04901858921, T=0.2063935504, U=0.09302743174, V=0.08923311826, W=0.05540530699, X=0.08445846798, Y=0.187799897, Z=0.01754531598, AA=0.0268804088, AB=0.02235618744
[193] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =I192/$H135   <- as written in I193  fmt #,##0.0
        values: I=13.31086766, J=16.35764776, K=8.518485599, L=10.28276323, M=11.28600674, N=12.26736198, O=12.89188529, P=8.470949855, Q=49.5320273, R=55.53456784, S=14.61278558, T=61.52736635, U=27.73213049, V=26.60101901, W=16.51671098, X=25.17766224, Y=55.98446773, Z=5.230381871, AA=8.013238575, AB=6.664536426
[195] A="Counterfactual impact"
[197] C="Adjustments affecting program outputs (people covered)"
[198] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AB  =F163   <- as written in F198
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[199] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AB  =LeverageFunging!F116   <- as written in F199
        values: F=%, H=-, I=-0.4003811819, J=-0.08243853153, K=-0.2451866859, L=-0.1029776521, M=-0.1073672452, N=-0.1109344931, O=-0.1129095276, P=-0.2107397232, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.1892764014
[200] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AB  =((1+$H198)*(1+I199))-1   <- as written in I200  fmt 0%
        values: I=-0.4483506874, J=-0.155843449, K=-0.3055717511, L=-0.17473944, M=-0.1787778655, N=-0.1820597337, O=-0.1838767654, P=-0.2738805453, Q=-0.2522571452, R=-0.167502529, S=-0.1546437619, T=-0.2545758397, U=-0.1629443433, V=-0.2418294659, W=-0.2276241945, X=-0.2405361524, Y=-0.2536296273, Z=-0.1224441998, AA=-0.4925737252, AB=-0.2541342892
[202] C="Adjustments affecting program outcomes (lives saved)"
[203] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AB  =F163   <- as written in F203
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[204] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AB  =SUM($H174:$H178,I174:I178)   <- as written in I204  fmt 0%
        values: I=-0.198, J=-0.048, K=-0.248, L=-0.208, M=-0.208, N=-0.208, O=-0.208, P=-0.208, Q=-0.048, R=-0.048, S=-0.048, T=-0.048, U=-0.048, V=-0.048, W=-0.048, X=-0.048, Y=-0.048, Z=-0.048, AA=-0.098, AB=-0.208
[205] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AB  =LeverageFunging!F116   <- as written in F205
        values: F=%, H=-, I=-0.4003811819, J=-0.08243853153, K=-0.2451866859, L=-0.1029776521, M=-0.1073672452, N=-0.1109344931, O=-0.1129095276, P=-0.2107397232, Q=-0.1872360274, R=-0.09511144453, S=-0.08113452384, T=-0.1897563475, U=-0.09015689492, V=-0.1759015934, W=-0.160461081, X=-0.1744958178, Y=-0.1887278557, Z=-0.04613499977, AA=-0.4484497013, AB=-0.1892764014
[206] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AB  =((1+$H203)*(1+I204)*(1+I205))-1   <- as written in I206  fmt 0%
        values: I=-0.5575772513, J=-0.1963629635, K=-0.4777899568, L=-0.3463936365, M=-0.3495920695, N=-0.3521913091, O=-0.3536303982, P=-0.4249133919, Q=-0.2881488022, R=-0.2074624076, S=-0.1952208614, T=-0.2903561994, U=-0.2031230148, V=-0.2782216515, W=-0.2646982332, X=-0.2769904171, Y=-0.2894554052, Z=-0.1645668782, AA=-0.5423015001, AB=-0.4092743571
[208] C="Counterfactual program outputs"
[209] E="Total people receiving SMC who wouldn't have received it otherwise" | F="#" | G="calc" | H="-"
    I:AB  =I36*(1+I$200)   <- as written in I209  fmt #,##0
        values: I=0.0008710922832, J=1083373.553, K=0.0006065018776, L=0.001134637887, M=0.001129085519, N=0.00112457333, O=0.001122075121, P=0.0009392669681, Q=0.001871638251, R=0.003150192062, S=0.001245319322, T=0.001846705327, U=0.001374336563, V=0.001472129935, W=0.0009548602377, X=0.001362569781, Y=0.002103118111, Z=0.0004138562488, AA=0.0006976524802, AB=0.0008222230686
[210] E="Cost per person counterfactually receiving SMC" | F="$" | G="calc" | H="-"
    I:AB  =I19/I209   <- as written in I210  fmt "$"#,##0.00
        values: I=11.47983996, J=9.624634985, K=16.48799512, L=8.813384527, M=8.85672505, N=8.892261391, O=8.912059284, P=10.64660032, Q=5.342912817, R=3.174409624, S=8.030068934, T=5.41504909, U=7.276238057, V=6.792878645, W=10.47273685, X=7.339073665, Y=4.754844699, Z=24.16297937, AA=14.33378406, AB=12.16214964
[212] C="Counterfactual program outcomes"
[213] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AB  =I145*(1+I$206)   <- as written in I213  fmt #,##0
        values: I=2.043754352e-06, J=3005.803331, K=1.24767802e-06, L=1.552039453e-06, M=1.658967059e-06, N=1.822998071e-06, O=1.963845859e-06, P=1.317306681e-06, Q=8.351819181e-06, R=9.48166787e-06, S=2.396769702e-06, T=1.088958185e-05, U=4.658311252e-06, V=4.482070175e-06, W=2.618191544e-06, X=4.197471646e-06, Y=1.001452499e-05, Z=8.639648485e-07, AA=1.206278255e-06, AB=8.254136743e-07
[214] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AB  =I19/I213   <- as written in I214  fmt "$"#,##0
        values: I=4892.955942, J=3468.981118, K=8014.888329, L=6443.135179, M=6027.847234, N=5485.469325, O=5092.049334, P=7591.246705, Q=1197.34393, R=1054.666767, S=4172.282382, T=918.3089062, U=2146.700694, V=2231.111877, W=3819.430257, X=2382.386551, Y=998.5496072, Z=11574.54498, AA=8289.961259, AB=12115.13731
```
