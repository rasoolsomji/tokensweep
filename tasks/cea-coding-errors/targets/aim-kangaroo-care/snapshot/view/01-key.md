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
[16] B="Main CEA" | C="The main tab of this CEA where most inputs live and calculations happen"
[17] B="Country data" | C="Occasionally we want to model multiple countries at once. This tab contains the data that varies based on the country being modelled."
[18] B="Data: _____" | C="These tabs contain various data sets that may be used in modelling. They may or may not have been used in this CEA."
[19] B="Calc: _____" | C="Sometimes a CEA author will want to do some background data calculations in another tab so might add a tab like this"
[22] A="Reading the CEA"
[24] C="Researcher's best guess expected value estimate for the input at hand ↓" | D="The unit of measurement for the estimate ↓" | E="An explanation of our thinking in relation to the input ↓" | F="Link or links to the key sources data is taken from ↓"
[25] C="Value" | D="Units" | E="Description" | F="Source" | G="Reviewer notes" | H="Replies"
[27] B="Description of intervention"
[28] B="[Fill out description here]" | E="← We normally begin with a description of the intervention"
[29] B="Geographic focus:" [note] | C="Pakistan" | E="← If this cell is highlighted orange you can use it as a dropdown to decide what country you want to see the results for"
[30] B="Beneficiary – this CEA models the costs effect and reach per:" | C="[person]"
[31] B="Impact – this CEA models the impact in terms of:" | C="[DALY]" | E="← The CEA will normally measure impact in the amount of this per $, in this example it would be [DALY]/$"
[33] B="Costs of intervention" | E="← The CEA is modular and broken down into sections for easy reading and to allow comparison between different CEAs"
[35] B="1. FIXED COSTS" | E="← Each section is comprised of various sub-sections like this"
[36] B="[Subheading]"
[37] B="Fixed costs in [first] year [Suggest: $130,000]" [note] | D="$" | E="← Some cells have notes like this ◥. They were to help the CEA authors, mostly you can ignore them"
    C  entered values: C=130000  fmt [$$]#,##0
[38] B="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | D="$"
    C  entered values: C=280000  fmt [$$]#,##0
[39] B="Additional upfront fixed costs before reaching scale [Normally: $0]" | D="$"
    C  entered values: C=0  fmt [$$]#,##0
[41] B="TOTAL CHARITY COSTS WHEN AT SCALE" | E="← Sections end with a subsection in bold that calculates the results of that section"
[42] B="Total fixed costs when at scale" | D="$"
    C  =C38   <- as written in C42  fmt [$$]#,##0
        values: C=280000
[44] B="Effects per [beneficiary]"
[46] B="Reach of intervention"
[48] B="Tractability & counterfactuals"
[50] B="Timing to scale and discounting" | E="← In this section the CEA author defines the discount rates, the changing effects over time, And the time taken to scale up the costs and the impact."
[51] E="The actual calculations are hard to follow so are often hidden, but they should all be replicated in a more transparent easy to follow way in the timeline check below"
[53] B="Results"
[55] B="Timeline check" | E="← The timeline shows the cost and the impact each year. It does the same calculations as the "Timing to scale and discounting" section"
[57] B="** Result 4 – cost effectiveness FINAL RESULT **" | E="← We have a range of different results. This helps support decision making (we can manage multiple numbers) and allow us to understand and compare our models"
[58] B="R4: Cost effectiveness per year ($/Impact)" | D="$/[DALY]"
    C  entered values: C=100  fmt [$$]#,##0
[59] B="R4: Cost effectiveness per year (Impact/$1000)" | D="[DALY]/$1000" | E="← These R4 cost effectiveness figures are the key results to look at. Look out for numbers less than 100 $/DALY or more than 10 DALY/$1000 or equivalent."
    C  =1000*(1/C58)   <- as written in C59  fmt #,##0.00
        values: C=10
[64] A="Advice to researchers on filling out this CEA"
[66] B="• Please check out the various notes and tips as you work through the CEA they look like little black arrows like on this box." [note]
[73] A="Example CEA"
[74] B="2024 - S5 CEA - #RTP23H8 Ceramic water filters – Version to act as model CEA"
[75] B="https://docs.google.com/spreadsheets/d/12k5t3xJMGXYqS2AOAT01JBAe-xzrtFeIpSfWNWg5jKQ/edit?gid=1624366825#gid=1624366825"
```
