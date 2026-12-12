# New Incentives

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Conditional cash transfers to increase infant vaccination in Nigeria - New Incentives" | B="Adamawa" | C="Bauchi" | D="Bayelsa" | E="Benue" | F="Ebonyi" | G="Gombe" | H="Jigawa" | I="Kaduna" | J="Kano" | K="Katsina" | L="Kebbi" | M="Kogi" | N="Kwara" | O="Nasarawa" | P="Niger" | Q="Ogun" | R="Plateau" | S="Sokoto" | T="Taraba" | U="Zamfara"
[3] A="Increase in vaccination rates due to New Incentives"
[5] A="Unadjusted increase in vaccination rates due to New Incentives (in percentage points)" [note]
    B:U  entered values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17, G=0.17, H=0.17, I=0.17, J=0.17, K=0.17, L=0.17, M=0.17, N=0.17, O=0.17, P=0.17, Q=0.17, R=0.17, S=0.17, T=0.17, U=0.17  fmt 0%
[7] A="Adjustment for self-reporting bias in the randomized controlled trial (RCT) of New Incentives' program" [note]
[8] A="Percent of infants who receive BCG vaccine who scar in control group" [note]
    B:U  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9  fmt 0%
[9] A="Percent of infants who receive BCG vaccine who scar in treatment group" [note]
    B:U  entered values: B=0.97, C=0.97, D=0.97, E=0.97, F=0.97, G=0.97, H=0.97, I=0.97, J=0.97, K=0.97, L=0.97, M=0.97, N=0.97, O=0.97, P=0.97, Q=0.97, R=0.97, S=0.97, T=0.97, U=0.97  fmt 0%
[10] A="Percent of infants in trial who scar who have scar detected" [note]
    B:U  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9  fmt 0%
[11] A="Percent of infants in trial who are identified as having a scar who do have a scar" [note]
    B:U  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, N=0.95, O=0.95, P=0.95, Q=0.95, R=0.95, S=0.95, T=0.95, U=0.95  fmt 0%
[12] A="Percent of infants in the control group with BCG scars detected" [note]
    B:U  entered values: B=0.41, C=0.41, D=0.41, E=0.41, F=0.41, G=0.41, H=0.41, I=0.41, J=0.41, K=0.41, L=0.41, M=0.41, N=0.41, O=0.41, P=0.41, Q=0.41, R=0.41, S=0.41, T=0.41, U=0.41  fmt 0%
[13] A="Percent of infants in the treatment group with BCG scars detected" [note]
    B:U  =B12+0.22   <- as written in B13  fmt 0%
        values: B=0.63, C=0.63, D=0.63, E=0.63, F=0.63, G=0.63, H=0.63, I=0.63, J=0.63, K=0.63, L=0.63, M=0.63, N=0.63, O=0.63, P=0.63, Q=0.63, R=0.63, S=0.63, T=0.63, U=0.63
[14] A="Estimated percent of infants in the control group who received BCG vaccinations"
    B:U  =(B12*$B$11)/$B8/$B$10   <- as written in B14  fmt 0%
        values: B=0.4808641975, C=0.4808641975, D=0.4808641975, E=0.4808641975, F=0.4808641975, G=0.4808641975, H=0.4808641975, I=0.4808641975, J=0.4808641975, K=0.4808641975, L=0.4808641975, M=0.4808641975, N=0.4808641975, O=0.4808641975, P=0.4808641975, Q=0.4808641975, R=0.4808641975, S=0.4808641975, T=0.4808641975, U=0.4808641975
[15] A="Estimated percent of infants in the treatment group who received BCG vaccinations"
    B:U  =(B13*$B$11)/$B9/$B$10   <- as written in B15  fmt 0%
        values: B=0.6855670103, C=0.6855670103, D=0.6855670103, E=0.6855670103, F=0.6855670103, G=0.6855670103, H=0.6855670103, I=0.6855670103, J=0.6855670103, K=0.6855670103, L=0.6855670103, M=0.6855670103, N=0.6855670103, O=0.6855670103, P=0.6855670103, Q=0.6855670103, R=0.6855670103, S=0.6855670103, T=0.6855670103, U=0.6855670103
[16] A="Estimated true effect size based on BCG scar (in percentage points)"
    B:U  =B15-B14   <- as written in B16  fmt 0%
        values: B=0.2047028128, C=0.2047028128, D=0.2047028128, E=0.2047028128, F=0.2047028128, G=0.2047028128, H=0.2047028128, I=0.2047028128, J=0.2047028128, K=0.2047028128, L=0.2047028128, M=0.2047028128, N=0.2047028128, O=0.2047028128, P=0.2047028128, Q=0.2047028128, R=0.2047028128, S=0.2047028128, T=0.2047028128, U=0.2047028128
[17] A="Adjustment for self-reporting bias"
    B:U  =B16/B5   <- as written in B17  fmt 0.00
        values: B=1.204134193, C=1.204134193, D=1.204134193, E=1.204134193, F=1.204134193, G=1.204134193, H=1.204134193, I=1.204134193, J=1.204134193, K=1.204134193, L=1.204134193, M=1.204134193, N=1.204134193, O=1.204134193, P=1.204134193, Q=1.204134193, R=1.204134193, S=1.204134193, T=1.204134193, U=1.204134193
[19] A="Adjustment for vaccines with multiple doses" [note]
[20] A="Percent of all vaccine-preventable deaths from diseases targeted by PCV vaccine (three doses)" [note]
    B:U  entered values: B=0.5323604, C=0.4410307, D=0.4413452, E=0.5048843, F=0.5275189, G=0.4676878, H=0.4257586, I=0.5019682, J=0.4468785, K=0.4063616, L=0.4126018, M=0.4661278, N=0.361194, O=0.5106928, P=0.4725906, Q=0.4555433, R=0.5013716, S=0.3983482, T=0.5096398, U=0.3618136  fmt 0%
[21] A="Percent of all vaccine-preventable deaths from diseases targeted by DTP vaccine (three doses)" [note]
    B:U  entered values: B=0.1612091, C=0.1635525, D=0.2499585, E=0.1956711, F=0.1585247, G=0.1908996, H=0.1498566, I=0.2093272, J=0.1411726, K=0.1749989, L=0.1997157, M=0.2268817, N=0.2728707, O=0.1797355, P=0.193242, Q=0.2249691, R=0.2049499, S=0.1859919, T=0.1597514, U=0.2081372  fmt 0%
[22] A="Percent of all vaccine-preventable deaths from diseases targeted by HiB vaccine (three doses)" [note]
    B:U  entered values: B=0.0410984, C=0.0295976, D=0.0390226, E=0.0432791, F=0.0503882, G=0.033132, H=0.0276019, I=0.0357296, J=0.0298878, K=0.0269446, L=0.0262692, M=0.0401128, N=0.032774, O=0.0409425, P=0.0318215, Q=0.0458346, R=0.0441998, S=0.0249236, T=0.0351643, U=0.0236418  fmt 0%
[23] A="Percent of all vaccine-preventable deaths from diseases targeted by measles vaccine (one dose)" [note]
    B:U  entered values: B=0.0319288, C=0.0494832, D=0.0351965, E=0.0380654, F=0.0280425, G=0.0423269, H=0.0444999, I=0.0325444, J=0.0321926, K=0.0524586, L=0.0506381, M=0.0331886, N=0.0387997, O=0.0287588, P=0.0389639, Q=0.0295786, R=0.0346767, S=0.0426733, T=0.0271238, U=0.0504946  fmt 0%
[24] A="Percent of all vaccine-preventable deaths from diseases targeted by BCG vaccine (one dose)" [note]
    B:U  entered values: B=0.0936041, C=0.0637274, D=0.1012364, E=0.1045565, F=0.1297017, G=0.0745292, H=0.0645351, I=0.0783285, J=0.0614967, K=0.0632755, L=0.0602834, M=0.0971759, N=0.0896146, O=0.0946383, P=0.0707366, Q=0.1316109, R=0.1106634, S=0.0570612, T=0.0744279, U=0.0601198  fmt 0%
[25] A="Percent of all vaccine-preventable deaths from diseases targeted by rotavirus vaccine (two doses)" [note]
    B:U  entered values: B=0.1397992, C=0.2526085, D=0.1332408, E=0.1135435, F=0.1058241, G=0.1914245, H=0.287748, I=0.142102, J=0.2883718, K=0.2759608, L=0.2504918, M=0.1365132, N=0.204747, O=0.1452322, P=0.1926454, Q=0.1124634, R=0.1041386, S=0.2910017, T=0.1938927, U=0.295793  fmt 0%
[26] A="Adjustment for vaccines with three doses" [note]
    B:U  entered values: B=1.1714, C=1.1714, D=1.1714, E=1.1714, F=1.1714, G=1.1714, H=1.1714, I=1.1714, J=1.1714, K=1.1714, L=1.1714, M=1.1714, N=1.1714, O=1.1714, P=1.1714, Q=1.1714, R=1.1714, S=1.1714, T=1.1714, U=1.1714  fmt 0.00
[27] A="Adjustment for vaccines with two doses" [note]
    B:U  entered values: B=1.0929, C=1.0929, D=1.0929, E=1.0929, F=1.0929, G=1.0929, H=1.0929, I=1.0929, J=1.0929, K=1.0929, L=1.0929, M=1.0929, N=1.0929, O=1.0929, P=1.0929, Q=1.0929, R=1.0929, S=1.0929, T=1.0929, U=1.0929  fmt 0.00
[28] A="Overall adjustment for vaccines with multiple doses" [note]
    B:U  =sumproduct(B20:B25,{B26;B26;B26;1;1;B27})   <- as written in B28  fmt 0.00
        values: B=1.138909424, C=1.132165819, D=1.137555998, E=1.138041324, F=1.136055569, G=1.136344041, H=1.1301233, I=1.141241261, J=1.132704468, K=1.129900252, L=1.132724449, M=1.138339239, N=1.133317149, O=1.138849127, P=1.13747467, Q=1.134943626, R=1.138313827, S=1.131461756, T=1.138773345, U=1.129220941
[30] A="Adjustment toward skeptical prior" [note]
[31] A="Prior estimate of percentage point increase in vaccination rates (based on literature review)" [note]
    B:U  entered values: B=0.16, C=0.16, D=0.16, E=0.16, F=0.16, G=0.16, H=0.16, I=0.16, J=0.16, K=0.16, L=0.16, M=0.16, N=0.16, O=0.16, P=0.16, Q=0.16, R=0.16, S=0.16, T=0.16, U=0.16  fmt 0%
[32] A="Weight applied to prior estimate" [note]
    B:U  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2, S=0.2, T=0.2, U=0.2  fmt 0%
[33] A="Weighted effect size estimate (in percentage points)"
    B:U  =SUMPRODUCT({B31,B16},{B32,(1-B32)})   <- as written in B33  fmt 0%
        values: B=0.1957622502, C=0.1957622502, D=0.1957622502, E=0.1957622502, F=0.1957622502, G=0.1957622502, H=0.1957622502, I=0.1957622502, J=0.1957622502, K=0.1957622502, L=0.1957622502, M=0.1957622502, N=0.1957622502, O=0.1957622502, P=0.1957622502, Q=0.1957622502, R=0.1957622502, S=0.1957622502, T=0.1957622502, U=0.1957622502
[34] A="Adjustment toward skeptical prior"
    B:U  =B33/B16   <- as written in B34  fmt 0.00
        values: B=0.9563241832, C=0.9563241832, D=0.9563241832, E=0.9563241832, F=0.9563241832, G=0.9563241832, H=0.9563241832, I=0.9563241832, J=0.9563241832, K=0.9563241832, L=0.9563241832, M=0.9563241832, N=0.9563241832, O=0.9563241832, P=0.9563241832, Q=0.9563241832, R=0.9563241832, S=0.9563241832, T=0.9563241832, U=0.9563241832
[36] A="Adjusted increase in vaccination rates due to New Incentives (in percentage points)"
    B:U  =B5*B28*B17*B34   <- as written in B36  fmt 0%
        values: B=0.2229554716, C=0.2216353283, D=0.222690522, E=0.2227855305, F=0.2223967946, G=0.2224532665, H=0.2212354803, I=0.2234119573, J=0.2217407754, K=0.2211918159, L=0.2217446869, M=0.2228438508, N=0.2218607154, O=0.2229436677, P=0.222674601, Q=0.222179118, R=0.2228388762, S=0.2214974994, T=0.2229288324, U=0.2210588325
[38] A="Number of vaccinations supported with a hypothetical donation"
[40] A="Cost of the program per enrolled infant, New Incentives" [note]
    B:U  entered values: B=24.85254, C=24.85254, D=24.85254, E=24.85254, F=24.85254, G=24.85254, H=24.85254, I=24.85254, J=24.85254, K=24.85254, L=24.85254, M=24.85254, N=24.85254, O=24.85254, P=24.85254, Q=24.85254, R=24.85254, S=24.85254, T=24.85254, U=24.84343  fmt "$"#,##0.00
