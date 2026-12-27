# Reach

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Reach"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="India" | H="Nigeria" | I="Lesotho" | J="Eswatini" | K="Zambia" | L="Mozambique" | M="Tanzania" | N="Malawi" | O="Ethiopia" | P="Kenya"
[3] A="Population treated with opioid analgesics (for palliative care cases)"
[4] A="Total Population (2025)" | C="Data input" | D="https://www.unfpa.org/data/world-population-dashboard" | E="Count"
    F  =average(G4:P4)   <- as written in F4  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=204840000
    G:P  entered values: G=1463900000, H=237500000, I=2400000, J=1300000, K=21900000, L=35600000, M=70600000, N=22200000, O=135500000, P=57500000  fmt #,##0
    Q  =PERCENTILE(G4:P4,90%)   <- as written in Q4  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: Q=360140000
[5] A="% of population who need palliative care each year" | B="Deferring to HLI 2023 model" | C="Data input" | D="https://www.happierlivesinstitute.org/wp-content/uploads/2023/02/Pain-relief_-a-shallow-cause-exploration-MASTER-1.pdf" | E="%" | G:P="-"
    F  entered values: F=0.01  fmt 0%
[6] A="No. People who need palliative care each year" | C="Calculation" | E="Count"
    F:P  =F4*$F$5   <- as written in F6  fmt #,##0
        values: F=2048400, G=14639000, H=2375000, I=24000, J=13000, K=219000, L=356000, M=706000, N=222000, O=1355000, P=575000
[7] A="Current opioid unneed met (baseline)" [note] | B="% Palliative Care Need for Morphine Met by DOME (distributed opioid morphine equivalent)" | C="Data input" | D="https://mia.as.miami.edu/_assets/pdf/wallmap_0720.pdf" | E="%" | G:P="-"
    F  entered values: F=0.99  fmt 0%
[9] A="Discount for reach"
[10] A="Discount to reach of all those in need - assume discount of 40%" [note] | B="Factor in proportion of eligible population that the intervention can actually reach (indicative range 40 - 70% population reached). HLI use this range based on Pallium India's / Govt. Kerala's data on no. patients reached." | C="Subjective estimation" | E="%" | G:P="-"
    F  entered values: F=0.6  fmt 0%
[11] A="Expected additional patients treated" | C="Calculation" | E="Count"
    F  =average(G11:P11)   <- as written in F11  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=1216749.6
    G:P  =G6*$F$7*$F$10   <- as written in G11  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=8695566, H=1410750, I=14256, J=7722, K=130086, L=211464, M=419364, N=131868, O=804870, P=341550
```
