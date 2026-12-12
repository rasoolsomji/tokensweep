# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" [note] | J="DRC" | K="Guinea" | L:M="Nigeria" | N="South Sudan" [note] | O="Togo" | P="Uganda"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | L="GF states" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="main"
    F,H:P  =F203   <- as written in F4
        values: F=xbenchmark, H=-, I=4.820299402, J=14.62902526, K=22.79223041, L=16.77873555, M=13.25042655, N=7.163000428, O=8.806165397, P=15.60303965
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | G="input"
    F,H:P  =Inputs!F8   <- as written in F8
        values: F=$, H=1000000, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | G="input"
    F,H:P  =Inputs!F11   <- as written in F11
        values: F=%, H=-, I=0.9562847, J=0.9449092, K=0.9562847, L=0.9613383, M=0.9613383, N=0.936798, O=0.9595745, P=0.9553321
[12] E="Percentage of total costs covered by other philanthropic actors" | G="input"
    F,H:P  =Inputs!F12   <- as written in F12
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[13] E="Percentage of total costs covered by domestic governments" | G="input"
    F,H:P  =Inputs!F13   <- as written in F13
        values: F=%, H=-, I=0.0437153, J=0.0550908, K=0.0437153, L=0.0386617, M=0.0386617, N=0.0632021, O=0.0404255, P=0.0446679
[15] C="Total costs"
[16] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:P  =IF(I8="-",$H8/I11,I8/I11)   <- as written in I16  fmt "$"#,##0
        values: I=1045713.688, J=1058302.745, K=1045713.688, L=1040216.54, M=1040216.54, N=1067465.985, O=1042128.568, P=1046756.411
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:P  =I11*I$16   <- as written in I19  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[20] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:P  =I12*I$16   <- as written in I20  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[21] E="Total spending contributed by domestic governments" | F="$" | G="calc" | H="-"
    I:P  =I13*I$16   <- as written in I21  fmt "$"#,##0
        values: I=45713.68757, J=58302.74486, K=45713.68757, L=40216.5398, M=40216.5398, N=67466.09194, O=42128.56844, P=46756.41068
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:P  =SUM(I19:I20)   <- as written in I24  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[25] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:P  =I21   <- as written in I25  fmt "$"#,##0
        values: I=45713.68757, J=58302.74486, K=45713.68757, L=40216.5398, M=40216.5398, N=67466.09194, O=42128.56844, P=46756.41068
[27] C="Cost per net"
[28] E="Total cost per insecticide-treated net (ITN) distributed" | G="input"
    F,H:P  =Inputs!F16   <- as written in F28
        values: F=$, H=-, I=3.93785, J=5.85033, K=3.93785, L=4.34117, M=4.34117, N=5.32824, O=3.66624, P=4.44504
[29] E="Upstream costs per ITN distributed" | F="$" | G="calc" | H="-"
    I:P  =(I24/I16)*I28   <- as written in I29  fmt "$"#,##0.00
        values: I=3.765705706, J=5.52803064, K=3.765705706, L=4.173332988, M=4.173332988, N=4.991484576, O=3.518030415, P=4.246489398
[31] A="Outputs"
[33] C="Net usage"
[34] E="Number of nets distributed" | F="#" | G="calc" | H="-"
    I:P  =I19/I29   <- as written in I34  fmt #,##0
        values: I=265554.4745, J=180896.2477, K=265554.4745, L=239616.6333, M=239616.6333, N=200341.1981, O=284249.9587, P=235488.6369
[35] E="Proportion of distributed nets that were used in trials from the Pryce et al. 2018 meta-analysis" | G="input"
    F,H:P  =Inputs!F21   <- as written in F35
        values: F=%, H=0.7, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[36] E="Adjustment for net usage in program contexts" | G="input"
    F,H:P  =Inputs!F22   <- as written in F36
        values: F=%, H=-0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[37] E="Proportion of distributed nets that are used in program contexts" | F="%" | G="calc" | I:P="-"
    H  =H35*(1+H36)   <- as written in H37  fmt 0%
        values: H=0.63
[38] E="Number of nets used" | F="#" | G="calc" | H="-"
    I:P  =I34*$H37   <- as written in I38  fmt #,##0
        values: I=167299.319, J=113964.6361, K=167299.319, L=150958.479, M=150958.479, N=126214.9548, O=179077.474, P=148357.8413
