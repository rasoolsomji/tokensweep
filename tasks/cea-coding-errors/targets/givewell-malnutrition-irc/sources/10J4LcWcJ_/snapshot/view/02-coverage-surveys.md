# Coverage Surveys

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="District" | C="Time (0, 1, 2, 3, 4)" | D="Total # OTPs in the District" | E="Total # SCs in the District" | F="# OTPs Newly Receiving IRC Services" | G="# SCs Newly Receiving IRC Services" | H="What month could you feasibly launch a coverage survey?" | I="What months is the lean season (or seasons) in this area?" | J="Planned Programming Model" | K="New Introduction of IRC Services in the Whole District?" | L="New Introduction of IRC Services in Some Facilities?" | M="New Introduction of Family MUAC?" | N="New Introduction of Simplified Protocol?" | O="Comments on Sampling" | P="Estimated Cost"
[2] A="Burkina Faso" | B="Bogodogo" | H="August" | I="June to September" | J="CMAM + Family MUAC + Surge Approach" | K="Yes" | L="No" | M="Yes" | N="No" | O="These are three districts close together near the capital, all are getting service introduced so no need to disaggregate by district to see "impact" of IRC services specifically"
    C  entered values: C=0
    P  entered values: P=50000  fmt "$"#,##0
[3] A="Burkina Faso" | B="Boulmiougou" | H="August" | I="June to September" | J="CMAM + Family MUAC + Surge Approach" | K="Yes" | L="No" | M="Yes" | N="No"
    C  entered values: C=0
[4] A="Burkina Faso" | B="Signoghin" | H="August" | I="June to September" | J="CMAM + Family MUAC + Surge Approach" | K="Yes" | L="No" | M="Yes" | N="No"
    C  entered values: C=0
[5] A="Chad" | B="Melfi" | H="June-July (not possible to do it in August)" | I="June to September - very difficult access during this time - More remote district, needs separate survey" | J="CMAM + MUAC-only admissions criteria, + Family MUAC + CHWs treatment + Surge" | K:N="No" | O="Melfi is very different than Mangalme and Baro, so needs its own coverage survey. Mangalme and Baro are relatively more similar, however Baro would be the only place in Chad with "clean identification" of introduction of IRC services so it should still get its own quantitative survey (even if qualitative work is merged with Baro)."
    C:G  entered values: C=0, D=11, E=1, F=0, G=0
    P  entered values: P=25000  fmt "$"#,##0
[6] A="Chad" | B="Mangalme" | H="Access possible all the year even during rainy season - July-August" | I="June to September" | J="CMAM + MUAC-only admissions criteria, + Family MUAC + Surge" | K:N="No"
    C:G  entered values: C=0, D=12, E=1, F=0, G=0
    P  entered values: P=25000  fmt "$"#,##0
    O  EMPTY (no value, no formula)
[7] A="Chad" | B="Baro" | H="June-July (not possible to do it in August) July-August" | I="June to September" | J="CMAM + MUAC-only admissions criteria, + Family MUAC + Surge" | K="Yes" | L="No" | M="Yes" | N="No" | Q="We did previously support in this district until 2018"
    C:G  entered values: C=0, D=9, E=1, F=9, G=1
    P  entered values: P=25000  fmt "$"#,##0
    O  EMPTY (no value, no formula)
[8] A="DRC" | B="Niemba" | H="September-October" | I="October to February" | J="CMAM + Family MUAC + Procure RUTF" | K="Yes" | L="No" | M="Yes" | N="No" | O="DRC team will need lots of support on this, so budgeting slightly higher estimated cost than in some other districts." | Q="We could do it earlier and would probably begin planning earlier, but might push the actual survey back a bit to align wtih the lean season."
    C:G  entered values: C=0, D=17, E=1, F=17, G=1
    P  entered values: P=40000  fmt "$"#,##0
[9] A="Niger" | B="Filingue" | H="August" | I="June to September" | J="CMAM + Surge Approach" | K:L="No" | N="No"
    C:G  entered values: C=0, D=24, E=1, F=0, G=0
    P  entered values: P=25000  fmt "$"#,##0
    M,O  EMPTY (no value, no formula)
[10] A="Niger" | B="Ouallam" | H="August" | I="June to September" | J="CMAM + Surge Approach" | K:L="No" | N="No"
    C:G  entered values: C=0, D=32, E=1, F=0, G=0
[11] A="Niger" | B="Balleyara" | H="August" | I="June to September" | J="CMAM + Surge Approach" | K="Yes" | Q="This is almost new introduction--we were there until June 2020, there is about a one year gap and we still have other health services there."
    D:G  entered values: D=9, E=0, F=9, G=0
    P  entered values: P=25000  fmt "$"#,##0
    L:O  EMPTY (no value, no formula)
[12] A="Somalia" | B="Wadajir" | H="July" | I="January to March" | J="ComPAS" | K="No" | L:M="Yes" | N="No" | O="The 4 districts neighbour each other but have different livelihood zones. Wadajir is an urban district and IRC works within the displaced urban communities. Sampling will be done for each of the districts to establish baseline information on barriers to access"
    C  entered values: C=0
    P  entered values: P=25000  fmt "$"#,##0
[13] A="Somalia" | B="Nugal" | H="July" | I="January to March" | J="ComPAS" | K="No" | L:N="Yes"
    C  entered values: C=0
    P  entered values: P=25000  fmt "$"#,##0
[14] A="Somalia" | B="Galgadud" | H="August" | I="January to March" | J="ComPAS" | K="No" | L:N="Yes"
    C  entered values: C=0
    P  entered values: P=25000  fmt "$"#,##0
[15] A="Somalia" | B="Mudug" | H="August" | I="January to March" | J="ComPAS" | K="No" | L:N="Yes"
    C  entered values: C=0
    P  entered values: P=25000  fmt "$"#,##0
[17] O="Additional questions from GW"
[18] I="This question is no longer relevant, as we are proposing to focus intervention in Guera rather than Eastern regions. No refugee populations in Guera." | O="Would coverage surveys in Chad allow us to separately estimate the coverage rates for host vs. refugee communities (i.e. with significance)?"
[19] I="Not limited to SAM. Can be done for MAM too" | O="Are coverage surveys limited to SAM in areas receiving CMAM, or do they also identify MAM kids who might be receiving treatment elsewhere?"
[20] I="We have to look at the methods and power for this in the sampling." | O="In areas receiving the combined protocol, would we be able to estimate the coverage rate for SAM vs. MAM kids (i.e. with significance)?"
```
