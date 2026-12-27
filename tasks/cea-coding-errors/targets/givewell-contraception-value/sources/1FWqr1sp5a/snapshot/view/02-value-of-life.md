# Value of life

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="<1 year" | F="1-4 years" | G="5-9 years" | H="10-14 years" | I="15-19 years" | J="20-24 years" | K="25-29 years" | L="30-34 years" | M="35-39 years" | N="40-44 years" | O="45-49 years" | P="50-54 years" | Q="55-59 years" | R="60-64 years" | S="65-69 years" | T="70-74 years" | U="75-79 years" | V="80-84 years" | W="85+ years" | X="Notes" | Y="Source" | Z="Future improvements" | AA="Other limitations"
[2] A="Income"
[3] C="Economic value of doubling consumption for one year relative to a WALY" | X="Taking the low end of Josh's report of other estimates (doubling consummption is equally valuable to half a DALY). I choose the low end because I would guess that individuals with lower-income value additional income more relative to health." | Y="https://blog.givewell.org/2017/11/07/how-givewell-and-mainstream-policymakers-compare-the-good-achieved-by-different-programs/" | Z="Incorporate any evidence we get from the iDI study in Kenya." | AA="https://blog.givewell.org/2017/11/07/how-givewell-and-mainstream-policymakers-compare-the-good-achieved-by-different-programs/"
    D  entered values: D=0.5
[4] C="Effect of doubling income for whole life on life expectancy (years)" | X="Informal guess. Calibrated with this study from the US (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4866586/) which I haven't reviewed in depth. It finds moving from the third income quartile ($83k) to the second ($47k) is associated with a ~3 year reduction in life expectancy." | Y="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4866586/" | Z="Look for evidence from LMICs, or particularly low income populations" | AA="My impression from 15 mins research is a lot of this evidence relies on cross-country regressions, which probably don't give a good estimate of the effect of raising an individual's income (rather than a whole country). To do this rigorously, I need to check the right things are being controlled for because some possible controls will be causally downstream of rising income (e.g. improved health b…"
    D  entered values: D=3
[5] C="Average years of work" | X="In line with our estimate for the duration of long term benefits for deworming." | Y="https://docs.google.com/spreadsheets/d/1nvjE8ab50bNeCG7YuJ_OxX0PUReDarXfUjwu99o3pp0/edit#gid=472531943" | Z="None planned"
    D  entered values: D=40
[6] C="Effect of doubling income for one year on life expectancy"
    D  =D4/D5   <- as written in D6  fmt 0.00
        values: D=0.075
[8] C="Value of doubling consumption for one year relative to a WALY"
    D  =D6+D3   <- as written in D8  fmt 0.00
        values: D=0.575
[10] A="Survival model"
[11] C="lx - number of people left alive at age x (Kenya)" | X="The number of people from a 100,000 person cohort who are alive at the beginning of the age bracket. I use Kenya as broadly representative because I couldn't find a quick way to find a life table for low-income countries generally." | Y="Global Health Observatory, October 2018"
    E:W  entered values: E=100000, F=96029.32, G=94615.5, H=93807.37, I=93210.08, J=92118.75, K=90600.63, L=88956.28, M=87067.45, N=84650.83, O=81751.74, P=78405.85, Q=74197.2, R=69385.56, S=62888.92, T=54138.18, U=42790.91, V=29184.66, W=15638.43  fmt #,##0
[12] C="Survival rate" | X="The proportion of people who were alive at the beginning of the age bracket who survived to the end of the age bracket."
    E:V  =F11/E11   <- as written in E12  fmt 0%
        values: E=0.9602932, F=0.9852772049, G=0.991458799, H=0.9936328031, I=0.9882917169, J=0.9835199674, K=0.9818505677, L=0.9787667605, M=0.9722442773, N=0.9657523736, O=0.9590725531, P=0.9463222451, Q=0.9351506526, R=0.9063689909, S=0.8608540264, T=0.7904017091, U=0.682029431, V=0.5358441729
    W  entered values: W=0  fmt 0%
[13] C="Cumulative survival rate" | X="The proportion of the cohort who are alive at the end of the age bracket"
    E:W  =product($E$12:E12)   <- as written in E13  fmt 0%
        values: E=0.9602932, F=0.946155, G=0.9380737, H=0.9321008, I=0.9211875, J=0.9060063, K=0.8895628, L=0.8706745, M=0.8465083, N=0.8175174, O=0.7840585, P=0.741972, Q=0.6938556, R=0.6288892, S=0.5413818, T=0.4279091, U=0.2918466, V=0.1563843, W=0
