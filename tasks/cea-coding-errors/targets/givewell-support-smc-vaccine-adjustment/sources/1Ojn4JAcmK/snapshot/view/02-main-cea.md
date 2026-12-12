# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    F,H:AB  =F193   <- as written in F4
        values: F=xcash, H=-, I=18.58283217, J=13.0441385, K=7.920555242, L=8.210814627, M=9.613321522, N=11.31594619, O=12.65687767, P=8.224345383, Q=42.13082475, R=40.41083897, S=12.65488137, T=38.14047605, U=22.38498696, V=19.20755083, W=15.86267302, X=19.0144513, Y=40.93606162, Z=6.648375632, AA=8.013238575, AB=7.568481094
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:AB  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=-, I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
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
        values: I=0.01117963232, J=3723088.514, K=0.01102950503, L=0.01994019466, M=0.01994019466, N=0.01994019466, O=0.01994019466, P=0.01117963232, Q=0.01225692165, R=0.01117963232, S=0.01117963232, T=0.01117963232, U=0.01117963232, V=0.01117963232, W=0.01117963232, X=0.01117963232, Y=0.01117963232, Z=1189656.179, AA=0.01994019466, AB=3057697.421
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I11   <- as written in I19  fmt "$"#,##0
        values: I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
[20] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I12   <- as written in I20  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0.008761205921, M=0.008761205921, N=0.008761205921, O=0.008761205921, P=0, Q=0.00107728928, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0.008761205921, AB=0
[21] E="Total spending contributed by domestic governments" | F="$" | G="calc" | H="-"
    I:AB  =I$16*I13   <- as written in I21  fmt "$"#,##0
        values: I=0.00117963232, J=363935.5136, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=102314.1788, AA=0.001178988741, AB=326217.4209
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AB  =SUM(I19:I20)   <- as written in I24  fmt "$"#,##0
        values: I=0.01, J=3359153, K=0.01, L=0.01876120592, M=0.01876120592, N=0.01876120592, O=0.01876120592, P=0.01, Q=0.01107728928, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01876120592, AB=2731480
[25] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AB  =I21   <- as written in I25  fmt "$"#,##0
        values: I=0.00117963232, J=363935.5136, K=0.001029505029, L=0.001178988741, M=0.001178988741, N=0.001178988741, O=0.001178988741, P=0.00117963232, Q=0.001179632369, R=0.00117963232, S=0.00117963232, T=0.00117963232, U=0.00117963232, V=0.00117963232, W=0.00117963232, X=0.00117963232, Y=0.00117963232, Z=102314.1788, AA=0.001178988741, AB=326217.4209
[27] C="Cost per child covered"
[28] E="Cost per seasonal malaria chemoprevention (SMC) cycle administered"
    F:AB  =Inputs!F16   <- as written in F28
        values: F=$, G=input, H=-, I=1.641799, J=1.943721, K=2.525697, L=1.943721, M=1.943721, N=1.943721, O=1.943721, P=2.985052, Q=0.884114, R=0.738607, S=1.517807, T=1.128167, U=1.361817, V=1.151538, W=1.808616, X=1.246252, Y=0.991878, Z=4.6399203, AA=1.932602162, AB=2.242152
[29] E="Number of SMC cycles per year"
    F:AB  =Inputs!F17   <- as written in F29
        values: F=#, G=input, H=-, I=4.312275, J=4, K=5, L=4, M=4, N=4, O=4, P=4, Q=5, R=4, S=5, T=4, U=5, V=5, W=5, X=5, Y=4, Z=5, AA=4, AB=5
[30] E="Total cost per child treated with all cycles of SMC in a year" | F="$" | G="calc" | H="-"
    I:AB  =I28*I29   <- as written in I30  fmt "$"#,##0.00
        values: I=7.079888783, J=7.774884, K=12.628485, L=7.774884, M=7.774884, N=7.774884, O=7.774884, P=11.940208, Q=4.42057, R=2.954428, S=7.589035, T=4.512668, U=6.809085, V=5.75769, W=9.04308, X=6.23126, Y=3.967512, Z=23.1996015, AA=7.73040865, AB=11.21076
[31] E="Upstream costs per child treated with all cycles of SMC in a year" | F="$" | G="calc" | H="-"
    I:AB  =(I24/I16)*I30   <- as written in I31  fmt "$"#,##0.00
        values: I=6.332845822, J=7.014881547, K=11.44972958, L=7.31518434, M=7.31518434, N=7.31518434, O=7.31518434, P=10.68032262, Q=3.995124883, R=2.642687984, S=6.788268865, T=4.036508421, U=6.090616225, V=5.15016043, W=8.088888562, X=5.573761124, Y=3.54887521, Z=21.20436269, AA=7.27333865, AB=10.01471451
[33] A="Outputs"
[35] C="Total children covered"
[36] E="Total people under age 5 receiving a year of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I19/I31   <- as written in I36  fmt #,##0
        values: I=0.001579068918, J=478860.9725, K=0.0008733830724, L=0.001367019549, M=0.001367019549, N=0.001367019549, O=0.001367019549, P=0.0009363013039, Q=0.002503050666, R=0.003784025984, S=0.00147312963, T=0.002477388614, U=0.00164186999, V=0.001941687086, W=0.001236263786, X=0.001794120663, Y=0.002817794204, Z=51279.16438, AA=0.001374884421, AB=272746.6667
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
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=-0.1955888, M=-0.1955888, N=-0.1955888, O=-0.1955888, P=-0.1955888, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=-0.1955888
[47] E="Expected reduction in malaria incidence among children under age 5 receiving SMC" | F="%" | G="calc" | H="-"
    I:AB  =$H43*(1+$H44)*(1+$H45)*(1+I46)   <- as written in I47  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.638457146, M=0.638457146, N=0.638457146, O=0.638457146, P=0.638457146, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.638457146
