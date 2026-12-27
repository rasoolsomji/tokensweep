# Simple BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Grant size"
    C  entered values: C=842000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[2] A="Number of people with fevers reached with mRDTs"
    C  =C1/Main!C8/1.08   <- as written in C2  fmt #,##0
        values: C=2607456.955
[3] A="Percentage of those reached that actually have malaria"
    C  =(Main!C29+Main!C30)/Main!C10   <- as written in C3  fmt 0%
        values: C=0.317449753
[4] A="Number of malaria cases reached"
    C  =C3*C2   <- as written in C4  fmt #,##0
        values: C=827736.5665
[5] A="Number of non-malaria cases reached"
    C  =C2-C4   <- as written in C5  fmt #,##0
        values: C=1779720.389
[7] B="For non-malaria cases..." | D="For malaria cases..."
[8] A="Percentage point increase in correct treatment with mRDTs"
    B  =Main!C57-Main!C43   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.29
    D  =Main!C48-Main!C37   <- as written in D8  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1054166667
[9] A="Efficacy of treatment"
    B  =Main!C44   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    D  =Main!C40   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.84
[10] A="Case fatality rate"
    B  =Main!C95   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0025
    D  =AVERAGE.WEIGHTED(Main!C78:C79,Main!C29:C30)   <- Google-only formula recovered from the export wrapper, as in D10; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.005795701939
[11] A="Deaths averted"
    B  =C5*B8*B9*B10   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0
        values: B=129.0297282
    D  =C4*D8*D9*D10   <- as written in D11  (pattern 2 of 2 in this row)  fmt 0
        values: D=424.8021922
[12] A="Share of mortality benefits"
    B  =B11/sum(B11,D11)   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2329763299
    D  =D11/sum(D11,B11)   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.7670236701
[14] A="Total deaths averted"
    C  =B11+D11   <- as written in C14  fmt 0
        values: C=553.8319203
[15] A="Cost per death averted"
    C  =C1/C14   <- as written in C15  fmt "$"#,##0
        values: C=1520.316849
[16] A="Average units of value per death averted"
    C  =sum(Main!C118:C119)/sum(Main!C111:C112)   <- as written in C16  fmt 0
        values: C=83.9595935
[17] A="Initial cost-effectiveness estimate"
    C  =C14*C16/C1/0.0033545   <- as written in C17  fmt 0
        values: C=16.46297893
[18] A="Adjustments"
    C  =sum(Main!C148:C153)   <- as written in C18  fmt 0%
        values: C=0.01075477622
[19] A="Final cost-effectiveness estimate"
    C  =C17*(1+Main!C148)*(1+Main!C149)*(1+Main!C150)*(1+Main!C151)*(1+Main!C152)*(1+Main!C153)   <- as written in C19  fmt 0
        values: C=13.63073897
```
