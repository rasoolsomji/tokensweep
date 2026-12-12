# Coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N:O="Nigeria" | P="Zambia" | Q:AC="Nigeria"
[3] A="Supplemental calculations for effective coverage years provided per net" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | N="GF states" | O="PMI states" | Q="Abia" | R="Anambra" | S="Bayelsa" | T="Borno" | U="Edo" | V="Ekiti" | W="Enugu" | X="FCT" | Y="Imo" | Z="Kogi" | AA="Lagos" | AB="Ondo" | AC="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F  ='Main CEA'!F254   <- as written in F4  (pattern 1 of 2 in this row)
        values: F=
    H:AC  ='Main CEA'!H239   <- as written in H4  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=-, I=14.52683054, J=15.40929352, K=16.31792191, L=17.46647272, M=13.7276516, N=23.88780109, O=15.23918852, P=8.24394875, Q=19.48647881, R=7.089429813, S=14.57148898, T=18.03925933, U=9.861695031, V=15.12989594, W=9.489055484, X=14.90790508, Y=9.908934222, Z=18.45043611, AA=5.976111583, AB=11.28997602, AC=13.44414222
[5] A="Coverage increases in the Pryce et al. 2018 trials"
[7] C="Net coverage in the Pryce et al. 2018 trials"
[8] E="Proportion of people sleeping under CTNs in the control groups of the trials from the Pryce et al. 2018 meta-analysis"
    F:AC  =Inputs!F97   <- as written in F8
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[9] E="Proportion of people sleeping under CTNs in the treatment groups of the trials from the Pryce et al. 2018 meta-analysis"
    F:AC  =Inputs!F98   <- as written in F9
        values: F=%, G=input, H=0.71894, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[11] C="Effective net coverage after accounting for attrition and net durability"
[12] E="Percentage of nets remaining in use one year after the CTN distributions in trials from the Pryce et al. 2018 meta-analysis"
    F:AC  =Inputs!F101   <- as written in F12
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[13] E="Proportion of the full physical protection provided by newly distributed CTNs from the Pryce et al. 2018 trials remaining in the 1st year of the trials" | G="supp"
    F,H:AC  =Durability!F30   <- as written in F13
        values: F=%, H=0.8978134143, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[15] C="Increase in effective net coverage"
[16] E="Effective net coverage rate for the control groups" | F="%" | G="calc" | I:AC="-"
    H  =H8*H12*H13   <- as written in H16  fmt 0%
        values: H=0.04489067071
[17] E="Effective net coverage rate for the treatment groups" | F="ppt" | G="calc" | I:AC="-"
    H  =H9*H12*H13   <- as written in H17  fmt 0%
        values: H=0.645473976
[18] E="Difference in effective coverage between the treatment groups and the control groups of the Pryce et al. 2018 meta-analysis trials" | F="ppt" | G="calc" | I:AC="-"
    H  =H17-H16   <- as written in H18  fmt 0%
        values: H=0.6005833053
[20] A="ITN coverage achieved by a distribution"
[22] C="Effective coverage achieved in the 1st year following a distribution"
[23] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:AC  ='Main CEA'!F44   <- as written in F23
        values: F=%, H=-, I=0.7379880336, J=0.7609371142, K=0.8705483507, L=0.7006331011, M=0.8705483507, N=0.7754223644, O=0.7754223644, P=0.7735558833, Q=0.6435830238, R=0.5065890302, S=0.8089169146, T=0.8847395075, U=0.4853073716, V=0.5765297576, W=0.4902267499, X=0.800468417, Y=0.3001890242, Z=0.7795075873, AA=0.6159917277, AB=0.5757811566, AC=0.607008515
[24] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution"
    F:AC  =Inputs!F102   <- as written in F24
        values: F=%, G=input, H=-, I=0.8567165176, J=0.8680376144, K=0.8998462603, L=0.8941858031, M=0.8941858031, N=0.8831102534, O=0.8831102534, P=0.8680376144, Q=0.8831102534, R=0.8831102534, S=0.8831102534, T=0.8831102534, U=0.8831102534, V=0.8831102534, W=0.8831102534, X=0.8831102534, Y=0.8831102534, Z=0.8831102534, AA=0.8831102534, AB=0.8831102534, AC=0.8831102534
