# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Malaria Consortium" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] F="unit" | G="type" | H="Overall" | R="Borno" | S="Bauchi" | T="Kaduna" | U="Kano" | V="Kebbi" | W="Jigawa" | X="Niger" | Y="FCT (Abuja)" | Z="Plateau" | AA="Kogi" | AB="Oyo" | AC="Sokoto" | AD="Osun" | AE="Rivers" | AF="Taraba"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input" | H="-"
    I:R,T:U,Y:AB,AD:AJ  entered values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000, Q=1000000, R=1000000, T=1000000, U=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000  fmt "$"#,##0
    S,V:X,AC  =Inputs!S8   <- as written in S7  fmt "$"#,##0
        values: S=598747.8, V=393507.6, W=426201.9, X=420291, AC=391502.4
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:AJ  ='Main CEA'!I34   <- as written in I10
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0.4477277815, T=0.4477277815, U=0.4477277815, V=0.4477277815, W=0.4477277815, X=0.4477277815, Y=0.4477277815, Z=0.4477277815, AA=0.4477277815, AB=0.4477277815, AC=0.4477277815, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:AJ  =I7/I10   <- as written in I11  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=1337303.211, T=2233500, U=2233500, V=878899.2246, W=951921.9437, X=938719.9485, Y=2233500, Z=2233500, AA=2233500, AB=2233500, AC=874420.6104, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[12] E="Proportion of children reached who would have received VAS without this program" | F="%" | G="input" | H="-"
    S:AC  ='Main CEA'!S42   <- as written in S12  fmt 0%
        values: S=0.4302, T=0.4267, U=0.4191, V=0.4288, W=0.5901, X=0.4024, Y=0.5663, Z=0.5304, AA=0.5714, AB=0.4295, AC=0.383
[13] E="Mortality rate among people under age five" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I55   <- as written in I13  fmt 0.00%
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=0.007687113763, S=0.02090644034, T=0.00881532259, U=0.01948251437, V=0.01837152435, W=0.02532440086, X=0.009466240368, Y=0.004940855814, Z=0.004292456761, AA=0.003240522285, AB=0.001778755839, AC=0.02313487904, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[14] E="Effect of VAS on under-five mortality" | F="%" | G="input"
    H  ='Main CEA'!H$56   <- as written in H14  (pattern 1 of 2 in this row)
        values: H=-
    I:AJ  ='Main CEA'!I54   <- as written in I14  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.03581190789, J=0.0600253005, K=0.02913181131, L=0.05338693665, M=0.03317016307, N=0.03544368651, O=0.06613251834, P=0.04002411913, Q=0.06668536729, R=0.04824841863, S=0.0495947587, T=0.02933815173, U=0.04638851356, V=0.05204574718, W=0.06190215636, X=0.03178456338, Y=0.01987708032, Z=0.02656778406, AA=0.01912246982, AB=0.01657957801, AC=0.06736333015, AD=0.01621450088, AE=0.02302358616, AF=0.04214369944, AG=0.04031973145, AH=0.07113404104, AI=0.06349646327, AJ=0.03167979276
[15] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:R,AD:AJ  =I11*I13*I14   <- as written in I15  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
    S:AC  =S11*(1-S12)*S13*S14   <- as written in S15  (pattern 2 of 2 in this row)  fmt #,##0
        values: S=790.0747955, T=331.1607508, U=1172.580844, V=480.0182184, W=611.679906, X=168.7875517, Y=95.13277207, Z=119.6121528, AA=59.31945059, AB=37.57780574, AC=840.8070244
[17] C="Initial cost-effectiveness estimate"
[18] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:AJ  =I7/I15   <- as written in I18
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=757.8368573, T=3019.681522, U=852.8196628, V=819.7763854, W=696.772766, X=2490.059224, Y=10511.62474, Z=8360.354503, AA=16857.87697, AB=26611.4527, AC=465.6269377, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[19] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:AJ  ='Main CEA'!H$69   <- as written in H19  fmt 0
        values: H=118.73259, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[20] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AJ  =((I15*$H19)/I7)/'Main CEA'!$H$94   <- as written in I20  fmt #,##0.0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=46.70532753, T=11.72144094, U=41.50352082, V=43.17643111, W=50.79851045, X=14.21452883, Y=3.36722624, Z=4.233674376, AA=2.099613059, AB=1.330067134, AC=76.01583105, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[22] C="Percentage of program impact coming from different benefits"
[23] E="Mortalities averted for people under age five" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I98   <- as written in I23  fmt 0%
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=0.9261777063, T=0.8410203305, U=0.9212073521, V=0.9168387388, W=0.9382612401, X=0.8503157808, Y=0.7477950045, Z=0.720351803, AA=0.6604012002, AB=0.5163097733, AC=0.9328107758, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[24] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I99   <- as written in I24  fmt 0%
        values: I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=0.07382229368, T=0.1589796695, U=0.07879264786, V=0.08316126125, W=0.06173875986, X=0.1496842192, Y=0.2522049955, Z=0.279648197, AA=0.3395987998, AB=0.4836902267, AC=0.06718922419, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[26] C="Supplemental adjustments"
