# Pregnancies averted studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Studies" | B="Estimate of unintended pregnancies averted per year of modern contraception" | C="Weight" | D="Notes"
[2] A="Matlab program evaluation (Bangladesh)" | D="Refer to cells below"
    B  =B20   <- as written in B2  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.5926423201
    C  =B24   <- as written in C2  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.4125767891
[3] A="Glennerster et al. (2023) experiment (Burkina Faso)" | D="Refer to cells below"
    B  =D20   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.449671394
    C  =D24   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.2454079053
[4] A="Karra et al. (2022) experiment (Malawi)" | D="Refer to cells below"
    B  =F20   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.3101694915
    C  =F24   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.05833171396
[5] A="Kosgei et al. (2011) retrospective cohort study (Kenya)" | D="Refer to cells below"
    B  =H20   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=-0.08888888889
    C  =H24   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.2425380785
[6] A="Ashraf et al. (2014) experiment (Zambia)" | D="Refer to cells below"
    B  =J20   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=-0.5724887358
    C  =J24   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.04114551306
[7] A="Weighted average (unadjusted)" | D="Weighted average of studies"
    B  =AVERAGE.WEIGHTED(B2:B6,C2:C6)   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  fmt #,##0.00
        values: B=0.3278418154
[8] A="Adjustment for internal validity of studies" | D="Matlab Bangladesh experiment internal validity concerns: Karra et al., 2022 summarize concerns around bundling of maternal and child health services as well as nonrandom selection of treated areas: "However, findings from the Matlab program have been extensively debated, with critics noting that the bundling of FP with other MCH services makes it difficult to disentangle the independent impacts of…"
    B  =-10%   <- as written in B8  fmt 0%
        values: B=-0.1
[9] A="Adjustment for external validity of studies" | D="Matlab EV concerns: The Matlab experiment was conducted in Bangladesh in 1977 when fertility rates were ~50% higher than the rates in low-income countries today. While some of this difference is driven by higher modern contraception usage, it is likely that even non-users have lower fertility rates and unintended pregnancy rates in low-income countries today than in Bangladesh in 1977 due to other…"
    B  entered values: B=-0.1  fmt 0%
[10] A="Weighted average (adjusted)"
    B  =B7*(1+B8)*(1+B9)   <- as written in B10  fmt 0.00
        values: B=0.2655518705
[12] B="Matlab Bangladesh experiment" | C="Matlab notes" | D="Glennerster et al. 2023 Burkina Faso experiment" | E="Glennerster notes" | F="Karra et al., 2022" | G="Karra notes" | H="Kosgei et al. (2011)" | I="Kosgei notes" | J="Ashraf et al. (2014)" | K="Ashraf notes"
[13] A="Intervention details" | C=""The Maternal and Child Health and Family Planning (MCH-FP) program, launched in 1977, provided married women in designated “treatment” villages with home delivery of contraceptive supplies, follow-up services, and general advice (Phillips et al. 1982). Additional maternal and child health services were added over time (Phillips et al. 1988, Fauveau 1994; Muhuri, 1995). Women in neighboring “compa…" | E="Glennerster et al. (2023) evaluated a family-planning radio campaign in Burkina Faso that ran from 2016-2018. The campaign involved broadcasting family planning messages 10 times per day using 90-second spots and three one-hour interactive phone-in programs per week. Outcome measurements covered 252 villages and ~3400 women." | G="Pg. 2 of Karra et al. (2022): "A woman who was randomly assigned to the intervention arm was presented with the following services: 1. An FP information package and up to six private counseling visits at or near her home with FP counselors, who were trained by the Ministry of Health’s Reproductive Health Directorate; 2. A free transportation (taxi) service to a designated high-quality FP clinic wi…" | I="Pg. 3 of Kosgei et al. (2011): "Integration of FP services into HIV care pilot study started in October 1, 2007, in the AMPATH center clinical team I. Teams II and III continue to offer original care model type of care described above. In the integrated model, nurses experienced in offering FP services were relocated to team I HIV clinic. The Reproductive Health room is integrated into the patient…" | K="Pg. 5: "On that occasion, all couples in which the wife was assigned to the treatment group received a voucher that could be redeemed for free and immediate access to a menu of modern contraceptives through an appointment with a dedicated family planning nurse at Chipata clinic. This voucher guaranteed a maximum wait time of one hour and access to two methods - injectable contraceptives and contra…"
[14] A="Effect on modern contraception (percentage points)" | C="Based on Figure 4.3 in Cleland et al, 1994." | E="Table 3 of Glennerster et al, 2023 [Currently using modern contraception / Comparing campaign and noncampaign areas / All women / Treat. Coef.]" | G="Table 2 of Karra et al., 2022" | I="Table 3 of Kosgei et al. (2011)" | K="Table 2 of Ashraf et al. (2014)"
    B  =0.28   <- as written in B14
        values: B=0.28
    D,F,H,J  entered values: D=0.059, F=0.059, H=0.135, J=0.035
