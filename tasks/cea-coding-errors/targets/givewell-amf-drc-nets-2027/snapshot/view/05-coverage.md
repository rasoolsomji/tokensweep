# Coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation" | V="Malaria Consortium"
[2] I="Chad" | J="Côte d'Ivoire" | K:M="DRC" | N="Ghana" | O="Guinea" | P:Q="Nigeria" | R="South Sudan" | S="Togo" | T="Uganda" | U="Zambia" | V:AH="Nigeria"
[3] A="Supplemental calculations for effective coverage years provided per net" | F="unit" | G="type" | H="All locations" | L="Ituri" | M="Kasai Oriental" | P="GF states" | Q="PMI states" | V="Abia" | W="Anambra" | X="Bayelsa" | Y="Borno" | Z="Edo" | AA="Ekiti" | AB="Enugu" | AC="FCT" | AD="Imo" | AE="Kogi" | AF="Lagos" | AG="Ondo" | AH="Rivers"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F  ='Main CEA'!F254   <- as written in F4  (pattern 1 of 2 in this row)
        values: F=
    H:AH  ='Main CEA'!H239   <- as written in H4  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=-, I=11.69648357, J=14.99934524, K=15.47104338, L=17.03192501, M=13.4441615, N=6.263384155, O=19.83900932, P=26.06005878, Q=15.38091501, R=13.81751614, S=9.191672825, T=21.30939782, U=8.709837798, V=17.07764648, W=7.608106722, X=14.47939377, Y=19.41460083, Z=9.799847742, AA=15.05153964, AB=9.444652476, AC=14.83791207, AD=9.866810079, AE=18.36011648, AF=5.714369176, AG=11.28997602, AH=13.4126089
[5] A="Coverage increases in the Pryce et al. 2018 trials"
[7] C="Net coverage in the Pryce et al. 2018 trials"
[8] E="Proportion of people sleeping under CTNs in the control groups of the trials from the Pryce et al. 2018 meta-analysis"
    F:AH  =Inputs!F97   <- as written in F8
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[9] E="Proportion of people sleeping under CTNs in the treatment groups of the trials from the Pryce et al. 2018 meta-analysis"
    F:AH  =Inputs!F98   <- as written in F9
        values: F=%, G=input, H=0.71894, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[11] C="Effective net coverage after accounting for attrition and net durability"
[12] E="Percentage of nets remaining in use one year after the CTN distributions in trials from the Pryce et al. 2018 meta-analysis"
    F:AH  =Inputs!F101   <- as written in F12
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[13] E="Proportion of the full physical protection provided by newly distributed CTNs from the Pryce et al. 2018 trials remaining in the 1st year of the trials" | G="supp"
    F,H:AH  =Durability!F30   <- as written in F13
        values: F=%, H=0.8978134143, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[15] C="Increase in effective net coverage"
[16] E="Effective net coverage rate for the control groups" | F="%" | G="calc" | I:AH="-"
    H  =H8*H12*H13   <- as written in H16  fmt 0%
        values: H=0.04489067071
[17] E="Effective net coverage rate for the treatment groups" | F="ppt" | G="calc" | I:AH="-"
    H  =H9*H12*H13   <- as written in H17  fmt 0%
        values: H=0.645473976
[18] E="Difference in effective coverage between the treatment groups and the control groups of the Pryce et al. 2018 meta-analysis trials" | F="ppt" | G="calc" | I:AH="-"
    H  =H17-H16   <- as written in H18  fmt 0%
        values: H=0.6005833053
[20] A="ITN coverage achieved by a distribution"
[22] C="Effective coverage achieved in the 1st year following a distribution"
[23] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:AH  ='Main CEA'!F44   <- as written in F23
        values: F=%, H=-, I=0.7379880336, J=0.7609371142, K=0.8705483507, L=0.7006331011, M=0.8705483507, N=0.7735558833, O=0.7815510754, P=0.7754223644, Q=0.7754223644, R=0.7689742298, S=0.6836948245, T=0.7543647223, U=0.7735558833, V=0.6435830238, W=0.5065890302, X=0.8089169146, Y=0.8847395075, Z=0.4853073716, AA=0.5765297576, AB=0.4902267499, AC=0.800468417, AD=0.3001890242, AE=0.7795075873, AF=0.6159917277, AG=0.5757811566, AH=0.607008515