[27] E="Adjustment for charity-level factors" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I121   <- as written in I27  fmt 0%
        values: I=-0.47, J=-0.47, K=-0.47, L=-0.47, M=-0.47, N=-0.47, O=-0.66, P=-0.47, Q=-0.47, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=-0.47, AE=-0.47, AF=-0.47, AG=-0.49, AH=-0.49, AI=-0.49, AJ=-0.49
[28] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I133   <- as written in I28  fmt 0%
        values: I=0.265, J=0.265, K=0.265, L=0.265, M=0.265, N=0.265, O=0.265, P=0.265, Q=0.265, R=0.265, S=0.265, T=0.265, U=0.265, V=0.265, W=0.265, X=0.265, Y=0.265, Z=0.265, AA=0.265, AB=0.265, AC=0.265, AD=0.265, AE=0.265, AF=0.265, AG=0.265, AH=0.265, AI=0.265, AJ=0.265
[29] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:AJ  ='Main CEA'!I136   <- as written in I29  fmt 0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.002238100613, T=-0.007621636937, U=-0.002357736254, V=-0.002396613044, W=-0.002084608495, X=-0.006354341287, Y=-0.02359027637, Z=-0.01807382038, AA=-0.03341114468, AB=-0.0412343877, AC=-0.001384972696, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[30] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$139   <- as written in H30  (pattern 1 of 2 in this row)
        values: H=-
    I:AJ  ='Main CEA'!I137   <- as written in I30  (pattern 2 of 2 in this row)  fmt 0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=-0.1461798881, T=-0.1814104521, U=-0.1942493652, V=-0.1459093304, W=-0.1464418768, X=-0.1845014486, Y=-0.1424621541, Z=-0.155917062, AA=-0.1185085726, AB=-0.09942729757, AC=-0.1476360532, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[32] C="Final cost-effectiveness estimate"
[33] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:AJ  =I20/I23*(1+I27)*(1+I28)*(1+SUM(I29:I30))   <- as written in I33  fmt #,##0.0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=54.32367013, T=14.29778312, U=45.78740799, V=50.7373673, W=58.31615359, X=17.11073581, Y=4.750277822, Z=6.141128308, AA=3.410820803, AB=2.800386128, AC=87.72428732, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[34] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:AJ  =I18*('Main CEA'!I56/SUM('Main CEA'!I56))/(1+'Main CEA'!I160)   <- as written in I34  fmt "$"#,##0
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=876.7649949, T=3668.524545, U=1045.835006, V=948.2999878, W=806.2207686, X=3031.91976, Y=12418.38325, Z=9971.805746, AA=19583.93105, AB=30509.73004, AC=539.0800072, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[35] E="Difference compared to final estimates from main CEA"
    I:AJ  =(I33-'Main CEA'!I3)/'Main CEA'!I3   <- as written in I35  fmt 0.0%
        values: I=#VALUE!, J=#VALUE!, K=#VALUE!, L=#VALUE!, M=#VALUE!, N=#VALUE!, O=#VALUE!, P=#VALUE!, Q=#VALUE!, R=#VALUE!, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=#VALUE!, AE=#VALUE!, AF=#VALUE!, AG=#VALUE!, AH=#VALUE!, AI=#VALUE!, AJ=#VALUE!
[36] A="Copy of simple CEA (for sensitivity analysis)"
[38] C="Grant"
[39] E="Grant size" | F="$" | G="input"
    H  =Inputs!H$8   <- as written in H39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=1000000
    I,Z:AF  =#REF!   <- as written in I39  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=#REF!, Z=#REF!, AA=#REF!, AB=#REF!, AC=#REF!, AD=#REF!, AE=#REF!, AF=#REF!
    J:Y  EMPTY (no value, no formula)
[41] C="Under-five mortality benefits"
[42] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I,Z:AF  entered values: I=15.8830579, Z=27.76805942, AA=18.51873562, AB=22.80431818, AC=22.80431818, AD=26.73726022, AE=24.01767355, AF=23.18342865  fmt "$"#,##0.00
    J:Y  EMPTY (no value, no formula)
[43] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I,Z:AF  =$H39/I42   <- as written in I43  fmt #,##0
        values: I=62960.16839, Z=36012.59939, AA=53999.36695, AB=43851.34395, AC=43851.34395, AD=37400.98992, AE=41636.00599, AF=43134.25831
    J:Y  EMPTY (no value, no formula)
[44] E="Years of effective coverage provided by nets" | F="#" | G="input" | H="-"
    I,Z:AF  entered values: I=2.0467, Z=1.69118821, AA=2.0467, AB=2.0467, AC=2.0678, AD=2.0467, AE=2.0467, AF=2.0467  fmt 0.0
    J:Y  EMPTY (no value, no formula)
