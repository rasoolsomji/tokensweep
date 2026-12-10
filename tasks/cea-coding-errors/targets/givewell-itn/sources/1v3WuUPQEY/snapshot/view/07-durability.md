# Durability

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N:O="Nigeria" | P="Zambia" | Q:AC="Nigeria"
[3] A="Supplemental calculations for effective coverage years provided per net" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | N="GF states" | O="PMI states" | Q="Abia" | R="Anambra" | S="Bayelsa" | T="Borno" | U="Edo" | V="Ekiti" | W="Enugu" | X="FCT" | Y="Imo" | Z="Kogi" | AA="Lagos" | AB="Ondo" | AC="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AC  ='Main CEA'!F239   <- as written in F4
        values: F=xbenchmark, H=-, I=14.52683054, J=15.40929352, K=16.31792191, L=17.46647272, M=13.7276516, N=23.88780109, O=15.23918852, P=8.24394875, Q=19.48647881, R=7.089429813, S=14.57148898, T=18.03925933, U=9.861695031, V=15.12989594, W=9.489055484, X=14.90790508, Y=9.908934222, Z=18.45043611, AA=5.976111583, AB=11.28997602, AC=13.44414222
[5] A="Net durability for distributed ITNs"
[7] C="Effective coverage lost to physical decay"
[8] D="Condition of surviving ITNs in the 1st year following a distribution"
[9] E="Average proportion of surviving ITNs that are severely damaged in the 1st year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F40   <- as written in F9
        values: F=%, G=input, I=0.07090806877, J=0.02960350528, K=0.041, L=0.03356425264, M=0.03356425264, N=0.01702675264, O=0.01702675264, P=0.02960350528, Q=0.01702675264, R=0.01702675264, S=0.01702675264, T=0.01702675264, U=0.01702675264, V=0.01702675264, W=0.01702675264, X=0.01702675264, Y=0.01702675264, Z=0.01702675264, AA=0.01702675264, AB=0.01702675264, AC=0.01702675264
[10] E="Average proportion of surviving ITNs that are moderately damaged in the 1st year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F41   <- as written in F10
        values: F=%, G=input, I=0.07087210509, J=0.074047, K=0.073, L=0.07402462657, M=0.07402462657, N=0.067519, O=0.067519, P=0.074047, Q=0.067519, R=0.06753871808, S=0.06753871808, T=0.06753871808, U=0.06753871808, V=0.06753871808, W=0.06753871808, X=0.06753871808, Y=0.06753871808, Z=0.06753871808, AA=0.06753871808, AB=0.06753871808, AC=0.06753871808
[11] E="Average proportion of surviving ITNs that are in good condition in the 1st year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F42   <- as written in F11
        values: F=%, G=input, I=0.8582198261, J=0.8963736343, K=0.886, L=0.8924111208, M=0.8924111208, N=0.9154345293, O=0.9154345293, P=0.8963736343, Q=0.9154345293, R=0.9154345293, S=0.9154345293, T=0.9154345293, U=0.9154345293, V=0.9154345293, W=0.9154345293, X=0.9154345293, Y=0.9154345293, Z=0.9154345293, AA=0.9154345293, AB=0.9154345293, AC=0.9154345293
[12] D="Condition of surviving ITNs in the 2nd year following a distribution"
[13] E="Average proportion of surviving ITNs that are severely damaged in the 2nd year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F43   <- as written in F13
        values: F=%, G=input, I=0.2908735693, J=0.242290236, K=0.388, L=0.295745118, M=0.295745118, N=0.168207618, O=0.168207618, P=0.242290236, Q=0.168207618, R=0.168207618, S=0.168207618, T=0.168207618, U=0.168207618, V=0.168207618, W=0.168207618, X=0.168207618, Y=0.168207618, Z=0.168207618, AA=0.168207618, AB=0.168207618, AC=0.168207618
