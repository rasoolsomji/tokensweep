# Results P2

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results" | B="Median Result" | C="Andrew" | D="Caitlin" | E="Chelsea" | F="Chris" | G="Elie" | H="Holden" | I="Isabel" | J="James" | K="Josh" | L="Natalie" | M="Sophie" | N="Anyone"
[2] A="Total units of value per $10,000 donated to Results for Development (after leverage and funging)"
    C:M  =iferror(index('Leverage P2'!$A$1:$ABB$159,match("Expected units of value per $10,000 donated (after leverage)",'Leverage P2'!$A$1:$A$159,0),match(C$1,'Leverage P2'!$A$1:$ABB$1,0)),"n/a")   <- as written in C2  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=32.84647634, D=158.9641317, E=325.2672859, F=204.7295467, G=63.25763423, H=42.59500465, I=147.9225553, J=121.7629393, K=41.72996521, L=206.237904, M=0.5897881644
    N  =iferror(index('Leverage/Funging (Upper Bound)'!$A$1:$ABB$159,match("Units of value per $10,000 donated (after leverage and funging)",'Leverage/Funging (Upper Bound)'!$A$1:$A$159,0),match(N$1,'Leverage/Funging (Upper Bound)'!$A$1:$ABB$1,0)),"n/a")   <- as written in N2  (pattern 2 of 2 in this row)  fmt 0.0
        values: N=n/a
[3] A="Total units of value per $10,000 donated with GiveDirectly (according to the linked CEA)"
    C:N  =index($A$1:$Z$101,match("Total units of value per $10,000 donated",$A$1:$A$101,0)+1, match(C$1,$A$8:$Z$8,0))   <- as written in C3  fmt 0
        values: C=10.0289794, D=17.61190916, E=33.20802508, F=15.99437472, G=12.2968159, H=12.74439076, I=39.22860939, J=18.80433638, K=10.36327509, L=42.87015457, M=0.6263659743, N=n/a
[4] A="Amoxicillin procurement vs. Cash"
    B  =iferror(median(C4:M4),"n/a")   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=4.810757183
    C:M  =C2/C3   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=3.275156427, D=9.025945471, E=9.794839806, F=12.80009692, G=5.144228776, H=3.342255071, I=3.770782538, J=6.475258519, K=4.026715961, L=4.810757183, M=0.941603134
    N  =iferror(N2/N3,"n/a")   <- as written in N4  (pattern 3 of 3 in this row)  fmt 0.0
        values: N=n/a
[5] A="Amoxicillin procurement vs. AMF"
    B  =MEDIAN(C5:M5)   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=0.6687153434
    C:N  =C2/C36   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=0.5867109548, D=0.9995736841, E=0.8613628546, F=0.8750427669, G=0.5699452504, H=0.267001081, I=0.5730293813, J=0.8852199794, K=0.6687153434, L=0.666282584, M=0.7778710046, N=#VALUE!
[7] A="Results from the linked CEA (see "Notes" tab):"
[8] B="Median Result" | C="Andrew" | D="Caitlin" | E="Chelsea" | F="Chris" | G="Elie" | H="Holden" | I="Isabel" | J="James" | K="Josh" | L="Natalie" | M="Sophie" | N="Anyone"
    A  =importrange(Notes!A9, "Results!A1:Z100")   <- Google-only formula recovered from the export wrapper, as in A8; the stored result is all the export keeps
        values: A=Results
[9] A="Charity vs. cash"
[10] A="GiveDirectly vs Cash"
    B:M  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1  fmt 0.0
[11] A="Deworm the World vs Cash"
    B:M  entered values: B=12.42121753, C=5.846203486, D=4.248269542, E=9.285970512, F=9.952274273, G=22.81717087, H=24.28938291, I=12.42121753, J=12.81766286, K=15.27860029, L=13.70193707, M=5.102222404  fmt 0.0
[12] A="Schistosomiasis Control Initiative vs Cash"
    B:M  entered values: B=9.794561221, C=4.421701602, D=2.81363689, E=4.96485451, F=8.375780641, G=18.32931216, H=19.30900887, I=9.794561221, J=10.05894548, K=12.20939498, L=10.79427599, M=4.335504698  fmt 0.0
