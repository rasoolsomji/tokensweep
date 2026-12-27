# Effective coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" | J="DRC" | K="Guinea" | L:M="Nigeria" | N="South Sudan" | O="Togo" | P="Uganda"
[3] A="Supplemental calculations for effective coverage years provided per net" | F="unit" | G="type" | H="Overall" | L="GF states" | M="PMI states"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:P  ='Main CEA'!F203   <- as written in F4
        values: F=xbenchmark, H=-, I=4.820299402, J=14.62902526, K=22.79223041, L=16.77873555, M=13.25042655, N=7.163000428, O=8.806165397, P=15.60303965
[5] A="Net survival"
[7] C="Net coverage years lost to attrition"
[8] E="Percentage of nets remaining in use two years after the CTN distributions in trials from the Pryce et al. 2018 meta-analysis"
    F:P  =Inputs!F35   <- as written in F8
        values: F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[9] E="Average percentage of nets remaining in use during the 1st year after an ITN distribution"
    F:P  =Inputs!F36   <- as written in F9
        values: F=%, G=input, H=0.9539455, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[10] E="Average percentage of nets remaining in use during the 2nd year after an ITN distribution"
    F:P  =Inputs!F37   <- as written in F10
        values: F=%, G=input, H=0.8345774, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[11]
    E:P  =Inputs!E38   <- as written in E11
        values: E=Average percentage of nets remaining in …, F=%, G=input, H=0.6935533, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[13] C="Net coverage years lost due to physical decay"
[14] E="Percentage of remaining nets lost due to physical damage at the midpoint of the 1st year after an ITN distribution"
    F:P  =Inputs!F41   <- as written in F14
        values: F=%, G=input, H=0.0346098, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[15] E="Percentage of remaining nets lost due to physical damage at the midpoint of the 2nd year after an ITN distribution"
    F:P  =Inputs!F42   <- as written in F15
        values: F=%, G=input, H=0.1536925, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[16] E="Percentage of remaining nets lost due to physical damage at the midpoint of the 3rd year after an ITN distribution"
    F:P  =Inputs!F43   <- as written in F16
        values: F=%, G=input, H=0.3453212, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[17] E="Ratio of physical net decay in trials of CTN distributions from the Pryce et al. 2018 meta-analysis compared to physical net decay from grantee ITN distributions"
    F:P  =Inputs!F44   <- as written in F17
        values: F=%, G=input, H=0.33, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[18] E="Percentage of remaining nets lost due to physical damage at the midpoint of the 1st year after a CTN distribution from the Pryce et al. 2018 meta-analysis" | F="%" | G="calc" | I:P="-"
    H  =H14*(1-H$17)   <- as written in H18  fmt 0%
        values: H=0.023188566
[19] E="Percentage of remaining nets lost due to physical damage at the midpoint of the 2nd year after a CTN distribution from the Pryce et al. 2018 meta-analysis" | F="%" | G="calc" | I:P="-"
    H  =H15*(1-H$17)   <- as written in H19  fmt 0%
        values: H=0.102973975
[20] E="Average percentage of remaining nets lost due to physical damage over the two-year period following a CTN distribution from the Pryce et al. 2018 meta-analysis" | F="%" | G="calc" | I:P="-"
    H  =AVERAGE(H18:H19)   <- as written in H20  fmt 0%
        values: H=0.0630812705
[22] C="Net coverage years lost due to insecticide decay"
[23] E="Proportion of net coverage lost due to insecticide decay for CTNs distributed in trials from the Pryce et al. 2018 meta-analysis"
    F:P  =Inputs!F47   <- as written in F23
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[24] E="Proportion of net coverage lost due to insecticide decay for ITNs distributed in grantee distributions"
    F:P  =Inputs!F48   <- as written in F24
        values: F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[26] C="Total net coverage years lost"
[27] E="Coverage years lost per year for CTNs distributed in trials from the Pryce et al. 2018 meta-analysis" | F="#" | G="calc" | I:P="-"
    H  =(1-H8)+(H8*H20)+(H8*H20*H23)   <- as written in H27  fmt #,##0.00
        values: H=0.0630812705