[48] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence"
    F:AB  =Inputs!F50   <- as written in F48
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[49] E="Expected reduction in malaria mortality among children under age 5 receiving SMC" | F="%" | G="calc" | H="-"
    I:AB  =I47*$H48   <- as written in I49  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.638457146, M=0.638457146, N=0.638457146, O=0.638457146, P=0.638457146, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.638457146
[50] E="Annual malaria mortality rate among 3-59-month-olds" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F30   <- as written in F50
        values: F=%, H=-, I=0.004772079769, J=0.002386493212, K=0.002481406148, L=0.002032827533, M=0.002389002369, N=0.003000158307, O=0.003572831205, P=0.003319079429, Q=0.004217728618, R=0.002099066844, S=0.001627249854, T=0.003581024842, U=0.002433688151, V=0.002048597087, W=0.002398920457, X=0.002161638289, Y=0.003751147711, Z=0.003101498471, AA=0.001846006964, AB=0.002879405893
[51] E="Indirect malaria deaths per direct malaria death"
    F:AB  =Inputs!F52   <- as written in F51
        values: F=#, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[52] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths)" | F="%" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)   <- as written in I52  fmt 0.00%
        values: I=0.008351139596, J=0.004176363121, K=0.004342460759, L=0.003557448183, M=0.004180754145, N=0.005250277037, O=0.006252454608, P=0.005808389001, Q=0.007381025081, R=0.003673366978, S=0.002847687245, T=0.006266793474, U=0.004258954264, V=0.003585044902, W=0.004198110799, X=0.003782867005, Y=0.006564508493, Z=0.005427622324, AA=0.003230512188, AB=0.005038960313
[53] E="Relative reduction in mortality rate due to vaccine rollout"
    F:AB  =Inputs!F51   <- as written in F53
        values: F=%, G=input, H=-, I=-0.14, J=-0.02, K=-0.12, L=-0.11, M=-0.11, N=-0.11, O=-0.11, P=-0.17, Q=-0.11, R=-0.11, S=-0.11, T=-0.11, U=-0.11, V=-0.11, W=-0.11, X=-0.11, Y=-0.11, Z=-0.14, AA=-0.13, AB=-0.17
[54] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths and adjustment for malaria vaccine rollout)" | F="%" | G="calc" | H="-"
    I:AB  =I50*(1+$H51)*(1+I53)   <- as written in I54  fmt 0.00%
        values: I=0.007181980053, J=0.004092835859, K=0.003821365468, L=0.003166128883, M=0.003720871189, N=0.004672746563, O=0.005564684601, P=0.004820962871, Q=0.006569112323, R=0.00326929661, S=0.002534441648, T=0.005577446192, U=0.003790469295, V=0.003190689963, W=0.003736318611, X=0.003366751635, Y=0.005842412559, Z=0.004667755198, AA=0.002810545603, AB=0.00418233706
[55] E="Expected number of annual malaria-attributable mortalities among the target population in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I36*I54   <- as written in I55  fmt #,##0
        values: I=1.134084147e-05, J=1959.89936, K=3.337515913e-06, L=4.328160079e-06, M=5.086503656e-06, N=6.387735901e-06, O=7.607032636e-06, P=4.513873822e-06, Q=1.644282097e-05, R=1.237110332e-05, S=3.733561086e-06, T=1.381750169e-05, U=6.223457782e-06, V=6.195321497e-06, W=4.619075393e-06, X=6.040358673e-06, Y=1.646271625e-05, Z=239.3585861, AA=3.864175365e-06, AB=1140.718492
[56] E="Proportion of annual malaria mortality that occurs during the SMC season"
    F:AB  =Inputs!F53   <- as written in F56
        values: F=%, G=input, H=-, I=0.7, J=0.7, K=0.7, L=0.515, M=0.515, N=0.515, O=0.515, P=0.515, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.62
[57] E="Expected number of malaria-attributable mortalities among the target population during the SMC season in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I55*I56   <- as written in I57  fmt #,##0
        values: I=7.93858903e-06, J=1371.929552, K=2.336261139e-06, L=2.229002441e-06, M=2.619549383e-06, N=3.289683989e-06, O=3.917621808e-06, P=2.324645018e-06, Q=1.150997468e-05, R=8.659772326e-06, S=2.61349276e-06, T=9.672251182e-06, U=4.356420448e-06, V=4.336725048e-06, W=3.233352775e-06, X=4.228251071e-06, Y=1.152390137e-05, Z=167.5510103, AA=2.704922755e-06, AB=707.245465
