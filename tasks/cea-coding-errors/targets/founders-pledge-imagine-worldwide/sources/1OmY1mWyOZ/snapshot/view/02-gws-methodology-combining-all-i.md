# GWs methodology combining all i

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
[7] B="Vaccination"
    C:I  entered values: C=0.5, D=1, E=1, F=3, G=2, H=0, I=2
    J  =SUMPRODUCT(C7:I7,$C$4:$I$4)   <- as written in J7  fmt 0.0
        values: J=1.125
[8] B="Deworming"
    C:I  entered values: C=3, D=0, E=0, F=0, G=0, H=0, I=1
    J  =SUMPRODUCT(C8:I8,$C$4:$I$4)   <- as written in J8  fmt 0.0
        values: J=1.125
[9] B="Education"
    C:I  entered values: C=3, D=1, E=0, F=1, G=0, H=0, I=3
    J  =SUMPRODUCT(C9:I9,$C$4:$I$4)   <- as written in J9  fmt 0.0
        values: J=1.525
[11] D="Versus SMC" | E="Total Discount" | F="Notes from GW"
[12] A="Development effects of SMC" | F="We apply a downward adjustment to the headline results of the studies for two reasons: 1) The two natural experiments we use to calculate the expected increase in income from reducing malaria have a number of weaknesses and uncertainties. In particular, they study different malaria interventions that operated in different places and time periods and generated larger reductions in malaria prevalenc…"
    D  entered values: D=1  fmt 0.00%
    E  entered values: E=0.52  fmt 0.0%
[14] A="Development effects of VAS"
    D  =J6/$J$5   <- as written in D14  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.4651162791
    E  =D14*E$12   <- as written in E14  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2418604651
[15] A="Development effects of Vaccinations"
    D  =J7/$J$5   <- as written in D15  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.523255814
    E  =D15*E$12   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2720930233
[16] A="Development effects of Deworming"
    D  =J8/$J$5   <- as written in D16  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.523255814
    E  =D16*E$12   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.2720930233
[17] A="Development effects of Education Interventions"
    D  =J9/$J$5   <- as written in D17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.7093023256
    E  =D17*E$12   <- as written in E17  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.3688372093
[19] A="Rubric"
[21] A="Score" | B="Definition" | D="Rationale for scoring can be found here: https://docs.google.com/document/d/1IpPDBtutYUUplXCaZhIrE9UbXGAyYUi4dm3ynhtqId8/edit?usp=sharing"
[23] A="Direct evidence of impact on economic outcomes" [note]
[24] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[25] B="Uncertain evidence suggesting a small effect size (<0.5% consumption increase)"
    A  entered values: A=1
[26] B="Compelling evidence suggesting a small effect size (<0.5% consumption increase), or uncertain evidence suggesting a moderate effect size (0.5 - 1% consumption increase)"
    A  entered values: A=2
[27] B="Compelling evidence suggesting a moderate effect size (0.5 - 1% consumption increase), or uncertain evidence suggesting a large effect size (>1% consumption increase)"
    A  entered values: A=3
[28] B="Compelling evidence suggesting a large effect size (>1% consumption increase)"
    A  entered values: A=4
[30] A="Indirect evidence: Cognitive effects" [note]
[31] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[32] B="Uncertain evidence suggesting a small effect size (<0.2 SD)"
    A  entered values: A=1
[33] B="Compelling evidence suggesting a small effect size (<0.2 SD), or uncertain evidence suggesting a moderate effect size (0.2 - 0.4 SD)"
    A  entered values: A=2
[34] B="Compelling evidence suggesting a moderate effect size (0.2 - 0.4 SD), or uncertain evidence suggesting a large effect size (>0.4 SD)"
    A  entered values: A=3
[35] B="Compelling evidence suggesting a large effect size (>0.4 SD)"
    A  entered values: A=4
[37] A="Indirect evidence: Growth" [note]
[38] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[39] B="Uncertain evidence suggesting a small effect size (<0.4 SD weight gain)"
    A  entered values: A=1
[40] B="Compelling evidence suggesting a small effect size (<0.4 SD weight gain), or uncertain evidence suggesting a moderate effect size (0.4 - 0.8 SD weight gain)"
    A  entered values: A=2
[41] B="Compelling evidence suggesting a moderate effect size (0.4 - 0.8 SD), or uncertain evidence suggesting a large effect size (>0.8 SD weight gain)"
    A  entered values: A=3
[42] B="Compelling evidence suggesting a large effect size (>0.8 SD weight gain)"
    A  entered values: A=4
[44] A="Indirect evidence: All-cause mortality" [note]
[45] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[46] B="Uncertain evidence suggesting a small effect size (<10% reduction)"
    A  entered values: A=1
[47] B="Compelling evidence suggesting a small effect size (<10% reduction), or uncertain evidence suggesting a moderate effect size (10-20% reduction)"
    A  entered values: A=2
[48] B="Compelling evidence suggesting a moderate effect size (10 - 20% reduction), or uncertain evidence suggesting a large effect size (>20% reduction)"
    A  entered values: A=3
[49] B="Compelling evidence suggesting a large effect size (>20% reduction)"
    A  entered values: A=4
[51] A="Indirect evidence: Morbidity" [note]
[52] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[53] B="Uncertain evidence suggesting a small effect size (<200 YLDs per 100,000 person-years)"
    A  entered values: A=1
[54] B="Compelling evidence suggesting a small effect size (<200 YLDs per 100,000 person-years), or uncertain evidence suggesting a moderate effect size (200-400 YLDs per 100,000 person-years)"
    A  entered values: A=2
[55] B="Compelling evidence suggesting a moderate effect size (200-400 YLDs per 100,000 person-years), or uncertain evidence suggesting a large effect size (>400 YLDs per 100,000 person-years)"
    A  entered values: A=3
[56] B="Compelling evidence suggesting a large effect size (>400 YLDs per 100,000 person-years)"
    A  entered values: A=4
[58] A="Indirect evidence: Anemia" [note]
[59] B="No substantial evidence of effect, or compelling evidence suggesting a precisely measured null effect"
    A  entered values: A=0
[60] B="Uncertain evidence suggesting a small effect size (<20% reduction in anemia prevalence)"
    A  entered values: A=1
[61] B="Compelling evidence suggesting a small effect size (<20% reduction in anemia prevalence), or uncertain evidence suggesting a moderate effect size (20-40% reduction in anemia prevalence)"
    A  entered values: A=2
[62] B="Compelling evidence suggesting a moderate effect size (20-40% reduction in anemia prevalence), or uncertain evidence suggesting a large effect size (>40% reduction in anemia prevalence)"
    A  entered values: A=3
[63] B="Compelling evidence suggesting a large effect size (>40% reduction in anemia prevalence)"
    A  entered values: A=4
[65] A="Indirect evidence: Biological plausibility" [note]
[66] B="Very low plausibility; a meaningful effect seems unlikely"
    A  entered values: A=0
[67] B="Low plausibility; a meaningful effect seems neither likely nor unlikely"
    A  entered values: A=1
[68] B="Moderate plausibility; a meaningful effect seems somewhat likely"
    A  entered values: A=2
[69] B="High plausibility; a meaningful effect seems likely"
    A  entered values: A=3
[70] B="Very high plausibility; a meaningful effect seems very likely"
    A  entered values: A=4
```
