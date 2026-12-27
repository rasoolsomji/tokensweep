# DSW Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Evidence Action - Dispensers for Safe Water"
[2] F="unit" | G="type" | H="Overall" | I="Kenya" | J="Uganda" | K="Malawi" | L="Nigeria"
[3] A="Simple CEA"
[5] C="Grant"
[6] D="Grant size" | F="$" | G="input" | H="-"
    I:L  entered values: I=1000000, J=1000000, K=1000000, L=1000000  fmt "$"#,##0
[8] C="Under-five mortality benefits"
[9] D="Annual cost per child under five targeted by the program" | F="$" | G="input" | H="-"
    I:L  =DSW!B58   <- as written in I9  fmt "$"#,##0.00
        values: I=12.49288621, J=9.529154908, K=15.30469861, L=10.68626679
[10] D="Increase in the proportion of targeted children drinking treated water as a result of the program" [note] | F="%" | G="input" | H="-"
    I:L  ='Adherence adjustments'!B29   <- as written in I10  fmt 0%
        values: I=0.2533786887, J=0.3513012215, K=0.3684358202, L=
[11] D="Annual cost per additional child drinking treated water as a result of the program" | F="$" | G="calc" | H="-"
    I:L  =sum(I9/I10)   <- as written in I11  fmt "$"#,##0.00
        values: I=49.30519718, J=27.12531106, K=41.53965975, L=#DIV/0!
[12] D="Additional children drinking treated water as a result of the program" | F="#" | G="calc" | H="-"
    I:L  =sum(I6/I11)   <- as written in I12  fmt #,##0
        values: I=20281.83756, J=36865.93668, K=24073.37966, L=#DIV/0!
[13] D="Annual all-cause mortality rate among children under five" [note] | F="%" | G="input" | H="-"
    I:L  =DSW!B4   <- as written in I13  fmt 0.00%
        values: I=0.01188230598, J=0.01093611839, K=0.01342, L=0.02243573373
[14] D="Effect of chlorination on under-five all-cause mortality among children treated, from RCTs" [note] | F="%" | G="input" | I:L="-"
    H  =(1-DSW!B5)/'Adherence adjustments'!$B$122   <- as written in H14  fmt 0%
        values: H=0.2448432921
[15] D="Internal validity adjustment" [note] | F="%" | G="input" | I:L="-"
    H  =DSW!B6-1   <- as written in H15  fmt 0%
        values: H=-0.2490627003
[16] D="Adjustment for proportion of deaths linked to water quality in program vs RCT contexts" [note] | F="%" | G="input" | H="-"
    I  ='External validity adjustment'!B14-1   <- as written in I16  (pattern 1 of 4 in this row)  fmt 0%
        values: I=0.1598354436
    J  ='External validity adjustment'!E14-1   <- as written in J16  (pattern 2 of 4 in this row)  fmt 0%
        values: J=-0.2682893402
    K  ='External validity adjustment'!H14-1   <- as written in K16  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.1060554166
    L  ='External validity adjustment'!K14-1   <- as written in L16  (pattern 4 of 4 in this row)  fmt 0%
        values: L=-1
[17] D="Plausibility cap on mortality effect size among children drinking treated water as a result of the program" [note] | F="%" | G="input" | H="-"
    I:K  =DSW!B9/I10   <- as written in I17  fmt 0%
        values: I=0.3270927258, J=0.3066478606, K=0.3077278719
[18] D="Effect of chlorination on under-five all-cause mortality, adjusted" | F="%" | G="calc" | H="-"
    I:L  =MIN(I17, SUM($H$14*(1+$H$15)*(1+I16)))   <- as written in I18  fmt 0%
        values: I=0.2132496187, J=0.1345337565, K=0.2033615175, L=0
[19] D="Number of deaths averted among children under five" | F="#" | G="calc" | H="-"
    I:L  =sum(I12*I13*I18)   <- as written in I19  fmt 0
        values: I=51.39209179, J=54.24000798, K=65.69893882, L=#DIV/0!
