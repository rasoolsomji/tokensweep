# Info for insecticide resistance

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Insecticide resistance analysis" [note] | F="Overall" | G="Cameroon" | H="Chad" | I="Democratic Republic of the Congo" | J="Guinea" | K="Madagascar" | L="Malawi" | M="Nigeria" | N="South Sudan" | O="Togo" | P="Uganda" | Q="Zambia"
[2] A="Insecticide resistance for standard nets"
[4] C="Summary data for bioassays of pyrethroid insecticide from the IR Mapper dataset (2015-2019)" [note]
[5] E="Number of bioassays conducted" | F="-"
    G,I:L,O:Q  =counta(filter('IR Mapper Phenotypic resistance'!$B$2:$B$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=G1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014))   <- Google-only formula recovered from the export wrapper, as in G5; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: G=98, I=154, J=34, K=191, L=89, O=19, P=76, Q=70
    H  =counta(filter('IR Mapper Phenotypic resistance'!$B$2:$B$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=H1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2012))   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  (pattern 2 of 4 in this row)
        values: H=15
    M  =counta(filter('IR Mapper Phenotypic resistance'!$B$2:$B$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=M1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014))+counta('IR Mapper PMI 2019 Nigeria data'!$B$3:$B$106)   <- Google-only formula recovered from the export wrapper, as in M5; the stored result is all the export keeps  (pattern 3 of 4 in this row)
        values: M=493
    N  =COUNT('South Sudan bioassays'!J4:J13)   <- as written in N5  (pattern 4 of 4 in this row)
        values: N=10
[6] E="Years bioassays conducted" | F="-" | G="2015, 2016, 2017, 2018, 2019" | H="2013, 2014, 2018" [note] | I="2015, 2016, 2017, 2018" | J="2015, 2017, 2018" | K="2015, 2016, 2017, 2018" | L="2015, 2017, 2018" | M="2015, 2016, 2017, 2018, 2019, 2020" | O="2015, 2016" | P="2015, 2018" | Q="2015, 2016, 2017, 2018"
    N  entered values: N=2020
[7] E="Average year bioassays conducted" | F="-"
    G,I:L,O:Q  =average(filter('IR Mapper Phenotypic resistance'!$G$2:$G$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=G1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014))   <- Google-only formula recovered from the export wrapper, as in G7; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0
        values: G=2016.714286, I=2016.558442, J=2016.970588, K=2016.167539, L=2015.325843, O=2015.473684, P=2016.105263, Q=2015.742857
    H  =average(filter('IR Mapper Phenotypic resistance'!$G$2:$G$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=H1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2012))   <- Google-only formula recovered from the export wrapper, as in H7; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0
        values: H=2014.933333
    M  =average(filter('IR Mapper Phenotypic resistance'!$G$2:$G$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=M1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014),'IR Mapper PMI 2019 Nigeria data'!F3:F106)   <- Google-only formula recovered from the export wrapper, as in M7; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: M=2017.411765
    N  =average('South Sudan bioassays'!D4:D13)   <- as written in N7  (pattern 4 of 4 in this row)  fmt 0
        values: N=2020
[8] E="Mean mosquito mortality rate found" | F="-"
    G,I:L,O:Q  =average(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=G1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014))/100   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.3757438776, I=0.5206558442, J=0.7017647059, K=0.9549319372, L=0.4518146067, O=0.2285473684, P=0.4379605263, Q=0.6397857143
    H  =average(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=H1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2012))/100   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: H=0.2369133333
    M  =average(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=M1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014),'IR Mapper PMI 2019 Nigeria data'!M3:M106)/100   <- Google-only formula recovered from the export wrapper, as in M8; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: M=0.7498111562
    N  =average('South Sudan bioassays'!J4:J13)/100   <- as written in N8  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.517
[9] E="Minimum mosquito mortality rate found" | F="-"
    G,I:L,O:Q  =MIN(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=G1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014))/100   <- Google-only formula recovered from the export wrapper, as in G9; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0, I=0, J=0, K=0.336, L=0, O=0, P=0.02, Q=0
    H  =MIN(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=H1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2012))/100   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: H=0.011
    M  =MIN(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=M1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014),'IR Mapper PMI 2019 Nigeria data'!M3:M106)/100   <- Google-only formula recovered from the export wrapper, as in M9; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: M=0.01
    N  =MIN('South Sudan bioassays'!J4:J13)/100   <- as written in N9  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.02
