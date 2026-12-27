# Propopotoff et al. 2018

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="4 months" | C="9 months" | D="16 months" | E="21 months" | F="Average" | G="Source"
    A  =HYPERLINK("https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(18)30427-6/fulltext","Propopotoff et al. 2018, Table 2")   <- as written in A2
        values: A=Propopotoff et al. 2018, Table 2
[3] A="Prevalence"
[4] A="No PBO LLIN" | G="Propopotoff et al. 2018, Table 2"
    B:E  entered values: B=0.47, C=0.42, D=0.47, E=0.62  fmt 0.00%
    F  =average(B4:E4)   <- as written in F4  fmt 0.00%
        values: F=0.495
[5] A="PBO LLIN" | G="Propopotoff et al. 2018, Table 2"
    B:E  entered values: B=0.41, C=0.29, D=0.32, E=0.45  fmt 0.00%
    F  =average(B5:E5)   <- as written in F5  fmt 0.00%
        values: F=0.3675
[6] A="No IRS" | G="Propopotoff et al. 2018, Table 2"
    B:E  entered values: B=0.51, C=0.44, D=0.44, E=0.57  fmt 0.00%
    F  =average(B6:E6)   <- as written in F6  fmt 0.00%
        values: F=0.49
[7] A="IRS" | G="Propopotoff et al. 2018, Table 2"
    B:E  entered values: B=0.38, C=0.28, D=0.35, E=0.49  fmt 0.00%
    F  =average(B7:E7)   <- as written in F7  fmt 0.00%
        values: F=0.375
[9] A="Standard LLIN" | G="Propopotoff et al. 2018, Table 2"
    B:E  entered values: B=0.55, C=0.55, D=0.53, E=0.68  fmt 0.00%
    F  =average(B9:E9)   <- as written in F9  fmt 0.00%
        values: F=0.5775
[10] A="PBO LLIN" | G="Propopotoff et al. 2018, Table 2"
    B:E  entered values: B=0.46, C=0.31, D=0.35, E=0.46  fmt 0.00%
    F  =average(B10:E10)   <- as written in F10  fmt 0.00%
        values: F=0.395
[11] A="Standard LLIN plus IRS" | G="Propopotoff et al. 2018, Table 2"
    B:E  entered values: B=0.39, C=0.29, D=0.4, E=0.55  fmt 0.00%
    F  =average(B11:E11)   <- as written in F11  fmt 0.00%
        values: F=0.4075
[12] A="PBO LLIN plus IRS" | G="Propopotoff et al. 2018, Table 2"
    B:E  entered values: B=0.37, C=0.26, D=0.29, E=0.44  fmt 0.00%
    F  =average(B12:E12)   <- as written in F12  fmt 0.00%
        values: F=0.34
[14] A="Relative risk"
[16] A="PBO vs. no PBO" | G="Calc"
    B:E  =B5/B4   <- as written in B16  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.8723404255, C=0.6904761905, D=0.6808510638, E=0.7258064516
    F  =average(B16:E16)   <- as written in F16  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=0.7423685329
[17] A="PBO with IRS vs no PBO with IRS" | G="Calc"
    B:E  =B12/B11   <- as written in B17  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.9487179487, C=0.8965517241, D=0.725, E=0.8
    F  =average(B17:E17)   <- as written in F17  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=0.8425674182
[18] A="PBO without IRS vs. no PBO without IRS" | G="Calc"
    B:F  =B10/B9   <- as written in B18  fmt #,##0.00
        values: B=0.8363636364, C=0.5636363636, D=0.6603773585, E=0.6764705882, F=0.683982684
[20] A="Proportion of residents declaring to use a LLIN (any LLIN) the previous night"
[21] A="Standard LLIN" | G="Propopotoff et al. 2018, Table S1"
    B:E  entered values: B=0.75, C=0.8, D=0.68, E=0.62  fmt 0.00%
    F  =average(B21:E21)   <- as written in F21  fmt 0.00%
        values: F=0.7125
[22] A="PBO LLIN" | G="Propopotoff et al. 2018, Table S1"
    B:E  entered values: B=0.78, C=0.78, D=0.58, E=0.54  fmt 0.00%
    F  =average(B22:E22)   <- as written in F22  fmt 0.00%
        values: F=0.67
[23] A="Standard LLIN plus IRS" | G="Propopotoff et al. 2018, Table S1"
    B:E  entered values: B=0.76, C=0.76, D=0.61, E=0.53  fmt 0.00%
    F  =average(B23:E23)   <- as written in F23  fmt 0.00%
        values: F=0.665
[24] A="PBO LLIN plus IRS" | G="Propopotoff et al. 2018, Table S1"
    B:E  entered values: B=0.79, C=0.77, D=0.62, E=0.54  fmt 0.00%
    F  =average(B24:E24)   <- as written in F24  fmt 0.00%
        values: F=0.68
[26] A="Proportion of study LLIN (study LLIN/any LLIN)"
[27] A="Standard LLIN" | G="Propopotoff et al. 2018, Table S1"
    B:E  entered values: B=0.92, C=0.95, D=0.92, E=0.82  fmt 0.00%
    F  =average(B27:E27)   <- as written in F27  fmt 0.00%
        values: F=0.9025
[28] A="PBO LLIN" | G="Propopotoff et al. 2018, Table S1"
    B:E  entered values: B=0.93, C=0.94, D=0.91, E=0.77  fmt 0.00%
    F  =average(B28:E28)   <- as written in F28  fmt 0.00%
        values: F=0.8875
[29] A="Standard LLIN plus IRS" | G="Propopotoff et al. 2018, Table S1"
    B:E  entered values: B=0.95, C=0.93, D=0.9, E=0.79  fmt 0.00%
    F  =average(B29:E29)   <- as written in F29  fmt 0.00%
        values: F=0.8925
[30] A="PBO LLIN plus IRS" | G="Propopotoff et al. 2018, Table S1"
    B:E  entered values: B=0.94, C=0.93, D=0.9, E=0.69  fmt 0.00%
    F  =average(B30:E30)   <- as written in F30  fmt 0.00%
        values: F=0.865
[32] A="Proportion of residents sleeping under study LLIN the previous night"
[33] A="Standard LLIN" | G="Calc"
    B:E  =B21*B27   <- as written in B33  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.69, C=0.76, D=0.6256, E=0.5084
    F  =average(B33:E33)   <- as written in F33  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.646
[34] A="PBO LLIN" | G="Calc"
    B:E  =B22*B28   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.7254, C=0.7332, D=0.5278, E=0.4158
    F  =average(B34:E34)   <- as written in F34  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.60055
[35] A="Standard LLIN plus IRS" | G="Calc"
    B:E  =B23*B29   <- as written in B35  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.722, C=0.7068, D=0.549, E=0.4187
    F  =average(B35:E35)   <- as written in F35  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.599125
[36] A="PBO LLIN plus IRS" | G="Calc"
    B:E  =B24*B30   <- as written in B36  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.7426, C=0.7161, D=0.558, E=0.3726
    F  =average(B36:E36)   <- as written in F36  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.597325
[38] A="Average coverage from all surveys and all groups"
    B  =average(F33:F36)   <- as written in B38  fmt 0.00%
        values: B=0.61075
[40] A="Estimated effect if all nets were used" | C="Assumes no IRS"
    B  =(F18-(1-B38))/B38   <- as written in B40  fmt #,##0.00
        values: B=0.4825750045
```
