# Income effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Percentage increase in income per year of modern contraception" | C="Source"
[2] A="Matlab study (Barham et al., 2020)" | C="Calculation"
    B  entered values: B=0  fmt 0.00%
[3] A="Miller, 2010 assuming family planning program increased modern contraception by 17%" | C="Calculation"
    B  =B37   <- as written in B3  fmt 0.00%
        values: B=0.002257709146
[4] A="Miller, 2010 assuming same ratio of pregnancy outcomes as in our model" | C="Calculation"
    B  =B43   <- as written in B4  fmt 0.00%
        values: B=0.0005516713764
[5] A="Angeles et al, 2005 assuming same ratio of pregnancy outcomes as in our model" | C="Calculation"
    B  =B50   <- as written in B5  fmt 0.00%
        values: B=0.003790047299
[6] A="Best guess" | C="Calculation"
    B  =GEOMEAN(B3:B5)   <- as written in B6  fmt 0.00%
        values: B=0.001677507064
[8] A="Parameters"
[9] A="Effects of schooling on income (Psacharapoulos and Patrino 2018)"
[10] A="Effect of years of schooling on income (Mincerian; unadjusted)" | C="Source: Psacharopoulos and Patrino (2018) Table 2"
    B  =9.3%   <- as written in B10  fmt 0%
        values: B=0.093
[11] A="Adjustment for confounding" | C="GiveWell guesstimate. Downwards adjustment due to Psacharopoulos and Patrino (2018) relying on observational data"
    B  entered values: B=0.5
[12] A="Effect of years of schooling on income (Mincerian; adjusted)" | C="Calculation"
    B  =B10*B11   <- as written in B12  fmt 0%
        values: B=0.0465
[14] A="Effects of schooling on income (Bettinger et al., 2017)"
[15] A="Effect of years of schooling on income on secondary school vouchers (Bettinger et al., 2017; unadjusted)" | C="Source: Bettinger et al., 2017. pg. 1: "Social security data suggests that twenty years after the scholarship lottery, average annual formal earnings for lottery winners near age 33 are 8 percent greater than those for losers""
    B  entered values: B=0.08  fmt 0%
[16] A="Replicability adjustment (for Bettinger et al 2017)" | C="Source: Education intervention CEA"
    B  entered values: B=0.7
[17] A="External validity adjustment" | C="GiveWell guesstimate. We make a downwards adjustment to account for the study ocuntries being higher-income than the countries with most need for family planning program (primarily low-income countries in sub-Saharan Africa)."
    B  =0.9   <- as written in B17  fmt #,##0.0
        values: B=0.9
[18] A="Effect of years of schooling on income on secondary school vouchers (Bettinger et al., 2017; adjusted)" | C="Calculation"
    B  =B15*B16*B17   <- as written in B18  fmt 0%
        values: B=0.0504
[20] A="Effects of schooling on income (Dupas, Duflo, and Kremer 2024)"
[21] A="Effect of years of schooling on income on secondary schools scholarships for women (Dupas, Duflo, and Kremer, 2024; unadjusted)" | C="Source: Dupas, Duflo, and Kremer 2024 Pg. 1: "Earnings gains of around 24% arise in 2020 and grow to 30% in 2023 for female scholarship recipients" We take an average of these two figures for our analysis."
    B  =(0.24+0.3)/2   <- as written in B21  fmt 0%
        values: B=0.27
[22] A="Effect of years of schooling on income on secondary schools scholarships for men (Dupas, Duflo, and Kremer, 2024)" | C="Source: Dupas, Duflo, and Kremer 2024 Table 5; Column 8. We divide the treatment effect for men by the comparison mean"
    B  =96.228/4494.203   <- as written in B22  fmt 0%
        values: B=0.02141158288
[23] A="Replicability adjustment (for Dupas, Duflo, and Kremer 2024)" | C="Source: Secondary School Vouchers BOTEC. See 'Internal validity' row."
    B  entered values: B=1
[24] A="External validity adjustment" | C="Source: Secondary School Vouchers BOTEC. We've combined the 'External validity' and 'Adjustment for negative spillovers to non-recipients' adjustments"
    B  =0.9*0.7   <- as written in B24
        values: B=0.63
[25] A="Effect of years of schooling on income on secondary schools scholarships for women (Dupas, Duflo, and Kremer, 2024; adjusted)" | C="Calculation"
    B  =B21*B23*B24   <- as written in B25  fmt 0%
        values: B=0.1701
[26] A="Effect of years of schooling on income on secondary schools scholarships for men (Dupas, Duflo, and Kremer, 2024; adjusted)" | C="Calculation"
    B  =B22*B23*B24   <- as written in B26  fmt 0%
        values: B=0.01348929721
[28] A="Mean effect implied by the studies above"
[29] A="Estimate of effect of years of schooling on income for women" | C="Geometric mean of three estimates"
    B  =geomean(B12,B18,B25)   <- as written in B29  fmt 0%
        values: B=0.07359742183
