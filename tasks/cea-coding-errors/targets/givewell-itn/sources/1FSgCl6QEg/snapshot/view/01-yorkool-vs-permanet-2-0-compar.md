# Yorkool vs. PermaNet 2.0 compar

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Comparison of Yorkool LLIN to PermaNet 2.0"
[3] A="Direct comparison of Yorkool and PermaNet 2.0 performance 24 mos post-distribution - Madagascar 2015 distribution"
[5] A="Physical Survival" | C="Notes"
[6] A="Percentage of Yorkool nets surviving at 24 mos" | C="Literature input"
    B  ='Inputs - evidence on Yorkool pe'!D36   <- as written in B6  fmt 0.0%
        values: B=0.7035
[7] A="Percentage of PermaNet 2.0 comparison nets surviving at 24 mos" | C="Literature input"
    B  ='Inputs - evidence on Yorkool pe'!D40   <- as written in B7  fmt 0.0%
        values: B=0.4674586777
[9] A="Percentage of Yorkool nets given away, 24 mos" | C="Literature input"
    B  ='Inputs - evidence on Yorkool pe'!D35   <- as written in B9  fmt 0.0%
        values: B=0.276
[10] A="Percentage of Permanet 2.0 comparison nets given away, 24 mos" | C="Literature input"
    B  ='Inputs - evidence on Yorkool pe'!D41   <- as written in B10  fmt 0.0%
        values: B=0.604
[11] A="Percent of nets given away that are used elsewhere" [note] | C="Estimate - used to eliminate over-allocation and inaccurate self-reports from the count."
    B  entered values: B=0.5  fmt 0.0%
[13] A="Adjusted percentage of Yorkool nets surviving at 24 mos" | C="Calculation to adjust for nets given away used elsewhere"
    B  =B6+(1-B6)*B9*B11   <- as written in B13  fmt 0.0%
        values: B=0.744417
[14] A="Adjusted percentage of PermaNet 2.0 comparison nets surviving at 24 mos" | C="Calculation to adjust for nets given away used elsewhere"
    B  =B7+(1-B7)*B10*B11   <- as written in B14  fmt 0.0%
        values: B=0.628286157
[16] A="Percentage of Yorkool nets rated "too torn", 24 mos" | C="Literature input"
    B  ='Inputs - evidence on Yorkool pe'!D15   <- as written in B16  fmt 0.0%
        values: B=0.3365
[17] A="Percentage of PermaNet 2.0 comparison nets rated "too torn", 24 mos" | C="Literature input"
    B  ='Inputs - evidence on Yorkool pe'!D43   <- as written in B17  fmt 0.0%
        values: B=0.18725
[19] A="Percentage of Yorkool nets surviving in serviceable condition, 24 mos" | C="Calculation. Note that 'too torn' nets are expressed as a fraction of surviving nets rather than a fraction of nets originally distributed."
    B  =B6*(1-B16)   <- as written in B19  fmt 0.0%
        values: B=0.46677225
[20] A="Percentage of PermaNet 2.0 comparison nets surviving in serviceable condition, 24 mos" | C="Calculation. Note that 'too torn' nets are expressed as a fraction of surviving nets rather than a fraction of nets originally distributed."
    B  =B7*(1-B17)   <- as written in B20  fmt 0.0%
        values: B=0.3799270403
[22] A="Adjusted percentage of Yorkool nets surviving in serviceable condition, 24 mos" | C="Calculation to adjust for nets given away used elsewhere"
    B  =B13*(1-B16)   <- as written in B22  fmt 0.0%
        values: B=0.4939206795
[23] A="Adjusted percentage of PermaNet 2.0 comparison nets surviving in serviceable condition, 24 mos" | C="Calculation to adjust for nets given away used elsewhere"
    B  =B14*(1-B17)   <- as written in B23  fmt 0.0%
        values: B=0.5106395741
[25] A="Performance difference between Yorkool and PermaNet 2.0, physical integrity, Madagascar 2015"
    B  =(B22-B23)/B23   <- as written in B25  fmt 0.0%
        values: B=-0.0327410868
[28] A="Insecticidal Activity"
[29] A="Average mosquito mortality for Yorkool nets, 24 mos" | C="Literature input"
    B  ='Inputs - evidence on Yorkool pe'!D22   <- as written in B29  fmt 0.0%
        values: B=0.177
[30] A="Average mosquito mortality for PermaNet 2.0 comparison nets, 24 mos" | C="Literature input"
    B  ='Inputs - evidence on Yorkool pe'!D49   <- as written in B30  fmt 0.0%
        values: B=0.282
[32] A="Performance difference between Yorkool and PermaNet 2.0, insecticidal activity, Madagascar 2015"
    B  =(B29-B30)/B30   <- as written in B32  fmt 0%
        values: B=-0.3723404255
[35] A="Performance difference between in head-to-head comparison"
[36] A="Weight on physical integrity" [note] | C="Assumption based on GiveWell's insecticide resistance adjustment"
    B  entered values: B=0.4  fmt 0.0%
[37] A="Weight on insecticidal activity" | C="Assumption based on GiveWell's insecticide resistance adjustment"
    B  =1-B36   <- as written in B37  fmt 0.0%
        values: B=0.6
[39] A="Aggregate performance difference between Yorkool and PermaNet 2.0, Madagascar 2015"
    B  =B37*B32+B36*B25   <- as written in B39  fmt 0.0%
        values: B=-0.23650069
[41] A="Results from other Literature"
[43] A="Physical integrity of Yorkool nets was how much worse than PermaNet 2.0 in other literature?" [note] | C="Assumption based on interpretation of results from two add'l field trials of Yorkool nets"
    B  entered values: B=0  fmt 0.0%
[45] A="Yorkool is how much worse on average than WHO optimal standard in Benin 2017?" [note] | C="Calculation based on WHO standards"
    B  =(average('Inputs - evidence on Yorkool pe'!C25:C28)/0.8)-1   <- as written in B45  fmt 0.00%
        values: B=-0.15625
[46] A="Yorkool is how much worse on average than WHO optimal standard in Madagascar 2013?" [note] | C="Assumption based on similarity to Madagascar 2015"
    B  =B32   <- as written in B46  fmt 0%
        values: B=-0.3723404255
[47] A="Yorkool is how much worse on average than WHO optimal standard in Togo?" [note] | C="Assumption based on WHO standards"
    B  entered values: B=0  fmt 0.00%
[48] A="Weight on each country for insecticide results from other literature" [note]
    B  =1/3   <- as written in B48  fmt 0.00
        values: B=0.3333333333
[49] A="Insecticide performance of Yorkool nets was how much worse than PermaNet 2.0 in other literature?" [note] | C="Calculation"
    B  =B45*B48+B46*B48+B47*B48   <- as written in B49  fmt 0.00%
        values: B=-0.1761968085
[51] A="Weight on head-to-head results from the Madagascar 2015 distribution" [note] | C="Assumption"
    B  entered values: B=0.5
[52] A="Weight on results from other literature" | C="Calculation"
    B  =1-B51   <- as written in B52
        values: B=0.5
[54] A="Overall aggregate performance difference between Yorkool nets and PermaNet 2.0"
    B  =B37*(B51*B32+B52*B49)+B36*(B52*B43+B51*B25)   <- as written in B54  fmt 0.00%
        values: B=-0.1711093876
```
