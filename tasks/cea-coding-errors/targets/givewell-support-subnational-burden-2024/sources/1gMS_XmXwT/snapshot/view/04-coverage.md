# Coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J:L="DRC" | M="Nigeria" | N="Zambia"
[3] A="Supplemental calculations for effective coverage years provided per net" | F="unit" | G="type" | H="All locations" | K="Ituri" | L="Kasai Oriental" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F  ='Main CEA'!F254   <- as written in F4  (pattern 1 of 2 in this row)
        values: F=
    H:N  ='Main CEA'!H239   <- as written in H4  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: H=-, I=11.173963, J=12.00897935, K=18.47067358, L=12.76175008, M=14.76606736, N=9.16033271
[5] A="Coverage increases in the Pryce et al. 2018 trials"
[7] C="Net coverage in the Pryce et al. 2018 trials"
[8] E="Proportion of people sleeping under CTNs in the control groups of the trials from the Pryce et al. 2018 meta-analysis"
    F:N  =Inputs!F100   <- as written in F8
        values: F=%, G=input, H=0.05, I=-, J=-, K=-, L=-, M=-, N=-
[9] E="Proportion of people sleeping under CTNs in the treatment groups of the trials from the Pryce et al. 2018 meta-analysis"
    F:N  =Inputs!F101   <- as written in F9
        values: F=%, G=input, H=0.71894, I=-, J=-, K=-, L=-, M=-, N=-
[11] C="Effective net coverage after accounting for attrition and net durability"
[12] E="Percentage of nets remaining in use one year after the CTN distributions in trials from the Pryce et al. 2018 meta-analysis"
    F:N  =Inputs!F104   <- as written in F12
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-
[13] E="Proportion of the full physical protection provided by newly distributed CTNs from the Pryce et al. 2018 trials remaining in the 1st year of the trials" | G="supp"
    F,H:N  =Durability!F30   <- as written in F13
        values: F=%, H=0.8874797333, I=-, J=-, K=-, L=-, M=-, N=-
[15] C="Increase in effective net coverage"
[16] E="Effective net coverage rate for the control groups" | F="%" | G="calc" | I:N="-"
    H  =H8*H12*H13   <- as written in H16  fmt 0%
        values: H=0.04437398667
[17] E="Effective net coverage rate for the treatment groups" | F="ppt" | G="calc" | I:N="-"
    H  =H9*H12*H13   <- as written in H17  fmt 0%
        values: H=0.6380446795
[18] E="Difference in effective coverage between the treatment groups and the control groups of the Pryce et al. 2018 meta-analysis trials" | F="ppt" | G="calc" | I:N="-"
    H  =H17-H16   <- as written in H18  fmt 0%
        values: H=0.5936706928
[20] A="ITN coverage achieved by a distribution"
[22] C="Effective coverage achieved in the 1st year following a distribution"
[23] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:N  ='Main CEA'!F44   <- as written in F23
        values: F=%, H=-, I=0.7379880336, J=0.8705483507, K=0.8705483507, L=0.8705483507, M=0.7754223644, N=0.7735558833
[24] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution"
    F:N  =Inputs!F105   <- as written in F24
        values: F=%, G=input, H=-, I=0.92885, J=0.92662, K=0.92662, L=0.92662, M=0.94857, N=0.93
[25] E="Proportion of people under age 5 sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I23*I24   <- as written in I25  fmt 0%
        values: I=0.685480185, J=0.8066675127, K=0.8066675127, L=0.8066675127, M=0.7355423922, N=0.7194069715
[26]
    E:N  =Durability!E64   <- as written in E26
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.8466628124, J=0.8513636721, K=0.8513636721, L=0.8513636721, M=0.8651181015, N=0.8473190827
[27] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 1st year following the distribution" | F="%" | G="calc" | H="-"
    I:N  =I25*I26   <- as written in I27  fmt 0%
        values: I=0.5803705813, J=0.6867674158, K=0.6867674158, L=0.6867674158, M=0.6363310379, N=0.6095672552
