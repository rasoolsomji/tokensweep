# Pure earth BOTEC (more detailed

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="Funded" | K="Unfunded"
[2] F="Overall" | G="Bihar, India" | H="Jharkhand, Uttar Pradesh, West Bengal, or Tamil Nadu, India" | I="Philippines" | K="Michoacán, Mexico" | L="Peru" | N="Notes" | O="Sources" | P="Links"
[4] A="Cost"
[6] D="Accounting cost" | E="$ millions" | N="Includes 15% indirect costs (not including Mexico and Peru)" [note] | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    G  ='Pure Earth budget'!AA8/1000000   <- as written in G6  (pattern 1 of 5 in this row)  fmt "$"#,##0.0
        values: G=1.299573
    H  ='Pure Earth budget'!AA9/1000000   <- as written in H6  (pattern 2 of 5 in this row)  fmt "$"#,##0.0
        values: H=1.329073
    I  ='Pure Earth budget'!AA10/1000000   <- as written in I6  (pattern 3 of 5 in this row)  fmt "$"#,##0.0
        values: I=0.996428
    K  ='Pure Earth budget'!Y17/1000000   <- as written in K6  (pattern 4 of 5 in this row)  fmt "$"#,##0.0
        values: K=0.836243
    L  ='Pure Earth budget'!Y18/1000000   <- as written in L6  (pattern 5 of 5 in this row)  fmt "$"#,##0.0
        values: L=0.957206
    J  EMPTY (no value, no formula)
[8] B="Multiplier for supporting activities"
[9] C="Total costs of funding gaps we included in this analysis (and funded)" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  =sum(G6:I6)   <- as written in F9  fmt "$"#,##0.0
        values: F=3.625074
[10] C="Funding gaps we assessed qualitatively"
[11] D="Bangladesh" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  ='Pure Earth budget'!AA7/1000000   <- as written in F11  fmt "$"#,##0.0
        values: F=0.859336
[12] D="RMS" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  ='Pure Earth budget'!AA11/1000000   <- as written in F12  fmt "$"#,##0.0
        values: F=0.441826
[13] D="Additional 2 countries" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  ='Pure Earth budget'!AA12/1000000   <- as written in F13  fmt "$"#,##0.0
        values: F=1.200543
[14] D="GAHP" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  ='Pure Earth budget'!AA13/1000000   <- as written in F14  fmt "$"#,##0.0
        values: F=0.531
[15] D="MEL" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  ='Pure Earth budget'!AA14/1000000   <- as written in F15  fmt "$"#,##0.0
        values: F=0.865312
[16] D="Comms" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  ='Pure Earth budget'!AA15/1000000   <- as written in F16  fmt "$"#,##0.0
        values: F=0.476531
[17] C="Additional supporting activities which we include in cost multiplier" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  =F11+F12+F14+F15+F16   <- as written in F17  fmt "$"#,##0.0
        values: F=3.174005
[18] C="Total direct activities to which we apply this cost multiplier" | E="$ millions" | O="Pure Earth, Project budget, June 7, 2021" | P="https://docs.google.com/spreadsheets/d/1LW9HWmvrZ3GUW-p4SpCIqwn9ncrdDNlH/edit#gid=1632070898"
    F  =F13+F9   <- as written in F18  fmt "$"#,##0.0
        values: F=4.825617
[19] C="Multiplier for supporting activities" | E="units"
    F  =1+(F17/F18)   <- as written in F19  fmt #,##0.0
        values: F=1.657740761
[21] D="Multiplier for supporting activities" | E="units" | N="This multiplier accounts for Pure Earth's costs that we believe are necessary to accomplish the change in these locations. The estimate relies on a number of subjective judgement calls about the extent to which supporting activities we assessed qualitatively contribute towards the impact of direct activities versus have other benefits, such as the potential to crowd in additional funders to work o…" | P="https://docs.google.com/document/d/1fkyhhdvfzDZvOoOe2fSAg69UB6qjLYROrTuSVurxr6s/edit#heading=h.hcqkpx555ofl"
    G:I,K:L  =$F$19   <- as written in G21  fmt #,##0.0
        values: G=1.657740761, H=1.657740761, I=1.657740761, K=1.657740761, L=1.657740761
    J  EMPTY (no value, no formula)
