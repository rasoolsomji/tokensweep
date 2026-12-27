# Insecticide resistance

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation" | V="Malaria Consortium"
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N="Ghana" | O="Guinea" | P:Q="Nigeria" | R="South Sudan" | S="Togo" | T="Uganda" | U="Zambia" | V:AH="Nigeria"
[3] A="Supplemental calculations for the insecticide resistance adjustment" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | P="GF states" | Q="PMI states" | V="Abia" | W="Anambra" | X="Bayelsa" | Y="Borno" | Z="Edo" | AA="Ekiti" | AB="Enugu" | AC="FCT" | AD="Imo" | AE="Kogi" | AF="Lagos" | AG="Ondo" | AH="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AH  ='Main CEA'!F239   <- as written in F4
        values: F=xbenchmark, H=-, I=11.69648357, J=14.99934524, K=15.47104338, L=17.03192501, M=13.4441615, N=6.263384155, O=19.83900932, P=26.06005878, Q=15.38091501, R=13.81751614, S=9.191672825, T=21.30939782, U=8.709837798, V=17.07764648, W=7.608106722, X=14.47939377, Y=19.41460083, Z=9.799847742, AA=15.05153964, AB=9.444652476, AC=14.83791207, AD=9.866810079, AE=18.36011648, AF=5.714369176, AG=11.28997602, AH=13.4126089
[5] A="Insecticide resistance for standard nets"
[7] C="Resistance to pyrethroid insecticides"
[8] E="Projected mosquito mortality rate in pyrethroid bioassays"
    F:AH  =Inputs!F74   <- as written in F8
        values: F=%, G=input, H=-, I=0.334526, J=0.060716, K=0.30366, L=0.30366, M=0.30366, N=0.220025, O=0.143392, P=0.474206, Q=0.474206, R=0.379368, S=0.220025, T=0.345077, U=0.476942, V=0.474206, W=0.474206, X=0.474206, Y=0.474206, Z=0.474206, AA=0.474206, AB=0.474206, AC=0.474206, AD=0.474206, AE=0.474206, AF=0.474206, AG=0.474206, AH=0.474206
[9] E="Percentage loss in mosquito mortality as measured in pyrethroid bioassays" | F="%" | G="calc"
    I:AH  =I8-1   <- as written in I9  fmt 0%
        values: I=-0.665474, J=-0.939284, K=-0.69634, L=-0.69634, M=-0.69634, N=-0.779975, O=-0.856608, P=-0.525794, Q=-0.525794, R=-0.620632, S=-0.779975, T=-0.654923, U=-0.523058, V=-0.525794, W=-0.525794, X=-0.525794, Y=-0.525794, Z=-0.525794, AA=-0.525794, AB=-0.525794, AC=-0.525794, AD=-0.525794, AE=-0.525794, AF=-0.525794, AG=-0.525794, AH=-0.525794
[10]
    E:AH  =Inputs!E75   <- as written in E10
        values: E=Percentage point decline in insecticide …, F=pp, G=input, H=-, I=0.006, J=0.0075, K=0.006, L=0.006, M=0.006, N=0.006, O=0.0075, P=0.0045, Q=0.0045, R=0.006, S=0.006, T=0.006, U=0.0045, V=0.0045, W=0.0045, X=0.0045, Y=0.0045, Z=0.0045, AA=0.0045, AB=0.0045, AC=0.0045, AD=0.0045, AE=0.0045, AF=0.0045, AG=0.0045, AH=0.0045
[11] E="Percentage loss in effectiveness of pyrethroid insecticides on ITNs" | F="%" | G="calc" | H="-"
    I:AH  =(I9*I10)*100   <- as written in I11  fmt 0%
        values: I=-0.3992844, J=-0.704463, K=-0.417804, L=-0.417804, M=-0.417804, N=-0.467985, O=-0.642456, P=-0.2366073, Q=-0.2366073, R=-0.3723792, S=-0.467985, T=-0.3929538, U=-0.2353761, V=-0.2366073, W=-0.2366073, X=-0.2366073, Y=-0.2366073, Z=-0.2366073, AA=-0.2366073, AB=-0.2366073, AC=-0.2366073, AD=-0.2366073, AE=-0.2366073, AF=-0.2366073, AG=-0.2366073, AH=-0.2366073