[29] C="Effective coverage achieved in the 2nd year following a distribution"
[30] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:N  ='Main CEA'!F44   <- as written in F30  fmt 0%
        values: F=%, H=-, I=0.7379880336, J=0.8705483507, K=0.8705483507, L=0.8705483507, M=0.7754223644, N=0.7735558833
[31] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution"
    F:N  =Inputs!F106   <- as written in F31
        values: F=%, G=input, H=-, I=0.7655, J=0.71244, K=0.71244, L=0.71244, M=0.84079, N=0.77
[32] E="Proportion of people under age 5 sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I30*I31   <- as written in I32  fmt 0%
        values: I=0.5649298397, J=0.620213467, K=0.620213467, L=0.620213467, M=0.6519673698, N=0.5956380302
[33]
    E:N  =Durability!E65   <- as written in E33
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.6517316294, J=0.6331166413, K=0.6331166413, L=0.6331166413, M=0.6895351132, N=0.6514645867
[34] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 2nd year following the distribution" | F="%" | G="calc" | H="-"
    I:N  =I32*I33   <- as written in I34  fmt 0%
        values: I=0.3681826449, J=0.3926674671, K=0.3926674671, L=0.3926674671, M=0.4495543941, N=0.3880370831
[36] C="Effective coverage achieved in the 3rd year following a distribution"
[37] E="Proportion of people under age 5 in the target population sleeping under distributed ITNs immediately following a distribution" | G="main"
    F,H:N  ='Main CEA'!F44   <- as written in F37  fmt 0%
        values: F=%, H=-, I=0.7379880336, J=0.8705483507, K=0.8705483507, L=0.8705483507, M=0.7754223644, N=0.7735558833
[38] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution"
    F:N  =Inputs!F107   <- as written in F38
        values: F=%, G=input, H=-, I=0.61046, J=0.53752, K=0.53752, L=0.53752, M=0.75767, N=0.61
[39] E="Proportion of people under age 5 sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I37*I38   <- as written in I39  fmt 0%
        values: I=0.450512175, J=0.4679371495, K=0.4679371495, L=0.4679371495, M=0.5875142629, N=0.4718690888
[40]
    E:N  =Durability!E66   <- as written in E40
        values: E=Proportion of the full protection provid…, F=%, G=calc, H=-, I=0.4624105992, J=0.4318616332, K=0.4318616332, L=0.4318616332, M=0.4907417678, N=0.4660176622
[41] E="Effective ITN coverage rate achieved by the distribution among people under age 5 in the 3rd year following the distribution" | F="%" | G="calc" | H="-"
    I:N  =I39*I40   <- as written in I41  fmt 0%
        values: I=0.2083216048, J=0.2020841016, K=0.2020841016, L=0.2020841016, M=0.288317788, N=0.2198993296
[43] A="ITN coverage in the counterfactual"
[45] C="ITN coverage achieved through routine channels"
[46] E="Proportion of infants in targeted areas whose mothers received an ITN at an ANC visit"
    F:N  =Inputs!F110   <- as written in F46
        values: F=%, G=input, H=-, I=-, J=0.53093, K=0.53093, L=0.53093, M=-, N=-
[47] E="Proportion of infants in targeted areas who receive an ITN at an EPI visit"
    F:N  =Inputs!F111   <- as written in F47
        values: F=%, G=input, H=-, I=-, J=0.35401, K=0.35401, L=0.35401, M=-, N=-
[48] E="Maximum possible proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit" | F="%" | G="calc" | H="-"
    I:N  =iferror(MIN(1,I46/I47),"-")   <- as written in I48  fmt 0%
        values: I=-, J=1, K=1, L=1, M=-, N=-
[49] E="Implied proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit, assuming independence between ANC and EPI coverage" | F="%" | G="calc" | H="-"
    I:N  =I46   <- as written in I49  fmt 0
        values: I=-, J=0.53093, K=0.53093, L=0.53093, M=-, N=-
