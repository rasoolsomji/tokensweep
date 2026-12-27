# Results (observational)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results" | B="Median Result" | C="Andrew" | D="Caitlin" | E="Chelsea" | F="Chris" | G="Elie" | H="Holden" | I="Isabel" | J="James" | K="Josh" | L="Natalie" | M="Sophie" | N="Anyone"
[2] A="Total units of value per $10,000 donated with CMAM"
    C:M  =iferror(index('CMAM (observational)'!$A$1:$AAJ$93,match("Total units of value per $10,000 donated",'CMAM (observational)'!$A$1:$A$93,0),match(C$1,'CMAM (observational)'!$A$1:$AAJ$1,0)),"n/a")   <- as written in C2  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=40.19891892, D=200.9945946, E=401.9891892, F=251.2432432, G=75.37297297, H=50.24864865, I=180.8951351, J=153.3588757, K=50.24864865, L=251.2432432, M=0.7178378378
    N  =iferror(index('[Intervention]'!$A$1:$AAJ$93,match("Total units of value per $10,000 donated",'[Intervention]'!$A$1:$A$93,0),match(N$1,'[Intervention]'!$A$1:$AAJ$1,0)),"n/a")   <- as written in N2  (pattern 2 of 2 in this row)  fmt 0.0
        values: N=n/a
[3] A="Total units of value per $10,000 donated with GiveDirectly (according to the linked CEA)"
    C:N  =index($A$1:$Z$100,match("Total units of value per $10,000 donated",$A$1:$A$100,0)+1, match(C$1,$A$7:$Z$7,0))   <- as written in C3  fmt 0
        values: C=10.13052283, D=17.31908689, E=35.83031928, F=16.01464634, G=12.45209997, H=12.74727174, I=39.95060834, J=18.99473032, K=10.86265902, L=44.35421606, M=0.6302345637, N=n/a
[4] A="CMAM vs. Cash"
    B  =iferror(median(C4:M4),"n/a")   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=5.664472637
    C:M  =C2/C3   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.968099137, D=11.60538058, E=11.21924664, F=15.68834166, G=6.053033074, H=3.941913978, I=4.527969477, J=8.073759044, K=4.625814782, L=5.664472637, M=1.139001063
    N  =iferror(N2/N3,"n/a")   <- as written in N4  (pattern 3 of 3 in this row)  fmt 0.0
        values: N=n/a
[6] A="Results from the linked CEA (see "Notes" tab):"
[7] B="Median Result" | C="Andrew" | D="Caitlin" | E="Chelsea" | F="Chris" | G="Elie" | H="Holden" | I="Isabel" | J="James" | K="Josh" | L="Natalie" | M="Sophie" | N="Anyone" | O="Conventional"
    A  =importrange(Notes!A9, "Results!A1:Z100")   <- Google-only formula recovered from the export wrapper, as in A7; the stored result is all the export keeps
        values: A=Results
[8] A="Charity vs. cash"
[9] A="GiveDirectly vs Cash"
    B:M,O  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, O=1  fmt 0.0
[10] A="Deworm the World vs Cash"
    B:M,O  entered values: B=12.20202929, C=5.789479429, D=6.003423324, E=7.595882145, F=10.54269776, G=22.52768611, H=25.95013149, I=12.20202929, J=12.69728517, K=14.57825173, L=13.24345409, M=5.515126054, O=13.87345516  fmt 0.0
[11] A="Schistosomiasis Control Initiative vs Cash"
    B:M,O  entered values: B=9.659187785, C=4.39213748, D=4.295310099, E=5.543458172, F=7.861116013, G=18.06184283, H=20.68623393, I=9.659187785, J=10.02185667, K=11.66420783, L=10.43290537, M=4.372825461, O=10.99415129  fmt 0.0
[12] A="Sightsavers vs Cash"
    B:M,O  entered values: B=4.743767715, C=2.037007495, D=1.964787707, E=2.607952681, F=3.662549168, G=8.980983484, H=10.27448188, I=4.743767715, J=4.909792103, K=5.729324632, L=5.144363378, M=2.144585095, O=5.364594056  fmt 0.0
[13] A="Against Malaria Foundation vs Cash"
    B:M,O  entered values: B=6.981835275, C=5.297447993, D=8.779371063, E=9.597723978, F=13.5543668, G=9.516380876, H=12.62063795, I=5.81586418, J=6.253185457, K=5.494935699, L=6.981835275, M=1.379051382, O=10.05341196  fmt 0.0