[24] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution"
    F:AH  =Inputs!F102   <- as written in F24
        values: F=%, G=input, H=-, I=0.8567165176, J=0.8680376144, K=0.8998462603, L=0.8941858031, M=0.8941858031, N=0.8680376144, O=0.8630693633, P=0.8831102534, Q=0.8831102534, R=0.8680376144, S=0.8713769307, T=0.8640467241, U=0.8680376144, V=0.8831102534, W=0.8831102534, X=0.8831102534, Y=0.8831102534, Z=0.8831102534, AA=0.8831102534, AB=0.8831102534, AC=0.8831102534, AD=0.8831102534, AE=0.8831102534, AF=0.8831102534, AG=0.8831102534, AH=0.8831102534
[25] E="Proportion of people under age 5 sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I23*I24   <- as written in I25  fmt 0%
        values: I=0.6322465381, J=0.6605220373, K=0.7833596778, L=0.6264961722, M=0.7784319761, N=0.6714756035, O=0.674532789, P=0.6847834407, Q=0.6847834407, R=0.667498556, S=0.5957558977, T=0.6518063671, U=0.6714756035, V=0.5683547672, W=0.4473739668, X=0.7143628214, Y=0.7813225306, Z=0.4285799159, AA=0.5091393403, AB=0.4329242694, AC=0.7069018665, AD=0.2651000053, AE=0.688391143, AF=0.5439886107, AG=0.5084782431, AH=0.5360554435
[26]
    E:AH  =Durability!E47   <- as written in E26
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.8426859975, J=0.8697121032, K=0.8623, L=0.8670079352, M=0.8670079352, N=0.8697121032, O=0.8720643921, P=0.8804502639, Q=0.8804502639, R=0.8697121032, S=0.8720643921, T=0.8624714469, U=0.8697121032, V=0.8804502639, W=0.8804586441, X=0.8804586441, Y=0.8804586441, Z=0.8804586441, AA=0.8804586441, AB=0.8804586441, AC=0.8804586441, AD=0.8804586441, AE=0.8804586441, AF=0.8804586441, AG=0.8804586441, AH=0.8804586441
[27] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:AH  =I25*I26   <- as written in I27  fmt 0%
        values: I=0.5327853046, J=0.5744640102, K=0.6754910502, L=0.5431771527, M=0.6749067003, N=0.5839904594, O=0.5882360266, P=0.6029177611, Q=0.6029177611, R=0.580531573, S=0.5195375048, T=0.5621643806, U=0.5839904594, V=0.5004081048, W=0.3938942762, X=0.6289669211, Y=0.6879221759, Z=0.3773468916, AA=0.4482761332, AB=0.3811719152, AC=0.6223978589, AD=0.2334095912, AE=0.6060999323, AF=0.4789594746, AG=0.4476940644, AH=0.4719746489
[29] C="Effective coverage achieved in the 2nd year following a distribution"
[30] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:AH  ='Main CEA'!F44   <- as written in F30  fmt 0%
        values: F=%, H=-, I=0.7379880336, J=0.7609371142, K=0.8705483507, L=0.7006331011, M=0.8705483507, N=0.7735558833, O=0.7815510754, P=0.7754223644, Q=0.7754223644, R=0.7689742298, S=0.6836948245, T=0.7543647223, U=0.7735558833, V=0.6435830238, W=0.5065890302, X=0.8089169146, Y=0.8847395075, Z=0.4853073716, AA=0.5765297576, AB=0.4902267499, AC=0.800468417, AD=0.3001890242, AE=0.7795075873, AF=0.6159917277, AG=0.5757811566, AH=0.607008515
[31] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution"
    F:AH  =Inputs!F103   <- as written in F31
        values: F=%, G=input, H=-, I=0.7011394415, J=0.7150553857, K=0.6728343405, L=0.6771532179, M=0.6771532179, N=0.7150553857, O=0.7060921793, P=0.7821520528, Q=0.7821520528, R=0.7150553857, S=0.7255223751, T=0.7205797428, U=0.7150553857, V=0.7821520528, W=0.7821520528, X=0.7821520528, Y=0.7821520528, Z=0.7821520528, AA=0.7821520528, AB=0.7821520528, AC=0.7821520528, AD=0.7821520528, AE=0.7821520528, AF=0.7821520528, AG=0.7821520528, AH=0.7821520528
