# DMI childhood mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter name" | C="Unit" | D="Source" | E="Notes"
[2] A="Disease and demographic parameters" | I="Assumptions and limitations"
[3] A="Disability weight for diarrheoa" | C="disability weight" | D="GBD weights"
    B  entered values: B=0.188
[4] A="Percent of < 5YO suffer diarrhoea per year" | C="%" | D="https://vizhub.healthdata.org/gbd-results/" | I="* Does not include additional benefits from increasing rates of attending ANC appointments/ births in health facilities."
    B  entered values: B=0.039  fmt 0.00%
[5] A="Percent of children with diarrhoea who seek out treatment in absence of intervention" | C="%" | D="DHS" | I="* Does not include spillover effects"
    B  entered values: B=0.63  fmt 0%
[6] A="Mortality rate diarrheoa <5 YO" | C="rate" | D="https://vizhub.healthdata.org/gbd-results/" | E="Used death and prevlance numbers for diarrhoeal diseases in Burkina Faso <5 YO. Note this is for diarrheal diseases specifically, not any occurence of diarrhoea"
    B  entered values: B=0.06
[7] A="Disability weight for lower respiratory infection" | C="disability weight" | D="GBD weights"
    B  entered values: B=0.051
[8] A="Percent of < 5YO who suffer lower respiratory infection per year" | C="%" | D="DHS Graph 8 (note it's in French). Divided by two since it is 15% in the 2 years prior to interview"
    B  entered values: B=0.0023  fmt 0.00%
[9] A="Percent of children with lower respiratory infection who seek out treatment in absence of intervention" | C="%" | D="DHS"
    B  entered values: B=0.8  fmt 0%
[10] A="Mortality rate lower respiratory infections < 5YO" | C="rate" | D="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7122747/#:~:text=7.4.,-5%20Case%20Fatality&text=Case%20fatality%20ratios%20for%20acute,%E2%80%93142%5D%20in%20developing%20countries." | E="The GBD estimates place a higher number of deaths than overall prevlance, in burkina faso? I therefore used paper instead, this is in 7.4.5. ('in developing countries')."
    B  entered values: B=0.2
[11] A="Percent of <5YO who have malaria" | C="%" | D="https://vizhub.healthdata.org/gbd-results/"
    B  entered values: B=0.3565  fmt 0.00%
[12] A="Percent of children with malaria that seek out treatment in absence of intervention" | C="%" | D="https://dhsprogram.com/pubs/pdf/PR139/PR139.pdf graph 8 (in french)" | E="Not sure about this estimate, I used the percent of children with fever whose parents seek out treatment"
    B  entered values: B=0.75  fmt 0%
[13] A="Disability weight for malaria" | C="disability weight" | D="GBD weights" | E="Weight for moderate malaria"
    B  entered values: B=0.051
[14] A="Mortality rate malaria <5 YO" | C="rate" | D="https://vizhub.healthdata.org/gbd-results/" | E="Used death and prevlance numbers for malaria in Burkina Faso <5 YO"
    B  entered values: B=0.0118
[15] A="Length that radio show was on radios" | C="years" | D="page 2" | E="RCT ran for 35 months"
    B  entered values: B=2.9
[17] A="Intervention parameters"
[18] A="Total number of people reached per year" | C="No" | D="page 2"
    B  entered values: B=2400000
[19] A="Number of <5YO reached per year" | C="No" | D="page 2"
    B  entered values: B=480000
[20] A="% increase in consultations for malaria" | C="%" | D="This is the difference between the control and intervention arms, averaged across 3 years. 'Analysis of health facility consultation data' section" | E="I assume a campaign would not last >3 years"
    B  entered values: B=0.426  fmt 0.00%
[21] A="% increase in consultations for lower resp infections" | C="%" | D="This is the difference between the control and intervention arms, averaged across 3 years. 'Analysis of health facility consultation data' section" | E="I assume a campaign would not last >3 years"
    B  entered values: B=0.25  fmt 0%
[22] A="% increase in consultations for diarrheoa" | C="%" | D="This is the difference between the control and intervention arms, averaged across 3 years. 'Analysis of health facility consultation data' section" | E="I assume a campaign would not last >3 years"
    B  entered values: B=0.8  fmt 0%
[23] A="External generalisability discount for RCT" | C="proportion" | D="Subjective estimate" | E="I am discounting because 1). other regions might not be so amenable to this kind of intervention (rural, cheap radio access, people who live within easy walking district of a clinic) and 2). the RCT used a saturation+ design, with high coverage of the radio program. A real situation would likely not achieve as high a coverage. 3) general concerns about external generalisability of RCTs. On the oth…"
    B  entered values: B=0.3