[58] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AB  =I49*I57   <- as written in I58  fmt #,##0
        values: I=6.300818407e-06, J=1088.893623, K=1.854278781e-06, L=1.423122537e-06, M=1.672470023e-06, N=2.100322251e-06, O=2.501233638e-06, P=1.484186224e-06, Q=9.135409336e-06, R=6.873217982e-06, S=2.074316132e-06, T=7.676817386e-06, U=3.45766912e-06, V=3.44203698e-06, W=2.566295925e-06, X=3.355941727e-06, Y=9.146462882e-06, Z=132.9843988, AA=2.146883662e-06, AB=451.5459211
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
        values: I=0.1061870596, J=0.1061870596, K=0.1061870596, L=0.08541806001, M=0.08541806001, N=0.08541806001, O=0.08541806001, P=0.08541806001, Q=0.1061870596, R=0.1061870596, S=0.1061870596, T=0.1061870596, U=0.1061870596, V=0.1061870596, W=0.1061870596, X=0.1061870596, Y=0.1061870596, Z=0.1061870596, AA=0.1061870596, AB=0.08541806001
[67] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | G="feed"
    F,H:AB  =F48   <- as written in F67
        values: F=%, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[68] E="Expected reduction in malaria mortality among people age 5 and older" | F="%" | G="calc" | H="-"
    I:AB  =I66*$H67   <- as written in I68  fmt 0%
        values: I=0.1061870596, J=0.1061870596, K=0.1061870596, L=0.08541806001, M=0.08541806001, N=0.08541806001, O=0.08541806001, P=0.08541806001, Q=0.1061870596, R=0.1061870596, S=0.1061870596, T=0.1061870596, U=0.1061870596, V=0.1061870596, W=0.1061870596, X=0.1061870596, Y=0.1061870596, Z=0.1061870596, AA=0.1061870596, AB=0.08541806001
[69] E="Malaria mortalities among people age 5 and older per malaria mortality among 3-59-month-olds" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F35   <- as written in F69
        values: F=#, H=-, I=0.814082407, J=0.654985755, K=1.242231194, L=0.3510949182, M=0.3509261277, N=0.3509727626, O=0.3512156338, P=1.761848739, Q=0.3266375172, R=1.056223916, S=1.315851519, T=0.6158640821, U=1.913091789, V=1.085048929, W=2.286436034, X=1.22226642, Y=0.3819963539, Z=0.427433695, AA=1.701251157, AB=0.3947913967
[70] E="Expected number of malaria-attributable mortalities among the target population during the SMC season in the absence of SMC" | F="#" | G="calc" | H="-"
    I:AB  =I57*I69   <- as written in I70  fmt #,##0
        values: I=6.462665666e-06, J=898.5943133, K=2.902176464e-06, L=7.825914296e-07, M=9.192683212e-07, N=1.154589478e-06, O=1.375930026e-06, P=4.095672895e-06, Q=3.759589553e-06, R=9.146658634e-06, S=3.438968417e-06, T=5.956792096e-06, U=8.334232186e-06, V=4.705558869e-06, W=7.392854294e-06, X=5.168049301e-06, Y=4.402088308e-06, Z=71.61694741, AA=4.601752967e-06, AB=279.214425
[71] E="Total deaths averted among people age 5 and older" | F="#" | G="calc" | H="-"
    I:AB  =I68*I70   <- as written in I71  fmt #,##0
        values: I=6.86251464e-07, J=95.41908788, K=3.08173585e-07, L=6.68474417e-08, M=7.852211663e-08, N=9.86227933e-08, O=1.175292735e-07, P=3.498444332e-07, Q=3.992197598e-07, R=9.712567852e-07, S=3.651739442e-07, T=6.325342372e-07, U=8.849876096e-07, V=4.9966946e-07, W=7.850254593e-07, X=5.487799589e-07, Y=4.674448134e-07, Z=7.604793061, AA=4.886466164e-07, AB=23.84995451
[73] C="Malaria incidence reduction among people under age 15"
[74] E="Adjusted malaria incidence among people under 5" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F43   <- as written in F74
        values: F=%, H=-, I=0.9865177857, J=0.47873, K=0.7306, L=0.74888, M=0.89701, N=0.94723, O=0.92052, P=0.84383, Q=0.87922405, R=0.630293365, S=0.5008935852, T=0.93809308, U=0.85740825, V=0.684172843, W=0.89148589, X=0.739191865, Y=0.663348197, Z=0.7002486165, AA=0.6333756905, AB=0.77129
[75] E="Adjusted malaria incidence among people age 5 to 14" | G="supp"
    F,H:AB  ='Counterfactual malaria'!F44   <- as written in F75
        values: F=%, H=-, I=0.4089562741, J=0.21805, K=0.30606, L=0.30715, M=0.36791, N=0.3885, O=0.37755, P=0.35468, Q=0.371553341, R=0.276045965, S=0.2120721375, T=0.3865763085, U=0.3514025775, V=0.288584141, W=0.364023565, X=0.314974913, Y=0.2857283175, Z=0.2936973005, AA=0.2697999336, AB=0.32826
[76] E="Expected reduction in malaria incidence among people under 5" | F="ppt" | G="calc" | H="-"
    I:AB  =I47*I56*I74   <- as written in I76  fmt 0%
        values: I=0.5480959626, J=0.2659759246, K=0.405911496, L=0.2462358106, M=0.294941759, N=0.3114543677, O=0.3026719746, P=0.2774558862, Q=0.4884850116, R=0.3501824839, S=0.2782897133, T=0.5211918499, U=0.4763644477, V=0.3801171944, W=0.4952975244, X=0.4106850202, Y=0.3685473023, Z=0.3890486772, AA=0.3518949823, AB=0.3053100795