[25] E="Proportion of people under age 5 sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =I23*I24   <- as written in I25  fmt 0%
        values: I=0.6322465381, J=0.6605220373, K=0.7833596778, L=0.6264961722, M=0.7784319761, N=0.6847834407, O=0.6847834407, P=0.6714756035, Q=0.5683547672, R=0.4473739668, S=0.7143628214, T=0.7813225306, U=0.4285799159, V=0.5091393403, W=0.4329242694, X=0.7069018665, Y=0.2651000053, Z=0.688391143, AA=0.5439886107, AB=0.5084782431, AC=0.5360554435
[26]
    E:AC  =Durability!E47   <- as written in E26
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.8426859975, J=0.8697121032, K=0.8623, L=0.8670079352, M=0.8670079352, N=0.8804502639, O=0.8804502639, P=0.8697121032, Q=0.8804502639, R=0.8804586441, S=0.8804586441, T=0.8804586441, U=0.8804586441, V=0.8804586441, W=0.8804586441, X=0.8804586441, Y=0.8804586441, Z=0.8804586441, AA=0.8804586441, AB=0.8804586441, AC=0.8804586441
[27] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:AC  =I25*I26   <- as written in I27  fmt 0%
        values: I=0.5327853046, J=0.5744640102, K=0.6754910502, L=0.5431771527, M=0.6749067003, N=0.6029177611, O=0.6029177611, P=0.5839904594, Q=0.5004081048, R=0.3938942762, S=0.6289669211, T=0.6879221759, U=0.3773468916, V=0.4482761332, W=0.3811719152, X=0.6223978589, Y=0.2334095912, Z=0.6060999323, AA=0.4789594746, AB=0.4476940644, AC=0.4719746489
[29] C="Effective coverage achieved in the 2nd year following a distribution"
[30] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:AC  ='Main CEA'!F44   <- as written in F30  fmt 0%
        values: F=%, H=-, I=0.7379880336, J=0.7609371142, K=0.8705483507, L=0.7006331011, M=0.8705483507, N=0.7754223644, O=0.7754223644, P=0.7735558833, Q=0.6435830238, R=0.5065890302, S=0.8089169146, T=0.8847395075, U=0.4853073716, V=0.5765297576, W=0.4902267499, X=0.800468417, Y=0.3001890242, Z=0.7795075873, AA=0.6159917277, AB=0.5757811566, AC=0.607008515
[31] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution"
    F:AC  =Inputs!F103   <- as written in F31
        values: F=%, G=input, H=-, I=0.7011394415, J=0.7150553857, K=0.6728343405, L=0.6771532179, M=0.6771532179, N=0.7821520528, O=0.7821520528, P=0.7150553857, Q=0.7821520528, R=0.7821520528, S=0.7821520528, T=0.7821520528, U=0.7821520528, V=0.7821520528, W=0.7821520528, X=0.7821520528, Y=0.7821520528, Z=0.7821520528, AA=0.7821520528, AB=0.7821520528, AC=0.7821520528
[32] E="Proportion of people under age 5 sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =I30*I31   <- as written in I32  fmt 0%
        values: I=0.5174325177, J=0.5441121817, K=0.5857348255, L=0.474435959, M=0.589494617, N=0.6064981941, O=0.6064981941, P=0.5531353005, Q=0.5033797832, R=0.3962296499, S=0.6326960253, T=0.692000822, U=0.3795841569, V=0.4509339334, W=0.3834318588, X=0.6260880155, Y=0.2347934615, Z=0.6096934596, AA=0.4817991943, AB=0.4503484136, AC=0.4747729561