[15] A="Effect on births/pregnancies" | C="Table 4 of Joshi and Shultz (2012) pg. 1 . We take the average effect on fertility of women aged 16 to 26 at onset of the program, aged 35-45 at the time of data collection" | E="Table 7 of Glennerster et al, 2023 The effect on the annual birth rate is not significant at the 5% level which lessens our confidence in this estimate. On the other hand, there is a statistically significant effect among the women in the top 25% of predicted effects on contraception, which raises our confidence that there is a “real” effect on fertility that is driven by modern contraceptive usag…" | G="Table S3 of Karra et al., 2022" | I="Effect on pregnancies in Table 3 of Kosgei et al. (2011)" | K="Effect on unwanted births in Table 2 of Ashraf et al. (2014)"
    B  =AVERAGE(-1.15,-1.057)   <- as written in B15  (pattern 1 of 4 in this row)  fmt 0.0
        values: B=-1.1035
    D  entered values: D=-0.013
    F  =-0.0366   <- as written in F15  (pattern 2 of 4 in this row)
        values: F=-0.0366
    H  =1.2/100   <- as written in H15  (pattern 3 of 4 in this row)
        values: H=0.012
    J  =0.009   <- as written in J15  (pattern 4 of 4 in this row)
        values: J=0.009
[16] A="Duration of effects (years)" | C="Joshi and Shultz (2012) pg. 1" | E="Table 7 of Glennerster et al, 2023 Figure above is from women giving birth in the last year." | G="pg. 3 of Karra et al., 2022 "focus on three primary outcomes of the study: contraceptive use, method mix, and short pregnancy intervals (becoming pregnant again within 24 mo of the index birth) at the second-year follow-up."" | I="Table 2 of Kosgei et al. (2011)" | K="Looking at 9-13 months after the intervention.Table 2 of Ashraf et al. (2014) average time of 11 months"
    B  =1996-1977   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0
        values: B=19
    D  entered values: D=1  fmt 0
    F,H  entered values: F=2, H=1
    J  =11/12   <- as written in J16  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: J=0.9166666667
[17] A="Unintended live births averted per year of modern contraceptives use (unadjusted)" | C="Calculation" | E="Calculation" | G="NA because effect is reported as pregnancies" | I="NA because effect is reported as pregnancies" | K="Calculation"
    B,D,J  =(-B15)/(B14*B16)   <- as written in B17  fmt 0.00
        values: B=0.207424812, D=0.2203389831, J=-0.2805194805
    F,H  EMPTY (no value, no formula)
[18] A="Percent of unintended pregnancies that result in live births" | C="A Guttmacher Institute report shows that abortion rates as a percent of unintended pregnancies were much lower in Bangladesh in the 90-94 (29%) vs. 2015-19 (59%). Based on this trend, we assume that ~15% of unintended pregnancies result in abortions in the Matlab study (1977-1996), 15% in miscarriages, and thus, 70% in live births." | E="Refer to "Model" sheet. Without a better method of estimating the percent of unintended pregnancies that result in live births for this sample, we rely on the estimate that we calculate from other studies." | G="NA because focused on pregnancies" | I="NA because effect is reported as pregnancies" | K="Refer to "Model" sheet. Without a better method of estimating the percent of unintended pregnancies that result in live births for this sample, we rely on the estimate that we calculate from other studies."
    B  =1-15%-15%   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.7
    D  =Model!B8   <- as written in D18  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.49
    J  =Model!B8   <- as written in J18  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.49
    F,H  EMPTY (no value, no formula)