[50] E="Assumed correlation between ITN coverage from ANC visits and EPI visits"
    F:N  =Inputs!F112   <- as written in F50
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-
[51] E="Proportion of infants who received an ITN at an EPI visit whose mothers had also received an ITN at an ANC visit" | F="%" | G="calc" | H="-"
    I:N  =iferror(I49+((I48-I49)*$H50),"-")   <- as written in I51
        values: I=-, J=0.765465, K=0.765465, L=0.765465, M=-, N=-
[52]
    E:N  =Inputs!E113   <- as written in E52
        values: E=Adjustment for proportion of infants wit…, F=%, G=input, H=-, I=-0.15, J=0, K=0, L=0, M=-0.15, N=0.2
[53] E="Proportion of infants who have access to an ITN received at an ANC or EPI visit" | F="%" | G="calc" | H="-"
    I:N  =iferror((I46+(I47*(1-I51)))*(1+I52),($J$46+($J$47*(1-$J$51)))*(1+I52))   <- as written in I53  fmt 0%
        values: I=0.521864075, J=0.6139577354, K=0.6139577354, L=0.6139577354, M=0.521864075, N=0.7367492824
[55] C="Effective coverage provided by ITNs received through routine channels"
[56]
    E:N  =Inputs!E24   <- as written in E56
        values: E=Proportion of distributed ITNs that are …, F=%, G=input, H=-, I=0.68011, J=0.75403, K=0.75403, L=0.75403, M=0.72508, N=0.7
[57] E="Average proportion of ITNs that remain in use over the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:N  =AVERAGE(I24,I31,I38)   <- as written in I57  fmt 0%
        values: I=0.76827, J=0.7255266667, K=0.7255266667, L=0.7255266667, M=0.84901, N=0.77
[58] E="Average proportion of the full protection provided by newly distributed ITNs remaining over the 3-year period following a distribution" | F="%" | G="calc" | H="-"
    I:N  =AVERAGE(I26,I33,I40)   <- as written in I58  fmt 0%
        values: I=0.6536016803, J=0.6387806489, K=0.6387806489, L=0.6387806489, M=0.6817983275, N=0.6549337772
[59] E="Adjustment for differences in effective coverage provided by ITNs from routine channels compared to ITNs from mass distributions"
    F:N  =Inputs!F114   <- as written in F59
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[60] E="Proportion of children under age 5 who are in the age cohort that could have access to ITNs from routine channels in the 3-year period following a distribution"
    F:N  =Inputs!F116   <- as written in F60
        values: F=%, G=input, H=0.55, I=-, J=-, K=-, L=-, M=-, N=-
[61] E="Adjustment for funding gaps for routine ITN distribution"
    F:N  =Inputs!F119   <- as written in F61
        values: F=%, G=input, H=-, I=-, J=-, K=-, L=-, M=-, N=-
[62] E="Effective ITN coverage rate from routine channels among people under age 5" | F="%" | G="calc" | H="-"
    I:N  =I53*I56*I57*I58*(1+$H59)*$H60   <- as written in I62  fmt 0%
        values: I=0.09802261543, J=0.1180035087, K=0.1180035087, L=0.1180035087, M=0.120468847, N=0.143043644
[64] C="Effective coverage provided by ITNs from other sources"
[65] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution"
    F:N  =Inputs!F117   <- as written in F65
        values: F=%, G=input, H=-, I=-, J=0.1, K=0.1, L=0.1, M=-, N=-
[66] E="Adjustment for differences in effective coverage provided by ITNs from sources other than routine channels compared to ITNs from mass distributions"
    F:N  =Inputs!F115   <- as written in F66
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-
[67]
    E:N  =Inputs!E118   <- as written in E67
        values: E=Adjustment for proportion of people unde…, F=%, G=input, H=-, I=0.3, J=0, K=0, L=0, M=-0.5, N=-0.3