[32] E="Proportion of people under age 5 sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I30*I31   <- as written in I32  fmt 0%
        values: I=0.5174325177, J=0.5441121817, K=0.5857348255, L=0.474435959, M=0.589494617, N=0.5531353005, O=0.551847102, P=0.6064981941, Q=0.6064981941, R=0.5498591645, S=0.4960358929, T=0.5435799376, U=0.5531353005, V=0.5033797832, W=0.3962296499, X=0.6326960253, Y=0.692000822, Z=0.3795841569, AA=0.4509339334, AB=0.3834318588, AC=0.6260880155, AD=0.2347934615, AE=0.6096934596, AF=0.4817991943, AG=0.4503484136, AH=0.4747729561
[33]
    E:AH  =Durability!E48   <- as written in E33
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.6615466802, J=0.6908110992, K=0.60152, L=0.6555892931, M=0.6555892931, N=0.6908110992, O=0.7029004967, P=0.738266251, Q=0.738266251, R=0.6908110992, S=0.706208802, T=0.6896672754, U=0.6908110992, V=0.738266251, W=0.7382582059, X=0.7382582059, Y=0.7382582059, Z=0.7382582059, AA=0.7382582059, AB=0.7382582059, AC=0.7382582059, AD=0.7382582059, AE=0.7382582059, AF=0.7382582059, AG=0.7382582059, AH=0.7382582059
[34] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:AH  =I32*I33   <- as written in I34  fmt 0%
        values: I=0.3423057643, J=0.3758787343, K=0.3523312122, L=0.311035135, M=0.3864663593, N=0.3821120049, O=0.3878936021, P=0.447757148, Q=0.447757148, R=0.3798488138, S=0.3503049137, T=0.3748892945, U=0.3821120049, V=0.3716283054, W=0.2925197905, X=0.4670930325, Y=0.5108752853, Z=0.2802311187, AA=0.3329056767, AB=0.2830717162, AC=0.4622146151, AD=0.1733381997, AE=0.4501111996, AF=0.3556922088, AG=0.3324734118, AH=0.3505050307
[36] C="Effective coverage achieved in the 3rd year following a distribution"
[37] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:AH  ='Main CEA'!F44   <- as written in F37  fmt 0%
        values: F=%, H=-, I=0.7379880336, J=0.7609371142, K=0.8705483507, L=0.7006331011, M=0.8705483507, N=0.7735558833, O=0.7815510754, P=0.7754223644, Q=0.7754223644, R=0.7689742298, S=0.6836948245, T=0.7543647223, U=0.7735558833, V=0.6435830238, W=0.5065890302, X=0.8089169146, Y=0.8847395075, Z=0.4853073716, AA=0.5765297576, AB=0.4902267499, AC=0.800468417, AD=0.3001890242, AE=0.7795075873, AF=0.6159917277, AG=0.5757811566, AH=0.607008515
[38] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution"
    F:AH  =Inputs!F104   <- as written in F38
        values: F=%, G=input, H=-, I=0.5623015013, J=0.5778753664, K=0.4730845679, L=0.502251753, M=0.502251753, N=0.5778753664, O=0.5651454949, P=0.6793240985, Q=0.6793240985, R=0.5778753664, S=0.5956010376, T=0.5939130713, U=0.5778753664, V=0.6793240985, W=0.6793240985, X=0.6793240985, Y=0.6793240985, Z=0.6793240985, AA=0.6793240985, AB=0.6793240985, AC=0.6793240985, AD=0.6793240985, AE=0.6793240985, AF=0.6793240985, AG=0.6793240985, AH=0.6793240985
[39] E="Proportion of people under age 5 sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I37*I38   <- as written in I39  fmt 0%
        values: I=0.4149717792, J=0.4397268137, K=0.4118429904, L=0.3518942032, M=0.4372344352, N=0.4470188895, O=0.4416900692, P=0.5267630987, Q=0.5267630987, R=0.4443712648, S=0.4072093469, T=0.4480270691, U=0.4470188895, V=0.4372014575, W=0.3441381363, X=0.5495167538, Y=0.6010248683, Z=0.3296809927, AA=0.3916505579, AB=0.333022845, AC=0.5437774857, AD=0.2039256383, AE=0.529538289, AF=0.4184580251, AG=0.3911420151, AH=0.4123555122
