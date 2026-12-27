# Bettinger et al (2017)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Rough cost-effectiveness estimates using evidence of increased formal income in Bettinger et al (2017)" | B="Yellow cells are current best guesses" | D="Blue indicates a calculation" | G="Orange indicates value from "Parameters "" | I="White marks defult Inputs"
[3] A="Secondary school vouchers in Colombia" | B="Scenarios"
[4] E="Notes"
    B:D  =Parameters!B5   <- as written in B4
        values: B=Optimistic, C=Moderate, D=Pessimistic
[5] A="Costs to hypothetical charity that pays for the vouchers directly (in 2013 USD)"
[6] A="Aaverage annual value of the PACES scholarship" | E="Table 10 of Bettinger et al (2017), page 55."
    B:D  entered values: B=243.8, C=243.8, D=243.8
[7] A="Average fixed cost of administering scholarship program as proportion of marginal cost (annual school fees)"
    B:E  =Parameters!B21   <- as written in B7
        values: B=0.1, C=0.3, D=0.5, E=This is a subjective guess, and will dep…
[8] A="Proportion of lottery winners receiving scholarship in grade 6 (first year of program)" | E="Footnote 40 of Bettinger et al (2017), page 32. Note that it is not 100% clear if this is the proportion of scholarship winners, or the proportion of scholarship winners at private schools"
    B:D  =(0.953+0.933)/2   <- as written in B8  fmt 0.000
        values: B=0.943, C=0.943, D=0.943
[9] A="Proportion of lottery winners receiving scholarship in grade 7" | E="Footnote 40 of Bettinger et al (2017), page 32."
    B:D  =(0.736+0.698)/2   <- as written in B9  fmt 0.000
        values: B=0.717, C=0.717, D=0.717
[10] A="Proportion of lottery winners receiving scholarship in grade 8" | E="Footnote 40 of Bettinger et al (2017), page 32."
    B:D  =(0.519+0.463)/2   <- as written in B10  fmt 0.000
        values: B=0.491, C=0.491, D=0.491
[11] A="Proportion of lottery winners receiving scholarship in grade 9" | E="Footnote 40 of Bettinger et al (2017), page 32."
    B:D  =(0.415+0.374)/2   <- as written in B11  fmt 0.000
        values: B=0.3945, C=0.3945, D=0.3945
[12] A="Proportion of lottery winners receiving scholarship in grade 10" | E="Footnote 40 of Bettinger et al (2017), page 32."
    B:D  =(0.31+0.284)/2   <- as written in B12  fmt 0.000
        values: B=0.297, C=0.297, D=0.297
[13] A="Proportion of lottery winners receiving scholarship in grade 11 (last year of the program)" | E="Footnote 40 of Bettinger et al (2017), page 32."
    B:D  =(0.206+0.195)/2   <- as written in B13  fmt 0.000
        values: B=0.2005, C=0.2005, D=0.2005
[14] A="Total cost to charity of administering scholarship for 6 years (per lottery winner)" | E="Calculation. NB - this is a transfer to infra-marginal families - how to model this?"
    B:D  =sum(B8:B13)*B6*(1+B7)   <- as written in B14  fmt 0.00
        values: B=816.07174, C=964.44842, D=1112.8251
[16] A="Costs to participants (in 2013 USD)"
[17] A="Additional years of secondary education for lottery winners" | E="Bettinger, Kremer and Saavedra 2010, Pg. F211. Note that this is an estimate of increased schooling after 3 years of the scholarship rather than overall increased secondary attainment. Not reported in most recent paper."
    B:D  entered values: B=0, C=0.1, D=0.1
[18] A="Additional years of tertiary education for lottery winners" | E="Bettinger et al (2017), Table 2, page 44"
    B:D  entered values: B=0.064, C=0.064, D=0.064
[19] A="Proportion of lottery losers with total earnings information (appearing in SISBEN data)" | E="Bettinger et al (2017), Table 6, page 50. Note that SISBEN data focuses on less wealthy individuals."
    B:D  entered values: B=0.515, C=0.515, D=0.515
