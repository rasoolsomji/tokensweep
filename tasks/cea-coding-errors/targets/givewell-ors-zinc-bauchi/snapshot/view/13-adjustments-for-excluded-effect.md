# Adjustments for excluded effect

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effect" | B="Included?" [note] | C="Rough best guess of effect size" [note] | D="Can it be objectively justified?" | E="Ease of modeling" | F="Consistency" | G="3 criteria score" | H="Weighting of best guess of effect" | I="Weighted best guess of effect (if excluded)" | J="Impacts cost per life saved estimates? (if excluded)" | K="Notes"
[2] G="3-criteria score" [note] | H="Weighting of best guess of effect"
[3]
    G  entered values: G=1
    H  entered values: H=0.1  fmt 0%
[4]
    G  entered values: G=2
    H  =H3+10%   <- as written in H4  fmt 0%
        values: H=0.2
[5]
    G  entered values: G=3
    H  =H4+10%   <- as written in H5  fmt 0%
        values: H=0.3
[6]
    G  entered values: G=4
    H  =H5+10%   <- as written in H6  fmt 0%
        values: H=0.4
[7]
    G  entered values: G=5
    H  =H6+10%   <- as written in H7  fmt 0%
        values: H=0.5
[8]
    G  entered values: G=6
    H  =H7+10%   <- as written in H8  fmt 0%
        values: H=0.6
[9]
    G  entered values: G=7
    H  =H8+10%   <- as written in H9  fmt 0%
        values: H=0.7
[10]
    G  entered values: G=8
    H  =H9+10%   <- as written in H10  fmt 0%
        values: H=0.8
[11]
    G  entered values: G=9
    H  =H10+10%   <- as written in H11  fmt 0%
        values: H=0.9
[13] C="<15% = very low" | D="0 = Not really" | E="0 = It is impossible to model the effect with any reasonable degree of accuracy"
[14] C="15-25% = medium" | D="1 = Quantifying the effect is a guess - but some answers are more likely than others; the evidence relies on non-experimental studies; or the evidence is very contradictory." | E="1 = It's unclear how we would model this effect, and it would add a lot of complexity to the model" | F="1 = The effect would be equally relevant to other CEAs, and has not been included"
[15] C="25-50% = high" | D="2 = Quantifying the effect requires an extrapolation from direct evidence, the evidence is mixed, or the evidence relies on quasi-experimental studies." | E="2 = The methodology is clear, but adds substantial complexity to the model" | F="2 = The effect is included in other CEAs, but is less (half as) relevant here OR the effect is not included in other CEAs, but is more (twice as) relevant here"
[16] C=">50% = very high" | D="3 = There is strong direct evidence of this effect (e.g. an RCT in a similar setting); or the effect is obvious" | E="3 = The methodology is clear and simple" | F="3 = The effect is included in other CEAs"
[17] A="Diarrhea morbidity" | B="Excluded" | J="No" | K="We estimate (based on a rough back-of-the-envelope calculation) that the value of diarrhea morbidity averted is about 0.2% of the program's value from averted mortality, medical costs averted and development effects in Bauchi, Nigeria." [note]
    C  =Supplementary!$B$19/CEA!$B$86   <- as written in C17  (pattern 1 of 4 in this row)  fmt 0.0%
        values: C=0.002303170265
    D:F  entered values: D=2, E=3, F=3
    G  =sum(D17:F17)   <- as written in G17  (pattern 2 of 4 in this row)
        values: G=8
    H  =index($H$3:$H$11,MATCH(G17,$G$3:$G$11,0))   <- as written in H17  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.8
    I  =iferror(if(B17="Excluded",H17*C17,0),"Not specified")   <- as written in I17  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.001842536212
[18] A="Higher quality of treatment for other illnesses" | B="Excluded" | J="No" | K="This estimate attempts to account for both higher quality treatment in health facilities if fewer children are referred to facilities for diarrheal diseases. This is highly speculative"
    C  entered values: C=0.005  fmt 0.0%
    D:F  entered values: D=1, E=1, F=1
    G  =sum(D18:F18)   <- as written in G18  (pattern 1 of 3 in this row)
        values: G=3
    H  =index($H$3:$H$11,MATCH(G18,$G$3:$G$11,0))   <- as written in H18  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.3
    I  =iferror(if(B18="Excluded",H18*C18,0),"Not specified")   <- as written in I18  (pattern 3 of 3 in this row)  fmt 0.00%
        values: I=0.0015
[19] A="Other morbidity effects (respiratory infections)" | B="Excluded" | J="No" | K="Bhandari et al 2008 (an RCT where ORS and zinc usage increased in the intervention group) indicates that the reductions in morbidity and hospitalizations for diarrhea and pneumonia are broadly comparable. Other studies have also noted a link between zinc supplementation and respiratory infections." [note]
    C  =C17   <- as written in C19  (pattern 1 of 4 in this row)  fmt 0.0%
        values: C=0.002303170265
    D:F  entered values: D=2, E=2, F=2
    G  =sum(D19:F19)   <- as written in G19  (pattern 2 of 4 in this row)
        values: G=6
    H  =index($H$3:$H$11,MATCH(G19,$G$3:$G$11,0))   <- as written in H19  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.6
    I  =iferror(if(B19="Excluded",H19*C19,0),"Not specified")   <- as written in I19  (pattern 4 of 4 in this row)  fmt 0.00%
        values: I=0.001381902159
```
