# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J:L="DRC" | M="Nigeria" | N="Zambia"
[3] A="Main calculations" | F="unit" | G="type" | H="All locations" | K="Ituri" | L="Kasai Oriental" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | G="main"
    F,H:N  =F239   <- as written in F4
        values: F=xcash, H=-, I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size" | G="input"
    F,H:N  =Inputs!F8   <- as written in F8
        values: F=$, H=1000000, I=25889129, J=-, K=9980000, L=4880000, M=45800000, N=9760000
[10] C="Cost breakdown"
[11] E="Percentage of total costs covered by the grantee" | G="input"
    F,H:N  =Inputs!F11   <- as written in F11
        values: F=%, H=-, I=0.957403, J=0.944143, K=0.944143, L=0.944143, M=0.962933, N=0.95396
[12] E="Percentage of total costs covered by other philanthropic actors" | G="input"
    F,H:N  =Inputs!F12   <- as written in F12
        values: F=%, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[13] E="Percentage of total costs covered by domestic governments" | G="input"
    F,H:N  =Inputs!F13   <- as written in F13
        values: F=%, H=-, I=0.042597, J=0.0560289, K=0.0560289, L=0.0560289, M=0.0386617, N=0.04604
[15] C="Total costs"
[16] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:N  =IF(I8="-",$H8/I11,I8/I11)   <- as written in I16  fmt "$"#,##0
        values: I=27040994.23, J=1059161.589, K=10570432.66, L=5168708.554, M=47563018.4, N=10231036.94
[18] C="Total spending attributable to different actors"
[19] E="Total spending contributed by grantee" | F="$" | G="calc" | H="-"
    I:N  =I11*I$16   <- as written in I19  fmt "$"#,##0
        values: I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[20] E="Total spending contributed by other philanthropic actors" | F="$" | G="calc" | H="-"
    I:N  =I12*I$16   <- as written in I20  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0
[21] E="Total spending contributed by domestic governments" | F="$" | G="calc" | H="-"
    I:N  =I13*I$16   <- as written in I21  fmt "$"#,##0
        values: I=1151865.231, J=59343.65875, K=592249.7143, L=289597.0547, M=1838867.149, N=471036.9408
[23] C="Upstream / downstream spending"
[24] E="Total spending causally upstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:N  =SUM(I19:I20)   <- as written in I24  fmt "$"#,##0
        values: I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[25] E="Total spending causally downstream of donations to grantee" [note] | F="$" | G="calc" | H="-"
    I:N  =I21   <- as written in I25  fmt "$"#,##0
        values: I=1151865.231, J=59343.65875, K=592249.7143, L=289597.0547, M=1838867.149, N=471036.9408
[27] C="Cost per net"
[28] E="Total cost per insecticide-treated net (ITN) distributed" | G="input"
    F,H:N  =Inputs!F16   <- as written in F28
        values: F=$, H=-, I=4.89, J=4.44, K=4.85, L=4.44, M=4.82, N=3.85
[29] E="Upstream costs per ITN distributed" | F="$" | G="calc" | H="-"
    I:N  =(I24/I16)*I28   <- as written in I29  fmt "$"#,##0.00
        values: I=4.68170067, J=4.19199492, K=4.57909355, L=4.19199492, M=4.64133706, N=3.672746
[31] A="Outputs"
[33] C="Target population"
[34] E="Number of ITNs distributed" | F="#" | G="calc" | H="-"
    I:N  =I19/I29   <- as written in I34  fmt #,##0
        values: I=5529855.671, J=238549.9074, K=2179470.651, L=1164123.548, M=9867846.142, N=2657412.192
[35] E="People in the population per ITN distributed"
    F:N  =Inputs!F21   <- as written in F35
        values: F=#, G=input, H=1.8, I=-, J=-, K=-, L=-, M=-, N=-
[36] E="People in the target population" | F="#" | G="calc" | H="-"
    I:N  =I34*$H35   <- as written in I36  fmt #,##0
        values: I=9953740.208, J=429389.8333, K=3923047.172, L=2095422.387, M=17762123.06, N=4783341.946
[38] C="ITN usage"
[39] E="Proportion of distributed ITNs that are used"
    F:N  =Inputs!F24   <- as written in F39
        values: F=%, G=input, H=-, I=0.68011, J=0.75403, K=0.75403, L=0.75403, M=0.72508, N=0.7
[40] E="People sleeping under each used ITN" | G="input"
    F,H:N  =Inputs!F25   <- as written in F40
        values: F=#, H=-, I=1.738, J=1.8492, K=1.8492, L=1.8492, M=1.7129, N=1.77
[41] E="People sleeping under distributed ITNs immediately following a distribution" | F="#" | G="calc" | H="-"
    I:N  =I34*I39*I40   <- as written in I41  fmt #,##0
        values: I=6536461.824, J=332622.6063, K=3038949.863, L=1623198.319, M=12255761.61, N=3292533.706
[42] E="Proportion of target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I41/I36   <- as written in I42  fmt 0%
        values: I=0.6566839889, J=0.7746401533, K=0.7746401533, L=0.7746401533, M=0.6899941844, N=0.6883333333
[43] E="Adjustment for higher ITN use among people under age 5"
    F:N  =Inputs!F26   <- as written in F43
        values: F=%, G=input, H=0.12381, I=-, J=-, K=-, L=-, M=-, N=-
