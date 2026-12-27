# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation" | V="Malaria Consortium"
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N="Ghana" | O="Guinea" | P:Q="Nigeria" | R="South Sudan" [note] | S="Togo" | T="Uganda" | U="Zambia" | V:AH="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | P="GF states" | Q="PMI states" | V="Abia" | W="Anambra" | X="Bayelsa" | Y="Borno" | Z="Edo" | AA="Ekiti" | AB="Enugu" | AC="FCT" | AD="Imo" | AE="Kogi" | AF="Lagos" | AG="Ondo" | AH="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="main"
    F,H:AH  =F239   <- as written in F4
        values: F=xbenchmark, H=-, I=11.69648357, J=14.99934524, K=15.47104338, L=17.03192501, M=13.4441615, N=6.263384155, O=19.83900932, P=26.06005878, Q=15.38091501, R=13.81751614, S=9.191672825, T=21.30939782, U=8.709837798, V=17.07764648, W=7.608106722, X=14.47939377, Y=19.41460083, Z=9.799847742, AA=15.05153964, AB=9.444652476, AC=14.83791207, AD=9.866810079, AE=18.36011648, AF=5.714369176, AG=11.28997602, AH=13.4126089
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | G="input"
    F,I:AH  =Inputs!F8   <- as written in F8
        values: F=$, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
    H  entered values: H=276000000  fmt "$"#,##0
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | G="input"
    F,H:AH  =Inputs!F11   <- as written in F11
        values: F=%, H=-, I=0.957403, J=0.956397, K=0.946536, L=0.944143, M=0.944143, N=0.9562847, O=0.9562847, P=0.9613383, Q=0.962933, R=0.936798, S=0.9595745, T=0.9553321, U=0.95396, V=0.958677, W=0.957101, X=0.957101, Y=0.959273, Z=0.957101, AA=0.957101, AB=0.957101, AC=0.95754, AD=0.957101, AE=0.957205, AF=0.957101, AG=0.957101, AH=0.957101
[12] E="Percentage of total costs covered by other philanthropic actors" | G="input"
    F,H:AH  =Inputs!F12   <- as written in F12
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[13] E="Percentage of total costs covered by domestic governments" | G="input"
    F,H:AH  =Inputs!F13   <- as written in F13
        values: F=%, H=-, I=0.042597, J=0.043603, K=0.0534641, L=0.0560289, M=0.0560289, N=0.0437153, O=0.0437153, P=0.0386617, Q=0.0386617, R=0.0632021, S=0.0404255, T=0.0446679, U=0.04604, V=0.041323, W=0.042899, X=0.042899, Y=0.040727, Z=0.042899, AA=0.042899, AB=0.042899, AC=0.04246, AD=0.042899, AE=0.042795, AF=0.042899, AG=0.042899, AH=0.042899
[15] C="Total costs"
[16] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:AH  =IF(I8="-",$H8/I11,I8/I11)   <- as written in I16  fmt "$"#,##0
        values: I=288279857.1, J=288583088.4, K=291589543.3, L=292328598.5, M=292328598.5, N=288616977.8, O=288616977.8, P=287099765, Q=286624303, R=294620611.9, S=287627484.9, T=288904769.3, U=289320306.9, V=287896757.7, W=288370819.8, X=288370819.8, Y=287717886.4, Z=288370819.8, AA=288370819.8, AB=288370819.8, AC=288238611.4, AD=288370819.8, AE=288339488.4, AF=288370819.8, AG=288370819.8, AH=288370819.8
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:AH  =I11*I$16   <- as written in I19  fmt "$"#,##0
        values: I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[20] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:AH  =I12*I$16   <- as written in I20  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[21] E="Total spending contributed by domestic governments" | F="$" | G="calc" | H="-"
    I:AH  =I13*I$16   <- as written in I21  fmt "$"#,##0
        values: I=12279857.07, J=12583088.4, K=15589572.5, L=16378849.81, M=16378849.81, N=12616977.77, O=12616977.77, P=11099764.98, Q=11081382.82, R=18620641.38, S=11627484.89, T=12904769.35, U=13320306.93, V=11896757.72, W=12370819.8, X=12370819.8, Y=11717886.36, Z=12370819.8, AA=12370819.8, AB=12370819.8, AC=12238611.44, AD=12370819.8, AE=12339488.41, AF=12370819.8, AG=12370819.8, AH=12370819.8
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AH  =SUM(I19:I20)   <- as written in I24  fmt "$"#,##0
        values: I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[25] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:AH  =I21   <- as written in I25  fmt "$"#,##0
        values: I=12279857.07, J=12583088.4, K=15589572.5, L=16378849.81, M=16378849.81, N=12616977.77, O=12616977.77, P=11099764.98, Q=11081382.82, R=18620641.38, S=11627484.89, T=12904769.35, U=13320306.93, V=11896757.72, W=12370819.8, X=12370819.8, Y=11717886.36, Z=12370819.8, AA=12370819.8, AB=12370819.8, AC=12238611.44, AD=12370819.8, AE=12339488.41, AF=12370819.8, AG=12370819.8, AH=12370819.8
[27] C="Cost per net"
[28] E="Total cost per insecticide-treated net (ITN) distributed" | G="input"
    F,H:AH  =Inputs!F16   <- as written in F28
        values: F=$, H=-, I=4.89, J=4.79932, K=4.95, L=4.85, M=4.44, N=4.79, O=4.39, P=4.34117, Q=4.82, R=5.32824, S=3.66624, T=4.44504, U=3.85, V=4.84, W=4.91, X=4.19, Y=4.91, Z=4.19, AA=4.19, AB=4.19, AC=4.71, AD=4.19, AE=4.67, AF=4.91, AG=4.91, AH=4.19
[29] E="Upstream costs per ITN distributed" | F="$" | G="calc" | H="-"
    I:AH  =(I24/I16)*I28   <- as written in I29  fmt "$"#,##0.00
        values: I=4.68170067, J=4.59005525, K=4.6853532, L=4.57909355, M=4.19199492, N=4.580603713, O=4.198089833, P=4.173332988, Q=4.64133706, R=4.991484576, S=3.518030415, T=4.246489398, U=3.672746, V=4.63999668, W=4.69936591, X=4.01025319, Y=4.71003043, Z=4.01025319, AA=4.01025319, AB=4.01025319, AC=4.5100134, AD=4.01025319, AE=4.47014735, AF=4.69936591, AG=4.69936591, AH=4.01025319
[30] E="Cost per under-5 targeted"
    I:AH  =I28/I40/I50   <- as written in I30  fmt "$"#,##0.00
        values: I=13.73649056, J=17.33046247, K=17.27293144, L=17.2905138, M=15.49329608, N=19.97288276, O=15.05683873, P=14.30853058, Q=17.09427524, R=18.97142782, S=15.86813481, T=15.65018441, U=14.51211074, V=21.67017687, W=24.51035127, X=18.46080243, Y=15.43126172, Z=19.63550352, AA=19.24770245, AB=21.6164015, AC=21.81038189, AD=19.22283703, AE=21.53686215, AF=26.43378345, AG=22.85776229, AH=22.24835536
[31] A="Outputs"
[33] C="Target population"
[34] E="Number of ITNs distributed" | F="#" | G="calc" | H="-"
    I:AH  =I19/I29   <- as written in I34  fmt #,##0
        values: I=58952936.01, J=60129995.17, K=58906978.45, L=60273937.84, M=65839774.44, N=60254066.34, O=65744186.28, P=66134190.78, Q=59465623.04, R=55294170.67, S=78452988.59, T=64994863.79, U=75148131.67, V=59482801.18, W=58731327.86, X=68823584.68, Y=58598347.53, Z=68823584.68, AA=68823584.68, AB=68823584.68, AC=61197157.42, AD=68823584.68, AE=61742931.14, AF=58731327.86, AG=58731327.86, AH=68823584.68
[35] E="People in the population per ITN distributed"
    F:AH  =Inputs!F21   <- as written in F35
        values: F=#, G=input, H=1.8, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[36] E="People in the target population" | F="#" | G="calc" | H="-"
    I:AH  =I34*$H35   <- as written in I36  fmt #,##0
        values: I=106115284.8, J=108233991.3, K=106032561.2, L=108493088.1, M=118511594, N=108457319.4, O=118339535.3, P=119041543.4, Q=107038121.5, R=99529507.2, S=141215379.5, T=116990754.8, U=135266637, V=107069042.1, W=105716390.2, X=123882452.4, Y=105477025.5, Z=123882452.4, AA=123882452.4, AB=123882452.4, AC=110154883.4, AD=123882452.4, AE=111137276, AF=105716390.2, AG=105716390.2, AH=123882452.4
[38] C="ITN usage"
[39] E="Proportion of distributed ITNs that are used"
    F:AH  =Inputs!F24   <- as written in F39
        values: F=%, G=input, H=-, I=0.68011, J=0.645514, K=0.75403, L=0.62, M=0.75403, N=0.7, O=0.71947, P=0.72508, Q=0.72508, R=0.70834, S=0.66388, T=0.71869, U=0.7, V=0.6018, W=0.4737, X=0.7564, Y=0.8273, Z=0.4538, AA=0.5391, AB=0.4584, AC=0.7485, AD=0.2807, AE=0.7289, AF=0.576, AG=0.5384, AH=0.5676
[40] E="People sleeping under each used ITN" | G="input"
    F,H:AH  =Inputs!F25   <- as written in F40
        values: F=#, H=-, I=1.738, J=1.88525, K=1.8492, L=1.81, M=1.8492, N=1.77, O=1.7399, P=1.7129, Q=1.7129, R=1.7388, S=1.6495, T=1.6812, U=1.77, V=1.7129, W=1.7129, X=1.7129, Y=1.7129, Z=1.7129, AA=1.7129, AB=1.7129, AC=1.7129, AD=1.7129, AE=1.7129, AF=1.7129, AG=1.7129, AH=1.7129
[41] E="People sleeping under distributed ITNs immediately following a distribution" | F="#" | G="calc" | H="-"
    I:AH  =I34*I39*I40   <- as written in I41  fmt #,##0
        values: I=69684208.51, J=73175514.41, K=82137079.48, L=67639413.04, M=91803839.35, N=74654788.2, O=82298957.19, P=82137972.65, Q=73855681.33, R=68103706.27, S=85911518.92, T=78530799.94, U=93108535.14, V=61316252.65, W=47654642.3, X=89170421.32, Y=83038673.47, Z=53497537.28, AA=63553376.7, AB=54039821.7, AC=78461221.29, AD=33091138.64, AE=77088075.31, AF=57946113.5, AG=54163519.98, AH=66913182.37