[33]
    E:AC  =Durability!E48   <- as written in E33
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.6615466802, J=0.6908110992, K=0.60152, L=0.6555892931, M=0.6555892931, N=0.738266251, O=0.738266251, P=0.6908110992, Q=0.738266251, R=0.7382582059, S=0.7382582059, T=0.7382582059, U=0.7382582059, V=0.7382582059, W=0.7382582059, X=0.7382582059, Y=0.7382582059, Z=0.7382582059, AA=0.7382582059, AB=0.7382582059, AC=0.7382582059
[34] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:AC  =I32*I33   <- as written in I34  fmt 0%
        values: I=0.3423057643, J=0.3758787343, K=0.3523312122, L=0.311035135, M=0.3864663593, N=0.447757148, O=0.447757148, P=0.3821120049, Q=0.3716283054, R=0.2925197905, S=0.4670930325, T=0.5108752853, U=0.2802311187, V=0.3329056767, W=0.2830717162, X=0.4622146151, Y=0.1733381997, Z=0.4501111996, AA=0.3556922088, AB=0.3324734118, AC=0.3505050307
[36] C="Effective coverage achieved in the 3rd year following a distribution"
[37] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:AC  ='Main CEA'!F44   <- as written in F37  fmt 0%
        values: F=%, H=-, I=0.7379880336, J=0.7609371142, K=0.8705483507, L=0.7006331011, M=0.8705483507, N=0.7754223644, O=0.7754223644, P=0.7735558833, Q=0.6435830238, R=0.5065890302, S=0.8089169146, T=0.8847395075, U=0.4853073716, V=0.5765297576, W=0.4902267499, X=0.800468417, Y=0.3001890242, Z=0.7795075873, AA=0.6159917277, AB=0.5757811566, AC=0.607008515
[38] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution"
    F:AC  =Inputs!F104   <- as written in F38
        values: F=%, G=input, H=-, I=0.5623015013, J=0.5778753664, K=0.4730845679, L=0.502251753, M=0.502251753, N=0.6793240985, O=0.6793240985, P=0.5778753664, Q=0.6793240985, R=0.6793240985, S=0.6793240985, T=0.6793240985, U=0.6793240985, V=0.6793240985, W=0.6793240985, X=0.6793240985, Y=0.6793240985, Z=0.6793240985, AA=0.6793240985, AB=0.6793240985, AC=0.6793240985
[39] E="Proportion of people under age 5 sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =I37*I38   <- as written in I39  fmt 0%
        values: I=0.4149717792, J=0.4397268137, K=0.4118429904, L=0.3518942032, M=0.4372344352, N=0.5267630987, O=0.5267630987, P=0.4470188895, Q=0.4372014575, R=0.3441381363, S=0.5495167538, T=0.6010248683, U=0.3296809927, V=0.3916505579, W=0.333022845, X=0.5437774857, Y=0.2039256383, Z=0.529538289, AA=0.4184580251, AB=0.3911420151, AC=0.4123555122
[40]
    E:AC  =Durability!E49   <- as written in E40
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.5034589878, J=0.5226892202, K=0.37542, L=0.469274635, M=0.469274635, N=0.6033268794, O=0.6033268794, P=0.5226892202, Q=0.6033268794, R=0.6032618613, S=0.6032618613, T=0.6032618613, U=0.6032618613, V=0.6032618613, W=0.6032618613, X=0.6032618613, Y=0.6032618613, Z=0.6032618613, AA=0.6032618613, AB=0.6032618613, AC=0.6032618613
[41] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:AC  =I39*I40   <- as written in I41  fmt 0%
        values: I=0.2089212719, J=0.2298404653, K=0.1546140954, L=0.1651350238, M=0.20518303, N=0.3178103365, O=0.3178103365, P=0.2336519548, Q=0.263775391, R=0.2076054126, S=0.3315024997, T=0.3625753808, U=0.1988839693, V=0.2362678445, W=0.2008999813, X=0.3280402182, Y=0.1230205601, Z=0.3194502539, AA=0.2524397671, AB=0.2359610601, AC=0.2487583538
[43] A="ITN coverage in the counterfactual"
[45] C="ITN coverage achieved through routine channels"
[46] E="Proportion of infants in targeted areas whose mothers received an ITN at an ANC visit"
    F:AC  =Inputs!F107   <- as written in F46
        values: F=%, G=input, H=-, I=-, J=0.67, K=0.53093, L=0.53093, M=0.53093, N=-, O=-, P=-, Q=0.28, R=0.6304, S=0.34176, T=0.28, U=0.57152, V=0.59648, W=0.62208, X=0.09, Y=0.60032, Z=0.07, AA=0.62144, AB=0.54528, AC=0.5696
