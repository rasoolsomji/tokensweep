# InclusionExclusion

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Items considered for inclusion" | B="Included?" [note] | C="Rough best guess of effect size" [note] | D="Can it be objectively justified?" | E="Ease of modelling" | F="Consistency" | G="Notes"
[2] B="Color code" | C="<15% = very low" | D="0 = Not really" | E="0 = It is impossible to model the effect with any reasonable degree of accuracy"
[3] C="15-25% = medium" | D="1 = Quantifying the effect is a guess - but some answers are more likely than others; the evidence relies on non-experimental studies; or the evidence is very contradictory." | E="1 = It's unclear how we would model this effect, and it would add a lot of complexity to the model" | F="1 = The effect would be equally relevant to other CEAs, and has not been included"
[4] C="25-50% = high" | D="2 = Quantifying the effect requires an extrapolation from direct evidence, the evidence is mixed, or the evidence relies on quasi-experimental studies." | E="2 = The methodology is clear, but adds substantial complexity to the model" | F="2 = The effect is included in other CEAs, but is less (half as) relevant here OR the effect is not included in other CEAs, but is more (twice as) relevant here"
[5] C=">50% = very high" | D="3 = There is strong direct evidence of this effect (e.g. an RCT in a similar setting); or the effect is obvious" | E="3 = The methodology is clear and simple" | F="3 = The effect is included in other CEAs"
[7] A="Iron fortification"
[8] A="Anemia morbidity averted" | B="Included" | C=">50%"
    D:F  entered values: D=2, E=3, F=3
[9] A="Cognitive benefits in children" | B="Included" | C="25-50%"
    D:F  entered values: D=1, E=2, F=3
[10] A="Cognitive benefits in adults" | B="Included" | C=">50%"
    D:F  entered values: D=2, E=3, F=1
[11] A="Altered malaria risk" | B="Excluded" | C="<15%" | G="Effect size is small when included in Stephan's CEA for SSA, and we expect malaria risk to be considerably smaller in India."
    D:F  entered values: D=3, E=3, F=3
[12] A="Benefits from averting neural tube defects due to folic acid fortification" | B="Excluded" | G="Fortify Health told us that: "The new standards lower the dose by an order of magnitude. This is not seen by experts to be an adequate dose to prevent neural tube defects". The old standards allowed 1300µg/kg with no maximum specified, whilst the new standards only allow 75-125µg/kg. Fortify Health expect that those standards will be rolled back to WHO guidelines in the near future."
    C  entered values: C=0.05  fmt 0%
    D:E  entered values: D=3, E=3
[13] A="Possibility that Fortify Health's partner millers would have fortified anyway" | B="Excluded" | G="My prior is a pretty low chance that FH's partner mills would have fortified anyway because there are non-negligible costs of doing so (equipment and premix costs which FH incurs) and it doesn't seem like there is a known higher level of demand for fortified products (if anything it sounds like there is some concern that consumers might think a product labelled as 'fortified' is weird and therefor…"
    C  entered values: C=0.05  fmt 0%
    D:E  entered values: D=3, E=2
[14] A="Possibility that the Indian government mandates fortification" | B="Excluded" | G="If the Indian government mandated fortification, FH's impact relative to the counterfactual would presumably be pretty low given that millers would have to fortify their product anyway (though it is possible that FH's core program, partnering with millers for the open market, would still add some value if such regulation was not enforced). We haven't spent any time investigating whether this is a …"
    C  entered values: C=0.05  fmt 0%
    D:E  entered values: D=1, E=1
[15] A="Maternal mortality reduction" | B="Excluded" | C="<15%" | G="Effect size is negligible relative to other effects. Rough model: https://docs.google.com/spreadsheets/d/1xmGM7OYAb8g0zOMyzl5_oawstBkttZ10PHWJPI0WIvM/edit?usp=sharing"
    D:F  entered values: D=1, E=3, F=1
[16] A="Preterm birth risk" | B="Excluded" | C="<15%" | G="Meta-analysis shows small and nonsisgnificant protection against low birth weight (doi.org/10.1136/bmj.f3443). Effect size would probably be negligible due to the small percentage of beneficiaries who are pregnant."
    D:F  entered values: D=1, E=2, F=1
[17] A="Increased birth weight" | B="Excluded" | C="<15%" | G="Quick BOTEC suggest this is negligible due to the small percentage of beneficiaries who are pregnant"
    D:F  entered values: D=3, E=2, F=1
[18] A="GI side effects" | B="Excluded" | C="<15%" | G="Effect size is negligible relative to other effects. See this CEA: https://docs.google.com/spreadsheets/d/1TRY43-L1hipvYduQX9lyNJiEU0LqQaevEDRf3pvOgUE/edit?usp=sharing"
    D:F  entered values: D=3, E=3, F=3
```