[40] C="Net coverage"
[41] E="Number of people sleeping under each used net" | G="input"
    F,H:P  =Inputs!F25   <- as written in F41
        values: F=#, H=-, I=1.93645, J=2.15114, K=1.99095, L=1.93645, M=1.93645, N=1.93645, O=1.72163, P=1.76505
[42] E="Total people sleeping under distributed nets" | F="#" | G="calc" | H="-"
    I:P  =I38*I41   <- as written in I42  fmt #,##0
        values: I=323966.7662, J=245153.8872, K=333084.5791, L=292323.5466, M=292323.5466, N=244408.9492, O=308305.1515, P=261859.0077
[43] E="Effective coverage years provided per net" | G="supp"
    F,H:P  ='Effective coverage'!F145   <- as written in F43
        values: F=#, H=-, I=1.965608617, J=1.192516657, K=1.965608617, L=1.965608617, M=1.31712103, N=1.26901599, O=1.965608617, P=1.965608617
[44] E="Total person-years of effective coverage provided" | F="#" | G="calc" | H="-"
    I:P  =I42*I43   <- as written in I44  fmt #,##0
        values: I=636791.8672, J=292350.0941, K=654713.9188, L=574593.682, M=385025.4909, N=310158.8645, O=606007.2624, P=514712.322
[46] C="Age distribution of population"
[47] E="Total national population"
    F:P  =Inputs!F28   <- as written in F47
        values: F=#, G=input, H=-, I=16398859.74, J=87670443.78, K=12643148.93, L=214823785.7, M=214823785.7, N=9282963.047, O=7921526.585, P=41117856.24
[48] E="National population under age 5"
    F:P  =Inputs!F29   <- as written in F48
        values: F=#, G=input, H=-, I=3332666.562, J=13629465.15, K=2143394.877, L=33521637.83, M=33521637.83, N=1516375.155, O=1114855.207, P=7089749.816
[49] E="National population age 5-14"
    F:P  =Inputs!F30   <- as written in F49
        values: F=#, G=input, H=-, I=4977421.002, J=24065680.16, K=3569794.5, L=60226436.53, M=60226436.53, N=2652127.884, O=2032780.787, P=11987722.12
[50] E="Proportion of population under age 5" | F="#" | G="calc" | H="-"
    I:P  =I48/I47   <- as written in I50  fmt 0%
        values: I=0.2032255056, J=0.1554624861, K=0.1695301454, L=0.1560424872, M=0.1560424872, N=0.1633503384, O=0.1407374191, P=0.172425084
[51] E="Proportion of population age 5-14" | F="#" | G="calc" | H="-"
    I:P  =I49/I47   <- as written in I51  fmt 0%
        values: I=0.3035223839, J=0.274501635, K=0.2823501107, L=0.2803527381, M=0.2803527381, N=0.2856984209, O=0.2566147781, P=0.2915454067
[52] E="Proportion of population over age 14" | F="#" | G="calc" | H="-"
    I:P  =1-SUM(I50:I51)   <- as written in I52  fmt 0%
        values: I=0.4932521105, J=0.5700358789, K=0.5481197439, L=0.5636047747, M=0.5636047747, N=0.5509512407, O=0.6026478028, P=0.5360295093
[54] C="Net coverage by age group"
[55] E="Person-years of net coverage provided among people under age 5" | F="#" | G="calc" | H="-"
    I:P  =I$44*I50   <- as written in I55  fmt #,##0
        values: I=129412.3492, J=45449.47245, K=110993.7459, L=89661.02727, M=60080.33523, N=50664.55547, O=85287.89807, P=88749.31535
[56] E="Person-years of net coverage provided among people age 5-14" | F="#" | G="calc" | H="-"
    I:P  =I$44*I51   <- as written in I56  fmt #,##0
        values: I=193280.5856, J=80250.57883, K=184858.5474, L=161088.9121, M=107942.9506, N=88611.89783, O=155510.4192, P=150062.0132
[57] E="Person-years of net coverage provided among people over age 14" | F="#" | G="calc" | H="-"
    I:P  =I$44*I52   <- as written in I57  fmt #,##0
        values: I=314098.9324, J=166650.0428, K=358861.6255, L=323843.7427, M=217002.205, N=170882.4112, O=365208.9451, P=275900.9934
