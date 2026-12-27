# Effect sizes

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study" | B="Age of participants" | C="SD test score gains" | D="Years of fadeout" | E="% Income Increase" | F="% Income Increase per SD test score gain" | G="Weight for line of evidence" | H="Study Type" | I="Source" | J="Notes"
[3] A="Improving classrooms in the US"
[4] A="Grades 4-8 VAT" | H="Natural experiment of entry of new teachers into a school." | I="https://www.nber.org/system/files/working_papers/w17699/w17699.pdf" | J="Looks at value added of a classroom based on the outcomes of classmates. Effects fadeout to 1/3 after 3 years then persist."
    B:E  entered values: B=12, C=0.1, D=0, E=1.16
    F  =E4/(C4/(1-0.25*D4))   <- as written in F4  fmt 0.0
        values: F=11.6
[5] A="Kindergarten Star" | H="Random assignment of teachers and students." | I="http://www.equality-of-opportunity.org/assets/documents/star_paper.pdf" | J="Public schools in Tennessee."
    B:E  entered values: B=5, C=0.32, D=0, E=3
    F  =E5/(C5/(1-0.25*D5))   <- as written in F5  fmt 0.0
        values: F=9.375
[6] A="School Spending IV" | H="IV" | I="Jackson et al 2015" | J="Separate studies looking at scores and incomes"
    B  entered values: B=44730  fmt m-d
    C  ='School Spending effect size est'!D6   <- as written in C6  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.4872
    D:E  entered values: D=0, E=7
    F  =E6/(C6/(1-0.25*D6))   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=14.36781609
[8] A="Scholarships and Vouchers in LMICs"
[9] A="Colombia" | H="RDD" | I="Bettinger et al." | J="A separate paper administered tests 3 years after application. Therefore the education received was subject to on average 1 years of fadeout (with the most recent year having 0 fadeout, the previous 1 year, and the one before that 2 years). "The results from this survey show no significant enrollment differences between lottery losers and winners three years after application... We therefore admin…"
    B:C,E  entered values: B=15, C=0.2, E=8
    D  =(0+1+2)/3   <- as written in D9  (pattern 1 of 2 in this row)
        values: D=1
    F  =E9/(C9/(1-0.25*D9))   <- as written in F9  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=30
[10] A="Chile" | H="IV" | I="Patrinos et al" | J="The education received was subject to on average 1 years of fadeout (with the most recent year having 0 fadeout, the previous year having 1 year of adeout, and the one before that having 2 years)"
    B  entered values: B=44725  fmt m-d
    C,E  entered values: C=0.2, E=10
    D  =(0+1+2)/3   <- as written in D10  (pattern 1 of 2 in this row)  fmt 0
        values: D=1
    F  =average(E10,E11)/(C10/(1-0.25*D10))   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=18.75
[11] B="14-18"
    C,E  entered values: C=0.2, E=0
    D  =(0+1+2)/3   <- as written in D11
        values: D=1
[12] A="Ghana" | H="RCT" | I="Duflo et al." | J="If the intervention had only effected the last year of high school, and the test was administered right after we would not need to account for fadeout. However, since the median year of high school was 1.5 years earlier than than the senior year, and the test was administered another year later, we assume that the effect faded out by 25%*2.5=62.5%" These results are based on oral tests administere…"
    B:C,E  entered values: B=15, C=0.157, E=2.5
    D  =min(2,(1+2+3+4)/4)   <- as written in D12  (pattern 1 of 2 in this row)
        values: D=2
    F  =E12/(C12/(1-0.25*D12))   <- as written in F12  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=7.961783439
[14] A="Preschool in the US"
[15] A="Perry" | H="RCT" | I="Heckman et al." | J="Effect size estimated in preschool tab. Fadeout based on a two year program, so a fadeout of 0 for the last year and 1 for the previous year, averaging 0.5 years."
    B:C,E  entered values: B=4, C=0.9, E=19
    D  =(0+1)/2   <- as written in D15  (pattern 1 of 2 in this row)
        values: D=0.5
    F  =E15/(C15/(1-0.25*D15))   <- as written in F15  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=18.47222222
[16] A="Abecedarian" | H="RCT" | I="Campbell et al." | J="Fadeout based on a five year program, so a fadeout of 0 for the last year and 1 for the previous year, and one more for each previous year."
    B:C,E  entered values: B=3, C=1.1, E=50
    D  =(0+1+2+3+4)/5   <- as written in D16  (pattern 1 of 2 in this row)
        values: D=2
    F  =E16/(C16/(1-0.25*D16))   <- as written in F16  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=22.72727273