[14] C="Proportion of cohort that die in this age bracket"
    E:V  =(E11-F11)/$E$11   <- as written in E14  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.0397068, F=0.0141382, G=0.0080813, H=0.0059729, I=0.0109133, J=0.0151812, K=0.0164435, L=0.0188883, M=0.0241662, N=0.0289909, O=0.0334589, P=0.0420865, Q=0.0481164, R=0.0649664, S=0.0875074, T=0.1134727, U=0.1360625, V=0.1354623
    W  =W11/$E$11   <- as written in W14  (pattern 2 of 2 in this row)  fmt 0.0%
        values: W=0.1563843
[17] A="Direct badness of death"
[19] B="Inputs"
[20] C="Kenya remaining life expectancy at age x" | X="We use life expectancy tables from the Global Health Observatory. We use Kenya as a proxy for life expectancy in every country in which our charities work" | Y="Global Health Observatory, October 2018" | Z="Use country-specific data depending on where our charities work or use life tables for all low-income countries as a broad measure; Adjust for wellbeing or health at different ages" | AA="I believe (but haven't confirmed) that life tables are calculated from past mortality data, and aren't intended to predict future changes in life expectancy; I've assumed the population is 50:50 male and female"
    E:W  =averageifs(GHO_LifeTables!$Z$3:$Z$40,GHO_LifeTables!$E$3:$E$40,E$1)   <- as written in E20  fmt 0.0
        values: E=66.67912, F=68.18885, G=65.146215, H=60.57737, I=55.90178, J=51.40177, K=47.05898, L=42.75257, M=38.48807, N=34.363695, O=30.33313, P=26.31985, Q=22.430225, R=18.574575, S=14.961385, T=11.686725, U=8.82986, V=6.467195, W=4.65148
[21] C="Acquired life potential subjective estimate" | X="This value represents the interest someone has in their future self. I've revised this upwards substantially since last year. The main reason for the update was reading this discussion between Jeff McMahan (who came up with the Time-relative interest account, which motivates ALP) and John Broome (http://blog.practicalethics.ox.ac.uk/2013/02/jeff-mcmahan-and-john-broome-discuss-the-value-of-life-an…"
    E:W  entered values: E=0.2, F=0.6, G=0.85, H=0.95, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1
[23] B="Summary"
[24] C="WALYs lost because of direct badness of death"
    E:W  =E20*E21   <- as written in E24  fmt 0.0
        values: E=13.335824, F=40.91331, G=55.37428275, H=57.5485015, I=55.90178, J=51.40177, K=47.05898, L=42.75257, M=38.48807, N=34.363695, O=30.33313, P=26.31985, Q=22.430225, R=18.574575, S=14.961385, T=11.686725, U=8.82986, V=6.467195, W=4.65148
[26] A="Grief"
[28] B="Inputs"
[29] C="Subjective estimate (WALY burden)" | X="These are subjective estimates of how much grief is felt by the parents or children when someone dies." | Z="Look at evidence of the effect of losing a close family member on subjective reported wellbeing (https://link.springer.com/article/10.1007/s10902-015-9624-x)"
    E:I,S:W  entered values: E=0.3, F=0.4, G=0.4, H=0.4, I=0.3, S=0.1, T=0.1, U=0.1, V=0.1, W=0.1
    J:R  =I29-0.02   <- as written in J29
        values: J=0.28, K=0.26, L=0.24, M=0.22, N=0.2, O=0.18, P=0.16, Q=0.14, R=0.12
[30] C="Subjective estimate (time)" | X="The linked study (which I've only glanced at) suggests feelings persist over more than 10 years" | Y="https://link.springer.com/article/10.1007/s10902-015-9624-x" | Z="Look at evidence of the effect of losing a close family member on subjective reported wellbeing. Discount the future"
    E:W  entered values: E=10, F=10, G=10, H=10, I=10, J=10, K=10, L=10, M=10, N=10, O=10, P=10, Q=10, R=10, S=10, T=10, U=10, V=10, W=10
[31] C="Subjective estimate (number of people)" | X="I've assumed the majority of the grief is felt by all other members of the household."
    E:W  =E44-1   <- as written in E31  fmt 0.0
        values: E=3.7, F=3.7, G=3.7, H=3.7, I=3.7, J=3.7, K=3.7, L=3.7, M=3.7, N=3.7, O=3.7, P=3.7, Q=3.7, R=3.7, S=3.7, T=3.7, U=3.7, V=3.7, W=3.7