[77] E="Expected reduction in malaria incidence among people age 5 to 14" | F="ppt" | G="calc" | H="-"
    I:AB  =I66*I56*I75   <- as written in I77  fmt 0%
        values: I=0.03039810497, J=0.01620786184, K=0.02274972802, L=0.01351162092, M=0.01618447161, N=0.0170902319, O=0.01660853811, P=0.01560247993, Q=0.02761790973, R=0.02051875653, S=0.01576352169, T=0.02873458105, U=0.0261200845, V=0.02145073096, W=0.02705821439, X=0.02341238189, Y=0.02123845491, Z=0.02183079692, AA=0.02005448313, AB=0.01738438608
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
        values: I=0.002409365544, J=708558.7864, K=0.00144763042, L=0.002463543173, M=0.002463543173, N=0.002463543173, O=0.002463543173, P=0.001642714564, Q=0.004347632337, R=0.006572601168, S=0.002558728076, T=0.004303059061, U=0.002851818846, V=0.003372581178, W=0.002147307878, X=0.003116268126, Y=0.004894320906, Z=89690.37115, AA=0.002505295957, AB=466571.5771
[82] E="Malaria cases averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AB  =I36*I76   <- as written in I82  fmt #,##0
        values: I=0.0008654812986, J=127365.4899, K=0.0003545162295, L=0.0003366091668, M=0.0004031911504, N=0.0004257642093, O=0.0004137585063, P=0.000259782308, Q=0.001222702734, R=0.001325099618, S=0.0004099568223, T=0.001291194754, U=0.0007821284909, V=0.0007380686477, W=0.0006123183928, X=0.0007368184806, Y=0.001038490452, Z=19950.09107, AA=0.0004838149291, AB=83272.3065
[83] E="Malaria cases averted among people age 5 to 14" | F="#" | G="calc" | H="-"
    I:AB  =I77*I81   <- as written in I83  fmt #,##0
        values: I=7.32401467e-05, J=11484.22291, K=3.293319833e-05, L=3.328646148e-05, M=3.987114453e-05, N=4.210252412e-05, O=4.091585066e-05, P=2.563042101e-05, Q=0.0001200725174, R=0.0001348616031, S=4.033456552e-05, T=0.0001236465993, U=7.448974923e-05, V=7.23443315e-05, W=5.810231692e-05, X=7.295925946e-05, Y=0.0001039478139, Z=1958.012278, AA=5.024241551e-05, AB=8111.060427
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
        values: I=0.0001403984503, J=20661.24066, K=5.750965306e-05, L=5.460476781e-05, M=6.540570289e-05, N=6.906750643e-05, O=6.711994027e-05, P=4.214190821e-05, Q=0.000198346942, R=0.0002149577733, S=6.650323076e-05, T=0.0002094577234, U=0.0001268769507, V=0.0001197295591, W=9.933034203e-05, X=0.0001195267569, Y=0.00016846401, Z=3236.305478, AA=7.848449916e-05, AB=13508.44068
[96] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:AB  =I83*$H94   <- as written in I96  fmt #,##0
        values: I=1.188102286e-05, J=1862.971623, K=5.342426248e-06, L=5.399732626e-06, M=6.467900474e-06, N=6.829875062e-06, O=6.637372792e-06, P=4.157769088e-06, Q=1.947817404e-05, R=2.187726079e-05, S=6.543076666e-06, T=2.005796191e-05, U=1.208373349e-05, V=1.173570364e-05, W=9.425362817e-06, X=1.183545731e-05, Y=1.686242325e-05, Z=317.6289192, AA=8.150328939e-06, AB=1315.776916
[97] E="Total present value of units of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:AB  =SUM(I95:I96)   <- as written in I97  fmt #,##0
        values: I=0.0001522794731, J=22524.21229, K=6.285207931e-05, L=6.000450044e-05, M=7.187360336e-05, N=7.589738149e-05, O=7.375731306e-05, P=4.62996773e-05, Q=0.000217825116, R=0.0002368350341, S=7.304630743e-05, T=0.0002295156854, U=0.0001389606841, V=0.0001314652628, W=0.0001087557048, X=0.0001313622142, Y=0.0001853264332, Z=3553.934397, AA=8.66348281e-05, AB=14824.2176
[99] A="Value of outcomes"
[101] C="Units of value from mortality reduction among people under age 5"
[102] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:AB  =Inputs!F74   <- as written in F102
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[103] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I58*$H102   <- as written in I103  fmt #,##0
        values: I=0.0007324866479, J=126586.7366, K=0.0002155647665, L=0.0001654417235, M=0.000194429022, N=0.0002441679645, O=0.0002907749637, P=0.0001725405371, Q=0.00106201527, R=0.0007990295982, S=0.0002411446851, T=0.0008924501343, U=0.0004019630943, V=0.000400145817, W=0.000298338625, X=0.0003901370183, Y=0.001063300274, Z=15459.78478, AA=0.0002495808505, AB=52493.39638