[17] A="Headstart" | H="RCT for scores, matched cohort for income" | I="Thomson"
    B:E  entered values: B=4, C=0.3, D=0, E=5
    F  =E17/(C17/(1-0.25*D17))   <- as written in F17  fmt 0.0
        values: F=16.66666667
[18] A="CCPC" | H="matched cohort" | I="Reynolds et al." | J="Fadeout based on a two year program, so a fadeout of 0 for the last year and 1 for the previous year, averaging 0.5 years."
    B:C,E  entered values: B=4, C=1, E=7
    D  =(0+1)/2   <- as written in D18  (pattern 1 of 2 in this row)
        values: D=0.5
    F  =E18/(C18/(1-0.25*D18))   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=6.125
[20] A="Cross-sectional regressions of individual cognitive ability"
[21] A="Hanushek individual income versus PIAAC score by country" | H="OLS and IV" | I="Hanushek 2016" | J="GiveWell and OP chose to use the Indonesia coefficient from this study because it was the closest in income to contexts where TaRL operates"
    F  entered values: F=25  fmt 0.0
[22] A="Meta-analysis of correlation of cognitive ability to wages in LMICs" | H="OLS" | I="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8573607/" | J="Controls for years of schooling and sometimes industry. Many of our interventions will likely increase years of schooling as a result of boosting scores, therefore controlling for schooling makes this a very conservative estimate."
    F  entered values: F=4.5  fmt 0.0
[23] A="Income regressed against literacy scores" | H="OLS" | I="Evans 2017" | J="Another study cited by Givewell. Table 6 looks at regressions in Bolivia, Colombia, Ghana, Kenya, Vietnam"
    F  entered values: F=36.5  fmt 0.0
[25] A="Regressions of changes in GDP growth on changes in test scores" | C="GDP change per stdev scores"
[26] A="Hanushek et al. 2012" | H="OLS and IV" | I="Hanushek et al. 2012" | J="Multiplied by 25 because growth assumed to continue during 25 years of program phase in"
    C  entered values: C=2
    F  =25*C26   <- as written in F26  fmt 0.0
        values: F=50
[27] A="Goczek et al." | H="Panel Regression" | I="Goczek et al."
    C  entered values: C=0.8
    F  =25*C27   <- as written in F27  fmt 0.0
        values: F=20
[28] A="Komatsu and Rappleye" | H="Panel Regression" | I="Komatsu and Rappleye"
    C  entered values: C=0.5
    F  =25*C28   <- as written in F28  fmt 0.0
        values: F=12.5
[30] A="Averages for 5 lines of evidence"
[31] A="Improving Classrooms in the US" | H="RCT, IV"
    F  =average(F4:F6)   <- as written in F31  fmt 0.0
        values: F=11.7809387
    G  entered values: G=0.3
[32] A="Scholarships and vouchers in LMICs" | H="RCT, IV and RDD"
    F  =average(F9:F12)   <- as written in F32  fmt 0.0
        values: F=18.90392781
    G  entered values: G=0.35
[33] A="Pre School in the US" | H="RCT"
    F  =average(F15:F18)   <- as written in F33  fmt 0.0
        values: F=15.9977904
    G  entered values: G=0.1
[34] A="Cross-sectional regressions of individual cognitive ability" | H="OLS" | I="Cross Sectional Tab"
    F  =average(F21:F23)   <- as written in F34  fmt 0.0
        values: F=22
    G  entered values: G=0.05
[35] A="Regressions of changes in GDP growth on changes in test scores" | H="OLS and IV" | I="Country Level Tab"
    F  =average(F26:F28)   <- as written in F35  fmt 0.0
        values: F=27.5
    G  entered values: G=0.2
[37] A="Simple average across 5 lines of evidence"
    F  =average(F31:F35)   <- as written in F37  fmt 0.0
        values: F=19.23653138
[39] A="Weighted Average"
    F  =sumproduct(F31:F35,G31:G35)   <- as written in F39  fmt 0.0
        values: F=18.35043538
[40] A="Average excluding weakest studies and lines of evidence"
    F  =average(F5,average(F10:F12),average(F15:F16),average(F26:F28))   <- as written in F40  fmt 0.0
        values: F=17.7076598
```