[10] E="Maximum mosquito mortality rate found" | F="-"
    G,I:L,O:Q  =MAX(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=G1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014))/100   <- Google-only formula recovered from the export wrapper, as in G10; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.955, I=1, J=1, K=1, L=1, O=0.8153, P=0.9, Q=1
    H  =MAX(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=H1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2012))/100   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: H=0.733
    M  =MAX(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$3437,'IR Mapper Phenotypic resistance'!$A$2:$A$3437=M1,'IR Mapper Phenotypic resistance'!$G$2:$G$3437>2014),'IR Mapper PMI 2019 Nigeria data'!M3:M106)/100   <- Google-only formula recovered from the export wrapper, as in M10; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: M=1
    N  =MAX('South Sudan bioassays'!J4:J13)/100   <- as written in N10  (pattern 4 of 4 in this row)  fmt 0%
        values: N=0.95
[11] E="Mosquito species tested" | F="-" | G="Anopheles gambiae sl, Anopheles funestus sl, Anopheles funestus ss, Anopheles coluzzii, Anopheles rufipes" | H="Anopheles gambiae sl, Anopheles coluzzii" | I="Anopheles gambiae sl, Anopheles gambiae ss, Anopheles funestus sl" | J="Anopheles gambiae sl" | K="Anopheles gambiae sl, Anopheles funestus sl, Anopheles funestus ss, Anopheles mascarensis" | L="Anopheles gambiae sl, Anopheles funestus sl, Anopheles funestus ss, Anopheles arabiensis" | M="Anopheles gambiae sl, Anopheles funestus ss, Anopheles coluzzii, Anopheles gambiae ss, Anopheles funestus sl" | N="Anopheles gambiae. sl" | O="Anopheles gambiae sl" | P="Anopheles gambiae sl, Anopheles funestus sl" | Q="Anopheles gambiae sl, Anopheles gambiae ss, Anopheles funestus sl, Anopheles funestus ss, Anopheles arabiensis"
[13] C="Test sites with confirmed pyrethroid insecticide resistance from the IR Mapper dataset (2015-2019)"
[14] E="Number of test sites with confirmed pyrethroid insecticide resistance" | F="-"
    G,I:M,O:Q  =countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$5048,'IR Mapper Phenotypic resistance'!$A$2:$A$5048=G1,'IR Mapper Phenotypic resistance'!$G$2:$G$5048>2014),"Confirmed resistance")   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: G=91, I=124, J=26, K=23, L=80, M=243, O=19, P=75, Q=58
    H  =countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$5048,'IR Mapper Phenotypic resistance'!$A$2:$A$5048=H1,'IR Mapper Phenotypic resistance'!$G$2:$G$5048>2009),"Confirmed resistance")   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 2 of 2 in this row)
        values: H=25
    N  entered values: N=0
[15] E="Number of test sites without confirmed pyrethroid insecticide resistance" | F="-"
    G,I:M,O:Q  =countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$5048,'IR Mapper Phenotypic resistance'!$A$2:$A$5048=G1,'IR Mapper Phenotypic resistance'!$G$2:$G$5048>2014),"Susceptibility") + countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$5048,'IR Mapper Phenotypic resistance'!$A$2:$A$5048=G1,'IR Mapper Phenotypic resistance'!$G$2:$G$5048>2014),"Possible resistance")   <- Google-only formula recovered from the export wrapper, as in G15; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: G=7, I=30, J=8, K=168, L=9, M=146, O=0, P=1, Q=12
    H  =countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$5048,'IR Mapper Phenotypic resistance'!$A$2:$A$5048=H1,'IR Mapper Phenotypic resistance'!$G$2:$G$5048>2009),"Susceptibility") + countif(filter('IR Mapper Phenotypic resistance'!$R$2:$R$5048,'IR Mapper Phenotypic resistance'!$A$2:$A$5048=H1,'IR Mapper Phenotypic resistance'!$G$2:$G$5048>2009),"Possible resistance")   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 2 of 2 in this row)
        values: H=0
    N  entered values: N=0
[16] E="Proportion of test sites with confirmed pyrethroid insecticide resistance" | F="-"
    G:M,O:Q  =G14/sum(G14:G15)   <- as written in G16  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.9285714286, H=1, I=0.8051948052, J=0.7647058824, K=0.1204188482, L=0.8988764045, M=0.6246786632, O=1, P=0.9868421053, Q=0.8285714286
    N  =average(P16,I16)   <- as written in N16  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.8960184552