[14] E="Average proportion of surviving ITNs that are moderately damaged in the 2nd year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F44   <- as written in F14
        values: F=%, G=input, I=0.1637038019, J=0.175016, K=0.146, L=0.1714824312, M=0.1714824312, N=0.1834325, O=0.1834325, P=0.175016, Q=0.1834325, R=0.1834135703, S=0.1834135703, T=0.1834135703, U=0.1834135703, V=0.1834135703, W=0.1834135703, X=0.1834135703, Y=0.1834135703, Z=0.1834135703, AA=0.1834135703, AB=0.1834135703, AC=0.1834135703
[15] E="Average proportion of surviving ITNs that are in good condition in the 2nd year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F45   <- as written in F15
        values: F=%, G=input, I=0.5454226287, J=0.5827903649, K=0.466, L=0.5327724507, M=0.5327724507, N=0.6483788117, O=0.6483788117, P=0.5827903649, Q=0.6483788117, R=0.6483788117, S=0.6483788117, T=0.6483788117, U=0.6483788117, V=0.6483788117, W=0.6483788117, X=0.6483788117, Y=0.6483788117, Z=0.6483788117, AA=0.6483788117, AB=0.6483788117, AC=0.6483788117
[16] D="Condition of surviving ITNs in the 3rd year following a distribution"
[17] E="Average proportion of surviving ITNs that are severely damaged in the 3rd year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F46   <- as written in F17
        values: F=%, G=input, I=0.522099245, J=0.4879970624, K=0.746, L=0.5758297812, M=0.5758297812, N=0.3391172812, O=0.3391172812, P=0.4879970624, Q=0.3391172812, R=0.3391172812, S=0.3391172812, T=0.3391172812, U=0.3391172812, V=0.3391172812, W=0.3391172812, X=0.3391172812, Y=0.3391172812, Z=0.3391172812, AA=0.3391172812, AB=0.3391172812, AC=0.3391172812
[18] E="Average proportion of surviving ITNs that are moderately damaged in the 3rd year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F47   <- as written in F18
        values: F=%, G=input, I=0.1662162518, J=0.17825, K=0.095, L=0.1592973936, M=0.1592973936, N=0.2387953, O=0.2387953, P=0.17825, Q=0.2387953, R=0.2386423161, S=0.2386423161, T=0.2386423161, U=0.2386423161, V=0.2386423161, W=0.2386423161, X=0.2386423161, Y=0.2386423161, Z=0.2386423161, AA=0.2386423161, AB=0.2386423161, AC=0.2386423161
[19] E="Average proportion of surviving ITNs that are in good condition in the 3rd year following a distribution" | H="-"
    F:G,I:AC  =Inputs!F48   <- as written in F19
        values: F=%, G=input, I=0.3116845032, J=0.3339257776, K=0.159, L=0.2648728252, M=0.2648728252, N=0.4222404027, O=0.4222404027, P=0.3339257776, Q=0.4222404027, R=0.4222404027, S=0.4222404027, T=0.4222404027, U=0.4222404027, V=0.4222404027, W=0.4222404027, X=0.4222404027, Y=0.4222404027, Z=0.4222404027, AA=0.4222404027, AB=0.4222404027, AC=0.4222404027
[21] C="Effective coverage retained by damaged nets"
[22] E="Proportion of physical protective effect retained by severely damaged ITNs"
    F:AC  =Inputs!F51   <- as written in F22  fmt 0%
        values: F=%, G=input, H=0.1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[23] E="Proportion of physical protective effect retained by moderately damaged ITNs"
    F:AC  =Inputs!F52   <- as written in F23  fmt 0%
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[24] E="Proportion of physical protective effect retained by ITNs in good condition"
    F:AC  =Inputs!F53   <- as written in F24  fmt 0%
        values: F=%, G=input, H=0.9, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[25] E="Proportion of the full physical protection provided by newly distributed ITNs remaining in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =SUMPRODUCT(I9:I11,$H22:$H24)   <- as written in I25  fmt 0%
        values: I=0.8149247029, J=0.8467201214, K=0.838, L=0.8435387473, M=0.8435387473, N=0.8593532516, O=0.8593532516, P=0.8467201214, Q=0.8593532516, R=0.8593631107, S=0.8593631107, T=0.8593631107, U=0.8593631107, V=0.8593631107, W=0.8593631107, X=0.8593631107, Y=0.8593631107, Z=0.8593631107, AA=0.8593631107, AB=0.8593631107, AC=0.8593631107