[13] C="Proportion of protection provided by each preventive mechanism by year"
[14] D="Proportion of protection provided by each preventive mechanism in the 1st year"
[15] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 1st year following a distribution" | G="supp"
    F,H:AH  =Durability!F55   <- as written in F15
        values: F=%, H=-, I=0.2901168544, J=0.292069106, K=0.2915458657, L=0.2918792481, M=0.2918792481, N=0.292069106, O=0.2922333011, P=0.2928115148, Q=0.2928115148, R=0.292069106, S=0.2922333011, T=0.2915580702, U=0.292069106, V=0.2928115148, W=0.2928120871, X=0.2928120871, Y=0.2928120871, Z=0.2928120871, AA=0.2928120871, AB=0.2928120871, AC=0.2928120871, AD=0.2928120871, AE=0.2928120871, AF=0.2928120871, AG=0.2928120871, AH=0.2928120871
[16] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 1st year following a distribution" | G="supp"
    F,H:AH  =Durability!F56   <- as written in F16
        values: F=%, H=-, I=0.1780022457, J=0.1724708665, K=0.1739533805, L=0.1730087972, M=0.1730087972, N=0.1724708665, O=0.172005647, P=0.1703673747, Q=0.1703673747, R=0.1724708665, S=0.172005647, T=0.1739188011, U=0.1724708665, V=0.1703673747, W=0.1703657531, X=0.1703657531, Y=0.1703657531, Z=0.1703657531, AA=0.1703657531, AB=0.1703657531, AC=0.1703657531, AD=0.1703657531, AE=0.1703657531, AF=0.1703657531, AG=0.1703657531, AH=0.1703657531
[17] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 1st year following a distribution" | G="supp"
    F,H:AH  =Durability!F57   <- as written in F17
        values: F=%, H=-, I=0.5318808998, J=0.5354600276, K=0.5345007538, L=0.5351119548, M=0.5351119548, N=0.5354600276, O=0.5357610519, P=0.5368211105, Q=0.5368211105, R=0.5354600276, S=0.5357610519, T=0.5345231287, U=0.5354600276, V=0.5368211105, W=0.5368221597, X=0.5368221597, Y=0.5368221597, Z=0.5368221597, AA=0.5368221597, AB=0.5368221597, AC=0.5368221597, AD=0.5368221597, AE=0.5368221597, AF=0.5368221597, AG=0.5368221597, AH=0.5368221597
[18] D="Proportion of protection provided by each preventive mechanism in the 2nd year"
[19] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 2nd year following a distribution" | G="supp"
    F,H:AH  =Durability!F59   <- as written in F19
        values: F=%, H=-, I=0.2729148109, J=0.2763049201, K=0.2649288469, L=0.2721876056, M=0.2721876056, N=0.2763049201, O=0.2776230102, P=0.2812310361, Q=0.2812310361, R=0.2763049201, S=0.2779758456, T=0.2761778177, U=0.2763049201, V=0.2812310361, W=0.2812302547, X=0.2812302547, Y=0.2812302547, Z=0.2812302547, AA=0.2812302547, AB=0.2812302547, AC=0.2812302547, AD=0.2812302547, AE=0.2812302547, AF=0.2812302547, AG=0.2812302547, AH=0.2812302547
[20] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 2nd year following a distribution" | G="supp"
    F,H:AH  =Durability!F60   <- as written in F20
        values: F=%, H=-, I=0.2267413691, J=0.2171360596, K=0.2493682671, L=0.2288017842, M=0.2288017842, N=0.2171360596, O=0.2134014711, P=0.203178731, Q=0.203178731, R=0.2171360596, S=0.2124017707, T=0.2174961831, U=0.2171360596, V=0.203178731, W=0.2031809451, X=0.2031809451, Y=0.2031809451, Z=0.2031809451, AA=0.2031809451, AB=0.2031809451, AC=0.2031809451, AD=0.2031809451, AE=0.2031809451, AF=0.2031809451, AG=0.2031809451, AH=0.2031809451
