# ORS Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="New Incentives - current states of operation" | R="New Incentives - prospective states" | AG="New Incentives - prospective states"
[2] I:AU="Nigeria"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Bauchi" | J="Gombe" | K="Jigawa" | L="Kaduna - Cohort 17" | M="Kano" | N="Katsina" | O="Kebbi" | P="Sokoto" | Q="Zamfara" | R="Abia" | S="Adamawa" | T="Akwa Ibom" | U="Anambra" | V="Bayelsa" | W="Benue" | X="Borno" | Y="Cross River" | Z="Delta" | AA="Ebonyi" | AB="Edo" | AC="Ekiti" | AD="Enugu" | AE="FCT" | AF="Imo" | AG="Kaduna" | AH="Kogi" | AI="Kwara" | AJ="Lagos" | AK="Nasarawa" | AL="Niger" | AM="Niger - cohort 32" | AN="Ogun" | AO="Ondo" | AP="Osun" | AQ="Oyo" | AR="Plateau" | AS="Rivers" | AT="Taraba" | AU="Yobe"
[4] E="ORS cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    I:AU  =I253   <- as written in I4  fmt #,##0.0
        values: I=35.81393208, J=26.9854396, K=30.91107099, L=19.57880198, M=27.20004643, N=29.91864865, O=33.7783265, P=42.18018559, Q=45.19786652, R=5.706318436, S=14.35262588, T=4.759882899, U=3.634821661, V=14.17155845, W=18.23769929, X=13.30301341, Y=8.289601027, Z=7.978826509, AA=2.783920541, AB=3.300003972, AC=5.731592742, AD=3.942402039, AE=2.243882764, AF=3.180779435, AG=14.49220652, AH=4.509915992, AI=3.493813111, AJ=4.407452898, AK=9.820790717, AL=11.22099622, AM=11.22099622, AN=7.725615411, AO=4.795247555, AP=3.298212424, AQ=3.446197863, AR=11.3449638, AS=6.120713162, AT=27.42691028, AU=14.08344717
[5] E="Immunization cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    I:AU  =I258   <- as written in I5  fmt #,##0.0
        values: I=21.3991071, J=10.78087791, K=19.53690076, L=9.699641095, M=13.31317444, N=17.80885296, O=31.38785221, P=41.55851212, Q=32.69505217, R=1.790461997, S=4.14366617, T=1.663487332, U=1.884053651, V=2.686736215, W=3.155886736, X=5.148733234, Y=1.475409836, Z=2.219374069, AA=1.058718331, AB=1.61728763, AC=1.245901639, AD=1.068852459, AE=1.470044709, AF=1.191356185, AG=5.497764531, AH=2.176453055, AI=2.095081967, AJ=1.138599106, AK=3.445901639, AL=7.819192456, AM=9.554992548, AN=2.576751118, AO=2.373770492, AP=1.178241431, AQ=1.781520119, AR=2.332637854, AS=1.612220566, AT=6.650023042, AU=11.51465353
[6] E="Combined program cost-effectiveness estimate (pulled from below for visibility)" | G="feed"
    I:AU  =I261   <- as written in I6  fmt #,##0.0
        values: I=22.28192038, J=11.7733008, K=20.23349393, L=10.30467476, M=14.16365407, N=18.55049835, O=31.53425305, P=41.59658553, Q=33.46076737, R=2.030282466, S=4.76889785, T=1.853121209, U=1.991276684, V=3.390106089, W=4.079548625, X=5.648129298, Y=1.892734258, Z=2.572102675, AA=1.164375627, AB=1.720342946, AC=1.520620736, AD=1.244838483, AE=1.517437204, AF=1.313195283, AG=6.048614983, AH=2.319362323, AI=2.180745056, AJ=1.338794915, AK=3.836321694, AL=8.027530578, AM=9.657024323, AN=2.892085213, AO=2.522070046, AP=1.30807572, AQ=1.883470689, AR=2.884583581, AS=1.888336104, AT=7.922470822, AU=11.67197526
[7] A="Grantee costs (from Main CEA)"
[9] C="GiveWell costs"
[10] E="Grant size" | F="$" | G="input" | I:AU="-"
    H  entered values: H=1000000  fmt "$"#,##0
[12] C="Spending attributable to grantee"
[13] E="Total spending contributed by grantee" [note] | F="$" | G="input/calc" | H="-"
    I:AU  =IF('ORS Inputs'!I8="-",$H10,I21*$H16)   <- as written in I13  fmt "$"#,##0
        values: I=14943490.2, J=8012254.32, K=12781453.32, L=4642020.36, M=30395694.96, N=14752722.24, O=7757897.04, P=4514841.72, Q=3815359.2, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=8513539.2, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000, AT=5659449.48, AU=4895285.04
[15] C="Cost per child enrolled"
[16] E="Cost per infant enrolled in the program" [note] | F="$" | G="main" | I:AU="-"
    H  entered values: H=18.21  fmt "$"#,##0.00
[18] A="Enrolled Population"
[20] C="Total children enrolled"
[21] E="Total children enrolled in the program" [note] | F="#" | G="input"
    H  ='ORS Inputs'!H8   <- as written in H21  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=
    I:AU  =IF('ORS Inputs'!I8="-",$H10/$H16,'ORS Inputs'!I8)   <- as written in I21  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=820620, J=439992, K=701892, L=254916, M=1669176, N=810144, O=426024, P=247932, Q=209520, R=54914.88193, S=54914.88193, T=54914.88193, U=54914.88193, V=54914.88193, W=54914.88193, X=54914.88193, Y=54914.88193, Z=54914.88193, AA=54914.88193, AB=54914.88193, AC=54914.88193, AD=54914.88193, AE=54914.88193, AF=54914.88193, AG=54914.88193, AH=54914.88193, AI=54914.88193, AJ=54914.88193, AK=54914.88193, AL=467520, AM=54914.88193, AN=54914.88193, AO=54914.88193, AP=54914.88193, AQ=54914.88193, AR=54914.88193, AS=54914.88193, AT=310788, AU=268824
[23] A="Costs"
[25] C="Cost of ORS"
[26] E="ORS+Zinc Co-Pack (2x 20.5g ORS sachets + 10 x 20mg Zinc tabs), plus procurement/delivery costs" | F="$" | G="input"
    H  ='ORS Inputs'!H13   <- as written in H26  fmt "$"#,##0.00
        values: H=0.33
[27] E="Number of ORS+Zinc Co-packs distributed per child enrolled" | F="#" | G="input"
    H  ='ORS Inputs'!H14   <- as written in H27  fmt #,##0.0
        values: H=3
[28] E="Adjustment for additional costs" | F="%" | G="input"
    H  ='ORS Inputs'!H15   <- as written in H28  fmt 0%
        values: H=0.2
[29] E="Total cost of ORS distribution for a child who receives 3 co-packs" | F="$" | G="calc"
    H  =H26*H27*(1+H28)   <- as written in H29  fmt "$"#,##0.00
        values: H=1.188
[30] E="Total cost of ORS distribution for all children enrolled" | F="$" | G="calc"
    I:AU  =($H$29)*(I$21)   <- as written in I30  fmt "$"#,##0
        values: I=974896.56, J=522710.496, K=833847.696, L=302840.208, M=1982981.088, N=962451.072, O=506116.512, P=294543.216, Q=248909.76, R=65238.87974, S=65238.87974, T=65238.87974, U=65238.87974, V=65238.87974, W=65238.87974, X=65238.87974, Y=65238.87974, Z=65238.87974, AA=65238.87974, AB=65238.87974, AC=65238.87974, AD=65238.87974, AE=65238.87974, AF=65238.87974, AG=65238.87974, AH=65238.87974, AI=65238.87974, AJ=65238.87974, AK=65238.87974, AL=555413.76, AM=65238.87974, AN=65238.87974, AO=65238.87974, AP=65238.87974, AQ=65238.87974, AR=65238.87974, AS=65238.87974, AT=369216.144, AU=319362.912
[32] A="ORS usage and treatment effect"
[34] C="Baseline Rates"
[35] E="Share of children under 5 treated for diarrhea (MICS 2021 - Zonal)" | F="%" | G="input"
    H:AU  ='ORS Inputs'!H28   <- as written in H35
        values: H=-, I=0.488, J=0.488, K=0.406, L=0.406, M=0.406, N=0.406, O=0.406, P=0.406, Q=0.406, R=0.657, S=0.488, T=0.494, U=0.657, V=0.494, W=0.519, X=0.488, Y=0.494, Z=0.494, AA=0.657, AB=0.494, AC=0.483, AD=0.657, AE=0.519, AF=0.657, AG=0.406, AH=0.519, AI=0.519, AJ=0.483, AK=0.519, AL=0.519, AM=0.519, AN=0.483, AO=0.483, AP=0.483, AQ=0.483, AR=0.519, AS=0.494, AT=0.488, AU=0.488
[36] E="Share of children under 5 treated for diarrhea (MICS 2021 - State)" | F="%" | G="input"
    H:AU  ='ORS Inputs'!H29   <- as written in H36  fmt 0%
        values: H=0.457, I=0.456, J=0.437, K=0.417, L=0.501, M=0.424, N=0.342, O=0.384, P=0.353, Q=0.529, R=0.817, S=0.711, T=0.574, U=-, V=0.292, W=0.433, X=0.461, Y=0.292, Z=0.424, AA=0.989, AB=0.737, AC=-, AD=0.543, AE=0.949, AF=-, AG=0.501, AH=-, AI=0.618, AJ=-, AK=0.412, AL=0.641, AM=0.641, AN=0.253, AO=-, AP=0.583, AQ=-, AR=0.326, AS=-, AT=0.411, AU=0.531
[37] E="Percentage of children age 0-11 months with diarrhoea in the last two weeks who received any ORS (overall)" | F="%" | G="input"
    H  ='ORS Inputs'!H30   <- as written in H37  fmt 0%
        values: H=0.416
[38] E="Ratio of children treated for diarrhea under 1 / children treated for diarrhea under 5" | F="%" | G="calc"
    H  =H37/H36   <- as written in H38  fmt 0%
        values: H=0.9102844639
[39] E="Share of children under 1 treated for diarrhea absent intervention" [note] | F="%" | G="calc"
    I:AU  =IF(ISNUMBER(I36),I36,I35)*$H38   <- as written in I39  fmt 0%
        values: I=0.4150897155, J=0.3977943107, K=0.3795886214, L=0.4560525164, M=0.3859606127, N=0.3113172867, O=0.3495492341, P=0.3213304158, Q=0.4815404814, R=0.743702407, S=0.6472122538, T=0.5225032823, U=0.5980568928, V=0.2658030635, W=0.3941531729, X=0.4196411379, Y=0.2658030635, Z=0.3859606127, AA=0.9002713348, AB=0.6708796499, AC=0.4396673961, AD=0.4942844639, AE=0.8638599562, AF=0.5980568928, AG=0.4560525164, AH=0.4724376368, AI=0.5625557987, AJ=0.4396673961, AK=0.3750371991, AL=0.5834923414, AM=0.5834923414, AN=0.2303019694, AO=0.4396673961, AP=0.5306958425, AQ=0.4396673961, AR=0.2967527352, AS=0.4496805252, AT=0.3741269147, AU=0.4833610503
[40] E="Share of children under 1 not treated for diarrhea absent intervention" | F="%" | G="calc"
    I:AU  =1-I39   <- as written in I40  fmt 0%
        values: I=0.5849102845, J=0.6022056893, K=0.6204113786, L=0.5439474836, M=0.6140393873, N=0.6886827133, O=0.6504507659, P=0.6786695842, Q=0.5184595186, R=0.256297593, S=0.3527877462, T=0.4774967177, U=0.4019431072, V=0.7341969365, W=0.6058468271, X=0.5803588621, Y=0.7341969365, Z=0.6140393873, AA=0.09972866521, AB=0.3291203501, AC=0.5603326039, AD=0.5057155361, AE=0.1361400438, AF=0.4019431072, AG=0.5439474836, AH=0.5275623632, AI=0.4374442013, AJ=0.5603326039, AK=0.6249628009, AL=0.4165076586, AM=0.4165076586, AN=0.7696980306, AO=0.5603326039, AP=0.4693041575, AQ=0.5603326039, AR=0.7032472648, AS=0.5503194748, AT=0.6258730853, AU=0.5166389497
[42] C="Average diarrhea episodes per year"
[43] E="Average diarrhea episodes per year, <1 year" | F="#" | G="input"
    H:AV  ='ORS Inputs'!H63   <- as written in H43  fmt 0.0
        values: H=1.9133883, I=2.2130005, J=2.1491714, K=2.2177708, L=1.9652164, M=2.2195144, N=2.1752906, O=2.2143047, P=2.1731007, Q=2.345385, R=1.9408466, S=1.9274161, T=1.6154333, U=1.6179197, V=1.4093969, W=1.6263586, X=1.5107545, Y=1.5547527, Z=2.0954757, AA=1.6090066, AB=1.7450464, AC=2.1412733, AD=1.273949, AE=1.8843161, AF=1.7251083, AG=1.9652164, AH=1.5821933, AI=1.1252712, AJ=2.0502791, AK=1.7803178, AL=1.846682, AM=1.846682, AN=1.5760554, AO=1.7865069, AP=1.810323, AQ=1.4662886, AR=1.5126017, AS=2.2458646, AT=2.1298273, AU=2.102202, AV=
[45] C="Number of ORS packets received for under-1 children reached by New Incentives"
[46] E="% of beneficiaries that received BCG at point of enrollment (in 2023)" | F="%" | G="input"
    H  ='ORS Inputs'!H70   <- as written in H46  fmt 0%
        values: H=0.79
[47] E="Retention rate: PENTA1 (in 2023)" | F="%" | G="input"
    H  ='ORS Inputs'!H71   <- as written in H47  fmt 0%
        values: H=0.96
[48] E="Retention rate: PENTA2 (in 2023)" | F="%" | G="input"
    H  ='ORS Inputs'!H72   <- as written in H48  fmt 0%
        values: H=0.92
[49] E="Retention rate: Measles 1 (in 2023)" | F="%" | G="input"
    H  ='ORS Inputs'!H73   <- as written in H49  fmt 0%
        values: H=0.87
[50] E="Average number of ORSZ co-packs received per child enrolled" [note] | F="#" | G="calc"
    H  =1*H47+1*H48+1*H49   <- as written in H50
        values: H=2.75