[47] E="Proportion of infants in targeted areas who receive an ITN at an EPI visit"
    F:AC  =Inputs!F108   <- as written in F47
        values: F=%, G=input, H=-, I=-, J=0.47, K=0.35401, L=0.35401, M=0.35401, N=-, O=-, P=-, Q=0.38, R=0.3822, S=0.3822, T=0.2, U=0.3822, V=0.3822, W=0.3822, X=0.09, Y=0.3822, Z=0.04, AA=0.3822, AB=0.3822, AC=0.3822
[48] E="Maximum possible proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit" | F="%" | G="calc" | H="-"
    I:P  =iferror(MIN(1,I46/I47),"-")   <- as written in I48  (pattern 1 of 2 in this row)  fmt 0%
        values: I=-, J=1, K=1, L=1, M=1, N=-, O=-, P=-
    Q:AC  =MIN(1,Q46/Q47)   <- as written in Q48  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.7368421053, R=1, S=0.8941915228, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1
[49] E="Implied proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit, assuming independence between ANC and EPI coverage" | F="%" | G="calc" | H="-"
    I:AC  =I46   <- as written in I49  fmt 0
        values: I=-, J=0.67, K=0.53093, L=0.53093, M=0.53093, N=-, O=-, P=-, Q=0.28, R=0.6304, S=0.34176, T=0.28, U=0.57152, V=0.59648, W=0.62208, X=0.09, Y=0.60032, Z=0.07, AA=0.62144, AB=0.54528, AC=0.5696
[50] E="Assumed correlation between ITN coverage from ANC visits and EPI visits"
    F:AC  =Inputs!F109   <- as written in F50
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[51] E="Proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit" | F="%" | G="calc" | H="-"
    I:P  =iferror(I49+((I48-I49)*$H50),"-")   <- as written in I51  (pattern 1 of 2 in this row)
        values: I=-, J=0.835, K=0.765465, L=0.765465, M=0.765465, N=-, O=-, P=-
    Q:AC  =Q49+((Q48-Q49)*$H50)   <- as written in Q51  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.5084210526, R=0.8152, S=0.6179757614, T=0.64, U=0.78576, V=0.79824, W=0.81104, X=0.545, Y=0.80016, Z=0.535, AA=0.81072, AB=0.77264, AC=0.7848
[52]
    E:P  =Inputs!E110   <- as written in E52
        values: E=Adjustment for proportion of infants wit…, F=%, G=input, H=-, I=-0.15, J=0, K=0, L=0, M=0, N=0, O=-0.15, P=0.2
[53] E="Proportion of infants who have access to an ITN received at an ANC or EPI visit" | F="%" | G="calc" | H="-"
    I:P  =iferror((I46+(I47*(1-I51)))*(1+I52),($K$46+($K$47*(1-$K$51)))*(1+I52))   <- as written in I53  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.521864075, J=0.74755, K=0.6139577354, L=0.6139577354, M=0.6139577354, N=0.6139577354, O=0.521864075, P=0.7367492824
    Q:AC  =Q46+(Q47*(1-Q51))   <- as written in Q53  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.4668, R=0.70103056, S=0.487769664, T=0.352, U=0.653402528, V=0.673592672, W=0.694300512, X=0.13095, Y=0.676698848, Z=0.0886, AA=0.693782816, AB=0.632176992, AC=0.65184944
[55] C="Effective coverage provided by ITNs received through routine channels"
[56]
    E:AC  =Inputs!E24   <- as written in E56
        values: E=Proportion of distributed ITNs that are …, F=%, G=input, H=-, I=0.68011, J=0.645514, K=0.75403, L=0.62, M=0.75403, N=0.72508, O=0.72508, P=0.7, Q=0.6018, R=0.4737, S=0.7564, T=0.8273, U=0.4538, V=0.5391, W=0.4584, X=0.7485, Y=0.2807, Z=0.7289, AA=0.576, AB=0.5384, AC=0.5676