[13] A="Sightsavers vs Cash"
    B:M  entered values: B=4.80490256, C=2.048431125, D=1.219753179, E=2.293876026, F=3.374209165, G=9.118705835, H=9.577935275, I=4.80490256, J=4.919762902, K=5.994985421, L=5.322577582, M=1.97580833  fmt 0.0
[14] A="Against Malaria Foundation vs Cash"
    B:M  entered values: B=7.31485808, C=5.582231591, D=9.029795016, E=11.3713283, F=14.62796723, G=9.025829713, H=12.51775858, I=6.580434897, J=7.31485808, K=6.021569568, L=7.22029556, M=1.210487508  fmt 0.0
[15] A="Malaria Consortium vs Cash"
    B:M  entered values: B=6.594596353, C=3.522443452, D=9.380139302, E=11.17038275, F=9.328561806, G=6.594596353, H=8.932628325, I=5.991476399, J=8.677116717, K=5.322858242, L=5.943401345, M=1.070957845  fmt 0.0
[16] A="Helen Keller International vs Cash"
    B:G,I:M  entered values: B=8.876263795, C=5.672640141, D=14.48398483, E=16.16215702, F=15.34112981, G=10.34326188, I=7.379652139, J=12.09039702, K=7.086168668, L=7.409265713, M=1.406144382  fmt 0.0
[17] A="The END Fund vs Cash"
    B:M  entered values: B=4.235901015, C=1.911830122, D=1.256059332, E=2.202586657, F=3.227769501, G=7.934815025, H=8.389261997, I=4.235901015, J=4.351829114, K=5.256804994, L=4.673153037, M=1.842395712  fmt 0.0
[18] A="No Lean Season vs Cash"
    B:M  entered values: B=4.89723147, C=5.824031617, D=4.640971657, E=5.155479913, F=3.367660597, G=3.691562228, H=5.138759881, I=4.89723147, J=4.876504258, K=6.503401109, L=4.318813105, M=6.76013245  fmt 0.0
[20] A="Outcome metric" | B="Cost per outcome as good as: averting the death of an individual under 5 — AMF" | O="← Select outcome"
[21] A="Against Malaria Foundation"
    B:M  entered values: B=1615.325241, C=1428.977523, D=2515.218177, E=2118.535474, F=2137.070054, G=1351.485692, H=626.8366049, I=1394.585003, J=2218.812549, K=1602.482389, L=1615.325241, M=1884.141391  fmt "$"#,##0
[22] A="Deworm the World"
    B:M  entered values: B=851.2026878, C=1364.455324, D=5346.154319, E=2594.296671, F=3141.090154, G=534.6096492, H=323.0460533, I=738.8145163, J=1266.244796, K=631.5669631, L=851.2026878, M=447.0070954  fmt "$"#,##0
[23] A="Schistosomiasis Control Initiative"
    B:M  entered values: B=1080.491705, C=1804.030255, D=8072.080887, E=4852.219202, F=3732.307718, G=665.5066818, H=406.3693451, I=936.9460884, J=1613.518925, K=790.3306594, L=1080.491705, M=526.0586196  fmt "$"#,##0
[24] A="GiveDirectly"
    B:M  entered values: B=11663.12566, C=7976.88347, D=22711.90456, E=24090.56239, F=31260.99073, G=12198.27971, H=7846.589287, I=9176.975824, J=16230.2989, K=9649.459186, L=11663.12566, M=2280.729617  fmt "$"#,##0
[25] A="Sightsavers"
    B:M  entered values: B=2191.255174, C=3894.142874, D=18620.08229, E=10502.12048, F=9264.686687, G=1337.720498, H=819.2359899, I=1909.919236, J=3299.000221, K=1609.588432, L=2191.255174, M=1154.327362  fmt "$"#,##0
[26] A="Malaria Consortium"
    B:M  entered values: B=1962.365485, C=2264.588085, D=2421.275829, E=2156.6461, F=3351.105066, G=1849.738644, H=878.4188708, I=1531.671864, J=1870.471428, K=1812.834148, L=1962.365485, M=2129.616611  fmt "$"#,##0
[27] A="Helen Keller International"
    B:G,I:M  entered values: B=1448.378322, C=1406.20298, D=1568.07017, E=1490.553665, F=2037.724152, G=1179.345535, I=1243.551275, J=1342.412401, K=1361.731514, L=1574.127062, M=1621.973992  fmt "$"#,##0