[59] A="Outcomes"
[61] C="Mortality reduction among people under age 5"
[62] E="Reduction in malaria incidence for children under age 5 receiving nets found in the Pryce et al. 2018 meta-analysis"
    F:P  =Inputs!F132   <- as written in F62
        values: F=%, G=input, H=0.45, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[63] E="Implied reduction in malaria incidence for people under age 5 sleeping under nets" | F="%" | G="calc" | I:P="-"
    H  =H62/H35   <- as written in H63  fmt 0%
        values: H=0.6428571429
[64] E="Internal validity adjustment"
    F:P  =Inputs!F133   <- as written in F64
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[65] E="External validity adjustment"
    F:P  =Inputs!F134   <- as written in F65
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[66] E="Adjustment for insecticide resistance" | G="supp"
    F,H:P  ='Insecticide resistance'!F66   <- as written in F66
        values: F=%, H=-, I=-0.5859760227, J=-0.03767823997, K=-0.2070227136, L=-0.1353111037, M=-0.1353111037, N=-0.3073066123, O=-0.3290596923, P=-0.1149838304
[67] E="Expected reduction in malaria incidence among people under age 5 sleeping under nets" | F="%" | G="calc" | H="-"
    I:P  =$H63*(1+$H64)*(1+$H65)*(1+I66)   <- as written in I67  fmt 0%
        values: I=0.2402078397, J=0.558318464, K=0.4600684292, L=0.5016739686, M=0.5016739686, N=0.4018858601, O=0.3892651892, P=0.513467417
[68] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | G="input"
    F,H:P  =Inputs!F135   <- as written in F68
        values: F=%, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[69] E="Expected reduction in malaria mortality among people under age 5 sleeping under nets" | F="%" | G="calc" | H="-"
    I:P  =I67*$H68   <- as written in I69  fmt 0%
        values: I=0.2402078397, J=0.558318464, K=0.4600684292, L=0.5016739686, M=0.5016739686, N=0.4018858601, O=0.3892651892, P=0.513467417
[70] E="Annual malaria mortality rate among 1-59-month-olds (2019)" | G="supp"
    F,H:P  ='Counterfactual malaria'!F15   <- as written in F70
        values: F=%, H=-, I=0.001318997688, J=0.00305644734, K=0.003673911359, L=0.002704804276, M=0.002906550552, N=0.002516179553, O=0.001639136168, P=0.002350482231
[71] E="Indirect malaria deaths per direct malaria death"
    F:P  =Inputs!F136   <- as written in F71
        values: F=#, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[72] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths)" | F="%" | G="calc" | H="-"
    I:P  =I70*(1+$H71)   <- as written in I72  fmt 0.00%
        values: I=0.002308245954, J=0.005348782845, K=0.006429344879, L=0.004733407483, M=0.005086463466, N=0.004403314217, O=0.002868488294, P=0.004113343904
[73] E="Malaria-attributable mortality reduction as a result of seasonal malaria chemoprevention (SMC)" | G="supp"
    F,H:P  ='Counterfactual malaria'!F26   <- as written in F73
        values: F=ppt, H=-, I=0.00091339, J=0, K=0, L=0.0006345738285, M=0.001422761968, N=0.000434442, O=0.0007102489736, P=0
[74] E="Total malaria-attributable mortality rate among 1-59-month-olds (adjusted for SMC)" | F="%" | G="calc" | H="-"
    I:P  =I72-I73   <- as written in I74  fmt 0.00%
        values: I=0.001394855954, J=0.005348782845, K=0.006429344879, L=0.004098833654, M=0.003663701498, N=0.003968872217, O=0.00215823932, P=0.004113343904
[75] E="Baseline proportion of 1-59-month-old children sleeping under nets"
    F:P  =Inputs!F137   <- as written in F75
        values: F=%, G=input, H=-, I=0.313, J=0.591, K=0.586, L=0.51, M=0.471, N=0.494, O=0.795, P=0.704
[76] E="Total malaria-attributable mortality rate among 1-59-month-olds in the absence of nets" | F="%" | G="calc" | H="-"
    I:P  =I74/((1-I69)*I75+(1-I75))   <- as written in I76  fmt 0.00%
        values: I=0.001508254121, J=0.007982855406, K=0.008802499665, L=0.005508102085, M=0.004797231947, N=0.004952000966, O=0.003125463445, P=0.006442007678