[24] A="Reduction in DALYs due to treatment: diarrhoea" | C="%" | D="Subjective estimate" | E="Couldn't find data. I am assuming that available treatment is not perfect, doesn't always work, isn't always available etc"
    B  entered values: B=0.5  fmt 0%
[25] A="Reduction in DALYs due to treatment: malaria" | C="%" | D="Subjective estimate" | E="Assuming that available treatment is not perfect, doesn't always work, isn't always available, not all the kids will benefit from treatment (i.e. don't have disease at hand) etc"
    B  entered values: B=0.5  fmt 0%
[26] A="Reduction in DALYs due to treatment: lower respiratiory infections" | C="%" | D="Subjective estimate" | E="Assuming that available treatment is not perfect, doesn't always work, isn't always available, not all the kids will benefit from treatment (i.e. don't have disease at hand) etc"
    B  entered values: B=0.5  fmt 0%
[27] A="Reduction in death to to treatment: malaria" | C="%" | D="Subjective estimate" | E="I think that treatment will be more successful in avoiding death (relative to reducing DALYs)"
    B  entered values: B=0.75  fmt 0%
[28] A="Reduction in death due to treatment: diarrhoea" | C="%" | D="Subjective estimate" | E="I think that treatment will be more successful in avoiding death (relative to reducing DALYs)"
    B  entered values: B=0.75  fmt 0%
[29] A="Reduction in death due to treatment: lower respiratory infections" | C="%" | D="Subjective estimate" | E="I think that treatment will be more successful in avoiding death (relative to reducing DALYs)"
    B  entered values: B=0.75  fmt 0%
[30] A="Discount for number of deaths" | C="proportion" | D="Subjective estimate" | E="I think it is plausible that the most ill children would have been more likely to get medical care even w/o intervention (aka perhaps the children newly getting treatment due to intervention are systematically more likely to not have severe illness)"
    B  entered values: B=0.2
[32] A="Calculations"
[33] A="Illness/ death stemming from diarrhoea"
[34] A="Number of children (of sample whose parents listen to radio) who get diarrheoa per year" | C="No"
    B  =B4*B19   <- as written in B34
        values: B=18720
[35] A="Number children suffering from diarrhoea who get treatment, WO intervention, per year" | C="No"
    B  =B34*B5   <- as written in B35
        values: B=11793.6
[36] A="Number children who newly seek out treatment per year" | C="No"
    B  =B35*(B22)   <- as written in B36
        values: B=9434.88
[37] A="DALYs averted, by treating more diarrhoea cases through duration of RCT" | C="No" | D="disability weight of diarrhoea x number who newly get treatment x reduction in DALYs from getting treated"
    B  =B36*B24*B3*B15   <- as written in B37  fmt 0
        values: B=2571.948288
[38] A="Number of child diarrhoea deaths averted duration of RCT, with death-specific discount" | C="No" | D="mortality rate of diarrhoea x reduction in death from getting treatment x number of children newly treated"
    B  =B36*B6*B27*B30*B15   <- as written in B38
        values: B=246.250368
[40] A="Illness/ death stremming from lower respiratory infections"
[41] A="Number of children who get lower respiratory infections per yr" | C="No"
    B  =B19*B8   <- as written in B41
        values: B=1104
[42] A="Number of children suffering from resp infections who get treatment, W/O intervention, per year" | C="No"
    B  =B41*B9   <- as written in B42
        values: B=883.2
[43] A="Number of children who newly seek out treatment, per year" | C="No"
    B  =B21*B42   <- as written in B43
        values: B=220.8
[44] A="DALYs averted through duration of RCT, by treating more resp infections" | C="No"
    B  =B43*B26*B7*B15   <- as written in B44
        values: B=16.32816
[45] A="Number of child resp infections deaths averted through duration of RCT, with death-specific discount" | C="No"
    B  =B43*B10*B29*B30*B15   <- as written in B45
        values: B=19.2096
[47] A="Illness/ death stemming from malaria"
[48] A="Number of children who get malaria per year" | C="No"
    B  =B19*B11   <- as written in B48
        values: B=171120
[49] A="Number of children suffering from malaria who get treatment, W/O intervention, per year" | C="No"
    B  =B48*B12   <- as written in B49
        values: B=128340
[50] A="Number children who newly seek out treatment, per year" | C="No"
    B  =B49*B20   <- as written in B50
        values: B=54672.84
[51] A="DALYs averted through duration of RCT, by treating more malaria cases" | C="No"
    B  =B50*B25*B13*B15   <- as written in B51
        values: B=4043.056518