[44] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I42*(1+$H43)   <- as written in I44  fmt 0%
        values: I=0.7379880336, J=0.8705483507, K=0.8705483507, L=0.8705483507, M=0.7754223644, N=0.7735558833
[46] C="Age distribution of population"
[47] E="Total population"
    F:N  =Inputs!F29   <- as written in F47
        values: F=#, G=input, H=-, I=17749358.63, J=90017763.66, K=90017763.66, L=90017763.66, M=67057582, N=19515270.82
[48] E="Population under age 5"
    F:N  =Inputs!F30   <- as written in F48
        values: F=#, G=input, H=-, I=3635515.155, J=13560740.34, K=13560740.34, L=13560740.34, M=11038555, N=2925037.659
[49] E="Population age 5-14"
    F:N  =Inputs!F31   <- as written in F49
        values: F=#, G=input, H=-, I=5379381.701, J=24438179.15, K=24438179.15, L=24438179.15, M=18926020, N=5346519.649
[50] E="Proportion of population under age 5" | F="#" | G="calc" | H="-"
    I:N  =I48/I47   <- as written in I50  fmt 0%
        values: I=0.2048251563, J=0.1506451592, K=0.1506451592, L=0.1506451592, M=0.1646130784, N=0.1498845538
[51] E="Proportion of population age 5-14" | F="#" | G="calc" | H="-"
    I:N  =I49/I47   <- as written in I51  fmt 0%
        values: I=0.303074709, J=0.2714817404, K=0.2714817404, L=0.2714817404, M=0.2822353481, N=0.2739659469
[52] E="Proportion of population over age 14" | F="#" | G="calc" | H="-"
    I:N  =1-SUM(I50:I51)   <- as written in I52  fmt 0%
        values: I=0.4921001347, J=0.5778731004, K=0.5778731004, L=0.5778731004, M=0.5531515735, N=0.5761494993
[54] C="Age breakdown of target population"
[55] E="People under age 5 in the target population" | F="#" | G="calc" | H="-"
    I:N  =I$36*I50   <- as written in I55  fmt #,##0
        values: I=2038776.394, J=64685.4998, K=590988.0657, L=315665.239, M=2923877.754, N=716949.0733
[56] E="People age 5-14 in the target population" | F="#" | G="calc" | H="-"
    I:N  =I$36*I51   <- as written in I56  fmt #,##0
        values: I=3016726.917, J=116571.4993, K=1065035.674, L=568868.9165, M=5013098.984, N=1310472.806
[57] E="People over age 14 in the target population" | F="#" | G="calc" | H="-"
    I:N  =I$36*I52   <- as written in I57  fmt #,##0
        values: I=4898236.897, J=248132.8343, K=2267023.432, L=1210888.231, M=9825146.317, N=2755920.067
[59] C="Effective coverage for people under age 5"
[60] D="In the absence of a distribution"
[61] G="supp"
    E:F,H:N  =Coverage!E71   <- as written in E61
        values: E=Effective ITN coverage rate among people…, F=%, H=-, I=0.1829908339, J=0.1818815736, K=0.1818815736, L=0.1818815736, M=0.1545587634, N=0.1888890085
[62] E="Adjustment for ITNs from routine channels disproportionally covering very young children"
    F:N  =Inputs!F34   <- as written in F62
        values: F=%, G=input, H=-, I=-0.099322, J=-0.205166, K=-0.205166, L=-0.205166, M=-0.144614, N=-0.204316
[63] E="Adjustment for the effect of the grant being to speed up campaigns"
    F:N  =Inputs!F35   <- as written in F63
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=-0.3366667, N=0
[64] D="1st year following a distribution"
[65] E="Effective ITN coverage rate among people under age 5 in the 1st year following a distribution" | G="supp"
    F,H:N  =Coverage!F80   <- as written in F65  fmt 0%
        values: F=%, H=-, I=0.6379248245, J=0.7219310328, K=0.7219310328, L=0.7219310328, M=0.6772052788, N=0.6625681941
[66] E="Increase in effective coverage achieved for people under age 5 in the 1st year following a distribution" | F="ppt" | G="calc" | H="-"
    I:N  =(I65-I61)*(1+I62)*(1+I63)   <- as written in I66  fmt 0%
        values: I=0.4097490368, J=0.4292496718, K=0.4292496718, L=0.4292496718, M=0.2965527782, N=0.3768989492
[67] D="2nd year following a distribution"
[68] E="Effective ITN coverage rate among people under age 5 in the 2nd year following a distribution" | G="supp"
    F,H:N  =Coverage!F85   <- as written in F68
        values: F=%, H=-, I=0.4477964963, J=0.4617436394, K=0.4617436394, L=0.4617436394, M=0.5033458871, N=0.4644166147
[69] E="Increase in effective coverage achieved for people under age 5 in the 2nd year following the distribution" | F="ppt" | G="calc" | H="-"
    I:N  =(I68-I61)*(1+I62)*(1+I63)   <- as written in I69  fmt 0%
        values: I=0.2385046344, J=0.2224438852, K=0.2224438852, L=0.2224438852, M=0.197903913, N=0.2192329078
[70] D="3rd year following a distribution"
[71] E="Effective ITN coverage rate among people under age 5 in the 3rd year following a distribution" | G="supp"
    F,H:N  =Coverage!F90   <- as written in F71  fmt 0%
        values: F=%, H=-, I=0.3088728401, J=0.2988565301, K=0.2988565301, L=0.2988565301, M=0.3520710734, N=0.3196574538
