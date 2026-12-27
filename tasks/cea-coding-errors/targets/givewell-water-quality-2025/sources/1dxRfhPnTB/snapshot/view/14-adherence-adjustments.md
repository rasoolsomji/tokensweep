# Adherence adjustments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adherence in trials underlying Kremer et al. meta-analysis vs. DSW and ILC"
[3] A="Weighted average adherence in Kremer et al. meta-analysis trials"
    B  =B53   <- as written in B3  fmt 0%
        values: B=0.5155973366
[6] A="DSW adherence adjustment" | B="Kenya" | C="Uganda" | D="Malawi"
[7] A="% of households whose water tests positive for free chlorine" [note]
    B:D  entered values: B=0.45, C=0.56, D=0.6  fmt 0%
[8] A="% of households that self-report using dispensers" [note]
    B:D  entered values: B=0.6086, C=0.6137, D=0.6853  fmt 0%
[9] A="% of households that self-report using chlorination methods other than dispensers" [note]
    B:D  entered values: B=0.0092, C=0.0093, D=0.0043  fmt 0.00%
[10] A="% of households that self-report chlorinating water"
    B:D  =B8+B9   <- as written in B10  fmt 0%
        values: B=0.6178, C=0.623, D=0.6896
[11] A="% of households whose water tests positive for total chlorine" [note]
    B:D  entered values: B=0.49, C=0.6, D=0.65  fmt 0%
[12] A="Adjustment for self-report bias" [note]
    B:D  =B11/B10   <- as written in B12  fmt #,##0.00
        values: B=0.7931369375, C=0.963081862, D=0.942575406
[13] A="% of chlorinated water that was chlorinated via dispensers use"
    B:D  =B8/(B8+B9)   <- as written in B13  fmt 0%
        values: B=0.9851084493, C=0.9850722311, D=0.9937645012
[14] A="% of households using a water point with a dispenser that use dispensers"
    B:D  =B7*B13   <- as written in B14  fmt 0%
        values: B=0.4432988022, C=0.5516404494, D=0.5962587007
[15] A="% of households that would treat water in the absence of dispensers"
    B:D  =B41   <- as written in B15  fmt 0.0%
        values: B=0.2235913547, C=0.1719174612, D=0.07854037962
[16] A="% of households that self-report non-dispenser water treatment" [note]
    B:D  entered values: B=0.0406, C=0.0261, D=0.0071  fmt 0%
[17] A="% of households that use non-dispenser water treatment, adjusted for self-report bias"
    B:D  =B16*B12   <- as written in B17  fmt 0.0%
        values: B=0.03220135966, C=0.0251364366, D=0.006692285383
[18] A="Increase in water treatment as a result of dispensers, percentage points" [note]
    B:D  =B14-B15+B17   <- as written in B18  fmt 0%
        values: B=0.2519088071, C=0.4048594249, D=0.5244106065
[19] A="Adherence adjustment for DSW"
    B  =B18/B$3   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.4885766261
    C  =C18/B$3   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.7852240424
    D  =D18/B$3   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.017093319
[21] A="ILC adherence adjustment" | B="Kenya"
[22] A="Adherence in Pickering et al. 2019 (free chlorine rate of samples)"
    B  entered values: B=0.8  fmt 0%
[23] A="% of households that would treat water in the absence of dispensers"
    B  =B41   <- as written in B23  fmt 0%
        values: B=0.2235913547
[24] A="% of households that use non-dispenser water treatment, adjusted for self-report bias"
    B  =B17   <- as written in B24  fmt 0.0%
        values: B=0.03220135966
[25] A="Increase in water treatment as a result of ILC" [note]
    B  =B22-B23+B24   <- as written in B25  fmt 0%
        values: B=0.6086100049
[26] A="Adjustment for lower ILC adherence with higher Cl level" [note]
    B  entered values: B=0.9  fmt #,##0.00
[27] A="Adherence adjustment for ILC"
    B  =(B25/B3)*B26   <- as written in B27  fmt #,##0.00
        values: B=1.062358095
[30] A="Calculations for counterfactual water treatment in DSW and ILC" | B="Kenya" [note] | C="Uganda" [note] | D="Malawi" [note]
[31] A="Self-reported water treatment rate, all methods, DSW baseline"
    B:D  entered values: B=0.294, C=0.0872, D=0  fmt 0.0%
[32] A="Adjustment for self-report bias"
    B:D  =B12   <- as written in B32  fmt #,##0.00
        values: B=0.7931369375, C=0.963081862, D=0.942575406
[33] A="Adjusted counterfactual water treatment rate, all methods, DSW"
    B:D  =B31*B32   <- as written in B33  fmt 0.0%
        values: B=0.2331822596, C=0.08398073836, D=0
[34] A="Self-reported water treatment rate, rural, all "appropriate" methods, DHS" [note]
    B:D  entered values: B=0.442, C=0.442, D=0.273  fmt 0.0%
[35] A="% of people treating water, Uganda mean" [note]
    B:D  entered values: B=0.498, C=0.498, D=0.498  fmt 0.0%
[36] A="% of people treating water, Uganda region tentatively prioritized by DSW" [note]
    B:D  entered values: B=0.304, C=0.304, D=0.304  fmt 0.0%
[37] A="Adjustment for national DHS data overestimating water treatment rates in DSW regions" [note]
    B:D  =B36/B35   <- as written in B37  fmt #,##0.00
        values: B=0.6104417671, C=0.6104417671, D=0.6104417671
[38] A="Adjusted counterfactual water treatment rate, all "appropriate" methods, DHS"
    B:D  =B34*B32*B37   <- as written in B38  fmt 0.0%
        values: B=0.2140004498, C=0.259854184, D=0.1570807592
[39] A="Weight assigned to DSW estimate" [note]
    B:D  entered values: B=1, C=1, D=1
[40] A="Weight assigned to DHS estimate" [note]
    B:D  entered values: B=1, C=1, D=1
[41] A="Adjusted counterfactual water treatment rate, weighted average of DSW and DHS"
    B:D  =(B33*B39+B38*B40)/(B39+B40)   <- as written in B41  fmt 0.0%
        values: B=0.2235913547, C=0.1719174612, D=0.07854037962
[44] A="Water treatment coverage in Kremer et al. trials" | B="Intervention coverage (minus counterfactual water treatment coverage)" [note] | C="Adjusted study weight"
[45] A="Reller 2003"
    B  entered values: B=0.38  fmt 0%
    C  ='Mortality effect size'!Q4   <- as written in C45  fmt 0%
        values: C=0.01955927109
[46] A="Boisson 2013"
    B  entered values: B=0.3  fmt 0%
    C  ='Mortality effect size'!Q5   <- as written in C46  fmt 0%
        values: C=0.01232972125
[47] A="Luby 2018"
    B  entered values: B=0.805  fmt 0%
    C  ='Mortality effect size'!Q6   <- as written in C47  fmt 0%
        values: C=0.2723990425
[48] A="Null 2018"
    B  entered values: B=0.2775  fmt 0%
    C  ='Mortality effect size'!Q7   <- as written in C48  fmt 0%
        values: C=0.4548633439
[49] A="Humphrey 2019"
    B  entered values: B=0.66  fmt 0%
    C  ='Mortality effect size'!Q8   <- as written in C49  fmt 0%
        values: C=0.2408486213
[50] A="Total weight"
    C  =SUM(C45:C49)   <- as written in C50  fmt 0%
        values: C=1
[53] A="Weighted average adherence"
    B  =SUMPRODUCT(B45:B49,C45:C49)   <- as written in B53  fmt 0%
        values: B=0.5155973366
```
