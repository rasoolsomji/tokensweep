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
        values: H=-, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=17456907.13, Q=1000000, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AB  ='Main CEA'!I31   <- as written in I10  fmt "$"#,##0.00
        values: I=6.332845822, J=7.014881547, K=11.44972958, L=7.31518434, M=7.31518434, N=7.31518434, O=7.31518434, P=7.418197238, Q=3.995124883, R=2.642687984, S=6.788268865, T=4.036508421, U=6.090616225, V=5.15016043, W=8.088888562, X=5.573761124, Y=3.54887521, Z=21.20436269, AA=7.27333865, AB=8.867225555
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AB  =IF(I7="-",$H7/I10,I7/I10)   <- as written in I11  fmt #,##0
        values: I=157906.8918, J=142554.0821, K=87338.30724, L=136701.9549, M=136701.9549, N=136701.9549, O=136701.9549, P=2353254.648, Q=250305.0666, R=378402.5984, S=147312.963, T=247738.8614, U=164186.999, V=194168.7086, W=123626.3786, X=179412.0663, Y=281779.4204, Z=47160.10637, AA=137488.4421, AB=112774.8464
[12] E="Proportion of reached children who would have received SMC in the absence of the program" | F="%" | G="input" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt 0%
[13] E="Number of additional children receiving SMC as a result of the program" | F="#" | G="calc" | H="-"
    I:AB  =I11*(1-I12)   <- as written in I13  fmt #,##0
        values: I=157906.8918, J=142554.0821, K=87338.30724, L=136701.9549, M=136701.9549, N=136701.9549, O=136701.9549, P=2353254.648, Q=250305.0666, R=378402.5984, S=147312.963, T=247738.8614, U=164186.999, V=194168.7086, W=123626.3786, X=179412.0663, Y=281779.4204, Z=47160.10637, AA=137488.4421, AB=112774.8464
[14] E="Malaria-attributable mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I54   <- as written in I14  fmt 0.00%
        values: I=0.004748326636, J=0.004788735461, K=0.004222107914, L=0.005380999312, M=0.005780131961, N=0.006377091814, O=0.006884877632, P=0.004674469524, Q=0.008083412609, R=0.004986034981, S=0.003094089249, T=0.01030004311, U=0.005102402336, V=0.005026609308, W=0.003969754336, X=0.005005698787, Y=0.00856507732, Z=0.003731114011, AA=0.002810545603, AB=0.003262266614
[15] E="Proportion of malaria mortality occurring during the SMC season" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I56   <- as written in I15  fmt 0%
        values: I=0.7, J=0.7, K=0.7, L=0.515, M=0.515, N=0.515, O=0.515, P=0.515, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7, V=0.7, W=0.7, X=0.7, Y=0.7, Z=0.7, AA=0.7, AB=0.62
[16] E="Effect of SMC on under-five deaths related to malaria" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I49   <- as written in I16  fmt 0%
        values: I=0.7936949983, J=0.7936949983, K=0.7936949983, L=0.5952712487, M=0.5952712487, N=0.5952712487, O=0.5952712487, P=0.5952712487, Q=0.7936949983, R=0.7936949983, S=0.7936949983, T=0.7936949983, U=0.7936949983, V=0.7936949983, W=0.7936949983, X=0.7936949983, Y=0.7936949983, Z=0.7936949983, AA=0.7936949983, AB=0.5952712487
[17] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:AB  =I11*I14*I15*I16   <- as written in I17  fmt #,##0
        values: I=416.5751457, J=379.273228, K=204.8734983, L=225.5068808, M=242.233729, N=267.2511182, O=288.5314026, P=3372.278189, Q=1124.128792, R=1048.240933, S=253.2360233, T=1417.70171, U=465.4415489, V=542.258111, W=272.6631596, X=498.9626577, Y=1340.887193, Z=97.76085234, AA=214.6883662, AB=135.7807778
