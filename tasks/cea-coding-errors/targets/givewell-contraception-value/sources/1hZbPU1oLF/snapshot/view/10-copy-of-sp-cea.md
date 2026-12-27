# Copy of SP CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Source" [note] | D="Notes"
[2] A="Hypothetical cohort of women who begin using Sayana Press" | C="Arbitrary assumption, does not affect results"
    B  entered values: B=10000
[3] A="Total cost of injectable contraceptives per person, per year" | C="Singh and Darroch 2012, Pg 12, Table 3" | D="Injectible annualised cost for Africa, " †We assumed users need an annual average of four three-month injections, 13 one-month injections, 14 pill cycles or 77 condoms. ‡Supplies include gloves, antiseptic, local anaesthesia, syringes, sutures and dressings. §Labor (community health worker, nurse/midwife, general physician, obstetrician) costs include counseling on family planning, STI/HIV prevent…"
    B  entered values: B=9.14  fmt "$"#,##0.00
[4] A="Total cost for hypothetical cohort for one year" | C="Calculation"
    B  =B2*B3   <- as written in B4  fmt "$"#,##0
        values: B=91400
[6] A="% of doses administered to new users of family planning" | C="See "Proportion of doses adminstered to new users" sheet" | D="Weighted average of doses of Sayana Press adminstered to new users of family plannng in pilot programs. We wish to estimate the number of women who get access to Sayana Press through the programs and would not have used modern contraception otherwise. "New users" is an imperfect proxy for this number; it appears plausible to us that it might be a significant overestimate (if, for example, the prog…"
    B  =sumproduct(B28:B31,C28:C31)/sum(C28:C31)   <- as written in B6  fmt 0%
        values: B=0.2832468967
[7] A="Cost per person-year of coverage, new users only" | C="Calculation"
    B  =B4/(B2*B6)   <- as written in B7  fmt "$"#,##0
        values: B=32.26866775
[9] A="Unintended pregnancies per 1,000 women aged 15-44 per year, Africa, 2012" | C="Sedgh, Singh, and Hussain 2014, Pg 307, Table 2"
    B  entered values: B=80
[10] A="% of these pregnancies among women who do not use modern contraception" | C="Singh, Darroch, and Ashford 2014, Pg 13, Figure 2.4."
    B  entered values: B=0.81  fmt 0%
[11] A="Expected number of unintended pregnancies among new users of family planning in cohort after one year, in absence of Sayana Press" | C="Calculation"
    B  =B9*(B2/1000)*B10   <- as written in B11
        values: B=648
[12] A="Injectable Depo-provera contraceptive effectiveness with typical use" | C="Stover et al 2016, Pg 99, Table 6.1"
    B  entered values: B=0.93  fmt 0%
[13] A="Expected number of unintended pregnancies among new users of family planning in cohort after one year, with typical use of Sayana Press" | C="Calculation"
    B  =B11*(1-B12)   <- as written in B13  fmt 0
        values: B=45.36
[14] A="Unintended pregnancies averted" | C="Calculation"
    B  =B11-B13   <- as written in B14  fmt 0
        values: B=602.64
[15] A="Cost per unintended pregnancy averted" | C="Calculation"
    B  =B4/B14   <- as written in B15  fmt "$"#,##0
        values: B=151.6660029
[17] A="Cost per miscarriage averted" | C="Sedgh, Singh, and Hussain 2014, Pg 310, Table 4" | D="Calculated using the "Percentage distribution of unintended pregnancy outcome" for Africa"
    B  =B4/(0.14*B14)   <- as written in B17  fmt "$"#,##0
        values: B=1083.328592
[18] A="Cost per abortion averted" | C="Sedgh, Singh, and Hussain 2014, Pg 310, Table 4" | D="Calculated using the "Percentage distribution of unintended pregnancy outcome" for Africa"
    B  =B4/(0.33*B14)   <- as written in B18  fmt "$"#,##0
        values: B=459.5939482
[19] A="Cost per unwanted or mistimed birth averted" | C="Sedgh, Singh, and Hussain 2014, Pg 310, Table 4" | D="Calculated using the "Percentage distribution of unintended pregnancy outcome" for Africa"
    B  =B4/(0.53*B14)   <- as written in B19  fmt "$"#,##0
        values: B=286.1622697
[27] A="Country" | B="% of doses administered to new users of family planning" | C="Total number of doses administered" | D="Source"
[28] A="Senegal" | D="PATH Monitoring Sayana Press pilot introduction summary 2016, Pg 2, Figure 3"
    B  entered values: B=0.24  fmt 0%
    C  entered values: C=9027
[29] A="Burkina Faso" | D="PATH Monitoring Sayana Press pilot introduction summary 2016, Pg 2, Figure 3"
    B  entered values: B=0.25  fmt 0%
    C  entered values: C=194965
[30] A="Uganda" | D="PATH Monitoring Sayana Press pilot introduction summary 2016, Pg 2, Figure 3"
    B  entered values: B=0.29  fmt 0%
    C  entered values: C=130673
[31] A="Niger" | D="PATH Monitoring Sayana Press pilot introduction summary 2016, Pg 2, Figure 3"
    B  entered values: B=0.42  fmt 0%
    C  entered values: C=43801
```
