# Relative effect size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | D="Notes"
[3] A="Increase in indirect effects from treating 5-10 year olds as well as treating 3 month to 5 year olds" | D="Our understanding is that treating a greater proportion of the infected population is likely to have a more than proportional effect on the indirect effects on the untreated population due to disease transmission dynamics. We have not found relevant published academic literature on this topic, but assume that treating 5-10 year olds results in a ~3x increase in indirect effects based on seeing the…"
    B  entered values: B=3
[5] A="Proportion of population covered in ACCESS-SMC relative to Cisse et al. 2016" | D="Based on Malaria Consortium monitoring data. Mistaken treatment of 6-7 year olds increased the proportion of prevalent cases that were treated by ~19% (vs only treating under 5s). This implies that ~63% of the population covered in Cisse et al. 2016 is covered in a typical ACCESS-SMC program (See "Population treated" sheet)"
    B  ='Population treated'!B36   <- as written in B5  fmt 0%
        values: B=0.6251861937
[7] A="Effect size relative to Cisse et al. 2016 due to a lower proportion of the population covered" | D="Based on the heuristic that ~doubling the proportion of the population covered increases the indirect effects by ~3x, we assume that the indirect effects scale according to raising the proportion of the population covered to the power of log, base 2 (3)"
    B  =B5^(log(3,2))   <- as written in B7  fmt 0%
        values: B=0.4749878654
[9] A="Adjustment to account for higher transmission rates in Malaria Consortium areas than Cisse et al. 2016" | D="We have seen early unpublished results of a modelling study shared with us by Professor Matthew Cairns, a researcher at London School of Hygiene and Tropical Medicine, which suggests that indirect effects would be ~35% lower in the typical area covered by Malaria Consortium, than in Cisse et al. 2016 due to higher transmission rates in areas covered by Malaria Consortium. (Professor Matthew Cairns…"
    B  entered values: B=0.65  fmt 0%
[11] A="Effect size relative to Cisse et al. 2016"
    B  =B9*B7   <- as written in B11  fmt 0%
        values: B=0.3087421125
[13] A="Overall adjustment for differences in program coverage and transmission intensity"
    B  =B11-1   <- as written in B13  fmt 0%
        values: B=-0.6912578875
```
