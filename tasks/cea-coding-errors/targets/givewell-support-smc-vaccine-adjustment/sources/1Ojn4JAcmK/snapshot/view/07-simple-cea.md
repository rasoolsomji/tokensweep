# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Malaria Consortium" | S="Malaria Consortium"
[2] I="Burkina Faso" | J="Chad" | K="Côte d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda"
[3] F="unit" | G="type" | H="Overall" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input"
    H:AB  =Inputs!H8   <- as written in H7  fmt "$"#,##0
        values: H=-, I=0.01, J=3359153, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01, S=0.01, T=0.01, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=1087342, AA=0.01, AB=2731480
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AB  ='Main CEA'!I31   <- as written in I10  fmt "$"#,##0.00
        values: I=6.332845822, J=7.014881547, K=11.44972958, L=7.31518434, M=7.31518434, N=7.31518434, O=7.31518434, P=10.68032262, Q=3.995124883, R=2.642687984, S=6.788268865, T=4.036508421, U=6.090616225, V=5.15016043, W=8.088888562, X=5.573761124, Y=3.54887521, Z=21.20436269, AA=7.27333865, AB=10.01471451
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AB  =IF(I7="-",$H7/I10,I7/I10)   <- as written in I11  fmt #,##0
        values: I=0.001579068918, J=478860.9725, K=0.0008733830724, L=0.001367019549, M=0.001367019549, N=0.001367019549, O=0.001367019549, P=0.0009363013039, Q=0.002503050666, R=0.003784025984, S=0.00147312963, T=0.002477388614, U=0.00164186999, V=0.001941687086, W=0.001236263786, X=0.001794120663, Y=0.002817794204, Z=51279.16438, AA=0.001374884421, AB=272746.6667
[12] E="Proportion of reached children who would have received SMC in the absence of the program" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt 0%
[13] E="Number of additional children receiving SMC as a result of the program" | F="#" | G="calc" | H="-"
    I:AB  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=0.001579068918, J=478860.9725, K=0.0008733830724, L=0.001367019549, M=0.001367019549, N=0.001367019549, O=0.001367019549, P=0.0009363013039, Q=0.002503050666, R=0.003784025984, S=0.00147312963, T=0.002477388614, U=0.00164186999, V=0.001941687086, W=0.001236263786, X=0.001794120663, Y=0.002817794204, Z=51279.16438, AA=0.001374884421, AB=272746.6667
[14] E="Malaria-attributable mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I54   <- as written in I14  fmt 0.00%
        values: I=0.007181980053, J=0.004092835859, K=0.003821365468, L=0.003166128883, M=0.003720871189, N=0.004672746563, O=0.005564684601, P=0.004820962871, Q=0.006569112323, R=0.00326929661, S=0.002534441648, T=0.005577446192, U=0.003790469295, V=0.003190689963, W=0.003736318611, X=0.003366751635, Y=0.005842412559, Z=0.004667755198, AA=0.002810545603, AB=0.00418233706
[15] E="Proportion of malaria mortality occurring during the SMC season" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I56   <- as written in I15  fmt 0%
        values: I=0.7, J=0.7, K=0.7, L=0.515, M=0.515, N=0.515, O=0.515, P=0.515, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.62
[16] E="Effect of SMC on under-five deaths related to malaria" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I49   <- as written in I16  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.638457146, M=0.638457146, N=0.638457146, O=0.638457146, P=0.638457146, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.638457146
[17] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:AB  =I11*I14*I15*I16   <- as written in I17  fmt #,##0
        values: I=6.300818407e-06, J=1088.893623, K=1.854278781e-06, L=1.423122537e-06, M=1.672470023e-06, N=2.100322251e-06, O=2.501233638e-06, P=1.484186224e-06, Q=9.135409336e-06, R=6.873217982e-06, S=2.074316132e-06, T=7.676817386e-06, U=3.45766912e-06, V=3.44203698e-06, W=2.566295925e-06, X=3.355941727e-06, Y=9.146462882e-06, Z=132.9843988, AA=2.146883662e-06, AB=451.5459211
[19] C="Initial cost-effectiveness estimate"
[20] E="Cost per under-five death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:AB  =IF(I7="-",$H7/I17,I7/I17)   <- as written in I20  fmt "$"#,##0
        values: I=1587.095414, J=3084.923015, K=5392.932338, L=7026.801798, M=5979.180412, N=4761.174146, O=3998.027152, P=6737.698975, Q=1094.641699, R=1454.922574, S=4820.865945, T=1302.623144, U=2892.121731, V=2905.25641, W=3896.666749, X=2979.789524, Y=1093.318819, Z=8176.462877, AA=4657.914249, AB=6049.174341
[21] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AB  ='Main CEA'!H$102   <- as written in H21  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[22] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =IF(I7="-",((I17*$H21)/$H7)/'Main CEA'!$H$135,((I17*$H21)/I7)/'Main CEA'!$H$135)   <- as written in I22  fmt #,##0.0
        values: I=21.83594121, J=11.23390178, K=6.426137024, L=4.931933924, M=5.796065644, N=7.278818438, O=8.668205804, P=5.143554542, Q=31.65942078, R=23.81963327, S=7.188692355, T=26.60456504, U=11.98280204, V=11.92862773, W=8.893683857, X=11.63025841, Y=31.69772764, Z=4.238473615, AA=7.44018037, AB=5.729000391
[24] C="Adjustments for other benefits"
[25] E="Adjustment to account for mortalities averted among people age 5 and older" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I128/'Main CEA'!I127   <- as written in I25  fmt 0%
        values: I=0.06857149621, J=0.0551705243, K=0.1046351707, L=0.02957330075, M=0.02955908324, N=0.02956301138, O=0.02958346881, P=0.1484034087, Q=0.02751321375, R=0.08896747258, S=0.1108363314, T=0.05187524163, U=0.1611428588, V=0.09139545074, W=0.1925902568, X=0.1029535051, Y=0.03217617935, Z=0.03600344111, AA=0.143299175, AB=0.03325392679
[26] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I129/SUM('Main CEA'!I127:I128)   <- as written in I26  fmt 0%
        values: I=0.2806807359, J=0.2432838589, K=0.38080053, L=0.5082250251, M=0.5180021847, N=0.4355717627, O=0.3554357073, P=0.3371063121, Q=0.2879813188, R=0.392683552, S=0.3934096747, T=0.3527270106, U=0.4295311317, V=0.4342953029, W=0.4409870596, X=0.4404236518, Y=0.2436139472, Z=0.3201247882, AA=0.4380219825, AB=0.3943070868
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted for people under age five" | F="%" | G="calc" | H="-"
    I:AB  =1-SUM(I30:I31)   <- as written in I29  fmt 0%
        values: I=0.7307276447, J=0.7622668858, K=0.6556169729, L=0.6439862367, M=0.6398472812, N=0.6765846823, O=0.7165714763, P=0.6512377814, Q=0.7556192623, R=0.6593752565, S=0.6460573964, T=0.7027900514, U=0.6024496089, V=0.6388211476, W=0.5819004088, X=0.6294374096, Y=0.7790414828, Z=0.7311791792, AA=0.6082394502, AB=0.6941199084