[40]
    E:AH  =Durability!E49   <- as written in E40
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.5034589878, J=0.5226892202, K=0.37542, L=0.469274635, M=0.469274635, N=0.5226892202, O=0.5286907598, P=0.6033268794, Q=0.6033268794, R=0.5226892202, S=0.5436238493, T=0.5286907598, U=0.5226892202, V=0.6033268794, W=0.6032618613, X=0.6032618613, Y=0.6032618613, Z=0.6032618613, AA=0.6032618613, AB=0.6032618613, AC=0.6032618613, AD=0.6032618613, AE=0.6032618613, AF=0.6032618613, AG=0.6032618613, AH=0.6032618613
[41] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:AH  =I39*I40   <- as written in I41  fmt 0%
        values: I=0.2089212719, J=0.2298404653, K=0.1546140954, L=0.1651350238, M=0.20518303, N=0.2336519548, O=0.2335174583, P=0.3178103365, Q=0.3178103365, R=0.2322680699, S=0.2213687126, T=0.2368677716, U=0.2336519548, V=0.263775391, W=0.2076054126, X=0.3315024997, Y=0.3625753808, Z=0.1988839693, AA=0.2362678445, AB=0.2008999813, AC=0.3280402182, AD=0.1230205601, AE=0.3194502539, AF=0.2524397671, AG=0.2359610601, AH=0.2487583538
[43] A="ITN coverage in the counterfactual"
[45] C="ITN coverage achieved through routine channels"
[46] E="Proportion of infants in targeted areas whose mothers received an ITN at an ANC visit"
    F:AH  =Inputs!F107   <- as written in F46
        values: F=%, G=input, H=-, I=-, J=0.67, K=0.53093, L=0.53093, M=0.53093, N=0.83331, O=0.53093, P=-, Q=-, R=-, S=-, T=-, U=-, V=0.28, W=0.6304, X=0.34176, Y=0.28, Z=0.57152, AA=0.59648, AB=0.62208, AC=0.09, AD=0.60032, AE=0.07, AF=0.62144, AG=0.54528, AH=0.5696
[47] E="Proportion of infants in targeted areas who receive an ITN at an EPI visit"
    F:AH  =Inputs!F108   <- as written in F47
        values: F=%, G=input, H=-, I=-, J=0.47, K=0.35401, L=0.35401, M=0.35401, N=0.6424, O=0.35401, P=-, Q=-, R=-, S=-, T=-, U=-, V=0.38, W=0.3822, X=0.3822, Y=0.2, Z=0.3822, AA=0.3822, AB=0.3822, AC=0.09, AD=0.3822, AE=0.04, AF=0.3822, AG=0.3822, AH=0.3822
[48] E="Maximum possible proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit" | F="%" | G="calc" | H="-"
    I:U  =iferror(MIN(1,I46/I47),"-")   <- as written in I48  (pattern 1 of 2 in this row)  fmt 0%
        values: I=-, J=1, K=1, L=1, M=1, N=1, O=1, P=-, Q=-, R=-, S=-, T=-, U=-
    V:AH  =MIN(1,V46/V47)   <- as written in V48  (pattern 2 of 2 in this row)  fmt 0%
        values: V=0.7368421053, W=1, X=0.8941915228, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1
[49] E="Implied proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit, assuming independence between ANC and EPI coverage" | F="%" | G="calc" | H="-"
    I:AH  =I46   <- as written in I49  fmt 0
        values: I=-, J=0.67, K=0.53093, L=0.53093, M=0.53093, N=0.83331, O=0.53093, P=-, Q=-, R=-, S=-, T=-, U=-, V=0.28, W=0.6304, X=0.34176, Y=0.28, Z=0.57152, AA=0.59648, AB=0.62208, AC=0.09, AD=0.60032, AE=0.07, AF=0.62144, AG=0.54528, AH=0.5696