[41] A="Government cost per additional (counterfactual) full immunization" [note]
    B:U  entered values: B=34.28598, C=34.28598, D=34.28598, E=34.28598, F=34.28598, G=34.28598, H=34.28598, I=34.28598, J=34.28598, K=34.28598, L=34.28598, M=34.28598, N=34.28598, O=34.28598, P=34.28598, Q=34.28598, R=34.28598, S=34.28598, T=34.28598, U=34.28598  fmt "$"#,##0.00
[42] A="Gavi cost per additional (counterfactual) full immunization" [note]
    B:U  entered values: B=28.63798, C=28.63798, D=28.63798, E=28.63798, F=28.63798, G=28.63798, H=28.63798, I=28.63798, J=28.63798, K=28.63798, L=28.63798, M=28.63798, N=28.63798, O=28.63798, P=28.63798, Q=28.63798, R=28.63798, S=28.63798, T=28.63798, U=28.63798  fmt "$"#,##0.00
[44] A="Donation to New Incentives (arbitrary size)"
    B:U  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000  fmt "$"#,##0
[45] A="Percent of infants who would have been vaccinated without New Incentives" [note]
    B:U  entered values: B=0.3871493, C=0.3871493, D=0.3871493, E=0.3871493, F=0.3871493, G=0.3871493, H=0.3871493, I=0.3871493, J=0.3871493, K=0.3871493, L=0.3871493, M=0.3871493, N=0.3871493, O=0.3871493, P=0.3871493, Q=0.3871493, R=0.3871493, S=0.3871493, T=0.3871493, U=0.3871493  fmt 0%
[46] A="Percent of those vaccinated in treatment catchment areas who were enrolled in New Incentives' RCT" [note]
    B:U  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, N=0.95, O=0.95, P=0.95, Q=0.95, R=0.95, S=0.95, T=0.95, U=0.95  fmt 0%
[47] A="Size of cohort of infants (based on size of donation to New Incentives)" [note]
    B:U  =B44/(B40*(B45+B36)*B46)   <- as written in B47  fmt #,##0
        values: B=6942.265066, C=6957.319297, D=6945.281187, E=6944.199331, F=6948.62797, G=6947.984269, H=6961.891848, I=6937.074687, J=6956.114434, K=6962.391545, L=6956.069748, M=6943.535409, N=6954.744479, O=6942.399383, P=6945.46251, Q=6951.110299, R=6943.592036, S=6958.894791, T=6942.568201, U=6966.467501
[48] A="Number of vaccinations in cohort paid for by New Incentives"
    B:U  =B47*(B45+B36)*B46   <- as written in B48  fmt #,##0
        values: B=4023.73359, C=4023.73359, D=4023.73359, E=4023.73359, F=4023.73359, G=4023.73359, H=4023.73359, I=4023.73359, J=4023.73359, K=4023.73359, L=4023.73359, M=4023.73359, N=4023.73359, O=4023.73359, P=4023.73359, Q=4023.73359, R=4023.73359, S=4023.73359, T=4023.73359, U=4025.209079
[49] A="Number of infants in cohort counterfactually vaccinated"
    B:U  =B47*B36   <- as written in B49  fmt #,##0
        values: B=1547.815982, C=1541.987747, D=1546.648293, E=1547.067132, F=1545.352588, G=1545.601796, H=1540.217487, I=1549.825433, J=1542.454209, K=1540.024029, L=1542.471509, M=1547.324169, N=1542.984586, O=1547.763981, P=1546.578093, Q=1544.391556, R=1547.302246, S=1541.377795, T=1547.698623, U=1539.999172
[51] A="Total government spending on counterfactual vaccinations"
    B:U  =B41*B49   <- as written in B51  fmt "$"#,##0
        values: B=53068.38779, C=52868.56104, D=53028.35243, E=53042.71275, F=52983.92792, G=52992.47228, H=52807.86594, I=53137.28381, J=52884.55415, K=52801.23307, L=52885.14729, M=53051.52551, N=52902.73864, O=53066.60489, P=53025.94558, Q=52950.97799, R=53050.77386, S=52847.64825, T=53064.36404, U=52800.38082
[52] A="Total spending by Gavi on counterfactual vaccinations"
    B:U  =B42*B49   <- as written in B52  fmt "$"#,##0
        values: B=44326.32313, C=44159.41425, D=44292.88287, E=44304.87759, F=44255.7765, G=44262.91333, H=44108.71758, I=44383.86976, J=44172.77278, K=44103.17735, L=44173.26821, M=44312.23861, N=44187.9617, O=44324.83393, P=44290.87251, Q=44228.25448, R=44311.61078, S=44141.94647, T=44322.96221, U=44102.4655
[53] A="Total amount spent on hypothetical program by all contributors"
    B:U  =sum(B44,B51:B52)   <- as written in B53  fmt "$"#,##0
        values: B=197394.7109, C=197027.9753, D=197321.2353, E=197347.5903, F=197239.7044, G=197255.3856, H=196916.5835, I=197521.1536, J=197057.3269, K=196904.4104, L=197058.4155, M=197363.7641, N=197090.7003, O=197391.4388, P=197316.8181, Q=197179.2325, R=197362.3846, S=196989.5947, T=197387.3262, U=196902.8463
[55] A="Effect of vaccination on disease incidence"
[57] A="Vaccine efficacy" [note]
[58] A="PCV vaccine (three doses)" [note]
    B:U  entered values: B=0.58, C=0.58, D=0.58, E=0.58, F=0.58, G=0.58, H=0.58, I=0.58, J=0.58, K=0.58, L=0.58, M=0.58, N=0.58, O=0.58, P=0.58, Q=0.58, R=0.58, S=0.58, T=0.58, U=0.58  fmt 0.00
[59] A="DTP vaccine (three doses)" [note]
    B:U  entered values: B=0.84, C=0.84, D=0.84, E=0.84, F=0.84, G=0.84, H=0.84, I=0.84, J=0.84, K=0.84, L=0.84, M=0.84, N=0.84, O=0.84, P=0.84, Q=0.84, R=0.84, S=0.84, T=0.84, U=0.84  fmt 0.00
[60] A="HiB vaccine (three doses)" [note]
    B:U  entered values: B=0.82, C=0.82, D=0.82, E=0.82, F=0.82, G=0.82, H=0.82, I=0.82, J=0.82, K=0.82, L=0.82, M=0.82, N=0.82, O=0.82, P=0.82, Q=0.82, R=0.82, S=0.82, T=0.82, U=0.82  fmt 0.00
[61] A="Measles vaccine (one dose)" [note]
    B:U  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85, O=0.85, P=0.85, Q=0.85, R=0.85, S=0.85, T=0.85, U=0.85  fmt 0.00
[62] A="BCG vaccine (one dose)" [note]
    B:U  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85, O=0.85, P=0.85, Q=0.85, R=0.85, S=0.85, T=0.85, U=0.85  fmt 0.00
[63] A="Rotavirus vaccine (two doses)" [note]
    B:U  entered values: B=0.46, C=0.46, D=0.46, E=0.46, F=0.46, G=0.46, H=0.46, I=0.46, J=0.46, K=0.46, L=0.46, M=0.46, N=0.46, O=0.46, P=0.46, Q=0.46, R=0.46, S=0.46, T=0.46, U=0.46  fmt 0.00
[64] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" [note]
    B:U  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1  fmt 0%
[65] A="Overall unadjusted vaccine efficacy for vaccine-preventable disease from meta-analyses"
    B:U  =SUMPRODUCT(B58:B63*B64,B20:B25)   <- as written in B65  fmt #,##0.00
        values: B=0.648895961, C=0.629880858, D=0.675202621, E=0.666144105, F=0.66320169, G=0.646165783, H=0.62049692, I=0.655883561, J=0.614569443, K=0.630099329, L=0.638120479, M=0.667433145, N=0.668914363, O=0.652446841, P=0.644381767, Q=0.679517769, R=0.670640121, S=0.626347611, T=0.634126573, U=0.634160432
[66] A="Overall unadjusted relative risk for the incidence of vaccine-preventable diseases from meta-analyses" [note]
    B:U  =1-B65   <- as written in B66  fmt 0.00
        values: B=0.351104039, C=0.370119142, D=0.324797379, E=0.333855895, F=0.33679831, G=0.353834217, H=0.37950308, I=0.344116439, J=0.385430557, K=0.369900671, L=0.361879521, M=0.332566855, N=0.331085637, O=0.347553159, P=0.355618233, Q=0.320482231, R=0.329359879, S=0.373652389, T=0.365873427, U=0.365839568
[68] A="Adjustment for coverage in trials" [note]
    B:U  =0.95   <- as written in B68  fmt #,##0.00
        values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, N=0.95, O=0.95, P=0.95, Q=0.95, R=0.95, S=0.95, T=0.95, U=0.95
[70] A="Adjustment for lower vaccine efficacy in Nigeria" [note]
[71] A="Probability that low agreement between biomarkers results and caregiver reports in operational pilots were driven by:" [note]
[72] A="Issues unlikely to lead to vaccine efficacy concerns in New Incentives' program" [note]
    B:U  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3  fmt 0%
[73] A="Issues likely to lead to vaccine efficacy concerns in New Incentives' program" [note]
    B:U  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7  fmt 0%
[74] A="Implied adjustment factors for explanation for biomarkers results:"
[75] A="Issues unlikely to lead to vaccine efficacy concerns in New Incentives' program" [note]
    B:U  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1  fmt #,##0.0
[76] A="Issues likely to lead to vaccine efficacy concerns in New Incentives' program" [note]
    B:U  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3  fmt #,##0.0
[77] A="Weighted average adjustment to vaccine efficacy based on biomarkers results"
    B:U  =sumproduct(B72:B73,B75:B76)/sum(B72:B73)   <- as written in B77  fmt #,##0.00
        values: B=0.51, C=0.51, D=0.51, E=0.51, F=0.51, G=0.51, H=0.51, I=0.51, J=0.51, K=0.51, L=0.51, M=0.51, N=0.51, O=0.51, P=0.51, Q=0.51, R=0.51, S=0.51, T=0.51, U=0.51
[78] A="Adjustment factors for additional sources of evidence:"
[79] A="Meta-analysis we use for main effect of measles vaccine" [note]
    B:U  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1  fmt #,##0.00
[80] A="Nigerian seroconversion study (Fowotade et al. 2015)" [note]
    B:U  =0.69/B61   <- as written in B80  fmt #,##0.00
        values: B=0.8117647059, C=0.8117647059, D=0.8117647059, E=0.8117647059, F=0.8117647059, G=0.8117647059, H=0.8117647059, I=0.8117647059, J=0.8117647059, K=0.8117647059, L=0.8117647059, M=0.8117647059, N=0.8117647059, O=0.8117647059, P=0.8117647059, Q=0.8117647059, R=0.8117647059, S=0.8117647059, T=0.8117647059, U=0.8117647059
[81] A="Meta-analysis with Africa-specific effect (Uzicanin and Zimmerman 2011)" [note]
    B:U  =0.73/B61   <- as written in B81  fmt #,##0.00
        values: B=0.8588235294, C=0.8588235294, D=0.8588235294, E=0.8588235294, F=0.8588235294, G=0.8588235294, H=0.8588235294, I=0.8588235294, J=0.8588235294, K=0.8588235294, L=0.8588235294, M=0.8588235294, N=0.8588235294, O=0.8588235294, P=0.8588235294, Q=0.8588235294, R=0.8588235294, S=0.8588235294, T=0.8588235294, U=0.8588235294
[82] A="Weight applied to each source of evidence:"
[83] A="Biomarkers operational pilots" [note]
    B:U  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3  fmt 0%
[84] A="Meta-analysis we use for main effect of measles vaccine in CEA" [note]
    B:U  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1  fmt 0%
[85] A="Nigerian seroconversion study (Fowotade et al. 2015)" [note]
    B:U  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3  fmt 0%
[86] A="Meta-analysis with Africa-specific effect (Uzicanin and Zimmerman 2011)" [note]
    B:U  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3  fmt 0%
[87] A="Weighted average adjustment factor"
    B:U  =AVERAGE.WEIGHTED({B77;B79:B81},B83:B86)   <- Google-only formula recovered from the export wrapper, as in B87; the stored result is all the export keeps  fmt #,##0.00
        values: B=0.7541764706, C=0.7541764706, D=0.7541764706, E=0.7541764706, F=0.7541764706, G=0.7541764706, H=0.7541764706, I=0.7541764706, J=0.7541764706, K=0.7541764706, L=0.7541764706, M=0.7541764706, N=0.7541764706, O=0.7541764706, P=0.7541764706, Q=0.7541764706, R=0.7541764706, S=0.7541764706, T=0.7541764706, U=0.7541764706
[88] A="Application to other vaccines besides measles:"
[89] A="Contribution of measles to CEA"
    B:U  =B23   <- as written in B89  fmt 0%
        values: B=0.0319288, C=0.0494832, D=0.0351965, E=0.0380654, F=0.0280425, G=0.0423269, H=0.0444999, I=0.0325444, J=0.0321926, K=0.0524586, L=0.0506381, M=0.0331886, N=0.0387997, O=0.0287588, P=0.0389639, Q=0.0295786, R=0.0346767, S=0.0426733, T=0.0271238, U=0.0504946
