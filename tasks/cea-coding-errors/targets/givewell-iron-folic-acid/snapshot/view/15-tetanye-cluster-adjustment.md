# Tetanye cluster adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[2] A="Treatment group size" | C="Tetanye et al. 2020" | D="Pg 3570, Figure 1."
    B  entered values: B=82
[3] A="Control group size" | C="Tetanye et al. 2020" | D="Pg 3570, Figure 1."
    B  entered values: B=71
[4] A="Treatment group anemia prevalence at 6-month endline" | C="Tetanye et al. 2020" | D=""A 6-month double-blind, cluster-randomized controlled trial was conducted in 2017 among anemic (hemoglobin 7–11 g/dl) but otherwise healthy children." Pg 3566. "During this period, the prevalence of anemia decreased by 34% in the iron-for-tified group and by only 15% in the control group." Pg 3570."
    B  =1-0.34   <- as written in B4  fmt 0%
        values: B=0.66
[5] A="Control group anemia prevalence at 6-month endline" | C="Tetanye et al. 2020" | D=""A 6-month double-blind, cluster-randomized controlled trial was conducted in 2017 among anemic (hemoglobin 7–11 g/dl) but otherwise healthy children." Pg 3566. "During this period, the prevalence of anemia decreased by 34% in the iron-for-tified group and by only 15% in the control group." Pg 3570."
    B  =1-0.15   <- as written in B5  fmt 0%
        values: B=0.85
[6] A="Average cluster size" | C="Tetanye et al. 2020" | D=""An important limitation of this study is that only two clusters were randomized, and thus, the differences observed at the end of the study between the clusters located north and south of the river could theoretically be due to differences in living conditions in the two areas; however, as the two areas are largely compara-ble in terms of customs, diet, level of literacy, and agro-pastoral activi…"
    B  =average(B2:B3)   <- as written in B6
        values: B=76.5
[7] A="Intracluster Correlation Coefficient (ICC) estimate" | C="Field et al. 2021" | D="Tetanye et al. does not discuss an ICC. We use the same methodology as Field et al. 2021 uses for Barbosa 2012 to estimate an ICC, which is also a cluster RCT with two groups. "We made adjustment for design effect in this cluster-randomised trial to present the outcomes of anaemia and haemoglobin concentrations and estimated the effective sample size. This trial includ-ed 2 clusters each receiving…"
    B  entered values: B=0.02723
[8] A="Design effect" | C="Calc" | D="Using formula discussed in the Cochrane Handbook here: https://training.cochrane.org/handbook/current/chapter-23#section-23-1-4"
    B  =1+(B6-1)*B7   <- as written in B8  fmt 0.0
        values: B=3.055865
[9] A="Effective sample size, treatment group" | C="Calc" | D="Using formula discussed in the Cochrane Handbook here: https://training.cochrane.org/handbook/current/chapter-23#section-23-1-4"
    B  =B2/$B$8   <- as written in B9  fmt 0
        values: B=26.83364612
[10] A="Effective sample size, control group" | C="Calc" | D="Using formula discussed in the Cochrane Handbook here: https://training.cochrane.org/handbook/current/chapter-23#section-23-1-4"
    B  =B3/$B$8   <- as written in B10  fmt 0
        values: B=23.23401066
[11] A="Effective number of anemia cases at endline, treatment group" | C="Calc" | D="Using formula discussed in the Cochrane Handbook here: https://training.cochrane.org/handbook/current/chapter-23#section-23-1-4"
    B  =B4*B9   <- as written in B11  fmt 0
        values: B=17.71020644
[12] A="Effective number of anemia cases at endline, control group" | C="Calc" | D="Using formula discussed in the Cochrane Handbook here: https://training.cochrane.org/handbook/current/chapter-23#section-23-1-4"
    B  =B5*B10   <- as written in B12  fmt 0
        values: B=19.74890907
```