[50] E="Assumed correlation between ITN coverage from ANC visits and EPI visits"
    F:AH  =Inputs!F109   <- as written in F50
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[51] E="Proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit" | F="%" | G="calc" | H="-"
    I:U  =iferror(I49+((I48-I49)*$H50),"-")   <- as written in I51  (pattern 1 of 2 in this row)
        values: I=-, J=0.835, K=0.765465, L=0.765465, M=0.765465, N=0.916655, O=0.765465, P=-, Q=-, R=-, S=-, T=-, U=-
    V:AH  =V49+((V48-V49)*$H50)   <- as written in V51  (pattern 2 of 2 in this row)  fmt 0%
        values: V=0.5084210526, W=0.8152, X=0.6179757614, Y=0.64, Z=0.78576, AA=0.79824, AB=0.81104, AC=0.545, AD=0.80016, AE=0.535, AF=0.81072, AG=0.77264, AH=0.7848
[52]
    E:U  =Inputs!E110   <- as written in E52
        values: E=Adjustment for proportion of infants wit…, F=%, G=input, H=-, I=-0.15, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=-0.15, R=0, S=0, T=0, U=0.2
[53] E="Proportion of infants who have access to an ITN received at an ANC or EPI visit" | F="%" | G="calc" | H="-"
    I:U  =iferror((I46+(I47*(1-I51)))*(1+I52),($K$46+($K$47*(1-$K$51)))*(1+I52))   <- as written in I53  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.521864075, J=0.74755, K=0.6139577354, L=0.6139577354, M=0.6139577354, N=0.886850828, O=0.6139577354, P=0.6139577354, Q=0.521864075, R=0.6139577354, S=0.6139577354, T=0.6139577354, U=0.7367492824
    V:AH  =V46+(V47*(1-V51))   <- as written in V53  (pattern 2 of 2 in this row)  fmt 0%
        values: V=0.4668, W=0.70103056, X=0.487769664, Y=0.352, Z=0.653402528, AA=0.673592672, AB=0.694300512, AC=0.13095, AD=0.676698848, AE=0.0886, AF=0.693782816, AG=0.632176992, AH=0.65184944
[55] C="Effective coverage provided by ITNs received through routine channels"
[56]
    E:AH  =Inputs!E24   <- as written in E56
        values: E=Proportion of distributed ITNs that are …, F=%, G=input, H=-, I=0.68011, J=0.645514, K=0.75403, L=0.62, M=0.75403, N=0.7, O=0.71947, P=0.72508, Q=0.72508, R=0.70834, S=0.66388, T=0.71869, U=0.7, V=0.6018, W=0.4737, X=0.7564, Y=0.8273, Z=0.4538, AA=0.5391, AB=0.4584, AC=0.7485, AD=0.2807, AE=0.7289, AF=0.576, AG=0.5384, AH=0.5676
[57] E="Average proportion of ITNs that remain in use over the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =AVERAGE(I24,I31,I38)   <- as written in I57  fmt 0%
        values: I=0.7067191535, J=0.7203227888, K=0.6819217229, L=0.6911969247, M=0.6911969247, N=0.7203227888, O=0.7114356791, P=0.7815288016, Q=0.7815288016, R=0.7203227888, S=0.7308334478, T=0.7261798461, U=0.7203227888, V=0.7815288016, W=0.7815288016, X=0.7815288016, Y=0.7815288016, Z=0.7815288016, AA=0.7815288016, AB=0.7815288016, AC=0.7815288016, AD=0.7815288016, AE=0.7815288016, AF=0.7815288016, AG=0.7815288016, AH=0.7815288016
[58] E="Average proportion of the full protection provided by newly distributed ITNs remaining over the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =AVERAGE(I26,I33,I40)   <- as written in I58  fmt 0%
        values: I=0.6692305552, J=0.6944041409, K=0.61308, L=0.6639572878, M=0.6639572878, N=0.6944041409, O=0.7012185495, P=0.7406811314, Q=0.7406811314, R=0.6944041409, S=0.7072990145, T=0.6936098274, U=0.6944041409, V=0.7406811314, W=0.7406595704, X=0.7406595704, Y=0.7406595704, Z=0.7406595704, AA=0.7406595704, AB=0.7406595704, AC=0.7406595704, AD=0.7406595704, AE=0.7406595704, AF=0.7406595704, AG=0.7406595704, AH=0.7406595704