[42] E="Proportion of target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I41/I36   <- as written in I42  fmt 0%
        values: I=0.6566839889, J=0.6760862603, K=0.7746401533, L=0.6234444444, M=0.7746401533, N=0.6883333333, O=0.6954476961, P=0.6899941844, Q=0.6899941844, R=0.68425644, S=0.6083722556, T=0.67125646, U=0.6883333333, V=0.5726795667, W=0.4507781833, X=0.7197986444, Y=0.7872678722, Z=0.4318411222, AA=0.51301355, AB=0.4362185333, AC=0.7122809167, AD=0.2671172389, AE=0.6936293389, AF=0.548128, AG=0.5123474222, AH=0.5401344667
[43] E="Adjustment for higher ITN use among people under age 5"
    F:AH  =Inputs!F26   <- as written in F43  fmt 0%
        values: F=%, G=input, H=-%, I=0.12381, J=0.125503, K=0.12381, L=0.12381, M=0.12381, N=0.12381, O=0.12381, P=0.12381, Q=0.12381, R=0.12381, S=0.12381, T=0.12381, U=0.12381, V=0.12381, W=0.12381, X=0.12381, Y=0.12381, Z=0.12381, AA=0.12381, AB=0.12381, AC=0.12381, AD=0.12381, AE=0.12381, AF=0.12381, AG=0.12381, AH=0.12381
[44] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I42*(1+I43)   <- as written in I44  fmt 0%
        values: I=0.7379880336, J=0.7609371142, K=0.8705483507, L=0.7006331011, M=0.8705483507, N=0.7735558833, O=0.7815510754, P=0.7754223644, Q=0.7754223644, R=0.7689742298, S=0.6836948245, T=0.7543647223, U=0.7735558833, V=0.6435830238, W=0.5065890302, X=0.8089169146, Y=0.8847395075, Z=0.4853073716, AA=0.5765297576, AB=0.4902267499, AC=0.800468417, AD=0.3001890242, AE=0.7795075873, AF=0.6159917277, AG=0.5757811566, AH=0.607008515
[46] C="Age distribution of population"
[47] E="Total population"
    F:AH  =Inputs!F29   <- as written in F47
        values: F=#, G=input, H=-, I=17749358.63, J=33836062, K=94250310.8, L=94250310.8, M=94250310.8, N=34245939.47, O=13429750.83, P=99436814, Q=67057582, R=9672522.382, S=8370929.821, T=43315053, U=19515270.82, V=5414750, W=7506871, X=729838, Y=4613820, Z=3861890, AA=1692628, AB=5224428, AC=8034359, AD=12623922, AE=3011449, AF=5598175, AG=3884494, AH=3928741
[48] E="Population under age 5"
    F:AH  =Inputs!F30   <- as written in F48
        values: F=#, G=input, H=-, I=3635515.155, J=4970275, K=14606227.34, L=14606227.34, M=14606227.34, N=4640134.604, O=2250476.014, P=17612741, Q=11038555, R=1562333.959, S=1172509.557, T=7317718.23, U=2925037.659, V=706040, W=877928, X=96707, Y=857055, Z=481105, AA=215112, AB=591204, AC=1012924, AD=1606419, AE=381222, AF=607067, AG=487136, AH=431954
[49] E="Population age 5-14"
    F:AH  =Inputs!F31   <- as written in F49
        values: F=#, G=input, H=-, I=5379381.701, J=8202822, K=25596507.3, L=25596507.3, M=25596507.3, N=8242947.721, O=3795277.014, P=29101171, Q=18926020, R=2732617.204, S=2136532.336, T=12517987.02, U=5346519.649, V=1375589, W=1889964, X=183821, Y=1568098, Z=873743, AA=398408, AB=1351272, AC=1939847, AD=3185924, AE=764359, AF=1290540, AG=945810, AH=911227
[50] E="Proportion of population under age 5" | F="#" | G="calc" | H="-"
    I:AH  =I48/I47   <- as written in I50  fmt 0%
        values: I=0.2048251563, J=0.1468928329, K=0.1549727233, L=0.1549727233, M=0.1549727233, N=0.1354944462, O=0.1675739217, P=0.1771249529, Q=0.1646130784, R=0.1615229096, S=0.1400692135, T=0.1689416894, U=0.1498845538, V=0.1303919849, W=0.1169499249, X=0.1325047476, Y=0.185758222, Z=0.1245776032, AA=0.1270875822, AB=0.1131614791, AC=0.1260740278, AD=0.1272519745, AE=0.126590887, AF=0.1084401613, AG=0.1254052651, AH=0.1099471816
[51] E="Proportion of population age 5-14" | F="#" | G="calc" | H="-"
    I:AH  =I49/I47   <- as written in I51  fmt 0%
        values: I=0.303074709, J=0.242428389, K=0.2715800837, L=0.2715800837, M=0.2715800837, N=0.2406985426, O=0.2826021913, P=0.2926599298, Q=0.2822353481, R=0.282513402, S=0.2552323795, T=0.2889985387, U=0.2739659469, V=0.2540447851, W=0.2517645501, X=0.2518654825, Y=0.3398697825, Z=0.2262475109, AA=0.2353783584, AB=0.2586449655, AC=0.2414439036, AD=0.2523719649, AE=0.2538176805, AF=0.2305286991, AG=0.2434834498, AH=0.2319386796
[52] E="Proportion of population over age 14" | F="#" | G="calc" | H="-"
    I:AH  =1-SUM(I50:I51)   <- as written in I52  fmt 0%
        values: I=0.4921001347, J=0.6106787782, K=0.5734471929, L=0.5734471929, M=0.5734471929, N=0.6238070112, O=0.5498238871, P=0.5302151173, Q=0.5531515735, R=0.5559636884, S=0.604698407, T=0.5420597719, U=0.5761494993, V=0.6155632301, W=0.631285525, X=0.6156297699, Y=0.4743719954, Z=0.6491748859, AA=0.6375340595, AB=0.6281935554, AC=0.6324820686, AD=0.6203760606, AE=0.6195914326, AF=0.6610311396, AG=0.631111285, AH=0.6581141389
[54] C="Age breakdown of target population"
[55] E="People under age 5 in the target population" | F="#" | G="calc" | H="-"
    I:AH  =I$36*I50   <- as written in I55  fmt #,##0
        values: I=21735079.8, J=15898797.59, K=16432154.77, L=16813469.33, M=18366064.47, N=14695364.43, O=19830620.02, P=21085227.77, Q=17619874.68, R=16076295.6, S=19779927.14, T=19764615.76, U=20274379.53, V=13960944.92, W=12363523.89, X=16415013.09, Y=19593224.73, Z=15432979, AA=15743921.35, AB=14018721.55, AC=13887669.83, AD=15764286.67, AE=14068966.35, AF=11463902.4, AG=13257391.94, AH=13620526.49
[56] E="People age 5-14 in the target population" | F="#" | G="calc" | H="-"
    I:AH  =I$36*I51   <- as written in I56  fmt #,##0
        values: I=32160859.06, J=26238992.14, K=28796331.85, L=29464561.96, M=32185388.62, N=26105518.72, O=33443011.99, P=34838689.73, Q=30209941.47, R=28118419.68, S=36042737.32, T=33810157.19, U=37058452.29, V=27200331.8, W=26615639.4, X=31201713.65, Y=35848453.73, Z=28028096.51, AA=29159248.28, AB=32041572.64, AC=26596225.04, AD=31264457.93, AE=28208605.62, AF=24370661.89, AG=25740191.38, AH=28733132.44
[57] E="People over age 14 in the target population" | F="#" | G="calc" | H="-"
    I:AH  =I$36*I52   <- as written in I57  fmt #,##0
        values: I=52219345.95, J=66096201.56, K=60804074.59, L=62215056.83, M=67960140.91, N=67656436.26, O=65065903.29, P=63117625.9, Q=59208305.32, R=55334791.93, S=85392715.01, T=63415981.87, U=77933805.18, V=65907765.41, W=66737226.85, X=76265725.68, Y=50035347.08, Z=80421376.91, AA=78979282.79, AB=77822158.23, AC=69670988.49, AD=76853707.81, AE=68859704.08, AF=69881825.86, AG=66718806.84, AH=81528793.49
[59] C="Effective coverage for people under age 5"
[60] D="In the absence of a distribution"
[61] G="supp"
    E:F,H:AH  =Coverage!E71   <- as written in E61
        values: E=Effective ITN coverage rate among people…, F=%, H=-, I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.302023334, O=0.1562610035, P=0.1787645699, Q=0.1575049929, R=0.1890820627, S=0.1866108972, T=0.1915978459, U=0.1904878743, V=0.1867400086, W=0.1551776327, X=0.1691387505, Y=0.3400405029, Z=0.1207251813, AA=0.1388320014, AB=0.1347062057, AC=0.2425611795, AD=0.08112221742, AE=0.1713089017, AF=0.1721681872, AG=0.1604160402, AH=0.1527422991
[62] E="Adjustment for ITNs from routine channels disproportionally covering very young children"
    F:AH  =Inputs!F34   <- as written in F62
        values: F=%, G=input, H=-, I=-0.099322, J=-0.15, K=-0.2076579462, L=-0.205166, M=-0.205166, N=-0.15, O=-0.21, P=0, Q=-0.144614, R=0, S=0, T=0, U=-0.204316, V=-0.1, W=-0.22854, X=-0.15413, Y=-0.1, Z=-0.20925, AA=-0.21595, AB=-0.22424, AC=-0.05, AD=-0.21678, AE=-0.05, AF=-0.22537, AG=-0.20408, AH=-0.20948
[63] E="Adjustment for the effect of the grant being to speed up campaigns"
    F:U  =Inputs!F35   <- as written in F63
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.3366667, R=0, S=0, T=0, U=0
[64] D="1st year following a distribution"
[65] E="Effective ITN coverage rate among people under age 5 in the 1st year following a distribution" | G="supp"
    F,H:AH  =Coverage!F80   <- as written in F65  fmt 0%
        values: F=%, H=-, I=0.5987328839, J=0.6359692913, K=0.7118339743, L=0.603862608, M=0.7155082739, N=0.6832124929, O=0.6390938596, P=0.6592673137, Q=0.652565943, R=0.6434016319, S=0.5949738594, T=0.6288775306, U=0.6465703733, V=0.5810135393, W=0.4796494758, X=0.6772792366, Y=0.7622813725, Z=0.4463316849, AA=0.516423301, AB=0.4575605352, AC=0.6934920879, AD=0.2930263083, AE=0.6594813034, AF=0.5574701288, AG=0.5265420383, AH=0.5428386071
