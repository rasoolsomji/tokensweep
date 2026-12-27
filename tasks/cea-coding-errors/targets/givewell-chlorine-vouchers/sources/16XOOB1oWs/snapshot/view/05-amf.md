# AMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Long-lasting insecticide-treated net (LLIN) distributions - Against Malaria Foundation (AMF)" | B="Active" | C="Overall" | D="DRC" | E="Guinea" | F="Togo" | G="Uganda"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C8   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(C7:V7,,match($A$3,$C$1:$V$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:G7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
    D:G  entered values: D=0.7157596054, E=0.06256323416, F=0.05317047643, G=0.168506684  fmt 0%
[8] A="Percentage of total costs covered by AMF" [note]
    B  =index(C8:V8,,match($A$3,$C$1:$V$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4560677158
    C  =C13/C14   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4560677158
    D:G  entered values: D=0.4332936876, E=0.52318548, F=0.4937973342, G=0.5375104793  fmt 0%
[9] A="Percentage of total costs covered by other philanthropic actors" [note]
    B  =index(C9:V9,,match($A$3,$C$1:$V$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02456593754
    C  =sumproduct(D9:G9,D14:G14)/sum(D14:G14)   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02456593754
    D:G  entered values: D=0.03260762667, E=0, F=0, G=0  fmt 0%
[11] A="Number of people covered"
[13] A="Donation to AMF (arbitrary size)" [note]
    B  =index(C13:V13,,match($A$3,$C$1:$V$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:G  =if($C$13*D7<>0,$C$13*D7,0.01)   <- as written in D13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=71575.96054, E=6256.323416, F=5317.047643, G=16850.6684
[14] A="Total spending by all contributors" [note]
    B  =index(C14:V14,,match($A$3,$C$1:$V$1,0))   <- as written in B14  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=219265.6848
    C  =sum(D14:G14)   <- as written in C14  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=219265.6848
    D:G  =D13/D8   <- as written in D14  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=165190.4069, E=11958.13656, F=10767.67182, G=31349.46954
[15] A="Cost per long-lasting insecticide-treated net (LLIN)" [note]
    B  =index(C15:V15,,match($A$3,$C$1:$V$1,0))   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=5.021502718
    C  =average.weighted(D15:G15,D18:G18)   <- Google-only formula recovered from the export wrapper, as in C15; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=5.021502718
    D:G  entered values: D=5.246286842, E=4.497279902, F=4.858036491, G=4.292797675  fmt "$"#,##0.00
[16] A="Number of people covered with each net" [note]
    B  =index(C16:V16,,match($A$3,$C$1:$V$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=1.8
    C  entered values: C=1.8  fmt #,##0.0
    D:G  =$C$16   <- as written in D16  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=1.8, E=1.8, F=1.8, G=1.8
[17] A="Cost per person covered"
    B  =index(C17:V17,,match($A$3,$C$1:$V$1,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.789723732
    C:G  =C15/C16   <- as written in C17  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.789723732, D=2.914603801, E=2.498488834, F=2.698909161, G=2.384887597
[18] A="Total number of people covered"
    B  =index(C18:V18,,match($A$3,$C$1:$V$1,0))   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=78597.63397
    C  =sum(D18:V18)   <- as written in C18  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=78597.63397
    D:G  =D14/D17   <- as written in D18  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=56676.79662, E=4786.147689, F=3989.638473, G=13145.05118
[19] A="Of all people covered, percentage who reside in each country"
    B  =index(C19:V19,,match($A$3,$C$1:$V$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D19:V19)   <- as written in C19  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:G  =D18/$C$18   <- as written in D19  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.7211005441, E=0.06089429728, F=0.05076028719, G=0.1672448714
[21] A="Age distribution of net coverage"
[23] A="Percent of population under 5 years old (used for mortality effects and development effects)" [note]
    B  =index(C23:V23,,match($A$3,$C$1:$V$1,0))   <- as written in B23  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1644806032
    C  =sumproduct($D$19:$V$19,D23:V23)   <- as written in C23  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1644806032
    D  =13169078.7169635/80884670.6650421   <- as written in D23  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.162813035
    E  =1966232.67393298/11819986.8900984   <- as written in E23  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1663481265
    F  =1069541.2576137/7516030.25407419   <- as written in F23  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1423013508
    G  =6945095.66448517/39078381.5066312   <- as written in G23  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.1777221931
[24] A="Percent of population ages 5-9" [note]
    B  =index(C24:V24,,match($A$3,$C$1:$V$1,0))   <- as written in B24  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1474855654
    C  =sumproduct($D$19:$V$19,D24:V24)   <- as written in C24  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1474855654
    D  =11788276.4270344/80884670.6650421   <- as written in D24  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1457417868
    E  =1799360.0276805/11819986.8900984   <- as written in E24  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1522302896
    F  =1038855.74134748/7516030.25407419   <- as written in F24  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1382186748
    G  =6099710.8202998/39078381.5066312   <- as written in G24  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.1560891364
[25] A="Percent of population ages 10-14" [note]
    B  =index(C25:V25,,match($A$3,$C$1:$V$1,0))   <- as written in B25  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.1282776056
    C  =sumproduct($D$19:$V$19,D25:V25)   <- as written in C25  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.1282776056
    D  =10208254.8004927/80884670.6650421   <- as written in D25  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.1262075337
    E  =1525578.53981579/11819986.8900984   <- as written in E25  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.1290677015
    F  =916402.78300582/7516030.25407419   <- as written in F25  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.1219264362
    G  =5425758.9755405/39078381.5066312   <- as written in G25  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.1388429809
[26] A="Percent of population ages 5-14 (used for development effects only)" [note]
    B  =index(C26:V26,,match($A$3,$C$1:$V$1,0))   <- as written in B26  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.2757631711
    C  =sumproduct($D$19:$G$19,D26:G26)   <- as written in C26  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.2757631711
    D  =21996531.2275271/80884670.6650421   <- as written in D26  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.2719493205
    E  =3324938.56749629/11819986.8900984   <- as written in E26  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.2812979911
    F  =1955258.5243533/7516030.25407419   <- as written in F26  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.260145111
    G  =11525469.7958403/39078381.5066312   <- as written in G26  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.2949321172
[28] A="Children under 5 covered"
    B  =index(C28:V28,,match($A$3,$C$1:$V$1,0))   <- as written in B28  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=12927.78624
    C  =sum(D28:JV28)   <- as written in C28  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=12927.78624
    D:G  =D18*D23   <- as written in D28  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=9227.721273, E=796.166701, F=567.7309438, G=2336.167325
[29] A="Children 5-14 covered"
    B  =index(C29:V29,,match($A$3,$C$1:$V$1,0))   <- as written in B29  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=21674.33278
    C  =sum(D29:JV29)   <- as written in C29  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=21674.33278
    D:G  =D18*D26   <- as written in D29  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=15413.21633, E=1346.33373, F=1037.884943, G=3876.897777
[30] A="Equivalent coverage-years for an LLIN over a 36-month distribution" [note]
    B  =index(C30:V30,,match($A$3,$C$1:$V$1,0))   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.957847785
    C  =sumproduct(D30:V30,D19:V19)   <- as written in C30  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=1.957847785
    D  =2.11-(2.11*0.1)   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.899
    E:G  entered values: E=2.11, F=2.11, G=2.11
[32] A="Person-years of coverage for under 5s"
    B  =index(C32:V32,,match($A$3,$C$1:$V$1,0))   <- as written in B32  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=25330.57978
    C  =sum(D32:V32)   <- as written in C32  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=25330.57978
    D:G  =D28*D30   <- as written in D32  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=17523.4427, E=1679.911739, F=1197.912291, G=4929.313056
[33] A="Person-years of coverage for ages 5-14"
    B  =index(C33:V33,,match($A$3,$C$1:$V$1,0))   <- as written in B33  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=42480.65352
    C  =sum(D33:V33)   <- as written in C33  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=42480.65352
    D:G  =D29*D30   <- as written in D33  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=29269.69781, E=2840.764171, F=2189.93723, G=8180.25431
[34] A="Person-years of coverage for under 15s"
    B  =index(C34:V34,,match($A$3,$C$1:$V$1,0))   <- as written in B34  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=67811.2333
    C  =sum(D34:V34)   <- as written in C34  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=67811.2333
    D:G  =D33+D32   <- as written in D34  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=46793.14051, E=4520.67591, F=3387.849521, G=13109.56737
[36] A="Mortality reduction in children under 5"
[38] A="Relative risk of death averted per protected 1-59 month-old child (summary effect from Pryce et al. 2018 meta-analysis)" [note]
    B  =index(C38:V38,,match($A$3,$C$1:$V$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.17
    C  entered values: C=0.17  fmt #,##0.00
    D:G  =$C$38   <- as written in D38  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=0.17, E=0.17, F=0.17, G=0.17
[40] A="Adjustment for counterfactual mortality if AMF distributions ceased"
[41] A="Baseline 1-59 month-old all-cause mortality in AMF countries before mass distribution of nets (per 1,000 child-years, GBD 2004)" [note]
    B  =index(C41:V41,,match($A$3,$C$1:$V$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=23.70761469
    C  =sumproduct($D$19:$V$19,D41:V41)   <- as written in C41  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=23.70761469
    D:G  entered values: D=25, E=25.6, F=17.6, G=19.3  fmt 0.0
[42] A="1-59 month-old all-cause mortality in AMF countries (per 1,000 child-years, GBD 2017)" [note]
    B  =index(C42:V42,,match($A$3,$C$1:$V$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=12.12489375
    C  =sumproduct($D$19:$V$19,D42:V42)   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=12.12489375
    D:G  entered values: D=13.3, E=14.1, F=8.3, G=7.5  fmt 0.0
[43] A="Mortality in AMF contexts today relative to pre-nets baseline"
    B  =index(C43:V43,,match($A$3,$C$1:$V$1,0))   <- as written in B43  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5114345711
    C:G  =C42/C41   <- as written in C43  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5114345711, D=0.532, E=0.55078125, F=0.4715909091, G=0.3886010363
[44] A="Portion of mortality difference attributed to nets" [note]
    B  =index(C44:V44,,match($A$3,$C$1:$V$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.25
    C  entered values: C=0.25  fmt 0%
    D:G  =$C$44   <- as written in D44  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.25, E=0.25, F=0.25, G=0.25
[45] A="Counterfactual mortality in AMF contexts with no bednet distribution (per 1,000 child-years)" [note]
    B  =index(C45:V45,,match($A$3,$C$1:$V$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=15.02057398
    C:G  =C42+C41*(1-C43)*C44   <- as written in C45  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=15.02057398, D=16.225, E=16.975, F=10.625, G=10.45
[47] A="Pre-existing net adjustment"
[48] A="Percent of all individuals owning nets (in absence of a distribution)" [note]
    B  =index(C48:V48,,match($A$3,$C$1:$V$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2
    C  entered values: C=0.2  fmt 0%
    D:G  =$C$48   <- as written in D48  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2, E=0.2, F=0.2, G=0.2
[49] A="Proportion of "extra" nets distributed that are eventually used" [note]
    B  =index(C49:V49,,match($A$3,$C$1:$V$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5
    C  entered values: C=0.5  fmt 0%
    D:G  =$C$49   <- as written in D49  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.5, E=0.5, F=0.5, G=0.5
[50] A="Final adjustment for pre-existing nets"
    B  =index(C50:V50,,match($A$3,$C$1:$V$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:G  =(1-C49*C48)   <- as written in C50  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9, D=0.9, E=0.9, F=0.9, G=0.9
[52] A="Other adjustments"
[53] A="Net use adjustment" [note]
    B  =index(C53:V53,,match($A$3,$C$1:$V$1,0))   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C  entered values: C=0.9  fmt 0%
    D:G  =$C$53   <- as written in D53  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.9, E=0.9, F=0.9, G=0.9
[54] A="Internal validity adjustment — Nets" [note]
    B  =index(C54:V54,,match($A$3,$C$1:$V$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C  entered values: C=0.95  fmt 0%
    D:G  =$C$54   <- as written in D54  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.95, E=0.95, F=0.95, G=0.95
[55] A="External validity adjustment — Nets" [note]
    B  =index(C55:V55,,match($A$3,$C$1:$V$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C  entered values: C=0.95  fmt 0%
    D:G  =$C$55   <- as written in D55  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.95, E=0.95, F=0.95, G=0.95
[56] A="Proportion of mortality attributed to malaria in areas AMF works vs. the contexts of trials in the Cochrane Pryce et al. 2018 meta-analysis" [note]
    B  =index(C56:V56,,match($A$3,$C$1:$V$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.314894403
    C  =sumproduct($D$19:$V$19,D56:V56)   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.314894403
    D:G  entered values: D=1.32, E=1.17, F=1.63, G=1.25  fmt 0%
[57] A="Efficacy reduction due to insecticide resistance" [note]
    B  =index(C57:V57,,match($A$3,$C$1:$V$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1756249475
    C  =sumproduct(D57:V57,D19:V19)   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1756249475
    D:G  entered values: D=0.1395882077, E=0.3164877288, F=0.2791928529, G=0.2482803052  fmt 0%
[59] A="Deaths averted per 1,000 person-years of coverage for under 5s"
    B  =index(C59:V59,,match($A$3,$C$1:$V$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=2.023407694
    C:G  =C38*C45*C50*C53*C54*C55*C56*(1-C57)   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=2.023407694, D=2.290056205, E=1.687031188, F=1.551374963, G=1.220290929
[61] A="Total number of under-5 deaths averted"
    B  =index(C61:V61,,match($A$3,$C$1:$V$1,0))   <- as written in B61  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=50.83733933
    C  =sum(D61:V61)   <- as written in C61  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=50.83733933
    D:G  =(D32/1000)*D59   <- as written in D61  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=40.12966869, E=2.834063497, F=1.858411136, G=6.015196009
[63] A="Comparable valuation"
[64] A="Value assigned to averting the death of an individual under 5 from malaria"
    B  =index(C64:V64,,match($A$3,$C$1:$V$1,0))   <- as written in B64  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=116.9
    C  =index('Moral weights and discount rate'!$A$1:$ZU$35,match($A64,'Moral weights and discount rate'!$A$1:$A$35,0),match(B$1,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in C64  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=116.9
    D:G  =$C$64   <- as written in D64  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=116.9, E=116.9, F=116.9, G=116.9
[65] A="Total units of value from under-5 deaths averted (before accounting for leverage and funging)"
    B  =index(C65:V65,,match($A$3,$C$1:$V$1,0))   <- as written in B65  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5942.884968
    C  =sum(D65:V65)   <- as written in C65  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5942.884968
    D:G  =D61*D64   <- as written in D65  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4691.158269, E=331.3020228, F=217.2482618, G=703.1764135
[67] A="Mortality reduction in individuals 5+ years old"
[69] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
[70] A="Number of malaria deaths per year (GBD 2017)" [note]
    B  =index(C70:V70,,match($A$3,$C$1:$V$1,0))   <- as written in B70  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=121723.0149
    C  =sum(D70:V70)   <- as written in C70  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=121723.0149
    D:G  entered values: D=81226.47666, E=11355.46, F=6904.311841, G=22236.76643  fmt #,##0
[71] A="Number of under-5 malaria deaths per year (GBD 2017)" [note]
    B  =index(C71:V71,,match($A$3,$C$1:$V$1,0))   <- as written in B71  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=72504.17041
    C  =sum(D71:V71)   <- as written in C71  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=72504.17041
    D:G  entered values: D=48656.10581, E=6745.967, F=3176.565652, G=13925.53195  fmt #,##0
[72] A="Number of age 5+ malaria deaths per year"
    B  =index(C72:V72,,match($A$3,$C$1:$V$1,0))   <- as written in B72  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=49218.84452
    C  =sum(D72:V72)   <- as written in C72  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=49218.84452
    D:G  =D70-D71   <- as written in D72  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=32570.37085, E=4609.493, F=3727.746189, G=8311.23448
[73] A="Ratio of 5+ malaria deaths to under-5 malaria deaths"
    B  =index(C73:V73,,match($A$3,$C$1:$V$1,0))   <- as written in B73  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6788415651
    C:G  =C72/C71   <- as written in C73  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6788415651, D=0.6693994578, E=0.6832961086, F=1.173514606, G=0.5968342545
[74] A="Relative efficacy of LLINs for reducing mortality of individuals age 5+" [note]
    B  =index(C74:V74,,match($A$3,$C$1:$V$1,0))   <- as written in B74  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8
    C  entered values: C=0.8  fmt 0%
    D:G  =$C$74   <- as written in D74  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.8, E=0.8, F=0.8, G=0.8
[76] A="Total number of age 5+ deaths averted"
    B  =index(C76:V76,,match($A$3,$C$1:$V$1,0))   <- as written in B76  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=27.65618453
    C  =sum(D76:V76)   <- as written in C76  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=27.65618453
    D:G  =D61*D73*D74   <- as written in D76  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=21.49022277, E=1.549203647, F=1.74469809, G=2.872060021
[78] A="Comparable valuation"
[79] A="Value assigned to averting the death of an individual 5 or older from malaria"
    B  =index(C79:V79,,match($A$3,$C$1:$V$1,0))   <- as written in B79  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=83.1
    C  =index('Moral weights and discount rate'!$A$1:$ZU$35,match($A79,'Moral weights and discount rate'!$A$1:$A$35,0),match(B$1,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in C79  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=83.1
    D:G  =$C$79   <- as written in D79  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=83.1, E=83.1, F=83.1, G=83.1
[80] A="Total units of value from age 5+ deaths averted (before accounting for leverage and funging)"
    B  =index(C80:V80,,match($A$3,$C$1:$V$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2298.228934
    C  =sum(D80:V80)   <- as written in C80  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2298.228934
    D:G  =D79*D76   <- as written in D80  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1785.837512, E=128.7388231, F=144.9844112, G=238.6681877
[82] A="Overall mortality reduction"
[84] A="Total deaths averted"
    B  =index(C84:V84,,match($A$3,$C$1:$V$1,0))   <- as written in B84  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=78.49352386
    C  =sum(D84:V84)   <- as written in C84  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=78.49352386
    D:G  =D76+D61   <- as written in D84  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=61.61989146, E=4.383267145, F=3.603109226, G=8.88725603
[86] A="Reduction in malaria prevalence (used for estimating income increases)"
[88] A="Relative reduction in malaria prevalence"
[89] A="Reduction in malaria incidence for children under 5 (from Pryce et al. 2018 meta-analysis)" [note]
    B  =index(C89:V89,,match($A$3,$C$1:$V$1,0))   <- as written in B89  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.45
    C  entered values: C=0.45  fmt 0%
    D:G  =$C$89   <- as written in D89  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.45, E=0.45, F=0.45, G=0.45
[90] A="Expected reduction in malaria prevalence in current day distributions" [note]
    B  =index(C90:V90,,match($A$3,$C$1:$V$1,0))   <- as written in B90  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3567498167
    C  =sumproduct($D$19:$V$19,D90:V90)   <- as written in C90  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3567498167
    D:G  =D89*D53*D54*D55*D56*(1-D57)*D50   <- as written in D90  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3736156231, E=0.2630733898, F=0.3865017208, G=0.3091083131
[92] A="Baseline malaria prevalence"
[93] A="Malaria prevalence in AMF context (Age <5) (GBD 2017)" [note]
    B  =index(C93:V93,,match($A$3,$C$1:$V$1,0))   <- as written in B93  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2580875975
    C  =sumproduct($D$19:$V$19,D93:V93)   <- as written in C93  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2580875975
    D,F:G  entered values: D=0.253975303, F=0.37706719, G=0.233408607  fmt 0%
    E  =27538.6/100000   <- as written in E93  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.275386
[94] A="Malaria prevalence in AMF context (Age 5-9) (GBD 2017)" [note]
    B  =index(C94:V94,,match($A$3,$C$1:$V$1,0))   <- as written in B94  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2855843474
    C  =sumproduct($D$19:$V$19,D94:V94)   <- as written in C94  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2855843474
    D,F:G  entered values: D=0.281138851, F=0.415704916, G=0.258285739  fmt 0%
    E  =30473.63/100000   <- as written in E94  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.3047363
[95] A="Malaria prevalence in AMF context (Age 10-14) (GBD 2017)" [note]
    B  =index(C95:V95,,match($A$3,$C$1:$V$1,0))   <- as written in B95  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2664780206
    C  =sumproduct($D$19:$V$19,D95:V95)   <- as written in C95  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2664780206
    D,F:G  entered values: D=0.262442795, F=0.387410053, G=0.240755137  fmt 0%
    E  =28410.33/100000   <- as written in E95  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.2841033
[96] A="Malaria prevalence in AMF context (Age 5-14) (GBD 2017)"
    B  =index(C96:V96,,match($A$3,$C$1:$V$1,0))   <- as written in B96  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2766978084
    C  =sumproduct($D$19:$V$19,D96:V96)   <- as written in C96  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.2766978084
    D:G  =(D94*(D24/(D24+D25)))+(D95*(D25/(D24+D25)))   <- as written in D96  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2724622964, E=0.2952692794, F=0.4024435028, G=0.250032989
[97] A="Expected increase in malaria prevalence in the absence of an LLIN distribution" [note]
    B  =index(C97:V97,,match($A$3,$C$1:$V$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2
    C  entered values: C=0.2  fmt 0%
    D:G  =$C$97   <- as written in D97  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2, E=0.2, F=0.2, G=0.2
[98] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Age <5)"
    B  =index(C98:V98,,match($A$3,$C$1:$V$1,0))   <- as written in B98  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.3097051169
    C  =sumproduct($D$19:$V$19,D98:V98)   <- as written in C98  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3097051169
    D:G  =D93*(1+D97)   <- as written in D98  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3047703636, E=0.3304632, F=0.452480628, G=0.2800903284
[99] A="Counterfactual malaria prevalence in AMF context in absence of distribution (Ages 5-14)"
    B  =index(C99:V99,,match($A$3,$C$1:$V$1,0))   <- as written in B99  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.33203737
    C  =sumproduct($D$19:$V$19,D99:V99)   <- as written in C99  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.33203737
    D:G  =D96*(1+D97)   <- as written in D99  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3269547557, E=0.3543231352, F=0.4829322034, G=0.3000395868
[101] A="Absolute reduction in malaria prevalence"
[102] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age <5)"
    B  =index(C102:V102,,match($A$3,$C$1:$V$1,0))   <- as written in B102  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1107604023
    C  =sumproduct($D$19:$G$19,D102:G102)   <- as written in C102  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1107604023
    D:G  =D90*D98   <- as written in D102  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1138669693, E=0.08693607424, F=0.1748845413, G=0.08657824892
[103] A="Percentage point reduction in the point-in-time probability of a covered child being infected with malaria (Age 5-14)"
    B  =index(C103:V103,,match($A$3,$C$1:$V$1,0))   <- as written in B103  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1187481659
    C  =sumproduct($D$19:$G$19,D103:G103)   <- as written in C103  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1187481659
    D:G  =D90*D99   <- as written in D103  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1221554048, E=0.09321298828, F=0.1866541276, G=0.09274473052
[105] A="Long-term income increases for children currently aged 14 and under"
[107] A="Prevalence reduction"
[108] A="Reduction in the number of people infected with malaria at a single point of time (Age<5)" [note]
    B  =index(C108:V108,,match($A$3,$C$1:$V$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2777.653878
    C  =sum(D108:V108)   <- as written in C108  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2777.653878
    D:G  =D32*D102   <- as written in D108  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1995.341312, E=146.0449317, F=209.4963416, G=426.7712927
[109] A="Reduction in the number of people infected with malaria at a single point of time (Age 5-14)" [note]
    B  =index(C109:V109,,match($A$3,$C$1:$V$1,0))   <- as written in B109  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5044.499693
    C:G  =C33*C103   <- as written in C109  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5044.499693, D=3575.451784, E=264.7961173, F=408.7608232, G=758.6754815
[111] A="Increase in income from prevalence reduction"
[112] A="Increase in income from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14" [note]
    B  =index(C112:V112,,match($A$3,$C$1:$V$1,0))   <- as written in B112  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.023
    C  entered values: C=0.023  fmt 0.00%
    D:G  =$C$112   <- as written in D112  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.023, E=0.023, F=0.023, G=0.023
[113] A="Additional replicability adjustment for relationship between malaria and income" [note]
    B  =index(C113:V113,,match($A$3,$C$1:$V$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.52
    C  entered values: C=0.52  fmt 0%
    D:G  =$C$113   <- as written in D113  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.52, E=0.52, F=0.52, G=0.52
[114] A="Adjusted increase in ln(income) from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(C114:V114,,match($A$3,$C$1:$V$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.01182453322
    C:G  =(ln(1+C112)-ln(1))*C113   <- as written in C114  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.01182453322, D=0.01182453322, E=0.01182453322, F=0.01182453322, G=0.01182453322
[116] A="Duration of long term benefits"
[117] A="Average number of years between nets being distributed and the beginning of long term benefits" [note]
    B  =index(C117:V117,,match($A$3,$C$1:$V$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt 0
        values: B=10
    C  entered values: C=10  fmt 0
    D:G  =$C$117   <- as written in D117  (pattern 2 of 2 in this row)  fmt 0
        values: D=10, E=10, F=10, G=10
[118] A="Discount rate"
    B  =index(C118:V118,,match($A$3,$C$1:$V$1,0))   <- as written in B118  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.04
    C  =index('Moral weights and discount rate'!1:35,match("Overall discount rate",'Moral weights and discount rate'!A:A,0), match("Active",'Moral weights and discount rate'!1:1,0))   <- as written in C118  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.04
    D:G  =$C$118   <- as written in D118  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.04, E=0.04, F=0.04, G=0.04
[119] A="Benefit on one year's income (discounted back because of delay between distribution and working for income)"
    B  =index(C119:V119,,match($A$3,$C$1:$V$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.007988230959
    C:G  =C114/(1+C118)^C117   <- as written in C119  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.007988230959, D=0.007988230959, E=0.007988230959, F=0.007988230959, G=0.007988230959
[120] A="Duration of long term benefits of AMF (in years)" [note]
    B  =index(C120:V120,,match($A$3,$C$1:$V$1,0))   <- as written in B120  (pattern 1 of 2 in this row)  fmt 0
        values: B=40
    C  entered values: C=40  fmt 0
    D:G  =$C$120   <- as written in D120  (pattern 2 of 2 in this row)  fmt 0
        values: D=40, E=40, F=40, G=40
[121] A="Present value of lifetime benefits from reducing prevalence from 1 to 0 for an individual for one year between the ages of 0 and 14"
    B  =index(C121:V121,,match($A$3,$C$1:$V$1,0))   <- as written in B121  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1644336191
    C:G  =pv(C118,C120,-C119,,1)   <- as written in C121  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1644336191, D=0.1644336191, E=0.1644336191, F=0.1644336191, G=0.1644336191
[122] A="Multiplier for resource sharing within households" [note]
    B  =index(C122:V122,,match($A$3,$C$1:$V$1,0))   <- as written in B122  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2
    C  entered values: C=2  fmt #,##0
    D:G  =$C$122   <- as written in D122  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2, E=2, F=2, G=2
[124] A="Present value of benefits from reducing point-in-time probability of malaria infection from 100% to 0% for an individual for one year between the ages of 0 and 14"
    B  =index(C124:V124,,match($A$3,$C$1:$V$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.3288672381
    C:G  =C122*C121   <- as written in C124  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.3288672381, D=0.3288672381, E=0.3288672381, F=0.3288672381, G=0.3288672381
[126] A="Total units of increase in units of annual ln(income) (Age<5) — Present value"
    B  =index(C126:V126,,match($A$3,$C$1:$V$1,0))   <- as written in B126  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=913.4793592
    C  =sum(D126:V126)   <- as written in C126  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=913.4793592
    D:G  =D108*D124   <- as written in D126  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=656.2023863, E=48.02939332, F=68.89648328, G=140.3510964
[127] A="Total units of increase in units of annual ln(income) (Ages 5-14) — Present value"
    B  =index(C127:V127,,match($A$3,$C$1:$V$1,0))   <- as written in B127  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1646.863274
    C  =sum(D127:V127)   <- as written in C127  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1646.863274
    D:G  =D109*D124   <- as written in D127  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=1175.848953, E=87.08276778, F=134.428043, G=249.5035103
[129] A="Comparable valuation"
[130] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(C130:V130,,match($A$3,$C$1:$V$1,0))   <- as written in B130  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights and discount rate'!$A$1:$ZW$35,match($A130,'Moral weights and discount rate'!$A$1:$A$35,0),match(B$1,'Moral weights and discount rate'!$A$1:$ZW1,0))   <- as written in C130  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:G  =$C$130   <- as written in D130  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041
[131] A="Total units of value from development benefits generated, before accounting for leverage and funging"
    B  =index(C131:V131,,match($A$3,$C$1:$V$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3693.79362
    C  =sum(D131:G131)   <- as written in C131  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3693.79362
    D:G  =D130*sum(D126:D127)   <- as written in D131  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2643.091382, E=194.9256448, F=293.3352857, G=562.4413076
[133] A="Initial results"
[135] A="Initial cost per death averted estimate"
    B  =index(C135:V135,,match($A$3,$C$1:$V$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2793.42389
    C:G  =C14/(C61+C76)   <- as written in C135  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2793.42389, D=2680.796784, E=2728.133186, F=2988.438915, G=3527.463306
[137] A="Total units of value generated"
    B  =index(C137:V137,,match($A$3,$C$1:$V$1,0))   <- as written in B137  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=11934.90752
    C:G  =sum(C65,C80,C131)   <- as written in C137  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=11934.90752, D=9120.087164, E=654.9664907, F=655.5679588, G=1504.285909
[138] A="Units of value generated per dollar spent"
    B  =index(C138:V138,,match($A$3,$C$1:$V$1,0))   <- as written in B138  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05443126011
    C:G  =C137/C14   <- as written in C138  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.05443126011, D=0.05520954478, E=0.05477161826, F=0.06088298097, G=0.04798441349
[140] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(C140:V140,,match($A$3,$C$1:$V$1,0))   <- as written in B140  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=15.82376742
    C:G  =C138/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C140  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=15.82376742, D=16.05002335, E=15.92271328, F=17.6993538, G=13.94959803
[142] A="Downside adjustments — AMF" [note]
[144] A="Risk of wastage"
[145] A="Double treatment" [note]
    B  =index(C145:V145,,match($A$3,$C$1:$V$1,0))   <- as written in B145  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C145   <- as written in D145  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[146] A="Ineffective goods" [note]
    B  =index(C146:V146,,match($A$3,$C$1:$V$1,0))   <- as written in B146  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C146   <- as written in D146  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[147] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C147:V147,,match($A$3,$C$1:$V$1,0))   <- as written in B147  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:G  =$C147   <- as written in D147  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05
[148] A="Total adjustment for risk of wastage"
    B  =index(C148:V148,,match($A$3,$C$1:$V$1,0))   <- as written in B148  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C:G  =SUM(C145:C147)   <- as written in C148  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05, D=0.05, E=0.05, F=0.05, G=0.05
[150] A="Quality of monitoring and evaluation"
[151] A="Misappropriation without monitoring results" [note]
    B  =index(C151:V151,,match($A$3,$C$1:$V$1,0))   <- as written in B151  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:G  =$C151   <- as written in D151  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02
[152] A="False monitoring results" [note]
    B  =index(C152:V152,,match($A$3,$C$1:$V$1,0))   <- as written in B152  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:G  =$C152   <- as written in D152  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02
[153] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C153:V153,,match($A$3,$C$1:$V$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.04
    C:G  =sum(C150:C152)   <- as written in C153  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.04, D=0.04, E=0.04, F=0.04, G=0.04
[155] A="Confidence in funds being used for intended purpose"
[156] A="Change of priorities" [note]
    B  =index(C156:V156,,match($A$3,$C$1:$V$1,0))   <- as written in B156  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C156   <- as written in D156  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[157] A="Non-funding bottlenecks" [note]
    B  =index(C157:V157,,match($A$3,$C$1:$V$1,0))   <- as written in B157  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C157   <- as written in D157  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[158] A="Within-org fungibility" [note]
    B  =index(C158:V158,,match($A$3,$C$1:$V$1,0))   <- as written in B158  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:G  =$C158   <- as written in D158  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0
[159] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C159:V159,,match($A$3,$C$1:$V$1,0))   <- as written in B159  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:G  =sum(C156:C158)   <- as written in C159  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0
[161] A="Total downside adjustment factor"
    B  =index(C161:V161,,match($A$3,$C$1:$V$1,0))   <- as written in B161  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.91
    C:G  =1-sum(C148,C153,C159)   <- as written in C161  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.91, D=0.91, E=0.91, F=0.91, G=0.91
[163] A="Results after downside adjustments"
[165] A="Number of deaths averted"
    B  =index(C165:V165,,match($A$3,$C$1:$V$1,0))   <- as written in B165  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=71.42910671
    C  =sum(D165:G165)   <- as written in C165  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=71.42910671
    D:G  =D84*D161   <- as written in D165  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=56.07410123, E=3.988773102, F=3.278829395, G=8.087402988
[166] A="Cost per life saved, after downside adjustments"
    B  =index(C166:V166,,match($A$3,$C$1:$V$1,0))   <- as written in B166  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3069.696583
    C:G  =C14/C165   <- as written in C166  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3069.696583, D=2945.930532, E=2997.948556, F=3283.998808, G=3876.333303
[168] A="Total units of value generated, after downside adjustments"
    B  =index(C168:V168,,match($A$3,$C$1:$V$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10860.76585
    C  =sum(D168:G168)   <- as written in C168  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=10860.76585
    D:G  =D137*D161   <- as written in D168  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=8299.279319, E=596.0195065, F=596.5668425, G=1368.900177
[169] A="Units of value generated per dollar spent, after downside adjustments"
    B  =index(C169:V169,,match($A$3,$C$1:$V$1,0))   <- as written in B169  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.0495324467
    C:G  =C168/C14   <- as written in C169  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.0495324467, D=0.05024068575, E=0.04984217261, F=0.05540351268, G=0.04366581627
[170] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C170:V170,,match($A$3,$C$1:$V$1,0))   <- as written in B170  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=14.39962835
    C:G  =C169/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C170  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=14.39962835, D=14.60552125, E=14.48966909, F=16.10641196, G=12.69413421
[172] A="Inclusion/exclusion — AMF" [note]
[173] A="Included effects"
[174]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="AMF",InclusionExclusion!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A174; the stored result is all the export keeps
        values: A=Malaria child mortality
[175] A="Malaria adult mortality"
[176] A="Developmental effects"
[178] A="Adjustments for excluded effects"
[179]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="AMF",InclusionExclusion!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A179; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Malaria morbidity
    B  =index(C179:V179,,match($A$3,$C$1:$V$1,0))   <- as written in B179  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A179),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A179)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C179  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C179   <- as written in D179  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[180] A="Short-term anemia effects"
    B  =index(C180:V180,,match($A$3,$C$1:$V$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A180),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A180)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C180  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C180   <- as written in D180  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[181] A="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)"
    B  =index(C181:V181,,match($A$3,$C$1:$V$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02
    C  =iferror(if(isblank(A181),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A181)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C181  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02
    D:G  =$C181   <- as written in D181  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02
[182] A="Prevention of stillbirths"
    B  =index(C182:V182,,match($A$3,$C$1:$V$1,0))   <- as written in B182  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A182),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A182)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C182  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:G  =$C182   <- as written in D182  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09
[183] A="Investment of income increases"
    B  =index(C183:V183,,match($A$3,$C$1:$V$1,0))   <- as written in B183  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.025
    C  =iferror(if(isblank(A183),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A183)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C183  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.025
    D:G  =$C183   <- as written in D183  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.025, E=0.025, F=0.025, G=0.025
[184] A="Rebound effects / decreased immunity development"
    B  =index(C184:V184,,match($A$3,$C$1:$V$1,0))   <- as written in B184  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A184),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A184)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C184  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:G  =$C184   <- as written in D184  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04
[185] A="Effect on fertility"
    B  =index(C185:V185,,match($A$3,$C$1:$V$1,0))   <- as written in B185  (pattern 1 of 3 in this row)  fmt 0%
        values: B=Not specified
    C  =iferror(if(isblank(A185),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A185)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C185  (pattern 2 of 3 in this row)  fmt 0%
        values: C=Not specified
    D:G  =$C185   <- as written in D185  (pattern 3 of 3 in this row)  fmt 0%
        values: D=Not specified, E=Not specified, F=Not specified, G=Not specified
[186] A="Treatment costs averted from prevention"
    B  =index(C186:V186,,match($A$3,$C$1:$V$1,0))   <- as written in B186  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A186),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A186)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C186  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:G  =$C186   <- as written in D186  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06
[187] A="Subnational adjustments"
    B  =index(C187:V187,,match($A$3,$C$1:$V$1,0))   <- as written in B187  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.024
    C  =iferror(if(isblank(A187),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A187)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C187  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.024
    D:G  =$C187   <- as written in D187  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.024, E=0.024, F=0.024, G=0.024
[188] A="Marginal funding goes to lower priority areas"
    B  =index(C188:V188,,match($A$3,$C$1:$V$1,0))   <- as written in B188  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.15
    C  =iferror(if(isblank(A188),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A188)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C188  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.15
    D:G  =$C188   <- as written in D188  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.15, E=-0.15, F=-0.15, G=-0.15
[189] A="Mosquito insecticide resistance in trials underlying our estimates"
    B  =index(C189:V189,,match($A$3,$C$1:$V$1,0))   <- as written in B189  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.05
    C  =iferror(if(isblank(A189),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A189)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C189  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.05
    D:G  =$C189   <- as written in D189  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05
[190] A="Differences in mosquito species"
    B  =index(C190:V190,,match($A$3,$C$1:$V$1,0))   <- as written in B190  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.02
    C  =iferror(if(isblank(A190),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A190)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C190  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.02
    D:G  =$C190   <- as written in D190  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.02, E=-0.02, F=-0.02, G=-0.02
[191]
    B  =index(C191:V191,,match($A$3,$C$1:$V$1,0))   <- as written in B191  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A191),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A191)*(InclusionExclusion!A:A="AMF"),0))),"Not specified")   <- as written in C191  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:G  =$C191   <- as written in D191  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=
[192]
    D:G  =$C192   <- as written in D192  fmt 0%
        values: D=, E=, F=, G=
[193] A="Total adjustment factor for excluded effects"
    B  =index(C193:V193,,match($A$3,$C$1:$V$1,0))   <- as written in B193  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.239
    C:G  =1+sum(C177:C191)   <- as written in C193  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.239, D=1.239, E=1.239, F=1.239, G=1.239
[195] A="Results after adjustments for excluded effects"
[197] A="Total units of value generated"
    B  =index(C197:V197,,match($A$3,$C$1:$V$1,0))   <- as written in B197  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=13456.48888
    C  =sum(D197:G197)   <- as written in C197  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=13456.48888
    D:G  =D168*D193   <- as written in D197  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=10282.80708, E=738.4681686, F=739.1463179, G=1696.067319
[198] A="Units of value generated per dollar spent"
    B  =index(C198:V198,,match($A$3,$C$1:$V$1,0))   <- as written in B198  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06137070147
    C:G  =C197/C14   <- as written in C198  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06137070147, D=0.06224820964, E=0.06175445187, F=0.06864495221, G=0.05410194636
[199] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C199:V199,,match($A$3,$C$1:$V$1,0))   <- as written in B199  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=17.84113953
    C:G  =C198/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C199  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=17.84113953, D=18.09624083, E=17.9527, F=19.95584442, G=15.72803228
[201] A="Results after leverage/funging" [note]
[203] A="Probability of scenarios in absence of philanthropic funding"
[204] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(C204:V204,,match($A$3,$C$1:$V$1,0))   <- as written in B204  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =sumproduct(D204:G204,$D$7:$G$7)   <- as written in C204  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0
    D:G  entered values: D=0, E=0, F=0, G=0  fmt 0%
[205] A="Scenario 2: Global Fund and/or PMI would replace AMF's costs" [note]
    B  =index(C205:V205,,match($A$3,$C$1:$V$1,0))   <- as written in B205  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.335929973
    C  =sumproduct(D205:G205,$D$7:$G$7)   <- as written in C205  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.335929973
    D:G  entered values: D=0.3, E=0.35, F=0.6, G=0.4  fmt 0%
[206] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(C206:V206,,match($A$3,$C$1:$V$1,0))   <- as written in B206  fmt 0%
        values: B=0
    C:G  entered values: C=0, D=0, E=0, F=0, G=0  fmt 0%
[207] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(C207:V207,,match($A$3,$C$1:$V$1,0))   <- as written in B207  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.664070027
    C  =sumproduct(D207:G207,$D$7:$G$7)   <- as written in C207  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.664070027
    D:G  =1-sum(D204:D206)   <- as written in D207  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.7, E=0.65, F=0.4, G=0.6
[209] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging" [note]
    B  =index(C209:V209,,match($A$3,$C$1:$V$1,0))   <- as written in B209  fmt #,##0
        values: B=5596.441979
    C:G  entered values: C=5596.441979, D=4301.791055, E=324.773969, F=228.7009392, G=741.1760159  fmt #,##0
[210] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(C210:V210,,match($A$3,$C$1:$V$1,0))   <- as written in B210  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05310399079
    C:G  =C209/(sum(C8:C9)*C14)   <- as written in C210  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.05310399079, D=0.05589469024, E=0.05191131394, F=0.04301276847, G=0.04398496241
[211] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(C211:V211,,match($A$3,$C$1:$V$1,0))   <- as written in B211  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=15.43791559
    C:G  =C210/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C211  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=15.43791559, D=16.24920269, E=15.09119128, F=12.50428601, G=12.7869135
[212] A="% change in cost-effectiveness from leverage/funging"
    B  =index(C212:V212,,match($A$3,$C$1:$V$1,0))   <- as written in B212  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.1347012578
    C:G  =(C211-C199)/C199   <- as written in C212  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.1347012578, D=-0.1020675041, E=-0.159391552, F=-0.3734023102, G=-0.1869985211
[214] A="Cost per life saved estimates"
[215] A="Number of deaths averted, after downside adjustments"
    B  =index(C215:V215,,match($A$3,$C$1:$V$1,0))   <- as written in B215  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=71.42910671
    C:G  =C165   <- as written in C215  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=71.42910671, D=56.07410123, E=3.988773102, F=3.278829395, G=8.087402988
[216] A="Adjustments for excluded effects that impact cost per life saved"
    B  =index(C216:V216,,match($A$3,$C$1:$V$1,0))   <- as written in B216  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.136
    C:G  =sumif(InclusionExclusion!$N$19:$N$33,"Yes",InclusionExclusion!$M$19:$M$33)   <- as written in C216  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.136, D=-0.136, E=-0.136, F=-0.136, G=-0.136
[217] A="Funging adjustment"
    B  =index(C217:V217,,match($A$3,$C$1:$V$1,0))   <- as written in B217  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.1347012578
    C:G  =if(C212<0,C212,0)   <- as written in C217  (pattern 2 of 2 in this row)  fmt 0%
        values: C=-0.1347012578, D=-0.1020675041, E=-0.159391552, F=-0.3734023102, G=-0.1869985211
[218] A="Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments"
    B  =index(C218:V218,,match($A$3,$C$1:$V$1,0))   <- as written in B218  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=4105.968714
    C:G  =C14/((C215)*(1+C216)*(1+C217))   <- as written in C218  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=4105.968714, D=3797.213972, E=4127.78134, F=6065.972805, G=5518.436307
```