[28] A="The END Fund"
    B:M  entered values: B=2495.772249, C=4172.380891, D=18081.87239, E=10937.39595, F=9685.013356, G=1537.311163, H=935.3134148, I=2166.475513, J=3729.534978, K=1835.612924, L=2495.772249, M=1237.915179  fmt "$"#,##0
[29] A="No Lean Season"
    B:M  entered values: B=2700.539565, C=1369.649754, D=4893.782216, E=4672.806954, F=9282.702288, G=3304.367896, H=1526.942194, I=1873.91098, J=3328.265093, K=1483.755811, L=2700.539565, M=337.3794276  fmt "$"#,##0
[31] A="Total units of value per $10,000 donated"
[32] A="GiveDirectly" | N="n/a"
    B:L  entered values: B=15.99437472, C=10.0289794, D=17.61190916, E=33.20802508, F=15.99437472, G=12.2968159, H=12.74439076, I=39.22860939, J=18.80433638, K=10.36327509, L=42.87015457  fmt 0
    M  entered values: M=0.6263659743  fmt 0.0
[33] A="Deworm the World" | N="n/a"
    B:L  entered values: B=241.0276441, C=58.63145434, D=74.82013727, E=308.3687417, F=159.1804041, G=280.5785497, H=309.5533871, I=487.2670908, J=241.0276441, K=158.3363378, L=587.4041602  fmt 0
    M  entered values: M=3.195858507  fmt 0.0
[34] A="Schistosomiasis Control Initiative" | N="n/a"
    B:L  entered values: B=164.8730131, C=44.34515428, D=49.55351731, E=164.8730131, F=133.9653742, G=225.3921773, H=246.0815542, I=384.2270163, J=189.1517944, K=126.5293188, L=462.7522799  fmt 0
    M  entered values: M=2.715612624  fmt 0.0
[35] A="Sightsavers" | N="n/a"
    B:L  entered values: B=76.17509261, C=20.54367356, D=21.48218218, E=76.17509261, F=53.96836578, G=112.1310469, H=122.0649498, I=188.4896457, J=92.5128765, K=62.12768307, L=228.1797237  fmt 0
    M  entered values: M=1.23757911  fmt 0.0
[36] A="Against Malaria Foundation" | N="n/a"
    B:L  entered values: B=159.0319296, C=55.98408564, D=159.0319296, E=377.6193554, F=233.9651894, G=110.9889664, H=159.5312067, I=258.1413102, J=137.5510519, K=62.40318189, L=309.5351867  fmt 0
    M  entered values: M=0.7582081874  fmt 0.0
[37] A="Malaria Consortium" | N="n/a"
    B:L  entered values: B=149.2045132, C=35.32651282, D=165.2021613, E=370.9463505, F=149.2045132, G=81.09253731, H=113.8409059, I=235.0372873, J=163.1674215, K=55.16224422, L=254.7945343  fmt 0
    M  entered values: M=0.6708115541  fmt 0.0
[38] A="Helen Keller International" | H="n/a" | N="n/a"
    B:G,I:L  entered values: B=236.3618357, C=56.89079112, D=255.0906252, E=536.7133159, F=245.3717789, G=127.1891872, I=289.4934912, J=227.3518925, K=73.43591523, L=317.6363664  fmt 0
    M  entered values: M=0.8807609961  fmt 0.0
[39] A="The END Fund" | N="n/a"
    B:L  entered values: B=73.14355295, C=19.17370492, D=22.12160286, E=73.14355295, F=51.62615493, G=97.5729596, H=106.9160331, I=166.1685064, J=81.83325852, K=54.47771624, L=200.338793  fmt 0
    M  entered values: M=1.154013985  fmt 0.0
[40] A="No Lean Season" | N="n/a"
    B:L  entered values: B=67.3965347, C=58.40909312, D=81.73637125, E=171.2033062, F=53.86362554, G=45.39446112, H=65.49036394, I=192.1115804, J=91.69942642, K=67.3965347, L=185.1481854  fmt 0
    M  entered values: M=4.234316949  fmt 0.0
[42] A="Contribution of each outcome to overall cost-effectiveness"
[43] A="Cash"
[44] A="Percent of cash's cost-effectiveness coming from short-term consumption increases"
    B:M  entered values: B=0.5499499724, C=0.5499499724, D=0.5871847383, E=0.6188410878, F=0.646567587, G=0.3886178338, H=0.4572109598, I=0.5272399114, J=0.5499499724, K=0.5987360665, L=0.4824542563, M=0.5965286984  fmt 0%
