# Results summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="In-line chlorination"
[3] A="Country" | B="Kenya"
[4] A="Cost-effectiveness in multiples of cash"
    B  ='ILC Kenya'!B78   <- as written in B4  fmt #,##0.0
        values: B=7.60245168
[7] A="Dispensers for Safe Water"
[9] A="Country" | B="Kenya" | C="Uganda" | D="Malawi"
[10] A="Cost-effectiveness in multiples of cash, long term"
    B:D  =DSW!B145   <- as written in B10  fmt #,##0.0
        values: B=4.421618553, C=7.015706986, D=8.657297146
[11] A="Cost-effectiveness in multiples of cash, short term"
    B:D  ='DSW_short term'!B145   <- as written in B11  fmt #,##0.0
        values: B=3.567165234, C=6.261619971, D=7.737402198
[13] A="Spending per country"
    B:D  entered values: B=0.12, C=0.44, D=0.43  fmt 0%
[14] A="Cost-effectiveness in multiples of cash, weighted by spending per country"
    B  =AVERAGE.WEIGHTED(B10:D10,B13:D13)   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  fmt #,##0.0
        values: B=7.414285932
[15] A="Cost-effectiveness in multiples of cash, weighted by spending per country, short term"
    B  =AVERAGE.WEIGHTED(B11:D11,B13:D13)   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  fmt #,##0.0
        values: B=6.576015717
```