[77] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:P  =I55*I76*I69   <- as written in I77  fmt #,##0
        values: I=46.8853777, J=202.5671883, K=449.4971659, L=247.7577553, M=144.5921218, N=100.8295162, O=103.7641668, P=293.5615279
[79] C="Mortality reduction among people age 5 and older"
[80] E="Malaria deaths among people under age 5 per year"
    F:P  =Inputs!F140   <- as written in F80
        values: F=#, G=input, H=-, I=4525.732446, J=44077.9481, K=8181.102532, L=44919.36, M=30014.76, N=4010.303592, O=1880.407943, P=17385.76538
[81] E="Total malaria deaths per year across all age groups"
    F:P  =Inputs!F141   <- as written in F81
        values: F=#, G=input, H=-, I=7194.19944, J=57160.15456, K=11336.50112, L=77647.61, M=55752.71, N=5109.313152, O=5436.187861, P=22586.59252
[82] E="Malaria deaths among people age 5 and older" | F="#" | G="calc" | H="-"
    I:P  =I81-I80   <- as written in I82  fmt #,##0
        values: I=2668.466994, J=13082.20646, K=3155.398588, L=32728.25, M=25737.95, N=1099.00956, O=3555.779918, P=5200.82714
[83] E="Number of malaria deaths among people age 5 and older per malaria death among people under age 5" | F="%" | G="calc" | H="-"
    I:P  =I82/I80   <- as written in I83  fmt #,##0.00
        values: I=0.5896210229, J=0.2967970839, K=0.3856935634, L=0.7286000958, M=0.8575097719, N=0.2740464742, O=1.890961975, P=0.2991428347
[84] E="Relative efficacy of ITNs for reducing mortality of people age 5 and older"
    F:P  =Inputs!F142   <- as written in F84
        values: F=%, G=input, H=0.8, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[85] E="Total deaths averted among people age 5 and older" | F="#" | G="calc" | H="-"
    I:P  =I77*I83*$H84   <- as written in I85  fmt 0
        values: I=22.11568348, J=48.09708063, K=138.6945309, L=144.4130594, M=99.19132593, N=22.10557874, O=156.971275, P=70.2534621
[87] C="Malaria incidence reduction among people under age 15"
[88] E="Malaria incidence among people under age 5 in the absence of a distribution" | G="supp"
    F,H:P  ='Counterfactual malaria'!F36   <- as written in F88
        values: F=%, H=-, I=0.2389634809, J=1.312088155, K=0.979056497, L=0.8300257314, M=0.9873421779, N=0.7352142562, O=1.064869351, P=1.026211123
[89] E="Malaria incidence among people age 5 to 14 in the absence of a distribution" | G="supp"
    F,H:P  ='Counterfactual malaria'!F37   <- as written in F89
        values: F=%, H=-, I=0.2389634809, J=0.5349874334, K=0.408530636, L=0.3611326964, M=0.420057953, N=0.3116497861, O=0.4466842516, P=0.4290397227
[90] E="Reduction in malaria incidence among people under age 5 sleeping under nets" | F="ppt" | G="calc" | H="-"
    I:P  =I$67*I88   <- as written in I90  fmt 0%
        values: I=0.0574009015, J=0.7325630436, K=0.4504329847, L=0.4164023027, M=0.4953238687, N=0.2954722137, O=0.4145165695, P=0.5269259743
[91] E="Reduction in malaria incidence among people age 5 to 14 sleeping under nets" | F="ppt" | G="calc" | H="-"
    I:P  =I$67*I89   <- as written in I91  fmt 0%
        values: I=0.0574009015, J=0.2986933621, K=0.187952048, L=0.181170873, M=0.2107321403, N=0.1252476424, O=0.1738786297, P=0.2202979182
[92] E="Malaria cases averted among people under age 5" | F="#" | G="calc" | H="-"
    I:P  =I90*I55   <- as written in I92  fmt #,##0
        values: I=7428.385509, J=33294.60387, K=49995.24424, L=37335.05822, M=29759.22408, N=14969.96836, O=35353.24693, P=46764.31946
[93] E="Malaria cases averted among people age 5 to 14" | F="#" | G="calc" | H="-"
    I:P  =I91*I56   <- as written in I93  fmt #,##0
        values: I=11094.47986, J=23970.3152, K=34744.54258, L=29184.61883, M=22747.04901, N=11098.43129, O=27039.9386, P=33058.34912