[90] A="Contribution of other vaccines to CEA"
    B:U  =1-B89   <- as written in B90  fmt 0%
        values: B=0.9680712, C=0.9505168, D=0.9648035, E=0.9619346, F=0.9719575, G=0.9576731, H=0.9555001, I=0.9674556, J=0.9678074, K=0.9475414, L=0.9493619, M=0.9668114, N=0.9612003, O=0.9712412, P=0.9610361, Q=0.9704214, R=0.9653233, S=0.9573267, T=0.9728762, U=0.9495054
[91] A="Percent of adjustment that applies to non-measles vaccines" [note]
    B:U  entered values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75, J=0.75, K=0.75, L=0.75, M=0.75, N=0.75, O=0.75, P=0.75, Q=0.75, R=0.75, S=0.75, T=0.75, U=0.75  fmt 0%
[92] A="Measles adjustment"
    B:U  =B87   <- as written in B92  fmt #,##0.00
        values: B=0.7541764706, C=0.7541764706, D=0.7541764706, E=0.7541764706, F=0.7541764706, G=0.7541764706, H=0.7541764706, I=0.7541764706, J=0.7541764706, K=0.7541764706, L=0.7541764706, M=0.7541764706, N=0.7541764706, O=0.7541764706, P=0.7541764706, Q=0.7541764706, R=0.7541764706, S=0.7541764706, T=0.7541764706, U=0.7541764706
[93] A="Non-measles adjustment"
    B:U  =1-((1-B92)*B91)   <- as written in B93  fmt 0.00
        values: B=0.8156323529, C=0.8156323529, D=0.8156323529, E=0.8156323529, F=0.8156323529, G=0.8156323529, H=0.8156323529, I=0.8156323529, J=0.8156323529, K=0.8156323529, L=0.8156323529, M=0.8156323529, N=0.8156323529, O=0.8156323529, P=0.8156323529, Q=0.8156323529, R=0.8156323529, S=0.8156323529, T=0.8156323529, U=0.8156323529
[94] A="Overall adjustment for lower vaccine efficacy in Nigeria"
    B:U  =B89*B92+B90*B93   <- as written in B94  fmt #,##0.00
        values: B=0.8136701404, C=0.8125913192, D=0.813469321, E=0.8132930102, F=0.8139089764, G=0.813031116, H=0.8128975723, I=0.8136323081, J=0.8136539283, K=0.8124084634, L=0.8125203438, M=0.8135927182, N=0.8132478831, O=0.8138649555, P=0.8132377921, Q=0.813814574, R=0.8135012657, S=0.8130098276, T=0.8139654359, U=0.8125291627
[96] A="Adjustment for all-cause mortality effect" [note]
[97] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children under 5" [note]
    B:U  entered values: B=0.0159442, C=0.0297592, D=0.005039, E=0.0090017, F=0.0087348, G=0.0234298, H=0.0353726, I=0.0123436, J=0.0277338, K=0.0280018, L=0.0275969, M=0.0045429, N=0.0028122, O=0.0102305, P=0.0148436, Q=0.0054555, R=0.0061435, S=0.0339588, T=0.0199803, U=0.0356916  fmt 0.0%
[98] A="Percent vaccinated during time of IHME data" [note]
    B:U  entered values: B=0.5306601, C=0.2502907, D=0.6716027, E=0.6568265, F=0.7555973, G=0.376516, H=0.1537015, I=0.3929978, J=0.2044409, K=0.2072955, L=0.1227795, M=0.6511, N=0.6562447, O=0.5682996, P=0.2798171, Q=0.7841442, R=0.6849081, S=0.0605068, T=0.3286736, U=0.1159786  fmt 0%
[99] A="Indirect deaths averted per direct death averted from vaccination" [note]
    B:U  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5, R=0.5, S=0.5, T=0.5, U=0.5  fmt #,##0.0
[100] A="Relative risk for the incidence of vaccine-preventable diseases, with adjustments for coverage and lower vaccine efficacy in Nigeria"
    B:U  =(1-((1-B66)*B94/B68))   <- as written in B100  fmt #,##0.00
        values: B=0.4442239288, C=0.4612255607, D=0.4218351393, E=0.429715427, F=0.431804412, G=0.4469969604, H=0.4690521685, I=0.4382652046, J=0.4736349037, K=0.4611599709, L=0.4542253989, M=0.4284013193, N=0.4273755898, O=0.4410488219, P=0.4483835732, Q=0.4178931961, R=0.4257193818, S=0.4639718281, T=0.4566767238, U=0.4576064791
[101] A="Adjustment for all-cause mortality effect (goal-seek based on indirect deaths averted per direct death averted estimate)" [note]
    B:U  entered values: B=1.30726, C=1.40522, D=1.256103516, E=1.263397217, F=1.234924316, G=1.35853, H=1.44117, I=1.350830078, J=1.42341, K=1.4206, L=1.451416016, M=1.264648438, N=1.2627, O=1.294433594, P=1.392578125, Q=1.221252441, R=1.253479004, S=1.47614, T=1.37702, U=1.45429  fmt #,##0.00
[102] A="Relative risk for the incidence of vaccine-preventable diseases, with adjustment for all-cause mortality effect"
    B:U  =(1-((1-B100)*B101))   <- as written in B102  fmt #,##0.00
        values: B=0.2734561731, C=0.2429033824, D=0.2737650859, E=0.2795040576, F=0.2983214519, G=0.2487287806, H=0.2348139137, I=0.2411917425, J=0.2507666582, K=0.2345238546, L=0.2078540031, M=0.2771286215, N=0.2769471572, O=0.2764748178, P=0.2318310307, Q=0.2891006446, R=0.2801513027, S=0.2087473744, T=0.2518329822, U=0.2112025265
[103] A="Probability of death from vaccine-preventable diseases among unvaccinated children under 5 (direct only)"
    B:U  =B97/((B98*B100)+(1-B98))   <- as written in B103  fmt 0.0%
        values: B=0.022613583, C=0.0343977437, D=0.008237658915, E=0.01439300231, F=0.01530613994, G=0.02959109478, H=0.03851577529, I=0.01584057355, J=0.03107813536, K=0.03152287746, L=0.02957898585, M=0.007235851763, N=0.004505154935, O=0.0149930768, P=0.01755292378, Q=0.01003689992, R=0.01012658348, S=0.03509711706, T=0.02432397935, U=0.03808753612
[104] A="Probability of death from vaccine-preventable diseases among unvaccinated children under 5 (direct and indirect)"
    B:U  =B97/((B98*B102)+(1-B98))   <- as written in B104  fmt 0.0%
        values: B=0.02594864257, C=0.03671682739, D=0.009836827147, E=0.01708883391, F=0.01859205503, G=0.03267142271, H=0.04008727432, I=0.01758873677, J=0.03275029108, K=0.03328316458, L=0.03057012903, M=0.008582221901, N=0.005351470671, O=0.01737455227, P=0.01890776351, Q=0.01232735395, R=0.01211807891, S=0.03566636894, T=0.02649565414, U=0.03928558807
[105] A="Deaths directly averted per person vaccinated"
    B:U  =(1-B100)*B103   <- as written in B105  fmt #,##0.00
        values: B=0.01256808832, C=0.01853262508, D=0.004762724919, E=0.008208107176, F=0.008696881184, G=0.01636396536, H=0.02044986737, I=0.008898201342, J=0.01635844571, K=0.01698578821, L=0.0161434592, M=0.004136003321, N=0.002579761687, O=0.008380397939, P=0.009682481096, Q=0.005842547732, R=0.005815500622, S=0.0188130435, T=0.01321578415, U=0.02065843282
[106] A="Total deaths averted per person vaccinated"
    B:U  =(1-B102)*B104   <- as written in B106  fmt #,##0.00
        values: B=0.01885282608, C=0.02779818583, D=0.007143847318, E=0.01231243549, F=0.01304564618, G=0.02454509958, H=0.03067422455, I=0.0133464787, J=0.02453761003, K=0.02547746853, L=0.02421600533, M=0.006203842576, N=0.003869396082, O=0.0125709261, P=0.01452435721, Q=0.00876350798, R=0.008723183319, S=0.02822110807, T=0.01982317454, U=0.03098837262
[107] A="Indirect deaths averted per person vaccinated"
    B:U  =B106-B105   <- as written in B107  fmt #,##0.00
        values: B=0.006284737757, C=0.009265560748, D=0.0023811224, E=0.004104328316, F=0.004348764997, G=0.008181134223, H=0.01022435718, I=0.004448277354, J=0.008179164313, K=0.008491680318, L=0.008072546132, M=0.002067839254, N=0.001289634394, O=0.004190528162, P=0.004841876115, Q=0.002920960248, R=0.002907682697, S=0.009408064576, T=0.00660739039, U=0.0103299398
[108] A="Indirect deaths averted per direct death averted from vaccination (calculated)"
    B:U  =B107/B105   <- as written in B108  fmt #,##0.0
        values: B=0.5000551872, C=0.4999594342, D=0.4999495962, E=0.5000334704, F=0.5000373012, G=0.4999481509, H=0.4999718091, I=0.4999074738, J=0.4999964212, K=0.4999285411, L=0.5000505797, M=0.4999607335, N=0.4999044681, O=0.5000392812, P=0.500065641, Q=0.4999463218, R=0.4999883734, S=0.5000820084, T=0.4999620388, U=0.5000350168
[109] A="Check on indirect deaths averted estimate" [note]
    B:U  =if(round(B108,3)=B99,"TRUE","FALSE")   <- as written in B109  fmt #,##0.0
        values: B=TRUE, C=TRUE, D=TRUE, E=TRUE, F=TRUE, G=TRUE, H=TRUE, I=TRUE, J=TRUE, K=TRUE, L=TRUE, M=TRUE, N=TRUE, O=TRUE, P=TRUE, Q=TRUE, R=TRUE, S=TRUE, T=TRUE, U=TRUE
[110] A="Adjustment for reductions in mortality from causes other than vaccine-preventable diseases" [note]
    B:U  =B101   <- as written in B110  fmt #,##0.00
        values: B=1.30726, C=1.40522, D=1.256103516, E=1.263397217, F=1.234924316, G=1.35853, H=1.44117, I=1.350830078, J=1.42341, K=1.4206, L=1.451416016, M=1.264648438, N=1.2627, O=1.294433594, P=1.392578125, Q=1.221252441, R=1.253479004, S=1.47614, T=1.37702, U=1.45429
[111] A="Vaccine efficacy for vaccine-preventable disease from meta-analysis, adjusted"
    B:U  =B65*B94*B110/B68   <- as written in B111  fmt #,##0.00
        values: B=0.7265438269, C=0.7570966176, D=0.7262349141, E=0.7204959424, F=0.7016785481, G=0.7512712194, H=0.7651860863, I=0.7588082575, J=0.7492333418, K=0.7654761454, L=0.7921459969, M=0.7228713785, N=0.7230528428, O=0.7235251822, P=0.7681689693, Q=0.7108993554, R=0.7198486973, S=0.7912526256, T=0.7481670178, U=0.7887974735
[112] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:U  =1-B111   <- as written in B112  fmt #,##0.00
        values: B=0.2734561731, C=0.2429033824, D=0.2737650859, E=0.2795040576, F=0.2983214519, G=0.2487287806, H=0.2348139137, I=0.2411917425, J=0.2507666582, K=0.2345238546, L=0.2078540031, M=0.2771286215, N=0.2769471572, O=0.2764748178, P=0.2318310307, Q=0.2891006446, R=0.2801513027, S=0.2087473744, T=0.2518329822, U=0.2112025265
[114] A="Mortality reduction for children under 5"
[116] A="Probability of death from vaccine-preventable diseases for unvaccinated children under 5"
    B:U  =B104   <- as written in B116  fmt 0.0%
        values: B=0.02594864257, C=0.03671682739, D=0.009836827147, E=0.01708883391, F=0.01859205503, G=0.03267142271, H=0.04008727432, I=0.01758873677, J=0.03275029108, K=0.03328316458, L=0.03057012903, M=0.008582221901, N=0.005351470671, O=0.01737455227, P=0.01890776351, Q=0.01232735395, R=0.01211807891, S=0.03566636894, T=0.02649565414, U=0.03928558807
[117] A="Ratio of the reduction in vaccine-preventable disease mortality to the reduction in vaccine-preventable disease" [note]
    B:U  =B64   <- as written in B117  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1
[118] A="Number of deaths of children under five averted in cohort"
    B:U  =B47*(1-B112)*B36*B116   <- as written in B118  fmt 0
        values: B=29.1807055, C=42.86446192, D=11.04901926, E=19.04816427, F=20.16012308, G=37.93695001, H=47.24497704, I=20.68471213, J=37.84813986, K=39.23591373, L=37.35249828, M=9.599355559, N=5.970418509, O=19.45682663, P=22.46305268, Q=13.53428772, R=13.49740114, S=43.49938933, T=30.68029994, U=47.72206818