[51] E="Share of under-1 diarrhea incidents that could be treated with # of co-packs delivered, on average" | F="%" | G="calc"
    H  =MIN(100%,$H$50/$H43)   <- as written in H51  (pattern 1 of 2 in this row)  fmt 0%
        values: H=1
    I:AU  =MIN(100%,$H$50/I43)   <- as written in I51  (pattern 2 of 2 in this row)  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1, AP=1, AQ=1, AR=1, AS=1, AT=1, AU=1
[53] C="Under-1 ORS uptake caused by New Incentives"
[54] E="Share of enrolled children given ORS by New Incentives" | F="%" | G="calc"
    H  ='ORS Inputs'!H76*85%   <- as written in H54  fmt 0%
        values: H=0.75565
[55] E="Share of children reached with preemptive ORS in Wagner et al. 2019" [note] | F="%" | G="input"
    H  entered values: H=0.605  fmt 0%
[56] E="Reduction in number of children not treated for diarrhea in intervention (Wagner et al. 2019)" [note] | F="%" | G="input/calc"
    H  =1-(((584-448)/584)/((597-335)/597))   <- as written in H56  fmt 0%
        values: H=0.4693610792
[57] E="Adjustment for higher share of children reached" [note] | F="%" | G="calc"
    H  =(H54/H55)-1   <- as written in H57  fmt 0%
        values: H=0.2490082645
[58] E="Internal validity (ORS usage)" | F="%" | G="input"
    H  entered values: H=-0.2  fmt 0%
[59] E="External validity (ORS usage)" | F="%" | G="input"
    H  entered values: H=-0.5  fmt 0%
[60] E="Given free ORS, reduction in number of children not treated for diarrhea in intervention, IV/EV adjusted" | F="%" | G="calc"
    H  =H51*H56*(1+H57)*(1+H58)*(1+H59)   <- as written in H60  fmt 0%
        values: H=0.2344943468
[62] E="Share of under-1 children not treated for diarrhea in intervention" | F="%" | G="calc"
    I:AU  =I40-$H60*I40   <- as written in I62  fmt 0%
        values: I=0.4477521294, J=0.4609918596, K=0.4749284176, L=0.4163948738, M=0.4700506223, N=0.5271905104, O=0.4979237384, P=0.5195254034, Q=0.3968836925, R=0.1961972564, S=0.2700610141, T=0.3655264368, U=0.3076897209, V=0.5620319055, W=0.4637791712, X=0.4442679899, Y=0.5620319055, Z=0.4700506223, AA=0.07634285701, AB=0.2519434886, AC=0.428937776, AD=0.3871281018, AE=0.1042159731, AF=0.3076897209, AG=0.4163948738, AH=0.4038519715, AI=0.3348660091, AJ=0.428937776, AK=0.4784125571, AL=0.3188389673, AM=0.3188389673, AN=0.5892081937, AO=0.428937776, AP=0.3592549857, AQ=0.428937776, AR=0.5383397568, AS=0.4212726691, AT=0.479109385, AU=0.3954900367
[63] E="Share of under-1 children treated for diarrhea in intervention" | F="%" | G="calc"
    I:AU  =1-I62   <- as written in I63  fmt 0%
        values: I=0.5522478706, J=0.5390081404, K=0.5250715824, L=0.5836051262, M=0.5299493777, N=0.4728094896, O=0.5020762616, P=0.4804745966, Q=0.6031163075, R=0.8038027436, S=0.7299389859, T=0.6344735632, U=0.6923102791, V=0.4379680945, W=0.5362208288, X=0.5557320101, Y=0.4379680945, Z=0.5299493777, AA=0.923657143, AB=0.7480565114, AC=0.571062224, AD=0.6128718982, AE=0.8957840269, AF=0.6923102791, AG=0.5836051262, AH=0.5961480285, AI=0.6651339909, AJ=0.571062224, AK=0.5215874429, AL=0.6811610327, AM=0.6811610327, AN=0.4107918063, AO=0.571062224, AP=0.6407450143, AQ=0.571062224, AR=0.4616602432, AS=0.5787273309, AT=0.520890615, AU=0.6045099633
[64] E="Percentage point increase in under-1 children treated (not used; for illustrative purposes)" | F="%" | G="calc"
    I:AU  =I63-I39   <- as written in I64  fmt 0%
        values: I=0.1371581551, J=0.1412138297, K=0.1454829609, L=0.1275526098, M=0.143988765, N=0.161492203, O=0.1525270274, P=0.1591441808, Q=0.1215758261, R=0.06010033664, S=0.08272673208, T=0.1119702809, U=0.09425338636, V=0.172165031, W=0.142067656, X=0.1360908723, Y=0.172165031, Z=0.143988765, AA=0.0233858082, AB=0.0771768615, AC=0.1313948279, AD=0.1185874343, AE=0.03192407063, AF=0.09425338636, AG=0.1275526098, AH=0.1237103917, AI=0.1025781922, AJ=0.1313948279, AK=0.1465502437, AL=0.09766869133, AM=0.09766869133, AN=0.1804898369, AO=0.1313948279, AP=0.1100491719, AQ=0.1313948279, AR=0.164907508, AS=0.1290468058, AT=0.1467637003, AU=0.121148913
[65] E="Number of under-1 children treated for diarrhea in intervention" | F="#" | G="calc"
    I:AU  =I63*I21   <- as written in I65  fmt #,##0
        values: I=453185.6476, J=237159.2697, K=368543.5431, L=148770.2844, M=884578.7825, N=383043.7712, O=213896.5373, P=119125.0277, Q=126364.9288, R=44140.73276, S=40084.51323, T=34842.04081, U=38018.13724, V=24050.9662, W=29446.50351, X=30517.95772, Y=24050.9662, Z=29102.10751, AA=50722.52295, AB=41079.435, AC=31359.81461, AD=33655.78793, AE=49191.87407, AF=38018.13724, AG=32048.6066, AH=32737.3986, AI=36525.75458, AJ=31359.81461, AK=28642.91284, AL=318456.406, AM=37405.87769, AN=22558.58354, AO=31359.81461, AP=35186.43681, AQ=31359.81461, AR=25352.01775, AS=31780.74305, AT=161886.5524, AU=162506.7864
[66] E="Number of under-1 children treated for diarrhea absent intervention" | F="#" | G="calc"
    I:AU  =I39*I21   <- as written in I66  fmt #,##0
        values: I=340630.9224, J=175026.3144, K=266430.2167, L=116255.0833, M=644236.1916, N=252211.8319, O=148916.3629, P=79668.09264, Q=100892.3617, R=40840.32987, S=35541.5845, T=28693.20606, U=32842.22366, V=14596.54385, W=21644.87495, X=23044.54354, Y=14596.54385, Z=21194.98148, AA=49438.29406, AB=36841.27676, AC=24144.28314, AD=27143.57298, AE=47438.7675, AF=32842.22366, AG=25044.07009, AH=25943.85704, AI=30892.68527, AJ=24144.28314, AK=20595.12351, AL=272794.3394, AM=32042.41303, AN=12647.00546, AO=24144.28314, AP=29143.09953, AQ=24144.28314, AR=16296.14142, AS=24694.15295, AT=116274.1556, AU=129939.051
[67] E="Number of additional under-1 children treated in intervention" | F="#" | G="calc"
    I:AU  =I65-I66   <- as written in I67  fmt #,##0
        values: I=112554.7252, J=62132.95537, K=102113.3264, L=32515.20109, M=240342.5908, N=130831.9393, O=64980.17434, P=39456.93504, Q=25472.56709, R=3300.402891, S=4542.928725, T=6148.834756, U=5175.913584, V=9454.422352, W=7801.628554, X=7473.414182, Y=9454.422352, Z=7907.12603, AA=1284.228896, AB=4238.158237, AC=7215.531462, AD=6512.214952, AE=1753.106569, AF=5175.913584, AG=7004.536509, AH=6793.541556, AI=5633.069315, AJ=7215.531462, AK=8047.789332, AL=45662.06657, AM=5363.464653, AN=9911.578083, AO=7215.531462, AP=6043.337279, AQ=7215.531462, AR=9055.876329, AS=7086.590102, AT=45612.39689, AU=32567.73539
[68] E="As a percentage of the enrolled population"
    I:Q  =I67/I21   <- as written in I68  fmt 0%
        values: I=0.1371581551, J=0.1412138297, K=0.1454829609, L=0.1275526098, M=0.143988765, N=0.161492203, O=0.1525270274, P=0.1591441808, Q=0.1215758261
[70] A="Disease burden"
[72] C="Mortality due to diarrheal diseases in people under 1"
[73] E="Probability that a person will die of diarrheal disease before reaching age 5" | F="%" | G="input"
    H:AU  ='ORS Inputs'!H41   <- as written in H73  fmt 0%
        values: H=-, I=0.028953826, J=0.019935049, K=0.023778119, L=0.01066086, M=0.019142781, N=0.020195653, O=0.022145719, P=0.03220683, Q=0.038689546, R=0.008317334, S=0.017929219, T=0.003771386, U=0.003005545, V=0.008466792, W=0.011690826, X=0.009844375, Y=0.004539302, Z=0.00495511, AA=0.007927072, AB=0.004365989, AC=0.004120486, AD=0.00271251, AE=0.004333639, AF=0.002607964, AG=0.01066086, AH=0.003592045, AI=0.002748778, AJ=0.002528933, AK=0.006564346, AL=0.011935639, AM=0.011935639, AN=0.00391545, AO=0.004007555, AP=0.002237864, AQ=0.002368033, AR=0.005945687, AS=0.004619085, AT=0.019506681, AU=0.014523595
[74] E="Diarrheal disease mortalities per year among people under age 5" | F="#" | G="input"
    H  ='ORS Inputs'!H41   <- as written in H74  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-
    I:AU  ='ORS Inputs'!I42   <- as written in I74  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=8284.409952, J=2640.339554, K=5560.070956, L=4192.868343, M=13242.14664, N=8617.388016, O=4482.685739, P=9779.802062, Q=6371.181551, R=1158.951025, S=2039.447727, T=226.7086025, U=568.4169959, V=184.6330508, W=3569.77128, X=1648.8014, Y=288.6730333, Z=595.7234079, AA=828.3284596, AB=443.4822393, AC=187.053837, AD=342.7345588, AE=805.0707054, AF=805.4659353, AG=4192.868343, AH=301.2737867, AI=252.0689133, AJ=338.9915872, AK=1286.590325, AL=5074.362776, AM=5074.362776, AN=1353.408118, AO=394.033726, AP=253.304712, AQ=375.5448951, AR=2313.872491, AS=446.675248, AT=5842.760068, AU=2495.721895
[75] E="Early neonatal diarrheal disease mortalities per year (babies under 7 days old)" | F="#" | G="input"
    H  ='ORS Inputs'!H42   <- as written in H75  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-
    I:AU  ='ORS Inputs'!I43   <- as written in I75  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=186.6601729, J=55.6352953, K=97.71658596, L=81.31101787, M=280.5732459, N=170.9802828, O=120.5220324, P=194.8961882, Q=88.41418118, R=26.36533527, S=38.59544484, T=7.802556959, U=17.98321769, V=4.36841713, W=104.8980371, X=45.61202369, Y=7.940290724, Z=18.73477951, AA=27.87589643, AB=12.3771459, AC=6.997506342, AD=11.9632909, AE=27.78061384, AF=32.80596957, AG=81.31101787, AH=10.95262137, AI=10.28972327, AJ=16.89501024, AK=39.98148502, AL=116.7900938, AM=116.7900938, AN=54.05414163, AO=14.90727946, AP=12.16089506, AQ=16.02194237, AR=73.49630531, AS=14.11847333, AT=103.6475582, AU=87.2097434
[76] E="Late neonatal diarrheal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input"
    H  ='ORS Inputs'!H43   <- as written in H76  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-
    I:AU  ='ORS Inputs'!I44   <- as written in I76  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=192.0398033, J=50.88867629, K=94.64718327, L=98.46007408, M=330.3397102, N=258.344721, O=103.1314378, P=241.8041695, Q=136.0808621, R=41.77445336, S=52.9198806, T=7.020868349, U=16.24688371, V=6.953033941, W=136.1277978, X=63.77770076, Y=7.864694379, Z=20.68238466, AA=24.91145495, AB=12.00700166, AC=5.301157227, AD=14.91823057, AE=24.13717641, AF=17.96206441, AG=98.46007408, AH=9.01224181, AI=11.69385697, AJ=16.35667984, AK=41.66667585, AL=166.9785541, AM=166.9785541, AN=65.92991123, AO=12.73943317, AP=12.63519598, AQ=6.490274099, AR=90.22663128, AS=11.50997047, AT=108.768648, AU=63.8773908
[77] E="Post neonatal diarrheal disease mortalities per year (children between 28-364 days old)" | F="#" | G="input"
    H  ='ORS Inputs'!H44   <- as written in H77  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-
    I:AU  ='ORS Inputs'!I45   <- as written in I77  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=3644.320264, J=1242.554837, K=2513.916636, L=2680.773149, M=6366.741881, N=4109.563376, O=2319.33864, P=4268.877147, Q=2924.136936, R=723.746939, S=1217.180333, T=127.2569602, U=340.6728017, V=109.5316903, W=2404.995029, X=998.6377026, Y=171.1173182, Z=362.7439319, AA=539.3413898, AB=185.2863493, AC=100.2496916, AD=195.3981509, AE=502.6624657, AF=463.6661752, AG=2680.773149, AH=150.418911, AI=146.7326603, AJ=207.9934017, AK=755.6070103, AL=2959.923915, AM=2959.923915, AN=794.3815585, AO=173.1987703, AP=145.3329797, AQ=195.178049, AR=1540.42804, AS=237.8964504, AT=3646.676429, AU=1209.776729
[78] E="Total diarrheal deaths in children under 1" | F="#" | G="calc" | H="-"
    I:AU  =SUM(I75:I77)   <- as written in I78  fmt #,##0
        values: I=4023.02024, J=1349.078809, K=2706.280405, L=2860.544241, M=6977.654837, N=4538.88838, O=2542.99211, P=4705.577505, Q=3148.631979, R=791.8867276, S=1308.695658, T=142.0803855, U=374.9029031, V=120.8531414, W=2646.020864, X=1108.027427, Y=186.9223033, Z=402.1610961, AA=592.1287412, AB=209.6704969, AC=112.5483552, AD=222.2796724, AE=554.580256, AF=514.4342092, AG=2860.544241, AH=170.3837742, AI=168.7162405, AJ=241.2450918, AK=837.2551712, AL=3243.692563, AM=3243.692563, AN=914.3656114, AO=200.8454829, AP=170.1290707, AQ=217.6902655, AR=1704.150977, AS=263.5248942, AT=3859.092635, AU=1360.863863
