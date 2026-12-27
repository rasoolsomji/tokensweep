# Declines in malaria mortality a

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[2] A="Malaria mortality rate, children under 5, sub-Saharan Africa, 2000 (GBD 2019)" | C="GBD 2019"
    B  =477.22/100   <- as written in B2  fmt 0.0
        values: B=4.7722
[3] A="Malaria mortality rate, children under 5, sub-Saharan Africa, 2015 (GBD 2019)" | C="GBD 2019"
    B  =261.04/100   <- as written in B3  fmt 0.0
        values: B=2.6104
[4] A="Percentage reduction in malaria mortality rate, children under 5, sub-Saharan Africa, 2000 to 2015" | C="Calculation"
    B  =(B2-B3)/B2   <- as written in B4  fmt 0%
        values: B=0.452998617
[5] A="Percentage of decline in malaria cases attributable to insecticide-treated nets, 2000 to 2015" | C="Bhatt et al. 2015" [note] | D="We note that we have not carefully vetted the methodology used in Bhatt et al. 2015 to attribute declines in malaria incidence to different malaria interventions (including insecticide-treated nets). We use the estimate from Bhatt et al. 2015 because it is the most up-to-date estimate of the impact of insecticide-treated nets on malaria disease burden that we are aware of."
    B  entered values: B=0.68  fmt 0%
[6] A="Ratio of decline in malaria cases attributable to insecticide-treated nets to declines in malaria mortality attributed to insecticide-treated nets" | C="GiveWell's rough guess" | D="We assume that declines in malaria incidence attributable to insecticide-treated nets are proportional to declines in malaria mortality attributable to insecticide-treated nets."
    B  entered values: B=1  fmt 0%
[7] A="Declines in malaria mortality attributable to insecticide-treated nets, children under 5, sub-Saharan Africa, 2000 to 2015" | C="Calculation"
    B  =B4*B5*B6   <- as written in B7  fmt 0%
        values: B=0.3080390596
```