[26] E="Proportion of the full physical protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =SUMPRODUCT(I13:I15,$H22:$H24)   <- as written in I26  fmt 0%
        values: I=0.6018196238, J=0.636248352, K=0.5312, L=0.5948109331, M=0.5948109331, N=0.6920779424, O=0.6920779424, P=0.636248352, Q=0.6920779424, R=0.6920684775, S=0.6920684775, T=0.6920684775, U=0.6920684775, V=0.6920684775, W=0.6920684775, X=0.6920684775, Y=0.6920684775, Z=0.6920684775, AA=0.6920684775, AB=0.6920684775, AC=0.6920684775
[27] E="Proportion of the full physical protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =SUMPRODUCT(I17:I19,$H22:$H24)   <- as written in I27  fmt 0%
        values: I=0.4158341033, J=0.4384579061, K=0.2652, L=0.3756172176, M=0.3756172176, N=0.5333257405, O=0.5333257405, P=0.4384579061, Q=0.5333257405, R=0.5332492486, S=0.5332492486, T=0.5332492486, U=0.5332492486, V=0.5332492486, W=0.5332492486, X=0.5332492486, Y=0.5332492486, Z=0.5332492486, AA=0.5332492486, AB=0.5332492486, AC=0.5332492486
[28] E="Physical decay rate of CTNs from the Pryce et al. 2018 trials compared to distributed ITNs"
    F:AC  =Inputs!F54   <- as written in F28
        values: F=%, G=input, H=0.6666666667, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[29] E="Average proportion of the full physical protection provided by newly distributed ITNs remaining in the 1st year following a distribution" [note] | F="%" | G="calc" | I:AC="-"
    H  =P25   <- as written in H29  fmt 0%
        values: H=0.8467201214
[30] E="Proportion of the full physical protection provided by newly distributed CTNs from the Pryce et al. 2018 trials remaining in the 1st year of the trials" | F="%" | G="calc" | I:AC="-"
    H  =1-((1-H29)*H28)   <- as written in H30  fmt 0%
        values: H=0.8978134143
[32] A="Contributions of physical decay to net effectiveness"
[34] C="ITN effectiveness in the absence of the physical component"
[35] E="Proportion of the protective effect of ITNs that would remain in the absence of the chemical content of the net"
    F:AC  =Inputs!F63   <- as written in F35
        values: F=%, G=input, H=0.3, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[36] E="Proportion of the protective effect of ITNs that would remain in the absence of the physical barrier created by the net"
    F:AC  =Inputs!F64   <- as written in F36
        values: F=%, G=input, H=0.15, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[38] C="Proportion of protection provided by each preventive mechanism"
[39] E="Proportion of the protective effect of nets that is solely attributable to the physical barrier of the net, in the absence of physical or chemical decay" | F="%" | G="calc" | I:AC="-"
    H  =H35   <- as written in H39  fmt 0%
        values: H=0.3
[40] E="Proportion of the protective effect of nets that is solely attributable to the insecticide content of the net, in the absence of physical or chemical decay" | F="%" | G="calc" | I:AC="-"
    H  =H36   <- as written in H40  fmt 0%
        values: H=0.15
[41] E="Proportion of the protective effect of nets that is jointly attributable to the physical barrier and insecticide content of the net, in the absence of physical or chemical decay" | F="%" | G="calc" | I:AC="-"
    H  =1-SUM(H39:H40)   <- as written in H41  fmt 0%
        values: H=0.55
