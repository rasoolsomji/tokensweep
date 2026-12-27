# In-line chlorination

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
[6] B="VAS"
    C:I  entered values: C=0, D=0, E=0, F=4, G=3, H=2, I=2
    J  =SUMPRODUCT(C6:I6,$C$4:$I$4)   <- as written in J6  fmt 0.0
        values: J=1
[7] B="ILC" [note]
    C:I  entered values: C=0, D=1, E=1, F=2, G=2, H=0, I=2
    J  =SUMPRODUCT(C7:I7,$C$4:$I$4)   <- as written in J7  fmt 0.0
        values: J=0.85
[9] A="Development effects of VAS vs SMC"
    D  =J6/$J$5   <- as written in D9  fmt 0%
        values: D=0.4651162791
[10] A="Development effects of ILC vs SMC"
    D  =J7/J5   <- as written in D10  fmt 0%
        values: D=0.3953488372
[11] A="Development effects of ILC vs VAS"
    D  =J7/J6   <- as written in D11  fmt 0%
        values: D=0.85
[13] A="Rubric"
[15] A="Score" | B="Definition" | D="Rationale for scoring can be found here: https://docs.google.com/document/d/1IpPDBtutYUUplXCaZhIrE9UbXGAyYUi4dm3ynhtqId8/edit?usp=sharing"
[17] A="Direct evidence of impact on economic outcomes" [note]
[18] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[19] B="Uncertain evidence suggesting a small effect size (<0.5% consumption increase)"
    A  entered values: A=1
[20] B="Compelling evidence suggesting a small effect size (<0.5% consumption increase), or uncertain evidence suggesting a moderate effect size (0.5 - 1% consumption increase)"
    A  entered values: A=2
[21] B="Compelling evidence suggesting a moderate effect size (0.5 - 1% consumption increase), or uncertain evidence suggesting a large effect size (>1% consumption increase)"
    A  entered values: A=3
[22] B="Compelling evidence suggesting a large effect size (>1% consumption increase)"
    A  entered values: A=4
[24] A="Indirect evidence: Cognitive effects" [note]
[25] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[26] B="Uncertain evidence suggesting a small effect size (<0.2 SD)"
    A  entered values: A=1
[27] B="Compelling evidence suggesting a small effect size (<0.2 SD), or uncertain evidence suggesting a moderate effect size (0.2 - 0.4 SD)"
    A  entered values: A=2
[28] B="Compelling evidence suggesting a moderate effect size (0.2 - 0.4 SD), or uncertain evidence suggesting a large effect size (>0.4 SD)"
    A  entered values: A=3
[29] B="Compelling evidence suggesting a large effect size (>0.4 SD)"
    A  entered values: A=4
[31] A="Indirect evidence: Growth" [note]
[32] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[33] B="Uncertain evidence suggesting a small effect size (<0.4 SD weight gain)"
    A  entered values: A=1
[34] B="Compelling evidence suggesting a small effect size (<0.4 SD weight gain), or uncertain evidence suggesting a moderate effect size (0.4 - 0.8 SD weight gain)"
    A  entered values: A=2
[35] B="Compelling evidence suggesting a moderate effect size (0.4 - 0.8 SD), or uncertain evidence suggesting a large effect size (>0.8 SD weight gain)"
    A  entered values: A=3
[36] B="Compelling evidence suggesting a large effect size (>0.8 SD weight gain)"
    A  entered values: A=4
[38] A="Indirect evidence: All-cause mortality" [note]
[39] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[40] B="Uncertain evidence suggesting a small effect size (<10% reduction)"
    A  entered values: A=1
[41] B="Compelling evidence suggesting a small effect size (<10% reduction), or uncertain evidence suggesting a moderate effect size (10-20% reduction)"
    A  entered values: A=2
[42] B="Compelling evidence suggesting a moderate effect size (10 - 20% reduction), or uncertain evidence suggesting a large effect size (>20% reduction)"
    A  entered values: A=3
[43] B="Compelling evidence suggesting a large effect size (>20% reduction)"
    A  entered values: A=4
[45] A="Indirect evidence: Morbidity" [note]
[46] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[47] B="Uncertain evidence suggesting a small effect size (<200 YLDs per 100,000 person-years)"
    A  entered values: A=1
[48] B="Compelling evidence suggesting a small effect size (<200 YLDs per 100,000 person-years), or uncertain evidence suggesting a moderate effect size (200-400 YLDs per 100,000 person-years)"
    A  entered values: A=2
[49] B="Compelling evidence suggesting a moderate effect size (200-400 YLDs per 100,000 person-years), or uncertain evidence suggesting a large effect size (>400 YLDs per 100,000 person-years)"
    A  entered values: A=3
[50] B="Compelling evidence suggesting a large effect size (>400 YLDs per 100,000 person-years)"
    A  entered values: A=4
[52] A="Indirect evidence: Anemia" [note]
[53] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[54] B="Uncertain evidence suggesting a small effect size (<20% reduction in anemia prevalence)"
    A  entered values: A=1
[55] B="Compelling evidence suggesting a small effect size (<20% reduction in anemia prevalence), or uncertain evidence suggesting a moderate effect size (20-40% reduction in anemia prevalence)"
    A  entered values: A=2
[56] B="Compelling evidence suggesting a moderate effect size (20-40% reduction in anemia prevalence), or uncertain evidence suggesting a large effect size (>40% reduction in anemia prevalence)"
    A  entered values: A=3
[57] B="Compelling evidence suggesting a large effect size (>40% reduction in anemia prevalence)"
    A  entered values: A=4
[59] A="Indirect evidence: Biological plausibility" [note]
[60] B="Very low plausibility; a meaningful effect seems unlikely"
    A  entered values: A=0
[61] B="Low plausibility; a meaningful effect seems neither likely nor unlikely"
    A  entered values: A=1
[62] B="Moderate plausibility; a meaningful effect seems somewhat likely"
    A  entered values: A=2
[63] B="High plausibility; a meaningful effect seems likely"
    A  entered values: A=3
[64] B="Very high plausibility; a meaningful effect seems very likely"
    A  entered values: A=4
```
