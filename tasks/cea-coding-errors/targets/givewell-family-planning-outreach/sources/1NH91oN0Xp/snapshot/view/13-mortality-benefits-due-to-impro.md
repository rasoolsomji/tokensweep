# Mortality benefits due to impro

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Mortality benefits from safer births"
[3] A="Child mortality benefits from safer births" | B="Value" | C="Notes"
[4] A="Percentage reduction in infant mortality rate due to modern contraception (Shukla et al., 2020)" | C="Shukla et al. (2020) Table 2. See reported IMR. pg. 1: "IMR is 35 per 1000 live births among births with preceding use of modern reversible contraceptives as compared to 44 per 1000 live births among births with no use". From an analysis of the National Family Health Survey in India. We did not review this estimate in-depth."
    B  =(44.3-34.9)/44.3   <- as written in B4  fmt 0.0%
        values: B=0.2121896163
[5] A="Percentage reduction in infant mortality rate due to modern contraception (Tsui et al., 2009)" | C="Calculation. Based on Tsui et al. (2009) Table 6 and Table 4. Weighted average capturing that some of infant mortality benefits come from women going from breastfeeding to contraceptive use and breastfeeding and some comes from women going from neither to contraceptive use only. Tsui et al. "conduct a multi-country empirical analysis of data from the reproductive and contraceptive calendars collec…"
    B  =(B6*(1-B8)+B7*B8)   <- as written in B5  fmt 0.0%
        values: B=0.07966789438
[6] A="Infant mortality rate for contraceptive use only vs. no contraceptive use or breastfeeding" | C="Tsui et al. (2009) Table 6. We are focusing on the incidence rate ratio because we are only counting the infant mortality benefits among women who had a child. We multiply by 12 since Tsui et al. estimate per month effects."
    B  =(1-1/0.996)*12*-1   <- as written in B6  fmt 0.0%
        values: B=0.04819277108
[7] A="Infant mortality rate for breastfeeding and contraceptive use vs. breastfeeding only" | C="Tsui et al. (2009) Table 6. Refer to cell above for further details."
    B  =(1-0.979/0.965)*12*-1   <- as written in B7  fmt 0.0%
        values: B=0.1740932642
[8] A="% of mistimed births averted from women only breastfeeding (as opposed to no contraceptive use or breastfeeding)" | C="GiveWell guesstimate. Tsui et al. (2009) Table 4 suggests that about half of the sample in a given month is breastfeeding. Since women who are breastfeeding are less likely to get pregnant, we think that they are likely to contribute less to the number of mistimed pregnancies. This is partially based on a quote in Sarah Eustis-Guthrie's interview with 80,000 hours: "found a bunch of studies that w…"
    B  =0.25   <- as written in B8  fmt 0%
        values: B=0.25
[9] A="Percentage reduction in infant mortality rate due to modern contraception (Finlay, 2013)" | C="Finlay (2013) Table 6. Comparison between infant mortality for women who had no failure and used a modern method (i.e. had well-timed pregnancies) and women who did not use contraception (the group who we think make up the vast majority of mistimed pregnancies). Finlay conducts a "cross-sectional analysis of nationally representative household samples" in LMICs (pg. 113). In Table 6, "demographic …"
    B  =1-1/1.244   <- as written in B9  fmt 0%
        values: B=0.1961414791
[10] A="Percentage reduction in infant mortality rate due to modern contraception (unadjusted)" | C="Calculation. We average together results from Shukla et al. (2020), Tsui et al. (2009), and Finlay (2013)."
    B  =average(B9,B5,B4)   <- as written in B10  fmt 0%
        values: B=0.1626663299
[11] A="Percentage reduction in under-5 mortality rate due to modern contraception (Shukla et al., 2020)" | C="Shukla et al. (2020) Table 2. See reported U5MR. pg. 1: "U5MR is 41 per 1000 live births as compared to 61 per 1000 live births among births with preceding use of contraceptive and no use respectively." From an analysis of the National Family Health Survey in India. We did not review this estimate in-depth."
    B  =(60.5-41)/60.5   <- as written in B11  fmt 0%
        values: B=0.3223140496