[59] E="Adjustment for differences in effective coverage provided by ITNs from routine channels compared to ITNs from mass distributions"
    F:AH  =Inputs!F111   <- as written in F59
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[60] E="Proportion of children under age 5 who are in the age cohort that could have access to ITNs from routine channels in the 3-year period following a distribution"
    F:AH  =Inputs!F113   <- as written in F60
        values: F=%, G=input, H=-%, I=0.55, J=0.62, K=0.55, L=0.55, M=0.55, N=0.7716, O=0.55, P=0.55, Q=0.55, R=0.55, S=0.55, T=0.55, U=0.55, V=0.62, W=0.55, X=0.55, Y=0.62, Z=0.55, AA=0.55, AB=0.55, AC=0.62, AD=0.55, AE=0.62, AF=0.55, AG=0.55, AH=0.55
[61] E="Adjustment for funding gaps for routine ITN distribution"
    F:AH  =Inputs!F116   <- as written in F61
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0
[62] E="Effective ITN coverage rate from routine channels among people under age 5" | F="%" | G="calc" | H="-"
    I:AH  =I53*I56*I57*I58*(1+$H59)*I60   <- as written in I62  fmt 0%
        values: I=0.0923255438, J=0.149650116, K=0.1064489702, L=0.09608039809, M=0.1168508106, N=0.2395964017, O=0.1212000761, P=0.1417305133, Q=0.1204709363, R=0.1196416486, S=0.1158809958, T=0.1222368631, U=0.1418795844, V=0.1008209973, W=0.1057223118, X=0.1174607103, Y=0.1045107595, Z=0.09439991821, AA=0.1156093613, AB=0.1013254195, AC=0.03517649982, AD=0.06047336925, AE=0.02317698759, AF=0.1272249645, AG=0.1083602636, AH=0.1177920553
[64] C="Effective coverage provided by ITNs from other sources"
[65] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution"
    F:AH  =Inputs!F114   <- as written in F65
        values: F=%, G=input, H=-, I=-, J=0.0454, K=0.1, L=0.1, M=0.1, N=0.0899, O=0.05, P=-, Q=-, R=-, S=-, T=-, U=-, V=0.116, W=0.066772, X=0.069773, Y=0.318, Z=0.035543, AA=0.031354, AB=0.045069, AC=0.28, AD=0.027879, AE=0.2, AF=0.06068, AG=0.070283, AH=0.047188
[66] E="Adjustment for differences in effective coverage provided by ITNs from sources other than routine channels compared to ITNs from mass distributions"
    F:AH  =Inputs!F112   <- as written in F66
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-
[67]
    E:O,Q,U  =Inputs!E115   <- as written in E67
        values: E=Adjustment for proportion of people unde…, F=%, G=input, H=-, I=0.3, J=0, K=0, L=0, M=0, N=0, O=0, Q=-0.5, U=-0.3
    P,R:T  entered values: P=-0.5, R=0, S=0, T=0  fmt 0%
[68] E="Effective ITN coverage rate among people under age 5 from sources other than routine distribution channels in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:U  =iferror(I65*I58*(1+$H66)*(1+I67),$K$65*I58*(1+$H66)*(1+I67))   <- as written in I68  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.08699997217, J=0.03152594799, K=0.061308, L=0.06639572878, M=0.06639572878, N=0.06242693226, O=0.03506092748, P=0.03703405657, Q=0.03703405657, R=0.06944041409, S=0.07072990145, T=0.06936098274, U=0.04860828986
    V:AH  =V65*V58*(1+$H66)   <- as written in V68  (pattern 2 of 2 in this row)  fmt 0%
        values: V=0.08591901125, W=0.04945532084, X=0.05167804021, Y=0.2355297434, Z=0.02632526311, AA=0.02322264017, AB=0.03338078618, AC=0.2073846797, AD=0.02064884816, AE=0.1481319141, AF=0.04494322273, AG=0.05205577659, AH=0.03495024381
[70] C="Overall effective ITN coverage in the absence of a distribution"
[71] E="Effective ITN coverage rate among people under age 5 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:AH  =IF(I62="-",0,SUM(I62,I68))   <- as written in I71  fmt 0%
        values: I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.302023334, O=0.1562610035, P=0.1787645699, Q=0.1575049929, R=0.1890820627, S=0.1866108972, T=0.1915978459, U=0.1904878743, V=0.1867400086, W=0.1551776327, X=0.1691387505, Y=0.3400405029, Z=0.1207251813, AA=0.1388320014, AB=0.1347062057, AC=0.2425611795, AD=0.08112221742, AE=0.1713089017, AF=0.1721681872, AG=0.1604160402, AH=0.1527422991
