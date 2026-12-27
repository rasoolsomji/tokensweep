# Development effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Note: In order to consistently compare the cost-effectiveness of ORS/zinc provision with other programs we model, we need to estimate the effect of ORS/zinc provision on long run income / consumption ("development effects"). However, we have not found any studies directly estimating this effect. Despite this lack of evidence, we believe that interventions that improve health during key development…"
[2] A="Summary table and output" [note]
[4] C="Short-term effects that we believe are likely correlated with long-term effects on adult consumption" [note]
[5] C="Direct evidence" | D="Cognitive effects" | E="Growth" | F="Mortality" | G="Morbidity" | H="Anemia" | I="Biological plausibility" | J="Weighted average"
[6] B="Weight"
    C:G  entered values: C=0.35, D=0.15, E=0.15, F=0.1, G=0.1  fmt 0%
    H:I  entered values: H=0.075, I=0.075  fmt 0.0%
[7] B="SMC" [note]
    C:I  entered values: C=2, D=1, E=2, F=4, G=3, H=1, I=3
    J  =SUMPRODUCT(C7:I7,$C$6:$I$6)   <- as written in J7  fmt 0.0
        values: J=2.15
[8] B="ORS/Zinc provision"
    C:I  entered values: C=0, D=0, E=0, F=3, G=1, H=0, I=1
    J  =SUMPRODUCT(C8:I8,$C$6:$I$6)   <- as written in J8  fmt 0.0
        values: J=0.475
[10] D="Development effects of ORS/zinc provision vs SMC"
    E  =J8/$J$7   <- as written in E10  fmt 0%
        values: E=0.2209302326
[12] A="Rubric"
[14] A="Score" | B="Definition" | D="General description for scoring (using the example of Vitamin A supplementation) can be found here: https://docs.google.com/document/d/1IpPDBtutYUUplXCaZhIrE9UbXGAyYUi4dm3ynhtqId8/edit?usp=sharing"
[16] A="Direct evidence of impact on economic outcomes" [note]
[17] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[18] B="Uncertain evidence suggesting a small effect size (<0.5% consumption increase)"
    A  entered values: A=1
[19] B="Compelling evidence suggesting a small effect size (<0.5% consumption increase), or uncertain evidence suggesting a moderate effect size (0.5 - 1% consumption increase)"
    A  entered values: A=2
[20] B="Compelling evidence suggesting a moderate effect size (0.5 - 1% consumption increase), or uncertain evidence suggesting a large effect size (>1% consumption increase)"
    A  entered values: A=3
[21] B="Compelling evidence suggesting a large effect size (>1% consumption increase)"
    A  entered values: A=4
[23] A="Indirect evidence: Cognitive effects" [note]
[24] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[25] B="Uncertain evidence suggesting a small effect size (<0.2 SD)"
    A  entered values: A=1
[26] B="Compelling evidence suggesting a small effect size (<0.2 SD), or uncertain evidence suggesting a moderate effect size (0.2 - 0.4 SD)"
    A  entered values: A=2
[27] B="Compelling evidence suggesting a moderate effect size (0.2 - 0.4 SD), or uncertain evidence suggesting a large effect size (>0.4 SD)"
    A  entered values: A=3
[28] B="Compelling evidence suggesting a large effect size (>0.4 SD)"
    A  entered values: A=4
[30] A="Indirect evidence: Growth" [note]
[31] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[32] B="Uncertain evidence suggesting a small effect size (<0.4 SD weight gain)"
    A  entered values: A=1
[33] B="Compelling evidence suggesting a small effect size (<0.4 SD weight gain), or uncertain evidence suggesting a moderate effect size (0.4 - 0.8 SD weight gain)"
    A  entered values: A=2
[34] B="Compelling evidence suggesting a moderate effect size (0.4 - 0.8 SD), or uncertain evidence suggesting a large effect size (>0.8 SD weight gain)"
    A  entered values: A=3
[35] B="Compelling evidence suggesting a large effect size (>0.8 SD weight gain)"
    A  entered values: A=4
[37] A="Indirect evidence: All-cause mortality" [note]
[38] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[39] B="Uncertain evidence suggesting a small effect size (<10% reduction)"
    A  entered values: A=1
[40] B="Compelling evidence suggesting a small effect size (<10% reduction), or uncertain evidence suggesting a moderate effect size (10-20% reduction)"
    A  entered values: A=2
[41] B="Compelling evidence suggesting a moderate effect size (10 - 20% reduction), or uncertain evidence suggesting a large effect size (>20% reduction)"
    A  entered values: A=3
[42] B="Compelling evidence suggesting a large effect size (>20% reduction)"
    A  entered values: A=4
[44] A="Indirect evidence: Morbidity" [note]
[45] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[46] B="Uncertain evidence suggesting a small effect size (<200 YLDs per 100,000 person-years)"
    A  entered values: A=1
[47] B="Compelling evidence suggesting a small effect size (<200 YLDs per 100,000 person-years), or uncertain evidence suggesting a moderate effect size (200-400 YLDs per 100,000 person-years)"
    A  entered values: A=2
[48] B="Compelling evidence suggesting a moderate effect size (200-400 YLDs per 100,000 person-years), or uncertain evidence suggesting a large effect size (>400 YLDs per 100,000 person-years)"
    A  entered values: A=3
[49] B="Compelling evidence suggesting a large effect size (>400 YLDs per 100,000 person-years)"
    A  entered values: A=4
[51] A="Indirect evidence: Anemia" [note]
[52] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[53] B="Uncertain evidence suggesting a small effect size (<20% reduction in anemia prevalence)"
    A  entered values: A=1
[54] B="Compelling evidence suggesting a small effect size (<20% reduction in anemia prevalence), or uncertain evidence suggesting a moderate effect size (20-40% reduction in anemia prevalence)"
    A  entered values: A=2
[55] B="Compelling evidence suggesting a moderate effect size (20-40% reduction in anemia prevalence), or uncertain evidence suggesting a large effect size (>40% reduction in anemia prevalence)"
    A  entered values: A=3
[56] B="Compelling evidence suggesting a large effect size (>40% reduction in anemia prevalence)"
    A  entered values: A=4
[58] A="Indirect evidence: Biological plausibility" [note]
[59] B="Very low plausibility; a meaningful effect seems unlikely"
    A  entered values: A=0
[60] B="Low plausibility; a meaningful effect seems neither likely nor unlikely"
    A  entered values: A=1
[61] B="Moderate plausibility; a meaningful effect seems somewhat likely"
    A  entered values: A=2
[62] B="High plausibility; a meaningful effect seems likely"
    A  entered values: A=3
[63] B="Very high plausibility; a meaningful effect seems very likely"
    A  entered values: A=4
```