[72] E="Increase in effective coverage achieved for people under age 5 in the 3rd year following the distribution" | F="ppt" | G="calc" | H="-"
    I:N  =(I71-I61)*(1+I62)*(1+I63)   <- as written in I72  fmt 0%
        values: I=0.1133791536, J=0.09297567258, K=0.09297567258, L=0.09297567258, M=0.1120696734, N=0.1040503597
[74] A="Outcomes"
[76] C="Mortality reduction among people under age 5"
[77] E="Reduction in malaria incidence for children under age 5 receiving nets found in the Pryce et al. 2018 meta-analysis"
    F:N  =Inputs!F160   <- as written in F77
        values: F=%, G=input, H=0.45, I=-, J=-, K=-, L=-, M=-, N=-
[78] E="Difference in effective coverage between the treatment groups and the control groups of the Pryce et al. 2018 meta-analysis trials" | G="supp"
    F,H:N  =Coverage!F18   <- as written in F78
        values: F=ppt, H=0.5936706928, I=-, J=-, K=-, L=-, M=-, N=-
[79] E="Implied reduction in malaria incidence for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:N="-"
    H  =H77/H78   <- as written in H79  fmt 0%
        values: H=0.7579959824
[80] E="Internal validity adjustment"
    F:N  =Inputs!F161   <- as written in F80
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-
[81] E="External validity adjustment"
    F:N  =Inputs!F162   <- as written in F81
        values: F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-
[82] E="Expected reduction in malaria incidence for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:N="-"
    H  =H79*(1+H80)*(1+H81)   <- as written in H82  fmt 0%
        values: H=0.6840913741
[83] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | G="input"
    F,H:N  =Inputs!F163   <- as written in F83
        values: F=%, H=1, I=-, J=-, K=-, L=-, M=-, N=-
[84] E="Expected reduction in malaria mortality for people under age 5 with full effective ITN coverage" | F="%" | G="calc" | I:N="-"
    H  =H82*H83   <- as written in H84  fmt 0%
        values: H=0.6840913741
[85] D="1st year following a distribution"
[86] G="feed"
    E:F,H:N  =E66   <- as written in E86
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.4097490368, J=0.4292496718, K=0.4292496718, L=0.4292496718, M=0.2965527782, N=0.3768989492
[87] E="Insecticide resistance adjustment for distributed ITNs in the 1st year following a distribution"
    F:N  ='Insecticide resistance'!F72   <- as written in F87
        values: F=%, G=calc, H=-, I=-0.1538284798, J=-0.03718779873, K=-0.03718779873, L=-0.03718779873, M=-0.05166535624, N=0
[88] E="Expected reduction in malaria mortality for people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =$H$84*I86*(1+I87)   <- as written in I88  fmt 0%
        values: I=0.2371867693, J=0.2827259496, K=0.2827259496, L=0.2827259496, M=0.1923878882, N=0.25783332
[89] D="2nd year following a distribution"
[90] G="feed"
    E:F,H:N  =E69   <- as written in E90
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.2385046344, J=0.2224438852, K=0.2224438852, L=0.2224438852, M=0.197903913, N=0.2192329078
[91] E="Insecticide resistance adjustment for distributed ITNs in the 2nd year following a distribution"
    F:N  ='Insecticide resistance'!F73   <- as written in F91
        values: F=%, G=calc, H=-, I=-0.1781613489, J=-0.1095146913, K=-0.1095146913, L=-0.1095146913, M=-0.05967237381, N=-0.06365788146
[92] E="Expected reduction in malaria mortality for people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =$H$84*I90*(1+I91)   <- as written in I92  fmt 0%
        values: I=0.1340903421, J=0.1355068797, K=0.1355068797, L=0.1355068797, M=0.1273056537, N=0.1404282287
[93] D="3rd year following a distribution"
[94] G="feed"
    E:F,H:N  =E72   <- as written in E94
        values: E=Increase in effective coverage achieved …, F=ppt, H=-, I=0.1133791536, J=0.09297567258, K=0.09297567258, L=0.09297567258, M=0.1120696734, N=0.1040503597
[95] E="Insecticide resistance adjustment for distributed ITNs in the 3rd year following a distribution"
    F:N  ='Insecticide resistance'!F74   <- as written in F95
        values: F=%, G=calc, H=-, I=-0.1926207562, J=-0.1704848845, K=-0.1704848845, L=-0.1704848845, M=-0.06580938038, N=-0.1180028443
[96] E="Expected reduction in malaria mortality for people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =$H$84*I94*(1+I95)   <- as written in I96  fmt 0%
        values: I=0.06262170747, J=0.05276035963, K=0.05276035963, L=0.05276035963, M=0.07162056168, N=0.06278051654
[97] D="Mortalities averted among people under age 5"
[98] E="Annual malaria mortality rate among 1-59-month-olds" | G="supp"
    F,H:N  ='Malaria mortality'!F27   <- as written in F98
        values: F=%, H=-, I=0.00263528145, J=0.002229546676, K=0.004695796891, L=0.002458446801, M=0.003678559804, N=0.0009635024768
[99] E="Indirect malaria deaths per direct malaria death"
    F:N  =Inputs!F164   <- as written in F99
        values: F=#, G=input, H=-, I=0.75401, J=0.55741, K=0.55741, L=0.55741, M=0.63857, N=0.73408