[57] E="Average proportion of ITNs that remain in use over the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =AVERAGE(I24,I31,I38)   <- as written in I57  fmt 0%
        values: I=0.7067191535, J=0.7203227888, K=0.6819217229, L=0.6911969247, M=0.6911969247, N=0.7815288016, O=0.7815288016, P=0.7203227888, Q=0.7815288016, R=0.7815288016, S=0.7815288016, T=0.7815288016, U=0.7815288016, V=0.7815288016, W=0.7815288016, X=0.7815288016, Y=0.7815288016, Z=0.7815288016, AA=0.7815288016, AB=0.7815288016, AC=0.7815288016
[58] E="Average proportion of the full protection provided by newly distributed ITNs remaining over the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =AVERAGE(I26,I33,I40)   <- as written in I58  fmt 0%
        values: I=0.6692305552, J=0.6944041409, K=0.61308, L=0.6639572878, M=0.6639572878, N=0.7406811314, O=0.7406811314, P=0.6944041409, Q=0.7406811314, R=0.7406595704, S=0.7406595704, T=0.7406595704, U=0.7406595704, V=0.7406595704, W=0.7406595704, X=0.7406595704, Y=0.7406595704, Z=0.7406595704, AA=0.7406595704, AB=0.7406595704, AC=0.7406595704
[59] E="Adjustment for differences in effective coverage provided by ITNs from routine channels compared to ITNs from mass distributions"
    F:AC  =Inputs!F111   <- as written in F59
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[60] E="Proportion of children under age 5 who are in the age cohort that could have access to ITNs from routine channels in the 3-year period following a distribution"
    F:AC  =Inputs!F113   <- as written in F60
        values: F=%, G=input, H=-%, I=0.55, J=0.62, K=0.55, L=0.55, M=0.55, N=0.55, O=0.55, P=0.55, Q=0.62, R=0.55, S=0.55, T=0.62, U=0.55, V=0.55, W=0.55, X=0.62, Y=0.55, Z=0.62, AA=0.55, AB=0.55, AC=0.55
[61] E="Adjustment for funding gaps for routine ITN distribution"
    F:AC  =Inputs!F116   <- as written in F61
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0
[62] E="Effective ITN coverage rate from routine channels among people under age 5" | F="%" | G="calc" | H="-"
    I:AC  =I53*I56*I57*I58*(1+$H59)*I60   <- as written in I62  fmt 0%
        values: I=0.0923255438, J=0.149650116, K=0.1064489702, L=0.09608039809, M=0.1168508106, N=0.1417305133, O=0.1204709363, P=0.1418795844, Q=0.1008209973, R=0.1057223118, S=0.1174607103, T=0.1045107595, U=0.09439991821, V=0.1156093613, W=0.1013254195, X=0.03517649982, Y=0.06047336925, Z=0.02317698759, AA=0.1272249645, AB=0.1083602636, AC=0.1177920553
[64] C="Effective coverage provided by ITNs from other sources"
[65] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution"
    F:AC  =Inputs!F114   <- as written in F65
        values: F=%, G=input, H=-, I=0.1, J=0.0454, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.116, R=0.066772, S=0.069773, T=0.318, U=0.035543, V=0.031354, W=0.045069, X=0.28, Y=0.027879, Z=0.2, AA=0.06068, AB=0.070283, AC=0.047188
[66] E="Adjustment for differences in effective coverage provided by ITNs from sources other than routine channels compared to ITNs from mass distributions"
    F:AC  =Inputs!F112   <- as written in F66
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-
[67]
    E:M,O:P  =Inputs!E115   <- as written in E67
        values: E=Adjustment for proportion of people unde…, F=%, G=input, H=-, I=0.3, J=0, K=0, L=0, M=0, O=-0.5, P=-0.3
    N  entered values: N=-0.5  fmt 0%