[18] A="Insecticide resistance for PBO nets"
[20] C="Summary data for bioassays of pyrethroid insecticide plus a piperonyl-butoxide (PBO) synergist from the IR Mapper dataset (2015-2019)"
[21] E="Number of synergist bioassays conducted (with matching bioassays of pyrethroid only)" | F="-"
    G,I:K,M,P:Q  =counta(filter('Matched standard and synergist '!$B$2:$B$409,'Matched standard and synergist '!$A$2:$A$409=G1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2014))   <- Google-only formula recovered from the export wrapper, as in G21; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: G=22, I=32, J=4, K=38, M=203, P=43, Q=6
    H  =counta(filter('Matched standard and synergist '!$B$2:$B$409,'Matched standard and synergist '!$A$2:$A$409=H1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2009))   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 2 of 4 in this row)
        values: H=8
    L  =counta(filter('Matched standard and synergist '!$B$2:$B$409,'Matched standard and synergist '!$A$2:$A$409=L1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2013))   <- Google-only formula recovered from the export wrapper, as in L21; the stored result is all the export keeps  (pattern 3 of 4 in this row)
        values: L=9
    N  entered values: N=0
    O  =counta(filter('Matched standard and synergist '!$B$2:$B$409,'Matched standard and synergist '!$A$2:$A$409=O1,'Matched standard and synergist '!$I$2:$I$409<>"N/A"))   <- Google-only formula recovered from the export wrapper, as in O21; the stored result is all the export keeps  (pattern 4 of 4 in this row)
        values: O=4
[22] E="Average mosquito mortality in bioassays of pyrethroid insecticide plus PBO" | F="-"
    G,I:K,M,P:Q  =average(filter('Matched standard and synergist '!$H$2:$H$409,'Matched standard and synergist '!$A$2:$A$409=G1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2014))/100   <- Google-only formula recovered from the export wrapper, as in G22; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: G=0.6949363636, I=0.9596875, J=0.8975, K=0.9936842105, M=0.9255039409, P=0.9541395349, Q=1
    H  =average(filter('Matched standard and synergist '!$H$2:$H$409,'Matched standard and synergist '!$A$2:$A$409=H1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2009))/100   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: H=0.54575
    L  =average(filter('Matched standard and synergist '!$H$2:$H$409,'Matched standard and synergist '!$A$2:$A$409=L1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2013))/100   <- Google-only formula recovered from the export wrapper, as in L22; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: L=0.8277777778
    N  =average(P22,I22)   <- as written in N22  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0.9569135174
    O  =average(filter('Matched standard and synergist '!$H$2:$H$409,'Matched standard and synergist '!$A$2:$A$409=O1,'Matched standard and synergist '!$I$2:$I$409<>"N/A")/100)   <- Google-only formula recovered from the export wrapper, as in O22; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.928
[23] E="Average mosquito mortality in same bioassays with pyrethroid insecticide only" | F="-"
    G,I:K,M,P:Q  =average(filter('Matched standard and synergist '!$I$2:$I$409,'Matched standard and synergist '!$A$2:$A$409=G1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2014))/100   <- Google-only formula recovered from the export wrapper, as in G23; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: G=0.2466636364, I=0.5559375, J=0.6, K=0.8156842105, M=0.6911970443, P=0.5084116279, Q=0.3103333333
    H  =average(filter('Matched standard and synergist '!$I$2:$I$409,'Matched standard and synergist '!$A$2:$A$409=H1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2009))/100   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: H=0.4292125
    L  =average(filter('Matched standard and synergist '!$I$2:$I$409,'Matched standard and synergist '!$A$2:$A$409=L1,'Matched standard and synergist '!$I$2:$I$409<>"N/A",'Matched standard and synergist '!$C$2:$C$409>2013))/100   <- Google-only formula recovered from the export wrapper, as in L23; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: L=0.1966666667
    N  =average(P23,I23)   <- as written in N23  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0.532174564
    O  =average(filter('Matched standard and synergist '!$I$2:$I$409,'Matched standard and synergist '!$A$2:$A$409=O1,'Matched standard and synergist '!$I$2:$I$409<>"N/A"))/100   <- Google-only formula recovered from the export wrapper, as in O23; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.1115
[25] C="Resistance mechanism data from the WHO Malaria Threat Map dataset (2010-2017)"
[26] E="Proportion of sites detected to have relevant resistance mechanism" [note] | F="-"
    G:I,K:M,P:Q  entered values: G=0.9047619, H=0.7142857, I=1, K=1, L=1, M=0.7916666667, P=0.8333333333, Q=1  fmt 0%
    J  =M26   <- as written in J26  (pattern 1 of 3 in this row)  fmt 0%
        values: J=0.7916666667
    N  =average(P26,I26)   <- as written in N26  (pattern 2 of 3 in this row)  fmt 0%
        values: N=0.9166666667
    O  =M26   <- as written in O26  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.7916666667
[28] A="Role of insecticide in the protective effect of nets"
[30] E="Proportion of the protective effect of LLINs that is due to pyrethroid insecticide" [note] | G:Q="-"
    F  ='Insecticide vs Physical Barrier'!M14   <- as written in F30  fmt 0%
        values: F=0.7297821091
[31] E="Proportion of the protective effect of LLINs that is due to the physical barrier of the net" | G:Q="-"
    F  =1-F30   <- as written in F31  fmt 0%
        values: F=0.2702178909
```