[100] E="Total malaria-attributable mortality rate among 1-59-month-olds (including direct and indirect malaria deaths)" | F="%" | G="calc" | H="-"
    I:N  =I98*(1+I99)   <- as written in I100  fmt 0.00%
        values: I=0.004622310016, J=0.003472318289, K=0.007313281035, L=0.003828809633, M=0.006027577737, N=0.001670790375
[101] G="supp"
    E:F,H:N  ='Malaria mortality'!E41   <- as written in E101
        values: E=Malaria-attributable mortality reduction…, F=ppt, H=-, I=0.00078075, J=0, K=0, L=0, M=0.0007859917935, N=0
[102] E="Total malaria-attributable mortality rate among 1-59-month-olds (adjusted for SMC)" | F="%" | G="calc" | H="-"
    I:N  =I100-I101   <- as written in I102  fmt 0.00%
        values: I=0.003841560016, J=0.003472318289, K=0.007313281035, L=0.003828809633, M=0.005241585944, N=0.001670790375
[103] E="Adjustment for malaria-attributable mortality averted by malaria vaccines"
    F:N  =Inputs!F165   <- as written in F103
        values: F=%, G=input, H=-, I=-0.024504, J=-0.107855, K=-0.107855, L=-0.107855, M=-0.107855, N=0
[104] E="Total malaria-attributable mortality rate among 1-59-month-olds (adjusted for SMC and vaccines)" | F="%" | G="calc" | H="-"
    I:N  =I102*(1+I103)   <- as written in I104  fmt 0.00%
        values: I=0.00374742643, J=0.003097811399, K=0.006524507109, L=0.00341585337, M=0.004676254692, N=0.001670790375
[105] E="Baseline proportion of people under age 5 represented by GBD burden estimates sleeping under nets"
    F:N  =Inputs!F166   <- as written in F105
        values: F=%, G=input, H=-, I=0.44971, J=0.67518, K=0.67518, L=0.67518, M=0.50267, N=0.53928
[106] E="Expected reduction in malaria-attributable mortality among the population represented by GBD burden estimates as a result of ITN use" | F="%" | G="calc" | H="-"
    I:N  =$H84*(1+AVERAGE('Insecticide resistance'!I47,'Insecticide resistance'!I48,'Insecticide resistance'!I49))*I105   <- as written in I106  fmt 0%
        values: I=0.2007953383, J=0.4130501368, K=0.4130501368, L=0.4130501368, M=0.3137131326, N=0.3465775652
[107] E="Total malaria-attributable mortality rate among 1-59-month-olds in the absence of ITNs" | F="%" | G="calc" | H="-"
    I:N  =I104/(1-I106)   <- as written in I107  fmt 0.00%
        values: I=0.004688944659, J=0.005277812627, K=0.01111595303, L=0.005819668057, M=0.006813848427, N=0.002556983486
[108] E="Expected annual malaria deaths among people under age 5 in the target population in the absence of an ITN distribution" | F="#" | G="calc" | H="-"
    I:N  =I55*I107   <- as written in I108  fmt #,##0
        values: I=9559.709682, J=341.3979476, K=6569.395578, L=1837.066908, M=19922.85984, N=1833.226941
[109] E="Expected annual reduction in malaria mortality for people under age 5 in the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:N  =AVERAGE(I88,I92,I96)   <- as written in I109  fmt 0%
        values: I=0.1446329397, J=0.1569977296, K=0.1569977296, L=0.1569977296, M=0.1304380345, N=0.1536806884
[110] E="Total deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I:N  =I108*I109*3   <- as written in I110  fmt #,##0
        values: I=4147.946741, J=160.796108, K=3094.140573, L=865.2460012, M=7796.096036, N=845.1947348
[112] C="Mortality reduction among people age 5 and older"
[113] E="Malaria deaths among people age 5 and older per malaria death among people under age 5" | G="supp"
    F,H:N  ='Malaria mortality'!F53   <- as written in F113  fmt #,##0.00
        values: F=#, H=-, I=0.5650218305, J=0.4217230758, K=0.4217230758, L=0.4217230758, M=0.6529172579, N=0.7811187398
[114] E="Relative efficacy of ITNs for reducing mortality of people age 5 and older"
    F:N  =Inputs!F169   <- as written in F114
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-
[115] E="Total deaths averted among people age 5 and older" | F="#" | G="calc" | H="-"
    I:N  =I110*I113*$H114   <- as written in I115  fmt 0
        values: I=2343.68046, J=67.81142925, K=1304.870479, L=364.8942049, M=5090.205646, N=660.1974461
[117] C="Malaria incidence reduction among people under age 15"
[118] E="Malaria incidence among people under age 5"
    F:N  =Inputs!F172   <- as written in F118
        values: F=per 100k, G=input, H=-, I=22099.69987, J=83305.67948, K=83305.67948, L=83305.67948, M=80815.34, N=43799.87333
[119] E="Malaria incidence among people age 5 to 14"
    F:N  =Inputs!F173   <- as written in F119
        values: F=per 100k, G=input, H=-, I=22099.69987, J=34167.68785, K=34167.68785, L=34167.68785, M=34001.63, N=19439.57051
[120] E="Expected reduction in malaria incidence among the population represented by GBD burden estimates as a result of ITN use" | F="%" | G="calc" | H="-"
    I:N  =I106/$H83   <- as written in I120  fmt 0%
        values: I=0.2007953383, J=0.4130501368, K=0.4130501368, L=0.4130501368, M=0.3137131326, N=0.3465775652
