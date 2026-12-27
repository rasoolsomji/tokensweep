# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="SMC Coverage in trials" | B="GBD 2019 (Using data in other tab)" [note] | C="GBD 2021" | D="Source"
[2] A="Share of eligible population covered with SMC in one trial (Cisse et al 2016) that measured the impact of SMC on the untreated population" | D=""Coverage exceeded 80% each month." Cisse et al 2016"
    B:C  entered values: B=0.8, C=0.8  fmt 0%
[3] A="Population of children under 10 years of age, Senegal (where Cisse et al 2016 took place)" | D="GBD 2019"
    B  =SUMIFS('Population data'!L:L,'Population data'!B:B,"Senegal",'Population data'!F:F,"<10",'Population data'!D:D,"Both")+SUMIFS('Population data'!L:L,'Population data'!B:B,"Senegal",'Population data'!F:F,"<1 year",'Population data'!D:D,"Both")   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4194954.519
    C  =6360568.65-1979417.02   <- as written in C3  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=4381151.63
[4] A="Total population, Senegal" | D="GBD 2019"
    B  =SUMIFS('Population data'!L:L,'Population data'!B:B,"Senegal",'Population data'!D:D,"Both")   <- as written in B4  fmt #,##0
        values: B=15134067.15
    C  entered values: C=15859552.13  fmt #,##0
[5] A="Estimated population coverage in areas where trial was conducted" | D="calculation"
    B:C  =B2*B3/B4   <- as written in B5  fmt 0%
        values: B=0.2217489577, C=0.2209974957
[7] A="Malaria vaccination coverage (estimated)"
[8] A="Share of eligible population covered during year 1 of vaccine introduction" | D="Using the average estimates across all countries we support, see here"
    B:C  entered values: B=0.16, C=0.16  fmt 0%
[9] A="Share of eligible population covered during year 2 of vaccine introduction" | D="Using the average estimates across all countries we support, see here"
    B:C  entered values: B=0.48, C=0.48  fmt 0%
[10] A="Share of eligible population covered during year 3 of vaccine introduction" | D="Using the average estimates across all countries we support, see here"
    B:C  entered values: B=0.52, C=0.52  fmt 0%
[11] A="Share of eligible population covered during year 4 of vaccine introduction" | D="Using the average estimates across all countries we support, see here"
    B:C  entered values: B=0.57, C=0.57  fmt 0%
[12] A="Share of population under 5 covered by malaria vaccines" | D="This calculation assumes that (a) protection lasts 4 years and (b) all age groups (0-1 year, 1-2 years, ..4-5 years) are roughly of equal size."
    B:C  =sum(B8:B11)/4   <- as written in B12  fmt 0%
        values: B=0.4325, C=0.4325
[13] A="Population of children under 10 years of age, Uganda" | D="GBD 2019. We use Uganda to get the ratio (population under 5) to (total population), but we expect this to be very similar for other countries we fund."
    B  =SUMIFS('Population data'!L:L,'Population data'!B:B,"Uganda",'Population data'!F:F,"<10",'Population data'!D:D,"Both")+SUMIFS('Population data'!L:L,'Population data'!B:B,"Uganda",'Population data'!F:F,"<1 year",'Population data'!D:D,"Both")   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=13404105.51
    C  =19835705.25-5922845.24   <- as written in C13  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=13912860.01
[14] A="Total population, Uganda" | D="GBD 2019"
    B  =SUMIFS('Population data'!L:L,'Population data'!B:B,"Uganda",'Population data'!D:D,"Both")   <- as written in B14  fmt #,##0
        values: B=41117856.24
    C  entered values: C=43315053  fmt #,##0
[15] A="Estimated population coverage" | D="calc"
    B:C  =B12*B13/B14   <- as written in B15  fmt 0.0%
        values: B=0.1409916801, C=0.1389196489
[17] A="Comparing malaria vaccines to Cisse et al 2016"
[18] A="Population coverage, malaria vaccines, relative to SMC population coverage in Cisse et al 2016" | D="calc"
    B:C  =B15/B5   <- as written in B18  fmt 0%
        values: B=0.635816653, C=0.6286028194
[19] A="Effect size relative to Cisse et al. 2016 due to a lower proportion of the population covered" | D="Based on the heuristic that ~doubling the proportion of the population covered increases the indirect effects by ~3x, we assume that the indirect effects scale according to raising the proportion of the population covered to the power of log, base 2 (3). This builds on unpublished results of a modelling study shared with us by Professor Matthew Cairns, a researcher at London School of Hygiene and …"
    B:C  =B18^log(3,2)   <- as written in B19  fmt 0%
        values: B=0.4878523868, C=0.4791086758
[20] A="Adjustment to account for higher transmission rates in areas where we support malaria vaccines than Cisse et al. 2016" | D="See SMC indirect effects model here."
    B:C  entered values: B=0.65, C=0.65  fmt 0%
[21] A="Effect size relative to Cisse et al. 2016" | D="calc"
    B:C  =B20*B19   <- as written in B21  fmt 0%
        values: B=0.3171040514, C=0.3114206392
[22] A="Overall adjustment for differences in program coverage and transmission intensity" | D="calc"
    B:C  =B21-1   <- as written in B22  fmt 0%
        values: B=-0.6828959486, C=-0.6885793608
```