[22] D="Multiplier for sustained reduction" | E="units" | N="We expect that future funding may be required to sustain a reduction in blood lead levels for the modeled 7 year period. This estimate was an intuitive guess." | P="https://docs.google.com/document/d/1fkyhhdvfzDZvOoOe2fSAg69UB6qjLYROrTuSVurxr6s/edit#heading=h.hcqkpx555ofl"
    G:I,K:L  entered values: G=1.5, H=1.5, I=1.5, K=1.5, L=1.5  fmt #,##0.0
    J  EMPTY (no value, no formula)
[24] D="Estimated "true" cost" | E="$ millions" | N="This is our estimate of the total expected cost to Pure Earth to achieve the gains outlined below. As it includes rough estimates for other supporting activities in the future, we are highly uncertain about this estimate."
    F  =sum(G24:I24)   <- as written in F24  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: F=9.0141494
    G:I,K:L  =product(G6:G22)   <- as written in G24  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: G=3.231532702, H=3.304887731, I=2.477728967, K=2.079411161, L=2.380199105
    J  EMPTY (no value, no formula)
[26] A="Probability of different levels of impact of intervention in covered population" | N="These estimates are informed guesses based on a review of Pure Earth's proposal for each funding gap. We do not feel well-calibrated on these estimates and have not researched them deeply but include them to make our intuitive beliefs explicit. We started from an intuitive guess of 50% chance of impact, and then adjusted up and down based on different gap-specific factors." | O="Pure Earth, Responses to GiveWell's questions, May 26, 2021 Pure Earth, Project proposal, June 8, 2021 Pure Earth, Responses to GiveWell's questions, May 26, 2021" | P="https://docs.google.com/document/d/1fkyhhdvfzDZvOoOe2fSAg69UB6qjLYROrTuSVurxr6s/edit#heading=h.kb10mwopc5hs https://files.givewell.org/files/DWDA%202009/Pure_Earth/Pure_Earth_Responses_to_GiveWells_questions_May_26_2021.pdf https://files.givewell.org/files/DWDA%202009/Pure_Earth/Pure_Earth_Project_proposal_2021.pdf https://files.givewell.org/files/DWDA%202009/Pure_Earth/Pure_Earth_Responses_to_Giv…"
[27] D="Probability of decreasing average BLLs by <0.5 ug/dl"
    E  entered values: E=0
    G:I,K:L  entered values: G=0.35, H=0.5, I=0.5, K=0.5, L=0.5  fmt 0%
    F,J  EMPTY (no value, no formula)
[28] D="Probability of decreasing average BLLs by 0.5-1.5 ug/dl"
    E  entered values: E=1
    G:I,K:L  entered values: G=0.35, H=0.25, I=0.25, K=0.4, L=0.3  fmt 0%
    F,J  EMPTY (no value, no formula)
[29] D="Probability of decreasing average BLLs by 1.5-2.5 ug/dl"
    E  entered values: E=2
    G:I,K:L  entered values: G=0.25, H=0.2, I=0.2, K=0.25, L=0.15  fmt 0%
    F,J  EMPTY (no value, no formula)
[30] D="Probability of decreasing average BLLs by >3 ug/dl"
    E  entered values: E=3
    G:I,K:L  entered values: G=0.05, H=0.05, I=0.05, K=0.05, L=0.05  fmt 0%
    F,J  EMPTY (no value, no formula)
[31] D="Expected decrease in BLLs in covered population (ug/dl)" [note]
    G:I,K:L  =SUMPRODUCT(G27:G30,$E$27:$E$30)   <- as written in G31  fmt #,##0.0
        values: G=1, H=0.8, I=0.8, K=1.05, L=0.75
    J  EMPTY (no value, no formula)
[33] A="Probability of different % of the population covered by regulation" | N="These estimates are informed guesses based on a review of Pure Earth's proposal for each funding gap. We do not feel well-calibrated on these estimates and have not researched them deeply but include them to make our intuitive beliefs explicit. While Pure Earth's goal is to reduce BLLs across the country / state(s) level, it is unclear whether interventions will truly cover the entire population. …" | P="https://docs.google.com/document/d/1fkyhhdvfzDZvOoOe2fSAg69UB6qjLYROrTuSVurxr6s/edit#heading=h.kb10mwopc5hs"
[34]
    D,G:I,K:L  entered values: D=0.1, G=0.35, H=0.4, I=0.4, K=0.4, L=0.4  fmt 0%
    E:F,J  EMPTY (no value, no formula)
