# IV adjustments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Factor" | C="Reasoning" | D="Adjustment to CEA" | E="IV adjustment"
[2] A="Gomez et al. 2013 (Baseline rates of adverse pregnancy outcomes [APOs] in women with untreated syphilis)"
[3] B="Naturalistic studies" | C="Since we just want the baseline rates of APOs among women with syphilis rather than the causal impact of maternal syphilis, there's no clear bias just from lack of randomization." | D="None"
    E  entered values: E=1
[4] B="Inclusion of pregnant women with latent syphilis infections" | C="Some studies included a large proportion of women with latent syphilis infections that's likely not entirely captured by our adjustment for diagnostic performance. For example, one study (Ingraham, 1940-49, see p. 220) exclusively studied women with infections that were asymptomatic, while another (Harmon, 1917, see p. 220) followed the pregnancies of women long after their diagnosis. There seems …" | D="The proportion of latent infections varies from study to study, but I would guess that somewhere between a 1-1.3x adjustment makes sense, with my best guess being 1.1."
    E  entered values: E=1.1
[5] B="Differing outcome definitions" | C="The meta-analysis "relied on the outcome definitions used in the original papers, many of which were published before a consensus definition was available." (p. 222) However, not all the studies explicitly defined the outcomes and the periods over which stillbirths and neonatal deaths were measured, so it's unclear which way the bias goes." | D="None"
    E  entered values: E=1
[6] B="Study consistency" | C="There's high consistency in stillbirth rates among five of the six studies. There's high heterogeneity for the other outcomes, but it's hard to interpret the heterogeneity of results because of the heterogeneity in study design, sampling methodology, and context, with no clear pattern in effect sizes. See p. 222, Fig. 3." | D="None"
    E  entered values: E=1
[7] D="Overall adjustment for Gomez et al."
    E  =product(E3:E6)   <- as written in E7
        values: E=1.1
[9] B="No follow-up after delivery" | C="Two of the five studies that reported congenital syphilis outcomes had no follow-up after delivery, which could lead those studies to underdiagnose cases. Those two studies (Hira, 1990, and Watson-Jones, 1998-2000) didn't report neonatal deaths, but they did report substantially lower rates of congenital syphilis than the other studies (see p. 220–21 and p. 222, Fig. 3), so we adjust upwards for i…" | D="Adjust only for baseline congenital syphilis rate"
    E  ='Congenital syphilis results'!B12   <- as written in E9  fmt #,##0.0
        values: E=1.206015714
[11] A="Blencowe et al. 2011 (Reduction in APOs from screening and treatment of syphilis)"
[12] B="Potential confounders between treatment and comparison group" | C="Potential confounders are not controlled for. For example, some studies compared pregnant women who were tested and treated early to women who were diagnosed at delivery. In other studies, both groups of women were tested early, but some women were not treated. See the "Results" section (pp. 4-9) for a discussion of confounding. Women not attending ANC or not adhering to penicillin may differ in t…" | D="Substantial downward adjustment to account for bias arising from potential confounders on all outcomes except congenital syphilis."
    E  entered values: E=0.6
[13] B="High consistency across studies for each outcome" | C="Although the studies are non-randomized, the results are remarkably consistent across studies with different contexts, populations, and sampling methodology. See Figures 3-6 and Table 1 (pp. 6-10). This gives us greater confidence in the effect sizes and mitigates some of our concern that potential confounders play a large role in driving the effect." | D="Moderate the down-adjustment for potential confounders."
    E  entered values: E=1.1
[14] B="Imperfect treatment and control groups" | C="In some cases the women in the control group got treatment, just later in pregnancy, and treatment group often got treatment later in pregnancy than in best-case implementation. We're not sure how frequently this happened and how large of a bias it causes in the effect size." | D="This may result in a potential downward bias, so we adjust up slightly."
    E  entered values: E=1.1
[15] B="Biological plausibility of treatment effect" | C="Often we adjust our best guess of the treatment effect downward toward a more skeptical prior. Because the mechanism of impact has strong biological plausibility, our prior is not particularly skeptical here." | D="None"
    E  entered values: E=1
[16] D="Overall adjustment for Blencowe et al." | F="For outcomes other than congenital syphilis."
    E  =product(E12:E15)   <- as written in E16  fmt #,##0.00
        values: E=0.726
```