[66] E="Increase in effective coverage achieved for people under age 5 in the 1st year following a distribution" | F="ppt" | G="calc" | H="-"
    I:U  =(I65-I61)*(1+I62)*(1+I63)   <- as written in I66  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.3777509894, J=0.3865742433, K=0.4310950909, L=0.3508289823, M=0.4230597235, N=0.3240107851, O=0.3814379563, P=0.4805027438, Q=0.2809005624, R=0.4543195692, S=0.4083629622, T=0.4372796847, U=0.3628975472
    V:AH  =(V65-V61)*(1+V62)   <- as written in V66  (pattern 2 of 2 in this row)  fmt 0%
        values: V=0.3548461776, W=0.2503170481, X=0.429820793, Y=0.3800167827, Z=0.2574733427, AA=0.2960504585, AB=0.2504574746, AC=0.4283843629, AD=0.1659675221, AE=0.4637637816, AF=0.298466443, AG=0.2914070044, AH=0.3083789334
[67] D="2nd year following a distribution"
[68] E="Effective ITN coverage rate among people under age 5 in the 2nd year following a distribution" | G="supp"
    F,H:AH  =Coverage!F85   <- as written in F68
        values: F=%, H=-, I=0.428842427, J=0.4584746949, K=0.4218270827, L=0.3964267448, M=0.4616900501, N=0.5170755713, O=0.4579224237, P=0.5181013291, Q=0.5097356472, R=0.4649623715, S=0.4443501079, T=0.4623383953, U=0.4672343117, V=0.4643671689, W=0.3862114441, X=0.5292183679, Y=0.6156074807, Z=0.3551309338, AA=0.4091336176, AB=0.366127271, AC=0.5529111471, AD=0.2354134508, AE=0.5169741844, AF=0.4449099021, AG=0.4206463428, AH=0.430729417
[69] E="Increase in effective coverage achieved for people under age 5 in the 2nd year following the distribution" | F="ppt" | G="calc" | H="-"
    I:U  =(I68-I61)*(1+I62)*(1+I63)   <- as written in I69  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.2247343924, J=0.2357038362, K=0.2013104348, L=0.1859519054, M=0.2213163694, N=0.1827944017, O=0.2383125219, P=0.3393367592, Q=0.199857793, R=0.2758803088, S=0.2577392106, T=0.2707405494, U=0.2202027123
    V:AH  =(V68-V61)*(1+V62)   <- as written in V69  (pattern 2 of 2 in this row)  fmt 0%
        values: V=0.2498644443, W=0.1782333441, X=0.3045805459, Y=0.24801028, Z=0.1853563488, AA=0.2119299822, AB=0.1795272056, AC=0.2948324692, AD=0.1208439798, AE=0.3283820186, AF=0.2112739146, AG=0.2071225024, AH=0.2197543764
[70] D="3rd year following a distribution"
[71] E="Effective ITN coverage rate among people under age 5 in the 3rd year following a distribution" | G="supp"
    F,H:AH  =Coverage!F90   <- as written in F71  fmt 0%
        values: F=%, H=-, I=0.3138317595, J=0.331348556, K=0.2532815334, L=0.2704367434, M=0.3083078722, N=0.4006651534, O=0.3207595284, P=0.4024083276, Q=0.3923475113, R=0.3373274972, S=0.3319899083, T=0.3426245961, U=0.338988151, V=0.3688723957, W=0.309380504, X=0.4076966731, Y=0.4982430852, Z=0.279808353, AA=0.3207262151, AB=0.2907459432, AC=0.4387020894, AD=0.1875998776, AE=0.4000445329, AF=0.3525627947, AG=0.3336316471, AH=0.3385165239
[72] E="Increase in effective coverage achieved for people under age 5 in the 3rd year following the distribution" | F="ppt" | G="calc" | H="-"
    I:U  =(I71-I61)*(1+I62)*(1+I63)   <- as written in I72  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.1211468144, J=0.1276466182, K=0.06776470806, L=0.0858107687, M=0.09940299941, N=0.08384554649, O=0.1299538346, P=0.2236437578, Q=0.1332510583, R=0.1482454345, S=0.145379011, T=0.1510267502, U=0.1181592942
    V:AH  =(V71-V61)*(1+V62)   <- as written in V72  (pattern 2 of 2 in this row)  fmt 0%
        values: V=0.1639191484, W=0.1189613471, X=0.20178899, Y=0.142382324, Z=0.125795018, AA=0.1426141583, AB=0.1210493867, AC=0.1863338643, AD=0.08339543298, AE=0.2172988496, AF=0.1397390748, AG=0.1378657658, AH=0.1468582402
[74] A="Outcomes"
[76] C="Mortality reduction among people under age 5"
[77] E="Reduction in malaria incidence for children under age 5 receiving nets found in the Pryce et al. 2018 meta-analysis"
    F:AH  =Inputs!F158   <- as written in F77
        values: F=%, G=input, H=0.45, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[78] E="Difference in effective coverage between the treatment groups and the control groups of the Pryce et al. 2018 meta-analysis trials" | G="supp"
    F,H:AH  =Coverage!F18   <- as written in F78
        values: F=ppt, H=0.6005833053, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[79] E="Implied reduction in malaria incidence for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:AH="-"
    H  =H77/H78   <- as written in H79  fmt 0%
        values: H=0.7492715765
[80] E="Internal validity adjustment"
    F:AH  =Inputs!F159   <- as written in F80
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[81] E="External validity adjustment"
    F:AH  =Inputs!F160   <- as written in F81
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[82] E="Expected reduction in malaria incidence for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:AH="-"
    H  =H79*(1+H80)*(1+H81)   <- as written in H82  fmt 0%
        values: H=0.6762175978
[83] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | G="input"
    F,H:AH  =Inputs!F161   <- as written in F83
        values: F=%, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[84] E="Expected reduction in malaria mortality for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:AH="-"
    H  =H82*H83   <- as written in H84  fmt 0%
        values: H=0.6762175978
[85] D="1st year following a distribution"
[86] G="feed"
    E:F,H:AH  =E66   <- as written in E86
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.3777509894, J=0.3865742433, K=0.4310950909, L=0.3508289823, M=0.4230597235, N=0.3240107851, O=0.3814379563, P=0.4805027438, Q=0.2809005624, R=0.4543195692, S=0.4083629622, T=0.4372796847, U=0.3628975472, V=0.3548461776, W=0.2503170481, X=0.429820793, Y=0.3800167827, Z=0.2574733427, AA=0.2960504585, AB=0.2504574746, AC=0.4283843629, AD=0.1659675221, AE=0.4637637816, AF=0.298466443, AG=0.2914070044, AH=0.3083789334
[87] E="Insecticide resistance adjustment for distributed ITNs in the 1st year following a distribution"
    F:AH  ='Insecticide resistance'!F67   <- as written in F87
        values: F=%, G=calc, H=-, I=-0.06050548858, J=-0.05, K=-0.05305406083, L=-0.08050270768, M=-0.08050270768, N=-0.05, O=-0.1333784554, P=-0.04072260029, Q=-0.04777342407, R=-0.226343443, S=-0.2152833078, T=-0.07303894608, U=-0.04051240731, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05
[88] E="Expected reduction in malaria mortality for people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =$H$84*I86*(1+I87)   <- as written in I88  fmt 0%
        values: I=0.2399862317, J=0.2483378908, K=0.2760480807, L=0.2181385324, M=0.2630501807, N=0.208146705, O=0.2235320788, P=0.3116926442, Q=0.1808753463, R=0.2376819069, S=0.2166934105, T=0.2740988778, U=0.2354560557, V=0.2279555683, W=0.1608053533, X=0.2761197649, Y=0.2441253341, Z=0.165402605, AA=0.1901848033, AB=0.1608955643, AC=0.2751969926, AD=0.1066186511, AE=0.2979249688, AF=0.1917368481, AG=0.1872018173, AH=0.1981046985
[89] D="2nd year following a distribution"
[90] G="feed"
    E:F,H:AH  =E69   <- as written in E90
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.2247343924, J=0.2357038362, K=0.2013104348, L=0.1859519054, M=0.2213163694, N=0.1827944017, O=0.2383125219, P=0.3393367592, Q=0.199857793, R=0.2758803088, S=0.2577392106, T=0.2707405494, U=0.2202027123, V=0.2498644443, W=0.1782333441, X=0.3045805459, Y=0.24801028, Z=0.1853563488, AA=0.2119299822, AB=0.1795272056, AC=0.2948324692, AD=0.1208439798, AE=0.3283820186, AF=0.2112739146, AG=0.2071225024, AH=0.2197543764
[91] E="Insecticide resistance adjustment for distributed ITNs in the 2nd year following a distribution"
    F:AH  ='Insecticide resistance'!F68   <- as written in F91
        values: F=%, G=calc, H=-, I=-0.07920150614, J=-0.05, K=-0.05782763848, L=-0.1270096676, M=-0.1270096676, N=-0.05, O=-0.1841590874, P=-0.06712475538, Q=-0.05410994129, R=-0.239004721, S=-0.243275324, T=-0.1165854309, U=-0.06719973429, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05
[92] E="Expected reduction in malaria mortality for people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =$H$84*I90*(1+I91)   <- as written in I92  fmt 0%
        values: I=0.1399331495, J=0.1514177278, K=0.1282576019, L=0.1097732534, M=0.1306500078, N=0.1174283517, O=0.1314736777, P=0.2140626734, Q=0.1278345412, R=0.1419675654, S=0.1318878713, T=0.1617351188, U=0.1388985761, V=0.1605145976, W=0.1144982976, X=0.1956645888, Y=0.15932347, Z=0.1190741637, AA=0.1361452443, AB=0.1153294829, AC=0.1894023588, AD=0.07763098447, AE=0.2109548148, AF=0.1357237821, AG=0.133056887, AH=0.1411716877
[93] D="3rd year following a distribution"
[94] G="feed"
    E:F,H:AH  =E72   <- as written in E94
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.1211468144, J=0.1276466182, K=0.06776470806, L=0.0858107687, M=0.09940299941, N=0.08384554649, O=0.1299538346, P=0.2236437578, Q=0.1332510583, R=0.1482454345, S=0.145379011, T=0.1510267502, U=0.1181592942, V=0.1639191484, W=0.1189613471, X=0.20178899, Y=0.142382324, Z=0.125795018, AA=0.1426141583, AB=0.1210493867, AC=0.1863338643, AD=0.08339543298, AE=0.2172988496, AF=0.1397390748, AG=0.1378657658, AH=0.1468582402
[95] E="Insecticide resistance adjustment for distributed ITNs in the 3rd year following a distribution"
    F:AH  ='Insecticide resistance'!F69   <- as written in F95
        values: F=%, G=calc, H=-, I=-0.09948883299, J=-0.05, K=-0.06354602926, L=-0.1788230618, M=-0.1788230618, N=-0.05, O=-0.2400269376, P=-0.09493214116, Q=-0.06078371388, R=-0.2550261484, S=-0.27521936, T=-0.1636658755, U=-0.09615210614, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05