[43] A="Effective coverage provided by distributed ITNs after accounting for physical decay"
[45] C="Effective coverage provided for each year following a distribution"
[46] E="Effective coverage provided by CTNs in each year following a distribution" | F="%" | G="calc" | I:AC="-"
    H  =(H30*H39)+H40+(H30*H41)   <- as written in H46  fmt 0%
        values: H=0.9131414021
[47] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =(I25*$H$39)+$H40+(I25*$H$41)   <- as written in I47  fmt 0%
        values: I=0.8426859975, J=0.8697121032, K=0.8623, L=0.8670079352, M=0.8670079352, N=0.8804502639, O=0.8804502639, P=0.8697121032, Q=0.8804502639, R=0.8804586441, S=0.8804586441, T=0.8804586441, U=0.8804586441, V=0.8804586441, W=0.8804586441, X=0.8804586441, Y=0.8804586441, Z=0.8804586441, AA=0.8804586441, AB=0.8804586441, AC=0.8804586441
[48] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =(I26*$H$39)+$H40+(I26*$H$41)   <- as written in I48  fmt 0%
        values: I=0.6615466802, J=0.6908110992, K=0.60152, L=0.6555892931, M=0.6555892931, N=0.738266251, O=0.738266251, P=0.6908110992, Q=0.738266251, R=0.7382582059, S=0.7382582059, T=0.7382582059, U=0.7382582059, V=0.7382582059, W=0.7382582059, X=0.7382582059, Y=0.7382582059, Z=0.7382582059, AA=0.7382582059, AB=0.7382582059, AC=0.7382582059
[49] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =(I27*$H$39)+$H40+(I27*$H$41)   <- as written in I49  fmt 0%
        values: I=0.5034589878, J=0.5226892202, K=0.37542, L=0.469274635, M=0.469274635, N=0.6033268794, O=0.6033268794, P=0.5226892202, Q=0.6033268794, R=0.6032618613, S=0.6032618613, T=0.6032618613, U=0.6032618613, V=0.6032618613, W=0.6032618613, X=0.6032618613, Y=0.6032618613, Z=0.6032618613, AA=0.6032618613, AB=0.6032618613, AC=0.6032618613
[51] A="Contributions of physical decay to net effectiveness"
[53] C="Proportion of protection provided by each preventive mechanism by year"
[54] D="Proportion of protection provided by each preventive mechanism in the 1st year"
[55] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =(I25*$H39)/I47   <- as written in I55  fmt 0%
        values: I=0.2901168544, J=0.292069106, K=0.2915458657, L=0.2918792481, M=0.2918792481, N=0.2928115148, O=0.2928115148, P=0.292069106, Q=0.2928115148, R=0.2928120871, S=0.2928120871, T=0.2928120871, U=0.2928120871, V=0.2928120871, W=0.2928120871, X=0.2928120871, Y=0.2928120871, Z=0.2928120871, AA=0.2928120871, AB=0.2928120871, AC=0.2928120871
[56] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =$H40/I47   <- as written in I56  fmt 0%
        values: I=0.1780022457, J=0.1724708665, K=0.1739533805, L=0.1730087972, M=0.1730087972, N=0.1703673747, O=0.1703673747, P=0.1724708665, Q=0.1703673747, R=0.1703657531, S=0.1703657531, T=0.1703657531, U=0.1703657531, V=0.1703657531, W=0.1703657531, X=0.1703657531, Y=0.1703657531, Z=0.1703657531, AA=0.1703657531, AB=0.1703657531, AC=0.1703657531
[57] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =1-SUM(I55:I56)   <- as written in I57  fmt 0%
        values: I=0.5318808998, J=0.5354600276, K=0.5345007538, L=0.5351119548, M=0.5351119548, N=0.5368211105, O=0.5368211105, P=0.5354600276, Q=0.5368211105, R=0.5368221597, S=0.5368221597, T=0.5368221597, U=0.5368221597, V=0.5368221597, W=0.5368221597, X=0.5368221597, Y=0.5368221597, Z=0.5368221597, AA=0.5368221597, AB=0.5368221597, AC=0.5368221597
