# 3. Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cost parameters"
[2] A="Timings" | B="• In general, we expect it to take around three (two-five) years from charity inception to the start of implementation. We base this on Tan's report (2023) and our experience with charities."
[3] A="Cost of lobbying" | B="• We usually consider charity fixed costs of around USD ~200,000, to account for some basic operational necessities and a few key staff, including co-founders. • We believe these inputs are sufficently reprensentative of the costs of initial lobbying (i.e., a three FTE team, or so)."
[4] A="Additional Upfront costs" | B="• Our research suggested there may be a need for upfront research studies. We could not find any estimates online,so used some sources for individual testing and a ChatGPT structured speculative costing excercise. See below. • So, USD 25 (12-37) per person. We expect a study of around 1000 people"
[5] A="Cost of implementation" | B="• Costing from WHO choice model, see below. • "Costs for each intervention are developed using an ingredient based economic costing methodology.Costs are expressed in international dollars (I$) to ensure comparability across countries and country income groups. Costs are calculated over a 100-year time frame and discounted at 3% per year.""
[7] A="Costings from WHO-CHOICE model (source)"
[8] B="Low-income" | E="Lower-middle-income" | H="Upper-middle-income"
[9] A="Intevention" | B="Banded cost-effectiveness ratio" | C="Health impact per year (HLY gained per 1 million)" | D="Economic cost per year (I$ in millions per 1 million)" | E="Banded cost-effectiveness ratio" | F="Health impact per year (HLY gained per 1 million)" | G="Economic cost per year (I$ in millions per 1 million)" | H="Banded cost-effectiveness ratio" | I="Health impact per year (HLY gained per 1 million)" | J="Economic cost per year (I$ in millions per 1 million)"
[10] A="Taxation on sugar-sweetened beverages as part of fiscal policies for healthy diets" | B="100 - 500" | D="<0.01" | E="100 - 500" | G="<0.01" | H="100 - 500" | J="<0.01"
    C,F,I  entered values: C=7, F=12, I=41
[11] A="Reformulation policies for healthier food and beverage products (e.g. elimination of trans-fatty acids and/or reduction of saturated fatsfree sugars and/or sodium)" | B="<100" | E="<100" | H="<100"
    C,F,I  entered values: C=2449, F=4038, I=4704  fmt #,##0
    D,G,J  entered values: D=0.01, G=0.02, J=0.06
[12] A="Front-of-pack labelling as part of comprehensive nutrition labelling policies for facilitating consumers’ understanding and choice of food for healthy diets" | B="<100" | D="<0.01" | E="<100" | H="<100"
    C,F,I  entered values: C=4042, F=7441, I=9069  fmt #,##0
    G,J  entered values: G=0.01, J=0.02
[13] A="Public food procurement and service policies for healthy diets (e.g. to reduce the intake of free sugars sodium unhealthy fats and to increase the consumption of legumes, wholegrains, fruits and vegetables))" | B="<100" | E="<100" | H="<100"
    C:D,F:G,I:J  entered values: C=449, D=0.01, F=472, G=0.02, I=441, J=0.04
[16] A="Cost of research 24 hour sodium excretion test, 1500 people"
[17] A="Estimate Source" | B="Estimate" | C="Weight Given" | D="Description."
[18] A="Chat GPT costing excercise" | D="Certainly. Conducting a 24-hour urine sodium excretion study involves several components that contribute to the total cost. Let's break it down step by step: 1. Participant Recruitment: Finding and enrolling suitable participants can come at a cost, especially if incentives are provided for participation. $5 per participant (as an incentive) x 1,500 = $7500 2. Collection Containers: You'd need to …"
    B:C  entered values: B=103.333, C=10
[19] A="Random webistes, USA" | D="USD 38, 39, 39, 49 and 79 (avg. USD 52) in https://www.findlabtest.com/lab-test/drug-testing/sodium-24-hour-urine-labcorp-003178 and https://requestatest.com/24-hour-sodium-urine-test"
    B:C  entered values: B=40, C=30
[20] A="Academic article" | D="This article reports a cost of USD 5041.19 per 1000 patients for urinary sodium testing, so around 5 per patient. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10464256/"
    B:C  entered values: B=5, C=30
[21] A="Indian website" | D="This Indian site suggests around 3.5 USD https://dnalabsindia.com/test/sodium-24-hour-urine-test"
    B:C  entered values: B=3.5, C=30
[22] A="Overall"
    B  =AVERAGE.WEIGHTED(B18,C18,B19,C19,B20,C20,B21,C21)   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps
        values: B=24.8833
[23] A="Max"
    B  =B22*1.5   <- as written in B23
        values: B=37.32495
[24] A="Min"
    B  =B22*0.5   <- as written in B24
        values: B=12.44165
```