[96] E="Expected reduction in malaria mortality for people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =$H$84*I94*(1+I95)   <- as written in I96  fmt 0%
        values: I=0.07377132265, J=0.08200104505, K=0.04291177467, L=0.04765023044, M=0.05519791863, N=0.05386294233, O=0.0667842059, P=0.1368750818, Q=0.08462969002, R=0.07468077658, S=0.07125162326, T=0.08541225017, U=0.07221870675, V=0.1053027621, W=0.07642156855, X=0.1296306027, Y=0.09146736148, Z=0.08081156463, AA=0.09161629333, AB=0.07776293923, AC=0.1197021262, AD=0.05357378639, AE=0.1395942408, AF=0.0897693204, AG=0.08856589412, AH=0.09434272009
[97] D="Mortalities averted among people under age 5"
[98] E="Annual malaria mortality rate among 1-59-month-olds" | G="supp"
    F,H:AH  ='Malaria mortality'!F28   <- as written in F98
        values: F=%, H=-, I=0.00263528145, J=0.00234559497, K=0.003649272859, L=0.005659719124, M=0.002963100556, N=0.001323765576, O=0.003756511133, P=0.0036724, Q=0.003678559804, R=0.003315711377, S=0.001890378016, T=0.004335383268, U=0.0009635024768, V=0.004911591937, W=0.003266761823, X=0.002366899844, Y=0.004105035423, Z=0.002872470478, AA=0.004467252124, AB=0.003506852289, AC=0.003148660476, AD=0.005406623609, AE=0.003955648378, AF=0.002208887136, AG=0.003404729198, AH=0.004488076911
[99] E="Indirect malaria deaths per direct malaria death"
    F:H,J:AH  =Inputs!F162   <- as written in F99
        values: F=#, G=input, H=-, J=0.65, K=0.5687, L=0.573562193, M=0.573562193, N=0.68, O=0.63, P=0.63247, Q=0.63857, R=0.75, S=0.75, T=0.75, U=0.73408, V=0.51305, W=0.53133, X=0.63781, Y=0.6326, Z=0.5305, AA=0.51189, AB=0.54884, AC=0.59379, AD=0.48128, AE=0.60157, AF=0.55457, AG=0.51858, AH=0.53329
    I  entered values: I=0.5
[100] E="Total malaria-attributable mortality rate among 1-59-month-olds (including direct and indirect malaria deaths)" | F="%" | G="calc" | H="-"
    I:AH  =I98*(1+I99)   <- as written in I100  fmt 0.00%
        values: I=0.003952922175, J=0.0038702317, K=0.005724614334, L=0.008905920037, M=0.004662623009, N=0.002223926168, O=0.006123113147, P=0.005995082828, Q=0.006027577737, R=0.00580249491, S=0.003308161528, T=0.007586920719, U=0.001670790375, V=0.00743148418, W=0.005002490382, X=0.003876532234, Y=0.006701880832, Z=0.004396316067, AA=0.006753993814, AB=0.005431553099, AC=0.005018303579, AD=0.008008723419, AE=0.006335247773, AF=0.003433869674, AG=0.005170353665, AH=0.006881523447
[101] G="supp"
    E:F,H:AH  ='Malaria mortality'!E42   <- as written in E101
        values: E=Malaria-attributable mortality reduction…, F=ppt, H=-, I=0.000390375, J=6.106257459e-05, K=0, L=0, M=0, N=0, O=0.0003084847895, P=0.0001467213135, Q=0.0003929958967, R=0.0001086105, S=0.000173075904, T=0, U=0, V=0, W=0, X=0, Y=0.000575, Z=0, AA=0, AB=0, AC=0.000325, AD=0, AE=0.000525, AF=0, AG=0, AH=0
[102] E="Total malaria-attributable mortality rate among 1-59-month-olds (adjusted for SMC)" | F="%" | G="calc" | H="-"
    I:AH  =I100-I101   <- as written in I102  fmt 0.00%
        values: I=0.003562547175, J=0.003809169126, K=0.005724614334, L=0.008905920037, M=0.004662623009, N=0.002223926168, O=0.005814628357, P=0.005848361514, Q=0.005634581841, R=0.00569388441, S=0.003135085624, T=0.007586920719, U=0.001670790375, V=0.00743148418, W=0.005002490382, X=0.003876532234, Y=0.006126880832, Z=0.004396316067, AA=0.006753993814, AB=0.005431553099, AC=0.004693303579, AD=0.008008723419, AE=0.005810247773, AF=0.003433869674, AG=0.005170353665, AH=0.006881523447
[103] E="Adjustment for malaria-attributable mortality averted by malaria vaccines"
    F:AH  =Inputs!F163   <- as written in F103
        values: F=%, G=input, H=-, I=-0.024504, J=-0.108555, K=-0.051488, L=-0.107855, M=-0.107855, N=-0.1, O=-0.07, P=0, Q=-0.107855, R=0, S=0, T=0, U=0, V=-0.029405, W=-0.07, X=-0.11, Y=-0.065106, Z=-0.07, AA=-0.07, AB=-0.07, AC=-0.065106, AD=-0.07, AE=-0.029405, AF=-0.07, AG=-0.07, AH=-0.07
[104] E="Total malaria-attributable mortality rate among 1-59-month-olds (adjusted for SMC and vaccines)" | F="%" | G="calc" | H="-"
    I:AH  =I102*(1+I103)   <- as written in I104  fmt 0.00%
        values: I=0.003475250519, J=0.003395664771, K=0.005429865391, L=0.007945372032, M=0.004159735804, N=0.002001533551, O=0.005407604372, P=0.005848361514, Q=0.005026864016, R=0.00569388441, S=0.003135085624, T=0.007586920719, U=0.001670790375, V=0.007212961388, W=0.004652316055, X=0.003450113688, Y=0.005727984128, Z=0.004088573942, AA=0.006281214247, AB=0.005051344382, AC=0.004387741356, AD=0.007448112779, AE=0.005639397437, AF=0.003193498797, AG=0.004808428909, AH=0.006399816806
[105] E="Baseline proportion of people under age 5 represented by GBD burden estimates sleeping under nets"
    F:AH  =Inputs!F164   <- as written in F105
        values: F=%, G=input, H=-, I=0.44971, J=0.6350548306, K=0.6475995611, L=0.67518, M=0.67518, N=0.53928, O=0.6, P=0.4632, Q=0.50267, R=0.4257, S=0.6509, T=0.6584, U=0.53928, V=0.21, W=0.15, X=0.28, Y=0.5, Z=0.28, AA=0.21, AB=0.18, AC=0.32, AD=0.15, AE=0.33, AF=0.13, AG=0.32, AH=0.19
[106] E="Expected reduction in malaria-attributable mortality among the population represented by GBD burden estimates as a result of ITN use" | F="%" | G="calc" | H="-"
    I:AE  =$H84*(1+AVERAGE('Insecticide resistance'!I42,'Insecticide resistance'!I43,'Insecticide resistance'!I44))*I105   <- as written in I106  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.2673692543, J=0.3079445116, K=0.3803644839, L=0.3977723881, M=0.3977723881, N=0.309791083, O=0.3156713032, P=0.2920521902, Q=0.3169384163, R=0.256131964, S=0.374120714, T=0.3927908414, U=0.3398895252, V=0.132407081, W=0.09457644379, X=0.1765426951, Y=0.3152548126, Z=0.1765426951, AA=0.1324070213, AB=0.1134917325, AC=0.2017630801, AD=0.09457644379, AE=0.2080681763
    AF:AH  =$H84*(1+AVERAGE(AF87,AF91,AF95))*AF105   <- as written in AF106  (pattern 2 of 2 in this row)  fmt 0%
        values: AF=0.08351287333, AG=0.2055701497, AH=0.1220572764
[107] E="Total malaria-attributable mortality rate among 1-59-month-olds in the absence of ITNs" | F="%" | G="calc" | H="-"
    I:AH  =I104/(1-I106)   <- as written in I107  fmt 0.00%
        values: I=0.004743522627, J=0.004906636575, K=0.008762998972, L=0.01319330412, M=0.006907248559, N=0.002899895237, O=0.007902057005, P=0.008261006579, Q=0.007359313035, R=0.007654428116, S=0.005009089923, T=0.01249474026, U=0.002531076901, V=0.0083137624, W=0.005138275919, X=0.004189790615, Y=0.008365132365, Z=0.004965131668, AA=0.007239816828, AB=0.00569802287, AC=0.005496790799, AD=0.008226108906, AE=0.007121064299, AF=0.00348449935, AG=0.006052679047, AH=0.007289560735
[108] E="Expected annual malaria deaths among people under age 5 in the target population in the absence of an ITN distribution" | F="#" | G="calc" | H="-"
    I:AH  =I55*I107   <- as written in I108  fmt #,##0
        values: I=103100.8428, J=78009.62177, K=143994.9554, L=221825.2141, M=126858.9723, N=42615.01732, O=156702.6898, P=174185.2053, Q=129670.1734, R=123054.849, S=99079.43372, T=246953.7403, U=51316.01372, V=116067.9789, W=63527.19709, X=68775.46781, Y=163899.9183, Z=76626.77277, AA=113983.1067, AB=79878.99601, AC=76337.61572, AD=129678.739, AE=100186.014, AF=39945.96046, AG=80242.73839, AH=99287.65507
[109] E="Expected annual reduction in malaria mortality for people under age 5 in the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =AVERAGE(I88,I92,I96)   <- as written in I109  fmt 0%
        values: I=0.1512302346, J=0.1605855546, K=0.1490724858, L=0.1251873387, M=0.1496327024, N=0.126479333, O=0.1405966541, P=0.2208767998, Q=0.1311131925, R=0.1514434163, S=0.1399443017, T=0.1737487489, U=0.1488577795, V=0.164590976, W=0.1172417398, X=0.2004716522, Y=0.1649720552, Z=0.1217627778, AA=0.139315447, AB=0.1179959955, AC=0.1947671592, AD=0.079274474, AE=0.2161580081, AF=0.1390766502, AG=0.1362748661, AH=0.1445397021
[110] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:AH  =I108*I109*3   <- as written in I110  fmt #,##0
        values: I=46775.89394, J=37581.65512, K=64397.05782, L=83309.12467, M=56946.75256, N=16169.7569, O=66095.62165, P=115420.4122, Q=51004.4112, R=55907.54018, S=41596.80649, T=128723.7102, U=22916.36357, V=57311.22581, W=22344.11734, X=41362.59498, Y=81116.71912, Z=27990.86611, AA=47638.82238, AB=28276.20496, AC=44604.18166, AD=30840.64147, AE=64968.02769, AF=16666.65111, AG=32805.2053, AH=43053.02426