[79] E="Share of under 5 deaths due to diarrheal diseases that occur in children under 1" | F="%" | G="calc"
    I:AU  =I78/I74   <- as written in I79  fmt 0%
        values: I=0.4856133706, J=0.5109489825, K=0.4867348684, L=0.6822404156, M=0.5269277729, N=0.5267127779, O=0.5672920785, P=0.4811526322, Q=0.4941990672, R=0.6832788535, S=0.6416911996, T=0.6267092821, U=0.6595561107, V=0.6545585465, W=0.7412298034, X=0.6720199455, Y=0.6475225662, Z=0.6750802314, AA=0.7148477567, AB=0.4727821732, AC=0.6016896364, AD=0.6485475907, AE=0.6888590682, AF=0.6386790386, AG=0.6822404156, AH=0.5655446365, AI=0.6693258535, AJ=0.7116550997, AK=0.6507550655, AL=0.6392315067, AM=0.6392315067, AN=0.6756022808, AO=0.5097164777, AP=0.6716380023, AQ=0.5796650901, AR=0.7364930363, AS=0.589969772, AT=0.6604913757, AU=0.545278649
[80] E="Adjustment for under-1 diarrheal deaths that are missed due to late enrollments" | F="%" | G="input"
    H  entered values: H=-0.05  fmt 0%
[81] E="Probability that a child reached through New Incentives' program will die of a diarrheal disease before reaching age 1" [note] | F="%" | G="calc" | H="-"
    I:AU  =(I73*I79*(1+$H80))   <- as written in I81  fmt 0.0%
        values: I=0.01335734678, J=0.009676503353, K=0.01099495764, L=0.006909606079, M=0.009582519811, N=0.01010544307, O=0.01193493641, P=0.01472158098, Q=0.01816432067, R=0.005398905518, S=0.01092977095, T=0.002245384482, U=0.001883209292, V=0.005264910512, W=0.008232309224, X=0.006284835534, Y=0.002792335456, Z=0.003177841965, AA=0.005383317155, AB=0.001960953679, AC=0.002355291037, AD=0.001671232234, AE=0.002836003197, AF=0.001582369343, AG=0.006909606079, AH=0.001929888695, AI=0.001747836772, AJ=0.001709741663, AK=0.00405819234, AL=0.007248154676, AM=0.007248154676, AN=0.002513022603, AO=0.001940580978, AP=0.001427882781, AQ=0.001304032759, AR=0.004160009218, AS=0.002588864498, AT=0.01223979484, AU=0.007523435947
[82] C="Adjustments for vaccination coverage"
[83] E="Estimated proportion of children enrolled by NI who receive at least 1 dose of the rotavirus vaccine" | F="%" | G="input"
    H  ='ORS Inputs'!H57   <- as written in H83  fmt 0%
        values: H=0.9
[84] E="Early neonatal diarrheal disease mortalities caused by rotavirus per year (babies under 7 days old)" | F="#" | G="input"
    H:AU  ='ORS Inputs'!H47   <- as written in H84  fmt 0%
        values: H=-, I=96.03063654, J=28.65677424, K=50.36035612, L=30.22220588, M=144.822164, N=88.0938199, O=62.04717829, P=100.3682836, Q=45.55628334, R=13.63670803, S=19.9199481, T=4.026044539, U=9.323578194, V=2.258670114, W=54.1284809, X=23.56598928, Y=4.107578218, Z=9.718463401, AA=14.37802528, AB=4.227489024, AC=3.622453428, AD=6.25564421, AE=14.38416767, AF=16.91253031, AG=30.22220588, AH=5.643334207, AI=6.095884171, AJ=8.754156649, AK=20.66530714, AL=60.25987435, AM=60.25987435, AN=27.97002503, AO=7.69293674, AP=6.283501683, AQ=8.293630658, AR=37.95574115, AS=7.313247348, AT=53.52855002, AU=44.82340316
[85] E="Late neonatal diarrheal disease mortalities caused by rotavirus per year (babies between 7 and 27 days old)" | F="#" | G="input"
    H:AU  ='ORS Inputs'!H48   <- as written in H85  fmt 0%
        values: H=-, I=98.96516718, J=26.23729569, K=50.36035612, L=36.54373339, M=170.2882011, N=132.9720289, O=53.28450667, P=124.715188, Q=70.13753585, R=21.61580495, S=27.37456524, T=3.634324906, U=8.425251297, V=3.594939414, W=70.28343001, X=32.90400786, Y=4.058509018, Z=10.68371767, AA=12.83494185, AB=4.108390579, AC=2.740234995, AD=7.777543056, AE=12.46753535, AF=9.218298886, AG=36.54373339, AH=4.688631751, AI=6.915606089, AJ=8.469825947, AK=21.54317609, AL=86.34534535, AM=86.34534535, AN=34.02095421, AO=6.59126176, AP=6.517577825, AQ=3.348123559, AR=46.4290133, AS=5.946327088, AT=56.00350404, AU=33.0291859
[86] E="Post neonatal diarrheal disease mortalities caused by rotavirus per year (children between 28-364 days old)" | F="#" | G="input"
    H:AU  ='ORS Inputs'!H49   <- as written in H86  fmt 0%
        values: H=-, I=1698.731591, J=569.1554704, K=1168.613414, L=817.0856577, M=2755.42342, N=1912.411613, O=1142.180171, P=2118.546003, Q=1439.86721, R=216.1703913, S=457.2098462, T=40.4909403, U=89.70743959, V=40.11415175, W=878.120055, X=429.4072025, Y=56.21920056, Z=109.1749972, AA=170.6233263, AB=29.84144269, AC=25.76987416, AD=57.360163, AE=149.8086318, AF=129.3071454, AG=817.0856577, AH=52.96966266, AI=63.8495019, AJ=49.03068651, AK=286.9267459, AL=1315.541809, AM=1315.541809, AN=288.8556059, AO=51.90932469, AP=41.66792899, AQ=72.89465277, AR=538.345908, AS=67.17829987, AT=1540.824337, AU=570.5930366
[87] E="Share of under-1 diarrhea deaths caused by rotavirus" | F="%" | G="calc" | H="-"
    I:AU  =SUM(I84:I86)/I78   <- as written in I87  fmt 0%
        values: I=0.4707228106, J=0.462574563, K=0.4690327446, L=0.3089802228, M=0.440052404, N=0.4700440468, O=0.4945008877, P=0.4980535274, Q=0.4940434574, R=0.3174985708, S=0.3855016682, T=0.3389018799, U=0.2866242651, V=0.3803605, W=0.3788828651, X=0.4385064736, Y=0.3444494673, Z=0.3222021711, AA=0.3341102697, AB=0.1820824716, AC=0.2855000638, AD=0.3211870411, AE=0.3185478259, AF=0.3021532624, AG=0.3089802228, AH=0.3715238081, AI=0.4555636844, AJ=0.2746363402, AK=0.3931122082, AL=0.4507662179, AM=0.4507662179, AN=0.3837049215, AO=0.3295743684, AP=0.320162852, AQ=0.3883334278, AR=0.36541989, AS=0.3052382377, AT=0.4276539972, AU=0.4764955872
[88] E="Rotavirus vaccine effectiveness with universal coverage" | F="%" | G="input"
    H  entered values: H=0.3910940565  fmt 0%
[89] E="Probability that a child reached through New Incentives' program will die of a diarrheal disease before reaching age 1, adjusted for rotavirus coverage" | F="%" | G="calc"
    I:AU  =I81*(1-$H83*(I87*$H$88))   <- as written in I89  fmt 0.0%
        values: I=0.01114420534, J=0.00810098334, K=0.009179774501, L=0.006158142916, M=0.008098267106, N=0.008433514796, O=0.009857580501, P=0.01214078188, Q=0.01500562316, R=0.004795552864, S=0.009446703002, T=0.001977536474, U=0.001693217313, V=0.004560038723, W=0.007134440621, X=0.00531478658, Y=0.002453790121, Z=0.002817442213, AA=0.004750229978, AB=0.001835275697, AC=0.002118603977, AD=0.001482294569, AE=0.00251801933, AF=0.001414079125, AG=0.006158142916, AH=0.001677515842, AI=0.001467568656, AJ=0.001544464738, AK=0.003496662444, AL=0.006098142234, AM=0.006098142234, AN=0.002173618186, AO=0.001715463651, AP=0.00126697123, AQ=0.001125787904, AR=0.003624939712, AS=0.002310719033, AT=0.01039736737, AU=0.006261611794
[90] E="Share of under-1 diarrheal deaths remaining after adjusting for rotavirus coverage (illustrative)"
    I:AU  =I89/I81   <- as written in I90  fmt 0%
        values: I=0.8343127959, J=0.837180854, K=0.8349076732, L=0.8912437042, M=0.8451083082, N=0.8345517103, O=0.8259432777, P=0.8246928031, Q=0.8261042861, R=0.8882453764, S=0.8643093299, T=0.8807117401, U=0.8991126581, V=0.8661189422, W=0.866639047, X=0.845652452, Y=0.8787590745, Z=0.8865897813, AA=0.8823983134, AB=0.9359097648, AC=0.8995083597, AD=0.8869470915, AE=0.8878760547, AF=0.8936466894, AG=0.8912437042, AH=0.8692293221, AI=0.8396485756, AJ=0.9033322237, AK=0.8616305367, AL=0.8413372102, AM=0.8413372102, AN=0.8649417572, AO=0.883994881, AP=0.8873075903, AQ=0.863312594, AR=0.8713778076, AS=0.8925608255, AT=0.8494723571, AU=0.8322808671
[91] E="Share of under-1 diarrheal deaths indirectly averted by all other vaccines" | F="%" | G="input"
    H  entered values: H=0.05  fmt 0%
    I:AU  =$H91   <- as written in I91  fmt 0%
        values: I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05, V=0.05, W=0.05, X=0.05, Y=0.05, Z=0.05, AA=0.05, AB=0.05, AC=0.05, AD=0.05, AE=0.05, AF=0.05, AG=0.05, AH=0.05, AI=0.05, AJ=0.05, AK=0.05, AL=0.05, AM=0.05, AN=0.05, AO=0.05, AP=0.05, AQ=0.05, AR=0.05, AS=0.05, AT=0.05, AU=0.05
[92] E="Probability that a child reached through New Incentives' program will die of a diarrheal disease before reaching age 1, adjusted for all vaccines" | F="%" | G="calc"
    I:AU  =I89*(1-I91)   <- as written in I92  fmt 0.0%
        values: I=0.01058699507, J=0.007695934173, K=0.008720785776, L=0.005850235771, M=0.007693353751, N=0.008011839056, O=0.009364701476, P=0.01153374279, Q=0.014255342, R=0.004555775221, S=0.008974367852, T=0.001878659651, U=0.001608556447, V=0.004332036787, W=0.00677771859, X=0.005049047251, Y=0.002331100615, Z=0.002676570102, AA=0.004512718479, AB=0.001743511912, AC=0.002012673778, AD=0.001408179841, AE=0.002392118363, AF=0.001343375169, AG=0.005850235771, AH=0.00159364005, AI=0.001394190223, AJ=0.001467241501, AK=0.003321829322, AL=0.005793235123, AM=0.005793235123, AN=0.002064937277, AO=0.001629690468, AP=0.001203622668, AQ=0.001069498509, AR=0.003443692727, AS=0.002195183082, AT=0.009877499005, AU=0.005948531204
[93] E="Share of under-1 diarrheal deaths remaining after adjusting for all vaccines (illustrative)"
    I:AU  =I92/I81   <- as written in I93  fmt 0%
        values: I=0.7925971561, J=0.7953218113, K=0.7931622895, L=0.8466815189, M=0.8028528928, N=0.7928241248, O=0.7846461138, P=0.7834581629, Q=0.7847990718, R=0.8438331076, S=0.8210938634, T=0.8366761531, U=0.8541570252, V=0.8228129951, W=0.8233070947, X=0.8033698294, Y=0.8348211208, Z=0.8422602923, AA=0.8382783977, AB=0.8891142766, AC=0.8545329417, AD=0.8425997369, AE=0.843482252, AF=0.848964355, AG=0.8466815189, AH=0.825767856, AI=0.7976661468, AJ=0.8581656125, AK=0.8185490098, AL=0.7992703497, AM=0.7992703497, AN=0.8216946693, AO=0.839795137, AP=0.8429422108, AQ=0.8201469643, AR=0.8278089172, AS=0.8479327842, AT=0.8069987393, AU=0.7906668237
[95] C="Other adjustments"
[96] E="Indirect deaths averted for each direct diarrhea death averted" | F="#" | G="input"
    H  ='ORS Inputs'!H85   <- as written in H96  fmt #,##0.00
        values: H=0.5
[97] E="Adjusted for indirect deaths averted due to benefits of immunizations" | F="%" | G="input"
    H  ='ORS Inputs'!H86   <- as written in H97  fmt 0%
        values: H=-0.35
[98] E="Probability that a person will die of a diarrheal disease before reaching age 1, including mortalities indirectly attributable to diarrheal disease" | F="%" | G="calc"
    I:AU  =I92*(1+$H$96*(1+$H97))   <- as written in I98  fmt 0.0%
        values: I=0.01402776847, J=0.01019711278, K=0.01155504115, L=0.007751562396, M=0.01019369372, N=0.01061568675, O=0.01240822946, P=0.01528220919, Q=0.01888832815, R=0.006036402167, S=0.0118910374, T=0.002489224037, U=0.002131337292, V=0.005739948743, W=0.008980477132, X=0.006689987607, Y=0.003088708315, Z=0.003546455386, AA=0.005979351984, AB=0.002310153283, AC=0.002666792756, AD=0.001865838289, AE=0.003169556832, AF=0.001779972099, AG=0.007751562396, AH=0.002111573066, AI=0.001847302046, AJ=0.001944094989, AK=0.004401423852, AL=0.007676036538, AM=0.007676036538, AN=0.002736041892, AO=0.00215933987, AP=0.001594800035, AQ=0.001417085524, AR=0.004562892863, AS=0.002908617583, AT=0.01308768618, AU=0.007881803845
