# SMC estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This spreadsheet is an update to previous reasoning we have published (see reasoning here and original values here). We update these values when investigating grants to these locations."
[2] B="Burkina Faso" | C="Chad" | D="Nigeria (PMI states)" [note] | E="Nigeria (other states)" [note] | F="Togo"
[3] A="Priors"
[4] A="Probability that Global Fund [and PMI] spending would replace Malaria Consortium costs"
    B:F  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25  fmt 0%
[6] A="Considerations that were informally informing priors, with guess of contribution to priors"
[7] A="Global funding gaps are relatively small (though GiveWell-funded SMC is a large portion of overall SMC)"
    B:F  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3  fmt 0%
[8] A="Other funders taking over philanthropically-funded areas in SMC"
    B:F  entered values: B=-0.05, C=-0.05, D=-0.05, E=-0.05, F=-0.05  fmt 0%
[10] A="Newly added considerations, with percentage point update on priors"
[11] A="Malaria funding increased between the 2018-20 and 2021-23 Global Fund grant periods"
    B:F  entered values: B=0.2, C=0.15, D=0, E=0, F=0.3  fmt 0%
[12] A="Expanded PMI support for SMC in Nigeria" [note] | B:C="-" | E:F="-"
    D  entered values: D=0.1  fmt 0%
[13] A="Expectation of increased funding needs in 2024-26" [note]
    B:F  entered values: B=-0.15, C=-0.15, D=-0.15, E=-0.15, F=-0.15  fmt 0%
[14] A="Much of Togo's 2021-23 Global Fund malaria allocation was used on HSS" [note] | B:E="-"
    F  entered values: F=0.1  fmt 0%
[15] A="Most of Malaria Consortium's Togo funding goes to UNICEF-supported region" [note] | B:E="-"
    F  entered values: F=-0.05  fmt 0%
[16] A="Global Fund allocations are more dynamic than we realized"
    B:F  entered values: B=0.1, C=0.1, D=0.05, E=0.05, F=0.1  fmt 0%
[17] A="Other funders are taking Malaria Consortium into account"
    B:F  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2  fmt 0%
[18] A="More funding leads to more room for funding"
    B:F  entered values: B=-0.1, C=-0.1, D=-0.1, E=-0.1, F=-0.1  fmt 0%
[19] A="Nigeria may be relatively underfunded"
    B:F  entered values: B=0, C=0, D=-0.15, E=-0.15, F=0  fmt 0%
[21] A="New values"
[22] A="Probability that Global Fund and PMI spending would replace Malaria Consortium costs"
    B:F  =sum(B4,B11:B19)   <- as written in B22  fmt 0%
        values: B=0.5, C=0.45, D=0.2, E=0.1, F=0.65
```