[32] B="Summary"
[33] C="WALYs lost because of grief"
    E:W  =product(E29:E31)   <- as written in E33  fmt 0.0
        values: E=11.1, F=14.8, G=14.8, H=14.8, I=11.1, J=10.36, K=9.62, L=8.88, M=8.14, N=7.4, O=6.66, P=5.92, Q=5.18, R=4.44, S=3.7, T=3.7, U=3.7, V=3.7, W=3.7
[34] C="Counterfactual WALYs lost because of later death"
    E:W  =SUMPRODUCT(F$14:$W14,F$33:$W33)/sum(F$14:$W14)   <- as written in E34  fmt #,##0.0
        values: E=4.96660254, F=4.819664099, G=4.733685686, H=4.669180765, I=4.592994907, J=4.496361961, K=4.401651906, L=4.304499201, M=4.195002957, N=4.081346968, O=3.97130557, P=3.860770768, Q=3.769286947, R=3.7, S=3.7, T=3.7, U=3.7, V=3.7, W=3.7
[35] C="Net WALYs lost because of grief" | X="Everyone dies eventually, and that will cause some (presumably lesser) amount of grief."
    E:W  =E33-E34   <- as written in E35  fmt 0.0
        values: E=6.13339746, F=9.980335901, G=10.06631431, H=10.13081924, I=6.507005093, J=5.863638039, K=5.218348094, L=4.575500799, M=3.944997043, N=3.318653032, O=2.68869443, P=2.059229232, Q=1.410713053, R=0.74, S=0, T=0, U=0, V=0, W=0
[37] A="Economic loss"
[39] B="Age bracket variables"
[40] C="Number of years in bracket"
    E:W  entered values: E=1, F=4, G=5, H=5, I=5, J=5, K=5, L=5, M=5, N=5, O=5, P=5, Q=5, R=5, S=5, T=5, U=5, V=5, W=5
[41] C="Cumulative years lived by middle of bracket"
    E  entered values: E=0.5
    F:W  =sum($E$40:E40)+0.5*F40   <- as written in F41
        values: F=3, G=7.5, H=12.5, I=17.5, J=22.5, K=27.5, L=32.5, M=37.5, N=42.5, O=47.5, P=52.5, Q=57.5, R=62.5, S=67.5, T=72.5, U=77.5, V=82.5, W=87.5
[43] B="Net contribution"
[44] C="Average household size" | X="This estimate comes from GiveDirectly. I assumed it's representative." | Y="https://docs.google.com/spreadsheets/d/1nvjE8ab50bNeCG7YuJ_OxX0PUReDarXfUjwu99o3pp0/edit#gid=472531943"
    E:W  entered values: E=4.7, F=4.7, G=4.7, H=4.7, I=4.7, J=4.7, K=4.7, L=4.7, M=4.7, N=4.7, O=4.7, P=4.7, Q=4.7, R=4.7, S=4.7, T=4.7, U=4.7, V=4.7, W=4.7  fmt 0.0
[45] C="Proportion of contribution of income to the household" | X="Guess. I expect contribution is highest between the ages of 20 and 49."
    E:W  entered values: E=0, F=0, G=0, H=0.1, I=0.32, J=0.45, K=0.45, L=0.45, M=0.45, N=0.45, O=0.45, P=0.41, Q=0.35, R=0.23, S=0.05, T=0.02, U=0, V=0, W=0  fmt 0%
[46] C="Proportion of consumption of household" | X="To simplify, I assume that each person in the household consumes the same amount."
    E:W  =1/E44   <- as written in E46  fmt 0.0%
        values: E=0.2127659574, F=0.2127659574, G=0.2127659574, H=0.2127659574, I=0.2127659574, J=0.2127659574, K=0.2127659574, L=0.2127659574, M=0.2127659574, N=0.2127659574, O=0.2127659574, P=0.2127659574, Q=0.2127659574, R=0.2127659574, S=0.2127659574, T=0.2127659574, U=0.2127659574, V=0.2127659574, W=0.2127659574
[47] C="How much do they raise consumption for others in the household each year?" | X="If we assume consumption=income for the household, how much does the existence of this person raise income/consumption for others in the household?"
    E:W  =(((1+E45))*(E44-1)/E44)-1   <- as written in E47  fmt 0%
        values: E=-0.2127659574, F=-0.2127659574, G=-0.2127659574, H=-0.1340425532, I=0.03914893617, J=0.1414893617, K=0.1414893617, L=0.1414893617, M=0.1414893617, N=0.1414893617, O=0.1414893617, P=0.11, Q=0.06276595745, R=-0.03170212766, S=-0.1734042553, T=-0.1970212766, U=-0.2127659574, V=-0.2127659574, W=-0.2127659574
