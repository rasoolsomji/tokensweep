# Europe PTSD prevalence estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Sources"
[2] A="US PTSD lifetime prevalence" | D="National Institute of Mental Health"
    C  entered values: C=0.068  fmt 0.00%
[3] A="US PTSD yearly prevalence" [note] | D="National Institute of Mental Health"
    C  entered values: C=0.036  fmt 0.00%
[6] A="Countries with Phase 3 sites" [note] | B="Population" | C="Yearly PTSD prevalence" | D="Lifetime PTSD prevalence" | E="Estimated yearly PTSD prevalence from lifetime prevalence" | F="Sources"
[7] A="Czech Republic" | F="Worldometers" | G="Formáneka et al. 2019"
    B  entered values: B=10708981  fmt #,##0
    C  entered values: C=0.0096  fmt 0.00%
[8] A="Finland"
    B  entered values: B=5540720  fmt #,##0
[9] A="Germany" | G="GlobalData" | H="Burri and Maercker 2014"
    B  entered values: B=83783942  fmt #,##0
    C:D  entered values: C=0.016, D=0.0231  fmt 0.00%
    E  =C$3/C$2*D9   <- as written in E9  fmt 0.00%
        values: E=0.01222941176
[10] A="Netherlands" | H="Burri and Maercker 2014"
    B  entered values: B=17134872  fmt #,##0
    D  entered values: D=0.033  fmt 0.00%
    E  =C$3/C$2*D10   <- as written in E10  fmt 0.00%
        values: E=0.01747058824
    C  EMPTY (no value, no formula)
[11] A="Norway" | G="Lassemo et al. 2017, Heir et al. 2019" | H="Lassemo et al. 2017"
    B  entered values: B=5421241  fmt #,##0
    C  =average((1.7%+1%)/2,(3.8%+8.5%)/2)   <- as written in C11  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.0375
    D  =(4.3%+1.4%)/2   <- as written in D11  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.0285
    E  =C$3/C$2*D11   <- as written in E11  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.01508823529
[12] A="Portugal" | H="Cardos et al. 2019"
    B  entered values: B=10196709  fmt #,##0
    D  =69%*6.9%   <- as written in D12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.04761
    E  =C$3/C$2*D12   <- as written in E12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.02520529412
    C  EMPTY (no value, no formula)
[13] A="United Kingdom" | G="GlobalData" | H="Burri and Maercker 2014"
    B  entered values: B=67886011  fmt #,##0
    C:D  entered values: C=0.02, D=0.03  fmt 0.00%
    E  =C$3/C$2*D13   <- as written in E13  fmt 0.00%
        values: E=0.01588235294
[14] A="Population-weighted average"
    C  =sumproduct(B7:B13,C7:C13)/(B13+B11+B9+B7)   <- as written in C14  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.01790442738
    D  =sumproduct(D9:D13,B9:B13)/sum(B9:B13)   <- as written in D14  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.02807359802
    E  =C$3/C$2*D14   <- as written in E14  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.01486249307
[15] A="Estimated yearly PTSD prevalence"
    C  =(C14*(B13+B11+B9+B7)+E14*sum(B9:B13))/(B13+B11+B9+B7+sum(B9:B13))   <- as written in C15  fmt 0.00%
        values: C=0.0163116806
[17] A="Countries without Phase 3 sites" | C="Yearly PTSD prevalence" | D="Lifetime PTSD prevalence" | E="Estimated yearly PTSD prevalence from lifetime prevalence" | F="Sources"
[18] A="Belgium" | F="Worldometers" | G="GlobalData" | H="Burri and Maercker 2014"
    B  entered values: B=11589623  fmt #,##0
    D  entered values: D=0.0076  fmt 0.00%
    E  =C$3/C$2*D18   <- as written in E18  fmt 0.00%
        values: E=0.004023529412
    C  EMPTY (no value, no formula)
[19] A="Bulgaria"
    B  entered values: B=6948445  fmt #,##0
    D  entered values: D=0.0094  fmt 0.00%
    E  =C$3/C$2*D19   <- as written in E19  fmt 0.00%
        values: E=0.004976470588
    C  EMPTY (no value, no formula)
[20] A="Croatia"
    B  entered values: B=4105267  fmt #,##0
    D  entered values: D=0.067  fmt 0.00%
    E  =C$3/C$2*D20   <- as written in E20  fmt 0.00%
        values: E=0.03547058824
    C  EMPTY (no value, no formula)
[21] A="France"
    B  entered values: B=65273511  fmt #,##0
    C:D  entered values: C=0.033, D=0.0232  fmt 0.00%
    E  =C$3/C$2*D21   <- as written in E21  fmt 0.00%
        values: E=0.01228235294
[22] A="Italy"
    B  entered values: B=60461826  fmt #,##0
    C:D  entered values: C=0.005, D=0.0073  fmt 0.00%
    E  =C$3/C$2*D22   <- as written in E22  fmt 0.00%
        values: E=0.003864705882
[23] A="Romania"
    B  entered values: B=19237691  fmt #,##0
    D  entered values: D=0.0038  fmt 0.00%
    E  =C$3/C$2*D23   <- as written in E23  fmt 0.00%
        values: E=0.002011764706
    C  EMPTY (no value, no formula)
[24] A="Spain"
    B  entered values: B=46754778  fmt #,##0
    C:D  entered values: C=0.004, D=0.0056  fmt 0.00%
    E  =C$3/C$2*D24   <- as written in E24  fmt 0.00%
        values: E=0.002964705882
[25] A="Population-weighted average"
    C  =sumproduct(C21:C24,B21:B24)/(B24+B22+B21)   <- as written in C25  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.01532467008
    D  =sumproduct(D18:D24,B18:B24)/sum(B18:B24)   <- as written in D25  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.01268405888
    E  =C$3/C$2*D25   <- as written in E25  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.006715089995
[26] A="Estimated yearly PTSD prevalence"
    C  =(C25*(B24+B22+B21)+E25*sum(B18:B24))/(B24+B22+B21+sum(B18:B24))   <- as written in C26  fmt 0.00%
        values: C=0.01055384985
```