[99] E="Probability that an untreated person will die of a diarrheal disease before reaching age 1, including mortalities indirectly attributable to diarrheal disease" | F="%" | G="calc"
    I:AU  =I98/(I40+(I39*(1-$H107)))   <- as written in I99  fmt 0.0%
        values: I=0.01863069372, J=0.01336042218, K=0.01492766582, L=0.01063960215, M=0.01323381554, N=0.01303011571, O=0.01566797924, P=0.01889622256, Q=0.02647696882, R=0.01083057376, S=0.01934196231, T=0.003612775316, U=0.003309342201, V=0.006818709363, W=0.01173305038, X=0.00891725367, Y=0.003669197278, Z=0.004604134447, AA=0.01288213394, AB=0.003845817191, AC=0.003612023242, AD=0.002643572259, AE=0.006523996495, AF=0.002763775027, AG=0.01063960215, AH=0.002937615511, AI=0.002777201263, AJ=0.002633169101, AK=0.00566625812, AL=0.01176033939, AM=0.01176033939, AN=0.003170662819, AO=0.002924706384, AP=0.002331136511, AQ=0.001919363939, AR=0.005541709682, AS=0.003971621468, AT=0.01683694219, AU=0.01106523247
[101] A="Impact of program on outcomes"
[103] C="Mortality reduction among people under age 1"
[104] E="Estimated diarrhea mortality reduction for under-1s covered by the intervention" | F="%" | G="input"
    H:AU  ='ORS Inputs'!H20   <- as written in H104  fmt 0%
        values: H=0.93, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-
[105] E="Internal validity adjustment (mortality reduction)" | F="%" | G="input"
    H:AU  ='ORS Inputs'!H21   <- as written in H105  fmt 0%
        values: H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-
[106] E="External validity adjustment (mortality reduction)" | F="%" | G="input"
    H:AU  ='ORS Inputs'!H22   <- as written in H106  fmt 0%
        values: H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-, AL=-, AM=-, AN=-, AO=-, AP=-, AQ=-, AR=-, AS=-, AT=-, AU=-
[107] E="Effective reduction in mortality from ORS coverage, after IV/EV adjustments" | F="%" | G="calc" | I:AU="-"
    H  =H104*(1+H105)*(1+H106)   <- as written in H107  fmt 0%
        values: H=0.5952
[109] E="Number of under-1 diarrheal deaths in the absence of program" | F="#" | G="calc"
    I:AU  =I98*I21   <- as written in I109  fmt #,##0
        values: I=11511.46736, J=4486.648046, K=8110.390945, L=1975.99728, M=17015.06891, N=8600.234926, O=5286.203545, P=3788.94869, Q=3957.482514, R=331.4883123, S=652.9949151, T=136.6954441, U=117.0421358, V=315.2086075, W=493.1618414, X=367.3798796, Y=169.6160524, Z=194.7531788, AA=328.3554083, AB=126.8617948, AC=146.4466094, AD=102.4622893, AE=174.0558392, AF=97.74695764, AG=425.6761338, AH=115.9567856, AI=101.4443737, AJ=106.7597468, AK=241.7036712, AL=3588.700602, AM=421.5286402, AN=150.2494174, AO=118.579894, AP=87.57825565, AQ=77.81908425, AR=250.5707228, AS=159.7263912, AT=4067.495813, AU=2118.818037
[110] E="Number of under-1 diarrheal deaths in the absence of program, for children newly treated" | F="#" | G="calc"
    I:Q  =I67*I99   <- as written in I110  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=2096.972612, J=830.1225149, K=1524.313613, L=345.9488036, M=3180.649514, N=1704.755307, O=1018.108022, P=745.5870259, Q=674.4363647
    R:AU  =R67*R98   <- as written in R110  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=19.92255916, S=54.02013539, T=15.30582727, U=11.03161764, V=54.2678997, W=70.06234682, X=49.99704826, Y=29.20195293, Z=28.04226969, AA=7.678856599, AB=9.790795166, AC=19.24232704, AD=12.15074, AE=5.556570904, AF=9.212981764, AG=54.29610181, AH=14.34505937, AI=10.40598047, AJ=14.02767856, AK=35.42173192, AL=350.5036914, AM=41.17015064, AN=27.11849285, AO=15.58078477, AP=9.637914507, AQ=10.22502518, AR=41.32099347, AS=20.61218058, AT=596.9607365, AU=256.692502
[111] E="Number of under-1 diarrheal deaths averted due to program" | F="#" | G="calc"
    I:AU  =I110*$H107   <- as written in I111  fmt #,##0
        values: I=1248.118099, J=494.0889209, K=907.2714623, L=205.9087279, M=1893.122591, N=1014.670359, O=605.9778948, P=443.7733978, Q=401.4245242, R=11.85790721, S=32.15278458, T=9.110028393, U=6.566018821, V=32.3002539, W=41.70110882, X=29.75824313, Y=17.38100238, Z=16.69075892, AA=4.570455448, AB=5.827481283, AC=11.45303305, AD=7.232120451, AE=3.307271002, AF=5.483566746, AG=32.3170398, AH=8.538179338, AI=6.193639575, AJ=8.349274279, AK=21.08301484, AL=208.6197971, AM=24.50447366, AN=16.14092694, AO=9.273683096, AP=5.736486714, AQ=6.08593499, AR=24.59425531, AS=12.26836988, AT=355.3110304, AU=152.7833772
[113] C="Long-term income increases"
[114] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by seasonal malaria chemoprevention (SMC)" | F="UoV" | G="input" | I:AU="-"
    H  ='ORS Inputs'!H89   <- as written in H114  fmt #,##0.00
        values: H=0.30647
[115] E="Adjustment for income increases generated by ORS/Zinc usage compared to SMC" | F="UoV" | G="input" | I:AU="-"
    H  ='ORS Inputs'!H90   <- as written in H115  fmt 0%
        values: H=0.22
[116] E="Ratio of value generated from income increases to value generated from mortalities averted among people under age 15 by New Incentives' program" | F="#" | G="calc" | I:AU="-"
    H  =H114*(H115)   <- as written in H116  fmt #,##0.00
        values: H=0.0674234
[117] E="Value assigned to averting a death from a diarrheal disease of a person under age 1" [note] | F="UoV" | G="input" | K:L="-"
    H  ='ORS Inputs'!H95   <- as written in H117  fmt #,##0
        values: H=99.91854497
[118] E="Units of value generated from deaths averted among people under age 15" | F="UoV" | G="calc" | H="-"
    I:AU  =I111*$H$117   <- as written in I118  fmt #,##0
        values: I=124710.1444, J=49368.64606, K=90653.2444, L=20574.10049, M=189158.0547, N=101384.3859, O=60548.42954, P=44341.19221, Q=40109.75438, R=1184.824835, S=3212.659453, T=910.2607817, U=656.0670469, V=3227.394372, W=4166.714118, X=2973.400354, Y=1736.684468, Z=1667.716346, AA=456.6732582, AB=582.2734507, AC=1144.370398, AD=722.6229525, AE=330.4577063, AF=547.9100105, AG=3229.071594, AH=853.1224562, AI=618.8594545, AJ=834.2473376, AK=2106.584166, AL=20844.98658, AM=2448.451354, AN=1612.777935, AO=926.6129215, AP=573.1814058, AQ=608.097769, AR=2457.422206, AS=1225.837667, AT=35502.16117, AU=15265.89275
[119] E="Units of value generated from long-term income increases" | F="UoV" | G="calc" | H="-"
    I:AU  =I118*$H116   <- as written in I119  fmt #,##0
        values: I=8408.381949, J=3328.601971, K=6112.149959, L=1387.175807, M=12753.67919, N=6835.680004, O=4082.380984, P=2989.633939, Q=2704.336013, R=79.8849188, S=216.6084233, T=61.37287679, U=44.23427093, V=217.6019017, W=280.9340326, X=200.4767614, Y=117.0931716, Z=112.4431063, AA=30.79046376, AB=39.25885577, AC=77.1573431, AD=48.72169637, AE=22.28058212, AF=36.9419558, AG=217.7149857, AH=57.52041661, AI=41.72560854, AJ=56.24779194, AK=142.0330669, AL=1405.439868, AM=165.082915, AN=108.7389718, AO=62.47539365, AP=38.64583919, AQ=41.00001912, AR=165.6877603, AS=82.65014339, AT=2393.676413, AU=1029.278393
[121] C="Medical cost savings"
[122] E="Diarrheal diseases - DALYs per 100,000 under 1 children (2019)" | F="#" | G="input"
    H:AU  ='ORS Inputs'!H53   <- as written in H122  fmt 0%
        values: H=-, I=126426.3389, J=111919.5685, K=126276.4121, L=84693.02236, M=110886.2214, N=113209.4236, O=125574.3451, P=149816.889, Q=189420.7551, R=33950.34492, S=110786.231, T=32988.50036, U=25185.12524, V=35512.31792, W=73576.96863, X=57043.51561, Y=39161.86518, Z=44112.59378, AA=70232.67052, AB=25469.63765, AC=32969.11097, AD=23845.75648, AE=36843.08286, AF=21860.049, AG=84693.02236, AH=27374.99214, AI=23048.91621, AJ=23933.90997, AK=52373.62039, AL=83369.50333, AM=83369.50333, AN=32833.76834, AO=25724.55544, AP=20327.95754, AQ=17754.30397, AR=55068.58369, AS=38941.78847, AT=142577.1373, AU=86998.04115
[123] E="Diarrheal diseases - DALYs per 100,000 under 1 children (2021)" | F="#" | G="input"
    H:AU  ='ORS Inputs'!H54   <- as written in H123  fmt 0%
        values: H=-, I=116605.3012, J=86159.25453, K=96580.24695, L=61134.92525, M=84076.50457, N=87925.74579, O=104050.6539, P=126253.8199, Q=159480.2201, R=50506.46566, S=102523.6416, T=21675.81154, U=17678.48483, V=50162.9071, W=76499.53745, X=59073.3537, Y=26573.3151, Z=30095.38765, AA=49290.18236, AB=17748.76247, AC=22189.43247, AD=16159.58336, AE=25483.59042, AF=14815.32572, AG=61134.92525, AH=18610.80666, AI=16193.69871, AJ=16422.62795, AK=36653.37749, AL=64706.84598, AM=64706.84598, AN=23192.98807, AO=18427.04665, AP=13584.27516, AQ=12212.93922, AR=39335.84148, AS=25097.58717, AT=109032.0191, AU=67223.67128
[124] E="Diarrheal diseases - DALYs per 100,000 under 1 children (averaged across years)" [note] | F="#" | G="calc" | H="-"
    I:AU  =AVERAGE(I122:I123)   <- as written in I124  fmt #,##0
        values: I=121515.8201, J=99039.41152, K=111428.3295, L=72913.97381, M=97481.36299, N=100567.5847, O=114812.4995, P=138035.3545, Q=174450.4876, R=42228.40529, S=106654.9363, T=27332.15595, U=21431.80504, V=42837.61251, W=75038.25304, X=58058.43466, Y=32867.59014, Z=37103.99072, AA=59761.42644, AB=21609.20006, AC=27579.27172, AD=20002.66992, AE=31163.33664, AF=18337.68736, AG=72913.97381, AH=22992.8994, AI=19621.30746, AJ=20178.26896, AK=44513.49894, AL=74038.17466, AM=74038.17466, AN=28013.37821, AO=22075.80105, AP=16956.11635, AQ=14983.6216, AR=47202.21259, AS=32019.68782, AT=125804.5782, AU=77110.85622
[125] E="Estimated morbidity reduction" [note] | F="%" | G="calc"
    I:AU  =I111/I109   <- as written in I125  fmt 0%
        values: I=0.1084238924, J=0.1101242878, K=0.111865318, L=0.1042049653, M=0.1112615295, N=0.1179817026, O=0.1146338558, P=0.1171230951, Q=0.1014343141, R=0.03577172037, S=0.04923895093, T=0.06664471119, U=0.05609961556, V=0.1024726265, W=0.08455866883, X=0.08100128717, Y=0.1024726265, Z=0.08570211293, AA=0.01391923304, AB=0.04593566797, AC=0.07820620158, AD=0.07058324089, AE=0.01900120684, AF=0.05609961556, AG=0.07591931337, AH=0.07363242516, AI=0.06105454001, AJ=0.07820620158, AK=0.08722670507, AL=0.05813240508, AM=0.05813240508, AN=0.1074275509, AO=0.07820620158, AP=0.06550126709, AQ=0.07820620158, AR=0.09815294874, AS=0.07680865879, AT=0.08735375442, AU=0.07210783302
[126] E="DALYs averted" | F="#" | G="calc"
    I:AU  =I21/100000*I125*I124   <- as written in I126  fmt #,##0
        values: I=108118.4756, J=47988.36398, K=87490.59577, L=19368.51285, M=181037.5861, N=96124.6782, O=56070.72065, P=40083.48366, Q=37075.12038, R=829.5347094, S=2883.897406, T=1000.298539, U=660.2504246, V=2410.589053, W=3484.423277, X=2582.541427, Y=1849.548757, Z=1746.23306, AA=456.8002315, AB=545.1032614, AC=1184.44266, AD=775.3175559, AE=325.1735339, AF=564.9298249, AG=3039.856577, AH=929.721551, AI=657.863757, AJ=866.5929543, AK=2132.216279, AL=20122.14103, AM=2363.545942, AN=1652.613187, AO=948.0859674, AP=609.9105468, AQ=643.4992481, AR=2544.226443, AS=1350.570717, AT=34154.05419, AU=14947.41212
[127] E="Units of value (costs averted) per DALY averted, based on malaria interventions" [note] | F="UoV" | G="input"
    H  ='ORS Inputs'!H99   <- as written in H127  fmt #,##0.0
        values: H=0.43
[128] E="Subjective adjustment for units of value (costs averted) compared with malaria interventions" | F="%" | G="input"
    H  ='ORS Inputs'!H100   <- as written in H128  fmt 0%
        values: H=0.33