[30] A="Estimate of effect of years of schooling on income for men" | C="Geometric mean of three estimates"
    B  =geomean(B26,B18,B12)   <- as written in B30  fmt 0%
        values: B=0.03161968975
[32] A="Effects of modern contraception on schooling, and income (Miller. 2010)" [note]
[33] A="Effect of program on modern contraception" | C="Source: Miller 2010. We assume that half of the change in contraceptive prevalence was due to PROFAMILIA: "The contraceptive prevalence among married Colombian women of reproductive age rose from a negligible rate in 1964 to 19% in 1969, 34% in 1976, and 53% in 1986." Miller, 2010; pg, 713 We calculate the effects from 1964 to 1986"
    B  =(0.53-0.19)/2   <- as written in B33
        values: B=0.17
[34] A="Effect of program on years of schooling" | C="Source: Miller, 2010 Table 5. We use the average effect from exposure to a program from 15-19, 20-24, 25-29, and 30-34 since these are the ages when the program had an effect on fertility."
    B  =(0.0491+0.0252+0.0174+0.0126)/4   <- as written in B34  fmt 0.000
        values: B=0.026075
[35] A="Years of modern contraception" | C="GiveWell guesstimate"
    B  entered values: B=5
[36] A="Effect on schooling per year of modern contraception" | C="Calculation"
    B  =B34/(B33*B35)   <- as written in B36  fmt #,##0.000
        values: B=0.03067647059
[37] A="Effect on income per year of modern contraception" | C="Calculation"
    B  =B36*B29   <- as written in B37  fmt 0.00%
        values: B=0.002257709146
[39] A="Effects of modern contraception on income, considering reduced fertility (Miller. 2010)" [note]
[40] A="Effect of program on lifetime fertility" | C="Source: Miller, 2010 Table 3 and Table 1. We use the average effect from exposure to a program from 15-19, 20-24, 25-29, and 30-34 since these are the ages when the program had an effect on fertility. We multiply this implied % effect on births from Table 3 by the children ever born estimate in Table 1 for the 1993 census."
    B  =((0.0563+0.0418+0.0326+0.0216)/4)*4.49   <- as written in B40  fmt 0.00
        values: B=0.17095675
[41] A="Effect on income per reduction in number of children" | C="Calculation"
    B  =(B34*B29)/B40   <- as written in B41  fmt 0%
        values: B=0.01122537001
[42] A="Number of children per year of modern contraception" | C="Calculation"
    B  =Model!B4*Model!B8*Model!B9   <- as written in B42  fmt 0.00
        values: B=0.04914505053
[43] A="Effect on income per year of modern contraception" | C="Calculation"
    B  =B41*B42   <- as written in B43  fmt 0.00%
        values: B=0.0005516713764
[45] A="Effect of modern contraception on income (Angeles et al., 2005)"
[46] A="Effect of program on lifetime fertility" | C="Source: Angeles et al., 2005 Table 6. We average the effect of family planning programs on class size for small and large classes."
    B  =AVERAGE(0.895,0.902)   <- as written in B46  fmt 0.0
        values: B=0.8985
[47] A="Effect of program on years of schooling" | C="Source: Angeles et al., 2005 Table 8. We average the effects of complete family planning facilities versus no family planning facilities with poor schools in 1970 and good schools in 1993."
    B  =AVERAGE(0.953,0.93)   <- as written in B47  fmt 0.0
        values: B=0.9415
[48] A="Effect of income per reduction in number of children" | C="Calculation"
    B  =(B47*B29)/B46   <- as written in B48  fmt 0%
        values: B=0.07711961342
[49] A="Number of children per year of modern contraception" | C="Calculation"
    B  =Model!B4*Model!B8*Model!B9   <- as written in B49  fmt 0.00
        values: B=0.04914505053
[50] A="Effect on income per year of modern contraception" | C="Calculation"
    B  =B48*B49   <- as written in B50  fmt 0.00%
        values: B=0.003790047299
[52] A="Effects of modern contraception on per capita consumption (Matlab study Barham et al, 2021)" | C=""The lack of economic differentials is also somewhat surprising. An earlier study based on MHSS1 data found that wages for employed women were higher in 1996 among women who lived in the treatment area, but rates of employment were lower (18). Our analysis is based on the ITT design described above and uses total earnings across all economic activities." pg. 5 of Barham et al 2020"
[53] A="Effect on per capita consumption" | C="Source: Barham et al 2021 SI_Table_4: Finds insignificant effects on per capita consumption and negative effects log consumption from MHSS1 (in 1996) and MHSS2 (in 2014). We round these down to 0 because we think it is unlikely that there were negative effects on consumption due to the family planning program."
    B  entered values: B=0  fmt 0.00
```