[19] C="Initial cost-effectiveness estimate"
[20] E="Cost per under-five death averted (before adjustments)" | F="$" | G="calc" | H="-"
    I:AB  =IF(I7="-",$H7/I17,I7/I17)   <- as written in I20  fmt "$"#,##0
        values: I=2400.527276, J=2636.621639, K=4881.060794, L=4434.45449, M=4128.244255, N=3741.799124, O=3465.827258, P=5176.591654, Q=889.577784, R=953.9791556, S=3948.88526, T=705.3669986, U=2148.497491, V=1844.140235, W=3667.528835, X=2004.157996, Y=745.7748906, Z=10229.04339, AA=4657.914249, AB=7364.812722
[21] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AB  ='Main CEA'!H$102   <- as written in H21  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-
[22] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =IF(I7="-",((I17*$H21)/$H7)/'Main CEA'!$H$135,((I17*$H21)/I7)/'Main CEA'!$H$135)   <- as written in I22  fmt #,##0.0
        values: I=14.43671251, J=13.14398761, K=7.100039034, L=7.815103806, M=8.39478481, N=9.261780501, O=9.999264126, P=6.694698845, Q=38.9574951, R=36.32754653, S=8.776077267, T=49.13147657, U=16.130213, V=18.79234643, W=9.449338703, X=17.29191124, Y=46.46941403, Z=3.387972937, AA=7.44018037, AB=4.705580912
[24] C="Adjustments for other benefits"
[25] E="Adjustment to account for mortalities averted among people age 5 and older" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I128/'Main CEA'!I127   <- as written in I25  fmt 0%
        values: I=0.06857112185, J=0.05499180912, K=0.1046351707, L=0.02957330075, M=0.02955908324, N=0.02956301138, O=0.02958346881, P=0.1484034087, Q=0.02751321375, R=0.08896747258, S=0.1108363314, T=0.05187524163, U=0.1611428588, V=0.09139545074, W=0.1925902568, X=0.1029535051, Y=0.03217617935, Z=0.03641455178, AA=0.143299175, AB=0.03321926111
[26] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I129/SUM('Main CEA'!I127:I128)   <- as written in I26  fmt 0%
        values: I=0.3132874116, J=0.2079650431, K=0.3707863359, L=0.3037230972, M=0.3386820901, N=0.3241610621, O=0.2917834797, P=0.3389651363, Q=0.2340325456, R=0.2574789408, S=0.3222511648, T=0.1910007464, U=0.3190898049, V=0.275673238, W=0.4150554464, X=0.2962217889, Y=0.166174003, Z=0.2657747977, AA=0.4380219825, AB=0.5919773931
[28] C="Percentage of program impact coming from different benefits"
[29] E="Mortalities averted for people under age five" | F="%" | G="calc" | H="-"
    I:AB  =1-SUM(I30:I31)   <- as written in I29  fmt 0%
        values: I=0.7125851793, J=0.7846871589, K=0.6604065418, L=0.7450018798, M=0.7255565589, N=0.7335103657, O=0.7518803121, P=0.6503336977, Q=0.7886530201, R=0.7302715334, S=0.6808257392, T=0.7982220734, U=0.6528899458, V=0.7182546001, W=0.5925640308, X=0.6994609564, Y=0.830773839, Z=0.7622721512, AA=0.6082394502, AB=0.6079538459
[30] E="Mortalities averted for people over age five" | F="%" | G="calc" | H="-"
    I:AB  =I25/(1*(1+I25)*(1+I26))   <- as written in I30  fmt 0%
        values: I=0.04886276516, J=0.04315136646, K=0.06910175121, L=0.02203216465, M=0.02144678672, N=0.02168477529, O=0.02224322776, P=0.09651173753, Q=0.02169837912, R=0.06497041263, S=0.07546022723, T=0.04140796294, U=0.1052085523, V=0.06564520293, W=0.1141220589, X=0.07201195711, Y=0.02673112804, Z=0.02775779872, AA=0.08716021139, AB=0.02019577755