[95] C="Long-term income increases for people under age 15"
[96] E="Increase in annual income per malaria case averted among people under age 15"
    F:P  =Inputs!F145   <- as written in F96
        values: F=%, G=input, H=0.0058088, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[97] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:P="-"
    H  =(ln(1+H96)-ln(1))   <- as written in H97  fmt 0.000
        values: H=0.005791993972
[98] E="Average number of years between nets being distributed and the beginning of long term benefits"
    F:P  =Inputs!F146   <- as written in F98
        values: F=#, G=input, H=10, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[99] E="Discount rate for future benefits"
    F:P  =Inputs!F147   <- as written in F99
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[100] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:P="-"
    H  =H97/(1+H99)^H98   <- as written in H100  fmt 0.00
        values: H=0.003912863593
[101] E="Expected number of years the long-term benefits of receiving nets will last"
    F:P  =Inputs!F148   <- as written in F101
        values: F=#, G=input, H=40, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[102] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:P="-"
    H  =pv(H99,H101,-H100,,1)   <- as written in H102  fmt #,##0.00
        values: H=0.08054428131
[103] E="Multiplier for resource sharing within households"
    F:P  =Inputs!F149   <- as written in F103
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[104] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:P="-"
    H  =H102*H103   <- as written in H104  fmt 0.00
        values: H=0.1610885626
[105] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:P  =I92*$H104   <- as written in I105  fmt #,##0
        values: I=1196.627944, J=5363.37988, K=8053.662033, L=6014.250864, M=4793.870632, N=2411.490686, O=5695.003732, P=7533.197005
[106] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:P  =I93*$H104   <- as written in I106  fmt #,##0
        values: I=1787.193813, J=3861.343621, K=5596.948424, L=4701.308298, M=3664.289429, N=1787.830343, O=4355.824842, P=5325.321942
[107] E="Total present value of units of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:P  =SUM(I105:I106)   <- as written in I107  fmt #,##0
        values: I=2983.821758, J=9224.723502, K=13650.61046, L=10715.55916, M=8458.160062, N=4199.32103, O=10050.82857, P=12858.51895
[109] A="Value of outcomes"
[111] C="Units of value from mortality reduction among people under age 5"
[112] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:P  =Inputs!F154   <- as written in F112
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[113] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:P  =I77*$H112   <- as written in I113  fmt #,##0
        values: I=5450.547997, J=23548.96637, K=52255.22321, L=28802.48818, M=16809.21299, N=11721.69544, O=12062.85625, P=34127.29675
[115] C="Units of value from mortality reduction among people age 5 and older"
[116] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:P  =Inputs!F155   <- as written in F116
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[117] E="Units of value from 5-and-over deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:P  =I85*$H116   <- as written in I117  fmt #,##0
        values: I=1618.677836, J=3520.292667, K=10151.24689, L=10569.79399, M=7259.952012, N=1617.938256, O=11488.94738, P=5141.949246
[119] C="Units of value from long-term income increases for people under age 15"
[120] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:P  =Inputs!F157   <- as written in F120
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[121] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:P  =I107*$H120   <- as written in I121  fmt #,##0
        values: I=4304.744853, J=13308.46285, K=19693.66801, L=15459.28406, M=12202.54558, N=6058.339625, O=14500.28054, P=18550.92152
[123] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[125] C="Summary of outcomes"
[126] E="Total deaths averted among people under age 5" | G="feed"
    F,H:P  =F77   <- as written in F126
        values: F=#, H=-, I=46.8853777, J=202.5671883, K=449.4971659, L=247.7577553, M=144.5921218, N=100.8295162, O=103.7641668, P=293.5615279
[127] E="Total deaths averted among people age 5 and older" | G="feed"
    F,H:P  =F85   <- as written in F127
        values: F=#, H=-, I=22.11568348, J=48.09708063, K=138.6945309, L=144.4130594, M=99.19132593, N=22.10557874, O=156.971275, P=70.2534621
[128] E="Total malaria cases averted among people under age 15" | F="#" | G="calc" | H="-"
    I:P  =SUM(I92:I93)   <- as written in I128  fmt #,##0
        values: I=18522.86537, J=57264.91907, K=84739.78682, L=66519.67705, M=52506.27309, N=26068.39965, O=62393.18552, P=79822.66858