[35]
    D,G:I,K:L  entered values: D=0.25, G=0.3, H=0.32, I=0.32, K=0.4, L=0.35  fmt 0%
    E:F,J  EMPTY (no value, no formula)
[36]
    D,G:I,K:L  entered values: D=0.5, G=0.1, H=0.15, I=0.15, K=0.1, L=0.1  fmt 0%
    E:F,J  EMPTY (no value, no formula)
[37]
    D,G:I,K:L  entered values: D=0.75, G=0.1, H=0.08, I=0.08, K=0.05, L=0.1  fmt 0%
    E:F,J  EMPTY (no value, no formula)
[38]
    D,G:I,K:L  entered values: D=1, G=0.15, H=0.05, I=0.05, K=0.05, L=0.05  fmt 0%
    E:F,J  EMPTY (no value, no formula)
[39] D="Expected proportion of population covered"
    G:I,K:L  =SUMPRODUCT(G34:G38,$D$34:$D$38)   <- as written in G39  fmt 0%
        values: G=0.385, H=0.305, I=0.305, K=0.2775, L=0.3025
    J  EMPTY (no value, no formula)
[41] A="Impact on BLL"
[42] D="Expected reduction in country average BLL (ug/dl)" | E="ug/dl" | P="https://docs.google.com/document/d/1fkyhhdvfzDZvOoOe2fSAg69UB6qjLYROrTuSVurxr6s/edit#heading=h.kb10mwopc5hs"
    G:I,K:L  =G39*G31   <- as written in G42  fmt 0.0
        values: G=0.385, H=0.244, I=0.244, K=0.291375, L=0.226875
    J  EMPTY (no value, no formula)
[45] A="Absolute population covered"
[46] C="Cohorts covered (for effect on IQ)"
[47] D="Child births per year" | O="Knoema, World Data Atlas, 2018 crude birth rate for Bihar, India Government of India, Office of the Registrar General & Census Commissioner, Primary Census Data Highlights: Chapter 1 Macrotrends, India Birth Rate 1950-2021 (accessed August 9, 2021) Macrotrends, Mexico Birth Rate 1950-2021 (accessed August 9, 2021) Government of Mexico, National Institute of Statistics and Geography, Mexico in Figu…" | P="https://knoema.com/atlas/India/Bihar/Birth-rate https://www.censusindia.gov.in/2011census/PCA/PCA_highlights/pca_highlights_file/India/Chapter-1.pdf https://www.macrotrends.net/countries/IND/india/birth-rate https://www.macrotrends.net/countries/MEX/mexico/birth-rate https://files.givewell.org/files/DWDA%202009/Pure_Earth/Government_of_Mexico_National_Institute_of_Statistics_and_Geography_Mexico_i…"
    G  =104099452*26.2/1000   <- as written in G47  (pattern 1 of 4 in this row)  fmt #,##0
        values: G=2727405.642
    H  =((32988134+199812341+91276115+72147030)/4)*17.592/1000   <- as written in H47  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=1742591.481
    I,L  =sumifs('IHME live births forecast'!$I$3:$I$898,'IHME live births forecast'!$B$3:$B$898,I$2,'IHME live births forecast'!$C$3:$C$898,"2022")   <- as written in I47  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=2619967, L=771959.4
    K  =4748846*(16.892/1000)   <- as written in K47  (pattern 4 of 4 in this row)  fmt #,##0
        values: K=80217.50663
    J  EMPTY (no value, no formula)
[48] D="Number of years benefits are counterfactually sustained for (assuming additional funding)" | N="We are very uncertain about this assumption. For a grant we recommended to the Centre for Pesticide Suicide Prevention, we assumed nine years of benefit." | P="https://docs.google.com/document/d/1fkyhhdvfzDZvOoOe2fSAg69UB6qjLYROrTuSVurxr6s/edit#heading=h.64kuoj2dxt28"
    G:I,K:L  entered values: G=7, H=7, I=7, K=7, L=7
    J  EMPTY (no value, no formula)
[49] D="Children in country cohorts (before population covered adjustment)"
    G:H  =G47*G48   <- as written in G49  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=19091839.5, H=12198140.37
    I,K:L  =PRODUCT(I47:I48)   <- as written in I49  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=18339769, K=561522.5464, L=5403715.8
    J  EMPTY (no value, no formula)