[121] E="Adjustment for malaria incidence in targeted subnational areas (DRC)"
    F:N  =Inputs!F174   <- as written in F121
        values: F=%, G=input, H=-, I=0, J=-0.25, K=-0.25, L=-0.25, M=0, N=0
[122] E="Malaria incidence among people under age 5 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I118/100000)/(1-I$120)*(1+I$121)   <- as written in I122  fmt 0%
        values: I=0.2765211582, J=1.064473536, K=1.064473536, L=1.064473536, M=1.17757375, N=0.6703148071
[123] E="Malaria incidence among people age 5 to 14 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:N  =(I119/100000)/(1-I$120)*(1+I$121)   <- as written in I123  fmt 0%
        values: I=0.2765211582, J=0.4365920753, K=0.4365920753, L=0.4365920753, M=0.4954434015, N=0.2975038731
[124] E="Expected annual malaria cases among people under age 5 in the target population in the absence of a distribution" | F="#" | G="calc" | H="-"
    I:N  =I55*I122   <- as written in I124  fmt #,##0
        values: I=563764.8097, J=68856.00266, K=629091.1557, L=336017.293, M=3443081.691, N=480581.5798
[125] E="Expected annual malaria cases among peopleage 5-14 in the target population in the absence of a distribution" | F="#" | G="calc" | H="-"
    I:N  =I56*I123   <- as written in I125  fmt #,##0
        values: I=834188.821, J=50894.19279, K=464986.1352, L=248363.6608, M=2483706.813, N=389870.7352
[126] E="Reduction in malaria incidence among people under age 5" | F="%" | G="calc" | H="-"
    I:N  =AVERAGE(I$88,I$92,I$96)/$H83   <- as written in I126  fmt 0%
        values: I=0.1446329397, J=0.1569977296, K=0.1569977296, L=0.1569977296, M=0.1304380345, N=0.1536806884
[127] E="Reduction in malaria incidence among people age 5 to 14" | F="%" | G="calc" | H="-"
    I:N  =AVERAGE(I$88,I$92,I$96)/$H83*$H114   <- as written in I127  fmt 0%
        values: I=0.1446329397, J=0.1569977296, K=0.1569977296, L=0.1569977296, M=0.1304380345, N=0.1536806884
[128] E="Malaria cases averted among people under age 5 in the 3-year period following a distribution" | F="#" | G="calc" | H="-"
    I:N  =I124*I$126*3   <- as written in I128  fmt #,##0
        values: I=244616.8851, J=32430.70827, K=296297.6495, L=158261.8564, M=1347326.425, N=221568.3241
[129] E="Malaria cases averted among people age 5 to 14 in the 3-year period following a distribution" | F="#" | G="calc" | H="-"
    I:N  =I125*I$127*3   <- as written in I129  fmt #,##0
        values: I=361953.5442, J=23970.81816, K=219005.3026, L=116977.5926, M=971909.5047, N=179746.8089
[131] C="Long-term income increases for people under age 15"
[132] E="Increase in annual income per malaria case averted among people under age 15"
    F:N  =Inputs!F177   <- as written in F132
        values: F=%, G=input, H=0.0058088, I=-, J=-, K=-, L=-, M=-, N=-
[133] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:N="-"
    H  =(ln(1+H132)-ln(1))   <- as written in H133  fmt 0.000
        values: H=0.005791993972
[134] E="Average number of years between nets being distributed and the beginning of long term benefits"
    F:N  =Inputs!F178   <- as written in F134
        values: F=#, G=input, H=10, I=-, J=-, K=-, L=-, M=-, N=-
[135] E="Discount rate for future benefits"
    F:N  =Inputs!F179   <- as written in F135
        values: F=%, G=input, H=0.04, I=-, J=-, K=-, L=-, M=-, N=-
[136] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:N="-"
    H  =H133/(1+H135)^H134   <- as written in H136  fmt 0.000
        values: H=0.003912863593
[137] E="Expected number of years the long-term benefits of receiving nets will last"
    F:N  =Inputs!F180   <- as written in F137
        values: F=#, G=input, H=40, I=-, J=-, K=-, L=-, M=-, N=-
[138] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:N="-"
    H  =pv(H135,H137,-H136,,1)   <- as written in H138  fmt #,##0.00
        values: H=0.08054428131
[139] E="Multiplier for resource sharing within households"
    F:N  =Inputs!F181   <- as written in F139
        values: F=#, G=input, H=2, I=-, J=-, K=-, L=-, M=-, N=-
[140] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:N="-"
    H  =H138*H139   <- as written in H140  fmt 0.00
        values: H=0.1610885626
[141] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:N  =I128*$H140   <- as written in I141  fmt #,##0
        values: I=39404.98242, J=5224.21618, K=47730.16248, L=25494.17496, M=217038.8772, N=35692.12285
[142] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:N  =I129*$H140   <- as written in I142  fmt #,##0
        values: I=58306.57618, J=3861.424642, K=35279.2494, L=18843.75225, M=156563.5051, N=28955.15509
[143] E="Total present value of units of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:N  =SUM(I141:I142)   <- as written in I143  fmt #,##0
        values: I=97711.5586, J=9085.640822, K=83009.41188, L=44337.92721, M=373602.3824, N=64647.27794
