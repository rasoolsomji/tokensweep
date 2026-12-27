# (old) Internal validity

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Gomez (Ghana)" | C="Walker (Mexico)" | D="Kestler (Guatemala)" | F="Overall"
[2] A="Study design" | B="Stepped-wedge cluster RCT" | C="Pair-matched hospital-based trial" | D="Stepped-wedge cluster RCT"
[3] A="Sample size / power" | B="106K births, 40 facilities" | C="50K, 24 facilities" | D="24K, 33 facilities" | F="Sizable evidence base: four fairly large-scale trials and many pre/post trials"
[4] A="Prior for and plausibility of effect size" | B:D="-" | F="Clear and plausible mechanism that is supported by the evidence" [note]
[5] A="Baseline balance" | B="-" | C="Some minor imbalance, but bias likely mitigated through diff-in-diff" [note] | D="-" | F="Not likely to be big concern."
[6] A="Blinding" | B="No" [note] | C:D="No" | F="No blinding of participants in any of the studies due to nature of intervention, but risk of bias is lower with mortality outcomes"
[7] A="Allocation concealed" | B="No" [note] | C:D="No" | F="No allocation concealment in any of the studies due to nature of intervention, but risk of bias is lower with mortality outcomes"
[8] A="Attrition" | B="-" [note] | C:D="-" | F="-"
[9] A="Pre-registration/pre-analysis plan" | B="No; retrospectively registered" [note] | C="Yes, but changed reported outcomes" [note] | D="Yes" [note] | F="Two of the three main RCTs were pre-registered, but one of those had changes in both sample of participating hospitals and reported outcomes."
[10] A="Other confounding concerns" | B="- Some SBAs attended other training on BEmONC and/or newborn resuscitation - Information bias: data quality may have improved with intervention (but would most likely bias effect size down if more deaths reported)" [note] | C="- Changed almost half of the sample of participating hospitals." [note] | D="- Not complete randomization - Potential contamination between control and intervention groups" [note] | F="Moderate risk of bias from other confounding factors."
[11] A="Model dependence" | B:D="No"
[12] A="Publication status" | B="Published in BMC" | C="Published in Wiley" | D="Published in Lippincott Williams & Wilkins Open Access"
[13] A="Publication bias" | B:D="-" | F="Not a particular concern here - multiple large studies, though two not preregistered. Haven't explicitly tested for this."
[14] A="Conflict of interest" | B="Jhpiego co-authored the study" | C:D="No obvious ones"
[15] A="Overall strength of evidence" | B="Moderate" | C="Low" | D="Low/Moderate" | F="Moderate"
[17] A="Internal validity adjustment"
    F  entered values: F=0.75  fmt 0%
```