[45] E="Malaria-attributable mortality rate among people under five" | F="%" | G="input"
    H  =#REF!   <- as written in H45
        values: H=#REF!
    I,Z:AF  entered values: I=0.001686481583, Z=0.007982925921, AA=0.008803121498, AB=0.005666212536, AC=0.00514238385, AD=0.004999306235, AE=0.00335652829, AF=0.006442183356  fmt 0.00%
    J:Y  EMPTY (no value, no formula)
[46] E="Effect of LLIN distributions on deaths related to malaria" | F="%" | G="input"
    H  ='Main CEA'!H$56   <- as written in H46
        values: H=-
    I,Z:AF  entered values: I=0.2403545061, Z=0.5583284785, AA=0.4601564733, AB=0.501723259, AC=0.501723259, AD=0.4019209571, AE=0.3893226324, AF=0.5134921505  fmt 0%
    J:Y  EMPTY (no value, no formula)
[47] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I,Z:AF  =I43*I44*I45*I46   <- as written in I47  fmt #,##0
        values: I=52.23407906, Z=271.455279, AA=447.6979336, AB=255.1491894, AC=233.9484461, AD=153.8111004, AE=111.3584596, AF=292.040723
    J:Y  EMPTY (no value, no formula)
[49] C="Initial cost-effectiveness estimate"
[50] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I,Z:AF  =$H39/I47   <- as written in I50  fmt "$"#,##0
        values: I=19144.58947, Z=3683.848049, AA=2233.648907, AB=3919.27563, AC=4274.446001, AD=6501.481347, AE=8980.009271, AF=3424.179991
    J:Y  EMPTY (no value, no formula)
[51] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:I,Z:AF  ='Main CEA'!H$69   <- as written in H51  fmt 0
        values: H=118.73259, I=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-
    J:Y  EMPTY (no value, no formula)
[52] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I,Z:AF  =((I47*$H51)/$H39)/'Main CEA'!$H$94   <- as written in I52  fmt #,##0.0
        values: I=1.848826201, Z=9.608164658, AA=15.8462767, AB=9.031010313, AC=8.280609609, AD=5.444146763, AE=3.941534754, AF=10.33678683
    J:Y  EMPTY (no value, no formula)
[54] C="Percentage of program impact coming from different benefits"
[55] E="Mortalities averted for people under age five" | F="%" | G="input" | H="-"
    I,Z:AF  =1-SUM(I56:I58)   <- as written in I55  fmt 0%
        values: I=0.3049003132, Z=0.3548472027, AA=0.3513289926, AB=0.327730822, AC=0.2764745974, AD=0.375702225, AE=0.1781634799, AF=0.2825958473
    J:Y  EMPTY (no value, no formula)
[56] E="Mortalities averted for people over age five" | F="%" | G="input" | H="-"
    I,Z:AF  entered values: I=0.09054784574, Z=0.05304547071, AA=0.06825015996, AB=0.1202690286, AC=0.1194102491, AD=0.05185794204, AE=0.1696870793, AF=0.04257862891  fmt 0%
    J:Y  EMPTY (no value, no formula)
[57] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I,Z:AF  entered values: I=0.2338784616, Z=0.2214339471, AA=0.209747468, AB=0.1813267699, AC=0.233441774, AD=0.2017664535, AE=0.2814760614, AF=0.3041521443  fmt 0%
    J:Y  EMPTY (no value, no formula)
[58] E="Additional benefits" | F="%" | G="input" | H="-"
    I,Z:AF  entered values: I=0.3706733795, Z=0.3706733795, AA=0.3706733795, AB=0.3706733795, AC=0.3706733795, AD=0.3706733795, AE=0.3706733795, AF=0.3706733795  fmt 0%
    J:Y  EMPTY (no value, no formula)
[60] C="Downside adjustments"
[61] E="Total downside adjustment" | F="%" | G="input" | H="-"
    I,Z:AF  entered values: I=-0.0976, Z=-0.431150656, AA=-0.2416, AB=-0.1456, AC=-0.482555584, AD=-0.595466656, AE=-0.2416, AF=-0.2416  fmt 0%
    J:Y  EMPTY (no value, no formula)
[63] C="Leverage and funging adjustment"
[64] E="Adjustment for leverage and funging" | F="%" | G="input"
    H  ='Main CEA'!H$139   <- as written in H64
        values: H=-
    I,Z:AF  entered values: I=0.08714372699, Z=-0.05362060588, AA=-0.2605603647, AB=-0.2324862151, AC=-0.1061437711, AD=0.008298887646, AE=-0.3715504962, AF=-0.2874789984  fmt 0%
    J:Y  EMPTY (no value, no formula)
[66] C="Final cost-effectiveness estimate"
[67] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I,Z:AF  =I52/I55*(1+I61)*(1+I64)   <- as written in I67  fmt #,##0.0
        values: I=5.948730137, Z=14.57677963, AA=25.2938125, AB=18.07034628, AC=13.8528283, AD=5.910574149, AE=10.5442425, AF=19.76586289
    J:Y  EMPTY (no value, no formula)
```