[68] E="Effective ITN coverage rate among people under age 5 from sources other than routine distribution channels in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:P  =iferror(I65*I58*(1+$H66)*(1+I67),$K$65*I58*(1+$H66)*(1+I67))   <- as written in I68  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.08699997217, J=0.03152594799, K=0.061308, L=0.06639572878, M=0.06639572878, N=0.03703405657, O=0.03703405657, P=0.04860828986
    Q:AC  =Q65*Q58*(1+$H66)   <- as written in Q68  (pattern 2 of 2 in this row)  fmt 0%
        values: Q=0.08591901125, R=0.04945532084, S=0.05167804021, T=0.2355297434, U=0.02632526311, V=0.02322264017, W=0.03338078618, X=0.2073846797, Y=0.02064884816, Z=0.1481319141, AA=0.04494322273, AB=0.05205577659, AC=0.03495024381
[70] C="Overall effective ITN coverage in the absence of a distribution"
[71] E="Effective ITN coverage rate among people under age 5 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:AC  =IF(I62="-",0,SUM(I62,I68))   <- as written in I71  fmt 0%
        values: I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.1787645699, O=0.1575049929, P=0.1904878743, Q=0.1867400086, R=0.1551776327, S=0.1691387505, T=0.3400405029, U=0.1207251813, V=0.1388320014, W=0.1347062057, X=0.2425611795, Y=0.08112221742, Z=0.1713089017, AA=0.1721681872, AB=0.1604160402, AC=0.1527422991
[73] A="Overall ITN coverage, including distributed ITNs and ITNs from other sources"
[75] C="Overall effective ITN coverage following a distribution, including ITNs from other sources"
[76] D="In the 1st year following a distribution"
[77] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =1-I25   <- as written in I77  fmt 0%
        values: I=0.3677534619, J=0.3394779627, K=0.2166403222, L=0.3735038278, M=0.2215680239, N=0.3152165593, O=0.3152165593, P=0.3285243965, Q=0.4316452328, R=0.5526260332, S=0.2856371786, T=0.2186774694, U=0.5714200841, V=0.4908606597, W=0.5670757306, X=0.2930981335, Y=0.7348999947, Z=0.311608857, AA=0.4560113893, AB=0.4915217569, AC=0.4639445565
[78] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:AC  =H71   <- as written in H78
        values: H=-, I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.1787645699, O=0.1575049929, P=0.1904878743, Q=0.1867400086, R=0.1551776327, S=0.1691387505, T=0.3400405029, U=0.1207251813, V=0.1388320014, W=0.1347062057, X=0.2425611795, Y=0.08112221742, Z=0.1713089017, AA=0.1721681872, AB=0.1604160402, AC=0.1527422991
[79] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =I77*I78   <- as written in I79  fmt 0%
        values: I=0.0659475793, J=0.06150528109, K=0.03634292406, L=0.06068545531, M=0.04060157361, N=0.05634955264, O=0.04964818193, P=0.06257991393, Q=0.08060543447, R=0.08575519959, S=0.04831231549, T=0.07435919666, U=0.06898479327, V=0.06814716781, W=0.07638862002, X=0.07109422898, Y=0.05961671715, Z=0.05338137105, AA=0.07851065424, AB=0.07884797393, AC=0.07086395822
[80] E="Effective ITN coverage rate among people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =SUM(I27,I79)   <- as written in I80  fmt 0%
        values: I=0.5987328839, J=0.6359692913, K=0.7118339743, L=0.603862608, M=0.7155082739, N=0.6592673137, O=0.652565943, P=0.6465703733, Q=0.5810135393, R=0.4796494758, S=0.6772792366, T=0.7622813725, U=0.4463316849, V=0.516423301, W=0.4575605352, X=0.6934920879, Y=0.2930263083, Z=0.6594813034, AA=0.5574701288, AB=0.5265420383, AC=0.5428386071
[81] D="In the 2nd year following a distribution"
[82] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =1-I32   <- as written in I82  fmt 0%
        values: I=0.4825674823, J=0.4558878183, K=0.4142651745, L=0.525564041, M=0.410505383, N=0.3935018059, O=0.3935018059, P=0.4468646995, Q=0.4966202168, R=0.6037703501, S=0.3673039747, T=0.307999178, U=0.6204158431, V=0.5490660666, W=0.6165681412, X=0.3739119845, Y=0.7652065385, Z=0.3903065404, AA=0.5182008057, AB=0.5496515864, AC=0.5252270439