[112] C="Mortality reduction among people age 5 and older"
[113] E="Malaria deaths among people age 5 and older per malaria death among people under age 5" | G="supp"
    F,H:AH  ='Malaria mortality'!F54   <- as written in F113  fmt #,##0.00
        values: F=#, H=-, I=0.5342043305, J=0.7314659149, K=0.356785069, L=0.356785069, M=0.356785069, N=0.8142853539, O=0.4515550329, P=0.5514046393, Q=0.6220997579, R=0.4180433736, S=1.006598564, T=0.4204176416, U=0.7503012398, V=0.6166162594, W=0.8282312976, X=0.6305049098, Y=0.5213615133, Z=0.7721226846, AA=0.686060883, AB=0.820391383, AC=0.7345772293, AD=0.8028229956, AE=0.8947291698, AF=0.9431365111, AG=0.6957000167, AH=0.7373495509
[114] E="Relative efficacy of ITNs for reducing mortality of people age 5 and older"
    F:AH  =Inputs!F167   <- as written in F114
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=, W=, X=, Y=, Z=, AA=, AB=, AC=, AD=, AE=, AF=, AG=-, AH=
[115] E="Total deaths averted among people age 5 and older" | F="#" | G="calc" | H="-"
    I:AH  =I110*I113*$H114   <- as written in I115  fmt 0
        values: I=24987.88511, J=27489.69975, K=22975.90872, L=29723.4518, M=20317.75104, N=13166.79622, O=29845.81061, P=63643.35076, Q=31729.83186, R=23371.7767, S=41871.28568, T=54117.71867, U=17194.17599, V=35339.03368, W=18506.0973, X=26079.31922, Y=42291.13543, Z=21612.38268, AA=32683.13255, AB=23197.55489, AC=32765.21618, AD=24759.57617, AE=58128.78948, AF=15718.92718, AG=22822.58187, AH=31745.1281
[117] C="Malaria incidence reduction among people under age 15"
[118] E="Malaria incidence among people under age 5"
    F:AH  =Inputs!F170   <- as written in F118
        values: F=per 100k, G=input, H=-, I=22099.69987, J=81456, K=83147.28, L=83147.28, M=83147.28, N=40439.04861, O=86789.91307, P=86224.4, Q=80815.34, R=70024.86165, S=63337.56905, T=59212.37644, U=43799.87333, V=91693, W=66619, X=74316, Y=68970, Z=76803, AA=92254, AB=67632, AC=72808, AD=93639, AE=79021, AF=38700, AG=90712, AH=79056
[119] E="Malaria incidence among people age 5 to 14"
    F:AH  =Inputs!F171   <- as written in F119
        values: F=per 100k, G=input, H=-, I=22099.69987, J=33602, K=34122.31, L=34122.31, M=34122.31, N=18247.98826, O=36170.21849, P=36257.98, Q=34001.63, R=29369.73005, S=26979.99336, T=25211.34042, U=19439.57051, V=38179, W=29044, X=30774, Y=30319, Z=32471, AA=39200, AB=29309, AC=30408, AD=39112, AE=33286, AF=17508, AG=37787, AH=32540
[120] E="Expected reduction in malaria incidence among the population represented by GBD burden estimates as a result of ITN use" | F="%" | G="calc" | H="-"
    I:AH  =I106/$H83   <- as written in I120  fmt 0%
        values: I=0.2673692543, J=0.3079445116, K=0.3803644839, L=0.3977723881, M=0.3977723881, N=0.309791083, O=0.3156713032, P=0.2920521902, Q=0.3169384163, R=0.256131964, S=0.374120714, T=0.3927908414, U=0.3398895252, V=0.132407081, W=0.09457644379, X=0.1765426951, Y=0.3152548126, Z=0.1765426951, AA=0.1324070213, AB=0.1134917325, AC=0.2017630801, AD=0.09457644379, AE=0.2080681763, AF=0.08351287333, AG=0.2055701497, AH=0.1220572764
[121] E="Adjustment for malaria incidence in targeted subnational areas (DRC)"
    F:AH  =Inputs!F172   <- as written in F121
        values: F=%, G=input, H=-, I=0, J=-0.09, K=-0.25, L=-0.25, M=-0.25, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[122] E="Malaria incidence among people under age 5 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:AH  =(I118/100000)/(1-I$120)*(1+I$121)   <- as written in I122  fmt 0%
        values: I=0.3016485453, J=1.071084057, K=1.006405514, L=1.035496526, M=1.035496526, N=0.5858957718, O=1.26824892, P=1.217948538, Q=1.183134024, R=0.9413613472, S=1.011977397, T=0.9751561813, U=0.6635233798, V=1.056866625, W=0.7357771901, X=0.9024875917, Y=1.007235995, Z=0.9326895219, AA=1.063332718, AB=0.7629032067, AC=0.9121101541, AD=1.034201058, AE=0.9978257931, AF=0.4222645237, AG=1.141850347, AH=0.9004687649
[123] E="Malaria incidence among people age 5 to 14 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:AH  =(I119/100000)/(1-I$120)*(1+I$121)   <- as written in I123  fmt 0%
        values: I=0.3016485453, J=0.4418405823, K=0.4130126798, L=0.4249511645, M=0.4249511645, N=0.2643835484, O=0.5285503686, P=0.5121561151, Q=0.4977827887, R=0.3948244665, S=0.4310734349, T=0.4152002661, U=0.2944896536, V=0.4400566114, W=0.3207780469, X=0.3737170077, Y=0.4427778473, Z=0.3943252407, AA=0.4518247722, AB=0.3306116939, AC=0.3809395336, AD=0.4319746237, AE=0.4203139589, AF=0.1910337799, AG=0.4756492973, AH=0.3706392128
[124] E="Expected annual malaria cases among people under age 5 in the target population in the absence of a distribution" | F="#" | G="calc" | H="-"
    I:AH  =I55*I122   <- as written in I124  fmt #,##0
        values: I=6556355.203, J=17028948.62, K=16537411.17, L=17410289.08, M=19017995.95, N=8609951.885, O=25150162.43, P=25680722.34, Q=20846673.22, R=15133603.28, S=20016839.18, T=19273587.23, U=13452524.83, V=14754856.74, W=9096798.869, X=14814345.63, Y=19735001.2, Z=14394177.8, AA=16741026.68, AB=10694927.63, AC=12667084.67, AD=16303441.96, AE=14038377.51, AF=4840799.286, AG=15137957.58, AH=12264858.66
[125] E="Expected annual malaria cases among people age 5-14 in the target population in the absence of a distribution" | F="#" | G="calc" | H="-"
    I:AH  =I56*I123   <- as written in I125  fmt #,##0
        values: I=9701276.353, J=11593451.57, K=11893250.19, L=12520999.92, M=13677218.38, N=6901869.67, O=17676316.31, P=17842847.99, Q=15037988.91, R=11101840.05, S=15537066.58, T=14037986.26, U=10913330.78, V=11969685.84, W=8537712.826, X=11660611.06, Y=15872901.17, Z=11052185.9, AA=13174870.71, AB=10593318.61, AC=10131553.56, AD=13505452.45, AE=11856470.7, AF=4655619.659, AG=12243303.94, AH=10649625.59
[126] E="Reduction in malaria incidence among people under age 5" | F="%" | G="calc" | H="-"
    I:AH  =AVERAGE(I$88,I$92,I$96)/$H83   <- as written in I126  fmt 0%
        values: I=0.1512302346, J=0.1605855546, K=0.1490724858, L=0.1251873387, M=0.1496327024, N=0.126479333, O=0.1405966541, P=0.2208767998, Q=0.1311131925, R=0.1514434163, S=0.1399443017, T=0.1737487489, U=0.1488577795, V=0.164590976, W=0.1172417398, X=0.2004716522, Y=0.1649720552, Z=0.1217627778, AA=0.139315447, AB=0.1179959955, AC=0.1947671592, AD=0.079274474, AE=0.2161580081, AF=0.1390766502, AG=0.1362748661, AH=0.1445397021
[127] E="Reduction in malaria incidence among people age 5 to 14" | F="%" | G="calc" | H="-"
    I:AH  =AVERAGE(I$88,I$92,I$96)/$H83*$H114   <- as written in I127  fmt 0%
        values: I=0.1512302346, J=0.1605855546, K=0.1490724858, L=0.1251873387, M=0.1496327024, N=0.126479333, O=0.1405966541, P=0.2208767998, Q=0.1311131925, R=0.1514434163, S=0.1399443017, T=0.1737487489, U=0.1488577795, V=0.164590976, W=0.1172417398, X=0.2004716522, Y=0.1649720552, Z=0.1217627778, AA=0.139315447, AB=0.1179959955, AC=0.1947671592, AD=0.079274474, AE=0.2161580081, AF=0.1390766502, AG=0.1362748661, AH=0.1445397021
[128] E="Malaria cases averted among people under age 5 in the 3-year period following a distribution" | F="#" | G="calc" | H="-"
    I:AH  =I124*I$126*3   <- as written in I128  fmt #,##0
        values: I=2974557.407, J=8203809.475, K=7395818.973, L=6538643.27, M=8537142.386, N=3266942.915, O=10608086.06, P=17016827.3, Q=8199821.637, R=6875653.745, S=8403727.741, T=10046285.01, U=6007538.926, V=7285548.813, W=3199573.579, X=8909569.035, Y=9767171.124, Z=5258025.22, AA=6996850.843, AB=3785875.895, AC=7401396.287, AD=3877340.357, AE=9103523.158, AF=2019726.447, AG=6188769.428, AH=5318277.052
[129] E="Malaria cases averted among people age 5 to 14 in the 3-year period following a distribution" | F="#" | G="calc" | H="-"
    I:AH  =I125*I$127*3   <- as written in I129  fmt #,##0
        values: I=4401378.896, J=5585222.548, K=5318869.108, L=4702411.974, M=6139677.441, N=2618831.617, O=7455692.793, P=11823213.49, Q=5915036.205, R=5043901.752, S=6522971.798, T=7317247.65, U=4873602.561, V=5910306.824, W=3002928.917, X=7012865.894, Y=7855755.385, Z=4037234.568, AA=5506389.007, AB=3749907.523, AC=5919881.717, AD=3211912.918, AE=7688613.272, AF=1942463.96, AG=5005363.816, AH=4617881.13
[131] C="Long-term income increases for people under age 15"
[132] E="Increase in annual income per malaria case averted among people under age 15"
    F:AH  =Inputs!F175   <- as written in F132
        values: F=%, G=input, H=0.0058088, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[133] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AH="-"
    H  =(ln(1+H132)-ln(1))   <- as written in H133  fmt 0.000
        values: H=0.005791993972