[28] E="Coverage years lost during the 1st year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =(1-H9)+(H9*H14)+(H9*H14*H$24)   <- as written in H28  fmt #,##0.00
        values: H=0.07907036297
[29] E="Coverage years lost during the 2nd year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =(1-H10)+(H10*H15)+(H10*H15*H$24)   <- as written in H29  fmt #,##0.00
        values: H=0.293690887
[30] E="Coverage years lost during the 3rd year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =(1-H11)+(H11*H16)+(H11*H16*H$24)   <- as written in H30  fmt #,##0.00
        values: H=0.5459453578
[32] C="Trial-equivalent coverage years provided per distributed net"
[33] E="Effective net coverage years provided by a CTN distributed in a trial from the Pryce et al. 2018 meta-analysis (reference value)"
    F:P  =Inputs!F51   <- as written in F33
        values: F=#, G=input, H=1, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[34] E="Effective coverage years provided per net in the 1st year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H$33-(H28-H$27)   <- as written in H34  fmt #,##0.00
        values: H=0.9840109075
[35] E="Effective coverage years provided per net in the 2nd year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H$33-(H29-H$27)   <- as written in H35  fmt #,##0.00
        values: H=0.7693903835
[36] E="Effective coverage years provided per net in the 3rd year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H$33-(H30-H$27)   <- as written in H36  fmt #,##0.00
        values: H=0.5171359127
[37] E="Total effective coverage years provided per net over the three-year period following a grantee ITN distribution for reference ITNs" | F="#" | G="calc" | I:P="-"
    H  =SUM(H34:H36)   <- as written in H37  fmt #,##0.00
        values: H=2.270537204
[39] C="Adjustment for generic ITNs"
[40] E="Total effective coverage years provided per net over the three-year period following a grantee ITN distribution of reference ITNs" [note] | F="#" | G="calc" | I:P="-"
    H  =H37   <- as written in H40  fmt #,##0.00
        values: H=2.270537204
[41] E="Adjustment for reduced net coverage provided by generic ITNs"
    F:P  =Inputs!F54   <- as written in F41
        values: F=%, G=input, H=-0.15, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[42] E="Total effective coverage years provided per net over the three-year period following a grantee ITN distribution for generic ITNs" [note] | F="#" | G="calc" | I:P="-"
    H  =H37*(1+H41)   <- as written in H42  fmt #,##0.00
        values: H=1.929956623
[44] C="Breakdown of net types purchased for distributions"
[45] E="Expected proportion of ITNs purchased that are generic ITNs"
    F:P  =Inputs!F57   <- as written in F45
        values: F=%, G=input, H=0.465547, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[47] C="Effective coverage years per net, incorporating generic ITNs"
[48] E="Overall effective coverage years provided per net over the three-year period following a grantee ITN distribution, before adjusting for lower net durability in DRC" | F="#" | G="calc" | I:P="-"
    H  =H40*(1-H45)+(H42*H45)   <- as written in H48  fmt #,##0.00
        values: H=2.111980936
[50] C="Adjustment for lower net durability in DRC"
[51] E="Adjustment for lower net durability in DRC than in other countries"
    F:P  =Inputs!F60   <- as written in F51
        values: F=%, G=input, H=-, I=-, J=-0.1737044, K=-, L=-, M=-, N=-, O=-, P=-
[52] E="Overall effective coverage years provided per net over the three-year period following a grantee ITN distribution, after adjusting for lower net durability in DRC" | F="#" | G="calc" | H="-"
    I:P  =$H48*IF(I51<>"-",(1+I51),1)   <- as written in I52  fmt #,##0.00
        values: I=2.111980936, J=1.745120555, K=2.111980936, L=2.111980936, M=2.111980936, N=2.111980936, O=2.111980936, P=2.111980936