[45] A="Percent of cash's cost-effectiveness coming from investment returns in the future"
    B:M  entered values: B=0.4500500276, C=0.4500500276, D=0.4128152617, E=0.3811589122, F=0.353432413, G=0.6113821662, H=0.5427890402, I=0.4727600886, J=0.4500500276, K=0.4012639335, L=0.5175457437, M=0.4034713016  fmt 0%
[47] A="Deworming"
[48] A="Percent of cost-effectiveness coming from eventual income & consumption gains — DtW"
    B:M  entered values: B=0.9799391977, C=0.9208117515, D=0.9550091962, E=0.9842586448, F=0.9334129549, G=0.9823855937, H=0.9850782563, I=0.9799391977, J=0.9797676059, K=0.9690746627, L=0.991663339, M=1  fmt 0%
[49] A="Percent of cost-effectiveness coming from eventual income & consumption gains — SCI"
    B:M  entered values: B=0.9753198548, C=0.9039123279, D=0.9449716541, E=0.9806142522, F=0.9189660748, G=0.9783171107, H=0.9816200743, I=0.9753198548, J=0.9751097546, K=0.9620504583, L=0.9897153465, M=1  fmt 0%
[50] A="Percent of cost-effectiveness coming from eventual income & consumption gains — Sightsavers"
    B:M  entered values: B=0.9799391977, C=0.9208117515, D=0.9550091962, E=0.9842586448, F=0.9334129549, G=0.9823855937, H=0.9850782563, I=0.9799391977, J=0.9797676059, K=0.9690746627, L=0.991663339, M=1  fmt 0%
[51] A="Percent of cost-effectiveness coming from eventual income & consumption gains — END Fund"
    B:M  entered values: B=0.9753198548, C=0.9039123279, D=0.9449716541, E=0.9806142522, F=0.9189660748, G=0.9783171107, H=0.9816200743, I=0.9753198548, J=0.9751097546, K=0.9620504583, L=0.9897153465, M=1  fmt 0%
[53] A="Percent of cost-effectiveness coming from short-term health effects — DtW"
    B:M  entered values: B=0.02006080228, C=0.07918824848, D=0.04499080379, E=0.01574135515, F=0.0665870451, G=0.01761440627, H=0.01492174365, I=0.02006080228, J=0.02023239407, K=0.03092533732, L=0.008336660953, M=0  fmt 0%
[54] A="Percent of cost-effectiveness coming from short-term health effects — SCI"
    B:M  entered values: B=0.02468014525, C=0.09608767209, D=0.05502834587, E=0.01938574782, F=0.08103392517, G=0.02168288926, H=0.0183799257, I=0.02468014525, J=0.0248902454, K=0.03794954173, L=0.01028465349, M=0  fmt 0%
[55] A="Percent of cost-effectiveness coming from short-term health effects — Sightsavers"
    B:C,E:M  entered values: B=0.01883760428, C=0.07918824848, E=0.01574135515, F=0.0665870451, G=0.01761440627, H=0.01492174365, I=0.02006080228, J=0.02023239407, K=0.03092533732, L=0.008336660953, M=0  fmt 0%
    D  EMPTY (no value, no formula)
[56] A="Percent of cost-effectiveness coming from short-term health effects — END Fund"
    B:M  entered values: B=0.02468014525, C=0.09608767209, D=0.05502834587, E=0.01938574782, F=0.08103392517, G=0.02168288926, H=0.0183799257, I=0.02468014525, J=0.0248902454, K=0.03794954173, L=0.01028465349, M=0  fmt 0%
[58] A="Nets"
[59] A="Percent of nets' cost-effectiveness coming from under 5 mortality reduction"
    B:M  entered values: B=0.4594286858, C=0.4064279123, D=0.7216502739, E=0.6342642948, F=0.6398133275, G=0.3416780333, H=0.168900674, I=0.440717819, J=0.701190838, K=0.4575560932, L=0.4594286858, M=0.5452865141  fmt 0%
[60] A="Percent of nets' cost-effectiveness coming from age 5 and over mortality reduction"
    B:M  entered values: B=0.2785083253, C=0.4881075899, D=0.210576176, E=0.2785083253, F=0.3601858087, G=0.3975216703, H=0.1867807178, I=0.2646443637, J=0.2622651864, K=0.4121332378, L=0.2413949609, M=0.3581334297  fmt 0%
