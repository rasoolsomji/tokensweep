# NI EV

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Characteristics of study population"
[2] A="Source: GiveWell meta-analysis"
[3] A="Studies included in effect of rice fortification on anemia" [note] | B="Setting (country)" | C="Study weights" [note] | D="Sample size/description" [note] | E="Inflammation exposure index rating (as a % of max score)" [note] | F="Adjusment factor for inflammation exposure in children" [note] | G="Assumption for tea consumption (yes or no)" | H="Extrusion method" [note]
[4] A="Angeles‐Agdeppa 2008" | B="Philippines" | D="180 anaemic (Hb < 120 g/L) children aged 6‐9 years of age attending San Joaquin Elementary School" | G="No" | H="Extrusion, temp. not reported"
    C  entered values: C=0.171  fmt 0.00%
    E  =3/9   <- as written in E4  (pattern 1 of 2 in this row)  fmt 0.00
        values: E=0.3333333333
    F  =sum('Source GBD 2019 data on infecti'!H16,'Source GBD 2019 data on infecti'!H18,'Source GBD 2019 data on infecti'!H20)/sum('Source GBD 2019 data on infecti'!H15,'Source GBD 2019 data on infecti'!H17,'Source GBD 2019 data on infecti'!H19)   <- as written in F4  (pattern 2 of 2 in this row)  fmt 0.00
        values: F=0.2988311191
[5] A="Radhika 2011" | B="India" | D="140 school children aged 5–11 years (54 boys and 86 girls) with Hb ≥ 70 g/L" | G="No" | H="Cold extrusion"
    C  entered values: C=0.075  fmt 0.00%
    E  =1.5/9   <- as written in E5  (pattern 1 of 2 in this row)  fmt 0.00
        values: E=0.1666666667
    F  =sum('Source GBD 2019 data on infecti'!H10,'Source GBD 2019 data on infecti'!H13,'Source GBD 2019 data on infecti'!H14)/sum('Source GBD 2019 data on infecti'!H9,'Source GBD 2019 data on infecti'!H11,'Source GBD 2019 data on infecti'!H12)   <- as written in F5  (pattern 2 of 2 in this row)  fmt 0.00
        values: F=1.459971362
[6] A="Thankachan 2012" | B="India" | D="258 children aged 6–12 years attending 4 primary schools" | G="No" | H="Hot extrusion"
    C  entered values: C=0.228  fmt 0.00%
    E  =1.5/9   <- as written in E6  (pattern 1 of 2 in this row)  fmt 0.00
        values: E=0.1666666667
    F  =sum('Source GBD 2019 data on infecti'!H10,'Source GBD 2019 data on infecti'!H13,'Source GBD 2019 data on infecti'!H14)/sum('Source GBD 2019 data on infecti'!H9,'Source GBD 2019 data on infecti'!H11,'Source GBD 2019 data on infecti'!H12)   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0.00
        values: F=1.459971362
[7] A="Hardinsyah 2016" | B="Indonesia" | D="215 post‐menarchal anaemic and non‐anaemic adolescent girls 14‐18 years of age, with symptoms of anaemia (i.e. lethargy, weakness)" | G="No" | H="Hot extrusion"
    C  entered values: C=0.164  fmt 0.00%
    E  =1.5/15   <- as written in E7  fmt 0.00
        values: E=0.1
    F  entered values: F=1  fmt 0.00
[8] A="Perignon 2016 (C)" | B="Cambodia" | D="A total of 2440 schoolchildren (6–16 years old)" | G="No" | H="2 arms with hot extrusion and one arm with cold extrusion"
    C  entered values: C=0.161  fmt 0.00%
    E  =3.5/9   <- as written in E8  (pattern 1 of 2 in this row)  fmt 0.00
        values: E=0.3888888889
    F  =sum('Source GBD 2019 data on infecti'!H3,'Source GBD 2019 data on infecti'!H6,'Source GBD 2019 data on infecti'!H8)/sum('Source GBD 2019 data on infecti'!H4,'Source GBD 2019 data on infecti'!H5,'Source GBD 2019 data on infecti'!H7)   <- as written in F8  (pattern 2 of 2 in this row)  fmt 0.00
        values: F=0.2610540685
[9] A="Ara 2019" | B="Bangladesh" | D="870 vulnerable “ultra-poor” women of reproductive age [15-49 years]" | G="Yes" | H="Hot extrusion"
    C  entered values: C=0.203  fmt 0.00%
    E  =1.5/15   <- as written in E9  fmt 0.00
        values: E=0.1
    F  entered values: F=1  fmt 0.00