[12] A="Adjustment for confounding factors in infant mortality" | C="GiveWell guesstimate. We are relying on three observational data estimates of the relationship between contraceptive use and infant mortality. This relationship is likely confounded because of correlations between contraceptive use and e.g. other healthcare behaviors such as sanitation practices, adoption of preventive health technologies, and investment in child's health. We are also equating the…"
    B  entered values: B=0.7  fmt #,##0.0
[13] A="Adjustment for confounding factors in under-5 mortality" | C="GiveWell guesstimate. Based on the same considerations as above, but we expect more confounding for under-5 mortality since the outcome is less proximate to birth spacing, so there is more scope for unobservables (e.g. parental attention) to influence the outcome. In addition, we are relying on only one observational study from India for this estimate. Also, adjusting downward based on comparison …"
    B  entered values: B=0.35  fmt #,##0.00
[14] A="Percentage reduction in infant mortality rate among women taking up contraception" | C="Calculation"
    B  =B10*B12   <- as written in B14  fmt 0.0%
        values: B=0.1138664309
[15] A="Percentage reduction in under-5 mortality rate among women taking up contraception" | C="Calculation"
    B  =B11*B13   <- as written in B15  fmt 0.0%
        values: B=0.1128099174
[17] A="Alternative method: Child mortality reduction from safer births" | B="Value" | C="Notes"
[18] A="Percentage reduction in neonatal mortality rate due to increased birth spacing (Bauserman et al. 2020)" | C="Source: Bauserman et al. 2020 (Table 5) compares under 18 months spacing to 18-36 months spacing in 6 LMICs using medical records."
    B  entered values: B=1.89
[19] A="Percentage reduction in neonatal mortality rate due to increased birth spacing (Perin and Walker, 2015) <18 months vs. 24-35 months" | C="Source: Perin and Walker, 2015 (Table 4) compares <18 months and 18-23 months to 24-35 months using 145 DHS surveys controlling for observable characteristics. For our analysis, we use the Cox regression stratified by mother model"
    B  entered values: B=1.57
[20] A="Percentage reduction in neonatal mortality rate due to increased birth spacing (Perin and Walker, 2015) 18-23 months vs. 24-35 months" | C="Source: Perin and Walker, 2015 (Table 4) compares <18 months and 18-23 months to 24-35 months using 145 DHS surveys controlling for observable characteristics. For our analysis, we use the Cox regression stratified by mother model"
    B  entered values: B=1.24
[21] A="Percentage reduction in neonatal mortality rate due to increased birth spacing (Kozuki and Walker, 2013) <18 months vs. 24-60 months" | C="Source: Kozuki and Walker, 2013 (Table 1) compares <18 months and <24 months to 24-60 months using DHS surveys from Africa comparing within-mothers."
    B  entered values: B=1.79
[22] A="Percentage reduction in neonatal mortality rate due to increased birth spacing (Kozuki and Walker, 2013) <24 months vs. 24-60 months" | C="Source: Kozuki and Walker, 2013 (Table 1) compares <18 months and <24 months to 24-60 months using DHS surveys from Africa comparing within-mothers."
    B  entered values: B=1.66
[23] A="Percentage reduction in neonatal mortality rate due to increased birth spacing" | C="Calculation. We average together results from Bauserman et al. 2020, Perin and Walker 2015, and Kozuki and Walker, 2013. We do not include Yaya et al. 2019 because they estimate an effect on infant mortality but not on neonatal morality."
    B  =1-1/AVERAGE(B18:B22)   <- as written in B23  fmt 0%
        values: B=0.3865030675
[25] A="Percentage reduction in under-5 mortality rate due to increased birth spacing (Perin and Walker, 2015) <18 months vs. 24-35 months" | C="Source: Perin and Walker, 2015 (Table 4) compares <18 months and 18-23 months to 24-35 months using 145 DHS surveys controlling for observable characteristics. For our analysis, we use the Cox regression stratified by mother model"
    B  entered values: B=1.41
[26] A="Percentage reduction in under-5 mortality rate due to increased birth spacing (Perin and Walker, 2015) 18-23 months vs. 24-35 months" | C="Source: Perin and Walker, 2015 (Table 4) compares <18 months and 18-23 months to 24-35 months using 145 DHS surveys controlling for observable characteristics. For our analysis, we use the Cox regression stratified by mother model"
    B  entered values: B=1.17
