# IR adjustment including PBO net

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Insecticide resistance adjustment including PBO nets"
[3] B="Uganda" | C="Togo" | D="Nigeria"
[4] A="Synergist bioassay results (IR Mapper data), 2015-2019"
[5] A="Number of synergist bioassays conducted (with matching bioassays with pyrethroid insecticide only)"
    B,D  =counta(filter('Matched standard and synergist '!$B$2:$B$262,'Matched standard and synergist '!$A$2:$A$262=B3,'Matched standard and synergist '!$I$2:$I$262<>"N/A",'Matched standard and synergist '!$C$2:$C$262>2014))   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=43, D=203
    C  =counta(filter('Matched standard and synergist '!$B$2:$B$262,'Matched standard and synergist '!$A$2:$A$262=C3,'Matched standard and synergist '!$I$2:$I$262<>"N/A"))   <- Google-only formula recovered from the export wrapper, as in C5; the stored result is all the export keeps  (pattern 2 of 2 in this row)
        values: C=4
[6] A="Average mosquito mortality in bioassays with pyrethroid insecticide + PBO"
    B,D  =average(filter('Matched standard and synergist '!$H$2:$H$262,'Matched standard and synergist '!$A$2:$A$262=B3,'Matched standard and synergist '!$I$2:$I$262<>"N/A",'Matched standard and synergist '!$C$2:$C$262>2014))/100   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9541395349, D=0.9255039409
    C  =average(filter('Matched standard and synergist '!$H$2:$H$262,'Matched standard and synergist '!$A$2:$A$262=C3,'Matched standard and synergist '!$I$2:$I$262<>"N/A")/100)   <- Google-only formula recovered from the export wrapper, as in C6; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.928
[7] A="Average mosquito mortality in same bioassays with pyrethroid insecticide only"
    B,D  =average(filter('Matched standard and synergist '!$I$2:$I$262,'Matched standard and synergist '!$A$2:$A$262=B3,'Matched standard and synergist '!$I$2:$I$262<>"N/A",'Matched standard and synergist '!$C$2:$C$262>2014))/100   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5084116279, D=0.6911970443
    C  =average(filter('Matched standard and synergist '!$I$2:$I$262,'Matched standard and synergist '!$A$2:$A$262=C3,'Matched standard and synergist '!$I$2:$I$262<>"N/A"))/100   <- Google-only formula recovered from the export wrapper, as in C7; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1115
[8] A="Initial proportion of resistance that remains when using PBO (tested areas)"
    B:D  =(1-B6)/(1-B7)   <- as written in B8  fmt 0%
        values: B=0.09329037813, C=0.08103545301, D=0.2412414057
[10] A="External validity adjustments for country representativeness" [note]
[11] A="Number of test sites with confirmed pyrethroid insecticide resistance (IR Mapper data, 2015-2019)"
    B:D  =countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=B3,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014),"Confirmed resistance")   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps
        values: B=75, C=19, D=243
[12] A="Number of test sites without confirmed pyrethroid insecticide resistance (IR Mapper data, 2015-2019)"
    B:D  =countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=B3,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014),"Susceptibility") + countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=B3,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014),"Possible resistance")   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps
        values: B=1, C=0, D=146
[13] A="Proportion of test sites with confirmed pyrethroid insecticide resistance (IR Mapper data, 2015-2019)"
    B:D  =B11/sum(B11:B12)   <- as written in B13  fmt 0%
        values: B=0.9868421053, C=1, D=0.6246786632
[14] A="Proportion of sites detected to have relevant resistance mechanism (WHO Malaria Threat Map data, 2010-2017)" [note]
    B,D  entered values: B=0.8333333333, D=0.7916666667  fmt 0%
    C  =D14   <- as written in C14  fmt 0%
        values: C=0.7916666667
[15] A="Estimated proportion of country where PBO nets are more effective than standard LLINs" [note]
    B:D  =B14*B13   <- as written in B15  fmt 0%
        values: B=0.8223684211, C=0.7916666667, D=0.4945372751
[17] A="Estimated adjustment incorporating PBO net adjustment"
[18] A="Reduction in effectiveness due to insecticide resistance without PBO nets"
    B:D  ='IR adjustment for standard nets'!B22   <- as written in B18  fmt 0%
        values: B=0.4520968158, C=0.6087637503, D=0.2165682933
[19] A="Reduction in effectiveness due to insecticide resistance in areas where PBO nets are effective"
    B:D  =B8*B18   <- as written in B19  fmt 0%
        values: B=0.04217628289, C=0.04933144628, D=0.0522452395
[20] A="Reduction in effectiveness due to insecticide resistance in areas covered by PBO nets, untargeted" [note]
    B:D  =B15*B19+(1-B15)*B18   <- as written in B20  fmt 0%
        values: B=0.1149911144, C=0.1658798429, D=0.135304418
[21] A="Proportion of PBO nets purchased"
    B:D  entered values: B=1, C=0.5, D=1  fmt 0%
[22] A="Assumed scenario: perfect targeting of PBO nets" [note]
    B:D  =if(B21>B15,B20,B21*B19+(1-B21)*B18)   <- as written in B22  fmt 0%
        values: B=0.1149911144, C=0.3290475983, D=0.135304418
[24] A="Final reduction in effectiveness due to insecticide resistance including PBO nets (entire country)"
    B:D  =B22   <- as written in B24  fmt 0%
        values: B=0.1149911144, C=0.3290475983, D=0.135304418
```