[105] C="Units of value from mortality reduction among people age 5 and older"
[106] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:AB  =Inputs!F75   <- as written in F106
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[107] E="Units of value from 5-and-over deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I71*$H106   <- as written in I107  fmt #,##0
        values: I=5.022770541e-05, J=6983.856628, K=2.255565613e-05, L=4.892657844e-06, M=5.747143647e-06, N=7.218340314e-06, O=8.602132071e-06, P=2.560560385e-05, Q=2.921945313e-05, R=7.108764387e-05, S=2.672759222e-05, T=4.629606637e-05, U=6.477348213e-05, V=3.657150731e-05, W=5.74571124e-05, X=4.016597349e-05, Y=3.421294031e-05, Z=556.6054509, AA=3.576472996e-05, AB=1745.61156
[109] C="Units of value from long-term income increases for people under age 15"
[110] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:AB  =Inputs!F77   <- as written in F110
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[111] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AB  =I97*$H110   <- as written in I111  fmt #,##0
        values: I=0.0002196928407, J=32495.56936, K=9.067638313e-05, L=8.656819522e-05, M=0.0001036916911, N=0.0001094967759, O=0.0001064093098, P=6.679631484e-05, Q=0.0003142552147, R=0.0003416807293, S=0.0001053835455, T=0.0003311211411, U=0.0002004778899, V=0.0001896642826, W=0.000156901316, X=0.000189515615, Y=0.0002673695262, Z=5127.243531, AA=0.0001249876369, AB=21386.82521
[112] E="Units of value generated from long-term income increases per year of SMC treatment" | F="UoV" | G="calc" | H="-"
    I:AB  =I111/I36   <- as written in I112  fmt #,##0.00
        values: I=0.1391280888, J=0.06786013317, K=0.1038220066, L=0.0633262306, M=0.07585238352, N=0.08009891004, O=0.07784037166, P=0.07134061926, Q=0.1255488828, R=0.09029555577, S=0.07153718407, T=0.1336573274, U=0.1221033889, V=0.09768014835, W=0.1269157261, X=0.1056314767, Y=0.09488610834, Z=0.09998687758, AA=0.090907741, AB=0.07841278308
[114] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[116] C="Summary of outcomes"
[117] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AB  =F58   <- as written in F117
        values: F=#, H=-, I=6.300818407e-06, J=1088.893623, K=1.854278781e-06, L=1.423122537e-06, M=1.672470023e-06, N=2.100322251e-06, O=2.501233638e-06, P=1.484186224e-06, Q=9.135409336e-06, R=6.873217982e-06, S=2.074316132e-06, T=7.676817386e-06, U=3.45766912e-06, V=3.44203698e-06, W=2.566295925e-06, X=3.355941727e-06, Y=9.146462882e-06, Z=132.9843988, AA=2.146883662e-06, AB=451.5459211
[118] E="Total deaths averted among people age 5 and older" | G="feed"
    F,H:AB  =F71   <- as written in F118
        values: F=#, H=-, I=6.86251464e-07, J=95.41908788, K=3.08173585e-07, L=6.68474417e-08, M=7.852211663e-08, N=9.86227933e-08, O=1.175292735e-07, P=3.498444332e-07, Q=3.992197598e-07, R=9.712567852e-07, S=3.651739442e-07, T=6.325342372e-07, U=8.849876096e-07, V=4.9966946e-07, W=7.850254593e-07, X=5.487799589e-07, Y=4.674448134e-07, Z=7.604793061, AA=4.886466164e-07, AB=23.84995451
[119] E="Total malaria cases averted among people under age 15" | F="#" | G="calc" | H="-"
    I:AB  =SUM(I82:I83)   <- as written in I119  fmt #,##0
        values: I=0.0009387214453, J=138849.7128, K=0.0003874494279, L=0.0003698956283, M=0.0004430622949, N=0.0004678667334, O=0.000454674357, P=0.000285412729, Q=0.001342775251, R=0.001459961221, S=0.0004502913878, T=0.001414841354, U=0.0008566182401, V=0.0008104129792, W=0.0006704207097, X=0.0008097777401, Y=0.001142438266, Z=21908.10334, AA=0.0005340573446, AB=91383.36693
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
        values: I=0.0007324866479, J=126586.7366, K=0.0002155647665, L=0.0001654417235, M=0.000194429022, N=0.0002441679645, O=0.0002907749637, P=0.0001725405371, Q=0.00106201527, R=0.0007990295982, S=0.0002411446851, T=0.0008924501343, U=0.0004019630943, V=0.000400145817, W=0.000298338625, X=0.0003901370183, Y=0.001063300274, Z=15459.78478, AA=0.0002495808505, AB=52493.39638
[128] E="Units of value from over-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I118*$H123   <- as written in I128  fmt #,##0
        values: I=5.022770541e-05, J=6983.856628, K=2.255565613e-05, L=4.892657844e-06, M=5.747143647e-06, N=7.218340314e-06, O=8.602132071e-06, P=2.560560385e-05, Q=2.921945313e-05, R=7.108764387e-05, S=2.672759222e-05, T=4.629606637e-05, U=6.477348213e-05, V=3.657150731e-05, W=5.74571124e-05, X=4.016597349e-05, Y=3.421294031e-05, Z=556.6054509, AA=3.576472996e-05, AB=1745.61156
