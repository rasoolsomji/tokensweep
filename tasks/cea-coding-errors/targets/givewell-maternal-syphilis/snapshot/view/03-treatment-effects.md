# Treatment effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Before internal and external validity adjustments"
[2] A="Rates of adverse outcomes due to syphilis"
[3] B="Likelihood of maternal syphilis case resulting in stillbirth or miscarriage" | D="Based on the most recent estimates presented in the meta-analysis conducted by Gomez et al. 2013. See Figure 3, Pg. 222."
    C  entered values: C=0.256  fmt #,##0.00
[4] B="Likelihood of maternal syphilis case resulting in neonatal death"
    C  entered values: C=0.123  fmt #,##0.00
[5] B="Likelihood of maternal syphilis case resulting in congenital syphilis"
    C  entered values: C=0.155  fmt #,##0.00
[6] B="Likelihood of maternal syphilis case resulting in low birth weight" [note]
    C  entered values: C=0.121  fmt #,##0.00
[8] A="Treatment effectiveness of BPG"
[9] B="Treatment effectiveness (in reducing stillbirth or miscarriage)" | D="Estimate is based on meta-analysis conducted by Blencowe et al. 2011 which looked at the effect of BPG if the mother was treated with at least one dose anytime within the first 32 weeks of pregnancy." [note]
    C  entered values: C=0.82
[10] B="Treatment effectiveness (in reducing neonatal death)"
    C  entered values: C=0.8
[11] B="Treatment effectiveness (in reducing congenital syphilis)"
    C  entered values: C=0.97
[12] B="Treatment effectiveness (in reducing low birth weight)"
    C  entered values: C=0.64
[14] A="Reinfection after birth"
[15] B="Rate of reinfection by partner after initial syphilis treatment before birth" | D="Efficacy studies already include the possibility of reinfection between treatment and delivery, so this estimate isn't used for the direct effect of treatment on the current pregnancy. However, this is used to extrapolate to the rate of reinfection between treatment and the next pregnancy." [note]
    C  =AVERAGE(0.4%,2.8%)   <- as written in C15  fmt 0.00%
        values: C=0.016
[16] B="Rate of reinfection of mom by partner before next birth" | D="Rough calculation extrapolating from the rate of reinfection between treatment and birth. Assuming 24 months between treatment and next birth after this one. This is used to estimate the benefit to subsequent pregnancies of treating the current pregnancy."
    C  =1-(1-C15)^24   <- as written in C16  fmt 0%
        values: C=0.3209803188
[18] A="Internal validity, external validity, and diagnostic performance adjustments" | D="See here for more detail on the reasoning for each of these adjustment factors."
[19] A="Adjustments to baseline rates of adverse outcomes due to syphilis in Gomez et al. 2013"
[20] B="Adjustment for performance of tests used in the studies" | D="Adverse pregnancy outcomes (APOs) are worse in pregnant women with active syphilis infections. We want the baseline rates of APOs for women with active infections, so we adjust the estimate of baseline APO rates upwards to account for the studies treating all women who came up positive on these tests rather than only the ones with active infections." [note]
    C  =1/76.1%   <- as written in C20  fmt #,##0.0
        values: C=1.314060447
[21] B="Internal validity adjustment to baseline adverse outcome rates due to syphilis" | D="Some studies included a large proportion of women with latent syphilis infections that's likely not entirely captured by our adjustment for diagnostic performance. For example, one study (Ingraham, 1940-49, see p. 220) exclusively studied women with infections that were asymptomatic, while another (Harmon, 1917, see p. 220) followed the pregnancies of women long after their diagnosis. There seems …"
    C  entered values: C=1.1
[22] B="Internal validity adjustment to baseline congenital syphilis rates" | D="Two of the five studies that reported congenital syphilis outcomes had no follow-up after delivery, which could lead those studies to underdiagnose cases. Those two studies indeed found drastically lower congenital syphilis rates than the other studies, so we adjust upwards for including those studies. The effect sizes are pooled using a random-effects model, but since the weights are not listed i…"
    C  entered values: C=1.2  fmt #,##0.0