[145] A="Value of outcomes"
[147] C="Units of value from mortality reduction among people under age 5"
[148] E="Value assigned to averting a malaria-attributable death of a person under age 5"
    F:N  =Inputs!F186   <- as written in F148
        values: F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-
[149] E="Units of value from under-5 deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:N  =I110*$H148   <- as written in I149  fmt #,##0
        values: I=482209.6762, J=18692.96884, K=359701.9482, L=100587.1146, M=906316.5899, N=98256.10233
[151] C="Units of value from mortality reduction among people age 5 and older"
[152] E="Value assigned to averting a malaria-attributable death of a person age 5 or older"
    F:N  =Inputs!F187   <- as written in F152
        values: F=UoV, G=input, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-
[153] E="Units of value from 5-and-over deaths averted (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:N  =I115*$H152   <- as written in I153  fmt #,##0
        values: I=171537.254, J=4963.213443, K=95505.29718, L=26707.11771, M=372559.2775, N=48320.77535
[155] C="Units of value from long-term income increases for people under age 15"
[156] E="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    F:N  =Inputs!F189   <- as written in F156
        values: F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-, N=-
[157] E="Units of value from long-term income increases (before accounting for leverage and funging)" | F="UoV" | G="calc" | H="-"
    I:N  =I143*$H156   <- as written in I157  fmt #,##0
        values: I=140967.981, J=13107.80896, K=119757.2669, L=63966.10771, M=538994.3043, N=93266.30729
[159] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[161] C="Summary of outcomes"
[162] E="Total deaths averted among people under age 5" | G="feed"
    F,H:N  =F110   <- as written in F162
        values: F=#, H=-, I=4147.946741, J=160.796108, K=3094.140573, L=865.2460012, M=7796.096036, N=845.1947348
[163] E="Total deaths averted among people age 5 and older" | G="feed"
    F,H:N  =F115   <- as written in F163
        values: F=#, H=-, I=2343.68046, J=67.81142925, K=1304.870479, L=364.8942049, M=5090.205646, N=660.1974461
[164] E="Total malaria cases averted among people under age 15" | F="#" | G="calc" | H="-"
    I:N  =SUM(I128:I129)   <- as written in I164  fmt #,##0
        values: I=606570.4294, J=56401.52643, K=515302.9521, L=275239.449, M=2319235.93, N=401315.133
[166] C="Value of individual outcomes"
[167] E="Value assigned to averting a malaria-attributable death of a person under age 5" | G="feed"
    F,H:N  =F148   <- as written in F167
        values: F=UoV, H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-
[168] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | G="feed"
    F,H:N  =F152   <- as written in F168
        values: F=UoV, H=73.1914, I=-, J=-, K=-, L=-, M=-, N=-
[169] E="Value of increased income through averting a case of malaria in a person under age 15" | F="UoV" | G="calc" | I:N="-"
    H  =H140*H156   <- as written in H169  fmt 0.00
        values: H=0.2324016704
[171] C="Total value of outcomes"
[172] E="Units of value from under-5 deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:N  =I162*$H167   <- as written in I172  fmt #,##0
        values: I=482209.6762, J=18692.96884, K=359701.9482, L=100587.1146, M=906316.5899, N=98256.10233
[173] E="Units of value from 5-and-over deaths averted (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:N  =I163*$H168   <- as written in I173  fmt #,##0
        values: I=171537.254, J=4963.213443, K=95505.29718, L=26707.11771, M=372559.2775, N=48320.77535
[174] E="Units of value from long-term income increases (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:N  =I164*$H169   <- as written in I174  fmt #,##0
        values: I=140967.981, J=13107.80896, K=119757.2669, L=63966.10771, M=538994.3043, N=93266.30729
[176] C="Initial cost-effectiveness (before final adjustments)"
[177] E="Total spending contributed by grantee" | G="feed"
    F,H:N  =F19   <- as written in F177
        values: F=$, H=-, I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[178] E="Total units of value from all outcomes (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:N  =SUM(I172:I174)   <- as written in I178  fmt #,##0
        values: I=794714.9113, J=36763.99124, K=574964.5123, L=191260.34, M=1817870.172, N=239843.185
[179] E="Units of value generated per dollar spent (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:N  =I178/I177   <- as written in I179  fmt #,##0.000
        values: I=0.03069685779, J=0.03676399124, K=0.05761167457, L=0.03919269263, M=0.03969148847, N=0.02457409682
[180] E="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program"
    F:N  =Inputs!F194   <- as written in F180
        values: F=UoV, G=input, H=0.0033545, I=-, J=-, K=-, L=-, M=-, N=-
[181] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:N  =I179/$H180   <- as written in I181  fmt 0.0
        values: I=9.150948813, J=10.95960389, K=17.17444465, L=11.68361682, M=11.83231136, N=7.325710783
[183] C="Proportion of impact attributed to different outcomes"
[184] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="calc" | H="-"
    I:N  =I172/I$178   <- as written in I184  fmt 0%
        values: I=0.6067706411, J=0.5084586361, K=0.6256072167, L=0.5259172633, M=0.4985595803, N=0.4096681018
[185] E="Proportion of total units of value attributed to mortality reduction among people over age 5" | F="%" | G="calc" | H="-"
    I:N  =I173/I$178   <- as written in I185  fmt 0%
        values: I=0.2158475343, J=0.1350020298, K=0.1661064207, L=0.1396375104, M=0.204942731, N=0.2014682025