[52] A="Number of child malaria deaths averted through duration of RCT, with death-specific discount" | C="No"
    B  =B50*B14*B27*B30*B15   <- as written in B52
        values: B=280.6356877
[54] A="Costs"
[55] A="Total costs" | C="$" | D="Table 1, total costs (annual costs, average over study period column)"
    B  entered values: B=7749128
[57] A="Cost effectiveness"
[59] A="Worst case scenario: results only last during airing of radio show"
[60] A="Probability of scenario"
    B  entered values: B=0.75  fmt 0%
[61] A="Total DALYs averted from preventing illness (not inc those from averting deaths), with generalisability discount" | C="No" | D="Doesn't include DALYs from averting childhood deaths"
    B  =(B37+B44+B51)*(1-B23)   <- as written in B61
        values: B=4641.933076
[62] A="Total number of childhood deaths averted, with generalisability discount" | C="No"
    B  =(B45+B52+B38)*(1-B23)   <- as written in B62
        values: B=382.266959
[63] A="Total no. WELLBY-equivalents, inc discount" | C="WELLBY equivalents" | D="Using 1 DALY = 3.6 WELLBY conversion"
    B  =(B61*3.7)+(B62*234)   <- as written in B63
        values: B=106625.6208
[64] A="Total costs" | C="$" | D="Table 1, total costs (annual costs, average over study period column)"
    B  =B55   <- as written in B64
        values: B=7749128
[65] A="$/ WELLBY (capital plus recurring costs)" | C="$/WELLBY"
    B  =B64/B63   <- as written in B65
        values: B=72.67604111
[66] A="GD multiples" | C="GDX" | D="$157 per WELLBY for GD"
    B  =164/B65   <- as written in B66
        values: B=2.25658962
[68] A="Medium case scenario: strongly diminuishing effects over 4 years"
[69] A="Probability of scenario" | C="percentage" | D="Subjective estimate"
    B  entered values: B=0.2  fmt 0%
[70] A="Discount rate" | C="rate"
    B  entered values: B=0.6
[71] A="Years of effectiveness"
    B  entered values: B=4
[72] A="Total DALYs averted from preventing illness (not inc those from averting deaths), with generalisability discount" | C="No" | D="Doesn't include DALYs from averting childhood deaths"
    B  =PV(B70,B71,-B61,0,10)   <- as written in B72  fmt #,##0.00
        values: B=10489.6808
[73] A="Total number of childhood deaths averted"
    B  =PV(B70,B71,-B62,0,1)   <- as written in B73  fmt #,##0.00
        values: B=863.8337335
[74] A="Total number of WELLBY-equivalents from intervention"
    B  =(B73*234)+(B72*3.7)   <- as written in B74
        values: B=240948.9126
[75] A="$/ WELLBY (capital plus recurring costs)" | C="$/WELLBY"
    B  =B55/B74   <- as written in B75
        values: B=32.16087558
[76] A="GD multiples" | C="GDX" | D="$164 per WELLBY for GD"
    B  =164/B75   <- as written in B76
        values: B=5.099363653
[78] A="Best case scenario: moderately diminuishing effects for 8 years"
[79] A="Probability of scenario" | C="percentage" | D="Subjective estimate"
    B  entered values: B=0.05  fmt 0%
[80] A="Discount rate" | C="rate"
    B  entered values: B=0.1
[81] A="Years of effectiveness"
    B  entered values: B=8
[82] A="Total DALYs averted from preventing illness (not inc those from averting deaths), with generalisability discount" | C="No" | D="Doesn't include DALYs from averting childhood deaths"
    B  =PV(B80,B81,-B61,0,10)   <- as written in B82  fmt #,##0.00
        values: B=27240.80741
[83] A="Total number of childhood deaths averted"
    B  =PV(B80,B81,-B62,0,1)   <- as written in B83  fmt #,##0.00
        values: B=2243.302616
[84] A="Total number of WELLBY-equivalents from intervention"
    B  =(B83*234)+(B82*3.7)   <- as written in B84
        values: B=625723.7995
[85] A="$/ WELLBY (capital plus recurring costs)" | C="$/WELLBY"
    B  =B55/B84   <- as written in B85
        values: B=12.38426284
[86] A="GD multiples" | C="GDX" | D="$164 per WELLBY for GD"
    B  =164/B85   <- as written in B86
        values: B=13.24261299
[88] A="Overall cost-effectiveness, weighted by probability of each scenario"
    B  =(B79*B86)+(B69*B76)+(B60*B66)   <- as written in B88
        values: B=3.374445595
```