[48] C="Net contribution to the household in terms of ln(consumption) across the age bracket" | X="Multiplying by number of years in age bracket"
    E:W  =E40*E47   <- as written in E48  fmt #,##0.00
        values: E=-0.2127659574, F=-0.8510638298, G=-1.063829787, H=-0.670212766, I=0.1957446809, J=0.7074468085, K=0.7074468085, L=0.7074468085, M=0.7074468085, N=0.7074468085, O=0.7074468085, P=0.55, Q=0.3138297872, R=-0.1585106383, S=-0.8670212766, T=-0.985106383, U=-1.063829787, V=-1.063829787, W=-1.063829787
[49] C="Future net contribution to household in terms of ln(consumption)" | X="How much will this person contribute to household consumption in the future if they survive?"
    E:V  =SUMPRODUCT(F$13:$W13,F$48:$W48)/E13   <- as written in E49  fmt 0.0
        values: E=0.5507923557, F=1.410086563, G=2.486063938, H=3.172207396, I=3.014043828, J=2.357100865, K=1.693224884, L=1.022510678, M=0.3442546018, N=-0.3509842087, O=-1.073408912, P=-1.684295339, Q=-2.114924974, R=-2.174893301, S=-1.659415534, T=-1.11435205, U=-0.5700469925, V=0
    W  entered values: W=0  fmt 0.0
[51] B="Summary"
[52] C="Total loss in units of ln(consumption)" | X="Converting to individual from household"
    E:V  =E49*(E44-1)   <- as written in E52  fmt #,##0.0
        values: E=2.037931716, F=5.217320282, G=9.198436569, H=11.73716737, I=11.15196216, J=8.721273199, K=6.264932073, L=3.783289507, M=1.273742027, N=-1.298641572, O=-3.971612974, P=-6.231892754, Q=-7.825222403, R=-8.047105213, S=-6.139837476, T=-4.123102587, U=-2.109173872, V=0
    W  entered values: W=0  fmt #,##0.0
[53] C="Value of units of ln(consumption) relative to a WALY" [note]
    D  =D3/ln(2)   <- as written in D53  fmt 0.00
        values: D=0.7213475204
[54] C="WALYs lost because of lost future income contributions to others"
    E:V  =E52*$D$53   <- as written in E54  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=1.47005699, F=3.763501049, G=6.635269411, H=8.466576576, I=8.044440254, J=6.291068797, K=4.519193216, L=2.729066505, M=0.9188106527, N=-0.9367718781, O=-2.864913171, P=-4.495360386, Q=-5.644704777, R=-5.804759392, S=-4.428956539, T=-2.974189827, U=-1.521447343, V=0
    W  =W52/$D$53   <- as written in W54  (pattern 2 of 2 in this row)  fmt 0.0
        values: W=0
[56] A="Total WALYs lost"
[58]
    C,E:W  =C24   <- as written in C58
        values: C=WALYs lost because of direct badness of …, E=13.335824, F=40.91331, G=55.37428275, H=57.5485015, I=55.90178, J=51.40177, K=47.05898, L=42.75257, M=38.48807, N=34.363695, O=30.33313, P=26.31985, Q=22.430225, R=18.574575, S=14.961385, T=11.686725, U=8.82986, V=6.467195, W=4.65148
    D  EMPTY (no value, no formula)
[59] C="Net WALYs lost because of grief"
    E:W  =E35   <- as written in E59  fmt 0.0
        values: E=6.13339746, F=9.980335901, G=10.06631431, H=10.13081924, I=6.507005093, J=5.863638039, K=5.218348094, L=4.575500799, M=3.944997043, N=3.318653032, O=2.68869443, P=2.059229232, Q=1.410713053, R=0.74, S=0, T=0, U=0, V=0, W=0
[60]
    C,E:W  =C54   <- as written in C60
        values: C=WALYs lost because of lost future income…, E=1.47005699, F=3.763501049, G=6.635269411, H=8.466576576, I=8.044440254, J=6.291068797, K=4.519193216, L=2.729066505, M=0.9188106527, N=-0.9367718781, O=-2.864913171, P=-4.495360386, Q=-5.644704777, R=-5.804759392, S=-4.428956539, T=-2.974189827, U=-1.521447343, V=0, W=0
    D  EMPTY (no value, no formula)
