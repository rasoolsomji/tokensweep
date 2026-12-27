# School Spending effect size est

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study" | B="Measured effect size" | C="Effect after accounting for 1.5 years of fadeout (four year effect)" | D="impled 12 year effect if there were no fadeout" | E="source" | F="notes"
[2] A="Lafortune et al. (2018)" | E="Julien Lafortune, Jesse Rothstein, and Diane Whitmore Schanzenbach. School Finance Reform and the Distribution of Student Achievement. American Economic Journal: Applied Economics, 10(2):1–26, 4 2018. ISSN 1945-7782. doi: 10.1257/app.20160567." | F="1990s national school reform"
    B  =average(0.12,0.24)   <- as written in B2  (pattern 1 of 3 in this row)
        values: B=0.18
    C  =B2/(1-0.25*1.5)   <- as written in C2  (pattern 2 of 3 in this row)
        values: C=0.288
    D  =3*C2   <- as written in D2  (pattern 3 of 3 in this row)
        values: D=0.864
[3] A="Miller (2017)" | E="Corbin Miller. The Effect of Education Spending on Student Achievement: Evidence from Property Wealth and School Finance Rules. 2017." | F="State property value fall and rise"
    B  =average(0.07,0.09)   <- as written in B3  (pattern 1 of 3 in this row)
        values: B=0.08
    C  =B3/(1-0.25*1.5)   <- as written in C3  (pattern 2 of 3 in this row)
        values: C=0.128
    D  =3*C3   <- as written in D3  (pattern 3 of 3 in this row)
        values: D=0.384
[4] A="Gigliotti and Sorensen (2018)" | E="Philip Gigliotti and Lucy C. Sorensen. Educational resources and student achievement: Evidence from the Save Harmless provision in New York State. Economics of Education Review, 66: 167–182, 10 2018. ISSN 0272-7757. doi: 10.1016/J.ECONEDUREV.2018.08.004." | F="New York City enrollment decline"
    B  =average(0.042,0.047)   <- as written in B4  (pattern 1 of 3 in this row)
        values: B=0.0445
    C  =B4/(1-0.25*1.5)   <- as written in C4  (pattern 2 of 3 in this row)
        values: C=0.0712
    D  =3*C4   <- as written in D4  (pattern 3 of 3 in this row)
        values: D=0.2136
[6] A="Average"
    D  =average(D2:D4)   <- as written in D6
        values: D=0.4872
```