[27] A="Percentage reduction in under-5 mortality rate due to increased birth spacing (Kozuki and Walker, 2013) <18 months vs. 24-60 months" | C="Source: Kozuki and Walker, 2013 (Table 1) compares <18 months and <24 months to 24-60 months using DHS surveys from Africa comparing within-mothers."
    B  entered values: B=1.55
[28] A="Percentage reduction in under-5 mortality rate due to increased birth spacing (Kozuki and Walker, 2013) <24 months vs. 24-60 months" | C="Source: Kozuki and Walker, 2013 (Table 1) compares <18 months and <24 months to 24-60 months using DHS surveys from Africa comparing within-mothers."
    B  entered values: B=1.4
[29] A="Percentage reduction in under-5 mortality rate due to increased birth spacing" | C="We average together results from Perin and Walker 2015, and Kozuki and Walker, 2013. Perin and Walker, 2015 (Table 4) compares <18 months and 18-23 months to 24-35 months using 145 DHS surveys controlling for observable characteristics. Kozuki and Walker, 2013 (Table 1) compares <18 months and <24 months to 24-60 months using DHS surveys from Africa comparing within-mothers."
    B  =1-1/AVERAGE(B25:B28)   <- as written in B29  fmt 0%
        values: B=0.2766726944
[30] A="Adjustment for confounding factors in neonatal mortality" | C="GiveWell guesstimate. Perin and Walker 2015 show that estimates change substantially when adding controls. This suggests that there is omitted variable bias due to unobservable variables (Oster, 2018)"
    B  entered values: B=0.6  fmt #,##0.0
[31] A="Adjustment for confounding factors in under-5 mortality" | C="GiveWell guesstimate. Based on the same considerations as above, but we expect more confounding for under-5 mortality since the outcome is less proximate to birth spacing, so there is more scope for unobservables (e.g. parental attention) to influence the outcome. Also, adjusting downward based on comparison with effects of under-5 mortality of programs like mass distribution of azithromycin and w…"
    B  =0.4   <- as written in B31  fmt #,##0.0
        values: B=0.4
[32] A="Percentage reduction in neonatal mortality rate among women taking up contraception" | C="Calculation"
    B  =B23*B30   <- as written in B32  fmt 0%
        values: B=0.2319018405
[33] A="Percentage reduction in under-5 mortality rate among women taking up contraception" | C="Calculation"
    B  =B29*B31   <- as written in B33  fmt 0%
        values: B=0.1106690778
[35] A="Maternal mortality rate reduction from safer births"
[36] B="Value" | C="Notes"
[37] A="Maternal mortality reduction associated with modern contraception (cross-country regression)" | C="Pg. 5 of appendix of Cleland et al. (2012): "We conducted a panel regression analysis of change in the MMRatio as a function of change in the contraceptive prevalence rate (CPR) and baseline MMRatio and CPR in these 40 countries...Thus for each percentage point gain in the CPR, the MMRatio declines by 4.3 deaths per 100,000 births.""
    B  =(4.3*100)/100000   <- as written in B37  fmt #,##0.0000
        values: B=0.0043
[38] A="Baseline maternal mortality rate in the regression sample" | C="Pg. 5 of appendix of Cleland et al. (2012): "the average MMRatio (time-1) is 506.9""
    B  =506.9/100000   <- as written in B38  fmt #,##0.0000
        values: B=0.005069
[39] A="Baseline contraceptive rate in the regression sample" | C="Pg. 5 of appendix of Cleland et al. (2012): "the average CPR(time-1) is 30.3 percent""
    B  =0.303   <- as written in B39  fmt 0%
        values: B=0.303
[40] A="Maternal mortality rate if no contraceptive usage" | C="Calculation."
    B  =B37*B39+B38   <- as written in B40  fmt #,##0.0000
        values: B=0.0063719
[41] A="Percentage reduction in maternal mortality rate associated with contraceptive use" | C="Calculation."
    B  =B37/B40   <- as written in B41  fmt 0%
        values: B=0.6748379604
[42] A="Adjustment for confounding factors" | C="GiveWell guesstimate. Over this time period, countries with increasing contraceptive prevalence were likely to have other changes beneficial to maternal health (e.g. women's economic empowerment or health systems strengthening) that could explain this association."
    B  entered values: B=0.4
[43] A="% reduction in maternal mortality due to increased spacing" | C="Calculation"
    B  =B41*B42   <- as written in B43  fmt 0%
        values: B=0.2699351842
```