[61] C="Total WALYS lost"
    E:W  =sum(E58:E60)   <- as written in E61  fmt 0.0
        values: E=20.93927845, F=54.65714695, G=72.07586648, H=76.14589731, I=70.45322535, J=63.55647684, K=56.79652131, L=50.0571373, M=43.3518777, N=36.74557615, O=30.15691126, P=23.88371885, Q=18.19623328, R=13.50981561, S=10.53242846, T=8.712535173, U=7.308412657, V=6.467195, W=4.65148
[63] A="Age of death"
[64] C="Global number of deaths from malaria" | X="We use estimates from IHME" | Z="None planned" | AA="We assume the age distribution of malaria deaths is the same across countries"
    E  =sum('GBD_Age of death'!G3:G5)   <- as written in E64  (pattern 1 of 5 in this row)  fmt #,##0
        values: E=182605.95
    F:U  =sumifs('GBD_Age of death'!$G$3:$G$25,'GBD_Age of death'!$C$3:$C$25,F$1)   <- as written in F64  (pattern 2 of 5 in this row)  fmt #,##0
        values: F=334291.4, G=44179.5, H=22721.3, I=11530.86, J=12127.19, K=9257.846, L=8940.143, M=9969.17, N=9156.486, O=8199.826, P=8561.925, Q=8989.405, R=12001.5, S=10963.24, T=9755.818, U=7764.908
    V  ='GBD_Age of death'!G22   <- as written in V64  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=4310.779
    W  =sum('GBD_Age of death'!G23:G25)   <- as written in W64  (pattern 4 of 5 in this row)  fmt #,##0
        values: W=4224.2977
    Y  ='GBD_Age of death'!B1   <- as written in Y64  (pattern 5 of 5 in this row)
        values: Y=IHME, October 2018
[65] C="Proportion of deaths in this age bracket"
    E:W  =E64/sum($E$64:$W$64)   <- as written in E65  fmt 0.0%
        values: E=0.2537774418, F=0.4645829794, G=0.06139865919, H=0.03157702905, I=0.01602506464, J=0.01685381694, K=0.01286613319, L=0.01242460402, M=0.01385469893, N=0.01272526768, O=0.01139574513, P=0.01189897385, Q=0.0124930661, R=0.0166791387, S=0.01523621219, T=0.01355819202, U=0.01079131588, V=0.005990924539, W=0.005870736762
[67] C="Proportion of under 5 deaths"
    E:F  =E65/sum($E$65:$F$65)   <- as written in E67  fmt 0%
        values: E=0.3532731402, F=0.6467268598
[68] C="Proportion of over 5 deaths"
    G:W  =G65/sum($G$65:$W$65)   <- as written in G68  fmt 0%
        values: G=0.2180043709, H=0.1121185779, I=0.05689919261, J=0.05984179147, K=0.04568297271, L=0.04411526274, M=0.0491930111, N=0.04518281035, O=0.04046215798, P=0.04224894064, Q=0.04435834678, R=0.05922157238, S=0.05409826365, T=0.04814022262, U=0.03831604892, V=0.02127160026, W=0.02084485706
[70] A="Output"
[71] E="Value assigned to averting the death of an individual under 5 — AMF" | F="Value assigned to averting the death of an individual 5 or older" | G="Value assigned to doubling consumption for one year"
[73] C="WALYs lost because of direct badness of death"
    E  =SUMPRODUCT($E$67:$F$67,E58:F58)   <- as written in E73  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=31.17092492
    F  =SUMPRODUCT($G$68:$W$68,G58:W58)   <- as written in F73  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=38.64181107
[74] C="WALYs lost because of grief"
    E  =SUMPRODUCT($E$67:$F$67,E59:F59)   <- as written in E74  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=8.621315878
    F  =SUMPRODUCT($G$68:$W$68,G59:W59)   <- as written in F74  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=5.137930427
[75] C="WALYs lost because of lost future income contributions to others"
    E  =SUMPRODUCT($E$67:$F$67,E60:F60)   <- as written in E75  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=2.953288864
    F  =SUMPRODUCT($G$68:$W$68,G60:W60)   <- as written in F75  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=2.21861158
[76] C="WALYs"
    E  =SUMPRODUCT($E$67:$F$67,E61:F61)   <- as written in E76  (pattern 1 of 3 in this row)  fmt 0.0
        values: E=42.74552966
    F  =SUMPRODUCT($G$68:$W$68,G61:W61)   <- as written in F76  (pattern 2 of 3 in this row)  fmt 0.0
        values: F=45.99835308
    G  =D8   <- as written in G76  (pattern 3 of 3 in this row)  fmt 0.00
        values: G=0.575
[77]
    E:F  =E76/$G$76   <- as written in E77
        values: E=74.34005159, F=79.99713579
```