[73] A="Overall ITN coverage, including distributed ITNs and ITNs from other sources"
[75] C="Overall effective ITN coverage following a distribution, including ITNs from other sources"
[76] D="In the 1st year following a distribution"
[77] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =1-I25   <- as written in I77  fmt 0%
        values: I=0.3677534619, J=0.3394779627, K=0.2166403222, L=0.3735038278, M=0.2215680239, N=0.3285243965, O=0.325467211, P=0.3152165593, Q=0.3152165593, R=0.332501444, S=0.4042441023, T=0.3481936329, U=0.3285243965, V=0.4316452328, W=0.5526260332, X=0.2856371786, Y=0.2186774694, Z=0.5714200841, AA=0.4908606597, AB=0.5670757306, AC=0.2930981335, AD=0.7348999947, AE=0.311608857, AF=0.4560113893, AG=0.4915217569, AH=0.4639445565
[78] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:AH  =H71   <- as written in H78
        values: H=-, I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.302023334, O=0.1562610035, P=0.1787645699, Q=0.1575049929, R=0.1890820627, S=0.1866108972, T=0.1915978459, U=0.1904878743, V=0.1867400086, W=0.1551776327, X=0.1691387505, Y=0.3400405029, Z=0.1207251813, AA=0.1388320014, AB=0.1347062057, AC=0.2425611795, AD=0.08112221742, AE=0.1713089017, AF=0.1721681872, AG=0.1604160402, AH=0.1527422991
[79] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I77*I78   <- as written in I79  fmt 0%
        values: I=0.0659475793, J=0.06150528109, K=0.03634292406, L=0.06068545531, M=0.04060157361, N=0.09922203352, O=0.05085783302, P=0.05634955264, Q=0.04964818193, R=0.06287005889, S=0.07543635464, T=0.06671315001, U=0.06257991393, V=0.08060543447, W=0.08575519959, X=0.04831231549, Y=0.07435919666, Z=0.06898479327, AA=0.06814716781, AB=0.07638862002, AC=0.07109422898, AD=0.05961671715, AE=0.05338137105, AF=0.07851065424, AG=0.07884797393, AH=0.07086395822
[80] E="Effective ITN coverage rate among people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =SUM(I27,I79)   <- as written in I80  fmt 0%
        values: I=0.5987328839, J=0.6359692913, K=0.7118339743, L=0.603862608, M=0.7155082739, N=0.6832124929, O=0.6390938596, P=0.6592673137, Q=0.652565943, R=0.6434016319, S=0.5949738594, T=0.6288775306, U=0.6465703733, V=0.5810135393, W=0.4796494758, X=0.6772792366, Y=0.7622813725, Z=0.4463316849, AA=0.516423301, AB=0.4575605352, AC=0.6934920879, AD=0.2930263083, AE=0.6594813034, AF=0.5574701288, AG=0.5265420383, AH=0.5428386071
[81] D="In the 2nd year following a distribution"
[82] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =1-I32   <- as written in I82  fmt 0%
        values: I=0.4825674823, J=0.4558878183, K=0.4142651745, L=0.525564041, M=0.410505383, N=0.4468646995, O=0.448152898, P=0.3935018059, Q=0.3935018059, R=0.4501408355, S=0.5039641071, T=0.4564200624, U=0.4468646995, V=0.4966202168, W=0.6037703501, X=0.3673039747, Y=0.307999178, Z=0.6204158431, AA=0.5490660666, AB=0.6165681412, AC=0.3739119845, AD=0.7652065385, AE=0.3903065404, AF=0.5182008057, AG=0.5496515864, AH=0.5252270439
[83] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:AH  =H71   <- as written in H83
        values: H=-, I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.302023334, O=0.1562610035, P=0.1787645699, Q=0.1575049929, R=0.1890820627, S=0.1866108972, T=0.1915978459, U=0.1904878743, V=0.1867400086, W=0.1551776327, X=0.1691387505, Y=0.3400405029, Z=0.1207251813, AA=0.1388320014, AB=0.1347062057, AC=0.2425611795, AD=0.08112221742, AE=0.1713089017, AF=0.1721681872, AG=0.1604160402, AH=0.1527422991