[30] E="Mortalities averted for people over age five" | F="%" | G="calc" | H="-"
    I:AB  =I25/(1*(1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.05010708792, J=0.04205466375, K=0.06860059385, L=0.01904479866, M=0.01891329905, N=0.02000188066, O=0.02119866992, P=0.09664590663, Q=0.02078951428, R=0.05866295006, S=0.07160663167, T=0.03645740373, U=0.09708045224, V=0.05838534673, W=0.1120683492, X=0.06480278753, Y=0.02506657847, Z=0.02632496652, AA=0.08716021139, AB=0.02308221262
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:AB  =I26/(1*(1+I26))   <- as written in I31  fmt 0%
        values: I=0.2191652674, J=0.1956784504, K=0.2757824332, L=0.3369689646, M=0.3412394198, N=0.3034134371, O=0.2622298537, P=0.252116312, Q=0.2235912234, R=0.2819617934, S=0.2823359719, T=0.2607525449, U=0.3004699389, V=0.3027935056, W=0.306031242, X=0.3057598028, Y=0.1958919388, Z=0.2424958542, AA=0.3046003384, AB=0.282797879
[33] C="Additional adjustments"
[34] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I179   <- as written in I34  fmt 0%
        values: I=0.191, J=0.241, K=0.141, L=0.281, M=0.281, N=0.281, O=0.281, P=0.281, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.281
[35] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!$H163   <- as written in I35  fmt 0%
        values: I=-0.08, J=-0.08, K=-0.08, L=-0.08, M=-0.08, N=-0.08, O=-0.08, P=-0.08, Q=-0.08, R=-0.08, S=-0.08, T=-0.08, U=-0.08, V=-0.08, W=-0.08, X=-0.08, Y=-0.08, Z=-0.08, AA=-0.08, AB=-0.08
[36] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I182   <- as written in I36  fmt 0%
        values: I=-0.002715600358, J=-0.006794768606, K=-0.00905048004, L=-0.01673848395, M=-0.01415141338, N=-0.01191565879, O=-0.01059710132, P=-0.01528414288, Q=-0.002752233494, R=-0.003591164504, S=-0.0116589363, T=-0.003046173559, U=-0.006522289429, V=-0.006175526671, W=-0.007544877222, X=-0.006240916742, Y=-0.002834116226, Z=-0.01685976315, AA=-0.00428173624, AB=-0.01110565619
[37] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$185   <- as written in H37  (pattern 1 of 2 in this row)
        values: H=-
    I:AB  ='Main CEA'!I183   <- as written in I37  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.4297451037, J=-0.2179722806, K=-0.2211416228, L=-0.07353966469, M=-0.08535723933, N=-0.09557002477, O=-0.1015931119, P=-0.1011465485, Q=-0.1821993441, R=-0.08967705699, S=-0.06648593099, T=-0.1802982233, U=-0.08125142359, V=-0.1600584651, W=-0.1512018986, X=-0.1596355409, Y=-0.1816697493, Z=-0.05350350343, AA=-0.444167965, AB=-0.2108086644
[39] C="Final cost-effectiveness estimate"
[40] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =I22/I29*(1+I34)*(1+I35)*(1+SUM(I36:I37))   <- as written in I40  fmt #,##0.0
        values: I=18.58283217, J=13.0441385, K=7.920555242, L=8.210814627, M=9.613321522, N=11.31594619, O=12.65687767, P=8.224345383, Q=42.13082475, R=40.41083897, S=12.65488137, T=38.14047605, U=22.38498696, V=19.20755083, W=15.86267302, X=19.0144513, Y=40.93606162, Z=6.648375632, AA=8.013238575, AB=7.568481094
[41] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AB  =I20*('Main CEA'!I58/SUM('Main CEA'!I58,'Main CEA'!I71))/(1+'Main CEA'!I206)   <- as written in I41  fmt "$"#,##0
        values: I=3417.801067, J=4667.708739, K=8682.912416, L=8990.030682, M=7728.292978, N=6208.944123, O=5241.205746, P=7519.692914, Q=1469.223986, R=1605.212441, S=5077.073965, T=1682.554502, U=2882.153719, V=3474.135572, W=4049.789078, X=3505.53866, Y=1456.30845, Z=9498.96259, AA=8289.961259, AB=8998.342331
[43] A="25th percentile values (from sensitivity analysis)"
[45] C="Under-five mortality benefits"
[46] E="Cost per person under age five reached" | F:H="-"
    I  ='Confidence intervals'!F26   <- as written in I46  (pattern 1 of 20 in this row)  fmt "$"#,##0.00
        values: I=5.69956124
    J  ='Confidence intervals'!I26   <- as written in J46  (pattern 2 of 20 in this row)  fmt "$"#,##0.00
        values: J=5.611905238
    K  ='Confidence intervals'!L26   <- as written in K46  (pattern 3 of 20 in this row)  fmt "$"#,##0.00
        values: K=6.869837749
    L  ='Confidence intervals'!O26   <- as written in L46  (pattern 4 of 20 in this row)  fmt "$"#,##0.00
        values: L=-
    M  ='Confidence intervals'!R26   <- as written in M46  (pattern 5 of 20 in this row)  fmt "$"#,##0.00
        values: M=-
    N  ='Confidence intervals'!U26   <- as written in N46  (pattern 6 of 20 in this row)  fmt "$"#,##0.00
        values: N=-
    O  ='Confidence intervals'!X26   <- as written in O46  (pattern 7 of 20 in this row)  fmt "$"#,##0.00
        values: O=-
    P  ='Confidence intervals'!AA26   <- as written in P46  (pattern 8 of 20 in this row)  fmt "$"#,##0.00
        values: P=8.5442581
    Q  ='Confidence intervals'!AD26   <- as written in Q46  (pattern 9 of 20 in this row)  fmt "$"#,##0.00
        values: Q=2.796587418
    R  ='Confidence intervals'!AG26   <- as written in R46  (pattern 10 of 20 in this row)  fmt "$"#,##0.00
        values: R=1.849881589
    S  ='Confidence intervals'!AJ26   <- as written in S46  (pattern 11 of 20 in this row)  fmt "$"#,##0.00
        values: S=4.751788206
    T  ='Confidence intervals'!AM26   <- as written in T46  (pattern 12 of 20 in this row)  fmt "$"#,##0.00
        values: T=2.825555895
    U  ='Confidence intervals'!AP26   <- as written in U46  (pattern 13 of 20 in this row)  fmt "$"#,##0.00
        values: U=4.263431358
    V  ='Confidence intervals'!AS26   <- as written in V46  (pattern 14 of 20 in this row)  fmt "$"#,##0.00
        values: V=3.605112301
    W  ='Confidence intervals'!AV26   <- as written in W46  (pattern 15 of 20 in this row)  fmt "$"#,##0.00
        values: W=5.662221993
    X  ='Confidence intervals'!AY26   <- as written in X46  (pattern 16 of 20 in this row)  fmt "$"#,##0.00
        values: X=3.901632787
    Y  ='Confidence intervals'!BB26   <- as written in Y46  (pattern 17 of 20 in this row)  fmt "$"#,##0.00
        values: Y=2.484212647
    Z  ='Confidence intervals'!BE26   <- as written in Z46  (pattern 18 of 20 in this row)  fmt "$"#,##0.00
        values: Z=15.90327202
    AA  ='Confidence intervals'!BH26   <- as written in AA46  (pattern 19 of 20 in this row)  fmt "$"#,##0.00
        values: AA=5.81867092
    AB  ='Confidence intervals'!BK26   <- as written in AB46  (pattern 20 of 20 in this row)  fmt "$"#,##0.00
        values: AB=7.010300156
[47] E="Malaria-attributable mortality rate among people under five" | F:H="-"
    I  ='Confidence intervals'!F27   <- as written in I47  (pattern 1 of 20 in this row)  fmt 0.00%
        values: I=0.003590990026
    J  ='Confidence intervals'!I27   <- as written in J47  (pattern 2 of 20 in this row)  fmt 0.00%
        values: J=0.001227850758
    K  ='Confidence intervals'!L27   <- as written in K47  (pattern 3 of 20 in this row)  fmt 0.00%
        values: K=0.001910682734
    L  ='Confidence intervals'!O27   <- as written in L47  (pattern 4 of 20 in this row)  fmt 0.00%
        values: L=-
    M  ='Confidence intervals'!R27   <- as written in M47  (pattern 5 of 20 in this row)  fmt 0.00%
        values: M=-
    N  ='Confidence intervals'!U27   <- as written in N47  (pattern 6 of 20 in this row)  fmt 0.00%
        values: N=-
    O  ='Confidence intervals'!X27   <- as written in O47  (pattern 7 of 20 in this row)  fmt 0.00%
        values: O=-
    P  ='Confidence intervals'!AA27   <- as written in P47  (pattern 8 of 20 in this row)  fmt 0.00%
        values: P=0.002410481435
    Q  ='Confidence intervals'!AD27   <- as written in Q47  (pattern 9 of 20 in this row)  fmt 0.00%
        values: Q=0.002299189313
    R  ='Confidence intervals'!AG27   <- as written in R47  (pattern 10 of 20 in this row)  fmt 0.00%
        values: R=0.001634648305
    S  ='Confidence intervals'!AJ27   <- as written in S47  (pattern 11 of 20 in this row)  fmt 0.00%
        values: S=0.001267220824
    T  ='Confidence intervals'!AM27   <- as written in T47  (pattern 12 of 20 in this row)  fmt 0.00%
        values: T=0.002788723096
    U  ='Confidence intervals'!AP27   <- as written in U47  (pattern 13 of 20 in this row)  fmt 0.00%
        values: U=0.001895234647
    V  ='Confidence intervals'!AS27   <- as written in V47  (pattern 14 of 20 in this row)  fmt 0.00%
        values: V=0.001595344981
    W  ='Confidence intervals'!AV27   <- as written in W47  (pattern 15 of 20 in this row)  fmt 0.00%
        values: W=0.001868159305
    X  ='Confidence intervals'!AY27   <- as written in X47  (pattern 16 of 20 in this row)  fmt 0.00%
        values: X=0.001683375817
    Y  ='Confidence intervals'!BB27   <- as written in Y47  (pattern 17 of 20 in this row)  fmt 0.00%
        values: Y=0.00292120628
    Z  ='Confidence intervals'!BE27   <- as written in Z47  (pattern 18 of 20 in this row)  fmt 0.00%
        values: Z=0.001633714319
    AA  ='Confidence intervals'!BH27   <- as written in AA47  (pattern 19 of 20 in this row)  fmt 0.00%
        values: AA=0.001405272802
    AB  ='Confidence intervals'!BK27   <- as written in AB47  (pattern 20 of 20 in this row)  fmt 0.00%
        values: AB=0.001672934824
[48] E="Proportion of malaria mortality occurring during the SMC season" | F:H="-"
    I  ='Confidence intervals'!F28   <- as written in I48  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.63
    J  ='Confidence intervals'!I28   <- as written in J48  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.63
    K  ='Confidence intervals'!L28   <- as written in K48  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.63
    L  ='Confidence intervals'!O28   <- as written in L48  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!R28   <- as written in M48  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!U28   <- as written in N48  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!X28   <- as written in O48  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AA28   <- as written in P48  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.412
    Q  ='Confidence intervals'!AD28   <- as written in Q48  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.63
    R  ='Confidence intervals'!AG28   <- as written in R48  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.63
    S  ='Confidence intervals'!AJ28   <- as written in S48  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.63
    T  ='Confidence intervals'!AM28   <- as written in T48  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.63
    U  ='Confidence intervals'!AP28   <- as written in U48  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.63
    V  ='Confidence intervals'!AS28   <- as written in V48  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.63
    W  ='Confidence intervals'!AV28   <- as written in W48  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.63
    X  ='Confidence intervals'!AY28   <- as written in X48  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.63
    Y  ='Confidence intervals'!BB28   <- as written in Y48  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.63
    Z  ='Confidence intervals'!BE28   <- as written in Z48  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.56
    AA  ='Confidence intervals'!BH28   <- as written in AA48  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.63
    AB  ='Confidence intervals'!BK28   <- as written in AB48  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.496
[49] E="Effect of SMC on under-five mortality" | F:H="-"
    I  ='Confidence intervals'!F29   <- as written in I49  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.7143254985
    J  ='Confidence intervals'!I29   <- as written in J49  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.7143254985
    K  ='Confidence intervals'!L29   <- as written in K49  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.7143254985
    L  ='Confidence intervals'!O29   <- as written in L49  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!R29   <- as written in M49  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!U29   <- as written in N49  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!X29   <- as written in O49  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AA29   <- as written in P49  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.5107657168
    Q  ='Confidence intervals'!AD29   <- as written in Q49  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.7143254985
    R  ='Confidence intervals'!AG29   <- as written in R49  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.7143254985
    S  ='Confidence intervals'!AJ29   <- as written in S49  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.7143254985
    T  ='Confidence intervals'!AM29   <- as written in T49  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.7143254985
    U  ='Confidence intervals'!AP29   <- as written in U49  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.7143254985
    V  ='Confidence intervals'!AS29   <- as written in V49  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.7143254985
    W  ='Confidence intervals'!AV29   <- as written in W49  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.7143254985
    X  ='Confidence intervals'!AY29   <- as written in X49  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.7143254985
    Y  ='Confidence intervals'!BB29   <- as written in Y49  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.7143254985
    Z  ='Confidence intervals'!BE29   <- as written in Z49  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.6349559987
    AA  ='Confidence intervals'!BH29   <- as written in AA49  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.7143254985
    AB  ='Confidence intervals'!BK29   <- as written in AB49  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.5107657168
[51] C="Adjustments for other benefits"
[52] E="Adjustment to account for mortalities averted among people age 5 and older" | F:H="-"
    I  ='Confidence intervals'!F32   <- as written in I52  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.02742859849
    J  ='Confidence intervals'!I32   <- as written in J52  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.02206820972
    K  ='Confidence intervals'!L32   <- as written in K52  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.04185406827
    L  ='Confidence intervals'!O32   <- as written in L52  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!R32   <- as written in M52  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!U32   <- as written in N52  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!X32   <- as written in O52  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AA32   <- as written in P52  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.05936136348
    Q  ='Confidence intervals'!AD32   <- as written in Q52  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.0110052855
    R  ='Confidence intervals'!AG32   <- as written in R52  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.03558698903
    S  ='Confidence intervals'!AJ32   <- as written in S52  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.04433453254
    T  ='Confidence intervals'!AM32   <- as written in T52  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.02075009665
    U  ='Confidence intervals'!AP32   <- as written in U52  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.0644571435
    V  ='Confidence intervals'!AS32   <- as written in V52  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.0365581803
    W  ='Confidence intervals'!AV32   <- as written in W52  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.07703610272
    X  ='Confidence intervals'!AY32   <- as written in X52  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.04118140202
    Y  ='Confidence intervals'!BB32   <- as written in Y52  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.01287047174
    Z  ='Confidence intervals'!BE32   <- as written in Z52  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.01440137644
    AA  ='Confidence intervals'!BH32   <- as written in AA52  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.05731966998
    AB  ='Confidence intervals'!BK32   <- as written in AB52  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.01330157072
[53] E="Adjustment to account for developmental benefits (long-term income increases)" | F:H="-"
    I  ='Confidence intervals'!F33   <- as written in I53  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.1543744047
    J  ='Confidence intervals'!I33   <- as written in J53  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.1338061224
    K  ='Confidence intervals'!L33   <- as written in K53  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.2094402915
    L  ='Confidence intervals'!O33   <- as written in L53  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!R33   <- as written in M53  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!U33   <- as written in N53  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!X33   <- as written in O53  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AA33   <- as written in P53  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.1854084717
    Q  ='Confidence intervals'!AD33   <- as written in Q53  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.1583897253
    R  ='Confidence intervals'!AG33   <- as written in R53  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.2159759536
    S  ='Confidence intervals'!AJ33   <- as written in S53  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.2163753211
    T  ='Confidence intervals'!AM33   <- as written in T53  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.1939998558
    U  ='Confidence intervals'!AP33   <- as written in U53  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.2362421225
    V  ='Confidence intervals'!AS33   <- as written in V53  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.2388624166
    W  ='Confidence intervals'!AV33   <- as written in W53  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.2425428828
    X  ='Confidence intervals'!AY33   <- as written in X53  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.2422330085
    Y  ='Confidence intervals'!BB33   <- as written in Y53  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.1339876709
    Z  ='Confidence intervals'!BE33   <- as written in Z53  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.1760686335
    AA  ='Confidence intervals'!BH33   <- as written in AA53  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.2409120904
    AB  ='Confidence intervals'!BK33   <- as written in AB53  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.2168688977
[55] C="Additional adjustments"
[56] E="Adjustment for additional program benefits and downsides" | F:H="-"
    I  ='Confidence intervals'!F36   <- as written in I56  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.04775
    J  ='Confidence intervals'!I36   <- as written in J56  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.10845
    K  ='Confidence intervals'!L36   <- as written in K56  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.02115
    L  ='Confidence intervals'!O36   <- as written in L56  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!R36   <- as written in M56  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!U36   <- as written in N56  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!X36   <- as written in O56  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AA36   <- as written in P56  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.1405
    Q  ='Confidence intervals'!AD36   <- as written in Q56  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.22165
    R  ='Confidence intervals'!AG36   <- as written in R56  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.22165
    S  ='Confidence intervals'!AJ36   <- as written in S56  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.22165
    T  ='Confidence intervals'!AM36   <- as written in T56  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.22165
    U  ='Confidence intervals'!AP36   <- as written in U56  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.22165
    V  ='Confidence intervals'!AS36   <- as written in V56  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.22165
    W  ='Confidence intervals'!AV36   <- as written in W56  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.22165
    X  ='Confidence intervals'!AY36   <- as written in X56  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.22165
    Y  ='Confidence intervals'!BB36   <- as written in Y56  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.22165
    Z  ='Confidence intervals'!BE36   <- as written in Z56  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.2046
    AA  ='Confidence intervals'!BH36   <- as written in AA56  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.16005
    AB  ='Confidence intervals'!BK36   <- as written in AB56  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.15455
[57] E="Adjustment for grantee-level factors" | F:H="-"
    I  ='Confidence intervals'!F37   <- as written in I57  (pattern 1 of 20 in this row)  fmt 0%
        values: I=-0.144
    J  ='Confidence intervals'!I37   <- as written in J57  (pattern 2 of 20 in this row)  fmt 0%
        values: J=-0.144
    K  ='Confidence intervals'!L37   <- as written in K57  (pattern 3 of 20 in this row)  fmt 0%
        values: K=-0.144
    L  ='Confidence intervals'!O37   <- as written in L57  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!R37   <- as written in M57  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!U37   <- as written in N57  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!X37   <- as written in O57  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AA37   <- as written in P57  (pattern 8 of 20 in this row)  fmt 0%
        values: P=-0.144
    Q  ='Confidence intervals'!AD37   <- as written in Q57  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=-0.144
    R  ='Confidence intervals'!AG37   <- as written in R57  (pattern 10 of 20 in this row)  fmt 0%
        values: R=-0.144
    S  ='Confidence intervals'!AJ37   <- as written in S57  (pattern 11 of 20 in this row)  fmt 0%
        values: S=-0.144
    T  ='Confidence intervals'!AM37   <- as written in T57  (pattern 12 of 20 in this row)  fmt 0%
        values: T=-0.144
    U  ='Confidence intervals'!AP37   <- as written in U57  (pattern 13 of 20 in this row)  fmt 0%
        values: U=-0.144
    V  ='Confidence intervals'!AS37   <- as written in V57  (pattern 14 of 20 in this row)  fmt 0%
        values: V=-0.144
    W  ='Confidence intervals'!AV37   <- as written in W57  (pattern 15 of 20 in this row)  fmt 0%
        values: W=-0.144
    X  ='Confidence intervals'!AY37   <- as written in X57  (pattern 16 of 20 in this row)  fmt 0%
        values: X=-0.144
    Y  ='Confidence intervals'!BB37   <- as written in Y57  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=-0.144
    Z  ='Confidence intervals'!BE37   <- as written in Z57  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=-0.144
    AA  ='Confidence intervals'!BH37   <- as written in AA57  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=-0.144
    AB  ='Confidence intervals'!BK37   <- as written in AB57  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=-0.144
[58] E="Adjustment for funging" | F:H="-"
    I  ='Confidence intervals'!F38   <- as written in I58  (pattern 1 of 20 in this row)  fmt 0%
        values: I=-0.6446176556
    J  ='Confidence intervals'!I38   <- as written in J58  (pattern 2 of 20 in this row)  fmt 0%
        values: J=-0.348755649
    K  ='Confidence intervals'!L38   <- as written in K58  (pattern 3 of 20 in this row)  fmt 0%
        values: K=-0.3759407588
    L  ='Confidence intervals'!O38   <- as written in L58  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!R38   <- as written in M58  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!U38   <- as written in N58  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!X38   <- as written in O58  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AA38   <- as written in P58  (pattern 8 of 20 in this row)  fmt 0%
        values: P=-0.1871211148
    Q  ='Confidence intervals'!AD38   <- as written in Q58  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=-0.3188488521
    R  ='Confidence intervals'!AG38   <- as written in R58  (pattern 10 of 20 in this row)  fmt 0%
        values: R=-0.179354114
    S  ='Confidence intervals'!AJ38   <- as written in S58  (pattern 11 of 20 in this row)  fmt 0%
        values: S=-0.1163503792
    T  ='Confidence intervals'!AM38   <- as written in T58  (pattern 12 of 20 in this row)  fmt 0%
        values: T=-0.3155218908
    U  ='Confidence intervals'!AP38   <- as written in U58  (pattern 13 of 20 in this row)  fmt 0%
        values: U=-0.1625028472
    V  ='Confidence intervals'!AS38   <- as written in V58  (pattern 14 of 20 in this row)  fmt 0%
        values: V=-0.280102314
    W  ='Confidence intervals'!AV38   <- as written in W58  (pattern 15 of 20 in this row)  fmt 0%
        values: W=-0.2419230378
    X  ='Confidence intervals'!AY38   <- as written in X58  (pattern 16 of 20 in this row)  fmt 0%
        values: X=-0.2793621966
    Y  ='Confidence intervals'!BB38   <- as written in Y58  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=-0.3088385738
    Z  ='Confidence intervals'!BE38   <- as written in Z58  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=-0.09630630617
    AA  ='Confidence intervals'!BH38   <- as written in AA58  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=-0.6662519475
    AB  ='Confidence intervals'!BK38   <- as written in AB58  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=-0.3794555959
[60] A="75th percentile values (from sensitivity analysis)"
[62] C="Under-five mortality benefits"
[63] E="Cost per person under age five reached" | F:H="-"
    I  ='Confidence intervals'!H26   <- as written in I63  (pattern 1 of 20 in this row)  fmt "$"#,##0.00
        values: I=6.966130404
    J  ='Confidence intervals'!K26   <- as written in J63  (pattern 2 of 20 in this row)  fmt "$"#,##0.00
        values: J=8.417857857
    K  ='Confidence intervals'!N26   <- as written in K63  (pattern 3 of 20 in this row)  fmt "$"#,##0.00
        values: K=16.02962141
    L  ='Confidence intervals'!Q26   <- as written in L63  (pattern 4 of 20 in this row)  fmt "$"#,##0.00
        values: L=-
    M  ='Confidence intervals'!T26   <- as written in M63  (pattern 5 of 20 in this row)  fmt "$"#,##0.00
        values: M=-
    N  ='Confidence intervals'!W26   <- as written in N63  (pattern 6 of 20 in this row)  fmt "$"#,##0.00
        values: N=-
    O  ='Confidence intervals'!Z26   <- as written in O63  (pattern 7 of 20 in this row)  fmt "$"#,##0.00
        values: O=-
    P  ='Confidence intervals'!AC26   <- as written in P63  (pattern 8 of 20 in this row)  fmt "$"#,##0.00
        values: P=12.81638715
    Q  ='Confidence intervals'!AF26   <- as written in Q63  (pattern 9 of 20 in this row)  fmt "$"#,##0.00
        values: Q=5.193662348
    R  ='Confidence intervals'!AI26   <- as written in R63  (pattern 10 of 20 in this row)  fmt "$"#,##0.00
        values: R=3.43549438
    S  ='Confidence intervals'!AL26   <- as written in S63  (pattern 11 of 20 in this row)  fmt "$"#,##0.00
        values: S=8.824749525
    T  ='Confidence intervals'!AO26   <- as written in T63  (pattern 12 of 20 in this row)  fmt "$"#,##0.00
        values: T=5.247460947
    U  ='Confidence intervals'!AR26   <- as written in U63  (pattern 13 of 20 in this row)  fmt "$"#,##0.00
        values: U=7.917801093
    V  ='Confidence intervals'!AU26   <- as written in V63  (pattern 14 of 20 in this row)  fmt "$"#,##0.00
        values: V=6.69520856
    W  ='Confidence intervals'!AX26   <- as written in W63  (pattern 15 of 20 in this row)  fmt "$"#,##0.00
        values: W=10.51555513
    X  ='Confidence intervals'!BA26   <- as written in X63  (pattern 16 of 20 in this row)  fmt "$"#,##0.00
        values: X=7.245889461
    Y  ='Confidence intervals'!BD26   <- as written in Y63  (pattern 17 of 20 in this row)  fmt "$"#,##0.00
        values: Y=4.613537773
    Z  ='Confidence intervals'!BG26   <- as written in Z63  (pattern 18 of 20 in this row)  fmt "$"#,##0.00
        values: Z=26.50545337
    AA  ='Confidence intervals'!BJ26   <- as written in AA63  (pattern 19 of 20 in this row)  fmt "$"#,##0.00
        values: AA=8.72800638
    AB  ='Confidence intervals'!BM26   <- as written in AB63  (pattern 20 of 20 in this row)  fmt "$"#,##0.00
        values: AB=13.01912886
[64] E="Malaria-attributable mortality rate among people under five" | F:H="-"
    I  ='Confidence intervals'!H27   <- as written in I64  (pattern 1 of 20 in this row)  fmt 0.00%
        values: I=0.01077297008
    J  ='Confidence intervals'!K27   <- as written in J64  (pattern 2 of 20 in this row)  fmt 0.00%
        values: J=0.00695782096
    K  ='Confidence intervals'!N27   <- as written in K64  (pattern 3 of 20 in this row)  fmt 0.00%
        values: K=0.005732048201
    L  ='Confidence intervals'!Q27   <- as written in L64  (pattern 4 of 20 in this row)  fmt 0.00%
        values: L=-
    M  ='Confidence intervals'!T27   <- as written in M64  (pattern 5 of 20 in this row)  fmt 0.00%
        values: M=-
    N  ='Confidence intervals'!W27   <- as written in N64  (pattern 6 of 20 in this row)  fmt 0.00%
        values: N=-
    O  ='Confidence intervals'!Z27   <- as written in O64  (pattern 7 of 20 in this row)  fmt 0.00%
        values: O=-
    P  ='Confidence intervals'!AC27   <- as written in P64  (pattern 8 of 20 in this row)  fmt 0.00%
        values: P=0.007231444306
    Q  ='Confidence intervals'!AF27   <- as written in Q64  (pattern 9 of 20 in this row)  fmt 0.00%
        values: Q=0.01083903533
    R  ='Confidence intervals'!AI27   <- as written in R64  (pattern 10 of 20 in this row)  fmt 0.00%
        values: R=0.004903944915
    S  ='Confidence intervals'!AL27   <- as written in S64  (pattern 11 of 20 in this row)  fmt 0.00%
        values: S=0.003801662472
    T  ='Confidence intervals'!AO27   <- as written in T64  (pattern 12 of 20 in this row)  fmt 0.00%
        values: T=0.008366169288
    U  ='Confidence intervals'!AR27   <- as written in U64  (pattern 13 of 20 in this row)  fmt 0.00%
        values: U=0.005685703942
    V  ='Confidence intervals'!AU27   <- as written in V64  (pattern 14 of 20 in this row)  fmt 0.00%
        values: V=0.004786034944
    W  ='Confidence intervals'!AX27   <- as written in W64  (pattern 15 of 20 in this row)  fmt 0.00%
        values: W=0.005604477916
    X  ='Confidence intervals'!BA27   <- as written in X64  (pattern 16 of 20 in this row)  fmt 0.00%
        values: X=0.005050127452
    Y  ='Confidence intervals'!BD27   <- as written in Y64  (pattern 17 of 20 in this row)  fmt 0.00%
        values: Y=0.008763618839
    Z  ='Confidence intervals'!BG27   <- as written in Z64  (pattern 18 of 20 in this row)  fmt 0.00%
        values: Z=0.007701796077
    AA  ='Confidence intervals'!BJ27   <- as written in AA64  (pattern 19 of 20 in this row)  fmt 0.00%
        values: AA=0.004215818405
    AB  ='Confidence intervals'!BM27   <- as written in AB64  (pattern 20 of 20 in this row)  fmt 0.00%
        values: AB=0.006691739295
[65] E="Proportion of malaria mortality occurring during the SMC season" | F:H="-"
    I  ='Confidence intervals'!H28   <- as written in I65  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.77
    J  ='Confidence intervals'!K28   <- as written in J65  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.77
    K  ='Confidence intervals'!N28   <- as written in K65  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.77
    L  ='Confidence intervals'!Q28   <- as written in L65  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!T28   <- as written in M65  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!W28   <- as written in N65  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!Z28   <- as written in O65  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AC28   <- as written in P65  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.618
    Q  ='Confidence intervals'!AF28   <- as written in Q65  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.77
    R  ='Confidence intervals'!AI28   <- as written in R65  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.77
    S  ='Confidence intervals'!AL28   <- as written in S65  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.77
    T  ='Confidence intervals'!AO28   <- as written in T65  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.77
    U  ='Confidence intervals'!AR28   <- as written in U65  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.77
    V  ='Confidence intervals'!AU28   <- as written in V65  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.77
    W  ='Confidence intervals'!AX28   <- as written in W65  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.77
    X  ='Confidence intervals'!BA28   <- as written in X65  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.77
    Y  ='Confidence intervals'!BD28   <- as written in Y65  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.77
    Z  ='Confidence intervals'!BG28   <- as written in Z65  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.84
    AA  ='Confidence intervals'!BJ28   <- as written in AA65  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.77
    AB  ='Confidence intervals'!BM28   <- as written in AB65  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.744
[66] E="Effect of SMC on under-five mortality" | F:H="-"
    I  ='Confidence intervals'!H29   <- as written in I66  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.8730644982
    J  ='Confidence intervals'!K29   <- as written in J66  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.8730644982
    K  ='Confidence intervals'!N29   <- as written in K66  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.8730644982
    L  ='Confidence intervals'!Q29   <- as written in L66  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!T29   <- as written in M66  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!W29   <- as written in N66  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!Z29   <- as written in O66  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AC29   <- as written in P66  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.7661485752
    Q  ='Confidence intervals'!AF29   <- as written in Q66  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.8730644982
    R  ='Confidence intervals'!AI29   <- as written in R66  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.8730644982
    S  ='Confidence intervals'!AL29   <- as written in S66  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.8730644982
    T  ='Confidence intervals'!AO29   <- as written in T66  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.8730644982
    U  ='Confidence intervals'!AR29   <- as written in U66  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.8730644982
    V  ='Confidence intervals'!AU29   <- as written in V66  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.8730644982
    W  ='Confidence intervals'!AX29   <- as written in W66  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.8730644982
    X  ='Confidence intervals'!BA29   <- as written in X66  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.8730644982
    Y  ='Confidence intervals'!BD29   <- as written in Y66  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.8730644982
    Z  ='Confidence intervals'!BG29   <- as written in Z66  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.952433998
    AA  ='Confidence intervals'!BJ29   <- as written in AA66  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.8730644982
    AB  ='Confidence intervals'!BM29   <- as written in AB66  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.7661485752
[68] C="Adjustments for other benefits"
[69] E="Adjustment to account for mortalities averted among people age 5 and older" | F:H="-"
    I  ='Confidence intervals'!H32   <- as written in I69  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.1097143939
    J  ='Confidence intervals'!K32   <- as written in J69  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.08827283888
    K  ='Confidence intervals'!N32   <- as written in K69  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.1674162731
    L  ='Confidence intervals'!Q32   <- as written in L69  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!T32   <- as written in M69  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!W32   <- as written in N69  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!Z32   <- as written in O69  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AC32   <- as written in P69  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.2374454539
    Q  ='Confidence intervals'!AF32   <- as written in Q69  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.044021142
    R  ='Confidence intervals'!AI32   <- as written in R69  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.1423479561
    S  ='Confidence intervals'!AL32   <- as written in S69  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.1773381302
    T  ='Confidence intervals'!AO32   <- as written in T69  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.08300038661
    U  ='Confidence intervals'!AR32   <- as written in U69  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.257828574
    V  ='Confidence intervals'!AU32   <- as written in V69  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.1462327212
    W  ='Confidence intervals'!AX32   <- as written in W69  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.3081444109
    X  ='Confidence intervals'!BA32   <- as written in X69  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.1647256081
    Y  ='Confidence intervals'!BD32   <- as written in Y69  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.05148188696
    Z  ='Confidence intervals'!BG32   <- as written in Z69  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.05760550577
    AA  ='Confidence intervals'!BJ32   <- as written in AA69  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.2292786799
    AB  ='Confidence intervals'!BM32   <- as written in AB69  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.05320628287
[70] E="Adjustment to account for developmental benefits (long-term income increases)" | F:H="-"
    I  ='Confidence intervals'!H33   <- as written in I70  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.406987067
    J  ='Confidence intervals'!K33   <- as written in J70  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.3527615954
    K  ='Confidence intervals'!N33   <- as written in K70  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.5521607685
    L  ='Confidence intervals'!Q33   <- as written in L70  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!T33   <- as written in M70  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!W33   <- as written in N70  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!Z33   <- as written in O70  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AC33   <- as written in P70  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.4888041526
    Q  ='Confidence intervals'!AF33   <- as written in Q70  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.4175729122
    R  ='Confidence intervals'!AI33   <- as written in R70  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.5693911504
    S  ='Confidence intervals'!AL33   <- as written in S70  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.5704440284
    T  ='Confidence intervals'!AO33   <- as written in T70  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.5114541653
    U  ='Confidence intervals'!AR33   <- as written in U70  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.622820141
    V  ='Confidence intervals'!AU33   <- as written in V70  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.6297281892
    W  ='Confidence intervals'!AX33   <- as written in W70  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.6394312364
    X  ='Confidence intervals'!BA33   <- as written in X70  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.6386142951
    Y  ='Confidence intervals'!BD33   <- as written in Y70  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.3532402234
    Z  ='Confidence intervals'!BG33   <- as written in Z70  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.4641809429
    AA  ='Confidence intervals'!BJ33   <- as written in AA70  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.6351318747
    AB  ='Confidence intervals'!BM33   <- as written in AB70  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.5717452758
[72] C="Additional adjustments"
[73] E="Adjustment for additional program benefits and downsides" | F:H="-"
    I  ='Confidence intervals'!H36   <- as written in I73  (pattern 1 of 20 in this row)  fmt 0%
        values: I=0.33425
    J  ='Confidence intervals'!K36   <- as written in J73  (pattern 2 of 20 in this row)  fmt 0%
        values: J=0.37355
    K  ='Confidence intervals'!N36   <- as written in K73  (pattern 3 of 20 in this row)  fmt 0%
        values: K=0.26085
    L  ='Confidence intervals'!Q36   <- as written in L73  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!T36   <- as written in M73  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!W36   <- as written in N73  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!Z36   <- as written in O73  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AC36   <- as written in P73  (pattern 8 of 20 in this row)  fmt 0%
        values: P=0.4215
    Q  ='Confidence intervals'!AF36   <- as written in Q73  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=0.46035
    R  ='Confidence intervals'!AI36   <- as written in R73  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0.46035
    S  ='Confidence intervals'!AL36   <- as written in S73  (pattern 11 of 20 in this row)  fmt 0%
        values: S=0.46035
    T  ='Confidence intervals'!AO36   <- as written in T73  (pattern 12 of 20 in this row)  fmt 0%
        values: T=0.46035
    U  ='Confidence intervals'!AR36   <- as written in U73  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0.46035
    V  ='Confidence intervals'!AU36   <- as written in V73  (pattern 14 of 20 in this row)  fmt 0%
        values: V=0.46035
    W  ='Confidence intervals'!AX36   <- as written in W73  (pattern 15 of 20 in this row)  fmt 0%
        values: W=0.46035
    X  ='Confidence intervals'!BA36   <- as written in X73  (pattern 16 of 20 in this row)  fmt 0%
        values: X=0.46035
    Y  ='Confidence intervals'!BD36   <- as written in Y73  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=0.46035
    Z  ='Confidence intervals'!BG36   <- as written in Z73  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=0.4774
    AA  ='Confidence intervals'!BJ36   <- as written in AA73  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=0.42195
    AB  ='Confidence intervals'!BM36   <- as written in AB73  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=0.40745
[74] E="Adjustment for grantee-level factors" | F:H="-"
    I  ='Confidence intervals'!H37   <- as written in I74  (pattern 1 of 20 in this row)  fmt 0%
        values: I=-0.016
    J  ='Confidence intervals'!K37   <- as written in J74  (pattern 2 of 20 in this row)  fmt 0%
        values: J=-0.016
    K  ='Confidence intervals'!N37   <- as written in K74  (pattern 3 of 20 in this row)  fmt 0%
        values: K=-0.016
    L  ='Confidence intervals'!Q37   <- as written in L74  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!T37   <- as written in M74  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!W37   <- as written in N74  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!Z37   <- as written in O74  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AC37   <- as written in P74  (pattern 8 of 20 in this row)  fmt 0%
        values: P=-0.016
    Q  ='Confidence intervals'!AF37   <- as written in Q74  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=-0.016
    R  ='Confidence intervals'!AI37   <- as written in R74  (pattern 10 of 20 in this row)  fmt 0%
        values: R=-0.016
    S  ='Confidence intervals'!AL37   <- as written in S74  (pattern 11 of 20 in this row)  fmt 0%
        values: S=-0.016
    T  ='Confidence intervals'!AO37   <- as written in T74  (pattern 12 of 20 in this row)  fmt 0%
        values: T=-0.016
    U  ='Confidence intervals'!AR37   <- as written in U74  (pattern 13 of 20 in this row)  fmt 0%
        values: U=-0.016
    V  ='Confidence intervals'!AU37   <- as written in V74  (pattern 14 of 20 in this row)  fmt 0%
        values: V=-0.016
    W  ='Confidence intervals'!AX37   <- as written in W74  (pattern 15 of 20 in this row)  fmt 0%
        values: W=-0.016
    X  ='Confidence intervals'!BA37   <- as written in X74  (pattern 16 of 20 in this row)  fmt 0%
        values: X=-0.016
    Y  ='Confidence intervals'!BD37   <- as written in Y74  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=-0.016
    Z  ='Confidence intervals'!BG37   <- as written in Z74  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=-0.016
    AA  ='Confidence intervals'!BJ37   <- as written in AA74  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=-0.016
    AB  ='Confidence intervals'!BM37   <- as written in AB74  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=-0.016
[75] E="Adjustment for funging" | F:H="-"
    I  ='Confidence intervals'!H38   <- as written in I75  (pattern 1 of 20 in this row)  fmt 0%
        values: I=-0.2148725519
    J  ='Confidence intervals'!K38   <- as written in J75  (pattern 2 of 20 in this row)  fmt 0%
        values: J=-0.08718891225
    K  ='Confidence intervals'!N38   <- as written in K75  (pattern 3 of 20 in this row)  fmt 0%
        values: K=-0.06634248684
    L  ='Confidence intervals'!Q38   <- as written in L75  (pattern 4 of 20 in this row)  fmt 0%
        values: L=-
    M  ='Confidence intervals'!T38   <- as written in M75  (pattern 5 of 20 in this row)  fmt 0%
        values: M=-
    N  ='Confidence intervals'!W38   <- as written in N75  (pattern 6 of 20 in this row)  fmt 0%
        values: N=-
    O  ='Confidence intervals'!Z38   <- as written in O75  (pattern 7 of 20 in this row)  fmt 0%
        values: O=-
    P  ='Confidence intervals'!AC38   <- as written in P75  (pattern 8 of 20 in this row)  fmt 0%
        values: P=-0.01517198228
    Q  ='Confidence intervals'!AF38   <- as written in Q75  (pattern 9 of 20 in this row)  fmt 0%
        values: Q=-0.04554983602
    R  ='Confidence intervals'!AI38   <- as written in R75  (pattern 10 of 20 in this row)  fmt 0%
        values: R=0
    S  ='Confidence intervals'!AL38   <- as written in S75  (pattern 11 of 20 in this row)  fmt 0%
        values: S=-0.01662148275
    T  ='Confidence intervals'!AO38   <- as written in T75  (pattern 12 of 20 in this row)  fmt 0%
        values: T=-0.04507455583
    U  ='Confidence intervals'!AR38   <- as written in U75  (pattern 13 of 20 in this row)  fmt 0%
        values: U=0
    V  ='Confidence intervals'!AU38   <- as written in V75  (pattern 14 of 20 in this row)  fmt 0%
        values: V=-0.04001461628
    W  ='Confidence intervals'!AX38   <- as written in W75  (pattern 15 of 20 in this row)  fmt 0%
        values: W=-0.06048075944
    X  ='Confidence intervals'!BA38   <- as written in X75  (pattern 16 of 20 in this row)  fmt 0%
        values: X=-0.03990888523
    Y  ='Confidence intervals'!BD38   <- as written in Y75  (pattern 17 of 20 in this row)  fmt 0%
        values: Y=-0.05450092479
    Z  ='Confidence intervals'!BG38   <- as written in Z75  (pattern 18 of 20 in this row)  fmt 0%
        values: Z=-0.01070070069
    AA  ='Confidence intervals'!BJ38   <- as written in AA75  (pattern 19 of 20 in this row)  fmt 0%
        values: AA=-0.2220839825
    AB  ='Confidence intervals'!BM38   <- as written in AB75  (pattern 20 of 20 in this row)  fmt 0%
        values: AB=-0.04216173288
[77] A="Copy of simple CEA (for sensitivity analysis)"
[79] C="Grant"
[80] E="Grant size" | F="$" | G="input" | H="-"
    I:AB  entered values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000  fmt "$"#,##0
[82] C="Under-five mortality benefits"
[83] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AB  entered values: I=6.332845822, J=7.014881547, K=11.44972958, L=7.31518434, M=7.31518434, N=7.31518434, O=7.31518434, P=10.68032262, Q=3.995124883, R=2.642687984, S=6.788268865, T=4.036508421, U=6.090616225, V=5.15016043, W=8.088888562, X=5.573761124, Y=3.54887521, Z=21.20436269, AA=7.27333865, AB=10.01471451  fmt "$"#,##0.00
[84] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AB  =IFERROR($H80/I83,I80/I83)   <- as written in I84  fmt #,##0
        values: I=157906.8918, J=142554.0821, K=87338.30724, L=136701.9549, M=136701.9549, N=136701.9549, O=136701.9549, P=93630.13039, Q=250305.0666, R=378402.5984, S=147312.963, T=247738.8614, U=164186.999, V=194168.7086, W=123626.3786, X=179412.0663, Y=281779.4204, Z=47160.10637, AA=137488.4421, AB=99853.07111
[85] E="Proportion of reached children who would have received SMC in the absence of the program" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt 0%
[86] E="Number of additional children receiving SMC as a result of the program" | F="#" | G="calc" | H="-"
    I:AB  =I84*(1-I85)   <- as written in I86  fmt #,##0
        values: I=157906.8918, J=142554.0821, K=87338.30724, L=136701.9549, M=136701.9549, N=136701.9549, O=136701.9549, P=93630.13039, Q=250305.0666, R=378402.5984, S=147312.963, T=247738.8614, U=164186.999, V=194168.7086, W=123626.3786, X=179412.0663, Y=281779.4204, Z=47160.10637, AA=137488.4421, AB=99853.07111
[87] E="Malaria-attributable mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0.007181980053, J=0.004092835859, K=0.003821365468, L=0.003166128883, M=0.003720871189, N=0.004672746563, O=0.005564684601, P=0.004820962871, Q=0.006569112323, R=0.00326929661, S=0.002534441648, T=0.005577446192, U=0.003790469295, V=0.003190689963, W=0.003736318611, X=0.003366751635, Y=0.005842412559, Z=0.004667755198, AA=0.002810545603, AB=0.00418233706  fmt 0.00%
[88] E="Proportion of malaria mortality occurring during the SMC season" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0.7, J=0.7, K=0.7, L=0.515, M=0.515, N=0.515, O=0.515, P=0.515, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.62  fmt 0%
[89] E="Effect of SMC on under-five mortality" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.638457146, M=0.638457146, N=0.638457146, O=0.638457146, P=0.638457146, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.638457146  fmt 0%
[90] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:AB  =I84*I87*I88*I89   <- as written in I90  fmt #,##0
        values: I=630.0818407, J=324.1571978, K=185.4278781, L=142.3122537, M=167.2470023, N=210.0322251, O=250.1233638, P=148.4186224, Q=913.5409336, R=687.3217982, S=207.4316132, T=767.6817386, U=345.766912, V=344.203698, W=256.6295925, X=335.5941727, Y=914.6462882, Z=122.3022736, AA=214.6883662, AB=165.3118167
[92] C="Initial cost-effectiveness estimate"
[93] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:AB  =IFERROR($H80/I90,I80/I90)   <- as written in I93  fmt "$"#,##0
        values: I=1587.095414, J=3084.923015, K=5392.932338, L=7026.801798, M=5979.180412, N=4761.174146, O=3998.027152, P=6737.698975, Q=1094.641699, R=1454.922574, S=4820.865945, T=1302.623144, U=2892.121731, V=2905.25641, W=3896.666749, X=2979.789524, Y=1093.318819, Z=8176.462877, AA=4657.914249, AB=6049.174341
[94] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input" | I:AB="-"
    H  entered values: H=116.25262  fmt 0
[95] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =IFERROR(((I90*$H94)/$H80)/'Main CEA'!$H$135,((I90*$H94)/I80)/'Main CEA'!$H$135)   <- as written in I95  fmt #,##0.0
        values: I=21.83594121, J=11.23390178, K=6.426137024, L=4.931933924, M=5.796065644, N=7.278818438, O=8.668205804, P=5.143554542, Q=31.65942078, R=23.81963327, S=7.188692355, T=26.60456504, U=11.98280204, V=11.92862773, W=8.893683857, X=11.63025841, Y=31.69772764, Z=4.238473615, AA=7.44018037, AB=5.729000391
[97] C="Adjustments for other benefits"
[98] E="Adjustment to account for mortalities averted among people age 5 and older" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0.06857149621, J=0.0551705243, K=0.1046351707, L=0.02957330075, M=0.02955908324, N=0.02956301138, O=0.02958346881, P=0.1484034087, Q=0.02751321375, R=0.08896747258, S=0.1108363314, T=0.05187524163, U=0.1611428588, V=0.09139545074, W=0.1925902568, X=0.1029535051, Y=0.03217617935, Z=0.03600344111, AA=0.143299175, AB=0.03325392679  fmt 0%
[99] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0.2806807359, J=0.2432838589, K=0.38080053, L=0.5082250251, M=0.5180021847, N=0.4355717627, O=0.3554357073, P=0.3371063121, Q=0.2879813188, R=0.392683552, S=0.3934096747, T=0.3527270106, U=0.4295311317, V=0.4342953029, W=0.4409870596, X=0.4404236518, Y=0.2436139472, Z=0.3201247882, AA=0.4380219825, AB=0.3943070868  fmt 0%
[101] C="Percentage of program impact coming from different benefits"
[102] E="Mortalities averted for people under age five" | F="%" | G="calc" | H="-"
    I:AB  =1-SUM(I103:I104)   <- as written in I102  fmt 0%
        values: I=0.7307276447, J=0.7622668858, K=0.6556169729, L=0.6439862367, M=0.6398472812, N=0.6765846823, O=0.7165714763, P=0.6512377814, Q=0.7556192623, R=0.6593752565, S=0.6460573964, T=0.7027900514, U=0.6024496089, V=0.6388211476, W=0.5819004088, X=0.6294374096, Y=0.7790414828, Z=0.7311791792, AA=0.6082394502, AB=0.6941199084
[103] E="Mortalities averted for people over age five" | F="%" | G="calc" | H="-"
    I:AB  =I98/(1*(1+I98)*(1+I99))   <- as written in I103  fmt 0%
        values: I=0.05010708792, J=0.04205466375, K=0.06860059385, L=0.01904479866, M=0.01891329905, N=0.02000188066, O=0.02119866992, P=0.09664590663, Q=0.02078951428, R=0.05866295006, S=0.07160663167, T=0.03645740373, U=0.09708045224, V=0.05838534673, W=0.1120683492, X=0.06480278753, Y=0.02506657847, Z=0.02632496652, AA=0.08716021139, AB=0.02308221262
[104] E="Developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:AB  =I99/(1*(1+I99))   <- as written in I104  fmt 0%
        values: I=0.2191652674, J=0.1956784504, K=0.2757824332, L=0.3369689646, M=0.3412394198, N=0.3034134371, O=0.2622298537, P=0.252116312, Q=0.2235912234, R=0.2819617934, S=0.2823359719, T=0.2607525449, U=0.3004699389, V=0.3027935056, W=0.306031242, X=0.3057598028, Y=0.1958919388, Z=0.2424958542, AA=0.3046003384, AB=0.282797879
[106] C="Supplemental adjustments"
[107] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0.191, J=0.241, K=0.141, L=0.281, M=0.281, N=0.281, O=0.281, P=0.281, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.281  fmt 0%
[108] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AB  entered values: I=-0.08, J=-0.08, K=-0.08, L=-0.08, M=-0.08, N=-0.08, O=-0.08, P=-0.08, Q=-0.08, R=-0.08, S=-0.08, T=-0.08, U=-0.08, V=-0.08, W=-0.08, X=-0.08, Y=-0.08, Z=-0.08, AA=-0.08, AB=-0.08  fmt 0%
[109] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AB  entered values: I=-0.002715600358, J=-0.006794768606, K=-0.00905048004, L=-0.01673848395, M=-0.01415141338, N=-0.01191565879, O=-0.01059710132, P=-0.01528414288, Q=-0.002752233494, R=-0.003591164504, S=-0.0116589363, T=-0.003046173559, U=-0.006522289429, V=-0.006175526671, W=-0.007544877222, X=-0.006240916742, Y=-0.002834116226, Z=-0.01685976315, AA=-0.00428173624, AB=-0.01110565619  fmt 0%
[110] E="Adjustment for funging" | F="%" | G="input" | H="-"
    I:AB  entered values: I=-0.4297451037, J=-0.2179722806, K=-0.2211416228, L=-0.07353966469, M=-0.08535723933, N=-0.09557002477, O=-0.1015931119, P=-0.1011465485, Q=-0.1821993441, R=-0.08967705699, S=-0.06648593099, T=-0.1802982233, U=-0.08125142359, V=-0.1600584651, W=-0.1512018986, X=-0.1596355409, Y=-0.1816697493, Z=-0.05350350343, AA=-0.444167965, AB=-0.2108086644  fmt 0%
[112] C="Final cost-effectiveness estimate"
[113] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =IFERROR(IF(I110<>"-",I95/I102*(1+I107)*(1+I108)*(1+SUM(I109:I110)),"-"),"-")   <- as written in I113  fmt #,##0.0
        values: I=18.58283217, J=13.0441385, K=7.920555242, L=8.210814627, M=9.613321522, N=11.31594619, O=12.65687767, P=8.224345383, Q=42.13082475, R=40.41083897, S=12.65488137, T=38.14047605, U=22.38498696, V=19.20755083, W=15.86267302, X=19.0144513, Y=40.93606162, Z=6.648375632, AA=8.013238575, AB=7.568481094
[115] A="Cost-effectiveness estimates from 25th percentile values (for sensitivity analysis)"
[117] C="Under-five mortality benefits"
[118] E="Cost per person under age five reached" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=20.6475913, J=16.30517313, K=13.2009254, P=10.28043173, Q=60.1868925, R=57.72976996, S=18.07840196, T=54.48639435, U=31.9785528, V=27.43935832, W=22.66096146, X=27.16350185, Y=58.48008802, Z=8.864500842, AA=10.01654822, AB=10.81211585  fmt #,##0.0
[119] E="Malaria-attributable mortality rate among people under five" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=9.291416083, J=3.913241551, K=3.960277621, P=4.112172692, Q=14.74578866, R=20.20541949, S=6.327440687, T=19.07023802, U=11.19249348, V=9.603775413, W=7.931336511, X=9.507225649, Y=20.46803081, Z=2.326931471, AA=4.006619287, AB=3.027392437  fmt #,##0.0
[120] E="Proportion of malaria mortality occurring during the SMC season" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=16.72454895, J=11.73972465, K=7.128499718, P=6.579476307, Q=37.91774228, R=36.36975507, S=11.38939324, T=34.32642844, U=20.14648827, V=17.28679574, W=14.27640572, X=17.11300617, Y=36.84245546, Z=5.318700505, AA=7.211914717, AB=6.054784875  fmt #,##0.0
[121] E="Effect of SMC on under-five mortality" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=16.72454895, J=11.73972465, K=7.128499718, P=6.579476307, Q=37.91774228, R=36.36975507, S=11.38939324, T=34.32642844, U=20.14648827, V=17.28679574, W=14.27640572, X=17.11300617, Y=36.84245546, Z=5.318700505, AA=7.211914717, AB=6.054784875  fmt #,##0.0
[123] C="Adjustments for other benefits"
[124] E="Adjustment to account for mortalities averted among people age 5 and older" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=17.86734278, J=12.63492391, K=7.47039649, P=7.586666561, Q=41.45395498, R=38.42992569, S=11.89727888, T=37.01189368, U=20.5210402, V=18.24246557, W=14.32568431, X=17.9495264, Y=40.17039811, Z=6.509748061, AA=7.410619155, AB=7.422332092  fmt #,##0.0
[125] E="Adjustment to account for developmental benefits (long-term income increases)" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=16.75011204, J=11.89553294, K=6.937597743, P=7.291274151, Q=37.89178756, R=35.28339829, S=11.04706367, T=33.66512426, U=19.35827991, V=16.59038608, W=13.67815993, X=16.3982166, Y=37.3274916, Z=5.922884044, AA=6.914862743, AB=6.605323414  fmt #,##0.0
[127] C="Additional adjustments"
[128] E="Adjustment for additional program benefits and downsides" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=16.34774341, J=11.65090679, K=7.088584562, P=7.322299695, Q=38.38114993, R=36.81424417, S=11.5285875, T=34.74594524, U=20.39270643, V=17.49806448, W=14.45088329, X=17.32215095, Y=37.29272161, Z=5.972135187, AA=7.200431765, AB=6.821381613  fmt #,##0.0
[129] E="Adjustment for grantee-level factors" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=17.29011341, J=12.13672017, K=7.369560095, P=7.652217009, Q=39.19998477, R=37.59965017, S=11.7745418, T=35.48722554, U=20.82777048, V=17.87137338, W=14.75918272, X=17.69170686, Y=38.08833559, Z=6.185879936, AA=7.455795891, AB=7.041978061  fmt #,##0.0
[130] E="Adjustment for funging" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=11.54730071, J=10.84356593, K=6.327826573, P=7.424086116, Q=35.06724875, R=36.41414977, S=11.97036094, T=31.82509043, U=20.3911702, V=16.44208869, W=14.15203498, X=16.28519532, Y=34.55247423, Z=6.342267772, AA=4.786675305, AB=5.928043355  fmt #,##0.0
[132] A="Cost-effectiveness estimates from 75th percentile values (for sensitivity analysis)"
[134] C="Under-five mortality benefits"
[135] E="Cost per person under age five reached" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=16.89348379, J=10.87011542, K=5.657539459, P=6.853621153, Q=32.40832673, R=31.08526075, S=9.734524134, T=29.33882773, U=17.21922074, V=14.7750391, W=12.20205617, X=14.626501, Y=31.48927817, Z=5.318700505, AA=6.677698812, AB=5.821908534  fmt #,##0.0
[136] E="Malaria-attributable mortality rate among people under five" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=27.87424825, J=22.17503546, K=11.88083286, P=12.33651807, Q=69.51586084, R=60.61625846, S=18.98232206, T=57.21071407, U=33.57748044, V=28.81132624, W=23.79400953, X=28.52167695, Y=61.40409243, Z=10.96981979, AA=12.01985786, AB=12.10956975  fmt #,##0.0
[137] E="Proportion of malaria mortality occurring during the SMC season" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=20.44111538, J=14.34855236, K=8.712610766, P=9.86921446, Q=46.34390723, R=44.45192287, S=13.92036951, T=41.95452365, U=24.62348566, V=21.12830591, W=17.44894032, X=20.91589643, Y=45.02966778, Z=7.978050758, AA=8.814562432, AB=9.082177312  fmt #,##0.0
[138] E="Effect of SMC on under-five mortality" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=20.44111538, J=14.34855236, K=8.712610766, P=9.86921446, Q=46.34390723, R=44.45192287, S=13.92036951, T=41.95452365, U=24.62348566, V=21.12830591, W=17.44894032, X=20.91589643, Y=45.02966778, Z=7.978050758, AA=8.814562432, AB=9.082177312  fmt #,##0.0
[140] C="Adjustments for other benefits"
[141] E="Adjustment to account for mortalities averted among people age 5 and older" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=19.29832155, J=13.4533531, K=8.370713994, P=8.862024206, Q=42.80769452, R=42.39175225, S=13.41248387, T=39.26905841, U=24.24893373, V=20.17263608, W=17.39966173, X=20.07937619, Y=41.70172513, Z=6.787003202, AA=8.615857995, AB=7.714630095  fmt #,##0.0
[142] E="Adjustment to account for developmental benefits (long-term income increases)" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=20.41555229, J=14.19274407, K=8.903512741, P=9.157416615, Q=46.36986194, R=45.53827965, S=14.26269908, T=42.61582783, U=25.41169401, V=21.82471557, W=18.04718611, X=21.63068599, Y=44.54463163, Z=7.373867219, AA=9.111614407, AB=8.531638774  fmt #,##0.0
[144] C="Additional adjustments"
[145] E="Adjustment for additional program benefits and downsides" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=20.81792092, J=14.43737022, K=8.752525922, P=9.126391071, Q=45.88049957, R=44.00743377, S=13.78117525, T=41.53500686, U=24.3772675, V=20.91703717, W=17.27446275, X=20.70675164, Y=44.57940163, Z=7.324616076, AA=8.826045385, AB=8.315580574  fmt #,##0.0
[146] E="Adjustment for grantee-level factors" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=19.87555093, J=13.95155684, K=8.471550389, P=8.796473758, Q=45.06166473, R=43.22202777, S=13.53522095, T=40.79372655, U=23.94220345, V=20.54372827, W=16.96616332, X=20.33719574, Y=43.78378764, Z=7.110871328, AA=8.570681258, AB=8.094984126  fmt #,##0.0
[147] E="Adjustment for funging" | F:H="-" | L:O="-"
    I:K,P:AB  entered values: I=25.61836362, J=15.24471108, K=9.513283912, P=9.02460465, Q=49.19440075, R=44.40752817, S=13.33940181, T=44.45586166, U=24.37880372, V=21.97301296, W=17.57331106, X=21.74370727, Y=47.319649, Z=6.954483491, AA=11.23980184, AB=9.208918833  fmt #,##0.0
```
