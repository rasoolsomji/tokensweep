# Population treated

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Proportion of children who were from different age groups in Cisse et al. 2016"
[2] C="Year 1" | D="Year 2" | E="Year 3" | L="Notes" | M="Source"
[3] A="Proportion of children targeted for treatment aged 3-59 months" | L="As a simplification, we assume there are an equal number of people aged 3-months to 59-months, and 59-months to 10 years. Cisse et al. 2016 does not report what proportion of children were in each age group"
    C:E  entered values: C=1, D=0.5, E=0.5  fmt 0%
[4] A="Proportion of children targeted for treatment aged 59 months to 10 years" | L=""In the first year of implementation, SMC was delivered to children aged 3–59 months; the age range was then extended for the latter two years of the study to include children up to 10 years of age." Cisse et al. 2016" | M="http://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1002175#pmed-1002175-g003"
    D:E  entered values: D=0.5, E=0.5  fmt 0%
[6] A="Number of children treated" | L=""SMC implementation started in September 2008 in Zone 1, treating about 14,000 children aged 3–59 months each month (mid-September, mid-October, and mid-November). About 90,000 children under ten years of age were treated in 2009, and about 160,000 were treated in 2010." Cisse et al. 2016" | M="http://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1002175#pmed-1002175-g003"
    C:E  entered values: C=14000, D=90000, E=160000
    F  =sum(D6:E6)   <- as written in F6
        values: F=250000
[7] A="Proportion of treated population"
    C:E  =C6/sum($C$6:$E$6)   <- as written in C7  fmt 0.00%
        values: C=0.05303030303, D=0.3409090909, E=0.6060606061
[9] F="Total"
[10] A="Proportion of children targeted for treatment aged 3-59 months"
    C:E  =C7*C3   <- as written in C10  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.05303030303, D=0.1704545455, E=0.303030303
    F  =sum(C10:E10)   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.5265151515
[11] A="Proportion of children targeted for treatment aged 59 months to 10 years"
    C:E  =C7*C4   <- as written in C11  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0, D=0.1704545455, E=0.303030303
    F  =sum(C11:E11)   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.4734848485
[13] A="Cisse et al. 2016" | B="http://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1002175#pmed-1002175-g003"
[15] A="Proportion of 6-7 year olds who received SMC in ACCESS-SMC programs"
[17] A="2016 ACCESS-SMC coverage survey results"
[18] A="Based on coverage reported as "maximum of card or recall.""
[20] A="Country" | B="Received 0 SMC cycles" | C="Received 1 SMC cycle" | D="Received 2 SMC cycles" | E="Received 3 SMC cycles" | F="Received 4 SMC cycles" | G="Children 6-7yrs old who received SMC at least once" | H="Card available" [note]
[21] A="Burkina Faso" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B:F  entered values: B=0.007, C=0.007, D=0.023, E=0.051, F=0.912  fmt 0.0%
    G  entered values: G=0.81  fmt 0%
    H  =94.1%*71.4%   <- as written in H21  fmt 0%
        values: H=0.671874
[22] A="Chad" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B:F  entered values: B=0.105, C=0.227, D=0.282, E=0.233, F=0.152  fmt 0.0%
    G  entered values: G=0.57  fmt 0%
    H  =73.2%*59.7%   <- as written in H22  fmt 0%
        values: H=0.437004
[23] A="Guinea" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B:F  entered values: B=0.033, C=0.032, D=0.11, E=0.095, F=0.73  fmt 0.0%
    G  entered values: G=0.79  fmt 0%
    H  =93.9%*42.6%   <- as written in H23  fmt 0%
        values: H=0.400014
[24] A="Mali" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B:F  entered values: B=0.086, C=0.05, D=0.096, E=0.199, F=0.569  fmt 0.0%
    G  entered values: G=0.53  fmt 0%
    H  =77.9%*33.2%   <- as written in H24  fmt 0%
        values: H=0.258628
[25] A="Niger" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B  =average(2.5%,11%,6.2%,13.4%)   <- as written in B25  (pattern 1 of 7 in this row)  fmt 0.0%
        values: B=0.08275
    C  =average(3%,4.9%,4.8%,10%)   <- as written in C25  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=0.05675
    D  =average(11.3%,12.9%,14.3%,21%)   <- as written in D25  (pattern 3 of 7 in this row)  fmt 0.0%
        values: D=0.14875
    E  =average(19%,24.2%,22.5%,25.1%)   <- as written in E25  (pattern 4 of 7 in this row)  fmt 0.0%
        values: E=0.227
    F  =average(64.2%,47%,52.1%,30.5%)   <- as written in F25  (pattern 5 of 7 in this row)  fmt 0.0%
        values: F=0.4845
    G  =average(80%,26%,41%,25%)   <- as written in G25  (pattern 6 of 7 in this row)  fmt 0%
        values: G=0.43
    H  =average(95.9%*71.1%,86.6%*44.1%,83%*37.1%,80.4%*23.4%)   <- as written in H25  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.38995525
[26] A="Nigeria" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B:G  entered values: B=0.104, C=0.188, D=0.207, E=0.203, F=0.298, G=0.628  fmt 0.0%
    H  =62%*66.7%   <- as written in H26  fmt 0%
        values: H=0.41354
[27] A="The Gambia" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B:F  entered values: B=0.194, C=0.061, D=0.104, E=0.208, F=0.433  fmt 0.0%
    G  entered values: G=0.15  fmt 0%
    H  =75.1%*66.1%   <- as written in H27  fmt 0%
        values: H=0.496411
[29] A="Average (weighted by population targeted in each country)" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B:H  entered values: B=0.07, C=0.09, D=0.13, E=0.17, F=0.53, G=0.61, H=0.43  fmt 0%
[31] A="Equivalent 4-cycles of person-months of coverage for 3-month-59 months old" | L="https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU/edit#gid=1104629736"
    B  entered values: B=4562470  fmt #,##0
[33] A="Coverage in 6-7 year olds relative to coverage in 3-month-59 year olds" | L="Calc"
    B  =G29/(1-B29)   <- as written in B33  fmt 0%
        values: B=0.6559139785
[34] A="Proportion of children treated who are 6-7 years old" | L="Calc"
    B  =B33*2/7   <- as written in B34  fmt 0.0%
        values: B=0.1874039939
[36] A="Proportion of population covered in ACCESS-SMC relative to Cisse et al. 2016" | L="Calc"
    B  =F10*(1+B34)   <- as written in B36  fmt 0%
        values: B=0.6251861937
```