[31] E="Developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:AB  =I26/(1*(1+I26))   <- as written in I31  fmt 0%
        values: I=0.2385520556, J=0.1721614746, K=0.270491707, L=0.2329659556, M=0.2529966544, N=0.244804859, O=0.2258764602, P=0.2531545648, Q=0.1896486008, R=0.2047580539, S=0.2437140336, T=0.1603699636, U=0.2419015019, V=0.2161001969, W=0.2933139104, X=0.2285270865, Y=0.142495033, Z=0.2099700501, AA=0.3046003384, AB=0.3718503766
[33] C="Additional adjustments"
[34] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I179   <- as written in I34  fmt 0%
        values: I=0.191, J=0.241, K=0.141, L=0.181, M=0.181, N=0.181, O=0.181, P=0.181, Q=0.341, R=0.341, S=0.341, T=0.341, U=0.341, V=0.341, W=0.341, X=0.341, Y=0.341, Z=0.341, AA=0.291, AB=0.181
[35] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!$H163   <- as written in I35  fmt 0%
        values: I=-0.08, J=-0.08, K=-0.08, L=-0.08, M=-0.08, N=-0.08, O=-0.08, P=-0.08, Q=-0.08, R=-0.08, S=-0.08, T=-0.08, U=-0.08, V=-0.08, W=-0.08, X=-0.08, Y=-0.08, Z=-0.08, AA=-0.08, AB=-0.08
[36] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AB  ='Main CEA'!I182   <- as written in I36  fmt 0%
        values: I=-0.004005444451, J=-0.005978161521, K=-0.008251293564, L=-0.01325496647, M=-0.01201759933, N=-0.01101204018, O=-0.01045530457, P=-0.01033457603, Q=-0.002334426295, R=-0.002607870542, S=-0.01006406082, T=-0.001873480249, U=-0.005250946615, V=-0.00440740143, W=-0.007231344834, X=-0.004664506279, Y=-0.002061582971, Z=-0.02198909007, AA=-0.00428173624, AB=-0.01284532724
[37] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$185   <- as written in H37  (pattern 1 of 2 in this row)
        values: H=-
    I:AB  ='Main CEA'!I183   <- as written in I37  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.3963757375, J=-0.2278305143, K=-0.2369353924, L=-0.08945215206, M=-0.09510436685, N=-0.09969769741, O=-0.1022408304, P=-0.206034612, Q=-0.1849016011, R=-0.09250357399, S=-0.07107046302, T=-0.1878828672, U=-0.0849059483, V=-0.1714941919, W=-0.1532297361, X=-0.1698313115, Y=-0.1866662728, Z=-0.0241459097, AA=-0.444167965, AB=-0.1811723527
[39] C="Final cost-effectiveness estimate"
[40] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note] | F="xcash" | G="calc" | H="-"
    I:AB  =I22/I29*(1+I34)*(1+I35)*(1+SUM(I36:I37))   <- as written in I40  fmt #,##0.0
        values: I=13.31086766, J=14.65302985, K=8.518485599, L=10.22702529, M=11.22452985, N=12.20027136, O=12.82122216, P=8.764840478, Q=49.5320273, R=55.53456784, S=14.61278558, T=61.52736635, U=27.73213049, V=26.60101901, W=16.51671098, X=25.17766224, Y=55.98446773, Z=5.230381871, AA=8.013238575, AB=6.778067282
[41] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AB  =I20*('Main CEA'!I58/SUM('Main CEA'!I58,'Main CEA'!I71))/(1+'Main CEA'!I206)   <- as written in I41  fmt "$"#,##0
        values: I=4892.955942, J=4037.528352, K=8014.888329, L=6478.25068, M=6060.861827, N=5515.634518, O=5120.113755, P=7336.70742, Q=1197.34393, R=1054.666767, S=4172.282382, T=918.3089062, U=2146.700694, V=2231.111877, W=3819.430257, X=2382.386551, Y=998.5496072, Z=11574.54498, AA=8289.961259, AB=11912.21192
```
