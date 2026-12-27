# InclusionExclusion

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Items considered for inclusion" | B="Included?" [note] | C="Rough best guess of effect size" [note] | D="Can it be objectively justified?" | E="Ease of modelling" | F="Consistency" | G="Notes"
[2] B="Color code" | C="<15% = very low" | D="0 = Not really" | E="0 = It is impossible to model the effect with any reasonable degree of accuracy"
[3] C="15-25% = medium" | D="1 = Quantifying the effect is a guess - but some answers are more likely than others; the evidence relies on non-experimental studies; or the evidence is very contradictory." | E="1 = It's unclear how we would model this effect, and it would add a lot of complexity to the model" | F="1 = The effect would be equally relevant to other CEAs, and has not been included"
[4] C="25-50% = high" | D="2 = Quantifying the effect requires an extrapolation from direct evidence, the evidence is mixed, or the evidence relies on quasi-experimental studies." | E="2 = The methodology is clear, but adds substantial complexity to the model" | F="2 = The effect is included in other CEAs, but is less (half as) relevant here OR the effect is not included in other CEAs, but is more (twice as) relevant here"
[5] C=">50% = very high" | D="3 = There is strong direct evidence of this effect (e.g. an RCT in a similar setting); or the effect is obvious" | E="3 = The methodology is clear and simple" | F="3 = The effect is included in other CEAs"
[7] A="[Intervention name]"
[8] A="[Item — e.g. "Child Mortaliy"]" | B="["Included" or "Excluded"]" | G="[E.g. "Main effect of intervention; Drawing on a meta-analysis of RCTs"]"
    C  entered values: C=0.5  fmt 0%
    D:F  entered values: D=3, E=3, F=3
```