[14] A="Malaria Consortium vs Cash"
    B:M,O  entered values: B=7.112844461, C=4.61320518, D=11.29541622, E=11.268402, F=15.53512579, G=7.112844461, H=10.58240091, I=6.071792314, J=8.530840397, K=5.305190301, L=6.50235379, M=1.261577204, O=13.04214271  fmt 0.0
[15] A="Helen Keller International vs Cash"
    B:G,I:M,O  entered values: B=8.687816446, C=5.615780355, D=14.72887265, E=14.2225259, F=17.15034467, G=10.2142761, I=6.879770795, J=11.96920876, K=6.417168233, L=7.16135679, M=1.397513001, O=16.22430135  fmt 0.0
[16] A="The END Fund vs Cash"
    B:M,O  entered values: B=4.169326219, C=1.896203135, D=1.88803895, E=2.434266378, F=3.466365145, G=7.826543573, H=8.981788167, I=4.169326219, J=4.323482181, K=5.018996805, L=4.516744253, M=1.860686461, O=4.729192488  fmt 0.0
[17] A="No Lean Season vs Cash"
    B:M,O  entered values: B=5.205311057, C=5.205311057, D=5.280761586, E=5.237595191, F=4.314562718, G=3.761178639, H=5.300585628, I=4.885314752, J=4.945045504, K=5.273757363, L=4.305267388, M=5.704858905, O=5.313099251  fmt 0.0
[19] A="Outcome metric" | B="Cost per outcome as good as: averting the death of an individual under 5 — AMF" | P="← Select outcome"
[20] A="Against Malaria Foundation"
    B:M,O  entered values: B=1643.687661, C=1490.70403, D=2630.701639, E=2326.328562, F=2303.42151, G=1265.834257, H=621.5863197, I=1549.404626, J=2569.508675, K=1675.333367, L=1614.602046, M=1643.687661, O=2537.985839  fmt "$"#,##0
[21] A="Deworm the World"
    B:M,O  entered values: B=851.2043343, C=1364.013322, D=3847.122649, E=2939.416252, F=2961.426073, G=534.7269514, H=302.3035124, I=738.4941185, J=1265.436986, K=631.4782659, L=851.2043343, M=411.0023448, O=1839.153758  fmt "$"#,##0
[22] A="Schistosomiasis Control Initiative"
    B:M,O  entered values: B=1080.512582, C=1797.969008, D=5377.005457, E=4027.713159, F=3971.626927, G=666.9397487, H=379.228811, I=932.9073069, J=1603.257241, K=789.23912, L=1080.512582, M=518.3673028, O=2320.81736  fmt "$"#,##0
[23] A="GiveDirectly"
    B:M,O  entered values: B=11272.88552, C=7896.927069, D=23095.90584, E=22327.45942, F=31221.42004, G=12046.16091, H=7844.815898, I=9011.126863, J=16067.61428, K=9205.849125, L=11272.88552, M=2266.72974, O=25515.41718  fmt "$"#,##0
[24] A="Sightsavers"
    B:M,O  entered values: B=2191.308174, C=3876.72951, D=11754.91162, E=8561.297751, F=8524.505367, G=1341.296411, H=763.5242332, I=1899.571692, J=3272.565098, K=1606.794817, L=2191.308174, M=1056.954907, O=4756.262434  fmt "$"#,##0
[25] A="Malaria Consortium"
    B:M,O  entered values: B=1735.253328, C=1711.8092, D=2044.7149, E=1981.421982, F=2009.730752, G=1693.578565, H=741.3077582, I=1484.096688, J=1883.473788, K=1735.253328, L=1733.662283, M=1796.742785, O=1956.382301  fmt "$"#,##0
[26] A="Helen Keller International"
    B:G,I:M,O  entered values: B=1501.317911, C=1406.20298, D=1568.07017, E=1569.86597, F=1820.454378, G=1179.345535, I=1309.800447, J=1342.412401, K=1434.565651, L=1574.127062, M=1621.973992, O=1572.666621  fmt "$"#,##0
[27] A="The END Fund"
    B:M,O  entered values: B=2495.79894, C=4164.599732, D=12232.74861, E=9172.151261, F=9006.962259, G=1539.14187, H=873.4135956, I=2161.290911, J=3716.359546, K=1834.201033, L=2495.79894, M=1218.2223, O=5395.301046  fmt "$"#,##0
[28] A="No Lean Season"
    B:M,O  entered values: B=2618.39382, C=1517.09033, D=4373.593744, E=4262.921935, F=7236.288374, G=3202.762238, H=1479.99041, I=1844.53353, J=3249.234868, K=1745.59588, L=2618.39382, M=397.3331817, O=4802.36035  fmt "$"#,##0