[54] A="Net decay rates"
[56] C="Extrapolated net decay rate over a six-year period"
[57] E="Effective coverage years provided per net in the 1st year after a grantee ITN distribution" | G="feed"
    F,H:P  =F34   <- as written in F57
        values: F=#, H=0.9840109075, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[58] E="Effective coverage years provided per net in the 2nd year after a grantee ITN distribution" | G="feed"
    F,H:P  =F35   <- as written in F58
        values: F=#, H=0.7693903835, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[59] E="Effective coverage years provided per net in the 3rd year after a grantee ITN distribution" | G="feed"
    F,H:P  =F36   <- as written in F59
        values: F=#, H=0.5171359127, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[60] E="Effective coverage years provided per net in the 4th year after a grantee ITN distribution"
    F:P  =Inputs!F63   <- as written in F60
        values: F=#, G=input, H=0.218549, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[61] E="Effective coverage years provided per net in the 5th year after a grantee ITN distribution"
    F:P  =Inputs!F64   <- as written in F61
        values: F=#, G=input, H=0.065935, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[62] E="Effective coverage years provided per net in the 6th year after a grantee ITN distribution"
    F:P  =Inputs!F65   <- as written in F62
        values: F=#, G=input, H=0.010989, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[64] C="Extrapolated net decay rate, adjusted for the inclusion of generic ITNs"
[65] E="Overall adjustment for reduced net coverage provided by generic ITNs" | F="%" | G="calc" | I:P="-"
    H  =(H48-H40)/H40   <- as written in H65  fmt 0%
        values: H=-0.06983205
[66] E="Adjusted effective coverage years provided per net in the 1st year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H57*(1+H$65)   <- as written in H66  fmt #,##0.00
        values: H=0.9152954086
[67] E="Adjusted effective coverage years provided per net in the 2nd year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H58*(1+H$65)   <- as written in H67  fmt #,##0.00
        values: H=0.7156622757
[68] E="Adjusted effective coverage years provided per net in the 3rd year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H59*(1+H$65)   <- as written in H68  fmt #,##0.00
        values: H=0.4810232518
[69] E="Adjusted effective coverage years provided per net in the 4th year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H60*(1+H$65)   <- as written in H69  fmt #,##0.00
        values: H=0.2032872753
[70] E="Adjusted effective coverage years provided per net in the 5th year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H61*(1+H$65)   <- as written in H70  fmt #,##0.00
        values: H=0.06133062378
[71] E="Adjusted effective coverage years provided per net in the 6th year after a grantee ITN distribution" | F="#" | G="calc" | I:P="-"
    H  =H62*(1+H$65)   <- as written in H71  fmt #,##0.00
        values: H=0.0102216156
[73] C="Adjusted net decay rate adjusted for lower net durability in DRC"
[74] E="Adjustment for lower effective coverage years provided in the 1st year after a grantee ITN distribution in DRC"
    F:P  =Inputs!F68   <- as written in F74
        values: F=%, G=input, H=-, I=-, J=-0.1165152, K=-, L=-, M=-, N=-, O=-, P=-
[75] E="Adjustment for lower effective coverage years provided in the 2nd year after a grantee ITN distribution in DRC"
    F:P  =Inputs!F69   <- as written in F75
        values: F=%, G=input, H=-, I=-, J=-0.1609735, K=-, L=-, M=-, N=-, O=-, P=-
[76] E="Adjustment for lower effective coverage years provided in the 3rd year after a grantee ITN distribution in DRC"
    F:P  =Inputs!F70   <- as written in F76
        values: F=%, G=input, H=-, I=-, J=-0.3246594, K=-, L=-, M=-, N=-, O=-, P=-
[77] E="Adjustment for lower effective coverage years provided in the 4th year after a grantee ITN distribution in DRC" [note] | F="%" | G="calc" | H:I="-" | K:P="-"
    J  =MAX(-1,(J76+((J76-J75)/J75)*J76))   <- as written in J77  fmt 0%
        values: J=-0.6547893039