[130] C="Value of individual outcomes"
[131] E="Value assigned to averting a malaria-attributable death of a person under age 5" | G="feed"
    F,H:P  =F112   <- as written in F131
        values: F=UoV, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[132] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | G="feed"
    F,H:P  =F116   <- as written in F132
        values: F=UoV, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[133] E="Value of increased income through averting a case of malaria in a person under age 15" | F="UoV" | G="calc" | I:P="-"
    H  =H104*H120   <- as written in H133  fmt 0.00
        values: H=0.2324016704
[135] C="Total value of outcomes"
[136] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:P  =I126*$H131   <- as written in I136  fmt #,##0
        values: I=5450.547997, J=23548.96637, K=52255.22321, L=28802.48818, M=16809.21299, N=11721.69544, O=12062.85625, P=34127.29675
[137] E="Units of value from 5-and-over deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:P  =I127*$H132   <- as written in I137  fmt #,##0
        values: I=1618.677836, J=3520.292667, K=10151.24689, L=10569.79399, M=7259.952012, N=1617.938256, O=11488.94738, P=5141.949246
[138] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:P  =I128*$H133   <- as written in I138  fmt #,##0
        values: I=4304.744853, J=13308.46285, K=19693.66801, L=15459.28406, M=12202.54558, N=6058.339625, O=14500.28054, P=18550.92152
[140] C="Initial cost-effectiveness (before final adjustments)"
[141] E="Total spending contributed by grantee" | G="feed"
    F,H:P  =F19   <- as written in F141
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[142] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:P  =SUM(I136:I138)   <- as written in I142  fmt #,##0
        values: I=11373.97069, J=40377.72188, K=82100.13811, L=54831.56623, M=36271.71058, N=19397.97332, O=38052.08417, P=57820.16751
[143] E="Units of value generated per dollar spent (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:P  =I142/I141   <- as written in I143  fmt #,##0.000
        values: I=0.01137397069, J=0.04037772188, K=0.08210013811, L=0.05483156623, M=0.03627171058, N=0.01939797332, O=0.03805208417, P=0.05782016751
[144] E="Units of value per dollar spent, benchmark"
    F:P  =Inputs!F162   <- as written in F144
        values: F=UoV, G=input, H=0.00333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[145] E="Cost-effectiveness in terms of multiples of our benchmark (before final adjustments)" | F="xbenchmark" | G="calc" | H="-"
    I:P  =I143/$H144   <- as written in I145  fmt 0.0
        values: I=3.415606813, J=12.12544201, K=24.65469613, L=16.46593581, M=10.89240558, N=5.825217212, O=11.4270523, P=17.36341367
[147] C="Proportion of impact attributed to different outcomes"
[148] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:P  =I136/I$142   <- as written in I148  fmt 0%
        values: I=0.4792124182, J=0.5832168153, K=0.6364815506, L=0.525290269, M=0.4634248764, N=0.6042742324, O=0.3170090815, P=0.590231717
[149] E="Proportion of total units of value attributed to mortality reduction among people over age 5" | F="%" | G="calc" | H="-"
    I:P  =I137/I$142   <- as written in I149  fmt 0%
        values: I=0.1423142261, J=0.08718403374, K=0.1236446993, L=0.1927684128, M=0.2001546631, N=0.08340759261, O=0.3019268886, P=0.08893003025
[150] E="Proportion of total units of value attributed to long-term income increases for people under age 15" | F="%" | G="calc" | H="-"
    I:P  =I138/I$142   <- as written in I150  fmt 0%
        values: I=0.3784733557, J=0.3295991509, K=0.2398737501, L=0.2819413182, M=0.3364204605, N=0.312318175, O=0.3810640299, P=0.3208382528
[152] C="Cost per life saved (before final adjustments)"
[153] E="Total spending contributed by grantee" | G="feed"
    F,H:P  =F19   <- as written in F153
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[154] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:P  =SUM(I126:I127)   <- as written in I154  fmt #,##0
        values: I=69.00106118, J=250.6642689, K=588.1916968, L=392.1708146, M=243.7834478, N=122.935095, O=260.7354418, P=363.81499
[155] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:P  =I153/I154   <- as written in I155  fmt "$"#,##0
        values: I=14492.53074, J=3989.399862, K=1700.126006, L=2549.909281, M=4102.001219, N=8134.373672, O=3835.305217, P=2748.649802
