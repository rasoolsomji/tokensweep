# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter" | B="Value" | C="Source"
[4] A="Cost per year" | C="This is a very rough estimate and may be an underestimate since it includes only bilateral funding. Also note that the data is from 2014. "FP2020 is an outcome of the 2012 London Summit on Family Planning where more than 20 governments made commitments to address the policy, financing, delivery and socio-cultural barriers to women accessing contraceptive information, services and supplies and dono…"
    B  =1400000000-(1400000000/1.32)   <- as written in B4  fmt "$"#,##0
        values: B=339393939.4
[5] A="Number of years to FP2020 midline" | C="http://progress.familyplanning2020.org/page/pace-of-progress/introduction1"
    B  entered values: B=4
[6] A="Total cost to FP2020 midline" | C="Calculation"
    B  =B4*B5   <- as written in B6  fmt "$"#,##0
        values: B=1357575758
[9] A="Number of new contraceptive users at FP2020 midline" | C="http://progress.familyplanning2020.org/page/pace-of-progress/introduction1"
    B  entered values: B=30200000  fmt #,##0
[10] A="Increase in number new users relative to historical trend" | C="http://progress.familyplanning2020.org/page/pace-of-progress/introduction1"
    B  =30200000-24000000   <- as written in B10  fmt #,##0
        values: B=6200000
[12] A="Sum of new user-years over course of the program" | C="http://progress.familyplanning2020.org/page/pace-of-progress/introduction1"
    B  =1000000*((30.2-24)+(21.5-18)+(14.5-12)+(7.4-6))   <- as written in B12  fmt #,##0
        values: B=13600000
[14] A="Cost per new user relative to trend, using one year of costs and most recent number of new users relative to trend" | C="Calculation"
    B  =B4/B10   <- as written in B14  fmt "$"#,##0
        values: B=54.74095797
[15] A="Cost per new user relative to trend, sum of total costs and new user-years" | C="Calculation"
    B  =B6/B12   <- as written in B15  fmt "$"#,##0
        values: B=99.82174688
[16] A="Cost per new user relative to trend, average of above" | C="Calculation"
    B  =AVERAGE(B14,B15)   <- as written in B16  fmt "$"#,##0
        values: B=77.28135242
[18] A="Cost per couple-year of protection" | C="Assumes that cost per new user under FP2020 is same as cost per one couple-year of protection"
    B  =B16   <- as written in B18  fmt "$"#,##0
        values: B=77.28135242
[20] A="Value assigned to averting the death of an under-5 — AMF" | C="Moral weight assumption; took my value"
    B  entered values: B=10
[21] A="Value assigned to one couple-year of contraceptive protection" | C="Moral weight assumption; took something in middle of staff values (relative to death of an under 5)"
    B  entered values: B=0.25
[23] A="Couple-years of protection per $10K donated" | C="Calculation"
    B  =10000/B18   <- as written in B23  fmt #,##0
        values: B=129.3973214
[24] A="Total units of value per $10,000 donated" | C="Calculation"
    B  =B23*B21   <- as written in B24  fmt 0.0
        values: B=32.34933036
[26] A="Family planning, cost per under-5 life saved equivalent" | C="Calculation"
    B  =10000/(B24/B20)   <- as written in B26  fmt "$"#,##0.00
        values: B=3091.254097
[27] A="Family planning is X times more cost-effective than GD" | C="Calculation"
    B  =B29/B26   <- as written in B27  fmt 0.00
        values: B=2.911439732
[29] A="GiveDirectly, cost per under-5 life saved equivalent" | C="Rough figure taken from main CEA; my value"
    B  entered values: B=9000  fmt "$"#,##0
[30] A="AMF, cost per under-5 life saved equivalent" | C="Rough figure taken from main CEA; my value"
    B  entered values: B=3000  fmt "$"#,##0
[34] A="Effects on education" | C=""Studying Colombia, Miller (2010) reports that the presence of a local family planning program early in women’s reproductive years is associated with a 1% increase in educational attainment (0.05 years of schooling) and a 4-7% increase in the likelihood formal sector employment (1-2 percentage points).32 Using simulations, Angeles and coauthors (2005b) report larger effects on educational attainme…"
[37] A="Links to potentially relevant other CEAs:"
[38] A="http://www.clintonhealthaccess.org/content/uploads/2016/03/CHAI-FP-Market-Report.pdf"
[39] A="https://www.researchgate.net/figure/266573581_fig4_FIGURE-4-Cost-Per-Couple-Year-of-Protection-CYP-at-Different-Levels-of-DMPA"
[45] A="mCPR, 2012" | C=""Today there are an estimated 894 million women age 15–49 in FP2020 countries, 61.5 million more than there were in 2012. Of these, more than 300 million are using a modern method of contraception, which amounts to 30.2 million additional women and girls who are using modern contraception." http://progress.familyplanning2020.org/page/measurement/additional-users-mcpr-indicator-1-2. For some more p…"
    B  =270000000/(894000000-61500000)   <- as written in B45  fmt 0.00%
        values: B=0.3243243243
[46] A="mCPR, 2016" | C=""Today there are an estimated 894 million women age 15–49 in FP2020 countries, 61.5 million more than there were in 2012. Of these, more than 300 million are using a modern method of contraception, which amounts to 30.2 million additional women and girls who are using modern contraception." http://progress.familyplanning2020.org/page/measurement/additional-users-mcpr-indicator-1-2. For some more p…"
    B  =300200000/894000000   <- as written in B46  fmt 0.00%
        values: B=0.3357941834
```