[186] E="Proportion of total units of value attributed to long-term income increases for people under age 15" | F="%" | G="calc" | H="-"
    I:N  =I174/I$178   <- as written in I186  fmt 0%
        values: I=0.1773818246, J=0.3565393341, K=0.2082863626, L=0.3344452264, M=0.2964976887, N=0.3888636957
[188] C="Cost per life saved (before final adjustments)"
[189] E="Total spending contributed by grantee" | G="feed"
    F,H:N  =F19   <- as written in F189
        values: F=$, H=-, I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[190] E="Total lives saved (before final adjustments)" | F="#" | G="calc" | H="-"
    I:N  =SUM(I162:I163)   <- as written in I190  fmt #,##0
        values: I=6491.627201, J=228.6075373, K=4399.011052, L=1230.140206, M=12886.30168, N=1505.392181
[191] E="Cost per life saved (before final adjustments)" | F="$" | G="calc" | H="-"
    I:N  =I189/I190   <- as written in I191  fmt "$"#,##0
        values: I=3988.08006, J=4374.308966, K=2268.691732, L=3967.027478, M=3554.161708, N=6483.360366
[193] A="Adjustments"
[195] C="Supplemental grantee-level adjustments"
[196] D="Risk of wastage"
[197] E="Double treatment"
    F:N  =Inputs!F200   <- as written in F197
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[198] E="Ineffective goods"
    F:N  =Inputs!F201   <- as written in F198
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[199] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately"
    F:N  =Inputs!F202   <- as written in F199
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[200] D="Quality of monitoring and evaluation"
[201] E="Incomplete or unrepresentative monitoring results"
    F:N  =Inputs!F204   <- as written in F201
        values: F=%, G=input, H=-, I=-0.02, J=-0.1, K=-0.1, L=-0.1, M=-0.02, N=-0.02
[202] E="Biased monitoring results"
    F:N  =Inputs!F205   <- as written in F202
        values: F=%, G=input, H=-, I=-0.02, J=-0.1, K=-0.1, L=-0.1, M=-0.02, N=-0.02
[203] D="Confidence in funds being used for intended purpose"
[204] E="Change of priorities"
    F:N  =Inputs!F207   <- as written in F204
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[205] E="Non-funding bottlenecks"
    F:N  =Inputs!F208   <- as written in F205
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[206] E="Within-org fungibility"
    F:N  =Inputs!F209   <- as written in F206
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[208] D="Total supplemental grantee-level adjustment" | F="%" | G="calc" | H="-"
    I:N  =SUM($H197:$H206,I197:I206)   <- as written in I208  fmt 0%
        values: I=-0.04, J=-0.2, K=-0.2, L=-0.2, M=-0.04, N=-0.04
[210] C="Supplemental intervention-level adjustments"
[211] D="Adjustments not affecting cost per life saved"
[212] E="Malaria morbidity"
    F:N  =Inputs!F212   <- as written in F212
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-
[213] E="Short-term anemia effects"
    F:N  =Inputs!F213   <- as written in F213
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-
[214] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    F:N  =Inputs!F214   <- as written in F214
        values: F=%, G=input, H=0.02, I=-, J=-, K=-, L=-, M=-, N=-
[215] E="Prevention of stillbirths"
    F:N  =Inputs!F215   <- as written in F215
        values: F=%, G=input, H=0.09, I=-, J=-, K=-, L=-, M=-, N=-
[216] E="Investment of income increases"
    F:N  =Inputs!F216   <- as written in F216
        values: F=%, G=input, H=0.025, I=-, J=-, K=-, L=-, M=-, N=-
[217] E="Treatment costs averted from prevention"
    F:N  =Inputs!F217   <- as written in F217
        values: F=%, G=input, H=0.2, I=-, J=-, K=-, L=-, M=-, N=-
[218] D="Adjustments affecting cost per life saved"
[219] E="Rebound effects / decreased immunity development"
    F:N  =Inputs!F218   <- as written in F219
        values: F=%, G=input, H=-0.04, I=-, J=-, K=-, L=-, M=-, N=-
[220] E="Subnational adjustments"
    F:N  =Inputs!F219   <- as written in F220
        values: F=%, G=input, H=0.024, I=-, J=-, K=-, L=-, M=-, N=-
[221] E="Marginal funding going to lower priority areas"
    F:N  =Inputs!F220   <- as written in F221
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0
[222] E="Mosquito insecticide resistance in trials underlying our estimates"
    F:N  =Inputs!F221   <- as written in F222
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-
[223] E="Differences in mosquito species"
    F:N  =Inputs!F222   <- as written in F223
        values: F=%, G=input, H=-0.02, I=-, J=-, K=-, L=-, M=-, N=-
[225] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | H="-"
    I:N  =SUM($H212:$H224,I212:I224)   <- as written in I225  fmt 0%
        values: I=0.529, J=0.529, K=0.529, L=0.529, M=0.529, N=0.529
[227] C="Leverage and funging adjustment"
[228] E="Adjustment for the possibility of crowding funding into the program (leverage)" | G="supp"
    F,H:N  =LeverageFunging!F111   <- as written in F228
        values: F=%, H=-, I=-0.00374512059, J=-0.005672389854, K=-0.003619747082, L=-0.005320881954, M=-0.002787993216, N=-0.005074614822
