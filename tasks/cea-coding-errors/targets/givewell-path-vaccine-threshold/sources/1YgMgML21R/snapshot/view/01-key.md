# Key

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Guide to interpreting this analysis" | F="Code"
[2] A="Purpose of this analysis"
[3] A="As of July 2024, this document is out of date. For the most up-to-date version of this analysis, see this sheet. We only explicitly model some of the potential outcomes of each top charity's intervention. Many other potential outcomes of each intervention are excluded to keep the core models tractable. On this sheet, we include rough guesses on how much other potential impacts of our top charity's…"
[4] A="Factors assessed for each outcome"
[6] C="Rough best guess of effect size"
[7] E="Very low" | F="<15%"
[8] E="Medium" | F="15-25%"
[9] E="High" | F="25-50%"
[10] E="Very high" | F=">50%"
[12] C="Can it be objectively justified?"
[13] E="Not really"
    F  entered values: F=0
[14] E="Quantifying the effect is a guess - but some answers are more likely than others; the evidence relies on non-experimental studies; or the evidence is very contradictory."
    F  entered values: F=1
[15] E="Quantifying the effect requires an extrapolation from direct evidence, the evidence is mixed, or the evidence relies on quasi-experimental studies."
    F  entered values: F=2
[16] E="There is strong direct evidence of this effect (e.g. an RCT in a similar setting); or the effect is obvious"
    F  entered values: F=3
[18] C="Ease of modeling"
[19] E="It is impossible to model the effect with any reasonable degree of accuracy"
    F  entered values: F=0
[20] E="It's unclear how we would model this effect, and it would add a lot of complexity to the model"
    F  entered values: F=1
[21] E="The methodology is clear, but adds substantial complexity to the model"
    F  entered values: F=2
[22] E="The methodology is clear and simple"
    F  entered values: F=3
[24] C="Consistency"
[25] E="The effect would be equally relevant to other CEAs, and has not been included"
    F  entered values: F=1
[26] E="The effect is included in other CEAs, but is less (half as) relevant here OR the effect is not included in other CEAs, but is more (twice as) relevant here"
    F  entered values: F=2
[27] E="The effect is included in other CEAs"
    F  entered values: F=3
```
