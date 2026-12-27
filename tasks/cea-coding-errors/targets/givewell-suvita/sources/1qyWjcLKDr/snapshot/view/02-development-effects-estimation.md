# Development effects estimation 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Summary table and output"
[3] C="Direct evidence" | D="Cognitive" | E="Growth" | F="Mortality" | G="Morbidity" | H="Anemia" | I="Plausibility" | J="Weighted average"
[4] B="Weight"
    C:G  entered values: C=0.35, D=0.15, E=0.15, F=0.1, G=0.1  fmt 0%
    H:I  entered values: H=0.075, I=0.075  fmt 0.0%
[5] B="SMC"
    C:I  entered values: C=2, D=1, E=2, F=4, G=3, H=1, I=3
    J  =SUMPRODUCT(C5:I5,$C$4:$I$4)   <- as written in J5  fmt 0.0
        values: J=2.15
[6] B="Vaccination"
    C:I  entered values: C=0.5, D=1, E=1, F=3, G=2, H=0, I=2
    J  =SUMPRODUCT(C6:I6,$C$4:$I$4)   <- as written in J6  fmt 0.0
        values: J=1.125
[8] A="Development effects of vaccination vs SMC"
    D  =J6/$J$5   <- as written in D8  fmt 0.0%
        values: D=0.523255814
[11] A="Rubric"
[13] A="Score" | B="Definition" | D="Rationale for scoring can be found here: https://docs.google.com/document/d/1IpPDBtutYUUplXCaZhIrE9UbXGAyYUi4dm3ynhtqId8/edit?usp=sharing"
[15] A="Direct evidence of impact on economic outcomes" [note]
[16] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[17] B="Uncertain evidence suggesting a small effect size (<0.5% consumption increase)"
    A  entered values: A=1
[18] B="Compelling evidence suggesting a small effect size (<0.5% consumption increase), or uncertain evidence suggesting a moderate effect size (0.5 - 1% consumption increase)"
    A  entered values: A=2
[19] B="Compelling evidence suggesting a moderate effect size (0.5 - 1% consumption increase), or uncertain evidence suggesting a large effect size (>1% consumption increase)"
    A  entered values: A=3
[20] B="Compelling evidence suggesting a large effect size (>1% consumption increase)"
    A  entered values: A=4
[22] A="Indirect evidence: Cognitive effects" [note]
[23] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[24] B="Uncertain evidence suggesting a small effect size (<0.2 SD)"
    A  entered values: A=1
[25] B="Compelling evidence suggesting a small effect size (<0.2 SD), or uncertain evidence suggesting a moderate effect size (0.2 - 0.4 SD)"
    A  entered values: A=2
[26] B="Compelling evidence suggesting a moderate effect size (0.2 - 0.4 SD), or uncertain evidence suggesting a large effect size (>0.4 SD)"
    A  entered values: A=3
[27] B="Compelling evidence suggesting a large effect size (>0.4 SD)"
    A  entered values: A=4
[29] A="Indirect evidence: Growth" [note]
[30] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[31] B="Uncertain evidence suggesting a small effect size (<0.4 SD weight gain)"
    A  entered values: A=1
[32] B="Compelling evidence suggesting a small effect size (<0.4 SD weight gain), or uncertain evidence suggesting a moderate effect size (0.4 - 0.8 SD weight gain)"
    A  entered values: A=2
[33] B="Compelling evidence suggesting a moderate effect size (0.4 - 0.8 SD), or uncertain evidence suggesting a large effect size"
    A  entered values: A=3
[34] B="Compelling evidence suggesting a large effect size (>0.8 SD weight gain)"
    A  entered values: A=4
[36] A="Indirect evidence: All-cause mortality" [note]
[37] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[38] B="Uncertain evidence suggesting a small effect size (<10% reduction)"
    A  entered values: A=1
[39] B="Compelling evidence suggesting a small effect size (<10% reduction), or uncertain evidence suggesting a moderate effect size (10-20% reduction)"
    A  entered values: A=2
[40] B="Compelling evidence suggesting a moderate effect size (10 - 20% reduction), or uncertain evidence suggesting a large effect size (>20% reduction)"
    A  entered values: A=3
[41] B="Compelling evidence suggesting a large effect size (>20% reduction)"
    A  entered values: A=4
[43] A="Indirect evidence: Morbidity" [note]
[44] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[45] B="Uncertain evidence suggesting a small effect size (<200 YLDs per 100,000 person-years)"
    A  entered values: A=1
[46] B="Compelling evidence suggesting a small effect size (<200 YLDs per 100,000 person-years), or uncertain evidence suggesting a moderate effect size (200-400 YLDs per 100,000 person-years)"
    A  entered values: A=2
[47] B="Compelling evidence suggesting a moderate effect size (200-400 YLDs per 100,000 person-years), or uncertain evidence suggesting a large effect size (>400 YLDs per 100,000 person-years)"
    A  entered values: A=3
[48] B="Compelling evidence suggesting a large effect size (>400 YLDs per 100,000 person-years)"
    A  entered values: A=4
[50] A="Indirect evidence: Anemia" [note]
[51] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[52] B="Uncertain evidence suggesting a small effect size (<20% reduction in anemia prevalence)"
    A  entered values: A=1
[53] B="Compelling evidence suggesting a small effect size (<20% reduction in anemia prevalence), or uncertain evidence suggesting a moderate effect size (20-40% reduction in anemia prevalence)"
    A  entered values: A=2
[54] B="Compelling evidence suggesting a moderate effect size (20-40% reduction in anemia prevalence), or uncertain evidence suggesting a large effect size (>40% reduction in anemia prevalence)"
    A  entered values: A=3
[55] B="Compelling evidence suggesting a large effect size (>40% reduction in anemia prevalence)"
    A  entered values: A=4
[57] A="Indirect evidence: Biological plausibility" [note]
[58] B="Very low plausibility; a meaningful effect seems unlikely"
    A  entered values: A=0
[59] B="Low plausibility; a meaningful effect seems neither likely nor unlikely"
    A  entered values: A=1
[60] B="Moderate plausibility; a meaningful effect seems somewhat likely"
    A  entered values: A=2
[61] B="High plausibility; a meaningful effect seems likely"
    A  entered values: A=3
[62] B="Very high plausibility; a meaningful effect seems very likely"
    A  entered values: A=4
```
