# No Means No Worldwide

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="No Means No Worldwide (NMNW) cost-effectiveness analysis" | B="Conservative estimate" | C="Best guess estimate" | D="Optimistic estimate" | E="Sources"
[2] A="Prevention of sexual assaults" [note]
[3] A="Reduction in school sexual violence incidence rate (cases of sexual violence per person-year)"
    B  entered values: B=0.037
    C  =(0.179-0.111)-(0.143-0.14)   <- as written in C3  (pattern 1 of 5 in this row)
        values: C=0.065
    D  =(0.246-0.092*(12/10))-(0.242-0.231*(12/10))   <- as written in D3  (pattern 2 of 5 in this row)
        values: D=0.1708
    E  =HYPERLINK("https://link.springer.com/article/10.1007/s11121-016-0701-0","Baiocchi et al. (2017)")   <- as written in E3  (pattern 3 of 5 in this row)
        values: E=Baiocchi et al. (2017)
    F  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pubmed/24733880","Sarnquist et al. (2014)")   <- as written in F3  (pattern 4 of 5 in this row)
        values: F=Sarnquist et al. (2014)
    G  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pubmed/23727500","Sinclair et al. (2013)")   <- as written in G3  (pattern 5 of 5 in this row)
        values: G=Sinclair et al. (2013)
[4] A="Yearly retention rate of benefits" [note] | E="Estimate" | G="Private correspondence with NMNW, 20 September 2018"
    B:D  entered values: B=0, C=0.5, D=0.7  fmt 0.00%
    F  =HYPERLINK("http://journals.sagepub.com/doi/pdf/10.1177/0361684317690119","Senn et al. (2017)")   <- as written in F4  fmt 0
        values: F=Senn et al. (2017)
[5] A="Total present value of reduction in school sexual violence incidence (cases of sexual violence per person)" | E="Calculation"
    B:D  =1/(1-B4)*B3   <- as written in B5  fmt 0.00
        values: B=0.037, C=0.13, D=0.5693333333
[6] A="Adjustment for NMNW's activities for which we do not yet have evidence" | E="Subjective input" | F="Private correspondence with NMNW, 17 August 2018"
    C  entered values: C=0.5
[7] A="Adjustment for NMNW's indirect role in causing the intervention to be delivered" | E="Subjective input"
    B:D  entered values: B=0.5, C=1, D=1.5
[8] A="Cost per girl taught (USD)" | E="Private correspondence with NMNW, 17 August 2018" | F="Private correspondence with NMNW, 28 June 2018"
    B:D  entered values: B=7, C=4, D=4
[9] A="Cost per case of sexual assault prevented (USD)" | E="Calculation"
    B  =B8/(B5*C6*B7)   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0
        values: B=756.7567568
    C  =C8/(C5*C6*C7)   <- as written in C9  (pattern 2 of 3 in this row)  fmt 0
        values: C=61.53846154
    D  =D8/(D5*C6*D7)   <- as written in D9  (pattern 3 of 3 in this row)  fmt 0
        values: D=9.367681499
```