[78] E="Adjustment for lower effective coverage years provided in the 5th year after a grantee ITN distribution in DRC" [note] | F="%" | G="calc" | H:I="-" | K:P="-"
    J  =MAX(-1,(J77+((J77-J76)/J76)*J77))   <- as written in J78  fmt 0%
        values: J=-1
[79] E="Adjustment for lower effective coverage years provided in the 6th year after a grantee ITN distribution in DRC" [note] | F="%" | G="calc" | H:I="-" | K:P="-"
    J  =MAX(-1,(J78+((J78-J77)/J77)*J78))   <- as written in J79  fmt 0%
        values: J=-1
[81] C="Final extrapolated net decay rate, after all adjustments"
[82] E="Final effective coverage years provided per net in the 1st year after a grantee ITN distribution" | F="#" | G="calc" | H="-"
    I:P  =IF(I74<>"-",$H66*(1+I74),$H66)   <- as written in I82  fmt #,##0.00
        values: I=0.9152954086, J=0.808649581, K=0.9152954086, L=0.9152954086, M=0.9152954086, N=0.9152954086, O=0.9152954086, P=0.9152954086
[83] E="Final effective coverage years provided per net in the 2nd year after a grantee ITN distribution" | F="#" | G="calc" | H="-"
    I:P  =IF(I75<>"-",$H67*(1+I75),$H67)   <- as written in I83  fmt #,##0.00
        values: I=0.7156622757, J=0.6004596144, K=0.7156622757, L=0.7156622757, M=0.7156622757, N=0.7156622757, O=0.7156622757, P=0.7156622757
[84] E="Final effective coverage years provided per net in the 3rd year after a grantee ITN distribution" | F="#" | G="calc" | H="-"
    I:P  =IF(I76<>"-",$H68*(1+I76),$H68)   <- as written in I84  fmt #,##0.00
        values: I=0.4810232518, J=0.3248545315, K=0.4810232518, L=0.4810232518, M=0.4810232518, N=0.4810232518, O=0.4810232518, P=0.4810232518
[85] E="Final effective coverage years provided per net in the 4th year after a grantee ITN distribution" | F="#" | G="calc" | H="-"
    I:P  =IF(I77<>"-",$H69*(1+I77),$H69)   <- as written in I85  fmt #,##0.00
        values: I=0.2032872753, J=0.07017694182, K=0.2032872753, L=0.2032872753, M=0.2032872753, N=0.2032872753, O=0.2032872753, P=0.2032872753
[86] E="Final effective coverage years provided per net in the 5th year after a grantee ITN distribution" | F="#" | G="calc" | H="-"
    I:P  =IF(I78<>"-",$H70*(1+I78),$H70)   <- as written in I86  fmt #,##0.00
        values: I=0.06133062378, J=0, K=0.06133062378, L=0.06133062378, M=0.06133062378, N=0.06133062378, O=0.06133062378, P=0.06133062378
[87] E="Final effective coverage years provided per net in the 6th year after a grantee ITN distribution" | F="#" | G="calc" | H="-"
    I:P  =IF(I79<>"-",$H71*(1+I79),$H71)   <- as written in I87  fmt #,##0.00
        values: I=0.0102216156, J=0, K=0.0102216156, L=0.0102216156, M=0.0102216156, N=0.0102216156, O=0.0102216156, P=0.0102216156
[89] A="Changes in net distribution intervals"
[91] C="Time intervals between distributions in different scenarios"
[92] E="Standard number of months between ITN distributions as modeled in this CEA"
    F:P  =Inputs!F73   <- as written in F92
        values: F=#, G=input, H=36, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[93] E="Expected number of months between the previous net distribution and the upcoming distribution in the absence of a grant"
    F:P  =Inputs!F74   <- as written in F93
        values: F=#, G=input, H=-, I=-, J=42, K=-, L=-, M=45, N=45, O=-, P=-
[94] E="Expected number of months between the previous net distribution and the upcoming distribution if a grant is made"
    F:P  =Inputs!F75   <- as written in F94
        values: F=#, G=input, H=-, I=-, J=33, K=-, L=-, M=36, N=35, O=-, P=-
