# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] D="Value" | E="Notes" | F="Quote" | G="Source"
[3] A="Malaria direct morbidity"
[5] C="YLDs per 100,000 (2016)" | E="Global" | G="http://ihmeuw.org/47hr"
    D  entered values: D=23.55
[6] C="DALYs per 100,000 (2016)" | E="Global" | G="http://ihmeuw.org/47hs"
    D  entered values: D=760.27
[7] C="Direct morbidity comprises what % of burden?" | E="Global" | G="Calc"
    D  =D5/D6   <- as written in D7  fmt 0.00%
        values: D=0.03097583753
[9] C="YLDs per 100,000 (2016)" | E="SSA" | G="http://ihmeuw.org/47ht"
    D  entered values: D=162.46
[10] C="DALYs per 100,000 (2016)" | E="SSA" | G="http://ihmeuw.org/47hu"
    D  entered values: D=5224.73
[11] C="Direct morbidity comprises what % of burden?" | E="SSA" | G="Calc"
    D  =D9/D10   <- as written in D11  fmt 0.00%
        values: D=0.03109442976
[13] C="Direct morbidity from malaria only accounts for ~3% of the disease burden of malaria"
[15] A="Morbidity from Cerebral malaria"
[17] C="Annual incidence of CM" | G="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3056312/"
    D  entered values: D=575000
[18] C="Proportion of CM patients who die even when treated" | E="May be conservative - assumes all treated" | G="http://www.ncbi.nlm.nih.gov/pmc/articles/PMC3056312/"
    D  entered values: D=0.2  fmt 0%
[20] B="Epilepsy"
[21] C="Epilepsy prevalence for CM survivors" | E="An increased prevalence of epilepsy was seen in children previously admitted with CM [9.2%; OR, 4.4; 95% confidence interval (CI), 1.4–13.7] or M/S (11.5%; OR, 6.1; 95% CI, 2.0–18.3) compared with the unexposed group (2.2%). The most commonly reported seizure types were tonic–clonic (42%), focal becoming secondarily generalized (16%), and both (21%). Twenty-six percent of the active epilepsy group…" | G="http://onlinelibrary.wiley.com/doi/10.1111/j.0013-9580.2004.65103.x/full"
    D  entered values: D=0.092  fmt 0.0%
[22] C="Proportion of CM who survive then develop epilepsy" | G="Calc"
    D  =D21*(1-D18)   <- as written in D22  fmt 0.0%
        values: D=0.0736
[23] C="Epilepsy prevalence without CM" | G="http://onlinelibrary.wiley.com/doi/10.1111/j.0013-9580.2004.65103.x/full"
    D  entered values: D=0.022  fmt 0.0%
[24] C="Difference" | G="Calc"
    D  =D22-D23   <- as written in D24  fmt 0.0%
        values: D=0.0516
[26] C="Annual epilepsy cases caused by CM" | G="Calc"
    D  =D24*D17   <- as written in D26
        values: D=29670
[27] C="Less severe epilepsy DALY weighting" | G="http://www.thelancet.com/action/showFullTableImage?tableId=tbl2&pii=S2214109X15000698"
    D  entered values: D=0.263
[28] C="Number of years lived with epilepsy" | G="Guess"
    D  entered values: D=30
[29] C="DALYs" | G="Calc"
    D  =D26*D27*D28   <- as written in D29
        values: D=234096.3
[30] C="Global population (2016)" | G="https://www.google.co.uk/search?q=global+population&oq=global+population&aqs=chrome..69i57j0l5.1866j0j1&sourceid=chrome&ie=UTF-8"
    D  entered values: D=7500000000  fmt #,##0
[31] C="DALYs per 100,000 (2016)" | G="Calc"
    D  =D29*100000/D30   <- as written in D31
        values: D=3.121284
[32] C="Epilepsy comprises what % of the burden" | G="Calc"
    D  =D31/D6   <- as written in D32  fmt 0.00%
        values: D=0.004105494101
[34] C="Epilepsy from cerebral malaria comprises <1% of malaria DALY burden"
[35] C="I haven't looked at other neurological deficits from CM because I think it'd take a while to come up with a decent estimate and my impression is they're not likely to be large (because CM is <1% of malaria cases). Other possible neurological deficits are noted in the quote" | F="“Earlier studies suggested that surviving patients fully recover(12) but over the past 20 years, it became clear that many children sustain significant brain injury; 11% are discharged with gross neurological deficits(13, 14). Although some gross deficits, particularly blindness, ataxia and central hypotonia improve with time(15), 25% have long-term impairments especially cognition, motor function…"
[36] C="I haven't looked at long term effects of getting (Non-CM) malaria in childhood because of this quote" | F=""If the patient is able to survive the infection, or gets treatment in time, there are usually no long term affects of malaria infection. Some people who have suffered severe cerebral malaria (from P. falciparum) may experience some longer term neurological effects. Other types of malaria, such as P. ovale and P. vivax, can form dormant life stages which hide in the liver for weeks, months or even…" | G="http://www.malaria.com/questions/long-short-term-effects"
[38] C="Bottom line is it seems unlikely to me that long and short term morbidity from malaria comprises >10% of the health burden so we probably shouldn't include it in our CEA."
[39] C="It's possible that accounting for all possible long term sequelae of malaria would bring morbidity >10%. But I think that would be time-consuming and squeezing every possible benefit out of the CEA which we'd then have to do for everything else. One rough mental heuristic I'm going to start using is "diseases that affect children rather than adults are generally worth adding 5-10% to the CEA for u…"
[42] C="Josh calcs"
[43] C="Total malaria deaths, global (2016)" | E="See GBD-Compare"
    D  entered values: D=719551  fmt #,##0
[44] C="Total DALYs, global (2016)" | E="See GBD-Compare"
    D  entered values: D=56201000  fmt #,##0
[45] C="Total YLDs, global (2016)" | E="See GBD-Compare"
    D  entered values: D=1740000  fmt #,##0
[46] C="Total YLLs, global (2016)" | E="See GBD-Compare"
    D  =D44-D45   <- as written in D46  fmt #,##0
        values: D=54461000
[47] C="YLLs per death, global (2016)" | E="See GBD-Compare"
    D  =D46/D43   <- as written in D47  fmt #,##0
        values: D=75.68747733
[49] C="DALYs per death, GW assumption" | E="Took a rough number for DALYs per malaria death under something more similar to GW assumptions"
    D  entered values: D=15
[50] C="Total DALYs from deaths, GW assumption" | E="Calc"
    D  =D43*D49   <- as written in D50  fmt #,##0.00
        values: D=10793265
[51] C="% of burden from disability" | E="Calc"
    D  =D45/(D45+D50)   <- as written in D51  fmt 0.00%
        values: D=0.1388305442
[53] C="Epilepsy caused by CM comprises what % of the disability burden of malaria"
    D  =D31/D5   <- as written in D53  fmt 0.00%
        values: D=0.1325385987
```
