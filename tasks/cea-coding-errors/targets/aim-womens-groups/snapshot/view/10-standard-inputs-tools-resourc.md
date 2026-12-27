# Standard inputs  tools  resourc

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="TOOLS & RESOURCES"
[3] A="Cost comparison based on PPP adjustments"
[4] A="If you have the costs of a treatment in a HIC you can use this adjust the cost for a LIC setting"
[5] A="High income country" | B="Nigeria"
[6] A="Cost in high income country (USD)"
    B  entered values: B=21.29407407  fmt [$$]#,##0.00
[7] A="Low income county" | B="Guinea"
[8] A="Cost in low income country (USD)"
    B  =(B6/INDEX('Other data tables'!R:R,MATCH(B5,'Other data tables'!Q:Q,0)))*INDEX('Other data tables'!R:R,MATCH(B7,'Other data tables'!Q:Q,0))   <- as written in B8  fmt [$$]#,##0.00
        values: B=22.97518519
[10] A="Wage per county"
    B  ="Set at "&'Other data tables'!$AH$4&" times median salary data"   <- as written in B10
        values: B=Set at 2 times median salary data
[11] A="Country" | B="Sierra Leone"
[12] A="Median wage"
    B  =B13/2   <- as written in B12  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=240.69312
    C  entered values: C=644.9412
    D  =B12/C12   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.37320165
[13] A="CE charity wage ("
    B  =INDEX('Other data tables'!AH:AH,MATCH(B11,'Other data tables'!AG:AG,0))   <- as written in B13  fmt [$$]#,##0
        values: B=481.38624
[15] A="Medicine prices"
[16] A="https://mshpriceguide.org/en/drug-search-page-2/"
[17] A="https://msh.org/wp-content/uploads/2020/03/msh-2015-international-medical-products-price-guide.pdf"
[19] A="Infalation calculator"
[20] A="https://www.in2013dollars.com/us/inflation/2008?amount=1"
[23] A="STANDARD INPUTS"
[25] A="Discount rate" | D="Source:" | E="https://docs.google.com/document/d/1g2tf7Fu8-iG_8TgnJkEx9G5TlEyrcv7PXPokmPZaUMc/edit"
    B  entered values: B=0.04  fmt 0%
[27] A="Age of death" | B="DALYs (weighted)" [note] | D="Source" | E="https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJC4/edit#gid=324518670"
[28]
    A:B  entered values: A=0, B=33.07
[29]
    A:B  entered values: A=5, B=36.53
[30]
    A:B  entered values: A=15, B=36.9
[31]
    A:B  entered values: A=30, B=29.77
[32]
    A:B  entered values: A=45, B=20.41
[33]
    A:B  entered values: A=60, B=11.85
[34]
    A:B  entered values: A=70, B=7.09
[36] A="GiveWell moral weights" | D="Source" | E="https://docs.google.com/document/d/1hOQf6Ug1WpoicMyFDGoqH7tmf3Njjc15Z1DGERaTbnI/edit#"
[37] A="Conversion from one year of doubled consumption to DALYs"
    B  =1/2.3   <- as written in B37  fmt #,##0.000
        values: B=0.4347826087
[38] A="Example increase in income"
    B  entered values: B=0.05  fmt 0%
[39] A="Example conversion calculation" | C="see formula in the cell"
    B  =B37*(ln(1+B38)/ln(2))   <- as written in B39  fmt 0.0000
        values: B=0.0306040556
[42] A="NB older sources used a coefficient of 2.8" | D="Source" | E="https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
```