[157] A="Adjustments"
[159] C="Supplemental grantee-level adjustments"
[160] D="Risk of wastage"
[161] E="Double treatment"
    F:P  =Inputs!F168   <- as written in F161
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[162] E="Ineffective goods"
    F:P  =Inputs!F169   <- as written in F162
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[163] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:P  =Inputs!F170   <- as written in F163
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[164] D="Quality of monitoring and evaluation"
[165] E="Misappropriation without monitoring results"
    F:P  =Inputs!F172   <- as written in F165
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[166] E="False monitoring results"
    F:P  =Inputs!F173   <- as written in F166
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[167] D="Confidence in funds being used for intended purpose"
[168] E="Change of priorities"
    F:P  =Inputs!F175   <- as written in F168
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[169] E="Non-funding bottlenecks"
    F:P  =Inputs!F176   <- as written in F169
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[170] E="Within-org fungibility"
    F:P  =Inputs!F177   <- as written in F170
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[172] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | I:P="-"
    H  =sum(H161:H163,H165:H166,H168:H170)   <- as written in H172  fmt 0%
        values: H=-0.04
[174] C="Supplemental intervention-level adjustments"
[175] D="Adjustments not affecting cost per life saved"
[176] E="Malaria morbidity"
    F:P  =Inputs!F180   <- as written in F176
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[177] E="Short-term anemia effects"
    F:P  =Inputs!F181   <- as written in F177
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[178] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    F:P  =Inputs!F182   <- as written in F178
        values: F=%, G=input, H=0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[179] E="Prevention of stillbirths"
    F:P  =Inputs!F183   <- as written in F179
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[180] E="Investment of income increases"
    F:P  =Inputs!F184   <- as written in F180
        values: F=%, G=input, H=0.025, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[181] E="Treatment costs averted from prevention"
    F:P  =Inputs!F185   <- as written in F181
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[182] D="Adjustments affecting cost per life saved"
[183] E="Rebound effects / decreased immunity development"
    F:P  =Inputs!F186   <- as written in F183
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[184] E="Subnational adjustments"
    F:P  =Inputs!F187   <- as written in F184
        values: F=%, G=input, H=0.024, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[185] E="Marginal funding going to lower priority areas"
    F:P  =Inputs!F188   <- as written in F185
        values: F=%, G=input, H=-, I=0, J=-0.05, K=-0.15, L=-0.05, M=-0.05, N=-0.15, O=-0.15, P=-0.15
[186] E="Mosquito insecticide resistance in trials underlying our estimates"
    F:P  =Inputs!F189   <- as written in F186
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[187] E="Differences in mosquito species"
    F:P  =Inputs!F190   <- as written in F187
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[189] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:P  =SUM($H176:$H188,I176:I188)   <- as written in I189  fmt 0%
        values: I=0.529, J=0.479, K=0.379, L=0.479, M=0.479, N=0.379, O=0.379, P=0.379
[191] C="Leverage and funging adjustment"
[192] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:P  =LeverageFunging!F111   <- as written in F192
        values: F=%, H=-, I=-0.008308060237, J=-0.004114250426, K=-0.001382525591, L=-0.001698012775, M=-0.003159222382, N=-0.01129290244, O=-0.001691670199, P=-0.001853405826
[193] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:P  =LeverageFunging!F112   <- as written in F193
        values: F=%, H=-, I=-0.0302403437, J=-0.1461607338, K=-0.3003019883, L=-0.280617756, M=-0.1400660492, N=-0.05985331551, O=-0.4161821599, P=-0.319351647
[195] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H  =LeverageFunging!H113   <- as written in H195  (pattern 1 of 2 in this row)
        values: H=-
    I:P  =SUM(I192:I193)   <- as written in I195  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.03854840393, J=-0.1502749842, K=-0.3016845139, L=-0.2823157688, M=-0.1432252715, N=-0.07114621795, O=-0.4178738301, P=-0.3212050528
[197] A="Cost-effectiveness (after final adustments)"
[199] C="Cost-effectiveness after all adjustments"
[200] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F108   <- as written in F200  (pattern 1 of 2 in this row)
        values: F=UOV, H=-
    I:P  =I142*(1+$H172)*(1+I189)*(1+I195)   <- as written in I200  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=16051.59701, J=48714.65413, K=75898.12727, L=55873.18937, M=44123.92041, N=23852.79142, O=29324.53077, P=51958.12203