[51] A="Value of reducing BLL by 1 during childhood"
[53] C="IQ benefits"
[54] D="Estimated IQ point loss per 1 μg/dl increase in blood levels throughout childhood" | E="IQ points" | P="https://docs.google.com/document/d/1fkyhhdvfzDZvOoOe2fSAg69UB6qjLYROrTuSVurxr6s/edit#heading=h.bvuneiugji0"
    G:I,K:L  =0.2*75%   <- as written in G54  fmt 0.00
        values: G=0.15, H=0.15, I=0.15, K=0.15, L=0.15
    J  EMPTY (no value, no formula)
[56] D="Increase in units of ln(consumption) per IQ point gained" | E="units of ln(consumption)" | P="https://docs.google.com/document/d/1fkyhhdvfzDZvOoOe2fSAg69UB6qjLYROrTuSVurxr6s/edit#heading=h.bvuneiugji0"
    F  =ln(1+0.0067)   <- as written in F56  fmt #,##0.000
        values: F=0.006677654753
[57] D="Discount rate" | E="%" | O="GiveWell, 2021 cost-effectiveness analysis, version 2" | P="https://docs.google.com/spreadsheets/d/11HsJLpq0Suf3SK_PmzzWpK1tr_BTd364j0l3xVvSCQw/edit#gid=1362437801&range=A37:E37"
    F  entered values: F=0.04  fmt 0%
[58] D="Average number of years between infancy and start of long-term benefits" | E="years" | N="When evaluating the long-term income effects of deworming programs, we estimate that the number of years until benefits start is 8 years. For lead reduction, treatment effectively begins after a child is born, whereas for deworming, we model the average age of treatment as 9 years old. For this reason, we roughly guess the number of years until benefits start is 15 years for lead elimination." | O="GiveWell, 2021 cost-effectiveness analysis, version 2" | P="https://docs.google.com/spreadsheets/d/11HsJLpq0Suf3SK_PmzzWpK1tr_BTd364j0l3xVvSCQw/edit#gid=472531943&range=A17:G17"
    F  entered values: F=15
[59] D="Benefit on one year's income (discounted back because of delay between the effect of lead reduction on BLLs and working for income)" | E="units of ln(consumption)"
    F  =F56/(1+F57)^F58   <- as written in F59  fmt #,##0.0000
        values: F=0.003707864646
[60] D="Duration of long-term benefits" | E="years" | N="We use the same estimate for the duration of long-term benefits as we do when estimating the long-term income effects from deworming." | O="GiveWell, 2021 cost-effectiveness analysis, version 2" | P="https://docs.google.com/spreadsheets/d/11HsJLpq0Suf3SK_PmzzWpK1tr_BTd364j0l3xVvSCQw/edit#gid=472531943&range=A19:G19"
    F  entered values: F=40
[62] D="Present value of lifetime benefits from increasing IQ by 1 unit (in terms of increases in ln(consumption))" | E="units of ln(consumption)"
    F  =pv(F57,F60,-F59,,1)   <- as written in F62  fmt #,##0.000
        values: F=0.07632448359
[64] D="Multiplier for resource sharing within households" | E="units" | N="We use the same estimate for the resource sharing multiplier as we do when estimating the long-term income effects from deworming." | O="GiveWell, 2021 cost-effectiveness analysis, version 2" | P="https://docs.google.com/spreadsheets/d/11HsJLpq0Suf3SK_PmzzWpK1tr_BTd364j0l3xVvSCQw/edit#gid=472531943&range=A23:G23"
    F  entered values: F=2
[66] D="Adjusted long-term benefits from increasing IQ by 1 unit" | E="units of ln(consumption)"
    F  =F64*F62   <- as written in F66  fmt #,##0.00
        values: F=0.1526489672
[67] D="Moral weight for a 1 unit increase in ln(consumption)" [note] | E="doublings of consumption for one year" | O="GiveWell, 2021 cost-effectiveness analysis, version 2" | P="https://docs.google.com/spreadsheets/d/11HsJLpq0Suf3SK_PmzzWpK1tr_BTd364j0l3xVvSCQw/edit#gid=1362437801&range=A22:C22"
    F  entered values: F=1.44
