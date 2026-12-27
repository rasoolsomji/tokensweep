# IR adjustment for standard nets

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Uganda" | C="Togo" | D="Nigeria" | E="Notes"
[2] A="Mosquito mortality in pyrethroid bioassays 2015-2020, IR mapper data" | E="See this section of our report on insecticide resistance for a description of pyrethroid bioassays."
[3] A="Bioassays conducted"
    B:C  =counta(filter('IR Mapper Phenotypic resistance'!$B$2:$B$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=B1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014))   <- Google-only formula recovered from the export wrapper, as in B3; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=76, C=19
    D  =counta(filter('IR Mapper Phenotypic resistance'!$B$2:$B$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=D1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014))+counta('IR Mapper PMI 2019 Nigeria data'!$B$3:$B$106)   <- Google-only formula recovered from the export wrapper, as in D3; the stored result is all the export keeps  (pattern 2 of 2 in this row)
        values: D=493
[4] A="Years" | B="2015, 2018" | C="2015, 2016" | D="2015, 2016, 2017, 2018, 2019, 2020"
[5] A="Mean"
    B:C  =average(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=B1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014))/100   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4379605263, C=0.2285473684
    D  =average(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=D1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014),'IR Mapper PMI 2019 Nigeria data'!M3:M106)/100   <- Google-only formula recovered from the export wrapper, as in D5; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.7498111562
[6] A="Min"
    B:C  =MIN(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=B1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014))/100   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02, C=0
    D  =MIN(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=D1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014),'IR Mapper PMI 2019 Nigeria data'!M3:M106)/100   <- Google-only formula recovered from the export wrapper, as in D6; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.01
[7] A="Max"
    B:C  =MAX(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=B1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014))/100   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9, C=0.8153
    D  =MAX(filter('IR Mapper Phenotypic resistance'!$Q$2:$Q$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=D1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014),'IR Mapper PMI 2019 Nigeria data'!M3:M106)/100   <- Google-only formula recovered from the export wrapper, as in D7; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1
[8] A="Mosquitoes tested" | B="Anopheles gambiae sl, Anopheles funestus sl" | C="Anopheles gambiae sl" | D="Anopheles gambiae sl, Anopheles funestus ss, Anopheles coluzzii, Anopheles gambiae ss, Anopheles funestus sl"
[10] A="Change over time"
[11] A="Expected annual increase (ppt)" | E="We use the estimated increase in median mortality to permethrin (5% increase over 6 years, see cell formulas). "Trends analyses were conducted to determine whether there were any significant changes between 2010 and 2016 in malaria vector resistance to specific insecticides, and in specific vector groups (Fig. 4.4 and Fig. 4.5). A global increase in resistance frequency was observed for all pyreth…" | F="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
    B:D  =0.05/6   <- as written in B11  fmt 0.00%
        values: B=0.008333333333, C=0.008333333333, D=0.008333333333
[12] A="Average year bioassays conducted"
    B:C  =average(filter('IR Mapper Phenotypic resistance'!$G$2:$G$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=B1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014))   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0
        values: B=2016.105263, C=2015.473684
    D  =average(filter('IR Mapper Phenotypic resistance'!$G$2:$G$800,'IR Mapper Phenotypic resistance'!$A$2:$A$800=D1,'IR Mapper Phenotypic resistance'!$G$2:$G$800>2014),'IR Mapper PMI 2019 Nigeria data'!F3:F106)   <- Google-only formula recovered from the export wrapper, as in D12; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0
        values: D=2017.411765
[13] A="Year of distribution" | E="GiveWell Q3 MIF allocation dashboard (internal)"
    B:C  entered values: B=2023, C=2023  fmt 0
    D  entered values: D=2023
[14] A="Years forecast out"
    B:D  =B13-B12   <- as written in B14  fmt 0
        values: B=6.894736842, C=7.526315789, D=5.588235294
[15] A="Reduction in mosquito mortality"
    B:D  =B14*B11   <- as written in B15  fmt 0%
        values: B=0.05745614035, C=0.06271929825, D=0.04656862745
[16] A="Estimated mosquito mortality in year of distribution"
    B:D  =max(B5-B15,0)   <- as written in B16  fmt 0%
        values: B=0.380504386, C=0.1658280702, D=0.7032425287
[18] A="Proportion of protection of LLIN due to physical barrier" | E="See this section of our report on insecticide resistance for a description of this issue."
    B:D  ='Insecticide vs Physical Barrier'!$A$14   <- as written in B18  fmt 0%
        values: B=0.2702178909, C=0.2702178909, D=0.2702178909
[19] A="Proportion of protection of LLIN due to pyrethroid" | E="See this section of our report on insecticide resistance for a description of this issue."
    B:D  ='Insecticide vs Physical Barrier'!$M$14   <- as written in B19  fmt 0%
        values: B=0.7297821091, C=0.7297821091, D=0.7297821091
[21] A="Effectiveness of LLINs relative to nets in studies included in Cochrane reviews" | E="See this section of our intervention report on long-lasting insecticide-treated nets for a description of studies included in the Cochrane reviews."
    B:D  =B18+(B19*B16)   <- as written in B21  fmt 0%
        values: B=0.5479031842, C=0.3912362497, D=0.7834317067
[22] A="Reduction in effectiveness"
    B:D  =1-B21   <- as written in B22  fmt 0%
        values: B=0.4520968158, C=0.6087637503, D=0.2165682933
```