[129] E="Value from cost savings" | F="UoV" | G="calc"
    I:AU  =I126*$H$127*$H$128   <- as written in I129  fmt #,##0
        values: I=15342.01168, J=6809.548849, K=12414.91554, L=2748.391974, M=25689.23346, N=13640.09184, O=7956.43526, P=5687.846332, Q=5260.959582, R=117.7109753, S=409.2250418, T=141.9423627, U=93.68953526, V=342.0625866, W=494.4396631, X=366.4626285, Y=262.4509687, Z=247.7904712, AA=64.81995284, AB=77.35015279, AC=168.0724134, AD=110.0175612, AE=46.14212446, AF=80.16354216, AG=431.3556483, AH=131.9274881, AI=93.35086711, AJ=122.9695402, AK=302.56149, AL=2855.331812, AM=335.3871692, AN=234.5058112, AO=134.5333988, AP=86.5463066, AQ=91.31254331, AR=361.0257322, AS=191.6459848, AT=4846.460289, AU=2121.03778
[131] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[133] C="Summary of outcomes"
[134] E="Under-1 deaths averted" | F="#" | G="feed"
    I:AU  =I111   <- as written in I134  fmt #,##0
        values: I=1248.118099, J=494.0889209, K=907.2714623, L=205.9087279, M=1893.122591, N=1014.670359, O=605.9778948, P=443.7733978, Q=401.4245242, R=11.85790721, S=32.15278458, T=9.110028393, U=6.566018821, V=32.3002539, W=41.70110882, X=29.75824313, Y=17.38100238, Z=16.69075892, AA=4.570455448, AB=5.827481283, AC=11.45303305, AD=7.232120451, AE=3.307271002, AF=5.483566746, AG=32.3170398, AH=8.538179338, AI=6.193639575, AJ=8.349274279, AK=21.08301484, AL=208.6197971, AM=24.50447366, AN=16.14092694, AO=9.273683096, AP=5.736486714, AQ=6.08593499, AR=24.59425531, AS=12.26836988, AT=355.3110304, AU=152.7833772
[135] E="DALYs averted" | F="#" | G="feed"
    I:AU  =I126   <- as written in I135  fmt #,##0
        values: I=108118.4756, J=47988.36398, K=87490.59577, L=19368.51285, M=181037.5861, N=96124.6782, O=56070.72065, P=40083.48366, Q=37075.12038, R=829.5347094, S=2883.897406, T=1000.298539, U=660.2504246, V=2410.589053, W=3484.423277, X=2582.541427, Y=1849.548757, Z=1746.23306, AA=456.8002315, AB=545.1032614, AC=1184.44266, AD=775.3175559, AE=325.1735339, AF=564.9298249, AG=3039.856577, AH=929.721551, AI=657.863757, AJ=866.5929543, AK=2132.216279, AL=20122.14103, AM=2363.545942, AN=1652.613187, AO=948.0859674, AP=609.9105468, AQ=643.4992481, AR=2544.226443, AS=1350.570717, AT=34154.05419, AU=14947.41212
[136] E="Children counterfactually treated" | F="#" | G="feed"
    I:AU  =I67   <- as written in I136  fmt #,##0
        values: I=112554.7252, J=62132.95537, K=102113.3264, L=32515.20109, M=240342.5908, N=130831.9393, O=64980.17434, P=39456.93504, Q=25472.56709, R=3300.402891, S=4542.928725, T=6148.834756, U=5175.913584, V=9454.422352, W=7801.628554, X=7473.414182, Y=9454.422352, Z=7907.12603, AA=1284.228896, AB=4238.158237, AC=7215.531462, AD=6512.214952, AE=1753.106569, AF=5175.913584, AG=7004.536509, AH=6793.541556, AI=5633.069315, AJ=7215.531462, AK=8047.789332, AL=45662.06657, AM=5363.464653, AN=9911.578083, AO=7215.531462, AP=6043.337279, AQ=7215.531462, AR=9055.876329, AS=7086.590102, AT=45612.39689, AU=32567.73539
[137] E="Rotavirus deaths averted through vaccination (<5)" [note]
    I:AU  entered values: I=1132, J=278, K=626, L=113, M=1330, N=805, O=719, P=668, Q=440, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0  fmt #,##0
[138] E="As a % of rotavirus deaths"
    I:Q  =I134/I137   <- as written in I138  fmt 0%
        values: I=1.102577826, J=1.777298276, K=1.449315435, L=1.822201132, M=1.423400444, N=1.260460073, O=0.8428065297, P=0.6643314338, Q=0.9123284642
[139] C="Value of individual outcomes"
[140] E="Value assigned to averting a death from diarrheal disease of a person under age 1" | F="UoV" | G="input"
    H  ='ORS Inputs'!H95   <- as written in H140  fmt #,##0
        values: H=99.91854497
[141] E="Value from averting under-1 deaths due to diarrhea" | F="UoV" | G="calc"
    I:AU  =I134*$H$140   <- as written in I141  fmt #,##0
        values: I=124710.1444, J=49368.64606, K=90653.2444, L=20574.10049, M=189158.0547, N=101384.3859, O=60548.42954, P=44341.19221, Q=40109.75438, R=1184.824835, S=3212.659453, T=910.2607817, U=656.0670469, V=3227.394372, W=4166.714118, X=2973.400354, Y=1736.684468, Z=1667.716346, AA=456.6732582, AB=582.2734507, AC=1144.370398, AD=722.6229525, AE=330.4577063, AF=547.9100105, AG=3229.071594, AH=853.1224562, AI=618.8594545, AJ=834.2473376, AK=2106.584166, AL=20844.98658, AM=2448.451354, AN=1612.777935, AO=926.6129215, AP=573.1814058, AQ=608.097769, AR=2457.422206, AS=1225.837667, AT=35502.16117, AU=15265.89275
[142] E="Sense check -- as % of value of deaths averted under-5 due to immunization" [note]
    I:AU  entered values: I=0.22, J=0.33, K=0.21, L=0.26, M=0.26, N=0.22, O=0.14, P=0.13, Q=0.18, R=0.58, S=0.45, T=0.51, U=0.28, V=0.79, W=0.85, X=0.32, Y=1.48, Z=0.54, AA=2.04, AB=0.35, AC=1.58, AD=2.56, AE=0.26, AF=0.87, AG=0.31, AH=0.29, AI=0.21, AJ=1.5, AK=0.37, AL=0.17, AM=0.14, AN=0.4, AO=0.27, AP=0.82, AQ=0.26, AR=0.78, AS=0.75, AT=0.44, AU=0.15  fmt 0%
[143] E="Value from long-term income increases" | F="UoV" | G="feed"
    I:AU  =I119   <- as written in I143  fmt #,##0
        values: I=8408.381949, J=3328.601971, K=6112.149959, L=1387.175807, M=12753.67919, N=6835.680004, O=4082.380984, P=2989.633939, Q=2704.336013, R=79.8849188, S=216.6084233, T=61.37287679, U=44.23427093, V=217.6019017, W=280.9340326, X=200.4767614, Y=117.0931716, Z=112.4431063, AA=30.79046376, AB=39.25885577, AC=77.1573431, AD=48.72169637, AE=22.28058212, AF=36.9419558, AG=217.7149857, AH=57.52041661, AI=41.72560854, AJ=56.24779194, AK=142.0330669, AL=1405.439868, AM=165.082915, AN=108.7389718, AO=62.47539365, AP=38.64583919, AQ=41.00001912, AR=165.6877603, AS=82.65014339, AT=2393.676413, AU=1029.278393
[144] E="Value from cost savings" | F="UoV" | G="feed"
    I:AU  =I129   <- as written in I144  fmt #,##0
        values: I=15342.01168, J=6809.548849, K=12414.91554, L=2748.391974, M=25689.23346, N=13640.09184, O=7956.43526, P=5687.846332, Q=5260.959582, R=117.7109753, S=409.2250418, T=141.9423627, U=93.68953526, V=342.0625866, W=494.4396631, X=366.4626285, Y=262.4509687, Z=247.7904712, AA=64.81995284, AB=77.35015279, AC=168.0724134, AD=110.0175612, AE=46.14212446, AF=80.16354216, AG=431.3556483, AH=131.9274881, AI=93.35086711, AJ=122.9695402, AK=302.56149, AL=2855.331812, AM=335.3871692, AN=234.5058112, AO=134.5333988, AP=86.5463066, AQ=91.31254331, AR=361.0257322, AS=191.6459848, AT=4846.460289, AU=2121.03778
[146] C="Initial Cost-effectiveness"
[147] E="Total units of value generated by program" | F="UoV" | G="calc"
    I:AU  =SUM(I141,I143,I144)   <- as written in I147  fmt #,##0
        values: I=148460.538, J=59506.79688, K=109180.3099, L=24709.66827, M=227600.9673, N=121860.1577, O=72587.24578, P=53018.67248, Q=48075.04997, R=1382.420729, S=3838.492918, T=1113.576021, U=793.990853, V=3787.05886, W=4942.087813, X=3540.339744, Y=2116.228608, Z=2027.949924, AA=552.2836748, AB=698.8824592, AC=1389.600155, AD=881.36221, AE=398.8804129, AF=665.0155085, AG=3878.142228, AH=1042.570361, AI=753.9359301, AJ=1013.46467, AK=2551.178723, AL=25105.75826, AM=2948.921438, AN=1956.022718, AO=1123.621714, AP=698.3735516, AQ=740.4103314, AR=2984.135698, AS=1500.133796, AT=42742.29787, AU=18416.20892
[148] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" [note] | F="UoV" | G="input"
    H  ='ORS Inputs'!H105   <- as written in H148  fmt 0.000
        values: H=0.003355
[149] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash program, mortality only" | F="xcash" | G="calc"
    I:AU  =I141/I30/$H$148   <- as written in I149  fmt #,##0.0
        values: I=38.12858774, J=28.15123625, K=32.40440818, L=20.24952295, M=28.43241453, N=31.39784852, O=35.65823578, P=44.87100708, Q=48.03032794, R=5.413213168, S=14.67795908, T=4.158788289, U=2.997431073, V=14.7452798, W=19.03683233, X=13.58483505, Y=7.934542686, Z=7.619441976, AA=2.086443178, AB=2.660283796, AC=5.228385432, AD=3.301510877, AE=1.509791113, AF=2.503284532, AG=14.75294267, AH=3.897735409, AI=2.827437481, AJ=3.811498998, AK=9.624535887, AL=11.1864545, AM=11.1864545, AN=7.368440036, AO=4.233497745, AP=2.618744173, AQ=2.778269625, AR=11.22744042, AS=5.600592092, AT=28.66035625, AU=14.24771446
[150] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash program, all benefits" | F="xcash" | G="calc"
    I:AU  =I147/I30/$H$148   <- as written in I150  fmt #,##0.0
        values: I=45.38997752, J=33.93226331, K=39.02699072, L=24.31984791, M=34.21078241, N=37.73901414, O=42.74814631, P=53.65217104, Q=57.56855039, R=6.315986864, S=17.53725934, T=5.08769246, U=3.627575666, V=17.30226805, W=22.57935015, X=16.17506078, Y=9.668599296, Z=9.265272724, AA=2.523266876, AB=3.193045603, AC=6.348788134, AD=4.026756849, AE=1.822399936, AF=3.038314694, AG=17.71840862, AH=4.763282671, AI=3.444573225, AJ=4.630304946, AK=11.65579404, AL=13.47299608, AM=13.47299608, AN=8.936652588, AO=5.133589098, AP=3.190720512, AQ=3.382777636, AR=13.63388256, AS=6.853792876, AT=34.5052088, AU=17.18791626
[152] A="Adjustments"
[154] C="Supplemental grantee-level adjustments"
[155] D="Risk of wastage"
[156] E="Double treatment" | F="%" | G="input" | I:AU="-"
    H  ='ORS Inputs'!H111   <- as written in H156  fmt 0%
        values: H=0
[157] E="Ineffective goods" | F="%" | G="input"
    H  ='ORS Inputs'!H112   <- as written in H157  fmt 0%
        values: H=0
[158] E="Goods purchased and left in storage until they expire / recipients don't receive cash or it is taken back from them inappropriately" | F="%" | G="input"
    H  ='ORS Inputs'!H113   <- as written in H158  fmt 0%
        values: H=0
[159] D="Quality of monitoring and evaluation"
    H  ='ORS Inputs'!H114   <- as written in H159  fmt 0%
        values: H=
[160] E="Misappropriation without monitoring results" | F="%" | G="input"
    H  ='ORS Inputs'!H115   <- as written in H160  fmt 0%
        values: H=0
[161] E="False monitoring results" | F="%" | G="input" | I:AU="-"
    H  ='ORS Inputs'!H116   <- as written in H161  fmt 0%
        values: H=-0.02
[162] D="Confidence in funds being used for intended purpose"
    H  ='ORS Inputs'!H117   <- as written in H162  fmt 0%
        values: H=
[163] E="Change of priorities" | F="%" | G="input" | I:AU="-"
    H  ='ORS Inputs'!H118   <- as written in H163  fmt 0%
        values: H=0
[164] E="Non-funding bottlenecks" | F="%" | G="input" | I:AU="-"
    H  ='ORS Inputs'!H119   <- as written in H164  fmt 0%
        values: H=-0.05
[165] E="Within-org fungibility" | F="%" | G="input" | I:AU="-"
    H  ='ORS Inputs'!H120   <- as written in H165  fmt 0%
        values: H=0
[167] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | I:AU="-"
    H  =SUM(H156:H165)   <- as written in H167  fmt 0%
        values: H=-0.07
[169] C="Supplemental intervention-level adjustments"
[170] E="Benefits from ORS sharing within the household" [note] | F="%" | G="input" | I:AU="-"
    H  entered values: H=0.1  fmt 0%
[171]
    E:H  ='ORS Inputs'!E123   <- as written in E171
        values: E=Diarrhea morbidity, F=%, G=input, H=0.0018
[172]
    E:H  ='ORS Inputs'!E124   <- as written in E172
        values: E=Higher quality of treatment for other il…, F=%, G=input, H=0.0015