[201] E="Total spending contributed by grantee" | G="feed"
    F,H:P  =F19   <- as written in F201
        values: F=$, H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000
[202] E="Units of value generated per philanthropic dollar spent, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:P  =I200/I201   <- as written in I202  fmt #,##0.000
        values: I=0.01605159701, J=0.04871465413, K=0.07589812727, L=0.05587318937, M=0.04412392041, N=0.02385279142, O=0.02932453077, P=0.05195812203
[203] E="Cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:P  =I202/$H144   <- as written in I203  fmt #,##0.0
        values: I=4.820299402, J=14.62902526, K=22.79223041, L=16.77873555, M=13.25042655, N=7.163000428, O=8.806165397, P=15.60303965
[205] A="Counterfactual impact"
[207] C="Adjustments affecting program outputs (nets distributed, people covered)"
[208] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:P  =F172   <- as written in F208
        values: F=%, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[209] E="Leverage and funging adjustment for counterfactual output estimates" | G="supp"
    F,H:P  =LeverageFunging!F118   <- as written in F209
        values: F=%, H=-, I=-0.03854840393, J=-0.1502749842, K=-0.3016845139, L=-0.2823157688, M=-0.1432252715, N=-0.07114621795, O=-0.4178738301, P=-0.3212050528
[210] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:P  =((1+$H208)*(1+I209))-1   <- as written in I210  fmt 0%
        values: I=-0.07700646778, J=-0.1842639848, K=-0.3296171334, L=-0.311023138, M=-0.1774962607, N=-0.1083003692, O=-0.4411588769, P=-0.3483568507
[212] C="Adjustments affecting program outcomes (lives saved)"
[213] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:P  =F172   <- as written in F213
        values: F=%, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[214] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:P  =SUM($H183:$H188,I183:I188)   <- as written in I214  fmt 0%
        values: I=0.014, J=-0.036, K=-0.136, L=-0.036, M=-0.036, N=-0.136, O=-0.136, P=-0.136
[215]
    E:P  =LeverageFunging!E126   <- as written in E215
        values: E=Leverage and funging adjustment for coun…, F=%, G=calc, H=-, I=-0.04800360696, J=-0.1549071168, K=-0.3029513787, L=-0.2837509315, M=-0.1462694867, N=-0.08431767372, O=-0.4195717084, P=-0.323395702
[216] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:P  =((1+$H213)*(1+I214)*(1+I215))-1   <- as written in I216  fmt 0%
        values: I=-0.07328863116, J=-0.2179172422, K=-0.4218399916, L=-0.337154462, M=-0.2099236337, N=-0.2404964513, O=-0.5185695578, P=-0.4387973311
[218] C="Counterfactual program outputs"
[219] E="Total nets distributed that wouldn't have been distributed otherwise" | F="#" | G="calc" | H="-"
    I:P  =I34*(1+I$210)   <- as written in I219  fmt #,##0
        values: I=245105.0625, J=147563.5843, K=178023.1699, L=165090.3161, M=197085.5769, N=178644.1723, O=158850.5661, P=153454.557
[220] E="Total people sleeping under counterfactually distributed nets" | F="#" | G="calc" | H="-"
    I:P  =I42*(1+I$210)   <- as written in I220  fmt #,##0
        values: I=299019.2299, J=199980.8551, K=223294.195, L=201404.1598, M=240437.2101, N=217939.3697, O=172293.5971, P=170638.6285
[221] E="Cost per net counterfactually distributed" | F="$" | G="calc" | H="-"
    I:P  =I19/I219   <- as written in I221  fmt "$"#,##0.00
        values: I=4.079883092, J=6.776739701, K=5.617246343, L=6.057290481, M=5.073938012, N=5.597719684, O=6.295224653, P=6.516587188
[223] C="Counterfactual program outcomes"
[224] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:P  =I154*(1+I$216)   <- as written in I224  fmt #,##0
        values: I=63.94406786, J=196.0402027, K=340.0689164, L=259.9486746, M=192.6075406, N=93.3696409, O=125.525979, P=204.1739434
[225] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:P  =I19/I224   <- as written in I225  fmt "$"#,##0
        values: I=15638.66725, J=5100.994521, K=2940.580429, L=3846.913247, M=5191.904725, N=10710.11937, O=7966.478396, P=4897.784622
```