[58] D="Proportion of protection provided by each preventive mechanism in the 2nd year"
[59] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =(I26*$H39)/I48   <- as written in I59  fmt 0%
        values: I=0.2729148109, J=0.2763049201, K=0.2649288469, L=0.2721876056, M=0.2721876056, N=0.2812310361, O=0.2812310361, P=0.2763049201, Q=0.2812310361, R=0.2812302547, S=0.2812302547, T=0.2812302547, U=0.2812302547, V=0.2812302547, W=0.2812302547, X=0.2812302547, Y=0.2812302547, Z=0.2812302547, AA=0.2812302547, AB=0.2812302547, AC=0.2812302547
[60] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =$H40/I48   <- as written in I60  fmt 0%
        values: I=0.2267413691, J=0.2171360596, K=0.2493682671, L=0.2288017842, M=0.2288017842, N=0.203178731, O=0.203178731, P=0.2171360596, Q=0.203178731, R=0.2031809451, S=0.2031809451, T=0.2031809451, U=0.2031809451, V=0.2031809451, W=0.2031809451, X=0.2031809451, Y=0.2031809451, Z=0.2031809451, AA=0.2031809451, AB=0.2031809451, AC=0.2031809451
[61] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =1-SUM(I59:I60)   <- as written in I61  fmt 0%
        values: I=0.50034382, J=0.5065590203, K=0.485702886, L=0.4990106102, M=0.4990106102, N=0.5155902329, O=0.5155902329, P=0.5065590203, Q=0.5155902329, R=0.5155888002, S=0.5155888002, T=0.5155888002, U=0.5155888002, V=0.5155888002, W=0.5155888002, X=0.5155888002, Y=0.5155888002, Z=0.5155888002, AA=0.5155888002, AB=0.5155888002, AC=0.5155888002
[62] D="Proportion of protection provided by each preventive mechanism in the 3rd year"
[63] E="Proportion of the protective effect of ITNs that is solely attributable to the physical barrier of the net in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =(I27*$H39)/I49   <- as written in I63  fmt 0%
        values: I=0.2477862825, J=0.2516550308, K=0.2119226466, L=0.2401262648, M=0.2401262648, N=0.2651924315, O=0.2651924315, P=0.2516550308, Q=0.2651924315, R=0.2651829742, S=0.2651829742, T=0.2651829742, U=0.2651829742, V=0.2651829742, W=0.2651829742, X=0.2651829742, Y=0.2651829742, Z=0.2651829742, AA=0.2651829742, AB=0.2651829742, AC=0.2651829742
[64] E="Proportion of the protective effect of ITNs that is solely attributable to the insecticide content of the net in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =$H40/I49   <- as written in I64  fmt 0%
        values: I=0.2979388662, J=0.2869774126, K=0.3995525012, L=0.3196422496, M=0.3196422496, N=0.248621444, O=0.248621444, P=0.2869774126, Q=0.248621444, R=0.2486482399, S=0.2486482399, T=0.2486482399, U=0.2486482399, V=0.2486482399, W=0.2486482399, X=0.2486482399, Y=0.2486482399, Z=0.2486482399, AA=0.2486482399, AB=0.2486482399, AC=0.2486482399
[65] E="Proportion of the protective effect of ITNs that is jointly attributable to the physical barrier and insecticide content of the net in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =1-SUM(I63:I64)   <- as written in I65  fmt 0%
        values: I=0.4542748513, J=0.4613675566, K=0.3885248522, L=0.4402314855, M=0.4402314855, N=0.4861861244, O=0.4861861244, P=0.4613675566, Q=0.4861861244, R=0.486168786, S=0.486168786, T=0.486168786, U=0.486168786, V=0.486168786, W=0.486168786, X=0.486168786, Y=0.486168786, Z=0.486168786, AA=0.486168786, AB=0.486168786, AC=0.486168786
```