[21] A="NB - next 8 rows don't actually change calculations in terms of lost income due to delayed joining of labor market: we use ln(cons) and this is just a proportion of a year"
[22] A="Total average annual earnings in 2010 for those in SISBEN data" | E="Bettinger et al (2017), Table 7, page 51. These are upper and lower bounds on total earnings in 2010 with a midpoint for the moderate scenario"
    B,D  entered values: B=2000.2, D=2517.9
    C  =(2517.9+2000.2)/2   <- as written in C22
        values: C=2259.05
[23] A="Proportion of 2010 income foregone in additional years of schooling" | E="Moderate scenario: assume 3% wage growth for 7 years. On-time secondary completion was 2001, tertiary completion was 2005. Other scenarios are arbitrary guesses."
    B,D  entered values: B=0.7, D=0.9
    C  =1/(1.03)^7   <- as written in C23  fmt 0.000
        values: C=0.8130915113
[24] A="Foregone total earnings for those in SISBEN data (USD)" | E="Calculation"
    B:D  =B23*B22*(B18+B17)   <- as written in B24  fmt 0.00
        values: B=89.60896, C=301.2375581, D=371.64204
[26] A="Average formal sector annual earnings for those not in SISBEN data, 2008-2014" | E="Scholarship losers' mean annual earnings, Table 4, page 47. SISPRO data covers individuals who have worked in the formal sector at any time between 2008 and 2014 (80% of sample - Bettinger et al, 2017 - page 17)"
    B:D  entered values: B=2470.5, C=2470.5, D=2470.5
[27] A="Proportion of formal sector annual earnings for those not in SISBEN data"
    B:E  =Parameters!B22   <- as written in B27
        values: B=1, C=1.2, D=1.4, E=Guess. Accounts for the fact that roughl…
[28] A="Proportion of earnings coming from formal sector for those not in SISBEN data"
    B:E  =Parameters!B23   <- as written in B28
        values: B=0.75, C=0.6, D=0.46, E=Guess. Pessimistic scenario assumes earn…
[29] A="Proportion of 2008-2014 income foregone in additional years of schooling" | E="Moderate scenario: assume 3% wage growth for 8 years. On-time secondary completion was 2001, tertiary completion was 2005. Other scenarios are arbitrary guesses."
    B,D  entered values: B=0.7, D=0.9
    C  =1/(1.03)^8   <- as written in C29  fmt 0.000
        values: C=0.7894092343
[30] A="Foregone total earnings for those not in SISBEN data (USD)" | E="Calculation"
    B:D  =B26*B27*(1/B28)*B29*(B17+B18)   <- as written in B30  fmt 0.00
        values: B=147.5712, C=639.6772484, D=1109.791565
[32] A="Weighted average foregone earnings for additional years of schooling" | E="Calculation. Excludes in-kind costs of additional schooling and any reduction in earnings while in school."
    B:D  =B24*B19+B30*(1-B19)   <- as written in B32  fmt 0.00
        values: B=117.7206464, C=465.3808079, D=729.6445597
[34] A="Income benefits to participants (in 2013 USD)"
[35] A="Duration of long term benefits of education intervention (in years)"
    B:E  =Parameters!B7   <- as written in B35
        values: B=40, C=30, D=20, E=Median duration of benefits for dewormin…
[36] A="Discount rate"
    B:E  =Parameters!B6   <- as written in B36  fmt 0.00%
        values: B=0.025, C=0.025, D=0.025, E=GiveWell CEA, Nov 2016. Cell C6 of Param…
[38] A="Baseline total average earnings in 2010 for those in SISBEN data" | E="Bettinger et al (2017), Table 7, page 51"
    B:D  =B22   <- as written in B38
        values: B=2000.2, C=2259.05, D=2517.9
[39] A="Increase in earnings for lottery winners in SISBEN data" | E="Bettinger et al (2017), Table 7, page 51. Upper bound, midpoint, zero."
    B,D  entered values: B=365.8, D=0
    C  =(-139.6+365.8)/2   <- as written in C39
        values: C=113.1