[21] C="Initial cost-effectiveness estimate"
[22] D="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:L  =sum(I6/I19)   <- as written in I22  fmt "$"#,##0
        values: I=19458.24669, J=18436.57546, K=15220.946, L=#DIV/0!
[23] D="Moral weight placed on averting the death of a child under age five (adjusted for age profile of population)" [note] | F="UoV" | G="input" | H="-"
    I:L  =DSW!B12   <- as written in I23  fmt 0
        values: I=107.9874399, J=111.4184423, K=112.9244859, L=114
[24] D="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note] | F="xcash" | G="calc" | H="-"
    I:K  =sum((I19*I23)/I6)/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1ZWoQhJwsSkM01rvnDPrKd0wSG7aayK5RMiHdNAAKoL4/", "Main calcs!H92")   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: I=1.654376066, J=1.801530111, K=2.211623394
    L  =sum((L19*L23)/L6)/#REF!   <- as written in L24  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: L=#DIV/0!
[25] D="Difference between estimate and estimate in main CEA"
    I:L  =sum(1-DSW!B16/I24)   <- as written in I25  fmt 0.00%
        values: I=0, J=0, K=0, L=#DIV/0!
[26] D="Total units of value generated"
    I:L  =sum(I19*I23)   <- as written in I26  fmt 0
        values: I=5549.700426, J=6043.3372, K=7419.018894, L=#DIV/0!
[28] C="Percentage of program impact coming from different benefits"
[29] D="Deaths averted among children under age five" | F="%" | G="input" | H="-"
    I:L  =DSW!B132   <- as written in I29  fmt 0%
        values: I=0.4567552496, J=0.3832127569, K=0.4686585675, L=#DIV/0!
[30] D="Deaths averted among people over age five" | F="%" | G="input" | H="-"
    I:L  =DSW!B133   <- as written in I30  fmt 0%
        values: I=0.2082447575, J=0.333056718, K=0.2596132048, L=#DIV/0!
[31] D="Morbidity reductions" | F="%" | G="input" | H="-"
    I:L  =DSW!B134   <- as written in I31  fmt 0%
        values: I=0.02759798719, J=0.03772315265, K=0.02808205445, L=#DIV/0!
[32] D="Long-term income increases" | F="%" | G="input" | H="-"
    I:L  =DSW!B135   <- as written in I32  fmt 0%
        values: I=0.3074020057, J=0.2460073724, K=0.2436461732, L=#DIV/0!
[33] D="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, before adjustments" | H="-"
    I:L  =sum(I24/I29)   <- as written in I33  fmt 0.0
        values: I=3.622018724, J=4.701122493, K=4.719050387, L=#DIV/0!
[35] C="Supplemental adjustments"
[36] D="Adjustment for grantee-level factors" | F="%" | G="input" | I:L="-"
    H  =DSW!B84-1   <- as written in H36  fmt 0%
        values: H=0
[37] D="Adjustments for additional program benefits and downsides" | F="%" | G="input" | I:L="-"
    H  =DSW!B91-1   <- as written in H37  fmt 0%
        values: H=0.25
[38] D="Adjustment for diverting other actors' funding away from the program (funging) and into the program (leverage)" [note] | F="%" | G="input" | H="-"
    I:L  =1-(DSW!B124/DSW!B92)-1   <- as written in I38  fmt 0%
        values: I=-0.05709117887, J=-0.07206998845, K=-0.08687097935, L=#DIV/0!
[40] C="Final cost-effectiveness estimate"
[41] D="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" [note] | F="xcash" | G="calc" | H="-"
    I:L  =I24/I29*(1+$H$36)*(1+$H$37)*(1+I38)   <- as written in I41  fmt #,##0.0
        values: I=4.269041757, J=5.452890811, K=5.386377323, L=#DIV/0!
[42] D="Difference between estimate and estimate in main CEA"
    I:L  =sum(1-DSW!B129/I41)   <- as written in I42  fmt 0.00%
        values: I=0, J=0, K=0, L=#DIV/0!
```