[30] A="Total units of value per $10,000 donated"
[31] A="GiveDirectly" | N="n/a"
    B:L,O  entered values: B=16.01464634, C=10.13052283, D=17.31908689, E=35.83031928, F=16.01464634, G=12.45209997, H=12.74727174, I=39.95060834, J=18.99473032, K=10.86265902, L=44.35421606, O=14.31683431  fmt 0
    M  entered values: M=0.6302345637  fmt 0.0
[32] A="Deworm the World" | N="n/a"
    B:L,O  entered values: B=241.1815076, C=58.65045356, D=103.9738102, E=272.1628825, F=168.8375761, G=280.5169996, H=330.7933778, I=487.478493, J=241.1815076, K=158.3585776, L=587.403024, O=198.6239587  fmt 0
    M  entered values: M=3.475823062  fmt 0.0
[33] A="Schistosomiasis Control Initiative" | N="n/a"
    B:L,O  entered values: B=190.3624647, C=44.49464904, D=74.39084881, E=198.6238763, F=125.8929928, G=224.9078726, H=263.6930452, I=385.8904281, J=190.3624647, K=126.7043124, L=462.7433391, O=157.4014424  fmt 0
    M  entered values: M=2.755905746  fmt 0.0
[34] A="Sightsavers" | N="n/a"
    B:L,O  entered values: B=93.2601769, C=20.63595095, D=34.02832901, E=93.44377725, F=58.65442961, G=111.8321042, H=130.9716125, I=189.516406, J=93.2601769, K=62.23569987, L=228.1742048, O=76.80400421  fmt 0
    M  entered values: M=1.351591652  fmt 0.0
[35] A="Against Malaria Foundation" | N="n/a"
    B:L,O  entered values: B=152.0506903, C=53.66591786, D=152.0506903, E=343.8895145, F=217.0683906, G=118.498926, H=160.8787015, I=232.347312, J=118.7775714, K=59.68961282, L=309.6738303, O=143.9330332  fmt 0
    M  entered values: M=0.869125846  fmt 0.0
[36] A="Malaria Consortium" | N="n/a"
    B:L,O  entered values: B=162.0410127, C=46.73418042, D=195.6262949, E=403.7504415, F=248.7895453, G=88.56985032, H=134.8967401, I=242.5717966, J=162.0410127, K=57.62847326, L=288.4068049, O=186.7221962  fmt 0
    M  entered values: M=0.7950895589  fmt 0.0
[37] A="Helen Keller International" | H="n/a" | N="n/a"
    B:G,I:L,O  entered values: B=241.2212588, C=56.89079112, D=255.0906252, E=509.5976441, F=274.6567044, G=127.1891872, I=274.8510285, J=227.3518925, K=69.70751037, L=317.6363664, O=232.2806341  fmt 0
    M  entered values: M=0.8807609961  fmt 0.0
[38] A="The END Fund" | N="n/a"
    B:L,O  entered values: B=82.12337806, C=19.20952916, D=32.69911063, E=87.22054153, F=55.51261187, G=97.45690302, H=114.4932945, I=166.5671188, J=82.12337806, K=54.5196509, L=200.3366505, O=67.70706525  fmt 0
    M  entered values: M=1.17266892  fmt 0.0
[39] A="No Lean Season" | N="n/a"
    B:L,O  entered values: B=69.09619602, C=52.73252252, D=91.45796875, E=187.664708, F=69.09619602, G=46.83457243, H=67.56800538, I=195.1712963, J=93.92980574, K=57.28702798, L=190.9567599, O=76.06676163  fmt 0
    M  entered values: M=3.595399263  fmt 0.0
[41] A="Contribution of each outcome to overall cost-effectiveness"
[42] A="Cash"
[43] A="Percent of cash's cost-effectiveness coming from short-term consumption increases"
    B:M,O  entered values: B=0.5544578642, C=0.5544578642, D=0.6081023595, E=0.5841064403, F=0.6576341045, G=0.3908348507, H=0.4655206504, I=0.5272399114, J=0.5544578642, K=0.5817237337, L=0.4748940929, M=0.6037786696, O=0.5884975618  fmt 0%
[44] A="Percent of cash's cost-effectiveness coming from investment returns in the future"
    B:M,O  entered values: B=0.4455421358, C=0.4455421358, D=0.3918976405, E=0.4158935597, F=0.3423658955, G=0.6091651493, H=0.5344793496, I=0.4727600886, J=0.4455421358, K=0.4182762663, L=0.5251059071, M=0.3962213304, O=0.4115024382  fmt 0%