[95] E="Expected reduction in number of months between the previous net distribution and the upcoming distribution if a grant is made" | F="#" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I93-I94,"-")   <- as written in I95  fmt 0
        values: I=-, J=9, K=-, L=-, M=9, N=10, O=-, P=-
[97] C="Costs per distributed net per year for different distribution intervals"
[98] E="Total cost per insecticide-treated net (ITN) distributed"
    F:P  =IF(F93<>"-",Inputs!F16,"-")   <- as written in F98
        values: F=$, G=input, H=-, I=-, J=5.85033, K=-, L=-, M=4.34117, N=5.32824, O=-, P=-
[99] E="Cost per net distributed per year for a standard 36-month distribution interval" | F="$" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I98/($H92/12),"-")   <- as written in I99  fmt "$"#,##0.00
        values: I=-, J=1.95011, K=-, L=-, M=1.447056667, N=1.77608, O=-, P=-
[100] E="Cost per net distributed per year in the absence of a grant" | F="$" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I98/(I93/12),"-")   <- as written in I100  fmt "$"#,##0.00
        values: I=-, J=1.671522857, K=-, L=-, M=1.157645333, N=1.420864, O=-, P=-
[101] E="Cost per net distributed per year if a grant is made" | F="$" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I98/(I94/12),"-")   <- as written in I101  fmt "$"#,##0.00
        values: I=-, J=2.127392727, K=-, L=-, M=1.447056667, N=1.826825143, O=-, P=-
[102] E="Change in cost per net distributed per year as a result of a grant shortening the time interval between distributions" | F="$" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I101-I100,"-")   <- as written in I102  fmt "$"#,##0.00
        values: I=-, J=0.4558698701, K=-, L=-, M=0.2894113333, N=0.4059611429, O=-, P=-
[104] C="Coverage years provided per year for different distribution intervals"
[105] E="Average coverage years provided per net for a standard 36-month distribution interval" | F="#" | G="supp" | H="-"
    I,K:P  =IF(I93<>"-",INDEX('Net decay model'!$I$17:$I$71,MATCH($H92,'Net decay model'!$G$17:$G$71)),"-")   <- as written in I105  (pattern 1 of 2 in this row)  fmt 0.00
        values: I=-, K=-, L=-, M=0.6987123966, N=0.6987123966, O=-, P=-
    J  =IF(J93<>"-",INDEX('Net decay model'!$D$17:$D$71,MATCH($H92,'Net decay model'!$B$17:$B$71)),"-")   <- as written in J105  (pattern 2 of 2 in this row)  fmt 0.00
        values: J=0.5837393909
[106] E="Average coverage years provided per net per year over the length of the distribution interval in the absence of a grant" | F="#" | G="supp" | H="-"
    I,K:P  =IF(I93<>"-",INDEX('Net decay model'!$I$17:$I$71,MATCH(I93,'Net decay model'!$G$17:$G$71)),"-")   <- as written in I106  (pattern 1 of 2 in this row)  fmt 0.00
        values: I=-, K=-, L=-, M=0.6077855608, N=0.6077855608, O=-, P=-
    J  =IF(J93<>"-",INDEX('Net decay model'!$D$17:$D$71,MATCH(J93,'Net decay model'!$B$17:$B$71)),"-")   <- as written in J106  (pattern 2 of 2 in this row)  fmt 0.00
        values: J=0.5194829326
[107] E="Average coverage years provided per net per year over the distribution interval if a grant is made" | F="#" | G="supp" | H="-"
    I,K:L,O:P  =IF(I94<>"-",INDEX('Net decay model'!$I$17:$I$71,MATCH(I94,'Net decay model'!$G$17:$G$71)),"-")   <- as written in I107  (pattern 1 of 3 in this row)  fmt 0.00
        values: I=-, K=-, L=-, O=-, P=-
    J  =IF(J94<>"-",INDEX('Net decay model'!$D$17:$D$71,MATCH(J94,'Net decay model'!$B$17:$B$71)),"-")   <- as written in J107  (pattern 2 of 3 in this row)  fmt 0.00
        values: J=0.6159453193
    M:N  =INDEX('Net decay model'!$I$17:$I$71,MATCH(M94,'Net decay model'!$G$17:$G$71))   <- as written in M107  (pattern 3 of 3 in this row)  fmt 0.00
        values: M=0.6987123966, N=0.7086167614
