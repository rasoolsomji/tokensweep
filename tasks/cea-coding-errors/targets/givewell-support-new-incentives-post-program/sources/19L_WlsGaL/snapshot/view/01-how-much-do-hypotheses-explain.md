# How much do hypotheses explain

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Parameter" | C="Value" | D="Source"
[2] B="Test sensitivity" | D="We are unable to share the source for this estimate"
    C  =0.86   <- as written in C2  fmt 0%
        values: C=0.86
[3] B="Vaccine effectiveness, accounting for vaccine age and doses in Nigeria" | D="Calc"
    C  =average(C15,C17)   <- as written in C3  fmt 0%
        values: C=0.708
[4] B="False report best guess" | D="Best guess"
    C  entered values: C=0.15  fmt 0%
[5] B="Children who were immune because of acquiring infection" | D="Best guess, based on: "In Nigeria, 21% of measles patients develop disease before being vaccinated at 9 months of age." https://www.sciencedirect.com/science/article/pii/S0264410X00004552?via%3Dihub#! "People w/ previous measles infection would be expected to have highest antibody levels" https://docs.google.com/document/d/1y_KqhupK_1m4iT50xCaCVdwQtvEu8bFP7mb8vgtzQPc/edit# "All the infants screene…"
    C  entered values: C=0.05  fmt 0%
[6] B="Expected test results accounting for best guess of (i) test sensitivity, (ii) age (iii) doses (iv) false report best guess (v) immunity acquired before vaccine" | D="Calc"
    C  =C2*(((1-C5)*(1-C4)*C3)+C5)   <- as written in C6  fmt 0%
        values: C=0.5346706
[7] B="Rate testing positive, among those reporting vaccine"
    C  entered values: C=0.22  fmt 0%
[8] B="Gap between observed test results and expected test results" | D="Calc"
    C  =if(C6-C7>0,C6-C7,0)   <- as written in C8  fmt 0%
        values: C=0.3146706
[10] B="What would test sensitivity in this specific population have to be to explain results, assuming VE is as reported in the literature" | D="Calc"
    C  =C7/((C3*((1-C4-C5))+C5))   <- as written in C10  fmt 0%
        values: C=0.3569110967
[11] B="What would VE have to be to explain results, assuming test sensitivity is as reported"
    C  =(C7-(C2*C5))/(C2*(1-C4-C5))   <- as written in C11  fmt 0%
        values: C=0.2572674419
[14] A="Vaccine effectiveness, accounting for vaccine age and doses in Nigeria, est. 1"
[15] D="Uzicanin and Zimmerman 2011"
    C  entered values: C=0.73  fmt 0%
[16] A="Vaccine effectiveness, accounting for vaccine age and doses in Nigeria, est. 1"
[17] B="Test results, among infants receiving measles immunization in Ilorin, Kwara State, Nigeria" | D="Fowotade et al. 2015"
    C  entered values: C=0.686  fmt 0%
```