[129] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I119*$H124   <- as written in I129  fmt #,##0
        values: I=0.0002196928407, J=32495.56936, K=9.067638313e-05, L=8.656819522e-05, M=0.0001036916911, N=0.0001094967759, O=0.0001064093098, P=6.679631484e-05, Q=0.0003142552147, R=0.0003416807293, S=0.0001053835455, T=0.0003311211411, U=0.0002004778899, V=0.0001896642826, W=0.000156901316, X=0.000189515615, Y=0.0002673695262, Z=5127.243531, AA=0.0001249876369, AB=21386.82521
[131] C="Initial cost-effectiveness (before final adjustments)"
[132] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F132
        values: F=$, H=-, I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
[133] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =SUM(I127:I129)   <- as written in I133  fmt #,##0
        values: I=0.001002407194, J=166066.1626, K=0.0003287968057, L=0.0002569025765, M=0.0003038678568, N=0.0003608830807, O=0.0004057864056, P=0.0002649424558, Q=0.001405489938, R=0.001211797971, S=0.0003732558228, T=0.001269867342, U=0.0006672144663, V=0.000626381607, W=0.0005126970534, X=0.0006198186068, Y=0.00136488274, Z=21143.63376, AA=0.0004103332173, AB=75625.83315
[134] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AB  =I133/I132   <- as written in I134  fmt #,##0.000
        values: I=0.1002407194, J=0.04943691538, K=0.03287968057, L=0.02569025765, M=0.03038678568, N=0.03608830807, O=0.04057864056, P=0.02649424558, Q=0.1405489938, R=0.1211797971, S=0.03732558228, T=0.1269867342, U=0.06672144663, V=0.0626381607, W=0.05126970534, X=0.06198186068, Y=0.136488274, Z=0.019445247, AA=0.04103332173, AB=0.02768676071
[135] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note]
    F:AB  =Inputs!F82   <- as written in F135
        values: F=UoV, G=input, H=0.0033545, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[136] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AB  =I134/$H135   <- as written in I136  fmt 0.0
        values: I=29.88246219, J=14.73749154, K=9.801663608, L=7.658446163, M=9.058514139, N=10.75817799, O=12.09677763, P=7.898120608, Q=41.89864176, R=36.12454826, S=11.12701812, T=37.85563696, U=19.89013165, V=18.67287545, W=15.2838591, X=18.47722781, Y=40.68811269, Z=5.796764644, AA=12.23232128, AB=8.253617741
[138] C="Proportion of impact attributed to different outcomes"
[139] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AB  =I127/I133   <- as written in I139  fmt 0%
        values: I=0.7307276447, J=0.7622668858, K=0.6556169729, L=0.6439862367, M=0.6398472812, N=0.6765846823, O=0.7165714763, P=0.6512377814, Q=0.7556192623, R=0.6593752565, S=0.6460573964, T=0.7027900514, U=0.6024496089, V=0.6388211476, W=0.5819004088, X=0.6294374096, Y=0.7790414828, Z=0.7311791792, AA=0.6082394502, AB=0.6941199084
[140] E="Proportion of total units of value attributed to mortality reduction among people over age 5" | F="%" | G="calc" | H="-"
    I:AB  =I128/I133   <- as written in I140  fmt 0%
        values: I=0.05010708792, J=0.04205466375, K=0.06860059385, L=0.01904479866, M=0.01891329905, N=0.02000188066, O=0.02119866992, P=0.09664590663, Q=0.02078951428, R=0.05866295006, S=0.07160663167, T=0.03645740373, U=0.09708045224, V=0.05838534673, W=0.1120683492, X=0.06480278753, Y=0.02506657847, Z=0.02632496652, AA=0.08716021139, AB=0.02308221262
[141] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="calc" | H="-"
    I:AB  =I129/I133   <- as written in I141  fmt 0%
        values: I=0.2191652674, J=0.1956784504, K=0.2757824332, L=0.3369689646, M=0.3412394198, N=0.3034134371, O=0.2622298537, P=0.252116312, Q=0.2235912234, R=0.2819617934, S=0.2823359719, T=0.2607525449, U=0.3004699389, V=0.3027935056, W=0.306031242, X=0.3057598028, Y=0.1958919388, Z=0.2424958542, AA=0.3046003384, AB=0.282797879
[143] C="Cost per life saved (before final adjustments)"
[144] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F144
        values: F=$, H=-, I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
[145] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AB  =SUM(I117:I118)   <- as written in I145  fmt #,##0
        values: I=6.987069871e-06, J=1184.312711, K=2.162452366e-06, L=1.489969978e-06, M=1.750992139e-06, N=2.198945044e-06, O=2.618762912e-06, P=1.834030657e-06, Q=9.534629096e-06, R=7.844474767e-06, S=2.439490076e-06, T=8.309351623e-06, U=4.34265673e-06, V=3.94170644e-06, W=3.351321384e-06, X=3.904721686e-06, Y=9.613907696e-06, Z=140.5891919, AA=2.635530278e-06, AB=475.3958756
[146] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AB  =I144/I145   <- as written in I146  fmt "$"#,##0
        values: I=1431.215114, J=2836.37334, K=4624.37932, L=6711.544625, M=5711.047911, N=4547.635252, O=3818.596924, P=5452.471561, Q=1048.808496, R=1274.782608, S=4099.217331, T=1203.463333, U=2302.737845, V=2536.972287, W=2983.897649, X=2561.001988, Y=1040.159768, Z=7734.179175, AA=3794.302833, AB=5745.695619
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
        values: F=%, G=input, H=-, I=-0.04, J=-0.04, K=-0.04, L=-0.1, M=-0.1, N=-0.1, O=-0.1, P=-0.1, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.04, Z=-0.04, AA=-0.04, AB=-0.1
