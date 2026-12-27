# Estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This spreadsheet is an update to previous reasoning we have published (see reasoning here; original values here (2020), and updated values here (2021)). We update these values when investigating grants to these locations." | B="Nigeria (Global Fund states)" | C="Cameroon" | D="Zambia" | E="South Sudan" | F="Malawi" | G="Madagascar"
[3] A="Priors"
[4] A="Probability that Global Fund [and the President's Malaria Initiative (PMI)] spending would replace AMF costs"
    B:G  =sum(B7:B9)   <- as written in B4  fmt 0%
        values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25
[6] A="Considerations that were informally informing priors, with guess of contribution to priors"
[7] A="Global funding gaps are relatively small"
    B:G  entered values: B=0.4, C=0.4, D=0.4, E=0.4, F=0.4, G=0.4  fmt 0%
[8] A="Surveys show major gaps in LLIN coverage"
    B:G  entered values: B=-0.1, C=-0.1, D=-0.1, E=-0.1, F=-0.1, G=-0.1  fmt 0%
[9] A="AMF as funder of last resort"
    B:G  entered values: B=-0.05, C=-0.05, D=-0.05, E=-0.05, F=-0.05, G=-0.05  fmt 0%
[11] A="Newly added considerations, with percentage point update on priors"
[12] A="Malaria funding from the Global Fund has been increasing"
    B:G  entered values: B=0.1, C=0.2, D=0, E=0, F=0.1, G=0  fmt 0%
[13] A="Global Fund allocations are more dynamic than we realized"
    B:G  entered values: B=0.15, C=0.15, D=0.15, E=0.05, F=0.15, G=0.15  fmt 0%
[14] A="PMI provides funding to this location"
    B:G  entered values: B=0, C=0.1, D=0.1, E=0, F=0.1, G=0.1  fmt 0%
[15] A="Other funders are taking AMF and Malaria Consortium into account"
    B:G  entered values: B=0.1, C=0.1, D=0.1, E=0.05, F=0.1, G=0.1  fmt 0%
[16] A="More funding leads to more room for funding"
    B:G  entered values: B=-0.15, C=-0.15, D=-0.15, E=-0.15, F=-0.15, G=-0.15  fmt 0%
[17] A="AMF is relatively thoughtful about crowding out others, but less so for DRC/Nigeria"
    B:G  entered values: B=0, C=-0.05, D=-0.05, E=-0.05, F=-0.05, G=-0.05  fmt 0%
[18] A="Nigeria may be relatively underfunded"
    B:G  entered values: B=-0.1, C=0, D=0, E=0, F=0, G=0  fmt 0%
[20] A="New values"
[21] A="Probability that Global Fund and PMI spending would replace AMF costs"
    B:G  =sum(B4,B12:B18)   <- as written in B21  fmt 0%
        values: B=0.35, C=0.6, D=0.4, E=0.15, F=0.5, G=0.4
```