[46] A="Deworming"
[47] A="Percent of cost-effectiveness coming from eventual income & consumption gains — DtW"
    B:M,O  entered values: B=0.9799391977, C=0.9208117515, D=0.9557719124, E=0.9822531982, F=0.9212521086, G=0.9823855937, H=0.9850782563, I=0.9799391977, J=0.9797676059, K=0.9690746627, L=0.991663339, M=1, O=0.9750656327  fmt 0%
[48] A="Percent of cost-effectiveness coming from eventual income & consumption gains — SCI"
    B:M,O  entered values: B=0.9753198548, C=0.9039123279, D=0.9458948934, E=0.9781548153, F=0.9044369079, G=0.9783171107, H=0.9816200743, I=0.9753198548, J=0.9751097546, K=0.9620504583, L=0.9897153465, M=1, O=0.9693591578  fmt 0%
[49] A="Percent of cost-effectiveness coming from eventual income & consumption gains — Sightsavers"
    B:M,O  entered values: B=0.9799391977, C=0.9208117515, D=0.9557719124, E=0.9822531982, F=0.9212521086, G=0.9823855937, H=0.9850782563, I=0.9799391977, J=0.9797676059, K=0.9690746627, L=0.991663339, M=1, O=0.9750656327  fmt 0%
[50] A="Percent of cost-effectiveness coming from eventual income & consumption gains — END Fund"
    B:M,O  entered values: B=0.9753198548, C=0.9039123279, D=0.9458948934, E=0.9781548153, F=0.9044369079, G=0.9783171107, H=0.9816200743, I=0.9753198548, J=0.9751097546, K=0.9620504583, L=0.9897153465, M=1, O=0.9693591578  fmt 0%
[52] A="Percent of cost-effectiveness coming from short-term health effects — DtW"
    B:M,O  entered values: B=0.02006080228, C=0.07918824848, D=0.0442280876, E=0.01774680175, F=0.07874789139, G=0.01761440627, H=0.01492174365, I=0.02006080228, J=0.02023239407, K=0.03092533732, L=0.008336660953, M=0, O=0.02493436728  fmt 0%
[53] A="Percent of cost-effectiveness coming from short-term health effects — SCI"
    B:M,O  entered values: B=0.02468014525, C=0.09608767209, D=0.05410510656, E=0.02184518474, F=0.09556309211, G=0.02168288926, H=0.0183799257, I=0.02468014525, J=0.0248902454, K=0.03794954173, L=0.01028465349, M=0, O=0.03064084224  fmt 0%
[54] A="Percent of cost-effectiveness coming from short-term health effects — Sightsavers"
    B:M,O  entered values: B=0.02006080228, C=0.07918824848, D=0.0442280876, E=0.01774680175, F=0.07874789139, G=0.01761440627, H=0.01492174365, I=0.02006080228, J=0.02023239407, K=0.03092533732, L=0.008336660953, M=0, O=0.02493436728  fmt 0%
[55] A="Percent of cost-effectiveness coming from short-term health effects — END Fund"
    B:M,O  entered values: B=0.02468014525, C=0.09608767209, D=0.05410510656, E=0.02184518474, F=0.09556309211, G=0.02168288926, H=0.0183799257, I=0.02468014525, J=0.0248902454, K=0.03794954173, L=0.01028465349, M=0, O=0.03064084224  fmt 0%
[57] A="Nets"
[58] A="Percent of nets' cost-effectiveness coming from under 5 mortality reduction"
    B:M,O  entered values: B=0.4458553454, C=0.4043580639, D=0.7135859299, E=0.6310237947, F=0.624810186, G=0.3433614448, H=0.1686072056, I=0.4202807816, J=0.6969871499, K=0.4544393408, L=0.4379657828, M=0.4458553454, O=0.6884364834  fmt 0%
[59] A="Percent of nets' cost-effectiveness coming from age 5 and over mortality reduction"
    B:M,O  entered values: B=0.2841901611, C=0.4856217648, D=0.2142487622, E=0.2841901611, F=0.375189037, G=0.4123666762, H=0.1924708979, I=0.2523722328, J=0.2606928883, K=0.4093258941, L=0.2629918077, M=0.4685263982, O=0.1684476991  fmt 0%