[134] E="Average number of years between nets being distributed and the beginning of long term benefits"
    F:AH  =Inputs!F176   <- as written in F134
        values: F=#, G=input, H=10, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[135] E="Discount rate for future benefits"
    F:AH  =Inputs!F177   <- as written in F135
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[136] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AH="-"
    H  =H133/(1+H135)^H134   <- as written in H136  fmt 0.00
        values: H=0.003912863593
[137] E="Expected number of years the long-term benefits of receiving nets will last"
    F:AH  =Inputs!F178   <- as written in F137
        values: F=#, G=input, H=40, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[138] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AH="-"
    H  =pv(H135,H137,-H136,,1)   <- as written in H138  fmt #,##0.00
        values: H=0.08054428131
[139] E="Multiplier for resource sharing within households"
    F:AH  =Inputs!F179   <- as written in F139
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[140] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:AH="-"
    H  =H138*H139   <- as written in H140  fmt 0.00
        values: H=0.1610885626
[141] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:AH  =I128*$H140   <- as written in I141  fmt #,##0
        values: I=479167.1771, J=1321539.876, K=1191381.848, L=1053300.646, M=1375235.996, N=526267.1383, O=1708841.336, P=2741216.251, Q=1320897.481, R=1107589.179, S=1353744.423, T=1618341.612, U=967745.8105, V=1173618.586, W=515414.7088, X=1435229.669, Y=1573379.557, Z=847007.7249, AA=1127112.645, AB=609861.3063, AC=1192280.289, AD=624595.1849, AE=1466473.46, AF=325354.8302, AG=996939.9716, AH=856713.606
[142] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:AH  =I129*$H140   <- as written in I142  fmt #,##0
        values: I=709011.8, J=899715.4723, K=856808.9793, L=757504.7857, M=989031.8139, N=421863.8209, O=1201026.835, P=1904584.467, Q=952844.6802, R=812514.8833, S=1050776.151, T=1178724.906, U=785081.6314, V=952082.831, W=483737.503, X=1129692.487, Y=1265472.343, Z=650352.3135, AA=887016.2905, AB=604067.2129, AC=953625.2368, AD=517402.4352, AE=1238547.661, AF=312908.7273, AG=806306.8626, AH=743887.8337
[143] E="Total present value of units of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:AH  =SUM(I141:I142)   <- as written in I143  fmt #,##0
        values: I=1188178.977, J=2221255.349, K=2048190.827, L=1810805.432, M=2364267.81, N=948130.9593, O=2909868.172, P=4645800.717, Q=2273742.161, R=1920104.062, S=2404520.574, T=2797066.518, U=1752827.442, V=2125701.417, W=999152.2118, X=2564922.156, Y=2838851.901, Z=1497360.038, AA=2014128.936, AB=1213928.519, AC=2145905.526, AD=1141997.62, AE=2705021.121, AF=638263.5575, AG=1803246.834, AH=1600601.44
[145] A="Value of outcomes"
[147] C="Units of value from mortality reduction among people under age 5"
[148] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:AH  =Inputs!F184   <- as written in F148
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[149] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AH  =I110*$H148   <- as written in I149  fmt #,##0
        values: I=5437820.223, J=4368965.872, K=7486326.691, L=9684904.012, M=6620209.186, N=1879776.604, O=7683789.188, P=13417925.32, Q=5929396.433, R=6499398.024, S=4835737.738, T=14964468.57, U=2664087.305, V=6662580.156, W=2597562.182, X=4808510.036, Y=9430031.123, Z=3254011.521, AA=5538137.916, AB=3287182.91, AC=5185352.981, AD=3585305.373, AE=7552703.435, AF=1937541.858, AG=3813691.065, AH=5005026.869
[151] C="Units of value from mortality reduction among people age 5 and older"
[152] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:AH  =Inputs!F185   <- as written in F152
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[153] E="Units of value from 5-and-over deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AH  =I115*$H152   <- as written in I153  fmt #,##0
        values: I=1828898.294, J=2012009.61, K=1681638.925, L=2175501.05, M=1487084.644, N=963696.2488, O=2184456.662, P=4658145.943, Q=2322350.815, R=1710613.058, S=3064618.019, T=3960951.594, U=1258465.813, V=2586513.35, W=1354487.17, X=1908781.884, Y=3095347.41, Z=1581840.546, AA=2392124.228, AB=1697861.519, AC=2398132.044, AD=1812188.043, AE=4254527.482, AF=1150490.287, AG=1670416.719, AH=2323470.369
[155] C="Units of value from long-term income increases for people under age 15"
[156] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:AH  =Inputs!F187   <- as written in F156
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[157] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:AH  =I143*$H156   <- as written in I157  fmt #,##0
        values: I=1714179.918, J=3204594.076, K=2954914.749, L=2612440.016, M=3410917.445, N=1367863.833, O=4198052.381, P=6702473.656, Q=3280316.541, R=2770124.608, S=3468989.907, T=4035313.994, U=2528795.458, V=3066738.893, W=1441471.941, X=3700400.475, Y=4095597.559, Z=2160233.902, AA=2905773.827, AB=1751328.655, AC=3095887.261, AD=1647554.303, AE=3902520.557, AF=920819.6692, AG=2601535.265, AH=2309179.76
[159] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[161] C="Summary of outcomes"
[162] E="Total deaths averted among people under age 5" | G="feed"
    F,H:AH  =F110   <- as written in F162
        values: F=#, H=-, I=46775.89394, J=37581.65512, K=64397.05782, L=83309.12467, M=56946.75256, N=16169.7569, O=66095.62165, P=115420.4122, Q=51004.4112, R=55907.54018, S=41596.80649, T=128723.7102, U=22916.36357, V=57311.22581, W=22344.11734, X=41362.59498, Y=81116.71912, Z=27990.86611, AA=47638.82238, AB=28276.20496, AC=44604.18166, AD=30840.64147, AE=64968.02769, AF=16666.65111, AG=32805.2053, AH=43053.02426
[163] E="Total deaths averted among people age 5 and older" | G="feed"
    F,H:AH  =F115   <- as written in F163
        values: F=#, H=-, I=24987.88511, J=27489.69975, K=22975.90872, L=29723.4518, M=20317.75104, N=13166.79622, O=29845.81061, P=63643.35076, Q=31729.83186, R=23371.7767, S=41871.28568, T=54117.71867, U=17194.17599, V=35339.03368, W=18506.0973, X=26079.31922, Y=42291.13543, Z=21612.38268, AA=32683.13255, AB=23197.55489, AC=32765.21618, AD=24759.57617, AE=58128.78948, AF=15718.92718, AG=22822.58187, AH=31745.1281
[164] E="Total malaria cases averted among people under age 15" | F="#" | G="calc" | H="-"
    I:AH  =SUM(I128:I129)   <- as written in I164  fmt #,##0
        values: I=7375936.303, J=13789032.02, K=12714688.08, L=11241055.24, M=14676819.83, N=5885774.532, O=18063778.86, P=28840040.79, Q=14114857.84, R=11919555.5, S=14926699.54, T=17363532.66, U=10881141.49, V=13195855.64, W=6202502.496, X=15922434.93, Y=17622926.51, Z=9295259.787, AA=12503239.85, AB=7535783.418, AC=13321278, AD=7089253.275, AE=16792136.43, AF=3962190.407, AG=11194133.24, AH=9936158.183
[166] C="Value of individual outcomes"
[167] E="Value assigned to averting a malaria-attributable death of a person under age 5" | G="feed"
    F,H:AH  =F148   <- as written in F167
        values: F=UoV, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[168] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | G="feed"
    F,H:AH  =F152   <- as written in F168
        values: F=UoV, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[169] E="Value of increased income through averting a case of malaria in a person under age 15" | F="UoV" | G="calc" | I:AH="-"
    H  =H140*H156   <- as written in H169  fmt 0.00
        values: H=0.2324016704
[171] C="Total value of outcomes"
[172] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AH  =I162*$H167   <- as written in I172  fmt #,##0
        values: I=5437820.223, J=4368965.872, K=7486326.691, L=9684904.012, M=6620209.186, N=1879776.604, O=7683789.188, P=13417925.32, Q=5929396.433, R=6499398.024, S=4835737.738, T=14964468.57, U=2664087.305, V=6662580.156, W=2597562.182, X=4808510.036, Y=9430031.123, Z=3254011.521, AA=5538137.916, AB=3287182.91, AC=5185352.981, AD=3585305.373, AE=7552703.435, AF=1937541.858, AG=3813691.065, AH=5005026.869
[173] E="Units of value from 5-and-over deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AH  =I163*$H168   <- as written in I173  fmt #,##0
        values: I=1828898.294, J=2012009.61, K=1681638.925, L=2175501.05, M=1487084.644, N=963696.2488, O=2184456.662, P=4658145.943, Q=2322350.815, R=1710613.058, S=3064618.019, T=3960951.594, U=1258465.813, V=2586513.35, W=1354487.17, X=1908781.884, Y=3095347.41, Z=1581840.546, AA=2392124.228, AB=1697861.519, AC=2398132.044, AD=1812188.043, AE=4254527.482, AF=1150490.287, AG=1670416.719, AH=2323470.369
[174] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AH  =I164*$H169   <- as written in I174  fmt #,##0
        values: I=1714179.918, J=3204594.076, K=2954914.749, L=2612440.016, M=3410917.445, N=1367863.833, O=4198052.381, P=6702473.656, Q=3280316.541, R=2770124.608, S=3468989.907, T=4035313.994, U=2528795.458, V=3066738.893, W=1441471.941, X=3700400.475, Y=4095597.559, Z=2160233.902, AA=2905773.827, AB=1751328.655, AC=3095887.261, AD=1647554.303, AE=3902520.557, AF=920819.6692, AG=2601535.265, AH=2309179.76
[176] C="Initial cost-effectiveness (before final adjustments)"
[177] E="Total spending contributed by grantee" | G="feed"
    F,H:AH  =F19   <- as written in F177
        values: F=$, H=-, I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[178] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AH  =SUM(I172:I174)   <- as written in I178  fmt #,##0
        values: I=8980898.435, J=9585569.558, K=12122880.37, L=14472845.08, M=11518211.27, N=4211336.686, O=14066298.23, P=24778544.92, Q=11532063.79, R=10980135.69, S=11369345.66, T=22960734.16, U=6451348.576, V=12315832.4, W=5393521.293, X=10417692.4, Y=16620976.09, Z=6996085.969, AA=10836035.97, AB=6736373.083, AC=10679372.29, AD=7045047.719, AE=15709751.47, AF=4008851.814, AG=8085643.049, AH=9637676.997