[21] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 2nd year following a distribution" | G="supp"
    F,H:AH  =Durability!F61   <- as written in F21
        values: F=%, H=-, I=0.50034382, J=0.5065590203, K=0.485702886, L=0.4990106102, M=0.4990106102, N=0.5065590203, O=0.5089755187, P=0.5155902329, Q=0.5155902329, R=0.5065590203, S=0.5096223837, T=0.5063259992, U=0.5065590203, V=0.5155902329, W=0.5155888002, X=0.5155888002, Y=0.5155888002, Z=0.5155888002, AA=0.5155888002, AB=0.5155888002, AC=0.5155888002, AD=0.5155888002, AE=0.5155888002, AF=0.5155888002, AG=0.5155888002, AH=0.5155888002
[22] D="Proportion of protection provided by each preventive mechanism in the 3rd year"
[23] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 3rd year following a distribution" | G="supp"
    F,H:AH  =Durability!F63   <- as written in F23
        values: F=%, H=-, I=0.2477862825, J=0.2516550308, K=0.2119226466, L=0.2401262648, M=0.2401262648, N=0.2516550308, O=0.2528048009, P=0.2651924315, Q=0.2651924315, R=0.2516550308, S=0.2555554997, T=0.2528048009, U=0.2516550308, V=0.2651924315, W=0.2651829742, X=0.2651829742, Y=0.2651829742, Z=0.2651829742, AA=0.2651829742, AB=0.2651829742, AC=0.2651829742, AD=0.2651829742, AE=0.2651829742, AF=0.2651829742, AG=0.2651829742, AH=0.2651829742
[24] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 3rd year following a distribution" | G="supp"
    F,H:AH  =Durability!F64   <- as written in F24
        values: F=%, H=-, I=0.2979388662, J=0.2869774126, K=0.3995525012, L=0.3196422496, M=0.3196422496, N=0.2869774126, O=0.2837197307, P=0.248621444, Q=0.248621444, R=0.2869774126, S=0.2759260842, T=0.2837197307, U=0.2869774126, V=0.248621444, W=0.2486482399, X=0.2486482399, Y=0.2486482399, Z=0.2486482399, AA=0.2486482399, AB=0.2486482399, AC=0.2486482399, AD=0.2486482399, AE=0.2486482399, AF=0.2486482399, AG=0.2486482399, AH=0.2486482399
[25] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 3rd year following a distribution" | G="supp"
    F,H:AH  =Durability!F65   <- as written in F25
        values: F=%, H=-, I=0.4542748513, J=0.4613675566, K=0.3885248522, L=0.4402314855, M=0.4402314855, N=0.4613675566, O=0.4634754683, P=0.4861861244, Q=0.4861861244, R=0.4613675566, S=0.4685184161, T=0.4634754683, U=0.4613675566, V=0.4861861244, W=0.486168786, X=0.486168786, Y=0.486168786, Z=0.486168786, AA=0.486168786, AB=0.486168786, AC=0.486168786, AD=0.486168786, AE=0.486168786, AF=0.486168786, AG=0.486168786, AH=0.486168786
[27] C="Proportion of net effectiveness lost due to insecticide resistance for standard ITNs"
[28] E="Insecticide resistance adjustment for standard ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =(I15+(I16*(1+I11))+(I17*(1+I11)))-1   <- as written in I28  fmt 0%
        values: I=-0.2834452658, J=-0.4987111214, K=-0.2959949711, L=-0.2958556826, M=-0.2958556826, N=-0.3313010394, O=-0.4547089623, P=-0.1673259581, Q=-0.1673259581, R=-0.26361874, S=-0.3312241986, T=-0.2783849484, U=-0.1666300129, V=-0.1673259581, W=-0.1673258227, X=-0.1673258227, Y=-0.1673258227, Z=-0.1673258227, AA=-0.1673258227, AB=-0.1673258227, AC=-0.1673258227, AD=-0.1673258227, AE=-0.1673258227, AF=-0.1673258227, AG=-0.1673258227, AH=-0.1673258227