[60] A="Percent of nets' cost-effectiveness coming from development effects"
    B:M,O  entered values: B=0.1100201713, C=0.1100201713, D=0.07216530788, E=0.08478604424, F=7.769881327e-07, G=0.244271879, H=0.6389218965, I=0.3273469856, J=0.0423199618, K=0.1362347651, L=0.2990424095, M=0.08561825635, O=0.1431158175  fmt 0%
[62] A="SMC"
[63] A="Percent of SMC's cost-effectiveness coming from mortality reduction"
    B:M,O  entered values: B=0.9222114029, C=0.9368236319, D=0.9725748902, E=0.9467930819, F=0.9999996666, G=0.8344702894, H=0.3621853967, I=0.7932659526, J=0.9580295113, K=0.9222114029, L=0.8400634192, M=0.8706355577, O=0.9452107277  fmt 0%
[64] A="Percent of SMC's cost-effectiveness coming from development effects"
    B:M,O  entered values: B=0.07778859715, C=0.06317636808, D=0.02742510981, E=0.05320691812, F=3.334079355e-07, G=0.1655297106, H=0.6378146033, I=0.2067340474, J=0.04197048873, K=0.07778859715, L=0.1599365808, M=0.1293644423, O=0.05478927229  fmt 0%
[66] A="Migration subsidies"
[67] A="Increased consumption due to induced migration in the initial year"
    B:O  entered values: B=0.4360062567, C=0.4413612875, D=0.4413612875, E=0.4360062567, F=0.4342028008, G=0.4305679497, H=0.4305679497, I=0.4360062567, J=0.4413612875, K=0.4342028008, L=0.4342028008, M=0.4413612875, N=0.419436683, O=0.4360062567  fmt 0%
[68] A="Increased consumption due to induced migration without further incentive in future lean seasons"
    B:O  entered values: B=0.4182149454, C=0.4151467177, D=0.4151467177, E=0.4182149454, F=0.4192416087, G=0.4213005183, H=0.4213005183, I=0.4182149454, J=0.4151467177, K=0.4192416087, L=0.4192416087, M=0.4151467177, N=0.4275179456, O=0.4182149454  fmt 0%
[69] A="Increased consumption due to induced migration without further incentive in future lesser lean seasons"
    B:O  entered values: B=0.1457787979, C=0.1434919948, D=0.1434919948, E=0.1457787979, F=0.1465555905, G=0.148131532, H=0.148131532, I=0.1457787979, J=0.1434919948, K=0.1465555905, L=0.1465555905, M=0.1434919948, N=0.1530453715, O=0.1457787979  fmt 0%
[71] A="Intuition checks"
[72] A="Aggregate adjustment to Lengeler 2004 summary effect"
    B:O  entered values: B=0.3465696005, C=0.3465696005, D=0.3465696005, E=0.3465696005, F=0.3465696005, G=0.3465696005, H=0.3465696005, I=0.3465696005, J=0.3465696005, K=0.3465696005, L=0.3465696005, M=0.3465696005, N=0.3465696005, O=0.3465696005  fmt 0%
[74] A="Aggregate adjustment to Baird development effect — DtW"
    B:M,O  entered values: B=0.0088686, C=0.006163956044, D=0.00610948, E=0.00620802, F=0.00551824, G=0.01689859933, H=0.01643721612, I=0.009122654945, J=0.0118248, K=0.0088686, L=0.01197348462, M=0.004805341, O=0.009265196429  fmt 0.0%
[75] A="Aggregate adjustment to Baird development effect — SCI"
    B:M,O  entered values: B=0.008775, C=0.006098901099, D=0.006045, E=0.0061425, F=0.00546, G=0.01672025, H=0.01626373626, I=0.009026373626, J=0.0117, K=0.008775, L=0.01184711538, M=0.004754625, O=0.009167410714  fmt 0.0%
[76] A="Aggregate adjustment to Baird development effect — Sightsavers"
    B:M,O  entered values: B=0.00468, C=0.003252747253, D=0.003224, E=0.003276, F=0.002912, G=0.008917466667, H=0.008673992674, I=0.004814065934, J=0.00624, K=0.00468, L=0.006318461538, M=0.0025358, O=0.004889285714  fmt 0.0%
[77] A="Aggregate adjustment to Baird development effect — END Fund"
    B:M,O  entered values: B=0.00468, C=0.003252747253, D=0.003224, E=0.003276, F=0.002912, G=0.008917466667, H=0.008673992674, I=0.004814065934, J=0.00624, K=0.00468, L=0.006318461538, M=0.0025358, O=0.004889285714  fmt 0.0%
```