[11] A="Characteristics of program population"
[12] A="% of rice distributed through PDS" | C="Assumes rice delivered through PDS is consumed at home and therefore may be consumed with tea. See discussion here."
    B  =349.14/(349.14+11.66+23.05)   <- as written in B12  fmt 0%
        values: B=0.9095740524
[13] A="% of rice distributed through ICDS" | C="Assumes rice delivered through ICDS is consumed pre-cooked and not consumed with tea. See discussion here."
    B  =11.66/(349.14+11.66+23.05)   <- as written in B13  fmt 0%
        values: B=0.03037644913
[14] A="% of rice distributed through POSHAN" | C="Assumes rice delivered through POSHAN is consumed pre-cooked as part of school meals and not consumed with tea. See discussion here."
    B  =23.05/(349.14+11.66+23.05)   <- as written in B14  fmt 0%
        values: B=0.0600494985
[16] A="Inflammation exposure index rating (as a % of max score) for children <15 in India" [note] | C="Assumes the same inflammation index exposure ranking for pre-school aged children in India from Table S1, Petry et al. 2016"
    B  =(1.5/9)*F5   <- as written in B16  fmt 0.00
        values: B=0.2433285603
[17] A="Inflammation exposure index rating (as a % of max score) for adults > 15 in India" [note] | C="Assumes the same inflammation index exposure ranking for women of reproductive age in India from Table S1, Petry et al. 2016"
    B  =1.5/15   <- as written in B17
        values: B=0.1
[19] A="% of Indian population that is children <15" | C="Table 2.15 https://dhsprogram.com/pubs/pdf/FR375/FR375.pdf"
    B  =0.082+0.091+0.092   <- as written in B19  fmt 0.00%
        values: B=0.265
[20] A="% of Indian population that is adults > 15" | C="Table 2.15 https://dhsprogram.com/pubs/pdf/FR375/FR375.pdf"
    B  =1-B19   <- as written in B20  fmt 0.00%
        values: B=0.735
[22] A="% of program beneficiaries that are children <15" | C="Assumes PDS beneficiary demographics resemble the Indian population at large and that ICDS beneficiaries are 50% children, 50% adults."
    B  =(B12*B19)+(B13*0.5)+B14   <- as written in B22  fmt 0%
        values: B=0.3162748469
[23] A="% of program beneficiaries that are adults > 15" | C="Calculation"
    B  =1-B22   <- as written in B23  fmt 0%
        values: B=0.6837251531
[25] A="% of children <15 regularly consuming tea with or without meals" | C="See discussion here."
    B  entered values: B=0.1  fmt 0%
[26] A="% of adults > 15 regularly consuming tea with or without meals" | C="See discussion here."
    B  =64/75   <- as written in B26  fmt 0%
        values: B=0.8533333333
[27] A="Adjustment for tea not consumed with meals containing rice" | C="See discussion here."
    B  entered values: B=0.5  fmt 0%
[28] A="% of children <15 regularly consuming tea with meals containing rice" | C="Calculation"
    B  =B25*B27   <- as written in B28  fmt 0%
        values: B=0.05
[29] A="% of adults > 15 regularly consuming tea with meals containing rice" | C="Calculation"
    B  =B26*B27   <- as written in B29  fmt 0%
        values: B=0.4266666667
[31] A="Adjustment for tea consumption"
[32] A="Assumed effect of tea consumption with meals on iron absorption"
    B  =1-average(0.8,0.85)   <- as written in B32  fmt 0.00%
        values: B=0.175
[33] A="% of program population that regularly consumes tea with meals containing rice" | C="Assumes that no fortified rice delivered through ICDS and POSHAN are consumed with tea"
    B  =(B12*B20*B29)+(B12*B19*B28)   <- as written in B33  fmt 0%
        values: B=0.297294279
[34] A="% of study population that regularly consumes tea with meals containing rice" | C="Assumes that tea was only consumed by study participants in Ara 2019. See discussion here."
    B  =(C9*B29)+(1-C9)*B25   <- as written in B34  fmt 0%
        values: B=0.1663133333
[35] A="Adjustment for tea consumption in program compared to study population"
    B  =((B33*B32)+(1-B33))/((B34*B32)+(1-B34))   <- as written in B35  fmt 0%
        values: B=0.8747562068
[37] A="Adjustment for inflammation/infectious disease burden"
[39] A="Inflammation exposure index rating (as a % of max score) in program population" | C="Calculation"
    B  =(B22*B16)+(B23*B17)   <- as written in B39  fmt 0.00
        values: B=0.1453312185
[40] A="Inflammation exposure index rating (as a % of max score) in study population" | C="Calculation"
    B  =sumproduct(C4:C9,E4:E9,F4:F9)   <- as written in B40  fmt 0.00
        values: B=0.1438068128
```