[29] E="Insecticide resistance adjustment for standard ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =(I19+(I20*(1+I11))+(I21*(1+I11)))-1   <- as written in I29  fmt 0%
        values: I=-0.2903137735, J=-0.509816407, K=-0.307115668, L=-0.3040829296, M=-0.3040829296, N=-0.3386784419, O=-0.4640954314, P=-0.1700659839, Q=-0.1700659839, R=-0.2694889949, S=-0.3378964739, T=-0.284428677, U=-0.1703405255, V=-0.1700659839, W=-0.1700661688, X=-0.1700661688, Y=-0.1700661688, Z=-0.1700661688, AA=-0.1700661688, AB=-0.1700661688, AC=-0.1700661688, AD=-0.1700661688, AE=-0.1700661688, AF=-0.1700661688, AG=-0.1700661688, AH=-0.1700661688
[30] E="Insecticide resistance adjustment for standard ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =(I23+(I24*(1+I11))+(I25*(1+I11)))-1   <- as written in I30  fmt 0%
        values: I=-0.3003472029, J=-0.527181342, K=-0.3292618705, L=-0.317478286, M=-0.317478286, N=-0.3502142204, O=-0.4800400388, P=-0.1738608348, Q=-0.1738608348, R=-0.2786681009, S=-0.3483888595, T=-0.2936131928, U=-0.1761425203, V=-0.1738608348, W=-0.1738630725, X=-0.1738630725, Y=-0.1738630725, Z=-0.1738630725, AA=-0.1738630725, AB=-0.1738630725, AC=-0.1738630725, AD=-0.1738630725, AE=-0.1738630725, AF=-0.1738630725, AG=-0.1738630725, AH=-0.1738630725
[32] A="Insecticide resistance for PBO nets"
[34] C="Resistance to pyrethroid insecticides plus a piperonyl-butoxide (PBO) synergist"
[35] E="Projected mosquito mortality rate found in bioassays of pyrethroid plus PBO"
    F:AH  =Inputs!F78   <- as written in F35
        values: F=%, G=input, H=-, I=0.823884, J=0.588386, K=0.810525, L=0.810525, M=0.810525, N=0.766066, O=0.70698, P=0.872036, Q=0.872036, R=0.841244, S=0.766066, T=0.82817, U=0.87283, V=0.872036, W=0.872036, X=0.872036, Y=0.872036, Z=0.872036, AA=0.872036, AB=0.872036, AC=0.872036, AD=0.872036, AE=0.872036, AF=0.872036, AG=0.872036, AH=0.872036
[36] E="Initial proportion of resistance that remains when using PBO" | F="%" | G="calc" | H="-"
    I:AH  =(1-I35)/(1-I8)   <- as written in I36  fmt 0%
        values: I=0.2646474543, J=0.4382210279, K=0.2721012724, L=0.2721012724, M=0.2721012724, N=0.2999249976, O=0.3420701184, P=0.2433728799, Q=0.2433728799, R=0.2557973163, S=0.2999249976, T=0.262366721, U=0.2431279132, V=0.2433728799, W=0.2433728799, X=0.2433728799, Y=0.2433728799, Z=0.2433728799, AA=0.2433728799, AB=0.2433728799, AC=0.2433728799, AD=0.2433728799, AE=0.2433728799, AF=0.2433728799, AG=0.2433728799, AH=0.2433728799
[37]
    E:AH  =Inputs!E79   <- as written in E37
        values: E=Adjustment for PBO washout in the 1st ye…, F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[38]
    E:AH  =Inputs!E80   <- as written in E38
        values: E=Adjustment for PBO washout in the 2nd ye…, F=%, G=input, H=-0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[39]
    E:AH  =Inputs!E81   <- as written in E39
        values: E=Adjustment for PBO washout in the 3rd ye…, F=%, G=input, H=-0.4, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[41] C="Proportion of net effectiveness lost due to insecticide resistance for PBO nets"