[40] A="Percentage increase in total earnings resulting from vouchers" | E="Calculation"
    B:D  =B39/B38   <- as written in B40  fmt 0.00%
        values: B=0.1828817118, C=0.05006529293, D=0
[41] A="Decrease in ln(consumption) in first year (additional schooling)" | E="Assume the first period is made up of additional schooling and therefore a loss of earnings"
    B:D  =ln(B22*B23-B24)-ln(B22*B23)   <- as written in B41  fmt 0.000
        values: B=-0.0661398025, C=-0.1791266659, D=-0.1791266659
[42] A="Increase in ln(consumption) for all subsequent years" | E="Calculation"
    B:D  =ln(B38+B39)-ln(B38)   <- as written in B42  fmt 0.000
        values: B=0.16795359, C=0.04885234598, D=0
[43] A="PDV of total changes to ln(consumption) for those in SISBEN data" | E="Calculation"
    B:D  =B41 + B42*(1-(1/(1+B$36))^(B$35+1))/(1-(1/(1+B$36))) - B42   <- as written in B43  fmt 0.000
        values: B=4.149961386, C=0.8433672293, D=-0.1791266659
[45] A="Baseline average formal sector earnings for those not in SISBEN data, 2008-2014" | E="Scale up formal sector earnings in SISPRO data to account for the bottom 3/8s of individuals being included in SISBEN data"
    B:D  =B26*B27   <- as written in B45  fmt 0.0
        values: B=2470.5, C=2964.6, D=3458.7
[46] A="Baseline average informal sector earnings for those not in SISBEN data, 2008-2014" | E="Proportion of total earnings that are earned in the formal sector by those not in the SISBEN data"
    B:D  =B45/B28-B45   <- as written in B46  fmt 0.0
        values: B=823.5, C=1976.4, D=4060.213043
[47] A="Baseline total average annual earnings for those not in SISBEN data, 2008-2014"
    B:D  =B45+B46   <- as written in B47  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=3294, C=4941, D=7518.913043
    E  =E26   <- as written in E47  (pattern 2 of 2 in this row)
        values: E=Scholarship losers' mean annual earnings…
[48] A="Increase in formal earnings for lottery winners" | E="Bettinger et al (2017), Table 4, page 47"
    B:D  entered values: B=196, C=196, D=196
[49] A="Percentage increase in formal sector earnings resulting from vouchers" | E="Calculation"
    B:D  =B48/B26   <- as written in B49  fmt 0.00%
        values: B=0.07933616677, C=0.07933616677, D=0.07933616677
[50] A="Percentage increase in informal sector earnings for those not in SISBEN data" | E="Calculation"
    B  =B49   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.07933616677
    C  =C40   <- as written in C50  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.05006529293
    D  entered values: D=0
[51] A="Overall percentage increase in total income for those not in SISBEN data" | E="Calculation"
    B:D  =(B49*B45+B50*B46)/B47   <- as written in B51  fmt 0.00%
        values: B=0.07933616677, C=0.06762781723, D=0.03649463671
[52] A="Decrease in ln(consumption) in first year (additional schooling)" | E="Calculation. Note that I assume that you just lose a proportion of your first year working, based on additional attainment"
    B:D  =ln(1-B17-B18)-ln(1)   <- as written in B52  fmt 0.000
        values: B=-0.0661398025, C=-0.1791266659, D=-0.1791266659
[53] A="Increase in ln(consumption) for all subsequent years" | E="Calculation"
    B:D  =ln(1+B51)-ln(1)   <- as written in B53  fmt 0.000
        values: B=0.07634619175, C=0.06543919407, D=0.03584447846
[54] A="PDV of total changes to ln(consumption) for those not in SISBEN data" | E="Calculation"
    B:D  =B52 + B53*(1-(1/(1+B$36))^(B$35+1))/(1-(1/(1+B$36))) - B53   <- as written in B54  fmt 0.000
        values: B=1.850361475, C=1.190534813, D=0.3796587259
[56] A="Weighted average of PDV of total increases to ln(consumption)" | E="Calculation"
    B:D  =B43*B19+B54*(1-B19)   <- as written in B56  fmt 0.00
        values: B=3.034655429, C=1.011743507, D=0.0918842491