[176] E="Subnational adjustments"
    F:AB  =Inputs!F108   <- as written in F176
        values: F=%, G=input, H=0.032, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[177] E="Marginal funding goes to lower priority areas"
    F:AB  =Inputs!F109   <- as written in F177
        values: F=%, G=input, H=-, I=-0.15, J=-0.1, K=-0.2, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=-0.05, AB=0
[179] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:AB  =SUM($H167:$H178,I167:I178)   <- as written in I179  fmt 0%
        values: I=0.191, J=0.241, K=0.141, L=0.281, M=0.281, N=0.281, O=0.281, P=0.281, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.281
[181] C="Leverage and funging adjustment"
[182] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:AB  =LeverageFunging!F111   <- as written in F182
        values: F=%, H=-, I=-0.002715600358, J=-0.006794768606, K=-0.00905048004, L=-0.01673848395, M=-0.01415141338, N=-0.01191565879, O=-0.01059710132, P=-0.01528414288, Q=-0.002752233494, R=-0.003591164504, S=-0.0116589363, T=-0.003046173559, U=-0.006522289429, V=-0.006175526671, W=-0.007544877222, X=-0.006240916742, Y=-0.002834116226, Z=-0.01685976315, AA=-0.00428173624, AB=-0.01110565619
[183] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:AB  =LeverageFunging!F112   <- as written in F183
        values: F=%, H=-, I=-0.4297451037, J=-0.2179722806, K=-0.2211416228, L=-0.07353966469, M=-0.08535723933, N=-0.09557002477, O=-0.1015931119, P=-0.1011465485, Q=-0.1821993441, R=-0.08967705699, S=-0.06648593099, T=-0.1802982233, U=-0.08125142359, V=-0.1600584651, W=-0.1512018986, X=-0.1596355409, Y=-0.1816697493, Z=-0.05350350343, AA=-0.444167965, AB=-0.2108086644
[185] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H:AB  =LeverageFunging!H113   <- as written in H185
        values: H=-, I=-0.4324607041, J=-0.2247670492, K=-0.2301921028, L=-0.09027814864, M=-0.09950865271, N=-0.1074856836, O=-0.1121902132, P=-0.1164306914, Q=-0.1849515776, R=-0.09326822149, S=-0.07814486729, T=-0.1833443969, U=-0.08777371302, V=-0.1662339918, W=-0.1587467758, X=-0.1658764576, Y=-0.1845038655, Z=-0.07036326659, AA=-0.4484497013, AB=-0.2219143206
[187] A="Cost-effectiveness (after final adustments)"
[189] C="Cost-effectiveness after all adjustments"
[190] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F108   <- as written in F190  (pattern 1 of 2 in this row)
        values: F=UOV, H=-
    I:AB  =I133*(1+$H163)*(1+I179)*(1+I185)   <- as written in I190  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=0.000623361105, J=146984.9886, K=0.0002656950256, L=0.0002754317767, M=0.0003224788705, N=0.0003795934149, O=0.0004245749613, P=0.0002758856659, Q=0.001413278516, R=0.001355581593, S=0.0004245079957, T=0.001279422269, U=0.0007509043877, V=0.0006443172924, W=0.0005321133665, X=0.0006378397688, Y=0.001373200187, Z=24249.87525, AA=0.000268804088, AB=69348.09757
[191] E="Total spending contributed by grantee" | G="feed"
    F,H:AB  =F19   <- as written in F191
        values: F=$, H=-, I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
[192] E="Units of value generated per dollar spent by the grantee, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AB  =I190/I191   <- as written in I192  fmt #,##0.000
        values: I=0.0623361105, J=0.04375656261, K=0.02656950256, L=0.02754317767, M=0.03224788705, N=0.03795934149, O=0.04245749613, P=0.02758856659, Q=0.1413278516, R=0.1355581593, S=0.04245079957, T=0.1279422269, U=0.07509043877, V=0.06443172924, W=0.05321133665, X=0.06378397688, Y=0.1373200187, Z=0.02230197606, AA=0.0268804088, AB=0.02538846983
[193] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =I192/$H135   <- as written in I193  fmt #,##0.0
        values: I=18.58283217, J=13.0441385, K=7.920555242, L=8.210814627, M=9.613321522, N=11.31594619, O=12.65687767, P=8.224345383, Q=42.13082475, R=40.41083897, S=12.65488137, T=38.14047605, U=22.38498696, V=19.20755083, W=15.86267302, X=19.0144513, Y=40.93606162, Z=6.648375632, AA=8.013238575, AB=7.568481094
[195] A="Counterfactual impact"
[197] C="Adjustments affecting program outputs (people covered)"
[198] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AB  =F163   <- as written in F198
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[199] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AB  =LeverageFunging!F116   <- as written in F199
        values: F=%, H=-, I=-0.4324607041, J=-0.2247670492, K=-0.2301921028, L=-0.09027814864, M=-0.09950865271, N=-0.1074856836, O=-0.1121902132, P=-0.1164306914, Q=-0.1849515776, R=-0.09326822149, S=-0.07814486729, T=-0.1833443969, U=-0.08777371302, V=-0.1662339918, W=-0.1587467758, X=-0.1658764576, Y=-0.1845038655, Z=-0.07036326659, AA=-0.4484497013, AB=-0.2219143206