[42] E="Insecticide resistance adjustment for PBO nets in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I28*(1-((1-I$36)*(1+$H37)))   <- as written in I42  fmt 0%
        values: I=-0.07501306804, J=-0.2185457003, K=-0.08054060826, L=-0.08050270768, M=-0.08050270768, N=-0.09936546346, O=-0.1555423486, P=-0.04072260029, Q=-0.04072260029, R=-0.06743296621, S=-0.09934241697, T=-0.07303894608, U=-0.04051240731, V=-0.04072260029, W=-0.04072256734, X=-0.04072256734, Y=-0.04072256734, Z=-0.04072256734, AA=-0.04072256734, AB=-0.04072256734, AC=-0.04072256734, AD=-0.04072256734, AE=-0.04072256734, AF=-0.04072256734, AG=-0.04072256734, AH=-0.04072256734
[43] E="Insecticide resistance adjustment for PBO nets in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I29*(1-((1-I$36)*(1+$H38)))   <- as written in I43  fmt 0%
        values: I=-0.1195273956, J=-0.2806930974, K=-0.1282763848, L=-0.1270096676, M=-0.1270096676, N=-0.1489981931, O=-0.2198216296, P=-0.06712475538, Q=-0.06712475538, R=-0.1090454483, S=-0.1486541741, T=-0.1165854309, U=-0.06719973429, V=-0.06712475538, W=-0.06712482836, X=-0.06712482836, Y=-0.06712482836, Z=-0.06712482836, AA=-0.06712482836, AB=-0.06712482836, AC=-0.06712482836, AD=-0.06712482836, AE=-0.06712482836, AF=-0.06712482836, AG=-0.06712482836, AH=-0.06712482836
[44] E="Insecticide resistance adjustment for PBO nets in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I30*(1-((1-I$36)*(1+$H39)))   <- as written in I44  fmt 0%
        values: I=-0.1678305547, J=-0.3494857066, K=-0.1854602926, L=-0.1788230618, M=-0.1788230618, N=-0.2031084877, O=-0.2905404273, P=-0.09493214116, Q=-0.09493214116, R=-0.1542367718, S=-0.2020498605, T=-0.1636658755, U=-0.09615210614, V=-0.09493214116, W=-0.09493336298, X=-0.09493336298, Y=-0.09493336298, Z=-0.09493336298, AA=-0.09493336298, AB=-0.09493336298, AC=-0.09493336298, AD=-0.09493336298, AE=-0.09493336298, AF=-0.09493336298, AG=-0.09493336298, AH=-0.09493336298
[46] A="Insecticide resistance for Dual AI nets"
[48] C="Proportion of net effectiveness lost due to insecticide resistance for chlorfenapyr nets"
[49]
    E:AH  =Inputs!E84   <- as written in E49
        values: E=Insecticide resistance adjustment for ch…, F=%, G=input, H=-0.05, I=-, J=, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[50]
    E:AH  =Inputs!E85   <- as written in E50
        values: E=Insecticide resistance adjustment for ch…, F=%, G=input, H=-0.05, I=-, J=, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[51]
    E:AH  =Inputs!E86   <- as written in E51
        values: E=Insecticide resistance adjustment for ch…, F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[53] C="Proportion of net effectiveness lost due to insecticide resistance for other dual AI nets"
[54] E="Insecticide resistance adjustment for other dual AI nets in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I28   <- as written in I54  fmt 0%
        values: I=-0.2834452658, J=-0.4987111214, K=-0.2959949711, L=-0.2958556826, M=-0.2958556826, N=-0.3313010394, O=-0.4547089623, P=-0.1673259581, Q=-0.1673259581, R=-0.26361874, S=-0.3312241986, T=-0.2783849484, U=-0.1666300129, V=-0.1673259581, W=-0.1673258227, X=-0.1673258227, Y=-0.1673258227, Z=-0.1673258227, AA=-0.1673258227, AB=-0.1673258227, AC=-0.1673258227, AD=-0.1673258227, AE=-0.1673258227, AF=-0.1673258227, AG=-0.1673258227, AH=-0.1673258227