[61] A="Percent of nets' cost-effectiveness coming from development effects"
    B:M  entered values: B=0.1054644978, C=0.1054644978, D=0.06777355011, E=0.08722737991, F=8.637821925e-07, G=0.2608002964, H=0.6443186082, I=0.2946378173, J=0.0365439756, K=0.130310669, L=0.2991763533, M=0.09658005623  fmt 0%
[63] A="SMC"
[64] A="Percent of SMC's cost-effectiveness coming from mortality reduction"
    B:M  entered values: B=0.9140834757, C=0.9140834757, D=0.9677325849, E=0.9338915107, F=0.999999304, G=0.8188789951, H=0.2340481392, I=0.7847275368, J=0.9580295113, K=0.9182431337, L=0.817355318, M=0.8488330994  fmt 0%
[65] A="Percent of SMC's cost-effectiveness coming from development effects"
    B:M  entered values: B=0.08591652426, C=0.08591652426, D=0.03226741505, E=0.06610848934, F=6.960241866e-07, G=0.1811210049, H=0.7659518608, I=0.2152724632, J=0.04197048873, K=0.08175686632, L=0.182644682, M=0.1511669006  fmt 0%
[67] A="Migration subsidies"
[68] A="Increased consumption due to induced migration in the initial year"
    B:M  entered values: B=0.4442274526, C=0.448275335, D=0.4591318578, E=0.4396944752, F=0.4342028008, G=0.4442274526, H=0.4442274526, I=0.4429504256, J=0.4450323877, K=0.4411566258, L=0.4478248589, M=0.4450323877  fmt 0%
[69] A="Increased consumption due to induced migration without further incentive in future lean seasons"
    B:M  entered values: B=0.4099406732, C=0.4059848281, D=0.4110037414, E=0.4059429724, F=0.4192416087, G=0.4182247252, H=0.4182247252, I=0.408948992, J=0.4030478219, K=0.4099406732, L=0.4161370665, M=0.4030478219  fmt 0%
[70] A="Increased consumption due to induced migration without further incentive in future lesser lean seasons"
    B:M  entered values: B=0.1465555905, C=0.1457398368, D=0.1298644008, E=0.1543625524, F=0.1465555905, G=0.1375478222, H=0.1375478222, I=0.1481005825, J=0.1519197904, K=0.1489027009, L=0.1360380745, M=0.1519197904  fmt 0%
[72] A="Intuition checks"
[73] A="Aggregate adjustment to Lengeler 2004 summary effect"
    B:M  entered values: B=0.3665784247, C=0.3633907862, D=0.3665784247, E=0.382516617, F=0.382516617, G=0.3230140322, H=0.3442649553, I=0.4037675402, J=0.4037675402, K=0.3648101058, L=0.3633907862, M=0.3697660631  fmt 0%
[75] A="Aggregate adjustment to Baird development effect — DtW"
    B:M  entered values: B=0.0088686, C=0.006163956044, D=0.0043988256, E=0.00620802, F=0.004414592, G=0.01689859933, H=0.01539619243, I=0.009122654945, J=0.0118248, K=0.0088686, L=0.01197348462, M=0.004501002737  fmt 0.0%
[76] A="Aggregate adjustment to Baird development effect — SCI"
    B:M  entered values: B=0.008775, C=0.006098901099, D=0.0043524, E=0.004729725, F=0.004914, G=0.01672025, H=0.01523369963, I=0.009026373626, J=0.0117, K=0.008775, L=0.01184711538, M=0.004754625  fmt 0.0%
[77] A="Aggregate adjustment to Baird development effect — Sightsavers"
    B:M  entered values: B=0.00468, C=0.003252747253, D=0.00232128, E=0.00252252, F=0.0023296, G=0.008917466667, H=0.008124639804, I=0.004814065934, J=0.00624, K=0.00468, L=0.006318461538, M=0.002375199333  fmt 0.0%
[78] A="Aggregate adjustment to Baird development effect — END Fund"
    B:M  entered values: B=0.00468, C=0.003252747253, D=0.00232128, E=0.00252252, F=0.0023296, G=0.008917466667, H=0.008124639804, I=0.004814065934, J=0.00624, K=0.00468, L=0.006318461538, M=0.0025358  fmt 0.0%
```
