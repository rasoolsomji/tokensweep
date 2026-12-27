# Start here!

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Color code"
[2] B="Input"
[3] B="Calculation"
[4] B="Subjective judgement"
[7] A="Guide to tabs"
[8] A="Tab Name" | B="Desc."
[9] A="1. Main CEA" | B="The main tab of this CEA where most inputs live."
[10] A="3. Costs" | B="Further research and rationale behind cost inputs"
[11] A="4. Benefits" | B="Further research and rationale behind benefit inputs"
[12] A="6. Population Data - Indonesia" | B="Data for population projections until 2100s, UN Population Prospects. Usted to calcualate annualised rate of change."
[14] A="Navigating the CEA"
[15] B="The main estimate we are considering for the input at hand ⬇️" | C="We use this header to tell our Monte Carlo software what type of distribution to use. ⬇️" | D="The 5% interval ⬇️" | E="The 95% interval ⬇️" | F="⬇️Other parameters used in some distributions ⬇️" | J="The unit of measurement for the estimate ⬇️" | K="The mean of the distribution, which in theory should be a number close to the "expected" number ⬇️" | L="The median of the distribution ⬇️" | N="A description of our thinking in relation to the input.⬇️" | P="We use these columns to discuss reviews among researchers, sometimes some comments are left in our CEAs after publishing ⬇️"
[16] B="Expected" | C="UseCarlo" | D="p05" | E="p95" | F="Param1" | G="Param2" | H="Param3" | I="NO EDIT" | J="Units" | K="Distr. mean" | L="Distr. median" | N="Description" | O="Source" | P="Comments" | Q="Replies"
[17] A="Description of intervention" | I="DO NOT EDIT COLUMN" | K="FORMULA DO NOT EDIT THIS COLUMN"
[18] A="We usually include a short description of our envisioned intervention as modelled."
[19] A="Modelled for [COUNTRY/ ETC.]"
    K  =SWITCH(C19:C217, "Normal", (D19:D217+E19:E217)/2, "Lognormal", EXP((LN(D19:D217)+LN(E19:E217))/2 + ((LN(E19:E217)-(LN(D19:D217)+LN(E19:E217))/2)/1.645)^2/2),,"")   <- as written in K19  (pattern 1 of 2 in this row)  fmt 0.00
        values: K=
    L  =SWITCH(C19:C217, "Normal", (D19:D217+E19:E217)/2, "Lognormal", EXP((LN(D19:D217)+LN(E19:E217))/2),,"")   <- as written in L19  (pattern 2 of 2 in this row)  fmt 0.00
        values: L=
[22] A="Tractability & counterfactuals" | B="⬅️To aid understanding, we split our CEAs in general "areas". The groupings are purely for communication purposes and do not affect the actual model output."
[23] A="Probability of success etc" | B="⬅️To aid understanding, we split the general areas into smaller sub-groups. The groupings are purely for communication purposes and do not affect the actual model output."
[24] A="Probability per year that change would happen anyway" [note] | C="Beta" | J="%"
    B,D:E  entered values: B=0.02, D=0.01, E=0.03  fmt 0%
    K:L  entered values: K=#N/A, L=#N/A  fmt 0.00
[25] A="⬆️The input name - we try to make these as descriptive as possible. If we think the name is sufficiently descriptive, we may skip adding a description in the "Description column"" | B="⬆️ The point estimate. These point estimates are ignored in our Monte Carlo simulations, but are what feed the inter-dependent cells in our spreadsheet CEAs and the final outputs." | C="⬆️The distribution name" | D="⬆️The disribution parameters. These are used for our Monte Carlo simulations."
    K:L  entered values: K=#N/A, L=#N/A
[28] A="The Results section provides a series of different results"
[30] A="Results"
[31] A="These cells ↙️ contain the name (and unit) of the result we are referring to"
[32] A="DALYs averted per person reached per year" | C="⬅️ These cells contain an outcome calculated from the point estimates in the CEA. It usually helps to work backwards looking at the formula in the cell, to understand how a result was reached."
    B  =B6   <- as written in B32  fmt #,##0.0000000
        values: B=
    K:L  entered values: K=#N/A, L=#N/A
[34] A="Charity costs only" | B="⬅️ Sometimes we want to understand how results vary depending on different assumptions (e.g., who pays for what). These grey subsections should clarify what exact assumptions are being made for the below results."
[35] A="Number of people reached total, NPV"
[36] A="↗️ NPV is the Net Present Value of our model, it essentially tells us what the value of the intervention is at this point in time when considering how things are going to change in the future."
[37] A="Charity costs and government costs"
[38] A="Cost effectiveness ($/DALY)"
    B  =B27   <- as written in B38  fmt #,##0
        values: B=
[39] A="Cost effectiveness (DALY/$1000)" | C="Output"
    B  =B28   <- as written in B39  fmt #,##0
        values: B=
    K:L  entered values: K=#N/A, L=#N/A
[40] A="⬆️ Most often, the results we care about are the top-line cost-effectiveness of the intervention. We usually depict this in two ways, as a dollar cost per DALY/income doubling/unit of value, and as a DALY/income doubling/unit of value "gained" per USD 1,000. These are two different ways of saying the same thing." | C="⬆️ We use "Output" to tell our Monte Carlo simulation software that this is the outcome we want to see depicted."
    K:L  entered values: K=#N/A, L=#N/A
[42] A="⬇️ Other tabs are usually very context dependent, and are used differently by different researchers. Hopefully, they should be relatively intuitive, and have some additional explanation where required. Often, a researcher may add a second country or different way of modelling things to double-check results. In some cases, these are done with significant time constraints and may drop a bit in terms…"
```
