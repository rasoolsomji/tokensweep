# Inputs from CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] J="Nigeria"
[2] F="unit" | G="type" | H="Chad" | I="DRC" | J="PMI states" | K="Zambia" | L="Côte d'Ivoire"
[3] A="Inputs taken from the ITNs CEA" [note]
[5] C="ITN usage"
[6] E="Proportion of people under age 5 in the target population sleeping under distributed nets immediately following a distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0.7379880336, I=0.8705483507, J=0.7754223644, K=0.7735558833, L=0.7609371142  fmt 0%
[8] C="ITN coverage lost to attrition"
[9] E="Average proportion of distributed ITNs remaining in use during the 1st year after an ITN distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0.8567165176, I=0.8998462603, J=0.8831102534, K=0.8680376144, L=0.8680376144  fmt 0%
[10] E="Average proportion of distributed ITNs remaining in use during the 2nd year after an ITN distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0.7011394415, I=0.6728343405, J=0.7821520528, K=0.7150553857, L=0.7150553857  fmt 0%
[11] E="Average proportion of distributed ITNs remaining in use during the 3rd year after an ITN distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0.5623015013, I=0.4730845679, J=0.6793240985, K=0.5778753664, L=0.5778753664  fmt 0%
[13] C="ITN coverage lost to physical and chemical decay"
[14] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 1st year following a distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0.8426859975, I=0.8623, J=0.8804502639, K=0.8697121032, L=0.8697121032  fmt 0%
[15] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 2nd year following a distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0.6615466802, I=0.60152, J=0.738266251, K=0.6908110992, L=0.6908110992  fmt 0%
[16] E="Proportion of the full protection provided by newly distributed ITNs remaining in the 3rd year following a distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0.5034589878, I=0.37542, J=0.6033268794, K=0.5226892202, L=0.5226892202  fmt 0%
[18] C="ITN coverage from routine channels"
[19] E="Proportion of infants who have access to an ITN received at an ANC or EPI visit" [note] | F="%" | G="input"
    H:L  entered values: H=0.521864075, I=0.6139577353, J=0.521864075, K=0.7367492824, L=0.74755  fmt 0%
[20] E="Proportion of routine ITNs that are used" [note] | F="%" | G="input"
    H:L  entered values: H=0.68011, I=0.75403, J=0.72508, K=0.7, L=0.645514  fmt 0%
[21] E="Adjustment for funding gaps for routine ITN distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0, I=0, J=0, K=0, L=0  fmt 0%
[23] C="Coverage provided by ITNs from other sources"
[24] E="Proportion of people under age 5 who would sleep under ITNs from sources other than routine channels in the absence of a distribution" [note] | F="%" | G="input"
    H:L  entered values: H=0.13, I=0.1, J=0.05, K=0.07, L=0.0454  fmt 0%
[26] C="Mortality averted"
[27] E="Reduction in mortalities averted as a result of counterfactual coverage assumed in the CEA (before adjusting for age skew)" [note] | F="%" | G="input"
    H:L  entered values: H=0.4010539081, I=0.3628635489, J=0.3039367393, K=0.3933552043, L=0.3812112743  fmt 0%
[29] A="Final adjustment size"
[32] E="Final adjustment for ITNs from routine channels disproportionally covering very young children"
    H  =Chad!H92   <- as written in H32  (pattern 1 of 5 in this row)  fmt 0%
        values: H=-0.1325281644
    I  =DRC!H92   <- as written in I32  (pattern 2 of 5 in this row)  fmt 0%
        values: I=-0.1765092543
    J  ='Nigeria - PMI states'!H92   <- as written in J32  (pattern 3 of 5 in this row)  fmt 0%
        values: J=-0.1337900999
    K  =Zambia!H92   <- as written in K32  (pattern 4 of 5 in this row)  fmt 0%
        values: K=-0.1913046359
    L  ='Côte dIvoire'!H92   <- as written in L32  (pattern 5 of 5 in this row)  fmt 0.00000%
        values: L=-0.150935943
```
