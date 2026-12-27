# Key

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Welcome to our CEA..."
[3] A="Introduction – what this is and what this is not"
[4] B="Our CEAs are primarily designed to support the AIM team to make decisions between ideas. This means we prioritise our CEAs being comparable to each other. This is not always the same as prioritising accuracy. For example if one CEA goes into much more depth than others, that would be a bad thing for our overall decision making. Also we use similar figures across CEAs justified on grounds of being …"
[7] A="Key to colours used in the CEA"
[8] C="Input"
[9] C="Subjective judgement"
[10] C="Variable imported input from another tab/sheet (mostly used when data input varies based on country chosen)"
[11] C="Calculation"
[14] A="Guide to the tabs"
[15] B="Tab name" | C="Description"
[16] B="CEA-Health" | C="The main tab of this CEA where most inputs live and calculations happen, for the health effects"
[17] B="CEA-GHG" | C="The main tab of this CEA where most inputs live and calculations happen, for the climate (GHG) effects"
[18] B="Country data" | C="This tab contains the data that varies based on the country being modelled."
[19] B="Data: Engineer costs" | C="Estimates of engineer costs in different geographies"
[20] B="Data: DALY burden from GBD" | C="Data on the burden of disease associated with ambient air pollution, from the Global Burden of Disease model"
[21] B="Data: Population and land area data" | C="Population and land area for each state in India and Pakistan"
[22] B="Revenue generation" | C="A quick calculation to check how much profit kiln owners may be making from this intervention, to get a sense of their potential willingness to pay for the training"
[23] B="Reach estimate" | C="Sometimes a CEA author will want to do some background data calculations in another tab so might add a tab like this"
[24] B="% air pollution caused by kilns" | C="A summary of estimates we have found of the contribution of brick kilns to countries' total PM2.5 pollution"
[25] B="Calc: Short-term warming" | C="This tab contains an estimation of the total warming effect of CO2, BC, and SO2 on different timescales (100 years, 20 years, 4 years, and 0.8 years)"
[28] A="Reading the CEA"
[30] C="Researcher's best guess expected value estimate for the input at hand ↓" | D="The unit of measurement for the estimate ↓" | E="An explanation of our thinking in relation to the input ↓" | F="Link or links to the key sources data is taken from ↓" | I="◄" | J="Hidden columns may be used for uncertainty ▶ modelling ↓"
[31] C="Value" | D="Units" | E="Description" | F="Source" | G="Reviewer notes" | H="Replies" | I="→" | J="← Hidden optional uncertinaty modelling"
[33] B="Description of intervention"
[34] B="[Fill out description here]" | E="← We normally begin with a description of the intervention"
[35] B="Geographic focus:" [note] | C="[country / region]" | E="← If this cell is highlighted orange you can use it as a dropdown to decide what country you want to see the results for"
[36] B="Beneficiary – this CEA models the costs effect and reach per:" | C="[person]"
[37] B="Impact – this CEA models the impact in terms of:" | C="[DALY]" | E="← The CEA will normally measure impact in the amount of this per $, in this example it would be [DALY]/$"
[39] B="Costs of intervention" | E="← The CEA is modular and broken down into sections for easy reading and to allow comparison between different CEAs"
[41] B="1. FIXED COSTS" | E="← Each section is comprised of various sub-sections like this"
[42] B="[Subheading]"
[43] B="Fixed costs in [first] year [Suggest: $130,000]" [note] | D="$" | E="← Some cells have notes like this ◥. They were to help the CEA authors, mostly you can ignore them"
    C  entered values: C=130000  fmt [$$]#,##0
[44] B="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | D="$"
    C  entered values: C=280000  fmt [$$]#,##0
[45] B="Additional upfront fixed costs before reaching scale [Normally: $0]" | D="$"
    C  entered values: C=0  fmt [$$]#,##0
[47] B="TOTAL CHARITY COSTS WHEN AT SCALE" | E="← Sections end with a subsection in bold that calculates the results of that section"
[48] B="Total fixed costs when at scale" | D="$"
    C  =C44   <- as written in C48  fmt [$$]#,##0
        values: C=280000
[50] B="Effects per [beneficiary]"
[52] B="Reach of intervention"
[54] B="Tractability & counterfactuals"
[56] B="Timing to scale and discounting" | E="← In this section the CEA author defines the discount rates, the changing effects over time, And the time taken to scale up the costs and the impact."
[57] E="The actual calculations are hard to follow so are often hidden, but they should all be replicated in a more transparent easy to follow way in the timeline check below"
[59] B="Results"
[61] B="Timeline check" | E="← The timeline shows the cost and the impact each year. It does the same calculations as the "Timing to scale and discounting" section"
[63] B="** Result 4 – cost effectiveness FINAL RESULT **" | E="← We have a range of different results. This helps support decision making (we can manage multiple numbers) and allow us to understand and compare our models"
[64] B="R4: Cost effectiveness per year ($/Impact)" | D="$/[DALY]"
    C  entered values: C=100  fmt [$$]#,##0
[65] B="R4: Cost effectiveness per year (Impact/$1000)" | D="[DALY]/$1000" | E="← These R4 cost effectiveness figures are the key results to look at. Look out for numbers less than 100 $/DALY or more than 10 DALY/$1000 or equivalent."
    C  =1000*(1/C64)   <- as written in C65  fmt #,##0.00
        values: C=10
[70] A="Advice to researchers on filling out this CEA"
[72] B="• Please check out the various notes and tips as you work through the CEA they look like little black arrows like on this box." [note]
[79] A="Example CEA"
[80] B="2024 - S5 CEA - #RTP23H8 Ceramic water filters – Version to act as model CEA"
[81] B="https://docs.google.com/spreadsheets/d/12k5t3xJMGXYqS2AOAT01JBAe-xzrtFeIpSfWNWg5jKQ/edit?gid=1624366825#gid=1624366825"
```