[179] E="Units of value generated per dollar spent (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:AH  =I178/I177   <- as written in I179  fmt #,##0.000
        values: I=0.03253948708, J=0.03473032448, K=0.04392347959, L=0.05243784449, M=0.04173264954, N=0.01525846625, O=0.05096484866, P=0.08977733666, Q=0.04178283982, R=0.03978310033, S=0.04119328139, T=0.0831910658, U=0.02337445136, V=0.04462258115, W=0.01954174382, X=0.0377452623, Y=0.06022092787, Z=0.02534813757, AA=0.0392609999, AB=0.02440714885, AC=0.03869337785, AD=0.02552553522, AE=0.0569193894, AF=0.01452482541, AG=0.02929580815, AH=0.03491911956
[180] E="Units of value per dollar spent, benchmark"
    F:AH  =Inputs!F192   <- as written in F180
        values: F=UoV, G=input, H=0.00333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[181] E="Cost-effectiveness in terms of multiples of our benchmark (before final adjustments)" | F="xbenchmark" | G="calc" | H="-"
    I:AH  =I179/$H180   <- as written in I181  fmt 0.0
        values: I=9.771617743, J=10.42952687, K=13.19023411, L=15.74710045, M=12.53232719, N=4.582121998, O=15.30475936, P=26.96016116, Q=12.54739934, R=11.94687697, S=12.37035477, T=24.98230204, U=7.019354764, V=13.40017452, W=5.868391537, X=11.3349136, Y=18.08436272, Z=7.612053324, AA=11.79009006, AB=7.32947413, AC=11.61963299, AD=7.66532589, AE=17.09290973, AF=4.361809433, AG=8.797539985, AH=10.48622209
[183] C="Proportion of impact attributed to different outcomes"
[184] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:AH  =I172/I$178   <- as written in I184  fmt 0%
        values: I=0.605487331, J=0.4557857356, K=0.6175369603, L=0.6691776192, M=0.57476018, N=0.4463610356, O=0.5462552451, P=0.5415138526, Q=0.5141661147, R=0.5919232883, S=0.4253312267, T=0.6517417286, U=0.4129504512, V=0.5409768451, W=0.4816078478, X=0.4615715125, Y=0.5673572401, Z=0.4651188587, AA=0.5110852281, AB=0.4879751862, AC=0.4855484801, AD=0.508911439, AE=0.4807653035, AF=0.4833159089, AG=0.471662061, AH=0.5193188016
[185] E="Proportion of total units of value attributed to mortality reduction among people over age 5" | F="%" | G="calc" | H="-"
    I:AH  =I173/I$178   <- as written in I185  fmt 0%
        values: I=0.2036431329, J=0.2098998498, K=0.1387161198, L=0.15031606, M=0.1291072553, N=0.2288338171, O=0.1552971952, P=0.1879911011, Q=0.2013820646, R=0.1557916137, S=0.2695509583, T=0.1725097972, U=0.1950701932, V=0.2100153092, W=0.2511322559, X=0.1832250187, Y=0.1862313857, Z=0.2261036461, AA=0.2207563941, AB=0.2520438666, AC=0.2245573971, AD=0.2572286399, AE=0.2708208013, AF=0.2869874817, AG=0.2065904602, AH=0.241081992
[186] E="Proportion of total units of value attributed to long-term income increases for people under age 15" | F="%" | G="calc" | H="-"
    I:AH  =I174/I$178   <- as written in I186  fmt 0%
        values: I=0.1908695361, J=0.3343144147, K=0.2437469199, L=0.1805063208, M=0.2961325646, N=0.3248051474, O=0.2984475597, P=0.2704950463, Q=0.2844518206, R=0.252285098, S=0.305117815, T=0.1757484742, U=0.3919793556, V=0.2490078457, W=0.2672598962, X=0.3552034687, Y=0.2464113742, Z=0.3087774952, AA=0.2681583778, AB=0.2599809471, AC=0.2898941228, AD=0.233859921, AE=0.2484138952, AF=0.2296966094, AG=0.3217474788, AH=0.2395992063
[188] C="Cost per life saved (before final adjustments)"
[189] E="Total spending contributed by grantee" | G="feed"
    F,H:AH  =F19   <- as written in F189
        values: F=$, H=-, I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[190] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:AH  =SUM(I162:I163)   <- as written in I190  fmt #,##0
        values: I=71763.77904, J=65071.35487, K=87372.96654, L=113032.5765, M=77264.5036, N=29336.55312, O=95941.43226, P=179063.763, Q=82734.24306, R=79279.31689, S=83468.09218, T=182841.4289, U=40110.53956, V=92650.25949, W=40850.21464, X=67441.91419, Y=123407.8545, Z=49603.2488, AA=80321.95494, AB=51473.75985, AC=77369.39785, AD=55600.21764, AE=123096.8172, AF=32385.57828, AG=55627.78717, AH=74798.15236
[191] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:AH  =I189/I190   <- as written in I191  fmt "$"#,##0
        values: I=3845.95131, J=4241.497669, K=3158.871799, L=2441.773944, M=3572.144868, N=9408.058229, O=2876.755053, P=1541.350385, Q=3335.982657, R=3481.361985, S=3306.652792, T=1509.50472, U=6880.984475, V=2978.944706, W=6756.390448, X=4092.410533, Y=2236.486494, Z=5564.151678, AA=3436.171346, AB=5361.955311, AC=3567.301901, AD=4964.009346, AE=2242.137582, AF=8522.311925, AG=4961.549148, AH=3689.930718
[193] A="Adjustments"
[195] C="Supplemental grantee-level adjustments"
[196] D="Risk of wastage"
[197] E="Double treatment"
    F:AH  =Inputs!F198   <- as written in F197
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[198] E="Ineffective goods"
    F:AH  =Inputs!F199   <- as written in F198
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[199] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:AH  =Inputs!F200   <- as written in F199
        values: F=%, G=input, H=, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=-0.15, Z=0, AA=0, AB=0, AC=0, AD=0, AE=-0.15, AF=0, AG=0, AH=0
[200] D="Quality of monitoring and evaluation"
[201] E="Incomplete or unrepresentative monitoring results"
    F:AH  =Inputs!F202   <- as written in F201
        values: F=%, G=input, H=-, I=-0.02, J=-0.02, K=-0.02, L=-0.1, M=-0.1, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02
[202] E="Biased monitoring results"
    F:AH  =Inputs!F203   <- as written in F202
        values: F=%, G=input, H=-, I=-0.02, J=-0.02, K=-0.1, L=-0.15, M=-0.1, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02, V=-0.02, W=-0.02, X=-0.02, Y=-0.02, Z=-0.02, AA=-0.02, AB=-0.02, AC=-0.02, AD=-0.02, AE=-0.02, AF=-0.02, AG=-0.02, AH=-0.02
[203] D="Confidence in funds being used for intended purpose"
[204] E="Change of priorities"
    F:AH  =Inputs!F205   <- as written in F204
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[205] E="Non-funding bottlenecks"
    F:AH  =Inputs!F206   <- as written in F205
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[206] E="Within-org fungibility"
    F:AH  =Inputs!F207   <- as written in F206
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[208] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | H="-"
    I:AH  =SUM($H197:$H206,I197:I206)   <- as written in I208  fmt 0%
        values: I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.19, Z=-0.04, AA=-0.04, AB=-0.04, AC=-0.04, AD=-0.04, AE=-0.19, AF=-0.04, AG=-0.04, AH=-0.04
[210] C="Supplemental intervention-level adjustments"
[211] D="Adjustments not affecting cost per life saved"
[212] E="Malaria morbidity"
    F:AH  =Inputs!F210   <- as written in F212
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[213] E="Short-term anemia effects"
    F:AH  =Inputs!F211   <- as written in F213
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[214] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    F:AH  =Inputs!F212   <- as written in F214
        values: F=%, G=input, H=0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[215] E="Prevention of stillbirths"
    F:AH  =Inputs!F213   <- as written in F215
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[216] E="Investment of income increases"
    F:AH  =Inputs!F214   <- as written in F216
        values: F=%, G=input, H=0.025, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[217] E="Treatment costs averted from prevention"
    F:AH  =Inputs!F215   <- as written in F217
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[218] D="Adjustments affecting cost per life saved"
[219] E="Rebound effects / decreased immunity development"
    F:AH  =Inputs!F216   <- as written in F219
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[220] E="Subnational adjustments"
    F:AH  =Inputs!F217   <- as written in F220
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[221] E="Marginal funding going to lower priority areas"
    F:AH  =Inputs!F218   <- as written in F221
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=-0.15, P=-0.05, Q=0, R=-0.15, S=-0.15, T=-0.15, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[222] E="Mosquito insecticide resistance in trials underlying our estimates"
    F:AH  =Inputs!F219   <- as written in F222
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[223] E="Differences in mosquito species"
    F:AH  =Inputs!F220   <- as written in F223
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[225] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:AH  =SUM($H212:$H224,I212:I224)   <- as written in I225  fmt 0%
        values: I=0.505, J=0.505, K=0.505, L=0.505, M=0.505, N=0.505, O=0.355, P=0.455, Q=0.505, R=0.355, S=0.355, T=0.355, U=0.505, V=0.505, W=0.505, X=0.505, Y=0.505, Z=0.505, AA=0.505, AB=0.505, AC=0.505, AD=0.505, AE=0.505, AF=0.505, AG=0.505, AH=0.505
[227] C="Leverage and funging adjustment"
[228] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:AH  =LeverageFunging!F111   <- as written in F228
        values: F=%, H=-, I=-0.003589384731, J=-0.004594672335, K=-0.0041736987, L=-0.004816685417, M=-0.005076726331, N=-0.008913320452, O=-0.003487048133, P=-0.001054168581, Q=-0.002690680491, R=-0.005603872943, S=-0.001590350061, T=-0.001310986296, U=-0.005420136302, V=-0.002941503167, W=-0.006984423362, X=-0.003616024998, Y=-0.00254438862, Z=-0.005384530192, AA=-0.003476422211, AB=-0.005592124376, AC=-0.003489722501, AD=-0.005347108725, AE=-0.002834774563, AF=-0.009396864209, AG=-0.004658953641, AH=-0.003908684234
[229] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:AH  =LeverageFunging!F112   <- as written in F229
        values: F=%, H=-, I=-0.167932363, J=0, K=-0.1102052569, L=-0.03696299699, M=-0.1039277767, N=-0.04499185159, O=0, P=-0.3069257765, Q=-0.1488701328, R=-0.105266543, S=-0.4271916634, T=-0.3429542715, U=-0.1357539468, V=-0.1149747262, W=-0.09569054907, X=-0.1122370687, Y=-0.1168048037, Z=-0.1035496741, AA=-0.1129228369, AB=-0.1025299131, AC=-0.1126723192, AD=-0.1037334988, AE=-0.1160394327, AF=-0.08383996148, AG=-0.10711391, AH=-0.1107994443