[83] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:AC  =H71   <- as written in H83
        values: H=-, I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.1787645699, O=0.1575049929, P=0.1904878743, Q=0.1867400086, R=0.1551776327, S=0.1691387505, T=0.3400405029, U=0.1207251813, V=0.1388320014, W=0.1347062057, X=0.2425611795, Y=0.08112221742, Z=0.1713089017, AA=0.1721681872, AB=0.1604160402, AC=0.1527422991
[84] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =I82*I83   <- as written in I84  fmt 0%
        values: I=0.08653666276, J=0.08259596054, K=0.06949587052, L=0.08539160981, M=0.07522369083, N=0.07034418107, O=0.06197849913, P=0.0851223067, Q=0.09273886354, R=0.09369165361, S=0.06212533534, T=0.1047321954, U=0.07489981515, V=0.07622794094, W=0.08305555485, X=0.09069653199, Y=0.06207525118, Z=0.06686298475, AA=0.08921769332, AB=0.08817293099, AC=0.08022438624
[85] E="Effective ITN coverage rate among people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =SUM(I34,I84)   <- as written in I85  fmt 0%
        values: I=0.428842427, J=0.4584746949, K=0.4218270827, L=0.3964267448, M=0.4616900501, N=0.5181013291, O=0.5097356472, P=0.4672343117, Q=0.4643671689, R=0.3862114441, S=0.5292183679, T=0.6156074807, U=0.3551309338, V=0.4091336176, W=0.366127271, X=0.5529111471, Y=0.2354134508, Z=0.5169741844, AA=0.4449099021, AB=0.4206463428, AC=0.430729417
[86] D="In the 3rd year following a distribution"
[87] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =1-I39   <- as written in I87  fmt 0%
        values: I=0.5850282208, J=0.5602731863, K=0.5881570096, L=0.6481057968, M=0.5627655648, N=0.4732369013, O=0.4732369013, P=0.5529811105, Q=0.5627985425, R=0.6558618637, S=0.4504832462, T=0.3989751317, U=0.6703190073, V=0.6083494421, W=0.666977155, X=0.4562225143, Y=0.7960743617, Z=0.470461711, AA=0.5815419749, AB=0.6088579849, AC=0.5876444878
[88] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:AC  =H71   <- as written in H88
        values: H=-, I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.1787645699, O=0.1575049929, P=0.1904878743, Q=0.1867400086, R=0.1551776327, S=0.1691387505, T=0.3400405029, U=0.1207251813, V=0.1388320014, W=0.1347062057, X=0.2425611795, Y=0.08112221742, Z=0.1713089017, AA=0.1721681872, AB=0.1604160402, AC=0.1527422991
[89] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =I87*I88   <- as written in I89  fmt 0%
        values: I=0.1049104875, J=0.1015080906, K=0.09866743791, L=0.1053017197, M=0.1031248422, N=0.08459799111, O=0.07453717477, P=0.1053361963, Q=0.1050970047, R=0.1017750914, S=0.0761941734, T=0.1356677044, U=0.0809243837, V=0.08445837062, W=0.08984596184, X=0.1106618712, Y=0.06457931745, Z=0.08059427898, AA=0.1001230276, AB=0.09767058699, AC=0.08975817011
[90] E="Effective ITN coverage rate among people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AC  =SUM(I41,I89)   <- as written in I90  fmt 0%
        values: I=0.3138317595, J=0.331348556, K=0.2532815334, L=0.2704367434, M=0.3083078722, N=0.4024083276, O=0.3923475113, P=0.338988151, Q=0.3688723957, R=0.309380504, S=0.4076966731, T=0.4982430852, U=0.279808353, V=0.3207262151, W=0.2907459432, X=0.4387020894, Y=0.1875998776, Z=0.4000445329, AA=0.3525627947, AB=0.3336316471, AC=0.3385165239
```
