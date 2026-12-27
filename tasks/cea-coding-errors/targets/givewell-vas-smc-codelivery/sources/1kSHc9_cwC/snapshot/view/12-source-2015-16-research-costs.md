# Source 2015-16 Research costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="From Malaria Consortium:" | J="Added by GiveWell:"
[3] A="Evaluation category" | B="Activities/Methods" | C="Cost" | D="Kept as routine M&E" | E="Kept as one-off" | F="Purely operational scenario" | G="Regular evaluation scenario 1§" | H="Regular evaluation scenario 2†" | J="Included by GiveWell for projection of costs to future programs" | K="Notes from GiveWell"
[4] A="Health/ops evaluation" | B="Coverage surveys" | D="Y" | E="N" | K="Continue these at same level in the future"
    C,F:H  entered values: C=800000, F=800000, G=800000, H=800000  fmt #,##0
    J  =C4   <- as written in J4  fmt "$"#,##0
        values: J=800000
    I  EMPTY (no value, no formula)
[5] B="Molecular markers surveys" | D="N" | E="Y" | F="-" | K="We assume one molecular marker survey every three years."
    C,G:H  entered values: C=1400000, G=350000, H=233333  fmt #,##0
    J  =C5/3   <- as written in J5  fmt "$"#,##0
        values: J=466666.6667
    I  EMPTY (no value, no formula)
[6] B="Case-control studies" | K="We don't expect these costs to apply to future programs."
    C  entered values: C=250000  fmt #,##0
    J  entered values: J=0  fmt "$"#,##0
[7] B="HMIS routine data analyses" | D="Y*" | F:H="-" | K="Malaria Consortium notes that this work will be done by in-country staff rather than external researchers. Under ACCESS-SMC, had to collect data going back to 2012. This may lower costs somewhat but unclear by how much."
    C  entered values: C=200000  fmt #,##0
    J  =C7*0.75   <- as written in J7  fmt "$"#,##0
        values: J=150000
[8] B="Sentinel sites" | D="N" | E="Y" | F="-" | K="Our expectation for spending on sentinel site surveys for future programs."
    C,G:H  entered values: C=600000, G=300000, H=200000  fmt #,##0
    J  =H8   <- as written in J8  fmt "$"#,##0
        values: J=200000
    I  EMPTY (no value, no formula)
[9] B="Investigators" | D="N" | E="N**" | F="-" | K="We roughly guess that these costs will be around 50% as high in future programs (see cell formula)."
    C,G:H  entered values: C=1300000, G=108333, H=72222  fmt #,##0
    J  =C9*K16   <- as written in J9  fmt "$"#,##0
        values: J=646666.6667
    I  EMPTY (no value, no formula)
[10] A="Cost/feasibility studies" | B="MSH work on costing, logistics bottlenecks etc." | D:E="N" | F:H="-" | K="We don't expect these costs to apply to future programs."
    C  entered values: C=2400000  fmt #,##0
    J  entered values: J=0  fmt "$"#,##0
[11] A="Product analysis" | B="MMV work on new supplier / products" | D:E="N" | F:H="-" | K="We don't expect these costs to apply to future programs."
    C  entered values: C=900000  fmt #,##0
    J  entered values: J=0  fmt "$"#,##0
[12] A="Qualitative studies" | B="SUA/Malaria Consortium work on acceptability" | D="N" | E="Y" | F:H="-" | K="We don't expect these costs to apply to future programs."
    C  entered values: C=200000  fmt #,##0
    J  entered values: J=0  fmt "$"#,##0
[13] A="TOTAL"
    C,F:H  entered values: C=8050000, F=800000, G=1558333, H=1305556  fmt #,##0
    J  =sum(J4:J12)   <- as written in J13  fmt "$"#,##0
        values: J=2263333.333
    D:E,I  EMPTY (no value, no formula)
[14] A="BASE TARGET"
    B  entered values: B=6940000  fmt "$"#,##0
[15] A="COST/CHILD/YEAR (USD)"
    C,F:H  entered values: C=0.58, F=0.12, G=0.22, H=0.19
    D:E  EMPTY (no value, no formula)
[16] J="% of health/ops evaluation costs from ACCESS-SMC included in future projection"
    K  =sum(J4:J8)/sum(C4:C8)   <- as written in K16  fmt 0%
        values: K=0.4974358974
[17] A="* Routine HMIS analysis should be embedded in normal monitoring work of an implementing organization / MoH"
[18] A="** There may be need of occasional investigators for certain levels of analysis, this is reflected in columns G and H."
[19] A="§Molecular markers, efficacy studies and sentinel sites repeated every 2 years"
[20] A="†Molecular markers, efficacy studies and sentinel sites repeated every 3 years"
```