[119] A="Value assigned to averting the death of an individual under 5 from vaccine-preventable diseases"
    B:U  =index('Moral weights and discount rate'!$A$1:$V$39, match($A119, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B119  fmt 0
        values: B=116.2526158, C=116.2526158, D=116.2526158, E=116.2526158, F=116.2526158, G=116.2526158, H=116.2526158, I=116.2526158, J=116.2526158, K=116.2526158, L=116.2526158, M=116.2526158, N=116.2526158, O=116.2526158, P=116.2526158, Q=116.2526158, R=116.2526158, S=116.2526158, T=116.2526158, U=116.2526158
[120] A="Units of value from mortality reduction among children under 5"
    B:U  =B118*B119   <- as written in B120  fmt #,##0
        values: B=3392.333345, C=4983.105823, D=1284.477391, E=2214.398922, F=2343.667043, G=4410.269673, H=5492.352164, I=2404.651892, J=4399.945261, K=4561.277604, L=4342.325631, M=1115.950194, N=694.0767691, O=2261.90699, P=2611.388633, Q=1573.396351, R=1569.108189, S=5056.917795, T=3566.665122, U=5547.815257
[122] A="Mortality reduction for individuals older than 5" [note]
[124] A="Discount rate for future averted deaths" [note]
    B:U  entered values: B=0.005, C=0.005, D=0.005, E=0.005, F=0.005, G=0.005, H=0.005, I=0.005, J=0.005, K=0.005, L=0.005, M=0.005, N=0.005, O=0.005, P=0.005, Q=0.005, R=0.005, S=0.005, T=0.005, U=0.005  fmt 0.0%
[126] A="Individuals 5-14 years old"
[127] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated children 5-14 years old" [note]
    B:U  entered values: B=0.001045, C=0.0022091, D=0.0004855, E=0.0007427, F=0.00061, G=0.0016955, H=0.0026051, I=0.0009321, J=0.0016611, K=0.0021561, L=0.0022757, M=0.0004292, N=0.0003526, O=0.0007584, P=0.0011661, Q=0.0004375, R=0.0005859, S=0.0027222, T=0.0013038, U=0.002837  fmt 0.00%
[128] A="Vaccine efficacy weighted by probability of death" [note]
    B:U  entered values: B=0.67545, C=0.65116, D=0.70277, E=0.67355, F=0.68644, G=0.66475, H=0.65192, I=0.70096, J=0.66113, K=0.65008, L=0.65834, M=0.69197, N=0.66599, O=0.67932, P=0.66951, Q=0.69024, R=0.68569, S=0.6674, T=0.67426, U=0.66212  fmt 0.00
[129] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:U  =1-(B128*(B94*B110/B68))   <- as written in B129  fmt #,##0.00
        values: B=0.2437246379, C=0.2173265352, D=0.2441141449, E=0.271493903, F=0.2737349288, G=0.2271216517, H=0.1960635141, I=0.1890416717, J=0.1940037942, K=0.2102503373, L=0.182754021, M=0.2505536899, N=0.2801082031, O=0.2466740646, P=0.201875607, Q=0.277883238, R=0.2639971308, S=0.1568866983, T=0.2044820153, U=0.1764251492
[130] A="Percent vaccinated during time of IHME data" [note]
    B:U  =B98*0.5   <- as written in B130  fmt 0.0%
        values: B=0.26533005, C=0.12514535, D=0.33580135, E=0.32841325, F=0.37779865, G=0.188258, H=0.07685075, I=0.1964989, J=0.10222045, K=0.10364775, L=0.06138975, M=0.32555, N=0.32812235, O=0.2841498, P=0.13990855, Q=0.3920721, R=0.34245405, S=0.0302534, T=0.1643368, U=0.0579893
[131] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 5-14 years old)"
    B:U  =B127/((B130*B129)+(1-B130))   <- as written in B131  fmt 0.00%
        values: B=0.001307332765, C=0.002448971749, D=0.0006506538286, E=0.0009762747682, F=0.0008406626755, G=0.001984202523, H=0.002776650112, I=0.00110878806, J=0.001810244792, K=0.002348323872, L=0.002395903752, M=0.0005677115357, N=0.0004616467809, O=0.000964955982, P=0.001312679617, Q=0.0006102850129, R=0.0007833381616, S=0.002793452721, T=0.001499884178, U=0.002979286333
[132] A="Adjustment for lower baseline probability of death in the future" [note]
    B:U  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9
[133] A="Adjustment for long-term vaccine effectiveness" [note]
    B:U  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9
[134] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:U  =B131*B132   <- as written in B134  fmt 0.00%
        values: B=0.001176599489, C=0.002204074575, D=0.0005855884457, E=0.0008786472914, F=0.0007565964079, G=0.001785782271, H=0.002498985101, I=0.000997909254, J=0.001629220313, K=0.002113491485, L=0.002156313377, M=0.0005109403821, N=0.0004154821028, O=0.0008684603838, P=0.001181411655, Q=0.0005492565116, R=0.0007050043454, S=0.002514107449, T=0.00134989576, U=0.0026813577
[135] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:U  =B128*(B$94*B$110/B$68)*B133   <- as written in B135  fmt 0.00
        values: B=0.6806478259, C=0.7044061183, D=0.6802972696, E=0.6556554873, F=0.653638564, G=0.6955905135, H=0.7235428373, I=0.7298624955, J=0.7253965852, K=0.7107746965, L=0.7355213811, M=0.6745016791, N=0.6479026172, O=0.6779933419, P=0.7183119537, Q=0.6499050858, R=0.6624025822, S=0.7588019715, T=0.7159661863, U=0.7412173657
[136] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:U  =1-B135   <- as written in B136  fmt 0.00
        values: B=0.3193521741, C=0.2955938817, D=0.3197027304, E=0.3443445127, F=0.346361436, G=0.3044094865, H=0.2764571627, I=0.2701375045, J=0.2746034148, K=0.2892253035, L=0.2644786189, M=0.3254983209, N=0.3520973828, O=0.3220066581, P=0.2816880463, Q=0.3500949142, R=0.3375974178, S=0.2411980285, T=0.2840338137, U=0.2587826343
[137] A="Deaths averted in cohort"
    B:U  =B$47*B134*(1-B136)*B$36   <- as written in B137  fmt 0.00
        values: B=1.239568249, C=2.394034071, D=0.6161448083, E=0.8912497773, F=0.7642395799, G=1.919905139, H=2.784902309, I=1.128794491, J=1.82291997, K=2.313449151, L=2.446382322, M=0.5332545538, N=0.4153590168, O=0.9113394635, P=1.312460371, Q=0.5512931144, R=0.7225850411, S=2.940501354, T=1.495819331, U=3.060700447
[138] A="Discounted deaths averted in cohort"
    B:U  =B137*(1/(1+B124))^average(5,14)   <- as written in B138  fmt 0.00
        values: B=1.182205177, C=2.283246182, D=0.5876316876, E=0.8500057188, F=0.7288731286, G=1.831058352, H=2.656026346, I=1.076557658, J=1.738561332, K=2.206390462, L=2.333171932, M=0.5085773168, N=0.3961375909, O=0.8691657216, P=1.251724095, Q=0.5257811132, R=0.6891462224, S=2.804424787, T=1.426597816, U=2.919061468
[139] A="Value assigned to averting the death of an individual 5-14 years old from vaccine-preventable diseases"
    B:U  =index('Moral weights and discount rate'!$A$1:$V$39, match($A139, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B139  fmt 0
        values: B=133.7, C=133.7, D=133.7, E=133.7, F=133.7, G=133.7, H=133.7, I=133.7, J=133.7, K=133.7, L=133.7, M=133.7, N=133.7, O=133.7, P=133.7, Q=133.7, R=133.7, S=133.7, T=133.7, U=133.7
[140] A="Units of value from mortality reduction individuals 5-14 years old"
    B:U  =B138*B139   <- as written in B140  fmt 0
        values: B=158.0608322, C=305.2700145, D=78.56635663, E=113.6457646, F=97.45033729, G=244.8125016, H=355.1107224, I=143.9357589, J=232.4456501, K=294.9944048, L=311.9450873, M=67.99678725, N=52.9635959, O=116.207457, P=167.3555116, Q=70.29693483, R=92.13884994, S=374.9515941, T=190.736128, U=390.2785183
[142] A="Individuals 15-49 years old"
[143] A="Unadjusted probability of death from vaccine-preventable diseases among vaccinated and unvaccinated individuals 15-49 years old" [note]
    B:U  entered values: B=0.0091939, C=0.0168083, D=0.007234, E=0.0075953, F=0.007679, G=0.0131738, H=0.0189421, I=0.0087044, J=0.0116084, K=0.0162725, L=0.0161843, M=0.0068432, N=0.0069645, O=0.0089579, P=0.0109884, Q=0.0071826, R=0.008643, S=0.0191462, T=0.0107663, U=0.0174336  fmt 0.00%
[144] A="Vaccine efficacy weighted by probability of death" [note]
    B:U  entered values: B=0.74164, C=0.69003, D=0.76701, E=0.74354, F=0.76194, G=0.71265, H=0.69483, I=0.75525, J=0.71322, K=0.68789, L=0.69057, M=0.76497, N=0.74614, O=0.75018, P=0.72212, Q=0.76436, R=0.76266, S=0.70318, T=0.73921, U=0.69015  fmt 0.00
[145] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:U  =1-(B144*(B$94*B$110/B$68))   <- as written in B145  fmt 0.00
        values: B=0.169614243, C=0.1706060401, D=0.1750188401, E=0.1957932991, F=0.1938546584, G=0.1714302295, H=0.1431476431, I=0.1262321995, J=0.1304998807, K=0.1643168602, L=0.1427445458, M=0.1714901747, N=0.1934712753, O=0.1680944912, P=0.1391591064, Q=0.2003402176, R=0.1813794161, S=0.1116865276, T=0.1278514972, U=0.1415601654
[146] A="Percent vaccinated during time of IHME data" [note]
    B:U  =B98*0.2   <- as written in B146  fmt 0%
        values: B=0.10613202, C=0.05005814, D=0.13432054, E=0.1313653, F=0.15111946, G=0.0753032, H=0.0307403, I=0.07859956, J=0.04088818, K=0.0414591, L=0.0245559, M=0.13022, N=0.13124894, O=0.11365992, P=0.05596342, Q=0.15682884, R=0.13698162, S=0.01210136, T=0.06573472, U=0.02319572
[147] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 15-49 years old)"
    B:U  =B143/((B146*B145)+(1-B146))   <- as written in B147  fmt 0.00%
        values: B=0.01008247362, C=0.01753637374, D=0.008135511621, E=0.008492487619, F=0.008744263308, G=0.01405046402, H=0.01945453036, I=0.009346281738, J=0.01203631854, K=0.01685652238, L=0.01653231649, M=0.007670790455, N=0.0077890142, O=0.00989335985, P=0.01154456642, Q=0.008212531207, R=0.009734598705, S=0.01935425439, T=0.01142107524, U=0.01778779284
[148] A="Adjustment for lower baseline probability of death in the future" [note]
    B:U  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7
[149] A="Adjustment for long-term vaccine effectiveness" [note]
    B:U  entered values: B=0.6, C=0.6, D=0.6, E=0.6, F=0.6, G=0.6, H=0.6, I=0.6, J=0.6, K=0.6, L=0.6, M=0.6, N=0.6, O=0.6, P=0.6, Q=0.6, R=0.6, S=0.6, T=0.6, U=0.6
[150] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:U  =B147*B148   <- as written in B150  fmt 0.00%
        values: B=0.007057731534, C=0.01227546162, D=0.005694858135, E=0.005944741333, F=0.006120984316, G=0.009835324815, H=0.01361817125, I=0.006542397216, J=0.008425422975, K=0.01179956567, L=0.01157262154, M=0.005369553319, N=0.00545230994, O=0.006925351895, P=0.008081196494, Q=0.005748771845, R=0.006814219093, S=0.01354797807, T=0.007994752669, U=0.01245145499
[151] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:U  =B144*(B$94*B$110/B$68)*B149   <- as written in B151  fmt 0.00
        values: B=0.4982314542, C=0.4976363759, D=0.494988696, E=0.4825240205, F=0.483687205, G=0.4971418623, H=0.5141114141, I=0.5242606803, J=0.5217000716, K=0.5014098839, L=0.5143532725, M=0.4971058952, N=0.4839172348, O=0.4991433053, P=0.5165045362, Q=0.4797958694, R=0.4911723504, S=0.5329880835, T=0.5232891017, U=0.5150639008
[152] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:U  =1-B151   <- as written in B152  fmt 0.00
        values: B=0.5017685458, C=0.5023636241, D=0.505011304, E=0.5174759795, F=0.516312795, G=0.5028581377, H=0.4858885859, I=0.4757393197, J=0.4782999284, K=0.4985901161, L=0.4856467275, M=0.5028941048, N=0.5160827652, O=0.5008566947, P=0.4834954638, Q=0.5202041306, R=0.5088276496, S=0.4670119165, T=0.4767108983, U=0.4849360992
[153] A="Deaths averted in cohort"
    B:U  =B$47*B150*(1-B152)*B$36   <- as written in B153  fmt 0.00
        values: B=5.442715114, C=9.41956558, D=4.359832027, E=4.437731884, F=4.57523546, G=7.557299883, H=10.78345889, I=5.315779754, J=6.779924985, K=9.111427198, L=9.181431722, M=4.130174319, N=4.071113524, O=5.35022236, P=6.455377751, Q=4.259797909, R=5.178752548, S=11.13015167, T=6.474900796, U=9.876468957
[154] A="Discounted deaths averted in cohort"
    B:U  =B153*(1/(1+B124))^average(15,49)   <- as written in B154  fmt 0.0
        values: B=4.639825277, C=8.030025009, D=3.716685224, E=3.783093573, F=3.900313115, G=6.442474077, H=9.192721662, I=4.531614967, J=5.779774739, K=7.767342097, L=7.827019804, M=3.520905798, N=3.470557441, O=4.560976724, P=5.50310355, Q=3.631407781, R=4.414801524, S=9.488271566, T=5.519746626, U=8.419527637
[155] A="Value assigned to averting the death of an individual 15-49 years old from vaccine-preventable diseases"
    B:U  =index('Moral weights and discount rate'!$A$1:$V$39, match($A155, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B155  fmt 0
        values: B=103.5857143, C=103.5857143, D=103.5857143, E=103.5857143, F=103.5857143, G=103.5857143, H=103.5857143, I=103.5857143, J=103.5857143, K=103.5857143, L=103.5857143, M=103.5857143, N=103.5857143, O=103.5857143, P=103.5857143, Q=103.5857143, R=103.5857143, S=103.5857143, T=103.5857143, U=103.5857143
[156] A="Units of value from mortality reduction individuals 15-49 years old"
    B:U  =B154*B155   <- as written in B156  fmt 0
        values: B=480.6196155, C=831.7958762, D=384.9954937, E=391.87445, F=404.0167199, G=667.348279, H=952.2346396, I=469.4105733, J=598.7020948, K=804.5856792, L=810.7674372, M=364.7155421, N=359.5001715, O=472.4520318, P=570.0429121, Q=376.1619689, R=457.3103693, S=982.8493875, T=571.7668969, U=872.1427842
[158] A="Individuals 50-74 years old"
[159] A="Probability of death from vaccine-preventable diseases among vaccinated and unvaccinated individuals 50-74 years old" [note]
    B:U  entered values: B=0.0431993, C=0.0671924, D=0.0356065, E=0.0384033, F=0.0375768, G=0.0558135, H=0.0715368, I=0.0388462, J=0.0518728, K=0.0653441, L=0.0673594, M=0.0362886, N=0.0355218, O=0.038319, P=0.0489117, Q=0.0347471, R=0.0367218, S=0.0725088, T=0.0453357, U=0.0737994  fmt 0.0%
[160] A="Vaccine efficacy weighted by probability of death" [note]
    B:U  entered values: B=0.70737, C=0.64816, D=0.72808, E=0.70869, F=0.72458, G=0.67082, H=0.65429, I=0.72031, J=0.67099, K=0.64646, L=0.64397, M=0.73205, N=0.71088, O=0.71778, P=0.69153, Q=0.72882, R=0.72829, S=0.65961, T=0.70389, U=0.64659  fmt 0.00
[161] A="Relative risk for the incidence of vaccine-preventable disease from meta-analyses, adjusted"
    B:U  =1-(B160*(B$94*B$110/B$68))   <- as written in B161  fmt 0.00
        values: B=0.2079850427, C=0.2209324391, D=0.2168911971, E=0.2334867703, F=0.233382167, G=0.2200643044, H=0.193140871, I=0.166655168, J=0.18198328, K=0.2146480941, L=0.2005925614, M=0.2071445709, N=0.2315850379, O=0.2040241861, P=0.1756255149, Q=0.2375215309, R=0.2182713331, S=0.1667276522, T=0.1695233971, U=0.1957420667
[162] A="Percent vaccinated during time of IHME data" [note]
    B:U  =B98*0.1   <- as written in B162  fmt 0.0%
        values: B=0.05306601, C=0.02502907, D=0.06716027, E=0.06568265, F=0.07555973, G=0.0376516, H=0.01537015, I=0.03929978, J=0.02044409, K=0.02072955, L=0.01227795, M=0.06511, N=0.06562447, O=0.05682996, P=0.02798171, Q=0.07841442, R=0.06849081, S=0.00605068, T=0.03286736, U=0.01159786
[163] A="Probability of death from vaccine-preventable diseases for unvaccinated (for individuals 50-74 years old)"
    B:U  =B159/((B162*B161)+(1-B162))   <- as written in B163  fmt 0.0%
        values: B=0.04509458357, C=0.06852866347, D=0.0375831401, E=0.04043928113, F=0.0398872886, G=0.05750209661, H=0.0724351073, I=0.04016149991, J=0.05275505483, K=0.06642550669, L=0.06802709166, M=0.03826388978, N=0.03740817551, O=0.04013449486, P=0.05006660684, Q=0.03695671646, R=0.03879915444, S=0.07287623207, T=0.04660788906, U=0.07449425792
[164] A="Adjustment for lower baseline probability of death in the future" [note]
    B:U  entered values: B=0.4, C=0.4, D=0.4, E=0.4, F=0.4, G=0.4, H=0.4, I=0.4, J=0.4, K=0.4, L=0.4, M=0.4, N=0.4, O=0.4, P=0.4, Q=0.4, R=0.4, S=0.4, T=0.4, U=0.4
[165] A="Adjustment for long-term vaccine effectiveness" [note]
    B:U  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3
[166] A="Adjusted probability of death from vaccine-preventable diseases for unvaccinated once they reach this age group"
    B:U  =B163*B164   <- as written in B166  fmt 0.00%
        values: B=0.01803783343, C=0.02741146539, D=0.01503325604, E=0.01617571245, F=0.01595491544, G=0.02300083864, H=0.02897404292, I=0.01606459996, J=0.02110202193, K=0.02657020268, L=0.02721083666, M=0.01530555591, N=0.0149632702, O=0.01605379794, P=0.02002664273, Q=0.01478268659, R=0.01551966177, S=0.02915049283, T=0.01864315562, U=0.02979770317
[167] A="Vaccine efficacy weighted by probability of death, adjusted"
    B:U  =B160*(B$94*B$110/B$68)*B165   <- as written in B167  fmt 0.00
        values: B=0.2376044872, C=0.2337202683, D=0.2349326409, E=0.2299539689, F=0.2299853499, G=0.2339807087, H=0.2420577387, I=0.2500034496, J=0.245405016, K=0.2356055718, L=0.2398222316, M=0.2378566287, N=0.2305244886, O=0.2387927442, P=0.2473123455, Q=0.2287435407, R=0.2345186001, S=0.2499817043, T=0.2491429809, U=0.24127738
[168] A="Vaccine relative risk weighted by probability of death, adjusted"
    B:U  =1-B167   <- as written in B168  fmt 0.00
        values: B=0.7623955128, C=0.7662797317, D=0.7650673591, E=0.7700460311, F=0.7700146501, G=0.7660192913, H=0.7579422613, I=0.7499965504, J=0.754594984, K=0.7643944282, L=0.7601777684, M=0.7621433713, N=0.7694755114, O=0.7612072558, P=0.7526876545, Q=0.7712564593, R=0.7654813999, S=0.7500182957, T=0.7508570191, U=0.75872262
[169] A="Deaths averted in cohort"
    B:U  =B$47*B166*(1-B168)*B$36   <- as written in B169  fmt 0.00
        values: B=6.633738332, C=9.878921895, D=5.462456372, E=5.754578083, F=5.670511856, G=8.318046372, H=10.80214794, I=6.224417286, J=7.987663948, K=9.640685627, L=10.06580438, M=5.633076855, N=5.322371356, O=5.933400374, P=7.659947639, Q=5.222273669, R=5.631637618, S=11.23215853, T=7.188768154, U=11.07184214
[170] A="Discounted deaths averted in cohort"
    B:U  =B169*(1/(1+B124))^average(50,74)   <- as written in B170  fmt 0.00
        values: B=4.869254876, C=7.251264099, D=4.009517861, E=4.223939201, F=4.162233438, G=6.105560067, H=7.92892467, I=4.568807617, J=5.863054839, K=7.076395413, L=7.388438406, M=4.134755634, N=3.906693539, O=4.355197214, P=5.622506576, Q=3.833220464, R=4.133699215, S=8.244558342, T=5.276654375, U=8.126883916
[171] A="Value assigned to averting the death of an individual 50-74 years old from vaccine-preventable diseases"
    B:U  =index('Moral weights and discount rate'!$A$1:$V$39, match($A171, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B171  fmt 0
        values: B=42.44, C=42.44, D=42.44, E=42.44, F=42.44, G=42.44, H=42.44, I=42.44, J=42.44, K=42.44, L=42.44, M=42.44, N=42.44, O=42.44, P=42.44, Q=42.44, R=42.44, S=42.44, T=42.44, U=42.44
[172] A="Units of value from mortality reduction individuals 50-74 years old"
    B:U  =B170*B171   <- as written in B172  fmt 0
        values: B=206.6511769, C=307.7436484, D=170.163938, E=179.2639797, F=176.6451871, G=259.1199693, H=336.503563, I=193.9001953, J=248.8280474, K=300.3222213, L=313.5653259, M=175.4790291, N=165.8000738, O=184.8345698, P=238.6191791, Q=162.6818765, R=175.4341947, S=349.899056, T=223.9412117, U=344.9049534
[174] A="Development benefits"
[175] A="Units of value from development effects per year of protection provided by vaccination, compared to SMC" [note]
    B:U  entered values: B=0.523255814, C=0.523255814, D=0.523255814, E=0.523255814, F=0.523255814, G=0.523255814, H=0.523255814, I=0.523255814, J=0.523255814, K=0.523255814, L=0.523255814, M=0.523255814, N=0.523255814, O=0.523255814, P=0.523255814, Q=0.523255814, R=0.523255814, S=0.523255814, T=0.523255814, U=0.523255814  fmt 0%
[176] A="Number of years of protection provided by vaccination" [note]
    B:U  entered values: B=7, C=7, D=7, E=7, F=7, G=7, H=7, I=7, J=7, K=7, L=7, M=7, N=7, O=7, P=7, Q=7, R=7, S=7, T=7, U=7  fmt #,##0
[177] A="Units of value from development effects per treatment-year of SMC, average across contexts" [note]
    B:U  =AVERAGE('Malaria Consortium'!117:117)   <- as written in B177  fmt #,##0.00
        values: B=0.09120095573, C=0.09120095573, D=0.09120095573, E=0.09120095573, F=0.09120095573, G=0.09120095573, H=0.09120095573, I=0.09120095573, J=0.09120095573, K=0.09120095573, L=0.09120095573, M=0.09120095573, N=0.09120095573, O=0.09120095573, P=0.09120095573, Q=0.09120095573, R=0.09120095573, S=0.09120095573, T=0.09120095573, U=0.09120095573
[178] A="Units of value from development effects per year of protection provided by vaccination"
    B:U  =B177*B175   <- as written in B178  fmt #,##0.00
        values: B=0.04772143032, C=0.04772143032, D=0.04772143032, E=0.04772143032, F=0.04772143032, G=0.04772143032, H=0.04772143032, I=0.04772143032, J=0.04772143032, K=0.04772143032, L=0.04772143032, M=0.04772143032, N=0.04772143032, O=0.04772143032, P=0.04772143032, Q=0.04772143032, R=0.04772143032, S=0.04772143032, T=0.04772143032, U=0.04772143032
[179] A="Units of value from development effects per counterfactually vaccinated infant in cohort"
    B:U  =B176*B178   <- as written in B179  fmt #,##0.00
        values: B=0.3340500123, C=0.3340500123, D=0.3340500123, E=0.3340500123, F=0.3340500123, G=0.3340500123, H=0.3340500123, I=0.3340500123, J=0.3340500123, K=0.3340500123, L=0.3340500123, M=0.3340500123, N=0.3340500123, O=0.3340500123, P=0.3340500123, Q=0.3340500123, R=0.3340500123, S=0.3340500123, T=0.3340500123, U=0.3340500123
[180] A="Units of value from development effects"
    B:U  =B49*B179   <- as written in B180  fmt #,##0
        values: B=517.0479477, C=515.1010257, D=516.6578811, E=516.7977945, F=516.2250509, G=516.308299, H=514.5096703, I=517.719205, J=515.2568473, K=514.4450459, L=515.2626264, M=516.8836577, N=515.4340197, O=517.0305768, P=516.6344311, Q=515.9040181, R=516.8763343, S=514.8972713, T=517.008744, U=514.4367424
[182] A="Consumption benefits"
[183] A="Exchange rate, Naira per USD" [note]
    B:U  =1/0.00276   <- as written in B183  fmt #,##0
        values: B=362.3188406, C=362.3188406, D=362.3188406, E=362.3188406, F=362.3188406, G=362.3188406, H=362.3188406, I=362.3188406, J=362.3188406, K=362.3188406, L=362.3188406, M=362.3188406, N=362.3188406, O=362.3188406, P=362.3188406, Q=362.3188406, R=362.3188406, S=362.3188406, T=362.3188406, U=362.3188406
[184] A="Baseline annual consumption per capita" [note]
    B:U  =GiveDirectly!$B19   <- as written in B184  fmt "$"#,##0.00
        values: B=285.9222881, C=285.9222881, D=285.9222881, E=285.9222881, F=285.9222881, G=285.9222881, H=285.9222881, I=285.9222881, J=285.9222881, K=285.9222881, L=285.9222881, M=285.9222881, N=285.9222881, O=285.9222881, P=285.9222881, Q=285.9222881, R=285.9222881, S=285.9222881, T=285.9222881, U=285.9222881
[185] A="Cost of each clinic visit to the mother, Naira" [note]
    B:U  entered values: B=200, C=200, D=200, E=200, F=200, G=200, H=200, I=200, J=200, K=200, L=200, M=200, N=200, O=200, P=200, Q=200, R=200, S=200, T=200, U=200  fmt [$₦]#,##0.00
[186] A="Cost of each clinic visit to the mother, USD" [note]
    B:U  =B185/B183   <- as written in B186  fmt "$"#,##0.00
        values: B=0.552, C=0.552, D=0.552, E=0.552, F=0.552, G=0.552, H=0.552, I=0.552, J=0.552, K=0.552, L=0.552, M=0.552, N=0.552, O=0.552, P=0.552, Q=0.552, R=0.552, S=0.552, T=0.552, U=0.552
[187] A="Transfer per visits one through four, Naira" [note]
    B:U  entered values: B=500, C=500, D=500, E=500, F=500, G=500, H=500, I=500, J=500, K=500, L=500, M=500, N=500, O=500, P=500, Q=500, R=500, S=500, T=500, U=500  fmt #,##0
[188] A="Transfer for visit five, Naira" [note]
    B:U  entered values: B=2000, C=2000, D=2000, E=2000, F=2000, G=2000, H=2000, I=2000, J=2000, K=2000, L=2000, M=2000, N=2000, O=2000, P=2000, Q=2000, R=2000, S=2000, T=2000, U=2000  fmt #,##0
[189] A="Transfer per visits one through four, USD"
    B:U  =B187/B183   <- as written in B189  fmt "$"#,##0.00
        values: B=1.38, C=1.38, D=1.38, E=1.38, F=1.38, G=1.38, H=1.38, I=1.38, J=1.38, K=1.38, L=1.38, M=1.38, N=1.38, O=1.38, P=1.38, Q=1.38, R=1.38, S=1.38, T=1.38, U=1.38
[190] A="Transfer for visit five, USD"
    B:U  =B188/B183   <- as written in B190  fmt "$"#,##0.00
        values: B=5.52, C=5.52, D=5.52, E=5.52, F=5.52, G=5.52, H=5.52, I=5.52, J=5.52, K=5.52, L=5.52, M=5.52, N=5.52, O=5.52, P=5.52, Q=5.52, R=5.52, S=5.52, T=5.52, U=5.52
[191] A="Total transfer for all five visits, USD"
    B:U  =B189*4+B190   <- as written in B191  fmt "$"#,##0.00
        values: B=11.04, C=11.04, D=11.04, E=11.04, F=11.04, G=11.04, H=11.04, I=11.04, J=11.04, K=11.04, L=11.04, M=11.04, N=11.04, O=11.04, P=11.04, Q=11.04, R=11.04, S=11.04, T=11.04, U=11.04
[192] A="Transfer amount less transportation costs"
    B:U  =B191-(B186*5)   <- as written in B192  fmt "$"#,##0.00
        values: B=8.28, C=8.28, D=8.28, E=8.28, F=8.28, G=8.28, H=8.28, I=8.28, J=8.28, K=8.28, L=8.28, M=8.28, N=8.28, O=8.28, P=8.28, Q=8.28, R=8.28, S=8.28, T=8.28, U=8.28
[193] A="Average household size" [note]
    B:U  =GiveDirectly!$B8   <- as written in B193  fmt #,##0.0
        values: B=4.7, C=4.7, D=4.7, E=4.7, F=4.7, G=4.7, H=4.7, I=4.7, J=4.7, K=4.7, L=4.7, M=4.7, N=4.7, O=4.7, P=4.7, Q=4.7, R=4.7, S=4.7, T=4.7, U=4.7
[194] A="Expected consumption benefit per person"
    B:U  =B192/B193   <- as written in B194  fmt "$"#,##0.00
        values: B=1.761702128, C=1.761702128, D=1.761702128, E=1.761702128, F=1.761702128, G=1.761702128, H=1.761702128, I=1.761702128, J=1.761702128, K=1.761702128, L=1.761702128, M=1.761702128, N=1.761702128, O=1.761702128, P=1.761702128, Q=1.761702128, R=1.761702128, S=1.761702128, T=1.761702128, U=1.761702128
[195] A="Total increase in ln(consumption) per person from the transfer"
    B:U  =ln(B184+B194)-ln(B184)   <- as written in B195  fmt #,##0.00
        values: B=0.006142567588, C=0.006142567588, D=0.006142567588, E=0.006142567588, F=0.006142567588, G=0.006142567588, H=0.006142567588, I=0.006142567588, J=0.006142567588, K=0.006142567588, L=0.006142567588, M=0.006142567588, N=0.006142567588, O=0.006142567588, P=0.006142567588, Q=0.006142567588, R=0.006142567588, S=0.006142567588, T=0.006142567588, U=0.006142567588
[196] A="Total units of increase in ln(consumption)"
    B:U  =B48*B193*B195   <- as written in B196  fmt #,##0.0
        values: B=116.165461, C=116.165461, D=116.165461, E=116.165461, F=116.165461, G=116.165461, H=116.165461, I=116.165461, J=116.165461, K=116.165461, L=116.165461, M=116.165461, N=116.165461, O=116.165461, P=116.165461, Q=116.165461, R=116.165461, S=116.165461, T=116.165461, U=116.2080585
[197] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:U  =index('Moral weights and discount rate'!$A$1:$V$39, match($A197, 'Moral weights and discount rate'!$A$1:$A$39,0), match('Moral weights and discount rate'!$A$17, 'Moral weights and discount rate'!$A$1:$X$1,0))   <- as written in B197  fmt 0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041, S=1.442695041, T=1.442695041, U=1.442695041
[198] A="Total units of value from consumption benefits"
    B:U  =B196*B197   <- as written in B198  fmt #,##0
        values: B=167.5913345, C=167.5913345, D=167.5913345, E=167.5913345, F=167.5913345, G=167.5913345, H=167.5913345, I=167.5913345, J=167.5913345, K=167.5913345, L=167.5913345, M=167.5913345, N=167.5913345, O=167.5913345, P=167.5913345, Q=167.5913345, R=167.5913345, S=167.5913345, T=167.5913345, U=167.6527897
[200] A="Initial results"
[201] A="Initial cost per life saved estimate"
    B:U  =B53/sum(B118,B138,B154,B170)   <- as written in B201  fmt "$"#,##0
        values: B=4950.711184, C=3260.487256, D=10190.71026, E=7072.071543, F=6812.752813, G=3770.456942, H=2938.060258, I=6400.204862, J=3846.557327, K=3498.281358, L=3589.3327, M=11110.57597, N=14340.32792, O=6750.233102, P=5663.450828, Q=9160.604293, R=8680.975019, S=3076.201099, T=4600.749405, U=2930.645218
[202] A="Total units of value generated"
    B:U  =sum(B120,B140,B156,B172,B180,B198)   <- as written in B202  fmt #,##0
        values: B=4922.304252, C=7110.607722, D=2602.452395, E=3583.572245, F=3705.595673, G=6265.450057, H=7818.302094, I=3897.208959, J=6162.769235, K=6643.21629, L=6461.457442, M=2408.616544, N=1955.365964, O=3720.02296, P=4271.632002, Q=2866.032483, R=2978.459272, S=7447.106438, T=5237.709437, U=7837.231045
[203] A="Units of value generated per dollar spent"
    B:U  =B202/B53   <- as written in B203  fmt #,##0.000
        values: B=0.0249363533, C=0.03608933052, D=0.01318891193, E=0.01815868255, F=0.01878727046, G=0.03176313811, H=0.03970362452, I=0.01973059031, J=0.03127399184, K=0.0337382808, L=0.03278955342, M=0.01220394511, N=0.009921147782, O=0.01884591846, P=0.02164859561, Q=0.01453516401, R=0.01509132187, S=0.03780456754, T=0.02653518611, U=0.03980252795
[205] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:U  =B203/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B205  fmt #,##0.0
        values: B=7.433626772, C=10.75837394, D=3.931667459, E=5.413175981, F=5.600560555, G=9.468718661, H=11.83580945, I=5.881767979, J=9.322902199, K=10.05751661, L=9.774697174, M=3.638044906, N=2.957533881, O=5.618043756, P=6.453533038, Q=4.332990594, R=4.49878348, S=11.26969296, T=7.910245233, U=11.86529296
[207] A="Percent of total units of value generated from mortality reduction for children under 5"
    B:U  =B120/B202   <- as written in B207  fmt 0%
        values: B=0.6891758761, C=0.7007988652, D=0.4935642217, E=0.6179305928, F=0.6324670175, G=0.7039030929, H=0.7024993532, I=0.6170189788, J=0.7139558684, K=0.6866068189, L=0.6720350122, M=0.4633158384, N=0.3549600339, O=0.6080357607, P=0.6113327722, Q=0.5489806412, R=0.5268187495, S=0.6790446513, T=0.6809589506, U=0.7078795081
[208] A="Percent of total units of value generated from mortality reduction for individuals older than 5"
    B:U  =sum(B140,B156,B172)/B202   <- as written in B208  fmt 0%
        values: B=0.1717349399, C=0.2031907251, D=0.2435110013, E=0.1910898253, F=0.1829968254, G=0.1869427957, H=0.2102565116, I=0.2071345252, J=0.1752419653, K=0.2107265885, L=0.222283883, M=0.2525065104, N=0.2957317718, O=0.207927227, P=0.2284882224, Q=0.2125379889, R=0.2433752984, S=0.2293105452, T=0.1883350439, U=0.2050885379
[209] A="Percent of total units of value generated from development benefits"
    B:U  =B180/B202   <- as written in B209  fmt 0%
        values: B=0.1050418506, C=0.07244120978, D=0.198527313, E=0.1442130252, F=0.1393096, G=0.0824056204, H=0.06580836403, I=0.1328435838, J=0.08360800602, K=0.07743915347, L=0.07974402539, M=0.2145977362, N=0.2635997706, O=0.1389858564, P=0.1209454445, Q=0.1800063402, R=0.1735381575, S=0.06914058173, T=0.09870893952, U=0.0656401144
[210] A="Percent of total units of value generated from consumption benefits"
    B:U  =B198/B202   <- as written in B210  fmt 0%
        values: B=0.03404733352, C=0.02356919986, D=0.06439746405, E=0.04676655668, F=0.04522655716, G=0.02674849101, H=0.02143577116, I=0.04300291216, J=0.02719416031, K=0.02522743912, L=0.02593707937, M=0.06957991505, N=0.08570842368, O=0.04505115596, P=0.03923356096, Q=0.05847502968, R=0.0562677946, S=0.02250422173, T=0.031997066, U=0.02139183963
[212] A="Supplemental charity-level adjustments — New Incentives" [note]
[214] A="Risk of wastage"
[215] A="Double treatment" [note]
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[216] A="Ineffective goods" [note]
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[217] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[218] A="Total adjustment for risk of wastage"
    B:U  =SUM(B215:B217)   <- as written in B218  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[220] A="Quality of monitoring and evaluation"
[221] A="Misappropriation without monitoring results" [note]
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[222] A="False monitoring results" [note]
    B:U  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02, S=0.02, T=0.02, U=0.02  fmt 0%
[223] A="Total adjustment for quality of monitoring and evaluation"
    B:U  =sum(B221:B222)   <- as written in B223  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02, S=0.02, T=0.02, U=0.02
[225] A="Confidence in funds being used for intended purpose"
[226] A="Change of priorities" [note]
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[227] A="Non-funding bottlenecks" [note]
    B:U  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05  fmt 0%
[228] A="Within-org fungibility" [note]
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[229] A="Total adjustment for confidence in funds being used for intended purpose"
    B:U  =sum(B226:B228)   <- as written in B229  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05
[231] A="Total adjustment factor" [note]
    B:U  =1-sum(B218,B223,B229)   <- as written in B231  fmt 0%
        values: B=0.93, C=0.93, D=0.93, E=0.93, F=0.93, G=0.93, H=0.93, I=0.93, J=0.93, K=0.93, L=0.93, M=0.93, N=0.93, O=0.93, P=0.93, Q=0.93, R=0.93, S=0.93, T=0.93, U=0.93
[233] A="Results after supplemental charity-level adjustments"
[234] A="Expected deaths averted in cohort due to program"
    B:U  =sum(B118,B138,B154,B170)*(B231)   <- as written in B234  fmt 0.0
        values: B=37.08095147, C=56.19896741, D=18.00745425, E=25.95183857, F=26.92493477, G=48.65391953, H=62.33106424, I=28.70137391, J=47.64346361, K=52.34601879, L=51.05804943, M=16.52014271, N=12.78174058, O=27.19521464, P=32.40155982, Q=20.01796828, R=21.14359474, S=59.55407894, T=39.90006785, U=62.48441332
[235] A="Cost per death averted, after supplemental charity-level adjustments"
    B:U  =B53/B234   <- as written in B235  fmt "$"#,##0
        values: B=5323.345359, C=3505.900275, D=10957.75297, E=7604.378003, F=7325.540659, G=4054.254776, H=3159.204578, I=6881.940712, J=4136.083147, K=3761.592858, L=3859.497527, M=11946.85589, N=15419.70744, O=7258.315163, P=6089.732074, Q=9850.112143, R=9334.381741, S=3307.743117, T=4947.042371, U=3151.231417
[237] A="Total units of value generated"
    B:U  =B202*(B231)   <- as written in B237  fmt 0
        values: B=4577.742954, C=6612.865182, D=2420.280727, E=3332.722188, F=3446.203976, G=5826.868553, H=7271.020947, I=3624.404332, J=5731.375389, K=6178.19115, L=6009.155421, M=2240.013386, N=1818.490347, O=3459.621353, P=3972.617761, Q=2665.41021, R=2769.967123, S=6925.808988, T=4871.069776, U=7288.624872
[238] A="Units of value generated per dollar spent"
    B:U  =B237/B53   <- as written in B238  fmt #,##0.000
        values: B=0.02319080857, C=0.03356307738, D=0.0122656881, E=0.01688757477, F=0.01747216153, G=0.02953971845, H=0.0369243708, I=0.01834944899, J=0.02908481242, K=0.03137660115, L=0.03049428468, M=0.01134966895, N=0.009226667437, O=0.01752670416, P=0.02013319392, Q=0.01351770253, R=0.01403492934, S=0.03515824781, T=0.02467772308, U=0.037016351
[239] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:U  =B238/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B239  fmt 0.0
        values: B=6.913272898, C=10.00528776, D=3.656450737, E=5.034253663, F=5.208521316, G=8.805908354, H=11.00730279, I=5.47004422, J=8.670299045, K=9.353490443, L=9.090468372, M=3.383381762, N=2.750506509, O=5.224780693, P=6.001785725, Q=4.029681253, R=4.183868636, S=10.48081446, T=7.356528066, U=11.03472246
[241] A="Supplemental intervention-level adjustments — New Incentives" [note]
[242] A="Outcomes included in our core model (above)"
[243]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="NI",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A243; the stored result is all the export keeps
        values: A=Vaccine-preventable disease mortality fo…
[244]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A244; the stored result is all the export keeps
        values: A=Vaccine-preventable disease mortality fo…
[245]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A245; the stored result is all the export keeps
        values: A=Developmental effects
[246]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A246; the stored result is all the export keeps
        values: A=Consumption benefits
[248] A="Supplemental intervention-level adjustments"
[249]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="NI",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A249; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Lower likelihood of infecting others
    B:U  =iferror(if(isblank($A249),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A249)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B249  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, R=0.06, S=0.06, T=0.06, U=0.06
[250]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A250; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Herd immunity
    B:U  =iferror(if(isblank($A250),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A250)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B250  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.125, C=0.125, D=0.125, E=0.125, F=0.125, G=0.125, H=0.125, I=0.125, J=0.125, K=0.125, L=0.125, M=0.125, N=0.125, O=0.125, P=0.125, Q=0.125, R=0.125, S=0.125, T=0.125, U=0.125
[251]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A251; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Morbidity effects from directly incentiv…
    B:U  =iferror(if(isblank($A251),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A251)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B251  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, R=0.06, S=0.06, T=0.06, U=0.06
[252]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A252; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Mortality effects of indirectly incentiv…
    B:U  =iferror(if(isblank($A252),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A252)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B252  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.036, C=0.036, D=0.036, E=0.036, F=0.036, G=0.036, H=0.036, I=0.036, J=0.036, K=0.036, L=0.036, M=0.036, N=0.036, O=0.036, P=0.036, Q=0.036, R=0.036, S=0.036, T=0.036, U=0.036
[253]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A253; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Morbidity effects of indirectly incentiv…
    B:U  =iferror(if(isblank($A253),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A253)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B253  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.007, C=0.007, D=0.007, E=0.007, F=0.007, G=0.007, H=0.007, I=0.007, J=0.007, K=0.007, L=0.007, M=0.007, N=0.007, O=0.007, P=0.007, Q=0.007, R=0.007, S=0.007, T=0.007, U=0.007
[254]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A254; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Effects during outbreaks
    B:U  =iferror(if(isblank($A254),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A254)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B254  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04, S=0.04, T=0.04, U=0.04
[255]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A255; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=COVID-19 leading to greater effects of c…
    B:U  =iferror(if(isblank($A255),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A255)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B255  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04, S=0.04, T=0.04, U=0.04
[256]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A256; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=COVID-19 leading to weaker effects of ca…
    B:U  =iferror(if(isblank($A256),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A256)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B256  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04
[257]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A257; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Crowding out of New Incentives
    B:U  =iferror(if(isblank($A257),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A257)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B257  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.175, C=-0.175, D=-0.175, E=-0.175, F=-0.175, G=-0.175, H=-0.175, I=-0.175, J=-0.175, K=-0.175, L=-0.175, M=-0.175, N=-0.175, O=-0.175, P=-0.175, Q=-0.175, R=-0.175, S=-0.175, T=-0.175, U=-0.175
[258]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A258; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: A=Vaccine-derived polio outbreaks
    B:U  =iferror(if(isblank($A258),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A258)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B258  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02, G=-0.02, H=-0.02, I=-0.02, J=-0.02, K=-0.02, L=-0.02, M=-0.02, N=-0.02, O=-0.02, P=-0.02, Q=-0.02, R=-0.02, S=-0.02, T=-0.02, U=-0.02
[259]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A259; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Serotype replacement
    B:U  =iferror(if(isblank($A259),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A259)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B259  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04, S=-0.04, T=-0.04, U=-0.04
[260]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A260; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Inflation
    B:U  =iferror(if(isblank($A260),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A260)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B260  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.05, C=-0.05, D=-0.05, E=-0.05, F=-0.05, G=-0.05, H=-0.05, I=-0.05, J=-0.05, K=-0.05, L=-0.05, M=-0.05, N=-0.05, O=-0.05, P=-0.05, Q=-0.05, R=-0.05, S=-0.05, T=-0.05, U=-0.05
[261]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A261; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Treatment costs/economic losses averted …
    B:U  =iferror(if(isblank($A261),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A261)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B261  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, R=0.06, S=0.06, T=0.06, U=0.06
[262]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A262; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Increased timeliness of vaccination
    B:U  =iferror(if(isblank($A262),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A262)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B262  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035, Q=0.035, R=0.035, S=0.035, T=0.035, U=0.035
[263]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A263; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Investment of income increases
    B:U  =iferror(if(isblank($A263),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A263)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B263  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05, S=0.05, T=0.05, U=0.05
[264]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A264; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Increased clinic utilization
    B:U  =iferror(if(isblank($A264),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A264)*('Supplemental intervention-level'!$A:$A="NI"),0))),"Not specified")   <- as written in B264  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[265] A="Total adjustment factor"
    B:U  =1+sum(B249:B264)   <- as written in B265  fmt 0%
        values: B=1.188, C=1.188, D=1.188, E=1.188, F=1.188, G=1.188, H=1.188, I=1.188, J=1.188, K=1.188, L=1.188, M=1.188, N=1.188, O=1.188, P=1.188, Q=1.188, R=1.188, S=1.188, T=1.188, U=1.188
[267] A="Results after supplemental intervention-level adjustments"
[269] A="Total units of value generated (before accounting for leverage / funging)"
    B:U  =B237*B265   <- as written in B269  fmt #,##0
        values: B=5438.358629, C=7856.083836, D=2875.293504, E=3959.273959, F=4094.090323, G=6922.319841, H=8637.972885, I=4305.792346, J=6808.873962, K=7339.691086, L=7138.876641, M=2661.135903, N=2160.366532, O=4110.030167, P=4719.469901, Q=3166.507329, R=3290.720942, S=8227.861077, T=5786.830894, U=8658.886348
[270] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:U  =B269/B53   <- as written in B270  fmt #,##0.000
        values: B=0.02755068058, C=0.03987293593, D=0.01457163746, E=0.02006243883, F=0.0207569279, G=0.03509318551, H=0.04386615251, I=0.0217991454, J=0.03455275715, K=0.03727540216, L=0.0362272102, M=0.01348340672, N=0.01096128092, O=0.02082172455, P=0.02391823437, Q=0.0160590306, R=0.01667349606, S=0.0417679984, T=0.02931713502, U=0.04397542499
[272] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:U  =B270/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B272  fmt 0.0
        values: B=8.212968203, C=11.88628186, D=4.343863476, E=5.980693351, F=6.187723323, G=10.46141913, H=13.07667572, I=6.498412534, J=10.30031527, K=11.11194665, L=10.79947643, M=4.019457534, N=3.267601733, O=6.207039464, P=7.130121442, Q=4.787261328, R=4.97043594, S=12.45120758, T=8.739555343, U=13.10925028
[274] A="Leverage/Funging adjustment" [note]
[276] A="Total expenditure attributable to different actors:"
[277] A="New Incentives"
    B:U  =B44   <- as written in B277  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000
[278] A="Domestic government"
    B:U  =B51   <- as written in B278  fmt "$"#,##0
        values: B=53068.38779, C=52868.56104, D=53028.35243, E=53042.71275, F=52983.92792, G=52992.47228, H=52807.86594, I=53137.28381, J=52884.55415, K=52801.23307, L=52885.14729, M=53051.52551, N=52902.73864, O=53066.60489, P=53025.94558, Q=52950.97799, R=53050.77386, S=52847.64825, T=53064.36404, U=52800.38082
[279] A="Gavi"
    B:U  =B52   <- as written in B279  fmt "$"#,##0
        values: B=44326.32313, C=44159.41425, D=44292.88287, E=44304.87759, F=44255.7765, G=44262.91333, H=44108.71758, I=44383.86976, J=44172.77278, K=44103.17735, L=44173.26821, M=44312.23861, N=44187.9617, O=44324.83393, P=44290.87251, Q=44228.25448, R=44311.61078, S=44141.94647, T=44322.96221, U=44102.4655
[280] A="Total expenditure"
    B:U  =sum(B277:B279)   <- as written in B280  fmt "$"#,##0
        values: B=197394.7109, C=197027.9753, D=197321.2353, E=197347.5903, F=197239.7044, G=197255.3856, H=196916.5835, I=197521.1536, J=197057.3269, K=196904.4104, L=197058.4155, M=197363.7641, N=197090.7003, O=197391.4388, P=197316.8181, Q=197179.2325, R=197362.3846, S=196989.5947, T=197387.3262, U=196902.8463
[282] A="Upstream / downstream expenditure"
[283] A="Expenditure causally upstream of our donation" [note]
    B:U  =B277   <- as written in B283  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000
[284] A="Expenditure causally downstream of our donation" [note]
    B:U  =sum(B278:B279)   <- as written in B284  fmt "$"#,##0
        values: B=97394.71092, C=97027.97529, D=97321.2353, E=97347.59034, F=97239.70442, G=97255.38561, H=96916.58352, I=97521.15358, J=97057.32692, K=96904.41042, L=97058.41551, M=97363.76412, N=97090.70034, O=97391.43882, P=97316.81809, Q=97179.23247, R=97362.38464, S=96989.59472, T=97387.32625, U=96902.84632
[286] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[287] A="Domestic government"
    B:U  ='Value of counterfactual spendin'!$B$42   <- as written in B287  fmt 0.00000
        values: B=0.005071038557, C=0.005071038557, D=0.005071038557, E=0.005071038557, F=0.005071038557, G=0.005071038557, H=0.005071038557, I=0.005071038557, J=0.005071038557, K=0.005071038557, L=0.005071038557, M=0.005071038557, N=0.005071038557, O=0.005071038557, P=0.005071038557, Q=0.005071038557, R=0.005071038557, S=0.005071038557, T=0.005071038557, U=0.005071038557
[288] A="Gavi"
    B:U  ='Value of counterfactual spendin'!$B$47   <- as written in B288  fmt 0.00000
        values: B=0.007, C=0.007, D=0.007, E=0.007, F=0.007, G=0.007, H=0.007, I=0.007, J=0.007, K=0.007, L=0.007, M=0.007, N=0.007, O=0.007, P=0.007, Q=0.007, R=0.007, S=0.007, T=0.007, U=0.007
[290] A="Probability of scenarios in absence of New Incentives' spending"
[291] A="Scenario 1: Government costs would replace New Incentives' costs" [note]
    B:U  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1  fmt 0%
[292] A="Scenario 2: Government financial costs would stay the same" [note]
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[293] A="Scenario 3: Distributions would go unfunded" [note]
    B:U  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9, S=0.9, T=0.9, U=0.9  fmt 0%
[295] A="What fraction of the program would still happen?"
[296] A="Scenario 1: Government costs would replace New Incentives' costs"
    B:U  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1  fmt 0%
[297] A="Scenario 2: Government financial costs would stay the same"
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[298] A="Scenario 3: Distributions would go unfunded"
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt 0%
[300] A="Expected change in amount of funding spent on the program by other actors in absence of New Incentives' spending"
[301] A="Scenario 1: Government costs would replace New Incentives' costs"
[302] A="Government spending"
    B:U  =B283   <- as written in B302  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000, Q=100000, R=100000, S=100000, T=100000, U=100000
[303] A="Gavi spending"
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt "$"#,##0
[305] A="Scenario 2: Government financial costs would stay the same"
[306] A="Government spending"
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt "$"#,##0
[307] A="Gavi spending"
    B:U  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0  fmt "$"#,##0
[309] A="Scenario 3: Distributions would go unfunded"
[310] A="Government spending"
    B:U  =-B278   <- as written in B310  fmt "$"#,##0
        values: B=-53068.38779, C=-52868.56104, D=-53028.35243, E=-53042.71275, F=-52983.92792, G=-52992.47228, H=-52807.86594, I=-53137.28381, J=-52884.55415, K=-52801.23307, L=-52885.14729, M=-53051.52551, N=-52902.73864, O=-53066.60489, P=-53025.94558, Q=-52950.97799, R=-53050.77386, S=-52847.64825, T=-53064.36404, U=-52800.38082
[311] A="Gavi spending"
    B:U  =-B279   <- as written in B311  fmt "$"#,##0
        values: B=-44326.32313, C=-44159.41425, D=-44292.88287, E=-44304.87759, F=-44255.7765, G=-44262.91333, H=-44108.71758, I=-44383.86976, J=-44172.77278, K=-44103.17735, L=-44173.26821, M=-44312.23861, N=-44187.9617, O=-44324.83393, P=-44290.87251, Q=-44228.25448, R=-44311.61078, S=-44141.94647, T=-44322.96221, U=-44102.4655
[313] A="Units of value generated by changes in amount of funding spent on the program by other actors in absence of New Incentives' spending"
[314] A="Scenario 1: Government costs would replace philanthropic costs"
[315] A="Government spending"
    B:U  =B302*B$270   <- as written in B315  fmt #,##0
        values: B=2755.068058, C=3987.293593, D=1457.163746, E=2006.243883, F=2075.69279, G=3509.318551, H=4386.615251, I=2179.91454, J=3455.275715, K=3727.540216, L=3622.72102, M=1348.340672, N=1096.128092, O=2082.172455, P=2391.823437, Q=1605.90306, R=1667.349606, S=4176.79984, T=2931.713502, U=4397.542499
[316] A="Gavi spending"
    B:U  =B303*B$270   <- as written in B316  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[318] A="Scenario 2: Government financial costs would stay the same"
[319] A="Government spending"
    B:U  =B306*B$270   <- as written in B319  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[320] A="Gavi spending"
    B:U  =B307*B$270   <- as written in B320  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[322] A="Scenario 3: Distributions would go unfunded"
[323] A="Government spending"
    B:U  =B310*B$270   <- as written in B323  fmt #,##0
        values: B=-1462.070201, C=-2108.024747, D=-772.7099266, E=-1064.16618, F=-1099.783572, G=-1859.674661, H=-2316.477901, I=-1158.347376, J=-1827.307156, K=-1968.187197, L=-1915.881348, M=-715.3152954, N=-579.8817794, O=-1104.93823, P=-1268.286994, Q=-850.3413761, R=-884.5418688, S=-2207.340488, T=-1555.695125, U=-2321.919186
[324] A="Gavi spending"
    B:U  =B311*B$270   <- as written in B324  fmt #,##0
        values: B=-1221.22037, C=-1760.765495, D=-645.4198312, E=-888.8638965, F=-918.6139619, G=-1553.326629, H=-1934.879732, I=-967.5304304, J=-1526.29109, K=-1643.963672, L=-1600.274273, M=-597.4799357, N=-484.3566613, O=-922.9194827, P=-1059.359469, Q=-710.2628924, R=-738.8294675, S=-1843.720749, T=-1299.422268, U=-1939.424663
[326] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of New Incentives' spending"
[327] A="Scenario 1: Government costs would replace philanthropic costs"
[328] A="Government spending"
    B:U  =-B302*B287   <- as written in B328  fmt #,##0
        values: B=-507.1038557, C=-507.1038557, D=-507.1038557, E=-507.1038557, F=-507.1038557, G=-507.1038557, H=-507.1038557, I=-507.1038557, J=-507.1038557, K=-507.1038557, L=-507.1038557, M=-507.1038557, N=-507.1038557, O=-507.1038557, P=-507.1038557, Q=-507.1038557, R=-507.1038557, S=-507.1038557, T=-507.1038557, U=-507.1038557
[329] A="Gavi spending"
    B:U  =-B303*B288   <- as written in B329  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[331] A="Scenario 2: Government financial costs would stay the same"
[332] A="Government spending"
    B:U  =-B306*B287   <- as written in B332  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[333] A="Gavi spending"
    B:U  =-B307*B288   <- as written in B333  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[335] A="Scenario 3: Distributions would go unfunded"
[336] A="Government spending"
    B:U  =-B310*B287   <- as written in B336  fmt #,##0
        values: B=269.1118406, C=268.0985115, D=268.9088197, E=268.9816415, F=268.6835413, G=268.7268701, H=267.7907243, I=269.461215, J=268.1796131, K=267.7570887, L=268.182621, M=269.0263314, N=268.2718274, O=269.1027995, P=268.8966145, Q=268.516451, R=269.0225197, S=267.9924619, T=269.091436, U=267.7527669
[337] A="Gavi spending"
    B:U  =-B311*B288   <- as written in B337  fmt #,##0
        values: B=310.2842619, C=309.1158997, D=310.0501801, E=310.1341431, F=309.7904355, G=309.8403933, H=308.761023, I=310.6870884, J=309.2094094, K=308.7222414, L=309.2128775, M=310.1856703, N=309.3157319, O=310.2738375, P=310.0361076, Q=309.5977814, R=310.1812754, S=308.9936253, T=310.2607355, U=308.7172585
[339] A="Net units of value created by changes in spending by other actors in absence of New Incentives' spending"
[340] A="Scenario 1: Government costs would replace philanthropic costs"
    B:U  =sum(B315:B316,B328:B329)   <- as written in B340  fmt #,##0
        values: B=2247.964203, C=3480.189738, D=950.0598902, E=1499.140027, F=1568.588934, G=3002.214696, H=3879.511396, I=1672.810684, J=2948.171859, K=3220.436361, L=3115.617165, M=841.236816, N=589.0242359, O=1575.068599, P=1884.719582, Q=1098.799205, R=1160.24575, S=3669.695985, T=2424.609646, U=3890.438643
[341] A="Scenario 2: Government financial costs would stay the same"
    B:U  =sum(B319:B320,B332:B333)   <- as written in B341  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[342] A="Scenario 3: Distributions would go unfunded"
    B:U  =sum(B323:B324,B336:B337)   <- as written in B342  fmt #,##0
        values: B=-2103.894469, C=-3291.575831, D=-839.1707579, E=-1373.914292, F=-1439.923557, G=-2834.434026, H=-3674.805886, I=-1545.729503, J=-2776.209224, K=-3035.67154, L=-2938.760122, M=-733.5832295, N=-486.6508814, O=-1448.481075, P=-1748.713741, Q=-982.4900361, R=-1044.167541, S=-3474.07515, T=-2275.765221, U=-3684.873824
[344] A="Net units of value created by New Incentives' spending"
[345] A="Scenario 1: Government costs would replace philanthropic costs"
    B:U  =(B$44/B53)*B$269-B340   <- as written in B345  fmt #,##0
        values: B=507.1038557, C=507.1038557, D=507.1038557, E=507.1038557, F=507.1038557, G=507.1038557, H=507.1038557, I=507.1038557, J=507.1038557, K=507.1038557, L=507.1038557, M=507.1038557, N=507.1038557, O=507.1038557, P=507.1038557, Q=507.1038557, R=507.1038557, S=507.1038557, T=507.1038557, U=507.1038557
[346] A="Scenario 2: Government financial costs would stay the same"
    B:U  =(B$44/B53)*B$269-B341   <- as written in B346  fmt #,##0
        values: B=2755.068058, C=3987.293593, D=1457.163746, E=2006.243883, F=2075.69279, G=3509.318551, H=4386.615251, I=2179.91454, J=3455.275715, K=3727.540216, L=3622.72102, M=1348.340672, N=1096.128092, O=2082.172455, P=2391.823437, Q=1605.90306, R=1667.349606, S=4176.79984, T=2931.713502, U=4397.542499
[347] A="Scenario 3: Distributions would go unfunded"
    B:U  =(B$44/B53)*B$269-B342   <- as written in B347  fmt #,##0
        values: B=4858.962527, C=7278.869424, D=2296.334504, E=3380.158175, F=3515.616346, G=6343.752577, H=8061.421138, I=3725.644043, J=6231.484939, K=6763.211756, L=6561.481142, M=2081.923901, N=1582.778973, O=3530.65353, P=4140.537179, Q=2588.393097, R=2711.517147, S=7650.87499, T=5207.478723, U=8082.416322
[348] A="Overall"
    B:U  =sumproduct(B291:B293,B345:B347)   <- as written in B348  fmt #,##0
        values: B=4423.77666, C=6601.692868, D=2117.411439, E=3092.852743, F=3214.765097, G=5760.087705, H=7305.98941, I=3403.790024, J=5659.046831, K=6137.600966, L=5956.043414, M=1924.441897, N=1475.211461, O=3228.298563, P=3777.193846, Q=2380.264172, R=2491.075818, S=6936.497877, T=4737.441236, U=7324.885076
[350] A="Results after leverage / funging adjustment"
[352] A="Total units of value generated, after accounting for leverage/funging"
    B:U  =B348   <- as written in B352  fmt #,##0
        values: B=4423.77666, C=6601.692868, D=2117.411439, E=3092.852743, F=3214.765097, G=5760.087705, H=7305.98941, I=3403.790024, J=5659.046831, K=6137.600966, L=5956.043414, M=1924.441897, N=1475.211461, O=3228.298563, P=3777.193846, Q=2380.264172, R=2491.075818, S=6936.497877, T=4737.441236, U=7324.885076
[353] A="Units of value generated per dollar spent by New Incentives"
    B:U  =B352/B277   <- as written in B353  fmt #,##0.000
        values: B=0.0442377666, C=0.06601692868, D=0.02117411439, E=0.03092852743, F=0.03214765097, G=0.05760087705, H=0.0730598941, I=0.03403790024, J=0.05659046831, K=0.06137600966, L=0.05956043414, M=0.01924441897, N=0.01475211461, O=0.03228298563, P=0.03777193846, Q=0.02380264172, R=0.02491075818, S=0.06936497877, T=0.04737441236, U=0.07324885076
[355] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:U  =B353/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B355  fmt #,##0.0
        values: B=13.18745536, C=19.67991079, D=6.312088287, E=9.219917873, F=9.583343484, G=17.1710521, H=21.77944698, I=10.14683436, J=16.86984521, K=18.29643425, L=17.75520391, M=5.736838354, N=4.397664438, O=9.623687286, P=11.25996611, Q=7.095662811, R=7.425996762, S=20.67797793, T=14.12250203, U=21.83577572
[356] A="% change in cost-effectiveness from leverage and funging"
    B:U  =(B355-B272)/B272   <- as written in B356  fmt 0%
        values: B=0.6056868891, C=0.6556826612, D=0.4531046665, E=0.5416135441, F=0.5487672902, G=0.6413692917, H=0.6655186268, I=0.5614327818, J=0.637798919, K=0.6465552642, L=0.6440800659, M=0.4272668155, N=0.3458385681, O=0.550447253, P=0.579210985, Q=0.4821966724, R=0.4940332905, S=0.6607206814, T=0.6159291259, U=0.6656769271
[358] A="Cost per life saved estimates"
[359] A="Number of deaths averted, after supplemental charity-level adjustments"
    B:U  =B234   <- as written in B359  fmt #,##0
        values: B=37.08095147, C=56.19896741, D=18.00745425, E=25.95183857, F=26.92493477, G=48.65391953, H=62.33106424, I=28.70137391, J=47.64346361, K=52.34601879, L=51.05804943, M=16.52014271, N=12.78174058, O=27.19521464, P=32.40155982, Q=20.01796828, R=21.14359474, S=59.55407894, T=39.90006785, U=62.48441332
[360] A="Supplemental intervention-level adjustments that impact cost per life saved"
    B:U  =sumif('Supplemental intervention-level'!$N$90:$N$109,"Yes",'Supplemental intervention-level'!$M$90:$M$109)   <- as written in B360  fmt 0%
        values: B=0.061, C=0.061, D=0.061, E=0.061, F=0.061, G=0.061, H=0.061, I=0.061, J=0.061, K=0.061, L=0.061, M=0.061, N=0.061, O=0.061, P=0.061, Q=0.061, R=0.061, S=0.061, T=0.061, U=0.061
[361] A="Funging adjustment"
    B:U  =if(B356<0,B356,0)   <- as written in B361  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[362] A="Cost per life saved, after all adjustments"
    B:U  =sum(B44:B52)/(B359*(1+B360)*(1+B361))   <- as written in B362  fmt "$"#,##0
        values: B=5335.395171, C=3514.380836, D=10982.89728, E=7621.742663, F=7342.603118, G=4063.670918, H=3166.995945, I=6897.150816, J=4146.036565, K=3770.889318, L=3868.783563, M=11974.05489, N=15456.59641, O=7274.754975, P=6103.717316, Q=9873.30711, R=9355.638462, S=3315.79824, T=4958.25584, U=3159.104284
```