[108] E="Change in average coverage years provided per net per year as a result of a grant shortening the time interval between distributions" | F="#" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I107-I106,"-")   <- as written in I108  fmt 0.00
        values: I=-, J=0.09646238671, K=-, L=-, M=0.0909268358, N=0.1008312006, O=-, P=-
[110] C="Adjustment for shortening the interval between distributions"
[111] E="Cost per coverage year provided per net per year for a standard 36-month distribution interval" | F="$" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I99/I105,"-")   <- as written in I111  fmt "$"#,##0.00
        values: I=-, J=3.340720243, K=-, L=-, M=2.071033337, N=2.541932859, O=-, P=-
[112] E="Cost per incremental coverage year provided per net per year as a result of a grant shortening the time interval between distributions" | F="$" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I102/I108,"-")   <- as written in I112  fmt "$"#,##0.00
        values: I=-, J=4.725882136, K=-, L=-, M=3.182903384, N=4.026146078, O=-, P=-
[113] E="Cost-effectiveness of shortening the time interval between distributions as a proportion of the cost-effectiveness of funding a standard 36-month interval that wouldn't have happened otherwise" | F="%" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I111/I112,"-")   <- as written in I113  fmt 0%
        values: I=-, J=0.7068987645, K=-, L=-, M=0.6506742706, N=0.6313563418, O=-, P=-
[114] E="Adjustment for program impact being to move distributions closer together" | F="%" | G="calc" | H="-"
    I:P  =IF(I93<>"-",I113-1,0)   <- as written in I114  fmt 0%
        values: I=0, J=-0.2931012355, K=0, L=0, M=-0.3493257294, N=-0.3686436582, O=0, P=0
[116] A="Residual nets from previous distributions"
[118] C="Time intervals between distributions in different scenarios"
[119] E="Standard number of months between ITN distributions as modeled in this CEA" | G="feed"
    F,H:P  =F92   <- as written in F119
        values: F=#, H=36, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[120] E="Expected number of months between the previous net distribution and the upcoming distribution in the absence of a grant" | G="feed"
    F,H:P  =F93   <- as written in F120
        values: F=#, H=-, I=-, J=42, K=-, L=-, M=45, N=45, O=-, P=-
[121] E="Expected number of months between the previous net distribution and the upcoming distribution if a grant is made" | G="feed"
    F,H:P  =F94   <- as written in F121
        values: F=#, H=-, I=-, J=33, K=-, L=-, M=36, N=35, O=-, P=-
[123] C="Net survival beyond three years post-distribution"
[124] E="Expected coverage years remaining per net at the end of a standard 36-month distribution cycle" | F="#" | G="calc" | H="-"
    I,K:P  =INDEX('Net decay model'!$J$17:$J$89,MATCH($H119,'Net decay model'!$G$17:$G$89,0))   <- as written in I124  (pattern 1 of 2 in this row)  fmt 0.00
        values: I=0.2927446385, K=0.2927446385, L=0.2927446385, M=0.2927446385, N=0.2927446385, O=0.2927446385, P=0.2927446385
    J  =INDEX('Net decay model'!$E$17:$E$89,MATCH($H119,'Net decay model'!$B$17:$B$89,0))   <- as written in J124  (pattern 2 of 2 in this row)  fmt 0.00
        values: J=0.09378181817