[173]
    E:H  ='ORS Inputs'!E125   <- as written in E173
        values: E=Other morbidity effects (respiratory inf…, F=%, G=input, H=0.0014
[175] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | I:AU="-"
    H  =SUM(H170:H173)   <- as written in H175  fmt 0.0%
        values: H=0.1047
[177] A="Value of spending"
[179] C="Cost-effectiveness of the program (before leverage and funging)"
[180] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc"
    I:AU  =I147/I30   <- as written in I180  fmt #,##0.00
        values: I=0.1522833746, J=0.1138427434, K=0.1309355539, L=0.08159308974, M=0.114777175, N=0.1266143924, O=0.1434200309, P=0.1800030338, Q=0.1931424866, R=0.02119013593, S=0.05883750508, T=0.0170692082, U=0.01217051636, V=0.05804910929, W=0.07575371976, X=0.05426732891, Y=0.03243815064, Z=0.03108498999, AA=0.008465560369, AB=0.010712668, AC=0.02130018419, AD=0.01350976923, AE=0.006114151784, AF=0.0101935458, AG=0.05944526092, AH=0.01598081336, AI=0.01155654317, AJ=0.01553467309, AK=0.03910518901, AL=0.04520190184, AM=0.04520190184, AN=0.02998246943, AO=0.01722319142, AP=0.01070486732, AQ=0.01134921897, AR=0.04574167598, AS=0.0229944751, AT=0.1157649755, AU=0.05766545904
[181] E="Total supplemental grantee-level adjustment" | F="%" | G="feed"
    H  =H167   <- as written in H181  fmt 0%
        values: H=-0.07
[182] E="Total supplemental intervention-level adjustment" | F="%" | G="feed"
    H  =H175   <- as written in H182  fmt 0.0%
        values: H=0.1047
[183] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:AU  =I180*(1+$H$181)*(1+$H$182)   <- as written in I183  fmt #,##0.00
        values: I=0.1564515228, J=0.1169587332, K=0.1345193909, L=0.0838263742, M=0.1179187411, N=0.130079955, O=0.1473455806, P=0.1849298969, Q=0.1984289896, R=0.02177013114, S=0.06044794643, T=0.0175364095, U=0.01250363556, V=0.05963797147, W=0.07782717483, X=0.05575267997, Y=0.03332601526, Z=0.03193581725, AA=0.008697271222, AB=0.01100588443, AC=0.02188319153, AD=0.01387954512, AE=0.006281502232, AF=0.01047255334, AG=0.06107233716, AH=0.0164182242, AI=0.01187285731, AJ=0.01595987263, AK=0.04017553714, AL=0.0464391231, AM=0.0464391231, AN=0.0308031196, AO=0.0176946074, AP=0.01099787024, AQ=0.01165985844, AR=0.04699367139, AS=0.02362385688, AT=0.1189335787, AU=0.05924382032
[185] A="Leverage/Funging"
[187] C="Probability of scenarios in the absence of philanthropic funding"
[188] E="Scenario 1: Government costs would replace philanthropic costs" | F="%" | G="input"
    H:AU  ='ORS Inputs'!H130   <- as written in H188  fmt 0%
        values: H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1, X=0.1, Y=0.1, Z=0.1, AA=0.1, AB=0.1, AC=0.1, AD=0.1, AE=0.1, AF=0.1, AG=0.1, AH=0.1, AI=0.1, AJ=0.1, AK=0.1, AL=0.1, AM=0.1, AN=0.1, AO=0.1, AP=0.1, AQ=0.1, AR=0.1, AS=0.1, AT=0.1, AU=0.1
[189] E="Scenario 2: Other philanthropic actors would replace philanthropic costs" | F="%" | G="input"
    H:AU  ='ORS Inputs'!H131   <- as written in H189  fmt 0%
        values: H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15, AD=0.15, AE=0.15, AF=0.15, AG=0.15, AH=0.15, AI=0.15, AJ=0.15, AK=0.15, AL=0.15, AM=0.15, AN=0.15, AO=0.15, AP=0.15, AQ=0.15, AR=0.15, AS=0.15, AT=0.15, AU=0.15
[190] E="Scenario 3: Distributions would go unfunded" | F="%" | G="calc"
    I:AU  =1-SUM(I188:I189)   <- as written in I190  fmt 0%
        values: I=0.75, J=0.75, K=0.75, L=0.75, M=0.75, N=0.75, O=0.75, P=0.75, Q=0.75, R=0.75, S=0.75, T=0.75, U=0.75, V=0.75, W=0.75, X=0.75, Y=0.75, Z=0.75, AA=0.75, AB=0.75, AC=0.75, AD=0.75, AE=0.75, AF=0.75, AG=0.75, AH=0.75, AI=0.75, AJ=0.75, AK=0.75, AL=0.75, AM=0.75, AN=0.75, AO=0.75, AP=0.75, AQ=0.75, AR=0.75, AS=0.75, AT=0.75, AU=0.75
[192] C="Proportion of the program that would still occur in each scenario"
[193] E="Scenario 1: Government costs would replace philanthropic costs" [note] | F="%" | G="input"
    H  ='ORS Inputs'!H134   <- as written in H193  fmt 0%
        values: H=1
[194] E="Scenario 2: Other philanthropic actors would replace philanthropic costs" [note] | F="%" | G="input"
    H  ='ORS Inputs'!H135   <- as written in H194  fmt 0%
        values: H=1
[195] E="Scenario 3: Distributions would go unfunded" | F="%" | G="input"
    H  entered values: H=0  fmt 0%
[197] C="Counterfactual value of spending from non-philanthropic actors"
[198] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input"
    H  entered values: H=0.005071  fmt 0.000
[199] E="Counterfactual value per dollar spent by The Global Fund" [note] | F="UoV" | G="input"
    H  entered values: H=0.0154  fmt 0.000
[201] C="Scenario 1: Domestic governments would replace philanthropic spending"
[202] D="Hypothetical impact of shifting government spending"
[203] E="Amount of spending domestic governments would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AU  =I30*$H193   <- as written in I203  fmt "$"#,##0
        values: I=974896.56, J=522710.496, K=833847.696, L=302840.208, M=1982981.088, N=962451.072, O=506116.512, P=294543.216, Q=248909.76, R=65238.87974, S=65238.87974, T=65238.87974, U=65238.87974, V=65238.87974, W=65238.87974, X=65238.87974, Y=65238.87974, Z=65238.87974, AA=65238.87974, AB=65238.87974, AC=65238.87974, AD=65238.87974, AE=65238.87974, AF=65238.87974, AG=65238.87974, AH=65238.87974, AI=65238.87974, AJ=65238.87974, AK=65238.87974, AL=555413.76, AM=65238.87974, AN=65238.87974, AO=65238.87974, AP=65238.87974, AQ=65238.87974, AR=65238.87974, AS=65238.87974, AT=369216.144, AU=319362.912
[204] E="Value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AU  =I203*I183*$H193   <- as written in I204  fmt #,##0
        values: I=152524.0514, J=61135.55742, K=112168.6842, L=25385.9966, M=233830.6334, N=125195.5921, O=74574.03129, P=54469.84656, Q=49390.91217, R=1420.258967, S=3943.556307, T=1144.05571, U=815.7231767, V=3890.714448, W=5077.357699, X=3637.242383, Y=2174.151902, Z=2083.456941, AA=567.4002313, AB=718.011571, AC=1427.6349, AD=905.4859751, AE=409.7981687, AF=683.217648, AG=3984.290859, AH=1071.106554, AI=774.5719105, AJ=1041.204211, AK=2621.007036, AL=25792.92797, AM=3029.636367, AN=2009.561015, AO=1154.376364, AP=717.488734, AQ=760.6761026, AR=3065.814476, AS=1541.193958, AT=43912.1973, AU=18920.27897
[205] E="Value lost by shifting spending away from programs domestic governments would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AU  =I203*$H198   <- as written in I205  fmt #,##0
        values: I=4943.700456, J=2650.664925, K=4228.441666, L=1535.702695, M=10055.6971, N=4880.589386, O=2566.516832, P=1493.628648, Q=1262.221393, R=330.8263591, S=330.8263591, T=330.8263591, U=330.8263591, V=330.8263591, W=330.8263591, X=330.8263591, Y=330.8263591, Z=330.8263591, AA=330.8263591, AB=330.8263591, AC=330.8263591, AD=330.8263591, AE=330.8263591, AF=330.8263591, AG=330.8263591, AH=330.8263591, AI=330.8263591, AJ=330.8263591, AK=330.8263591, AL=2816.503177, AM=330.8263591, AN=330.8263591, AO=330.8263591, AP=330.8263591, AQ=330.8263591, AR=330.8263591, AS=330.8263591, AT=1872.295066, AU=1619.489327
[206] E="Net value generated by shifting government spending to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AU  =I204-I205   <- as written in I206  fmt #,##0
        values: I=147580.351, J=58484.89249, K=107940.2425, L=23850.2939, M=223774.9363, N=120315.0027, O=72007.51445, P=52976.21791, Q=48128.69077, R=1089.432608, S=3612.729948, T=813.2293513, U=484.8968175, V=3559.888089, W=4746.53134, X=3306.416024, Y=1843.325543, Z=1752.630582, AA=236.5738721, AB=387.1852119, AC=1096.808541, AD=574.659616, AE=78.97180956, AF=352.3912888, AG=3653.4645, AH=740.2801951, AI=443.7455513, AJ=710.3778521, AK=2290.180677, AL=22976.42479, AM=2698.810008, AN=1678.734656, AO=823.5500048, AP=386.6623749, AQ=429.8497435, AR=2734.988117, AS=1210.367599, AT=42039.90224, AU=17300.78965
[207] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AU  =-I206   <- as written in I207  fmt #,##0
        values: I=-147580.351, J=-58484.89249, K=-107940.2425, L=-23850.2939, M=-223774.9363, N=-120315.0027, O=-72007.51445, P=-52976.21791, Q=-48128.69077, R=-1089.432608, S=-3612.729948, T=-813.2293513, U=-484.8968175, V=-3559.888089, W=-4746.53134, X=-3306.416024, Y=-1843.325543, Z=-1752.630582, AA=-236.5738721, AB=-387.1852119, AC=-1096.808541, AD=-574.659616, AE=-78.97180956, AF=-352.3912888, AG=-3653.4645, AH=-740.2801951, AI=-443.7455513, AJ=-710.3778521, AK=-2290.180677, AL=-22976.42479, AM=-2698.810008, AN=-1678.734656, AO=-823.5500048, AP=-386.6623749, AQ=-429.8497435, AR=-2734.988117, AS=-1210.367599, AT=-42039.90224, AU=-17300.78965
[208] E="Probability of this scenario representing the true counterfactual" | F="%" | G="feed"
    H  =I188   <- as written in H208  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.1
    I:AU  =I26   <- as written in I208  (pattern 2 of 2 in this row)  fmt 0%
        values: I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=, U=, V=, W=, X=, Y=, Z=, AA=, AB=, AC=, AD=, AE=, AF=, AG=, AH=, AI=, AJ=, AK=, AL=, AM=, AN=, AO=, AP=, AQ=, AR=, AS=, AT=, AU=
[209] E="Expected change in value generated by the grantee program" | F="UoV" | G="calc" | H="-"
    I:AU  =I207*$H208   <- as written in I209  fmt #,##0
        values: I=-14758.0351, J=-5848.489249, K=-10794.02425, L=-2385.02939, M=-22377.49363, N=-12031.50027, O=-7200.751445, P=-5297.621791, Q=-4812.869077, R=-108.9432608, S=-361.2729948, T=-81.32293513, U=-48.48968175, V=-355.9888089, W=-474.653134, X=-330.6416024, Y=-184.3325543, Z=-175.2630582, AA=-23.65738721, AB=-38.71852119, AC=-109.6808541, AD=-57.4659616, AE=-7.897180956, AF=-35.23912888, AG=-365.34645, AH=-74.02801951, AI=-44.37455513, AJ=-71.03778521, AK=-229.0180677, AL=-2297.642479, AM=-269.8810008, AN=-167.8734656, AO=-82.35500048, AP=-38.66623749, AQ=-42.98497435, AR=-273.4988117, AS=-121.0367599, AT=-4203.990224, AU=-1730.078965
[211] C="Scenario 2: Other philanthropic actors would replace philanthropic costs"
[212] D="Hypothetical impact of shifting other philanthropic actor spending"
[213] E="Amount of spending other philanthropic actors would shift to the grantee program" | F="$" | G="calc" | H="-"
    I:AU  =$H194*I30   <- as written in I213  fmt "$"#,##0
        values: I=974896.56, J=522710.496, K=833847.696, L=302840.208, M=1982981.088, N=962451.072, O=506116.512, P=294543.216, Q=248909.76, R=65238.87974, S=65238.87974, T=65238.87974, U=65238.87974, V=65238.87974, W=65238.87974, X=65238.87974, Y=65238.87974, Z=65238.87974, AA=65238.87974, AB=65238.87974, AC=65238.87974, AD=65238.87974, AE=65238.87974, AF=65238.87974, AG=65238.87974, AH=65238.87974, AI=65238.87974, AJ=65238.87974, AK=65238.87974, AL=555413.76, AM=65238.87974, AN=65238.87974, AO=65238.87974, AP=65238.87974, AQ=65238.87974, AR=65238.87974, AS=65238.87974, AT=369216.144, AU=319362.912
[214] E="Value generated by shifting other philanthropic actors to the grantee program" | F="UoV" | G="calc" | H="-"
    I:AU  =I213*I183*$H194   <- as written in I214  fmt #,##0
        values: I=152524.0514, J=61135.55742, K=112168.6842, L=25385.9966, M=233830.6334, N=125195.5921, O=74574.03129, P=54469.84656, Q=49390.91217, R=1420.258967, S=3943.556307, T=1144.05571, U=815.7231767, V=3890.714448, W=5077.357699, X=3637.242383, Y=2174.151902, Z=2083.456941, AA=567.4002313, AB=718.011571, AC=1427.6349, AD=905.4859751, AE=409.7981687, AF=683.217648, AG=3984.290859, AH=1071.106554, AI=774.5719105, AJ=1041.204211, AK=2621.007036, AL=25792.92797, AM=3029.636367, AN=2009.561015, AO=1154.376364, AP=717.488734, AQ=760.6761026, AR=3065.814476, AS=1541.193958, AT=43912.1973, AU=18920.27897
[215] E="Value lost by shifting spending away from programs other philanthropic actors would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AU  =I213*$H199   <- as written in I215  fmt #,##0
        values: I=15013.40702, J=8049.741638, K=12841.25452, L=4663.739203, M=30537.90876, N=14821.74651, O=7794.194285, P=4535.965526, Q=3833.210304, R=1004.678748, S=1004.678748, T=1004.678748, U=1004.678748, V=1004.678748, W=1004.678748, X=1004.678748, Y=1004.678748, Z=1004.678748, AA=1004.678748, AB=1004.678748, AC=1004.678748, AD=1004.678748, AE=1004.678748, AF=1004.678748, AG=1004.678748, AH=1004.678748, AI=1004.678748, AJ=1004.678748, AK=1004.678748, AL=8553.371904, AM=1004.678748, AN=1004.678748, AO=1004.678748, AP=1004.678748, AQ=1004.678748, AR=1004.678748, AS=1004.678748, AT=5685.928618, AU=4918.188845
[216] E="Net value generated by shifting other philanthropic actor spending to grantee program" | F="UoV" | G="calc" | H="-"
    I:AU  =I214-I215   <- as written in I216  fmt #,##0
        values: I=137510.6444, J=53085.81578, K=99327.42965, L=20722.25739, M=203292.7247, N=110373.8456, O=66779.837, P=49933.88103, Q=45557.70186, R=415.5802192, S=2938.877559, T=139.3769625, U=-188.9555713, V=2886.0357, W=4072.678951, X=2632.563635, Y=1169.473154, Z=1078.778193, AA=-437.2785167, AB=-286.6671769, AC=422.9561526, AD=-99.19277284, AE=-594.8805792, AF=-321.4611, AG=2979.612111, AH=66.42780629, AI=-230.1068375, AJ=36.52546326, AK=1616.328288, AL=17239.55607, AM=2024.957619, AN=1004.882267, AO=149.697616, AP=-287.1900139, AQ=-244.0026453, AR=2061.135728, AS=536.5152098, AT=38226.26868, AU=14002.09013
[217] D="Overall impact of shifting spending"
[218] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AU  =-I216   <- as written in I218  fmt #,##0
        values: I=-137510.6444, J=-53085.81578, K=-99327.42965, L=-20722.25739, M=-203292.7247, N=-110373.8456, O=-66779.837, P=-49933.88103, Q=-45557.70186, R=-415.5802192, S=-2938.877559, T=-139.3769625, U=188.9555713, V=-2886.0357, W=-4072.678951, X=-2632.563635, Y=-1169.473154, Z=-1078.778193, AA=437.2785167, AB=286.6671769, AC=-422.9561526, AD=99.19277284, AE=594.8805792, AF=321.4611, AG=-2979.612111, AH=-66.42780629, AI=230.1068375, AJ=-36.52546326, AK=-1616.328288, AL=-17239.55607, AM=-2024.957619, AN=-1004.882267, AO=-149.697616, AP=287.1900139, AQ=244.0026453, AR=-2061.135728, AS=-536.5152098, AT=-38226.26868, AU=-14002.09013
[219] E="Probability of this scenario representing the true counterfactual" | F="%" | G="feed"
    H  =I189   <- as written in H219  fmt 0%
        values: H=0.15
[220] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AU  =$H219*I218   <- as written in I220  fmt #,##0
        values: I=-20626.59666, J=-7962.872367, K=-14899.11445, L=-3108.338609, M=-30493.9087, N=-16556.07684, O=-10016.97555, P=-7490.082155, Q=-6833.655279, R=-62.33703288, S=-440.8316339, T=-20.90654437, U=28.34333569, V=-432.905355, W=-610.9018426, X=-394.8845453, Y=-175.4209731, Z=-161.8167289, AA=65.5917775, AB=43.00007654, AC=-63.44342288, AD=14.87891593, AE=89.23208689, AF=48.219165, AG=-446.9418167, AH=-9.964170944, AI=34.51602562, AJ=-5.478819489, AK=-242.4492432, AL=-2585.93341, AM=-303.7436428, AN=-150.7323401, AO=-22.45464239, AP=43.07850209, AQ=36.6003968, AR=-309.1703592, AS=-80.47728147, AT=-5733.940303, AU=-2100.31352
[222] C="Scenario 3: Program would go unfunded"
[223] D="Hypothetical impact of shifting other government/philanthropic actor spending"
[224] E="Amount of spending other gov/philanthropic actors would shift away from the grantee program" | F="$" | G="calc" | H="-"
    I:AU  =0   <- as written in I224  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[225] E="Value generated by shifting other actors away from the grantee program" | F="UoV" | G="calc" | H="-"
    I:AU  =0   <- as written in I225  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[226] E="Value lost by shifting spending to programs other philanthropic actors would otherwise have funded" | F="UoV" | G="calc" | H="-"
    I:AU  =I224*H210   <- as written in I226  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[227] E="Net value generated by shifting other gov/philanthropic actor spending away from grantee program" | F="UoV" | G="calc" | H="-"
    I:AU  =I225-I226   <- as written in I227  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[228] D="Overall impact of shifting spending"
[229] E="Change in value generated by the grantee program if this scenario represented the true counterfactual" | F="UoV" | G="calc" | H="-"
    I:AU  =-I227   <- as written in I229  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[230] E="Probability of this scenario representing the true counterfactual" | F="%" | G="feed"
    H  =I190   <- as written in H230  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.75
    I:AU  =I185   <- as written in I230  (pattern 2 of 2 in this row)  fmt 0%
        values: I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=, U=, V=, W=, X=, Y=, Z=, AA=, AB=, AC=, AD=, AE=, AF=, AG=, AH=, AI=, AJ=, AK=, AL=, AM=, AN=, AO=, AP=, AQ=, AR=, AS=, AT=, AU=
[231] E="Expected change in value generated by the program" | F="UoV" | G="calc" | H="-"
    I:AU  =H230*$I229   <- as written in I231  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[233] C="Change in value generated as a result of leverage and funging"
[234] E="Total value generated by grantee spending before adjusting for leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AU  =I183*I30   <- as written in I234  fmt #,##0
        values: I=152524.0514, J=61135.55742, K=112168.6842, L=25385.9966, M=233830.6334, N=125195.5921, O=74574.03129, P=54469.84656, Q=49390.91217, R=1420.258967, S=3943.556307, T=1144.05571, U=815.7231767, V=3890.714448, W=5077.357699, X=3637.242383, Y=2174.151902, Z=2083.456941, AA=567.4002313, AB=718.011571, AC=1427.6349, AD=905.4859751, AE=409.7981687, AF=683.217648, AG=3984.290859, AH=1071.106554, AI=774.5719105, AJ=1041.204211, AK=2621.007036, AL=25792.92797, AM=3029.636367, AN=2009.561015, AO=1154.376364, AP=717.488734, AQ=760.6761026, AR=3065.814476, AS=1541.193958, AT=43912.1973, AU=18920.27897
[235] E="Change in value generated as a result of crowding funding into the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:AU  =0   <- as written in I235  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[236] E="Change in value generated as a result of crowding funding out of the program (funging)" | F="UoV" | G="calc" | H="-"
    I:AU  =I220+I209   <- as written in I236  fmt #,##0
        values: I=-35384.63175, J=-13811.36162, K=-25693.1387, L=-5493.367999, M=-52871.40233, N=-28587.57711, O=-17217.727, P=-12787.70395, Q=-11646.52436, R=-171.2802937, S=-802.1046287, T=-102.2294795, U=-20.14634607, V=-788.8941639, W=-1085.554977, X=-725.5261477, Y=-359.7535273, Z=-337.0797871, AA=41.93439028, AB=4.281555353, AC=-173.124277, AD=-42.58704567, AE=81.33490593, AF=12.98003612, AG=-812.2882667, AH=-83.99219045, AI=-9.858529509, AJ=-76.51660469, AK=-471.4673109, AL=-4883.575889, AM=-573.6246436, AN=-318.6058057, AO=-104.8096429, AP=4.412264595, AQ=-6.38457755, AR=-582.669171, AS=-201.5140413, AT=-9937.930526, AU=-3830.392484
[237] E="Total expected change in value generated as a result of leverage and funging" | F="UoV" | G="calc" | H="-"
    I:AU  =SUM(I235:I236)   <- as written in I237  fmt #,##0
        values: I=-35384.63175, J=-13811.36162, K=-25693.1387, L=-5493.367999, M=-52871.40233, N=-28587.57711, O=-17217.727, P=-12787.70395, Q=-11646.52436, R=-171.2802937, S=-802.1046287, T=-102.2294795, U=-20.14634607, V=-788.8941639, W=-1085.554977, X=-725.5261477, Y=-359.7535273, Z=-337.0797871, AA=41.93439028, AB=4.281555353, AC=-173.124277, AD=-42.58704567, AE=81.33490593, AF=12.98003612, AG=-812.2882667, AH=-83.99219045, AI=-9.858529509, AJ=-76.51660469, AK=-471.4673109, AL=-4883.575889, AM=-573.6246436, AN=-318.6058057, AO=-104.8096429, AP=4.412264595, AQ=-6.38457755, AR=-582.669171, AS=-201.5140413, AT=-9937.930526, AU=-3830.392484
[238] E="Total value generated by grantee spending after adjusting for leverage and funging" | F="UOV" | G="calc" | H="-"
    I:AU  =SUM(I234,I237)   <- as written in I238  fmt #,##0
        values: I=117139.4197, J=47324.1958, K=86475.54547, L=19892.6286, M=180959.2311, N=96608.015, O=57356.30429, P=41682.14261, Q=37744.38781, R=1248.978673, S=3141.451679, T=1041.826231, U=795.5768306, V=3101.820284, W=3991.802722, X=2911.716236, Y=1814.398374, Z=1746.377154, AA=609.3346216, AB=722.2931264, AC=1254.510623, AD=862.8989294, AE=491.1330746, AF=696.1976841, AG=3172.002592, AH=987.1143638, AI=764.7133809, AJ=964.6876065, AK=2149.539725, AL=20909.35208, AM=2456.011723, AN=1690.95521, AO=1049.566721, AP=721.9009986, AQ=754.2915251, AR=2483.145305, AS=1339.679916, AT=33974.26678, AU=15089.88649
[240] C="Final leverage and funging adjustment"
[241] E="Adjustment for the possibility of crowding funding into the program (leverage)" | F="%" | G="calc" | H="-"
    I:AU  =I235/I234   <- as written in I241  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[242] E="Adjustment for the possibility of crowding funding out of the program (funging)" | F="%" | G="calc" | H="-"
    I:AU  =I236/I234   <- as written in I242  fmt 0%
        values: I=-0.2319937834, J=-0.2259137268, K=-0.2290580378, L=-0.2163936318, M=-0.2261098196, N=-0.2283433197, O=-0.230881001, P=-0.23476666, Q=-0.2358029817, R=-0.1205979315, S=-0.2033962663, T=-0.08935708163, U=-0.02469752808, V=-0.2027633162, W=-0.2138031317, X=-0.1994714873, Y=-0.1654684418, Z=-0.1617886986, AA=0.07390619174, AB=0.005963072916, AC=-0.1212664925, AD=-0.04703225322, AE=0.1984755232, AF=0.01899839115, AG=-0.203872733, AH=-0.07841627905, AI=-0.01272771369, AJ=-0.07348856629, AK=-0.1798802157, AL=-0.1893377865, AM=-0.1893377865, AN=-0.1585449774, AO=-0.0907933029, AP=0.006149594253, AQ=-0.008393293188, AR=-0.1900536303, AS=-0.130751902, AT=-0.2263136699, AU=-0.2024490489
[243] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:AU  =I237/I234   <- as written in I243  fmt 0%
        values: I=-0.2319937834, J=-0.2259137268, K=-0.2290580378, L=-0.2163936318, M=-0.2261098196, N=-0.2283433197, O=-0.230881001, P=-0.23476666, Q=-0.2358029817, R=-0.1205979315, S=-0.2033962663, T=-0.08935708163, U=-0.02469752808, V=-0.2027633162, W=-0.2138031317, X=-0.1994714873, Y=-0.1654684418, Z=-0.1617886986, AA=0.07390619174, AB=0.005963072916, AC=-0.1212664925, AD=-0.04703225322, AE=0.1984755232, AF=0.01899839115, AG=-0.203872733, AH=-0.07841627905, AI=-0.01272771369, AJ=-0.07348856629, AK=-0.1798802157, AL=-0.1893377865, AM=-0.1893377865, AN=-0.1585449774, AO=-0.0907933029, AP=0.006149594253, AQ=-0.008393293188, AR=-0.1900536303, AS=-0.130751902, AT=-0.2263136699, AU=-0.2024490489
[245] C="Final Cost-effectiveness"
[246] E="Cost-effectiveness in multiples of cash transfers" [note] | F="xcash" | G="calc"
    I:AU  =I238/I30/$H148   <- as written in I246  fmt #,##0.0
        values: I=35.81393208, J=26.9854396, K=30.91107099, L=19.57880198, M=27.20004643, N=29.91864865, O=33.7783265, P=42.18018559, Q=45.19786652, R=5.706318436, S=14.35262588, T=4.759882899, U=3.634821661, V=14.17155845, W=18.23769929, X=13.30301341, Y=8.289601027, Z=7.978826509, AA=2.783920541, AB=3.300003972, AC=5.731592742, AD=3.942402039, AE=2.243882764, AF=3.180779435, AG=14.49220652, AH=4.509915992, AI=3.493813111, AJ=4.407452898, AK=9.820790717, AL=11.22099622, AM=11.22099622, AN=7.725615411, AO=4.795247555, AP=3.298212424, AQ=3.446197863, AR=11.3449638, AS=6.120713162, AT=27.42691028, AU=14.08344717
[248] A="Cost-effectiveness (after final adustments)"
[250] C="ORS Supplementation"
[251] E="Costs" | F="$" | G="feed"
    I:AU  =I30   <- as written in I251  fmt "$"#,##0
        values: I=974896.56, J=522710.496, K=833847.696, L=302840.208, M=1982981.088, N=962451.072, O=506116.512, P=294543.216, Q=248909.76, R=65238.87974, S=65238.87974, T=65238.87974, U=65238.87974, V=65238.87974, W=65238.87974, X=65238.87974, Y=65238.87974, Z=65238.87974, AA=65238.87974, AB=65238.87974, AC=65238.87974, AD=65238.87974, AE=65238.87974, AF=65238.87974, AG=65238.87974, AH=65238.87974, AI=65238.87974, AJ=65238.87974, AK=65238.87974, AL=555413.76, AM=65238.87974, AN=65238.87974, AO=65238.87974, AP=65238.87974, AQ=65238.87974, AR=65238.87974, AS=65238.87974, AT=369216.144, AU=319362.912
[252] E="Total units of value, after leverage and funging adjustments" | F="UoV" | G="feed"
    I:AU  =I238   <- as written in I252  fmt #,##0
        values: I=117139.4197, J=47324.1958, K=86475.54547, L=19892.6286, M=180959.2311, N=96608.015, O=57356.30429, P=41682.14261, Q=37744.38781, R=1248.978673, S=3141.451679, T=1041.826231, U=795.5768306, V=3101.820284, W=3991.802722, X=2911.716236, Y=1814.398374, Z=1746.377154, AA=609.3346216, AB=722.2931264, AC=1254.510623, AD=862.8989294, AE=491.1330746, AF=696.1976841, AG=3172.002592, AH=987.1143638, AI=764.7133809, AJ=964.6876065, AK=2149.539725, AL=20909.35208, AM=2456.011723, AN=1690.95521, AO=1049.566721, AP=721.9009986, AQ=754.2915251, AR=2483.145305, AS=1339.679916, AT=33974.26678, AU=15089.88649
[253] E="Cost-effectiveness in multiples of cash" | F="xcash" | G="calc"
    I:AU  =I252/I251/$H$148   <- as written in I253  fmt #,##0.0
        values: I=35.81393208, J=26.9854396, K=30.91107099, L=19.57880198, M=27.20004643, N=29.91864865, O=33.7783265, P=42.18018559, Q=45.19786652, R=5.706318436, S=14.35262588, T=4.759882899, U=3.634821661, V=14.17155845, W=18.23769929, X=13.30301341, Y=8.289601027, Z=7.978826509, AA=2.783920541, AB=3.300003972, AC=5.731592742, AD=3.942402039, AE=2.243882764, AF=3.180779435, AG=14.49220652, AH=4.509915992, AI=3.493813111, AJ=4.407452898, AK=9.820790717, AL=11.22099622, AM=11.22099622, AN=7.725615411, AO=4.795247555, AP=3.298212424, AQ=3.446197863, AR=11.3449638, AS=6.120713162, AT=27.42691028, AU=14.08344717
[255] C="Incentives for Immunization"
[256] E="Costs" | F="$" | G="feed"
    I:AU  =I13   <- as written in I256  fmt "$"#,##0
        values: I=14943490.2, J=8012254.32, K=12781453.32, L=4642020.36, M=30395694.96, N=14752722.24, O=7757897.04, P=4514841.72, Q=3815359.2, R=1000000, S=1000000, T=1000000, U=1000000, V=1000000, W=1000000, X=1000000, Y=1000000, Z=1000000, AA=1000000, AB=1000000, AC=1000000, AD=1000000, AE=1000000, AF=1000000, AG=1000000, AH=1000000, AI=1000000, AJ=1000000, AK=1000000, AL=8513539.2, AM=1000000, AN=1000000, AO=1000000, AP=1000000, AQ=1000000, AR=1000000, AS=1000000, AT=5659449.48, AU=4895285.04
[257] E="Total units of value, after leverage and funging adjustments" | F="UoV" | G="input"
    I:AU  entered values: I=1072853, J=289802, K=837777, L=151062, M=1357645, N=881456, O=816955, P=629499, Q=418514, R=6007, S=13902, T=5581, U=6321, V=9014, W=10588, X=17274, Y=4950, Z=7446, AA=3552, AB=5426, AC=4180, AD=3586, AE=4932, AF=3997, AG=18445, AH=7302, AI=7029, AJ=3820, AK=11561, AL=223339, AM=32057, AN=8645, AO=7964, AP=3953, AQ=5977, AR=7826, AS=5409, AT=126267, AU=189113  fmt #,##0
[258] E="Cost-effectiveness in multiples of cash" | F="xcash" | G="calc"
    I:AU  =I257/I256/$H148   <- as written in I258  fmt #,##0.0
        values: I=21.3991071, J=10.78087791, K=19.53690076, L=9.699641095, M=13.31317444, N=17.80885296, O=31.38785221, P=41.55851212, Q=32.69505217, R=1.790461997, S=4.14366617, T=1.663487332, U=1.884053651, V=2.686736215, W=3.155886736, X=5.148733234, Y=1.475409836, Z=2.219374069, AA=1.058718331, AB=1.61728763, AC=1.245901639, AD=1.068852459, AE=1.470044709, AF=1.191356185, AG=5.497764531, AH=2.176453055, AI=2.095081967, AJ=1.138599106, AK=3.445901639, AL=7.819192456, AM=9.554992548, AN=2.576751118, AO=2.373770492, AP=1.178241431, AQ=1.781520119, AR=2.332637854, AS=1.612220566, AT=6.650023042, AU=11.51465353
[260] C="Overall Cost-Effectiveness"
[261] E="Cost-effectiveness in multiples of cash" | F="xcash" | G="calc"
    I:AU  =(I257+I252)/(I256+I251)/$H148   <- as written in I261  fmt #,##0.0
        values: I=22.28192038, J=11.7733008, K=20.23349393, L=10.30467476, M=14.16365407, N=18.55049835, O=31.53425305, P=41.59658553, Q=33.46076737, R=2.030282466, S=4.76889785, T=1.853121209, U=1.991276684, V=3.390106089, W=4.079548625, X=5.648129298, Y=1.892734258, Z=2.572102675, AA=1.164375627, AB=1.720342946, AC=1.520620736, AD=1.244838483, AE=1.517437204, AF=1.313195283, AG=6.048614983, AH=2.319362323, AI=2.180745056, AJ=1.338794915, AK=3.836321694, AL=8.027530578, AM=9.657024323, AN=2.892085213, AO=2.522070046, AP=1.30807572, AQ=1.883470689, AR=2.884583581, AS=1.888336104, AT=7.922470822, AU=11.67197526
[263] A="Counterfactual impact"
[265] C="Adjustments affecting program outputs (people counterfactually treated)"
[266] E="Total supplemental grantee-level adjustment" | F="%" | G="feed"
    H  =H181   <- as written in H266  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-0.07
    I:AU  =I226   <- as written in I266  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[267] E="Leverage and funging adjustment for counterfactual impact estimates" | F="%" | G="supp"
    I:AU  =I243   <- as written in I267  fmt 0%
        values: I=-0.2319937834, J=-0.2259137268, K=-0.2290580378, L=-0.2163936318, M=-0.2261098196, N=-0.2283433197, O=-0.230881001, P=-0.23476666, Q=-0.2358029817, R=-0.1205979315, S=-0.2033962663, T=-0.08935708163, U=-0.02469752808, V=-0.2027633162, W=-0.2138031317, X=-0.1994714873, Y=-0.1654684418, Z=-0.1617886986, AA=0.07390619174, AB=0.005963072916, AC=-0.1212664925, AD=-0.04703225322, AE=0.1984755232, AF=0.01899839115, AG=-0.203872733, AH=-0.07841627905, AI=-0.01272771369, AJ=-0.07348856629, AK=-0.1798802157, AL=-0.1893377865, AM=-0.1893377865, AN=-0.1585449774, AO=-0.0907933029, AP=0.006149594253, AQ=-0.008393293188, AR=-0.1900536303, AS=-0.130751902, AT=-0.2263136699, AU=-0.2024490489
[268] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:AU  =((1+$H266)*(1+I267))-1   <- as written in I268  fmt 0%
        values: I=-0.2857542186, J=-0.2800997659, K=-0.2830239751, L=-0.2712460775, M=-0.2802821322, N=-0.2823592873, O=-0.284719331, P=-0.2883329938, Q=-0.289296773, R=-0.1821560763, S=-0.2591585276, T=-0.1531020859, U=-0.09296870112, V=-0.2585698841, W=-0.2688369124, X=-0.2555084832, Y=-0.2238856508, Z=-0.2204634897, AA=-0.001267241685, AB=-0.06445434219, AC=-0.1827778381, AD=-0.1137399955, AE=0.1145822366, AF=-0.05233149623, AG=-0.2596016417, AH=-0.1429271395, AI=-0.08183677373, AJ=-0.1383443666, AK=-0.2372886006, AL=-0.2460841414, AM=-0.2460841414, AN=-0.217446829, AO=-0.1544377717, AP=-0.06428087734, AQ=-0.07780576266, AR=-0.2467498762, AS=-0.1915992689, AT=-0.280471713, AU=-0.2582776155
[270] C="Adjustments affecting program outcomes (lives saved)"
[271] E="Total supplemental grantee-level adjustment" | F="%" | G="feed"
    H  =H181   <- as written in H271  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-0.07
    I:AU  =I226   <- as written in I271  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[272] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:AU  =0%   <- as written in I272  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0
[273] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    I:AU  =I243   <- as written in I273  fmt 0%
        values: I=-0.2319937834, J=-0.2259137268, K=-0.2290580378, L=-0.2163936318, M=-0.2261098196, N=-0.2283433197, O=-0.230881001, P=-0.23476666, Q=-0.2358029817, R=-0.1205979315, S=-0.2033962663, T=-0.08935708163, U=-0.02469752808, V=-0.2027633162, W=-0.2138031317, X=-0.1994714873, Y=-0.1654684418, Z=-0.1617886986, AA=0.07390619174, AB=0.005963072916, AC=-0.1212664925, AD=-0.04703225322, AE=0.1984755232, AF=0.01899839115, AG=-0.203872733, AH=-0.07841627905, AI=-0.01272771369, AJ=-0.07348856629, AK=-0.1798802157, AL=-0.1893377865, AM=-0.1893377865, AN=-0.1585449774, AO=-0.0907933029, AP=0.006149594253, AQ=-0.008393293188, AR=-0.1900536303, AS=-0.130751902, AT=-0.2263136699, AU=-0.2024490489
[275] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:AU  =((1+$H271)*(1+I272)*(1+I273))-1   <- as written in I275  fmt 0%
        values: I=-0.2857542186, J=-0.2800997659, K=-0.2830239751, L=-0.2712460775, M=-0.2802821322, N=-0.2823592873, O=-0.284719331, P=-0.2883329938, Q=-0.289296773, R=-0.1821560763, S=-0.2591585276, T=-0.1531020859, U=-0.09296870112, V=-0.2585698841, W=-0.2688369124, X=-0.2555084832, Y=-0.2238856508, Z=-0.2204634897, AA=-0.001267241685, AB=-0.06445434219, AC=-0.1827778381, AD=-0.1137399955, AE=0.1145822366, AF=-0.05233149623, AG=-0.2596016417, AH=-0.1429271395, AI=-0.08183677373, AJ=-0.1383443666, AK=-0.2372886006, AL=-0.2460841414, AM=-0.2460841414, AN=-0.217446829, AO=-0.1544377717, AP=-0.06428087734, AQ=-0.07780576266, AR=-0.2467498762, AS=-0.1915992689, AT=-0.280471713, AU=-0.2582776155
[277] C="Counterfactual program outputs"
[278] E="Total people treated who wouldn't have been treated otherwise" | F="#" | G="calc" | H="-"
    I:AU  =I136*(1+I$268)   <- as written in I278  fmt #,##0
        values: I=80391.73766, J=44729.52911, K=73212.80686, L=23695.58033, M=172978.857, N=93890.32616, O=46479.06257, P=28080.19883, Q=18103.43563, R=2699.21445, S=3365.590005, T=5207.435329, U=4694.715621, V=7009.79346, W=5704.262821, X=5563.893461, Y=7337.71285, Z=6163.893432, AA=1282.601468, AB=3964.990536, AC=5896.692221, AD=5771.515653, AE=1953.981441, AF=4905.050282, AG=5186.147332, AH=5822.560094, AI=5172.077096, AJ=6217.303332, AK=6138.140664, AL=34425.35612, AM=4043.601059, AN=7756.336859, AO=6101.180862, AP=5654.866257, AQ=6654.121534, AR=6821.339967, AS=5728.80462, AT=32819.4098, AU=24156.21835
[279] E="Cost per person counterfactually treated" | F="$" | G="calc" | H="-"
    I:AU  =I30/I278   <- as written in I279  fmt "$"#,##0
        values: I=12.12682532, J=11.68602725, K=11.38936932, L=12.7804512, M=11.46371945, N=10.25080124, O=10.88912908, P=10.48935649, Q=13.74931063, R=24.16958005, S=19.38408411, T=12.52802495, U=13.89623675, V=9.306819111, W=11.43686429, X=11.7254006, Y=8.890901166, Z=10.58403758, AA=50.86449795, AB=16.45372899, AC=11.06363997, AD=11.30359574, AE=33.38766601, AF=13.30034882, AG=12.57944975, AH=11.20450089, AI=12.61367117, AJ=10.49311514, AK=10.62844325, AL=16.13385663, AM=16.13385663, AN=8.4110426, AO=10.69282836, AP=11.53676794, AQ=9.804281362, AR=9.563939058, AS=11.38786956, AT=11.24993247, AU=13.22073295
[281] C="Counterfactual program outcomes"
[282] E="Total deaths averted that wouldn't have been averted otherwise" | F="#" | G="calc" | H="-"
    I:AU  =I134*(1+I$275)   <- as written in I282  fmt #,##0
        values: I=891.4630868, J=355.6947298, K=650.4918865, L=150.0567931, M=1362.514154, N=728.1687595, O=433.444274, P=315.8188855, Q=285.2937048, R=9.697917363, S=23.82011627, T=7.715264043, U=5.95558458, V=23.94838099, W=30.49031148, X=22.15475956, Y=13.48964535, Z=13.01105596, AA=4.564663576, AB=5.45187481, AC=9.359672432, AD=6.409539103, AE=3.68622551, AF=5.196603493, AG=23.92748321, AH=7.317841789, AI=5.686772095, AJ=7.194199217, AK=16.08025575, AL=157.2817735, AM=18.4743113, AN=12.63113356, AO=7.841476144, AP=5.367740316, AQ=5.612414177, AR=18.52562586, AS=9.91775918, AT=255.656337, AU=113.3228509
[283] E="Cost per death counterfactually averted" [note] | F="$" | G="calc" | H="-"
    I:AU  =I30/I282   <- as written in I283  fmt "$"#,##0
        values: I=1093.591619, J=1469.548048, K=1281.872554, L=2018.170599, M=1455.383844, N=1321.741779, O=1167.66224, P=932.6333211, Q=872.4684626, R=6727.102046, S=2738.814496, T=8455.819447, U=10954.23612, V=2724.145726, W=2139.65934, X=2944.689133, Y=4836.219043, Z=5014.11107, AA=14292.15508, AB=11966.32021, AC=6970.209717, AD=10178.4042, AE=17698.01646, AF=12554.13845, AG=2726.524941, AH=8915.043755, AI=11472.04049, AJ=9068.261493, AK=4057.079735, AL=3531.329459, AM=3531.329459, AN=5164.926759, AO=8319.719214, AP=12153.8815, AQ=11624.0316, AR=3521.547948, AS=6577.985869, AT=1444.189291, AU=2818.168706
```