[57] A="Proportional discounted lifetime increase in consumption per USD of charity costs" | E="Calculation"
    B:D  =B56/B14   <- as written in B57  fmt 0.00000
        values: B=0.003718613549, C=0.001049038483, D=8.256845492e-05
[58] A="Replicability adjustment"
    B:E  =Parameters!B24   <- as written in B58  fmt 0.00
        values: B=0.8, C=0.7, D=0.6, E=Replicability likely lower than DDK, bec…
[59] A="External validity adjustment"
    B:E  =Parameters!B25   <- as written in B59  fmt 0.00
        values: B=1.2, C=1, D=0.8, E=Setting not typical for where we might f…
[60] A="Adjusted proportional discounted lifetime increase in consumption per USD of charity costs" | E="Calculation"
    B:D  =B57*B58*B59   <- as written in B60  fmt 0.00000
        values: B=0.003569869007, C=0.0007343269381, D=3.963285836e-05
[61] A="Overall cost-effectiveness relative to GiveDirectly standard cash transfer program (consumption effects only)" | E="Calculation, using CEA, Nov 2016. Proportional increase in consumption per dollar = 0.26%"
    B:D  =B60/0.0026   <- as written in B61  fmt 0.00
        values: B=1.373026541, C=0.2824334377, D=0.01524340706
[64] A="Non-pecuniary benefits of the voucher program"
[65] A="Proportion of females who do not have child as a teen as result of scholarship" | E="Bettinger et al (2017), Table 9, page 53. Upper bound, lower bound and midpoint"
    B,D  entered values: B=0.074, D=0.065
    C  =(B65+D65)/2   <- as written in C65
        values: C=0.0695
[66] A="Proportion of participants that are female" | E="Bettinger et al (2017), Table 1, page 43"
    B:D  =1-0.501   <- as written in B66  fmt 0.000
        values: B=0.499, C=0.499, D=0.499
[67] A="Reduction in proportion of participants that are women with teen pregnancies" | E="Calculation"
    B:D  =B65*B66   <- as written in B67  fmt 0.000
        values: B=0.036926, C=0.0346805, D=0.032435
[68] A="Cost per reduced teen birth" | E="Calculation. Note that there is no reduction in overall fertility."
    B:D  =B14/B67   <- as written in B68  fmt #,##0.00
        values: B=22100.19336, C=27809.53043, D=34309.39109
[70] A="Comparing value created by pecuniary and non-pecuniary effects"
[71] A="Increase in ln(consumption) resulting from doubling of consumption" | E="Calculation"
    B:D  =ln(2)-ln(1)   <- as written in B71  fmt 0.000
        values: B=0.6931471806, C=0.6931471806, D=0.6931471806
[72]
    A:E  =Parameters!A26   <- as written in A72
        values: A=Value assigned to avoiding a case of tee…, B=6, C=3, D=1, E=A value of 2 means you are indifferent b…
[73] A="Value of consumption gains achieved per participant, relative to doubling consumption for a year" | E="Calculation"
    B:D  =B56/B71   <- as written in B73  fmt 0.00
        values: B=4.378082339, C=1.459637341, D=0.1325609505
[74] A="Value of decreased teen fertility achieved per participant, relative to doubling consumption for a year" | E="Calculation"
    B:D  =B72*B67   <- as written in B74  fmt 0.000
        values: B=0.221556, C=0.1040415, D=0.032435
[75] A="Proportion of total value created that comes from non-pecuniary effects" | E="Calculation"
    B:D  =B74/(B74+B73)   <- as written in B75  fmt 0.00%
        values: B=0.0481681349, C=0.0665363611, D=0.1965805821
[77] A="Overall cost-effectiveness relative to GiveDirectly standard cash transfer program (inc non-pecuniary effects)" | E="Calculation. Scales up estimate in row 41 to account for non-pecuniary effects"
    B:D  =B61*(1+B74/B73)   <- as written in B77  fmt 0.00
        values: B=1.442509535, C=0.3025650127, D=0.01897316236
```