[68] E="Effective ITN coverage rate among people under age 5 from sources other than routine distribution channels in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:N  =iferror(I65*I58*(1+$H66)*(1+I67),$J$65*I58*(1+$H66)*(1+I67))   <- as written in I68  fmt 0%
        values: I=0.08496821844, J=0.06387806489, K=0.06387806489, L=0.06387806489, M=0.03408991638, N=0.0458453644
[70] C="Overall effective ITN coverage in the absence of a distribution"
[71] E="Effective ITN coverage rate among people under age 5 in the absence of a distribution" | F="%" | G="calc" | H="-"
    I:N  =IF(I62="-",0,SUM(I62,I68))   <- as written in I71  fmt 0%
        values: I=0.1829908339, J=0.1818815736, K=0.1818815736, L=0.1818815736, M=0.1545587634, N=0.1888890085
[73] A="Overall ITN coverage, including distributed ITNs and ITNs from other sources"
[75] C="Overall effective ITN coverage following a distribution, including ITNs from other sources"
[76] D="In the 1st year following a distribution"
[77] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =1-I25   <- as written in I77  fmt 0%
        values: I=0.314519815, J=0.1933324873, K=0.1933324873, L=0.1933324873, M=0.2644576078, N=0.2805930285
[78] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:N  =H71   <- as written in H78
        values: H=-, I=0.1829908339, J=0.1818815736, K=0.1818815736, L=0.1818815736, M=0.1545587634, N=0.1888890085
[79] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I77*I78   <- as written in I79  fmt 0%
        values: I=0.05755424322, J=0.03516361701, K=0.03516361701, L=0.03516361701, M=0.04087424083, N=0.05300093893
[80] E="Effective ITN coverage rate among people under age 5 in the 1st year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUM(I27,I79)   <- as written in I80  fmt 0%
        values: I=0.6379248245, J=0.7219310328, K=0.7219310328, L=0.7219310328, M=0.6772052788, N=0.6625681941
[81] D="In the 2nd year following a distribution"
[82] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =1-I32   <- as written in I82  fmt 0%
        values: I=0.4350701603, J=0.379786533, K=0.379786533, L=0.379786533, M=0.3480326302, N=0.4043619698
[83] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:N  =H71   <- as written in H83
        values: H=-, I=0.1829908339, J=0.1818815736, K=0.1818815736, L=0.1818815736, M=0.1545587634, N=0.1888890085
[84] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I82*I83   <- as written in I84  fmt 0%
        values: I=0.07961385143, J=0.06907617226, K=0.06907617226, L=0.06907617226, M=0.05379149295, N=0.07637953154
[85] E="Effective ITN coverage rate among people under age 5 in the 2nd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUM(I34,I84)   <- as written in I85  fmt 0%
        values: I=0.4477964963, J=0.4617436394, K=0.4617436394, L=0.4617436394, M=0.5033458871, N=0.4644166147
[86] D="In the 3rd year following a distribution"
[87] E="Proportion of people under age 5 in the target population not sleeping under distributed ITNs in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =1-I39   <- as written in I87  fmt 0%
        values: I=0.549487825, J=0.5320628505, K=0.5320628505, L=0.5320628505, M=0.4124857371, N=0.5281309112
[88] E="Effective ITN coverage rate among people under age 5 not sleeping under distributed ITNs" [note] | F="%" | G="calc"
    H:N  =H71   <- as written in H88
        values: H=-, I=0.1829908339, J=0.1818815736, K=0.1818815736, L=0.1818815736, M=0.1545587634, N=0.1888890085
[89] E="Effective ITN coverage rate from non-distribution sources among people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =I87*I88   <- as written in I89  fmt 0%
        values: I=0.1005512353, J=0.09677242851, K=0.09677242851, L=0.09677242851, M=0.06375328546, N=0.09975812414
[90] E="Effective ITN coverage rate among people under age 5 in the 3rd year following a distribution" | F="%" | G="calc" | H="-"
    I:N  =SUM(I41,I89)   <- as written in I90  fmt 0%
        values: I=0.3088728401, J=0.2988565301, K=0.2988565301, L=0.2988565301, M=0.3520710734, N=0.3196574538
```