[24] A="Adjustments to estimates of treatment effectiveness in Blencowe et al. 2011"
[25] B="Internal validity adjustment to treatment effectiveness" | D="Since Blencowe et al. 2011 consisted of naturalistic studies, we adjust the effect size down to account for potential confounders. This adjustment factor doesn't apply to the treatment effect on congenital syphilis, since congenital syphilis only occurs in women with syphilis and so confounding factors are unlikely to bias the effect size."
    C  entered values: C=0.73  fmt #,##0.0
[26] B="External validity adjustment to treatment effectiveness" | D="No external validity adjustment because of the high consistency across studies and no mediators that would with high likelihood moderate the treatment effect in Liberia compared to the literature."
    C  entered values: C=1  fmt 0.0
[28] A="After internal and external validity adjustments"
[29] A="Rates of adverse outcomes due to syphilis"
[30] B="Likelihood of maternal syphilis case resulting in stillbirth or miscarriage"
    C  =C3*C$20*C$21   <- as written in C30  fmt #,##0.00
        values: C=0.3700394218
[31] B="Likelihood of maternal syphilis case resulting in neonatal death"
    C  =C4*C$20*C$21   <- as written in C31  fmt #,##0.00
        values: C=0.1777923784
[32] B="Likelihood of maternal syphilis case resulting in congenital syphilis" | D="Note that we have an additional internal validity adjustment that applies only to congenital syphilis rates to account for a potential bias in reported congenital syphilis outcomes (see row 22)."
    C  =C5*C$20*C$21*C$22   <- as written in C32  fmt #,##0.00
        values: C=0.2688567674
[33] B="Likelihood of maternal syphilis case resulting in low-birth weight"
    C  =C6*C$20*C$21   <- as written in C33  fmt #,##0.00
        values: C=0.1749014455
[35] A="Treatment effectiveness of BPG"
[36] B="Treatment effectiveness (in reducing stillbirth or miscarriage)"
    C  =C9*C$25*C$26   <- as written in C36  fmt #,##0.00
        values: C=0.5986
[37] B="Treatment effectiveness (in reducing neonatal death)"
    C  =C10*C$25*C$26   <- as written in C37  fmt #,##0.00
        values: C=0.584
[38] B="Treatment effectiveness (in reducing congenital syphilis)" | D="Note that we don't apply the internal validity adjustment for treatment effectiveness to congenital syphilis; see row 25 for the explanation."
    C  =C11*C$26   <- as written in C38  fmt #,##0.00
        values: C=0.97
[39] B="Treatment effectiveness (in reducing low-birth weight)"
    C  =C12*C$25*C$26   <- as written in C39  fmt #,##0.00
        values: C=0.4672
[41] A="Prevalence of active and latent infections"
[42] A="Prevalence of syphilis among ANC attendees"
[43] B="Percent of reactive treponemal tests that are "probable active syphilis"" | D="Proportion of pregnant women reactive in one syphilis test type that were likely reactive in a second confirmatory test." [note]
    C  entered values: C=0.536  fmt 0.0%
[45] A="Performance of non-treponemal tests"
[46] B="Percent of reactive non-treponemal tests that are "probable active syphilis"" | D="Proportion of pregnant women reactive in one syphilis test type that were likely reactive in a second confirmatory test." [note]
    C  entered values: C=0.522  fmt 0.0%
[47] B="Adjustment for performance of tests used in evidence base on adverse outcomes of maternal syphilis" | D="The evidence base used syphilis tests with different diagnostic performance than the dual HIV/syphilis tests. Test performance affects treatment effectiveness on those who test positive, so we adjust for that here." [note]
    C  =average(C46,100%)   <- as written in C47  fmt 0.0%
        values: C=0.761
```