[19] A="Percent of unintended births offset by later births" | C="Many of the mistimed births may have ended up occuring in the duration of the experiment (so would show up in lifetime fertility). Based Sedgh et al. (2016) Table 4, we estimate that 50% of unitended births were mistimed in south-central asia as of 2012. We do not have any information from this region from nearer to the time of the experiment so we use this estimate as our best guess." | E="Not applicable because focused on births in the last year (Table 7 of Glennerster et al, 2023)." | G="NA because focused on short-term effects" | I="NA because focused on short-term effects" | K="NA because focusing on short-run births."
    B  =50%   <- as written in B19  fmt 0%
        values: B=0.5
[20] A="Unintended pregnancies averted per year of modern contraception (unadjusted)" | C="Calculation" | E="Calculation" | G="Calculation" | I="Calculation" | K="Calculation"
    B,D,J  =B17/(B18*(1-B19))   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.5926423201, D=0.449671394, J=-0.5724887358
    F,H  =(-F15)/(F14*F16)   <- as written in F20  (pattern 2 of 2 in this row)  fmt 0.00
        values: F=0.3101694915, H=-0.08888888889
[21] A="Observations (number of women in experiment)" | C="Table 4 of Joshi and Shultz (2012). Assuming that women aged aged 16 to 26 at onset of the program make up 40% of all women included in regressions." | E="Table 3 of Glennerster et al, 2023 [N total / All women]" | G="Table 2 of Karra et al., 2022. We include only women for whom endline data is available." | I="Table 1 of Kosgei et al. (2011)" | K="Table 2 of Ashraf et al. (2014)"
    B  =5273*(2/5)   <- as written in B21  (pattern 1 of 2 in this row)
        values: B=2109.2
    D,F,J  entered values: D=6728, F=1667, J=1659
    H  =1453+2578   <- as written in H21  (pattern 2 of 2 in this row)
        values: H=4031
[22] A="Treatment percentage" | C="Table 3 of Joshi and Shultz (2012)" | E="GiveWell guesstimate. We could not find exact number but assume this is close to correct" | G="Table 1 of Karra et al., 2022" | I="Table 1 of Kosgei et al. (2011)" | K="pg.7 of Ashraf et al. (2014)" | L="Total: women who took up due to experiment" | M="Average: women who took up due to experiment"
    B  entered values: B=0.565  fmt 0.00
    D  entered values: D=0.5
    F  =1026/2139   <- as written in F22  (pattern 1 of 3 in this row)  fmt 0.00
        values: F=0.4796633941
    H  =1453/H21   <- as written in H22  (pattern 2 of 3 in this row)  fmt 0.00
        values: H=0.3604564624
    J  =(503+528)/(503+528+768)   <- as written in J22  (pattern 3 of 3 in this row)  fmt 0.00
        values: J=0.5730961645
[23] A="Observations who took up due to experiment" | C="Calculation" | E="Calculation" | G="Calculation" | I="Calculation" | K="Calculation"
    B,D,F,H,J  =B21*B22*B14   <- as written in B23  (pattern 1 of 3 in this row)  fmt 0
        values: B=333.67544, D=198.476, F=47.1763338, H=196.155, J=33.27682879
    L  =sum(B23,D23,F23,H23,J23)   <- as written in L23  (pattern 2 of 3 in this row)  fmt 0
        values: L=808.7596026
    M  =AVERAGE(B23,D23,F23,H23,J23)   <- as written in M23  (pattern 3 of 3 in this row)  fmt 0
        values: M=161.7519205
[24] A="Weight (unadjusted)" | C="Calculation" | E="Calculation" | G="Calculation" | I="Calculation" | K="Calculation"
    B  =(B23/sum($B$23,$D$23,$F$23,$H$23,$J$23))   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.4125767891
    D,F,H,J  =D23/sum($B$23,$D$23,$F$23,$H$23,$J$23)   <- as written in D24  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.2454079053, F=0.05833171396, H=0.2425380785, J=0.04114551306
```