[84] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I82*I83   <- as written in I84  fmt 0%
        values: I=0.08653666276, J=0.08259596054, K=0.06949587052, L=0.08539160981, M=0.07522369083, N=0.1349635664, O=0.07002882158, P=0.07034418107, Q=0.06197849913, R=0.08511355768, S=0.0940451942, T=0.08744910076, U=0.0851223067, V=0.09273886354, W=0.09369165361, X=0.06212533534, Y=0.1047321954, Z=0.07489981515, AA=0.07622794094, AB=0.08305555485, AC=0.09069653199, AD=0.06207525118, AE=0.06686298475, AF=0.08921769332, AG=0.08817293099, AH=0.08022438624
[85] E="Effective ITN coverage rate among people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =SUM(I34,I84)   <- as written in I85  fmt 0%
        values: I=0.428842427, J=0.4584746949, K=0.4218270827, L=0.3964267448, M=0.4616900501, N=0.5170755713, O=0.4579224237, P=0.5181013291, Q=0.5097356472, R=0.4649623715, S=0.4443501079, T=0.4623383953, U=0.4672343117, V=0.4643671689, W=0.3862114441, X=0.5292183679, Y=0.6156074807, Z=0.3551309338, AA=0.4091336176, AB=0.366127271, AC=0.5529111471, AD=0.2354134508, AE=0.5169741844, AF=0.4449099021, AG=0.4206463428, AH=0.430729417
[86] D="In the 3rd year following a distribution"
[87] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =1-I39   <- as written in I87  fmt 0%
        values: I=0.5850282208, J=0.5602731863, K=0.5881570096, L=0.6481057968, M=0.5627655648, N=0.5529811105, O=0.5583099308, P=0.4732369013, Q=0.4732369013, R=0.5556287352, S=0.5927906531, T=0.5519729309, U=0.5529811105, V=0.5627985425, W=0.6558618637, X=0.4504832462, Y=0.3989751317, Z=0.6703190073, AA=0.6083494421, AB=0.666977155, AC=0.4562225143, AD=0.7960743617, AE=0.470461711, AF=0.5815419749, AG=0.6088579849, AH=0.5876444878
[88] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:AH  =H71   <- as written in H88
        values: H=-, I=0.179325516, J=0.181176064, K=0.1677569702, L=0.1624761269, M=0.1832465394, N=0.302023334, O=0.1562610035, P=0.1787645699, Q=0.1575049929, R=0.1890820627, S=0.1866108972, T=0.1915978459, U=0.1904878743, V=0.1867400086, W=0.1551776327, X=0.1691387505, Y=0.3400405029, Z=0.1207251813, AA=0.1388320014, AB=0.1347062057, AC=0.2425611795, AD=0.08112221742, AE=0.1713089017, AF=0.1721681872, AG=0.1604160402, AH=0.1527422991
[89] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =I87*I88   <- as written in I89  fmt 0%
        values: I=0.1049104875, J=0.1015080906, K=0.09866743791, L=0.1053017197, M=0.1031248422, N=0.1670131986, O=0.08724207007, P=0.08459799111, Q=0.07453717477, R=0.1050594273, S=0.1106211957, T=0.1057568245, U=0.1053361963, V=0.1050970047, W=0.1017750914, X=0.0761941734, Y=0.1356677044, Z=0.0809243837, AA=0.08445837062, AB=0.08984596184, AC=0.1106618712, AD=0.06457931745, AE=0.08059427898, AF=0.1001230276, AG=0.09767058699, AH=0.08975817011
[90] E="Effective ITN coverage rate among people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:AH  =SUM(I41,I89)   <- as written in I90  fmt 0%
        values: I=0.3138317595, J=0.331348556, K=0.2532815334, L=0.2704367434, M=0.3083078722, N=0.4006651534, O=0.3207595284, P=0.4024083276, Q=0.3923475113, R=0.3373274972, S=0.3319899083, T=0.3426245961, U=0.338988151, V=0.3688723957, W=0.309380504, X=0.4076966731, Y=0.4982430852, Z=0.279808353, AA=0.3207262151, AB=0.2907459432, AC=0.4387020894, AD=0.1875998776, AE=0.4000445329, AF=0.3525627947, AG=0.3336316471, AH=0.3385165239
```