[229] E="Adjustment for the possibility of crowding funding out of the program (funging)" | G="supp"
    F,H:N  =LeverageFunging!F112   <- as written in F229
        values: F=%, H=-, I=-0.1643716207, J=-0.09852202095, K=-0.1171501309, L=-0.1017120197, M=-0.1470209401, N=-0.1430368753
[231] D="Overall adjustment for leverage and funging" | F="%" | G="calc"
    H  =LeverageFunging!H113   <- as written in H231  (pattern 1 of 2 in this row)
        values: H=-
    I:N  =SUM(I228:I229)   <- as written in I231  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.1681167413, J=-0.1041944108, K=-0.1207698779, L=-0.1070329016, M=-0.1498089333, N=-0.1481114901
[233] A="Cost-effectiveness (after final adustments)"
[235] C="Cost-effectiveness after all adjustments"
[236] E="Total value generated by grantee spending after adjusting for leverage and funging" | G="supp"
    F,H  =LeverageFunging!F108   <- as written in F236  (pattern 1 of 2 in this row)
        values: F=UOV, H=-
    I:N  =I178*(1+I208)*(1+I225)*(1+I231)   <- as written in I236  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=970403.7466, J=40284.12123, K=618359.5479, L=208909.3383, M=2268601.001, N=299908.5601
[237] E="Total spending contributed by grantee" | G="feed"
    F,H:N  =F19   <- as written in F237
        values: F=$, H=-, I=25889129, J=1000000, K=9980000, L=4880000, M=45800000, N=9760000
[238] E="Units of value generated per philanthropic dollar spent, after accounting for all adjustments" | F="UoV" | G="calc" | H="-"
    I:N  =I236/I237   <- as written in I238  fmt #,##0.000
        values: I=0.03748305888, J=0.04028412123, K=0.06195987454, L=0.04280929063, M=0.04953277296, N=0.03072833608
[239] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" | F="xcash" | G="calc" | H="-"
    I:N  =I238/$H180   <- as written in I239  fmt #,##0.0
        values: I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[241] A="Counterfactual impact"
[243] C="Adjustments affecting program outputs (nets distributed, people covered)"
[244] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:N  =F208   <- as written in F244
        values: F=%, H=-, I=-0.04, J=-0.2, K=-0.2, L=-0.2, M=-0.04, N=-0.04
[245] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:N  =LeverageFunging!F116   <- as written in F245
        values: F=%, H=-, I=-0.1681167413, J=-0.1041944108, K=-0.1207698779, L=-0.1070329016, M=-0.1498089333, N=-0.1481114901
[246] D="Overall adjustment for program outputs" | F="%" | G="calc" | H="-"
    I:N  =((1+I244)*(1+I245))-1   <- as written in I246  fmt 0%
        values: I=-0.2013920716, J=-0.2833555286, K=-0.2966159023, L=-0.2856263213, M=-0.183816576, N=-0.1821870305
[248] C="Adjustments affecting program outcomes (lives saved)"
[249] E="Total supplemental grantee-level adjustment" | G="feed"
    F,H:N  =F208   <- as written in F249
        values: F=%, H=-, I=-0.04, J=-0.2, K=-0.2, L=-0.2, M=-0.04, N=-0.04
[250] E="Total supplemental intervention-level adjustment affecting lives saved" | F="%" | G="calc" | H="-"
    I:N  =SUM($H219:$H224,I219:I224)   <- as written in I250  fmt 0%
        values: I=0.014, J=0.014, K=0.014, L=0.014, M=0.014, N=0.014
[251] E="Leverage and funging adjustment for counterfactual impact estimates" | G="supp"
    F,H:N  =LeverageFunging!F116   <- as written in F251
        values: F=%, H=-, I=-0.1681167413, J=-0.1041944108, K=-0.1207698779, L=-0.1070329016, M=-0.1498089333, N=-0.1481114901
[252] D="Overall adjustment for program outcomes" | F="%" | G="calc" | H="-"
    I:N  =((1+I249)*(1+I250)*(1+I251))-1   <- as written in I252  fmt 0%
        values: I=-0.1902115606, J=-0.273322506, K=-0.286768525, L=-0.2756250898, M=-0.172390008, N=-0.170737649
[254] C="Counterfactual program outputs"
[255] E="Total nets distributed that wouldn't have been distributed otherwise" | F="#" | G="calc" | H="-"
    I:N  =I34*(1+I$246)   <- as written in I255  fmt #,##0
        values: I=4416186.582, J=170955.4723, K=1533004.997, L=831619.2216, M=8053972.452, N=2173266.156
[256] E="Cost per net counterfactually distributed" | F="$" | G="calc" | H="-"
    I:N  =I19/I255   <- as written in I256  fmt "$"#,##0.00
        values: I=5.862326811, J=5.849476397, K=6.510089673, L=5.868070234, M=5.686634797, N=4.49093636
[258] C="Counterfactual program outcomes"
[259] E="Total lives saved that wouldn't have been saved otherwise" | F="#" | G="calc" | H="-"
    I:N  =I190*(1+I$252)   <- as written in I259  fmt #,##0
        values: I=5256.84466, J=166.1239523, K=3137.513141, L=891.0827014, M=10664.83203, N=1248.365059
[260] E="Cost per life counterfactually saved" [note] | F="$" | G="calc" | H="-"
    I:N  =I19/I259   <- as written in I260  fmt "$"#,##0
        values: I=4924.84193, J=6019.601546, K=3180.863171, L=5476.483824, M=4294.488639, N=7818.22587
```