[231] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H  =LeverageFunging!H113   <- as written in H231  (pattern 1 of 2 in this row)
        values: H=-
    I:AH  =SUM(I228:I229)   <- as written in I231  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.1715217477, J=-0.004594672335, K=-0.1143789556, L=-0.0417796824, M=-0.1090045031, N=-0.05390517204, O=-0.003487048133, P=-0.3079799451, Q=-0.1515608133, R=-0.1108704159, S=-0.4287820135, T=-0.3442652578, U=-0.1411740831, V=-0.1179162293, W=-0.1026749724, X=-0.1158530937, Y=-0.1193491923, Z=-0.1089342043, AA=-0.1163992591, AB=-0.1081220375, AC=-0.1161620417, AD=-0.1090806076, AE=-0.1188742073, AF=-0.09323682568, AG=-0.1117728637, AH=-0.1147081285
[233] A="Cost-effectiveness (after final adustments)"
[235] C="Cost-effectiveness after all adjustments"
[236] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F108   <- as written in F236  (pattern 1 of 2 in this row)
        values: F=UoV, H=-
    I:AH  =I178*(1+I208)*(1+I225)*(1+I231)   <- as written in I236  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=10750004.12, J=13785598.22, K=14219126.55, L=15653701.64, M=12356259.95, N=5756551.11, O=18233636.68, P=23951278.82, Q=14136291.37, R=12699402.73, S=8447882.66, T=19585041.35, U=8005037.723, V=15695723.33, W=6992458.726, X=13307721.22, Y=17843571.33, Z=9006844.062, AA=13833569.06, AB=8680391.198, AC=13637228.23, AD=9068387.807, AE=16874415.86, AF=5251962.422, AG=10376391.16, AH=12327260.59
[237] E="Total spending contributed by grantee" | G="feed"
    F,H:AH  =F19   <- as written in F237
        values: F=$, H=-, I=276000000, J=276000000, K=276000000, L=276000000, M=276000000, N=276000000, O=276000000, P=276000000, Q=276000000, R=276000000, S=276000000, T=276000000, U=276000000, V=276000000, W=276000000, X=276000000, Y=276000000, Z=276000000, AA=276000000, AB=276000000, AC=276000000, AD=276000000, AE=276000000, AF=276000000, AG=276000000, AH=276000000
[238] E="Units of value generated per philanthropic dollar spent, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:AH  =I236/I237   <- as written in I238  fmt #,##0.000
        values: I=0.03894929028, J=0.04994781963, K=0.05151857444, L=0.05671631028, M=0.04476905779, N=0.02085706924, O=0.06606390102, P=0.08677999572, Q=0.05121844699, R=0.04601232874, S=0.03060827051, T=0.07096029473, U=0.02900375987, V=0.05686856279, W=0.02533499538, X=0.04821638124, Y=0.06465062077, Z=0.03263349298, AA=0.05012162701, AB=0.03145069275, AC=0.0494102472, AD=0.03285647756, AE=0.06113918788, AF=0.01902884936, AG=0.03759562015, AH=0.04466398763
[239] E="Cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:AH  =I238/$H180   <- as written in I239  fmt #,##0.0
        values: I=11.69648357, J=14.99934524, K=15.47104338, L=17.03192501, M=13.4441615, N=6.263384155, O=19.83900932, P=26.06005878, Q=15.38091501, R=13.81751614, S=9.191672825, T=21.30939782, U=8.709837798, V=17.07764648, W=7.608106722, X=14.47939377, Y=19.41460083, Z=9.799847742, AA=15.05153964, AB=9.444652476, AC=14.83791207, AD=9.866810079, AE=18.36011648, AF=5.714369176, AG=11.28997602, AH=13.4126089
[241] A="Counterfactual impact"
[243] C="Adjustments affecting program outputs (nets distributed, people covered)"
[244] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AH  =F208   <- as written in F244
        values: F=%, H=-, I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.19, Z=-0.04, AA=-0.04, AB=-0.04, AC=-0.04, AD=-0.04, AE=-0.19, AF=-0.04, AG=-0.04, AH=-0.04
[245] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AH  =LeverageFunging!F116   <- as written in F245
        values: F=%, H=-, I=-0.1715217477, J=-0.004594672335, K=-0.1143789556, L=-0.0417796824, M=-0.1090045031, N=-0.05390517204, O=-0.003487048133, P=-0.3079799451, Q=-0.1515608133, R=-0.1108704159, S=-0.4287820135, T=-0.3442652578, U=-0.1411740831, V=-0.1179162293, W=-0.1026749724, X=-0.1158530937, Y=-0.1193491923, Z=-0.1089342043, AA=-0.1163992591, AB=-0.1081220375, AC=-0.1161620417, AD=-0.1090806076, AE=-0.1188742073, AF=-0.09323682568, AG=-0.1117728637, AH=-0.1147081285
[246] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AH  =((1+I244)*(1+I245))-1   <- as written in I246  fmt 0%
        values: I=-0.2046608778, J=-0.04441088544, K=-0.2206534809, L=-0.2813347618, M=-0.2872036025, N=-0.09174896516, O=-0.04334756621, P=-0.3356607473, Q=-0.1854983807, R=-0.1464355993, S=-0.4516307329, T=-0.3704946474, U=-0.1755271197, V=-0.1531995802, W=-0.1385679735, X=-0.15121897, Y=-0.2866728458, Z=-0.1445768361, AA=-0.1517432887, AB=-0.143797156, AC=-0.15151556, AD=-0.1447173833, AE=-0.2862881079, AF=-0.1295073527, AG=-0.1473019491, AH=-0.1501198034
[248] C="Adjustments affecting program outcomes (lives saved)"
[249] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:AH  =F208   <- as written in F249
        values: F=%, H=-, I=-0.04, J=-0.04, K=-0.12, L=-0.25, M=-0.2, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04, V=-0.04, W=-0.04, X=-0.04, Y=-0.19, Z=-0.04, AA=-0.04, AB=-0.04, AC=-0.04, AD=-0.04, AE=-0.19, AF=-0.04, AG=-0.04, AH=-0.04
[250] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AH  =SUM($H219:$H224,I219:I224)   <- as written in I250  fmt 0%
        values: I=-0.01, J=-0.01, K=-0.01, L=-0.01, M=-0.01, N=-0.01, O=-0.16, P=-0.06, Q=-0.01, R=-0.16, S=-0.16, T=-0.16, U=-0.01, V=-0.01, W=-0.01, X=-0.01, Y=-0.01, Z=-0.01, AA=-0.01, AB=-0.01, AC=-0.01, AD=-0.01, AE=-0.01, AF=-0.01, AG=-0.01, AH=-0.01
[251] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:AH  =LeverageFunging!F116   <- as written in F251
        values: F=%, H=-, I=-0.1715217477, J=-0.004594672335, K=-0.1143789556, L=-0.0417796824, M=-0.1090045031, N=-0.05390517204, O=-0.003487048133, P=-0.3079799451, Q=-0.1515608133, R=-0.1108704159, S=-0.4287820135, T=-0.3442652578, U=-0.1411740831, V=-0.1179162293, W=-0.1026749724, X=-0.1158530937, Y=-0.1193491923, Z=-0.1089342043, AA=-0.1163992591, AB=-0.1081220375, AC=-0.1161620417, AD=-0.1090806076, AE=-0.1188742073, AF=-0.09323682568, AG=-0.1117728637, AH=-0.1147081285
[252] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AH  =((1+I249)*(1+I250)*(1+I251))-1   <- as written in I252  fmt 0%
        values: I=-0.212614269, J=-0.05396677659, K=-0.2284469461, L=-0.2885214142, M=-0.2943315664, N=-0.1008314755, O=-0.1964119556, P=-0.3755211025, Q=-0.1936433969, R=-0.2830059034, S=-0.5393698157, T=-0.4712155038, U=-0.1837718485, V=-0.1616675844, W=-0.1471822938, X=-0.1597067803, Y=-0.2938061173, Z=-0.1531310677, AA=-0.1602258558, AB=-0.1523591844, AC=-0.1600004044, AD=-0.1532702094, AE=-0.2934252268, AF=-0.1382122791, AG=-0.1558289296, AH=-0.1586186053
[254] C="Counterfactual program outputs"
[255] E="Total nets distributed that wouldn't have been distributed otherwise" | F="#" | G="calc" | H="-"
    I:AH  =I34*(1+I$246)   <- as written in I255  fmt #,##0
        values: I=46887576.37, J=57459568.84, K=45908948.61, L=43316783.9, M=46930354.04, N=54725818.11, O=62894335.81, P=43935538.88, Q=48434846.25, R=47197135.65, S=43021207.85, T=40914614.65, U=61957596.56, V=50370061.01, W=50593046.78, X=58416153.09, Y=41799792.48, Z=58873288.56, AA=58380067.6, AB=58926948.94, AC=51924835.84, AD=58863615.6, AE=44066664.2, AF=51125189.07, AG=50080088.79, AH=58491801.68
[256] E="Cost per net counterfactually distributed" | F="$" | G="calc" | H="-"
    I:AH  =I19/I255   <- as written in I256  fmt "$"#,##0.00
        values: I=5.886420697, J=4.803377498, K=6.011899823, L=6.371664172, M=5.881055143, N=5.043323418, O=4.3883125, P=6.281930461, Q=5.698376713, R=5.847812504, S=6.415440518, T=6.745755823, U=4.454659562, V=5.479445418, W=5.455295097, X=4.724720568, Y=6.602903594, Z=4.688034366, AA=4.72764098, AB=4.683765323, AC=5.315375495, AD=4.688804743, AE=6.263237869, AF=5.398513042, AG=5.511172337, AH=4.718609995
[258] C="Counterfactual program outcomes"
[259] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:AH  =I190*(1+I$252)   <- as written in I259  fmt #,##0
        values: I=56505.77562, J=61559.6636, K=67412.87916, L=80420.25765, M=54523.12123, N=26378.50518, O=77097.38792, P=111821.5413, Q=66713.30319, R=56842.80219, S=38447.92268, T=96683.71286, U=32739.35156, V=77671.71585, W=34837.78635, X=56670.98322, Y=87149.87196, Z=42007.45034, AA=67452.30097, AB=43631.25978, AC=64990.2629, AD=47078.36063, AE=86977.10567, AF=27909.4937, AG=46959.36863, AH=62933.77375
[260] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:AH  =I19/I259   <- as written in I260  fmt "$"#,##0
        values: I=4884.456447, J=4483.4553, K=4094.173153, L=3431.971099, M=5062.072636, N=10463.06446, O=3579.88782, P=2468.218528, Q=4137.105897, R=4855.496024, S=7178.541277, T=2854.669022, U=8430.221945, V=3553.417058, W=7922.43219, X=4870.217249, Y=3166.958181, Z=6570.263078, AA=4091.780355, AB=6325.73988, AC=4246.790022, AD=5862.566077, AE=3173.248844, AF=9889.108093, AG=5877.42144, AH=4385.56253
```
