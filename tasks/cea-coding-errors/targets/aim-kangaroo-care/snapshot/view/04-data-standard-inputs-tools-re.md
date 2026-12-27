# Data Standard inputs  tools  re

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="TOOLS & RESOURCES" | G="DATA TABLES"
[3] A="Cost comparison based on PPP adjustments"
[4] A="If you have the costs of a treatment in a HIC you can use this adjust the cost for a LIC setting"
[5] A="High income country" | B="United States of America"
[6] A="Cost in high income country (USD)"
    B  entered values: B=350  fmt [$$]#,##0.00
[7] A="Low income county"
[8] A="Cost in low income country (USD)"
    B  =(B6/INDEX('Data Other data tables'!R:R,MATCH(B5,'Data Other data tables'!Q:Q,0)))*INDEX('Data Other data tables'!R:R,MATCH(B7,'Data Other data tables'!Q:Q,0))   <- as written in B8
        values: B=#N/A
[10] A="Wage per county"
    B  ="Set at "&'Data Other data tables'!$AH$4&" times median salary data"   <- as written in B10
        values: B=Set at 2 times median salary data
[11] A="Country"
[12] A="Median wage"
    B  =B13/2   <- as written in B12
        values: B=#N/A
[13] A="CE charity wage ("
    B  =INDEX('Data Other data tables'!AH:AH,MATCH(B11,'Data Other data tables'!AG:AG,0))   <- as written in B13
        values: B=#N/A
[15] A="Medicine prices"
[16] A="https://mshpriceguide.org/en/drug-search-page-2/"
[17] A="https://msh.org/wp-content/uploads/2020/03/msh-2015-international-medical-products-price-guide.pdf"
[19] A="Inflation calculator"
[20] A="https://www.in2013dollars.com/us/inflation/2008?amount=1"
[23] A="STANDARD INPUTS"
[25] A="Discount rate (health benefits)"
    B  entered values: B=0.014  fmt 0.0%
[26] A="Discount rate (non-health benefits)" | D="Source:" | E="https://docs.google.com/document/d/1g2tf7Fu8-iG_8TgnJkEx9G5TlEyrcv7PXPokmPZaUMc/edit"
    B  entered values: B=0.04  fmt 0%
[27] A="Discount rate (costs)"
    B  entered values: B=0.04  fmt 0%
[29] A="Age of death" | B="DALYs (weighted)" [note] | D="Source" | E="https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJC4/edit#gid=324518670"
[30]
    A:B  entered values: A=0, B=33.07
[31]
    A:B  entered values: A=5, B=36.53
[32]
    A:B  entered values: A=15, B=36.9
[33]
    A:B  entered values: A=30, B=29.77
[34]
    A:B  entered values: A=45, B=20.41
[35]
    A:B  entered values: A=60, B=11.85
[36]
    A:B  entered values: A=70, B=7.09
[38] A="GiveWell moral wights" | D="Source" | E="https://docs.google.com/document/d/1hOQf6Ug1WpoicMyFDGoqH7tmf3Njjc15Z1DGERaTbnI/edit#"
[39] A="Conversion from one year of doubled consumption to DALYs"
    B  =1/2.3   <- as written in B39  fmt #,##0.000
        values: B=0.4347826087
[40] A="Example increase in income"
    B  entered values: B=0.05  fmt 0%
[41] A="Example conversion calculation" | C="see formula in the cell"
    B  =B39*(ln(1+B40)/ln(2))   <- as written in B41  fmt 0.0000
        values: B=0.0306040556
[44] A="NB older sources used a coefficient of 2.8" | E="https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
```