[69] D="Units of value from increasing IQ by 1" [note]
    G:I,K:L  =$F$67*$F$66   <- as written in G69  fmt 0.00
        values: G=0.2198145127, H=0.2198145127, I=0.2198145127, K=0.2198145127, L=0.2198145127
    J  EMPTY (no value, no formula)
[70] D="Units of value from increasing IQ by 0.15"
    G:I  =G69*G54   <- as written in G70  (pattern 1 of 2 in this row)  fmt 0.000
        values: G=0.03297217691, H=0.03297217691, I=0.03297217691
    K:L  =product(K54:K69)   <- as written in K70  (pattern 2 of 2 in this row)  fmt 0.000
        values: K=0.03297217691, L=0.03297217691
    J  EMPTY (no value, no formula)
[72] D="Total units of value from reducing BLL by 1 ug/dl in one person throughout childhood"
    G:I,K:L  =G70   <- as written in G72  fmt 0.000
        values: G=0.03297217691, H=0.03297217691, I=0.03297217691, K=0.03297217691, L=0.03297217691
    J  EMPTY (no value, no formula)
[74] A="Cost-effectiveness"
[75] D="Expected units of value"
    F  =sum(G75:I75)   <- as written in F75  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=488041.2405
    G:I,K:L  =G72*G49*G42   <- as written in G75  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=242357.3111, H=98136.61507, I=147547.3143, K=5394.697618, L=40422.83451
    J  EMPTY (no value, no formula)
[76] D="Units of value per $1,000"
    F:I,K:L  =F75/(F24*1000)   <- as written in F76  fmt #,##0
        values: F=54.14168536, G=74.99763533, H=29.69438694, I=59.54941654, K=2.59433907, L=16.9829635
    J  EMPTY (no value, no formula)
[77] D="Units of value per $1,000 (GiveDirectly's cash transfer program)" | O="GiveWell, 2021 cost-effectiveness analysis, version 2" | P="https://docs.google.com/spreadsheets/d/11HsJLpq0Suf3SK_PmzzWpK1tr_BTd364j0l3xVvSCQw/edit#gid=1680005064&range=A38:B38"
    F:I,K:L  entered values: F=3.4, G=3.4, H=3.4, I=3.4, K=3.4, L=3.4
    J  EMPTY (no value, no formula)
[79] D="Cost-effectiveness in multiples of cash transfers"
    F:I,K:L  =F76/F77   <- as written in F79  fmt #,##0
        values: F=15.9240251, G=22.05812804, H=8.733643218, I=17.51453428, K=0.7630409029, L=4.994989263
    J  EMPTY (no value, no formula)
[81] A="Willingness to pay (USD)"
[82] D="For a reduction of 1 ug/dl in 1 person throughout childhood (at a cost-effectiveness threshold of 10x cash transfers)"
    F  =G72/(G77/1000*10)   <- as written in F82  fmt "$"#,##0.00
        values: F=0.9697699091
[83] D="For a reduction of 1 ug/dl in 1 person throughout childhood (at a cost-effectiveness threshold of 5x cash transfers)"
    F  =G72/(G77/1000*5)   <- as written in F83  fmt "$"#,##0.00
        values: F=1.939539818
[85] A="Speculative adjustments for factors we haven't fully considered"
[87] D="Adjustment for morbidity and mortality" | O="We have not investigated these estimates because we did not think they would change our conclusions about making this grant. We include them here to be explicit about our guesses about what further investigation will conclude"
    F  entered values: F=1.2  fmt 0%
[88] D="Adjustment for government resources required to achieve reductions" | O="We have not investigated these estimates because we did not think they would change our conclusions about making this grant. We include them here to be explicit about our guesses about what further investigation will conclude"
    F  entered values: F=0.9  fmt 0%
[89] D="Adjustment for reduced social harm (e.g. crime, aggression)" | O="We have not investigated these estimates because we did not think they would change our conclusions about making this grant. We include them here to be explicit about our guesses about what further investigation will conclude"
    F  entered values: F=1.05  fmt 0%
[90] D="Total adjustment"
    F  =product(F87:F89)   <- as written in F90  fmt 0%
        values: F=1.134
[92] D="Adjusted cost-effectiveness (in multiples of cash transfers)"
    F:I,K:L  =$F$90*F79   <- as written in F92  fmt 0
        values: F=18.05784447, G=25.01391719, H=9.903951409, I=19.86148187, K=0.8652883838, L=5.664317825
    J  EMPTY (no value, no formula)
```