[125] E="Expected coverage years remaining per net at the end of the distribution cycle in the absence of a grant" | F="#" | G="calc" | H="-"
    I,K:P  =IFERROR(INDEX('Net decay model'!$J$17:$J$89,MATCH(I120,'Net decay model'!$G$17:$G$89,0)),"-")   <- as written in I125  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: I=-, K=-, L=-, M=0.1172632117, N=0.1172632117, O=-, P=-
    J  =IFERROR(INDEX('Net decay model'!$E$17:$E$89,MATCH(J120,'Net decay model'!$B$17:$B$89,0)),"-")   <- as written in J125  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: J=0.03216443167
[126] E="Expected coverage years remaining per net at the end of the distribution cycle if a grant is made" | F="#" | G="calc" | H="-"
    I,K:P  =IFERROR(INDEX('Net decay model'!$J$17:$J$89,MATCH(I121,'Net decay model'!$G$17:$G$89,0)),"-")   <- as written in I126  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: I=-, K=-, L=-, M=0.2927446385, N=0.3212575772, O=-, P=-
    J  =IFERROR(INDEX('Net decay model'!$E$17:$E$89,MATCH(J121,'Net decay model'!$B$17:$B$89,0)),"-")   <- as written in J126  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: J=0.1484665354
[128] C="Residual net retention and discard rate"
[129] E="Proportion of residual nets that is retained at start of a new distribution"
    F:P  =Inputs!F78   <- as written in F129
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[130] E="Proportion of residual nets that is discarded at start of a new distribution"
    F:P  =Inputs!F79   <- as written in F130
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[131] E="Proportion of net durability studies that capture contributions from residual nets"
    F:P  =Inputs!F80   <- as written in F131
        values: F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[133] C="Change in effective coverage years due to residual nets"
[134] E="Coverage years lost as a result of discarding residual nets for a standard 36-month distribution cycle" | F="#" | G="calc" | H="-"
    I:P  =I124*$H130   <- as written in I134  fmt #,##0.00
        values: I=0.1463723193, J=0.04689090908, K=0.1463723193, L=0.1463723193, M=0.1463723193, N=0.1463723193, O=0.1463723193, P=0.1463723193
[135] E="Coverage years lost as a result of discarding residual nets in the absence of a grant" | F="#" | G="calc" | H="-"
    I:P  =IFERROR(I125*$H130,"-")   <- as written in I135  fmt #,##0.00
        values: I=-, J=0.01608221583, K=-, L=-, M=0.05863160583, N=0.05863160583, O=-, P=-
[136] E="Coverage years lost as a result of discarding residual nets if a grant is made" | F="#" | G="calc" | H="-"
    I:P  =IFERROR(I126*$H130,"-")   <- as written in I136  fmt #,##0.00
        values: I=-, J=0.07423326772, K=-, L=-, M=0.1463723193, N=0.1606287886, O=-, P=-
[138] C="Adjustment for net coverage years lost due to residual nets from previous distributions"
[139] E="Change in effective coverage years due to residual nets as a result of making a grant" | F="#" | G="calc" | H="-"
    I:P  =IFERROR(I135-I136,-I134)   <- as written in I139  fmt #,##0.00
        values: I=-0.1463723193, J=-0.05815105189, K=-0.1463723193, L=-0.1463723193, M=-0.08774071344, N=-0.1019971828, O=-0.1463723193, P=-0.1463723193
[140] E="Adjustment for net coverage years lost due to residual nets from previous distributions" | F="%" | G="calc" | H="-"
    I:P  =I139/I52   <- as written in I140  fmt 0%
        values: I=-0.069305701, J=-0.03332208295, K=-0.069305701, L=-0.069305701, M=-0.04154427341, N=-0.04829455655, O=-0.069305701, P=-0.069305701
[142] A="Final effective coverage years provided per net"
[144] C="Effective coverage years provided per net, after adjustments"
[145] E="Effective coverage years provided per net" | F="#" | G="calc" | H="-"
    I:P  =I52*(1+I114)*(1+I140)   <- as written in I145  fmt #,##0.0
        values: I=1.965608617, J=1.192516657, K=1.965608617, L=1.965608617, M=1.31712103, N=1.26901599, O=1.965608617, P=1.965608617
```
