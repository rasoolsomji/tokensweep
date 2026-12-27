# Coverage increase guess

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="India: EvAc best guess"
[2] B="Yearly increase in coverage from baseline with IFA (percentage point)" | C="Yearly increase in coverage from baseline without IFA (percentage point)" | D="Source 1" | E="Source 2"
[3] A="EvAc best guess" | D=""The estimated coverage increases attributable to the IFA program have been calculated based on historical DtW data over time. Please find this analysis here. Based on this analysis, we have assumed 7 percentage point annual increases in IFA coverage over a three year period. We are assuming that this assumption is still valid and applicable to the period following the resumption of school and AWC…" | E="Evidence Action, IFA CEA, 2022 (unpublished)"
    B  entered values: B=0.07  fmt 0.0%
    C  entered values: C=0.02  fmt 0%
[4] A="Is EvAc's best guess more optimistic than sense check?"
    B  =if(B3>B12,"Yes", "No")   <- as written in B4  (pattern 1 of 2 in this row)
        values: B=No
    C  =if(C3>H11,"Yes", "No")   <- as written in C4  (pattern 2 of 2 in this row)
        values: C=No
[6] A="India: EvAc best guess sense check"
[7] B="Yearly increase in coverage from baseline with IFA (pp)" | C="Weight" | D="Source" | H="Yearly increase in coverage from baseline w/o IFA (pp)" | I="Weight" | J="Source" | K="Weighted average"
[8] A="Coverage validation surveys" | D="GiveWell, IFA, Coverage increase calculations (unpublished)" | G="Anemia Mukt Bharat (AMB) data" | J="GiveWell, IFA, Coverage increase calculations (unpublished)"
    B:C,H  entered values: B=0.08, C=0.4, H=0  fmt 0%
    I  =1/3   <- as written in I8  fmt 0%
        values: I=0.3333333333
    E:F  EMPTY (no value, no formula)
[9] A="Anemia Mukt Bharat (AMB) data" | D="GiveWell, IFA, Coverage increase calculations (unpublished)" | G="Syphilis" | J="See"Misc calcs" tab"
    B:C  entered values: B=0.01, C=0.2  fmt 0%
    H  ='Misc calcs'!B8   <- as written in H9  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.06555555556
    I  =1/3   <- as written in I9  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.3333333333
    E:F  EMPTY (no value, no formula)
[10] A="Syphilis" | D="See"Misc calcs" tab" | G="Government officials" | J="See"Misc calcs" tab"
    B  ='Misc calcs'!B5   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1175
    C  entered values: C=0.2  fmt 0%
    H  ='Misc calcs'!C16   <- as written in H10  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.0375
    I  =1/3   <- as written in I10  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.3333333333
    E:F  EMPTY (no value, no formula)
[11] A="Government officials" | D="See"Misc calcs" tab" | G="Total"
    B  ='Misc calcs'!B16   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.146
    C  entered values: C=0.2  fmt 0%
    H  =sumproduct(H8:H10,I8:I10)   <- as written in H11  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.03435185185
    I  =sum(I8:I10)   <- as written in I11  (pattern 3 of 3 in this row)  fmt 0%
        values: I=1
    E:F  EMPTY (no value, no formula)
[12] A="Total"
    B  =SUMPRODUCT(B8:B11,C8:C11)   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.0867
    C  =SUM(C8:C11)   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
```
