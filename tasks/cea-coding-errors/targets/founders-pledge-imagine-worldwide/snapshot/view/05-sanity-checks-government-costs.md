# Sanity Checks Government costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Variable" | B="Value" | C="Source" | D="Notes"
[2] A="number of students served" | C="Budget tab"
    B  ='Budget inputs'!B2   <- as written in B2  fmt #,##0
        values: B=3446189
[3] A="number of support personnel" | C="https://drive.google.com/file/d/1y-66E5spzbrenTR7S__chSUp-Ae-hteP/view?usp=sharing"
    B  =450+100+315+34   <- as written in B3
        values: B=899
[4] A="students served per employee" | C="https://docs.google.com/document/d/1JOlUPNuaedgFiF8Xkd8CbWsHFm05-fKdAJLr_eUd6TI/edit"
    B  =B2/B3   <- as written in B4  fmt 0
        values: B=3833.358176
[6] A="Salary of Government employee" | C="https://pdf.usaid.gov/pdf_docs/PA00TDPP.pdf" | D="Extrapolating forward from figure 8."
    B  entered values: B=2800  fmt "$"#,##0.00
[7] A="Multiplier for additional costs" | D="Includes guess at cost of cell phone plan, gasoline, benefits, and management costs to government."
    B  entered values: B=2
[8] A="Government cost per student-year during rampup" | C="calculation"
    B  =B6*B7/B4   <- as written in B8  fmt "$"#,##0.00
        values: B=1.460860098
[10] A="government cost per student" | C="Budget tab"
    B  ='Budget inputs'!H49   <- as written in B10  fmt "$"#,##0.00
        values: B=10.43900842
[11] A="Government program GD multiple" | C="Taking IW pre-government CEA, and adjusting upward for lower gov costs"
    B  =(CEA!B33*CEA!B6/CEA!B12)   <- as written in B11
        values: B=9.516734323
[12] A="GD multiple at which program becomes 0 counterfactual value" | C="Value of counterfactual spending"
    B  entered values: B=1
[13] A="Per student cost at which program becomes 0 value"
    B  =B10*B11/B12   <- as written in B13  fmt "$"#,##0.00
        values: B=99.34526976
[14] A="Additional per student government cost needed to get to 0 value"
    B  =B13-B10   <- as written in B14  fmt "$"#,##0.00
        values: B=88.90626134
[15] A="Government cost needed to get to 0 value as multiple of current spending" | C="This is a sanity check that under reasonable assumptions for additional government costs, the government phase of the program will not become a net-negative expected impact on our cost-effectiveness calculation. This confirms that as long as government employee costs are under 10x of what we should expect them to be, we do not have to worry about this effect."
    B  =(B14+B8)/B8   <- as written in B15
        values: B=61.8588471
```