[55] E="Insecticide resistance adjustment for other dual AI nets in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I29   <- as written in I55  fmt 0%
        values: I=-0.2903137735, J=-0.509816407, K=-0.307115668, L=-0.3040829296, M=-0.3040829296, N=-0.3386784419, O=-0.4640954314, P=-0.1700659839, Q=-0.1700659839, R=-0.2694889949, S=-0.3378964739, T=-0.284428677, U=-0.1703405255, V=-0.1700659839, W=-0.1700661688, X=-0.1700661688, Y=-0.1700661688, Z=-0.1700661688, AA=-0.1700661688, AB=-0.1700661688, AC=-0.1700661688, AD=-0.1700661688, AE=-0.1700661688, AF=-0.1700661688, AG=-0.1700661688, AH=-0.1700661688
[56] E="Insecticide resistance adjustment for other dual AI nets in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I30   <- as written in I56  fmt 0%
        values: I=-0.3003472029, J=-0.527181342, K=-0.3292618705, L=-0.317478286, M=-0.317478286, N=-0.3502142204, O=-0.4800400388, P=-0.1738608348, Q=-0.1738608348, R=-0.2786681009, S=-0.3483888595, T=-0.2936131928, U=-0.1761425203, V=-0.1738608348, W=-0.1738630725, X=-0.1738630725, Y=-0.1738630725, Z=-0.1738630725, AA=-0.1738630725, AB=-0.1738630725, AC=-0.1738630725, AD=-0.1738630725, AE=-0.1738630725, AF=-0.1738630725, AG=-0.1738630725, AH=-0.1738630725
[58] A="Insecticide resistance adjustment"
[60] C="Breakdown of nets purchased"
[61] E="Expected proportion of standard ITNs purchased for distributions"
    F:AH  =Inputs!F92   <- as written in F61
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0.81, S=0.5, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[62] E="Expected proportion of PBO nets purchased for distributions"
    F:AH  =Inputs!F89   <- as written in F62
        values: F=%, G=input, H=-, I=0.42, J=0, K=0.1, L=1, M=1, N=0, O=0.79, P=1, Q=0.24, R=0.19, S=0.5, T=1, U=1, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[63] E="Expected proportion of chlorfenapyr nets purchased for distributions"
    F:AH  =Inputs!F90   <- as written in F63
        values: F=%, G=input, H=-, I=0.58, J=1, K=0.9, L=0, M=0, N=1, O=0.21, P=0, Q=0.76, R=0, S=0, T=0, U=0, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1
[64] E="Expected proportion of other Dual AI nets purchased for distributions"
    F:AH  =Inputs!F91   <- as written in F64
        values: F=%, G=input, H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[66] C="Final insecticide resistance adjustment"
[67] E="Insecticide resistance adjustment for distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =SUMPRODUCT({I28,I42,$H49,I54},{I$61,I$62,I$63,I$64})   <- as written in I67  fmt 0%
        values: I=-0.06050548858, J=-0.05, K=-0.05305406083, L=-0.08050270768, M=-0.08050270768, N=-0.05, O=-0.1333784554, P=-0.04072260029, Q=-0.04777342407, R=-0.226343443, S=-0.2152833078, T=-0.07303894608, U=-0.04051240731, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05
[68] E="Insecticide resistance adjustment for distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =SUMPRODUCT({I29,I43,$H50,I55},{I$61,I$62,I$63,I$64})   <- as written in I68  fmt 0%
        values: I=-0.07920150614, J=-0.05, K=-0.05782763848, L=-0.1270096676, M=-0.1270096676, N=-0.05, O=-0.1841590874, P=-0.06712475538, Q=-0.05410994129, R=-0.239004721, S=-0.243275324, T=-0.1165854309, U=-0.06719973429, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05
[69] E="Insecticide resistance adjustment for distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =SUMPRODUCT({I30,I44,$H51,I56},{I$61,I$62,I$63,I$64})   <- as written in I69  fmt 0%
        values: I=-0.09948883299, J=-0.05, K=-0.06354602926, L=-0.1788230618, M=-0.1788230618, N=-0.05, O=-0.2400269376, P=-0.09493214116, Q=-0.06078371388, R=-0.2550261484, S=-0.27521936, T=-0.1636658755, U=-0.09615210614, V=-0.05, W=-0.05, X=-0.05, Y=-0.05, Z=-0.05, AA=-0.05, AB=-0.05, AC=-0.05, AD=-0.05, AE=-0.05, AF=-0.05, AG=-0.05, AH=-0.05
```