[200] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AB  =((1+$H198)*(1+I199))-1   <- as written in I200  fmt 0%
        values: I=-0.4778638478, J=-0.2867856853, K=-0.2917767346, L=-0.1630558967, M=-0.1715479605, N=-0.1788868289, O=-0.1832149961, P=-0.1871162361, Q=-0.2501554514, R=-0.1658067638, S=-0.1518932779, T=-0.2486768451, U=-0.160751816, V=-0.2329352724, W=-0.2260470338, X=-0.232606341, Y=-0.2497435563, Z=-0.1447342053, AA=-0.4925737252, AB=-0.2841611749
[202] C="Adjustments affecting program outcomes (lives saved)"
[203] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AB  =F163   <- as written in F203
        values: F=%, H=-0.08, I=-, J=-, K=, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[204] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AB  =SUM($H174:$H178,I174:I178)   <- as written in I204  fmt 0%
        values: I=-0.198, J=-0.148, K=-0.248, L=-0.108, M=-0.108, N=-0.108, O=-0.108, P=-0.108, Q=-0.048, R=-0.048, S=-0.048, T=-0.048, U=-0.048, V=-0.048, W=-0.048, X=-0.048, Y=-0.048, Z=-0.048, AA=-0.098, AB=-0.108
[205] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AB  =LeverageFunging!F116   <- as written in F205
        values: F=%, H=-, I=-0.4324607041, J=-0.2247670492, K=-0.2301921028, L=-0.09027814864, M=-0.09950865271, N=-0.1074856836, O=-0.1121902132, P=-0.1164306914, Q=-0.1849515776, R=-0.09326822149, S=-0.07814486729, T=-0.1833443969, U=-0.08777371302, V=-0.1662339918, W=-0.1587467758, X=-0.1658764576, Y=-0.1845038655, Z=-0.07036326659, AA=-0.4484497013, AB=-0.2219143206
[206] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AB  =((1+$H203)*(1+I204)*(1+I205))-1   <- as written in I206  fmt 0%
        values: I=-0.5812468059, J=-0.3923414039, K=-0.4674161044, L=-0.2534458599, M=-0.2610207808, N=-0.2675670514, O=-0.2714277765, P=-0.2749076826, Q=-0.2861479897, R=-0.2058480391, S=-0.1926024006, T=-0.2847403565, U=-0.2010357288, V=-0.2697543794, W=-0.2631967761, X=-0.2694412367, Y=-0.2857558656, Z=-0.1857869634, AA=-0.5423015001, AB=-0.361471768
[208] C="Counterfactual program outputs"
[209] E="Total people receiving SMC who wouldn't have received it otherwise" | F="#" | G="calc" | H="-"
    I:AB  =I36*(1+I$200)   <- as written in I209  fmt #,##0
        values: I=0.000824488969, J=341530.5004, K=0.0006185502115, L=0.001144118951, M=0.001132510134, N=0.001122477757, O=0.001116561068, P=0.0007611041281, Q=0.001876898897, R=0.003156608882, S=0.001249371142, T=0.001861319429, U=0.001377936407, V=0.001489399676, W=0.0009568100244, X=0.00137679682, Y=0.002114068259, Z=43857.31527, AA=0.0006976524802, AB=195242.6534
[210] E="Cost per person counterfactually receiving SMC" | F="$" | G="calc" | H="-"
    I:AB  =I19/I209   <- as written in I210  fmt "$"#,##0.00
        values: I=12.12872504, J=9.835587148, K=16.16683628, L=8.740349937, M=8.829943064, N=8.908862502, O=8.956070821, P=13.13880668, Q=5.327937491, R=3.167956619, S=8.00402672, T=5.37253297, U=7.25722896, V=6.714114527, W=10.45139552, X=7.263235835, Y=4.730216235, Z=24.79271686, AA=14.33378406, AB=13.99018069
[212] C="Counterfactual program outcomes"
[213] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AB  =I145*(1+I$206)   <- as written in I213  fmt #,##0
        values: I=2.925857826e-06, J=719.6577995, K=1.151687305e-06, L=1.112343256e-06, M=1.293946804e-06, N=1.610579803e-06, O=1.907957918e-06, P=1.329841539e-06, Q=6.806314148e-06, R=6.229705018e-06, S=1.969638431e-06, T=5.943343879e-06, U=3.469627569e-06, V=2.878413865e-06, W=2.4692644e-06, X=2.852628646e-06, Y=6.86667718e-06, Z=114.4695528, AA=1.206278255e-06, AB=303.5536879
[214] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AB  =I19/I213   <- as written in I214  fmt "$"#,##0
        values: I=3417.801067, J=4667.708739, K=8682.912416, L=8990.030682, M=7728.292978, N=6208.944123, O=5241.205746, P=7519.692914, Q=1469.223986, R=1605.212441, S=5077.073965, T=1682.554502, U=2882.153719, V=3474.135572, W=4049.789078, X=3505.53866, Y=1456.30845, Z=9498.96259, AA=8289.961259, AB=8998.342331
```
