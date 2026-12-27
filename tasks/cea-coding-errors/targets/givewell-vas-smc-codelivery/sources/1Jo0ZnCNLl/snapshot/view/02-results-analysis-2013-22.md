# Results analysis (2013-22)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Year" | C="Round" [note] | D="Distribution method" | E="Geographic area" | F="Reason for survey" [note] | G="Number of VAS doses delivered to children aged 6- to 59-months, according to administrative data" | H="Government estimate of targeted population" | I="VAS coverage of children aged 6- to 59-months, from administrative data" | J="VAS coverage of children aged 6 to 59 months, from coverage surveys" | K="Adjustment factor for administrative VAS figures" | L="Program-level VAS coverage of children aged 6-59 months, from coverage surveys (2018-2022)" | M="Original source" | N="Secondary source 1" | O="Secondary source 2" | P="Secondary source 3" | Q="Additional notes"
[2] A="Burkina Faso" | D="Door-to-door" | E="Eastern Region" | F="Division of areas between stakeholders" | M="Not available" | Q="Both HKI VAS project year 1 report 2014 and Janmohamed and Doledec 2017 report that this coverage survey found a coverage rate of 96.9%, but HKI analysis of PECS data March 2017 reports a slightly different rate of 97.55%."
    B  entered values: B=2013  fmt 0
    C  entered values: C=1
    G:H  entered values: G=449992, H=440629  fmt #,##0
    I  =G2/H2   <- as written in I2  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=1.021249169
    J  entered values: J=0.969  fmt 0.0%
    K  =1-(I2-J2)/I2   <- as written in K2  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.9488379816
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N2  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O2  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P2  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[3] D="Door-to-door" | E="Sahel Region" | F="Division of areas between stakeholders" | M="Not available" | Q="It appears that the government estimate of the targeted population was too low by a substantial margin; it appears that the government significantly increased its population estimate for the first round in 2014 in this region (see row 5)."
    B  entered values: B=2013  fmt 0
    C  entered values: C=2
    G:H  entered values: G=445347, H=256840  fmt #,##0
    I  =G3/H3   <- as written in I3  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=1.733947204
    J  entered values: J=0.872  fmt 0.0%
    K  =1-(I3-J3)/I3   <- as written in K3  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.5028988182
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N3  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O3  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P3  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[4] D="Door-to-door" | E="Eastern Region" | F="Division of areas between stakeholders" | M="Not available" | N="-" | Q="Survey results for Eastern and Sahel regions for this round appear to be combined in HKI analysis of PECS data March 2017."
    B  entered values: B=2014  fmt 0
    C  entered values: C=1
    G:H  entered values: G=426983, H=418172  fmt #,##0
    I  =G4/H4   <- as written in I4  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=1.021070277
    J  entered values: J=0.934  fmt 0.0%
    K  =1-(I4-J4)/I4   <- as written in K4  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.9147264598
    O  =HYPERLINK("https://givewell.box.com/s/chmp1e14x5sm40j1i6zdp4f4gtao0sbq","HKI VAS project year 2 report 2015")   <- as written in O4  (pattern 3 of 4 in this row)
        values: O=HKI VAS project year 2 report 2015
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P4  (pattern 4 of 4 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[5] D="Door-to-door" | E="Sahel Region" | F="Division of areas between stakeholders" | M="Not available" | N="-" | Q="Survey results for Eastern and Sahel regions for this round appear to be combined in HKI analysis of PECS data March 2017."
    B  entered values: B=2014  fmt 0
    G:H  entered values: G=465525, H=454668  fmt #,##0
    I  =G5/H5   <- as written in I5  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=1.023878962
    J  entered values: J=0.959  fmt 0.0%
    K  =1-(I5-J5)/I5   <- as written in K5  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.9366341485
    O  =HYPERLINK("https://givewell.box.com/s/chmp1e14x5sm40j1i6zdp4f4gtao0sbq","HKI VAS project year 2 report 2015")   <- as written in O5  (pattern 3 of 4 in this row)
        values: O=HKI VAS project year 2 report 2015
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P5  (pattern 4 of 4 in this row)
        values: P=Janmohamed and Doledec 2017
    C,L  EMPTY (no value, no formula)
[6] D:F="Unclear" | G:H="-" | M="Not available" | N:O="-" | Q="Survey included in Janmohamed and Doledec 2017, Pg 10, Table 1, but not referenced in other sources."
    B  entered values: B=2014  fmt 0
    C  entered values: C=2
    I:J  entered values: I=1.012, J=0.96  fmt 0.0%
    K  =1-(I6-J6)/I6   <- as written in K6  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: K=0.9486166008
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P6  (pattern 2 of 2 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[7] D:F="Unclear" | G:H="-" | M="Not available" | N:O="-" | Q="Survey included in Janmohamed and Doledec 2017, Pg 10, Table 1, but not referenced in other sources."
    B  entered values: B=2014  fmt 0
    I:J  entered values: I=0.959, J=0.96  fmt 0.0%
    K  =1-(I7-J7)/I7   <- as written in K7  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: K=1.001042753
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P7  (pattern 2 of 2 in this row)
        values: P=Janmohamed and Doledec 2017
    C,L  EMPTY (no value, no formula)
[8] D="Door-to-door" [note] | E="Rural areas" | F="Requested by GiveWell" | G:H="Not available"
    B  entered values: B=2018  fmt 0
    C  entered values: C=1
    I:J,L  entered values: I=0.924, J=0.773, L=0.7  fmt 0.0%
    K  =1-(I8-J8)/I8   <- as written in K8  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: K=0.8365800866
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Burkina_Faso_round_1_2018.pdf","HKI post-event coverage survey report, Burkina Faso round 1 2018")   <- as written in M8  (pattern 2 of 2 in this row)
        values: M=HKI post-event coverage survey report, B…
[9] D="Door-to-door" [note] | E="Urban areas" | F="Requested by GiveWell" | G:H="Not available"
    B  entered values: B=2018  fmt 0
    I:J  entered values: I=1.0227, J=0.443  fmt 0.0%
    K  =1-(I9-J9)/I9   <- as written in K9  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: K=0.4331671067
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Burkina_Faso_round_1_2018.pdf","HKI post-event coverage survey report, Burkina Faso round 1 2018")   <- as written in M9  (pattern 2 of 2 in this row)
        values: M=HKI post-event coverage survey report, B…
    C,L  EMPTY (no value, no formula)
[10] D="Door-to-door" | E="Centre Ouest region (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | I="Not available" | K="-" | M="See sheet "Coverage (2019)""
    B  entered values: B=2019  fmt 0
    C  entered values: C=1
    H  entered values: H=573155  fmt #,##0
    J  ='Coverage (2019-2022)'!E10   <- as written in J10  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.777
    L  =average(J10:J12)   <- as written in L10  (pattern 2 of 3 in this row)  fmt 0.0%
        values: L=0.8253333333
    N  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in N10  (pattern 3 of 3 in this row)
        values: N=HKI distribution methods for VAS mass di…
[11] D="Door-to-door" | E="Centre Sud region (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | I="Not available" | K="-" | M="See sheet "Coverage (2019)""
    B  entered values: B=2019  fmt 0
    J  ='Coverage (2019-2022)'!E11   <- as written in J11  (pattern 1 of 2 in this row)  fmt 0.0%
        values: J=0.883
    N  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in N11  (pattern 2 of 2 in this row)
        values: N=HKI distribution methods for VAS mass di…
    C,H,L  EMPTY (no value, no formula)
[12] D="Door-to-door" | E="Plateau Central region (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | I="Not available" | K="-" | M="See sheet "Coverage (2019)""
    B  entered values: B=2019  fmt 0
    J  ='Coverage (2019-2022)'!E12   <- as written in J12  (pattern 1 of 2 in this row)  fmt 0.0%
        values: J=0.816
    N  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in N12  (pattern 2 of 2 in this row)
        values: N=HKI distribution methods for VAS mass di…
    C,H,L  EMPTY (no value, no formula)
[13] D="Door-to-door" | E="Centre Ouest region (HKI-supported)" | F="N/A" | G="Not available" | J="Not available" | K="-" | M="See sheet "Coverage (2019)"" | O="HKI, annual report, Burkina Faso, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=2
    H  entered values: H=573155  fmt #,##0
    I  entered values: I=0.9832  fmt 0.0%
    N  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in N13
        values: N=HKI distribution methods for VAS mass di…
    L  EMPTY (no value, no formula)
[14] D="Door-to-door" | E="Centre Sud region (HKI-supported)" | F="N/A" | G="Not available" | J="Not available" | K="-" | M="See sheet "Coverage (2019)"" | O="HKI, annual report, Burkina Faso, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=1.006  fmt 0.0%
    N  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in N14
        values: N=HKI distribution methods for VAS mass di…
    C,H,L  EMPTY (no value, no formula)
[15] D="Door-to-door" | E="Plateau Central region (HKI-supported)" | F="N/A" | G="Not available" | J="Not available" | K="-" | M="See sheet "Coverage (2019)"" | O="HKI, annual report, Burkina Faso, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.9994  fmt 0.0%
    N  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in N15
        values: N=HKI distribution methods for VAS mass di…
    C,H,L  EMPTY (no value, no formula)
[16] D="Door-to-door" | E="Centre-Ouest" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2022]"
    B  entered values: B=2020  fmt 0
    C  entered values: C=2
    H  entered values: H=275918  fmt #,##0
    I  entered values: I=0.986  fmt 0.0%
    J  ='Coverage (2019-2022)'!E43   <- as written in J16  (pattern 1 of 5 in this row)  fmt 0.0%
        values: J=0.881
    K  =1-(I16-J16)/I16   <- as written in K16  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.8935091278
    L  =average.weighted(J16:J20,H16:H20)   <- Google-only formula recovered from the export wrapper, as in L16; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.9067901551
    M  =Sources!$A$21   <- as written in M16  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O16  (pattern 5 of 5 in this row)
        values: O=HKI, Data report, 2021
[17] D="Door-to-door" | E="Centre-Sud" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2022]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=143772  fmt #,##0
    I  entered values: I=1.01  fmt 0.0%
    J  ='Coverage (2019-2022)'!E44   <- as written in J17  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.91
    K  =1-(I17-J17)/I17   <- as written in K17  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.900990099
    M  =Sources!$A$21   <- as written in M17  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O17  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[18] D="Door-to-door" | E="Hauts-Bassins" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2022]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=312686  fmt #,##0
    I  entered values: I=0.963  fmt 0.0%
    J  ='Coverage (2019-2022)'!E45   <- as written in J18  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.942
    K  =1-(I18-J18)/I18   <- as written in K18  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.9781931464
    M  =Sources!$A$21   <- as written in M18  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O18  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[19] D="Door-to-door" | E="Plateau-Central" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2022]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=162453  fmt #,##0
    I  entered values: I=0.963  fmt 0.0%
    J  ='Coverage (2019-2022)'!E46   <- as written in J19  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.878
    K  =1-(I19-J19)/I19   <- as written in K19  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.9117341641
    M  =Sources!$A$21   <- as written in M19  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O19  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[20] D="Door-to-door" | E="Sud-Ouest" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2022]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=145668  fmt #,##0
    I  entered values: I=1.122  fmt 0.0%
    J  ='Coverage (2019-2022)'!E47   <- as written in J20  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.909
    K  =1-(I20-J20)/I20   <- as written in K20  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.8101604278
    M  =Sources!$A$21   <- as written in M20  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O20  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[21] D="Door-to-door" | E="Centre-Ouest" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G:H  entered values: G=275559, H=283016  fmt #,##0
    I  entered values: I=0.9737  fmt 0.0%
    N  =Sources!$A$44   <- as written in N21
        values: N=HKI, GiveWell Data Report June 2022
    L:M  EMPTY (no value, no formula)
[22] D="Door-to-door" | E="Centre-Sud" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=148058, H=146891  fmt #,##0
    I  entered values: I=1.0079  fmt 0.0%
    N  =Sources!$A$44   <- as written in N22
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[23] D="Door-to-door" | E="Haut-Bassins" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=319000, H=324745  fmt #,##0
    I  entered values: I=0.9823  fmt 0.0%
    N  =Sources!$A$44   <- as written in N23
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[24] D="Door-to-door" | E="Plateau Central" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=169043, H=166145  fmt #,##0
    I  entered values: I=1.0174  fmt 0.0%
    N  =Sources!$A$44   <- as written in N24
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[25] D="Door-to-door" | E="Sud-Ouest" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=148810, H=149704  fmt #,##0
    I  entered values: I=0.994  fmt 0.0%
    N  =Sources!$A$44   <- as written in N25
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[26] D="Door-to-door" | E="Centre-Est" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=307282, H=286912  fmt #,##0
    I  entered values: I=1.071  fmt 0.0%
    N  =Sources!$A$44   <- as written in N26
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[27] D="Door-to-door" | E="Cascades" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=132993, H=138102  fmt #,##0
    I  entered values: I=0.963  fmt 0.0%
    N  =Sources!$A$44   <- as written in N27
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[28] D="Door-to-door" | E="Boucle du Mouhoun" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G:H  entered values: G=341641, H=340955  fmt #,##0
    I  entered values: I=1.002  fmt 0.0%
    N  =Sources!$A$44   <- as written in N28
        values: N=HKI, GiveWell Data Report June 2022
    L:M  EMPTY (no value, no formula)
[29] D="Door-to-door" | E="Cascades" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=134209, H=138102  fmt #,##0
    I  entered values: I=0.9718  fmt 0.0%
    N  =Sources!$A$44   <- as written in N29
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[30] D="Door-to-door" | E="Centre" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=336030, H=380936  fmt #,##0
    I  entered values: I=0.8821  fmt 0.0%
    N  =Sources!$A$44   <- as written in N30
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[31] D="Door-to-door" | E="Centre-Est" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=284777, H=286912  fmt #,##0
    I  entered values: I=0.9926  fmt 0.0%
    N  =Sources!$A$44   <- as written in N31
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[32] D="Door-to-door" | E="Centre-Nord" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=272512, H=305243  fmt #,##0
    I  entered values: I=0.8928  fmt 0.0%
    N  =Sources!$A$44   <- as written in N32
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[33] D="Door-to-door" | E="Centre-Ouest" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=285308, H=283016  fmt #,##0
    I  entered values: I=1.0081  fmt 0.0%
    N  =Sources!$A$44   <- as written in N33
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[34] D="Door-to-door" | E="Centre-Sud" | F="Part of a cost-effectiveness study" [note]
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=171067, H=146891  fmt #,##0
    I:J  entered values: I=1.1646, J=0.868  fmt 0.0%
    K  =1-(I34-J34)/I34   <- as written in K34  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: K=0.7453202816
    L  =J34   <- as written in L34  (pattern 2 of 4 in this row)  fmt 0.0%
        values: L=0.868
    M  =Sources!A21   <- as written in M34  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    N  =Sources!$A$44   <- as written in N34  (pattern 4 of 4 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[35] D="Door-to-door" | E="Est" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=277240, H=339817  fmt #,##0
    I  entered values: I=0.8159  fmt 0.0%
    N  =Sources!$A$44   <- as written in N35
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[36] D="Door-to-door" | E="Haut-Bassins" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=308447, H=324745  fmt #,##0
    I  entered values: I=0.9498  fmt 0.0%
    N  =Sources!$A$44   <- as written in N36
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[37] D="Door-to-door" | E="Nord" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=271664, H=291458  fmt #,##0
    I  entered values: I=0.9321  fmt 0.0%
    N  =Sources!$A$44   <- as written in N37
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[38] D="Door-to-door" | E="Plateau Central" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=168159, H=166145  fmt #,##0
    I  entered values: I=1.0121  fmt 0.0%
    N  =Sources!$A$44   <- as written in N38
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[39] D="Door-to-door" | E="Sahel" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=260829, H=239819  fmt #,##0
    I  entered values: I=1.0876  fmt 0.0%
    N  =Sources!$A$44   <- as written in N39
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[40] D="Door-to-door" | E="Sud-Ouest" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=150010, H=149704  fmt #,##0
    I  entered values: I=1.002  fmt 0.0%
    N  =Sources!$A$44   <- as written in N40
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[41] A="Cameroon" | D="Door-to-door" | E="Littoral Region / Wouri Division" | F="Low performance" | M="Not available" | Q="HKI VAS project year 1 report 2014 reports that this survey took place in "Littoral Region / Wouri Division," but HKI analysis of PECS data March 2017 reports that the survey took place in "Doula.""
    B  entered values: B=2013  fmt 0
    C  entered values: C=1
    G:H  entered values: G=326135, H=400813  fmt #,##0
    I  =G41/H41   <- as written in I41  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=0.8136836879
    J  entered values: J=0.714  fmt 0.0%
    K  =1-(I41-J41)/I41   <- as written in K41  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.8774908611
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N41  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O41  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P41  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[42] D="Door-to-door" | E="Littoral Region / Wouri Division" | F="Low performance" | M="Not available" | Q="HKI VAS project year 1 report 2014 reports that this survey took place in "Littoral Region / Wouri Division," but HKI analysis of PECS data March 2017 reports that the survey took place in "Doula.""
    B  entered values: B=2013  fmt 0
    C  entered values: C=2
    G:H  entered values: G=417858, H=400813  fmt #,##0
    I  =G42/H42   <- as written in I42  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=1.042526066
    J  entered values: J=0.798  fmt 0.0%
    K  =1-(I42-J42)/I42   <- as written in K42  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.7654484873
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N42  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O42  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P42  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[43] D="Door-to-door" | E="Littoral Region" | F="Low performance" | M="Not available" | Q="Both HKI VAS project year 2 report 2015 and Janmohamed and Doledec 2017 report that this coverage survey found a coverage rate of 92.3%, but HKI analysis of PECS data March 2017 reports a slightly different rate of 90.48%."
    B  entered values: B=2014  fmt 0
    C  entered values: C=2
    G:H  entered values: G=516978, H=524230  fmt #,##0
    I  =G43/H43   <- as written in I43  (pattern 1 of 6 in this row)  fmt 0.0%
        values: I=0.9861663774
    J  =(800+829)/(878+886)   <- as written in J43  (pattern 2 of 6 in this row)  fmt 0.0%
        values: J=0.9234693878
    K  =1-(I43-J43)/I43   <- as written in K43  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: K=0.9364235173
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N43  (pattern 4 of 6 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/chmp1e14x5sm40j1i6zdp4f4gtao0sbq","HKI VAS project year 2 report 2015")   <- as written in O43  (pattern 5 of 6 in this row)
        values: O=HKI VAS project year 2 report 2015
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P43  (pattern 6 of 6 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[44] D="-" | E="Central (supervision and visibility only)" | F="N/A" | G="N/A" [note] | H:M="-"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
[45] D="Mixed" [note] | E="Adamawa" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=358159, H=346900  fmt #,##0
    I  entered values: I=1.03  fmt 0%
    N  =Sources!$A$44   <- as written in N45
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[46] D="Mixed" [note] | E="Centre" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=685677, H=954481  fmt #,##0
    I  entered values: I=0.72  fmt 0%
    N  =Sources!$A$44   <- as written in N46
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[47] D="Mixed" [note] | E="East" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=294799, H=283813  fmt #,##0
    I  entered values: I=1.04  fmt 0%
    N  =Sources!$A$44   <- as written in N47
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[48] D="Mixed" [note] | E="Littoral" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=423481, H=543779  fmt #,##0
    I  entered values: I=0.78  fmt 0%
    N  =Sources!$A$44   <- as written in N48
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[49] D="Mixed" [note] | E="West" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=352822, H=427963  fmt #,##0
    I  entered values: I=0.82  fmt 0%
    N  =Sources!$A$44   <- as written in N49
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[50] D="Mixed" [note] | E="South" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G:H  entered values: G=108338, H=119638  fmt #,##0
    I  entered values: I=0.91  fmt 0%
    N  =Sources!$A$44   <- as written in N50
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[51] D="Unknown as of Nov 2022" [note] | E="Central and Littoral" | F="Requested by GiveWell" | G:I="Unknown as of Nov 2022" [note]
    B  entered values: B=2022  fmt 0
    C  entered values: C=1
    J  entered values: J=0.677  fmt 0.0%
    L  =J51   <- as written in L51  (pattern 1 of 2 in this row)  fmt 0.0%
        values: L=0.677
    M  =Sources!A$49   <- as written in M51  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: M=HKI, post-event coverage survey report, …
    K  EMPTY (no value, no formula)
[52] A="Côte d'Ivoire" | D="Door-to-door" [note] | E="Stratum 1, 18 unspecified districts, HKI focus area" [note] | F="Requested by GiveWell" | G="Not available" | H="not available" | I="97.76% (3-stratum average)" [note]
    B  entered values: B=2018  fmt 0
    C  entered values: C=2
    J  entered values: J=0.9245  fmt 0.0%
    K  =1-(97.76%-J52)/97.76%   <- as written in K52  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: K=0.9456833061
    L  =J52   <- as written in L52  (pattern 2 of 3 in this row)  fmt 0.0%
        values: L=0.9245
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Cote_d_Ivoire_round_2_2018.pdf","HKI post-event coverage survey report, Côte d'Ivoire round 2 2018")   <- as written in M52  (pattern 3 of 3 in this row)
        values: M=HKI post-event coverage survey report, C…
[53] D="Door-to-door" | E="46 districts (HKI-supported)" | F="N/A" | G="Not available" | J="Not available" | K="-" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Côte d'Ivoire, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=1
    H  entered values: H=2808461  fmt #,##0
    I  entered values: I=0.95  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O53
        values: O=HKI distribution methods for VAS mass di…
    L  EMPTY (no value, no formula)
[54] D="Door-to-door" | E="46 districts (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Côte d'Ivoire, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=2
    H  entered values: H=2746655  fmt #,##0
    I  entered values: I=0.98  fmt 0.0%
    J  ='Coverage (2019-2022)'!E13   <- as written in J54  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.865
    K  =1-(I54-J54)/I54   <- as written in K54  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.8826530612
    L  =J54   <- as written in L54  (pattern 3 of 4 in this row)  fmt 0.0%
        values: L=0.865
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O54  (pattern 4 of 4 in this row)
        values: O=HKI distribution methods for VAS mass di…
[55] D="Door-to-door" | E="72 districts (45 districts supported by HKI)" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    C  entered values: C=2
    H  entered values: H=3477290  fmt #,##0
    I  entered values: I=0.984  fmt 0.0%
    J  ='Coverage (2019-2022)'!E48   <- as written in J55  (pattern 1 of 5 in this row)  fmt 0.0%
        values: J=0.92
    K  =1-(I55-J55)/I55   <- as written in K55  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.9349593496
    L  =J55   <- as written in L55  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.92
    M  =Sources!A25   <- as written in M55  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O55  (pattern 5 of 5 in this row)
        values: O=HKI, Data report, 2021
[56] D="Mixed" [note] | E="36 districts" [note] | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H56*I56   <- as written in G56  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=3279256.4
    H  entered values: H=3346180  fmt #,##0
    I  entered values: I=0.98  fmt 0%
    N  =Sources!$A$44   <- as written in N56  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[57] D="Mixed" [note] | E="36 districts" [note] | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H57*I57   <- as written in G57  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=3312718.2
    H  entered values: H=3346180  fmt #,##0
    I  entered values: I=0.99  fmt 0%
    J  entered values: J=0.8  fmt 0.0%
    K  =1-(I57-J57)/I57   <- as written in K57  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.8080808081
    L  =J57   <- as written in L57  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.8
    M  =Sources!A40   <- as written in M57  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report s…
    N  =Sources!$A$44   <- as written in N57  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
[58] A="Democratic Republic of the Congo" | D="Door-to-door" | E="Katanga region" | F="Low performance" | M="Not available" | Q="Both HKI VAS project year 1 report 2014 and Janmohamed and Doledec 2017 report that this coverage survey found a coverage rate of 75.4%, but HKI analysis of PECS data March 2017 reports a slightly different rate of 75.68%."
    B  entered values: B=2013  fmt 0
    C  entered values: C=2
    G:H  entered values: G=2295043, H=2131334  fmt #,##0
    I  =G58/H58   <- as written in I58  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=1.07681058
    J  entered values: J=0.754  fmt 0.0%
    K  =1-(I58-J58)/I58   <- as written in K58  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.7002160029
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N58  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O58  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P58  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[59] D="Fixed + outreach" | E="Bas Congo Province" | F="Low performance" | O:P="-" | Q="Survey included in HKI analysis of PECS data March 2017, but not mentioned in Janmohamed and Doledec 2017."
    B  entered values: B=2014  fmt 0
    C  entered values: C=2
    G:H  entered values: G=553691, H=610458  fmt #,##0
    I  =G59/H59   <- as written in I59  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=0.9070091636
    J  entered values: J=0.9109  fmt 0.0%
    K  =1-(I59-J59)/I59   <- as written in K59  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=1.004289743
    M  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_DRC_PECS_report_2014.pdf","HKI DRC PECS report 2014")   <- as written in M59  (pattern 3 of 4 in this row)
        values: M=HKI DRC PECS report 2014
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N59  (pattern 4 of 4 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    L  EMPTY (no value, no formula)
[60] D="Fixed + outreach" | E="Tshilenge and Diulu health zones in Kasai Oriental province" | F="Study" | G="-" [note] | I="-" | K="-"
    B  entered values: B=2015  fmt 0
    C  entered values: C=2
    J  entered values: J=0.895  fmt 0.0%
    M  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_DRC_PECS_report_2015.pdf","HKI DRC PECS report 2015")   <- as written in M60  (pattern 1 of 2 in this row)
        values: M=HKI DRC PECS report 2015
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N60  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    H,L  EMPTY (no value, no formula)
[61] D="Door-to-door" | E="Mwene-Ditu and Kanda-kanda health zones in Kasai Oriental province" | F="Study" | G="-" [note] | I="-" | K="-"
    B  entered values: B=2015  fmt 0
    C  entered values: C=2
    J  entered values: J=0.891  fmt 0.0%
    M  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_DRC_PECS_report_2015.pdf","HKI DRC PECS report 2015")   <- as written in M61  (pattern 1 of 2 in this row)
        values: M=HKI DRC PECS report 2015
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N61  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    H,L  EMPTY (no value, no formula)
[62] D="Intensive routinization (community-based distribution)" [note] | E="Kasai Oriental" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H62*I62   <- as written in G62  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=901969.668
    H  entered values: H=928908  fmt #,##0
    I  entered values: I=0.971  fmt 0.0%
    N  =Sources!$A$44   <- as written in N62  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[63] D="Intensive routinization (community-based distribution)" [note] | E="Kongo Central" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H63*I63   <- as written in G63  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=541564.664
    H  entered values: H=632669  fmt #,##0
    I  entered values: I=0.856  fmt 0.0%
    N  =Sources!$A$44   <- as written in N63  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[64] D="Intensive routinization (community-based distribution)" [note] | E="Kinshasa" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H64*I64   <- as written in G64  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1260117.976
    H  entered values: H=1671244  fmt #,##0
    I  entered values: I=0.754  fmt 0.0%
    N  =Sources!$A$44   <- as written in N64  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[65] D="Intensive routinization (community-based distribution)" [note] | E="Kasai Oriental" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H65*I65   <- as written in G65  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=921476.736
    H  entered values: H=928908  fmt #,##0
    I  entered values: I=0.992  fmt 0.0%
    N  =Sources!$A$44   <- as written in N65  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[66] D="Intensive routinization (community-based distribution)" [note] | E="Kongo Central" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H66*I66   <- as written in G66  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=728844.298
    H  entered values: H=739193  fmt #,##0
    I  entered values: I=0.986  fmt 0.00%
    N  =Sources!$A$44   <- as written in N66  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[67] D="Intensive routinization (community-based distribution)" [note] | E="Kinshasa" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H67*I67   <- as written in G67  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1648011.6
    H  entered values: H=1745775  fmt #,##0
    I  entered values: I=0.944  fmt 0.00%
    N  =Sources!$A$44   <- as written in N67  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[68] D="Intensive routinization (community-based distribution)" [note] | E="Kasai Oriental" | F="Requested by GiveWell" | G:H="Not available" | N="As of Nov. 2022, we have not yet received the data report for 2022"
    B  entered values: B=2022  fmt 0
    C  entered values: C=1
    I  entered values: I=0.987  fmt 0.00%
    J  ='Coverage (2019-2022)'!E107   <- as written in J68  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.911
    K  =1-(I68-J68)/I68   <- as written in K68  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.9229989868
    L  =J68   <- as written in L68  (pattern 3 of 4 in this row)  fmt 0.0%
        values: L=0.911
    M  =Sources!A$51   <- as written in M68  (pattern 4 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
[69] D="Intensive routinization (community-based distribution)" [note] | E="Kongo Central" | F="N/A" | G:H="Not available" | J="Not available" | N="As of Nov. 2022, we have not yet received the data report for 2023"
    B  entered values: B=2022  fmt 0
    C  entered values: C=1
    M  =Sources!A$51   <- as written in M69
        values: M=HKI, post-event coverage survey report, …
    I,K:L  EMPTY (no value, no formula)
[70] D="Intensive routinization (community-based distribution)" [note] | E="Kinshasa" | F="N/A" | G:H="Not available" | J="Not available" | N="As of Nov. 2022, we have not yet received the data report for 2024"
    B  entered values: B=2022  fmt 0
    C  entered values: C=1
    M  =Sources!A$51   <- as written in M70
        values: M=HKI, post-event coverage survey report, …
    I,K:L  EMPTY (no value, no formula)
[71] A="Guinea" | D="Door-to-door" | E="Boké Region" | F="Low performance" | M="Not available" | Q="Survey results for Boké and Faranah regions appear to be combined in HKI analysis of PECS data March 2017."
    B  entered values: B=2013  fmt 0
    C  entered values: C=1
    G:H  entered values: G=191624, H=279734  fmt #,##0
    I  =G71/H71   <- as written in I71  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=0.6850221997
    J  entered values: J=0.894  fmt 0.0%
    K  =1-(I71-J71)/I71   <- as written in K71  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=1.305067194
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N71  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O71  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P71  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[72] D="Door-to-door" | E="Faranah Region" | F="Low performance" | M="Not available" | Q="Survey results for Boké and Faranah regions appear to be combined in HKI analysis of PECS data March 2017."
    B  entered values: B=2013  fmt 0
    C  entered values: C=1
    G:H  entered values: G=195687, H=193080  fmt #,##0
    I  =G72/H72   <- as written in I72  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=1.013502175
    J  entered values: J=0.924  fmt 0.0%
    K  =1-(I72-J72)/I72   <- as written in K72  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.9116901991
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N72  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O72  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P72  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[73] D="Door-to-door" | E="Mamou Region" | F="Low performance" | G:H="Data collection not completed" [note] | I="-" | K="-" | M="Not available" | Q="Both HKI VAS project year 1 report 2014 and Janmohamed and Doledec 2017 report that this coverage survey found a coverage rate of 81.1%, but HKI analysis of PECS data March 2017 reports a slightly different rate of 81.26%."
    B  entered values: B=2013  fmt 0
    C  entered values: C=2
    J  entered values: J=0.811  fmt 0.0%
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N73  (pattern 1 of 3 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O73  (pattern 2 of 3 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P73  (pattern 3 of 3 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[74] D="Door-to-door" | E="Kankan, Faranah (HKI focus area)" [note] | F="Requested by GiveWell"
    B  entered values: B=2018  fmt 0
    C  entered values: C=1
    G:H  entered values: G=573249, H=623826  fmt #,##0
    I  =G74/H74   <- as written in I74  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=0.9189245078
    J  entered values: J=0.702  fmt 0.0%
    K  =1-(I74-J74)/I74   <- as written in K74  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.7639365302
    L  =J74   <- as written in L74  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.702
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Guinea_round_1_2018.pdf","HKI post-event coverage survey report, Guinea round 1 2018")   <- as written in M74  (pattern 4 of 5 in this row)
        values: M=HKI post-event coverage survey report, G…
    N  =hyperlink("https://files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_annual_report_Guinea_2018.pdf","HKI, annual report, Guinea, 2018")   <- as written in N74  (pattern 5 of 5 in this row)  fmt #,##0
        values: N=HKI, annual report, Guinea, 2018
[75] D="Door-to-door" | E="Conakry (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Guinea, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=1
    H  entered values: H=366859  fmt #,##0
    I  entered values: I=1.46  fmt 0.0%
    J  ='Coverage (2019-2022)'!E15   <- as written in J75  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.843
    K  =1-(I75-J75)/I75   <- as written in K75  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.5773972603
    L  =average.weighted(J75:J78,H75:H78)   <- Google-only formula recovered from the export wrapper, as in L75; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.0%
        values: L=0.8564903178
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O75  (pattern 4 of 4 in this row)
        values: O=HKI distribution methods for VAS mass di…
[76] D="Door-to-door" | E="Kindia (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Guinea, 2019"
    B  entered values: B=2019  fmt 0
    H  entered values: H=379219  fmt #,##0
    I  entered values: I=1.25  fmt 0.0%
    J  ='Coverage (2019-2022)'!E$16   <- as written in J76  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.863
    K  =1-(I76-J76)/I76   <- as written in K76  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: K=0.6904
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O76  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,L  EMPTY (no value, no formula)
[77] D="Door-to-door" | E="Labé (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Guinea, 2019"
    B  entered values: B=2019  fmt 0
    H  entered values: H=219615  fmt #,##0
    I  entered values: I=1.08  fmt 0.0%
    J  ='Coverage (2019-2022)'!E$16   <- as written in J77  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.863
    K  =1-(I77-J77)/I77   <- as written in K77  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: K=0.7990740741
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O77  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,L  EMPTY (no value, no formula)
[78] D="Door-to-door" | E="Mamou (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Guinea, 2019"
    B  entered values: B=2019  fmt 0
    H  entered values: H=161425  fmt #,##0
    I  entered values: I=1.14  fmt 0.0%
    J  ='Coverage (2019-2022)'!E$16   <- as written in J78  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.863
    K  =1-(I78-J78)/I78   <- as written in K78  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: K=0.7570175439
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O78  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,L  EMPTY (no value, no formula)
[79] D="Door-to-door" | E="Conakry (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Guinea, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=2
    H  entered values: H=534184  fmt #,##0
    I  entered values: I=0.91  fmt 0.0%
    J  ='Coverage (2019-2022)'!E17   <- as written in J79  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.815
    K  =1-(I79-J79)/I79   <- as written in K79  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.8956043956
    L  =average.weighted(J79:J80,H79:H80)   <- Google-only formula recovered from the export wrapper, as in L79; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0.0%
        values: L=0.8098284984
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O79  (pattern 4 of 4 in this row)
        values: O=HKI distribution methods for VAS mass di…
[80] D="Door-to-door" | E="Kindia (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Guinea, 2019"
    B  entered values: B=2019  fmt 0
    H  entered values: H=473970  fmt #,##0
    I  entered values: I=0.94  fmt 0.0%
    J  ='Coverage (2019-2022)'!E$18   <- as written in J80  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.804
    K  =1-(I80-J80)/I80   <- as written in K80  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: K=0.8553191489
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O80  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,L  EMPTY (no value, no formula)
[81] D="Door-to-door" | E="Labé (HKI-supported)" | F="N/A" | G="Not available" | J="Not available" | K="-" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Guinea, 2019"
    B  entered values: B=2019  fmt 0
    H  entered values: H=237018  fmt #,##0
    I  entered values: I=0.96  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O81
        values: O=HKI distribution methods for VAS mass di…
    C,L  EMPTY (no value, no formula)
[82] D="Door-to-door" | E="Faranah (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    C  entered values: C=1
    H  entered values: H=216942  fmt #,##0
    I  entered values: I=0.98  fmt 0.0%
    J  ='Coverage (2019-2022)'!E49   <- as written in J82  (pattern 1 of 5 in this row)  fmt 0.0%
        values: J=0.723
    K  =1-(I82-J82)/I82   <- as written in K82  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.737755102
    L  =average.weighted(J82:J85,H82:H85)   <- Google-only formula recovered from the export wrapper, as in L82; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.723
    M  =Sources!$A$23   <- as written in M82  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O82  (pattern 5 of 5 in this row)
        values: O=HKI, Data report, 2021
[83] D="Door-to-door" | E="Kankan (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=443440  fmt #,##0
    I  entered values: I=0.9  fmt 0.0%
    J  ='Coverage (2019-2022)'!E49   <- as written in J83  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.723
    K  =1-(I83-J83)/I83   <- as written in K83  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.8033333333
    M  =Sources!$A$23   <- as written in M83  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O83  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[84] D="Door-to-door" | E="Kindia (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=444566  fmt #,##0
    I  entered values: I=1  fmt 0.0%
    J  ='Coverage (2019-2022)'!E49   <- as written in J84  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.723
    K  =1-(I84-J84)/I84   <- as written in K84  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.723
    M  =Sources!$A$23   <- as written in M84  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O84  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[85] D="Door-to-door" | E="Labé (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=227264  fmt #,##0
    I  entered values: I=0.99  fmt 0.0%
    J  ='Coverage (2019-2022)'!E49   <- as written in J85  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.723
    K  =1-(I85-J85)/I85   <- as written in K85  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.7303030303
    M  =Sources!$A$23   <- as written in M85  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O85  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[86] D="Door-to-door" | E="Kankan (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    C  entered values: C=2
    H  entered values: H=443440  fmt #,##0
    I  entered values: I=1  fmt 0.0%
    J  ='Coverage (2019-2022)'!E$50   <- as written in J86  (pattern 1 of 5 in this row)  fmt 0.0%
        values: J=0.708
    K  =1-(I86-J86)/I86   <- as written in K86  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.708
    L  =average.weighted(J86:J88,H86:H88)   <- Google-only formula recovered from the export wrapper, as in L86; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.708
    M  =Sources!$A$26   <- as written in M86  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O86  (pattern 5 of 5 in this row)
        values: O=HKI, Data report, 2021
[87] D="Door-to-door" | E="Kindia (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=444566  fmt #,##0
    I  entered values: I=1.05  fmt 0.0%
    J  ='Coverage (2019-2022)'!E$50   <- as written in J87  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.708
    K  =1-(I87-J87)/I87   <- as written in K87  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.6742857143
    M  =Sources!$A$26   <- as written in M87  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O87  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[88] D="Door-to-door" | E="Labé (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=227264  fmt #,##0
    I  entered values: I=1  fmt 0.0%
    J  ='Coverage (2019-2022)'!E$50   <- as written in J88  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.708
    K  =1-(I88-J88)/I88   <- as written in K88  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.708
    M  =Sources!$A$26   <- as written in M88  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O88  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[89] D="Door-to-door" | E="Kindia" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H89*I89   <- as written in G89  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=442644.48
    H  entered values: H=461088  fmt #,##0
    I  entered values: I=0.96  fmt 0%
    N  =Sources!$A$44   <- as written in N89  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    L:M  EMPTY (no value, no formula)
[90] D="Door-to-door" | E="Labe" | F="N/A" | J="Not available" | K="-"
    B  entered values: B=2021  fmt 0
    G  =H90*I90   <- as written in G90  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=225145.8
    H  entered values: H=227420  fmt #,##0
    I  entered values: I=0.99  fmt 0%
    N  =Sources!$A$44   <- as written in N90  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,L:M  EMPTY (no value, no formula)
[91] D="Door-to-door" | E="Kindia" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H91*I91   <- as written in G91  (pattern 1 of 6 in this row)  fmt #,##0
        values: G=520927.68
    H  entered values: H=500892  fmt #,##0
    I  entered values: I=1.04  fmt 0%
    J  ='Coverage (2019-2022)'!E$78   <- as written in J91  (pattern 2 of 6 in this row)  fmt 0.0%
        values: J=0.862
    K  =1-(I91-J91)/I91   <- as written in K91  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: K=0.8288461538
    L  =J91   <- as written in L91  (pattern 4 of 6 in this row)  fmt 0.0%
        values: L=0.862
    M  ='Coverage (2019-2022)'!K$78   <- as written in M91  (pattern 5 of 6 in this row)  fmt 0.0%
        values: M=Nutrition International, post-event cove…
    N  =Sources!$A$44   <- as written in N91  (pattern 6 of 6 in this row)
        values: N=HKI, GiveWell Data Report June 2022
[92] D="Door-to-door" | E="Labe" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H92*I92   <- as written in G92  (pattern 1 of 6 in this row)  fmt #,##0
        values: G=247660.38
    H  entered values: H=250162  fmt #,##0
    I  entered values: I=0.99  fmt 0%
    J  ='Coverage (2019-2022)'!E$78   <- as written in J92  (pattern 2 of 6 in this row)  fmt 0.0%
        values: J=0.862
    K  =1-(I92-J92)/I92   <- as written in K92  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: K=0.8707070707
    L  =J92   <- as written in L92  (pattern 4 of 6 in this row)  fmt 0.0%
        values: L=0.862
    M  ='Coverage (2019-2022)'!K$78   <- as written in M92  (pattern 5 of 6 in this row)  fmt 0.0%
        values: M=Nutrition International, post-event cove…
    N  =Sources!$A$44   <- as written in N92  (pattern 6 of 6 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[93] A="Kenya" | D="Fixed + outreach" | E="Matuga and Mumias sub-counties" | F="Low performance" | M="Not available"
    B  entered values: B=2013  fmt 0
    C  entered values: C=1
    G:H  entered values: G=18173, H=60454  fmt #,##0
    I  =G93/H93   <- as written in I93  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=0.3006087273
    J  entered values: J=0.583  fmt 0.0%
    K  =1-(I93-J93)/I93   <- as written in K93  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=1.939398118
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N93  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O93  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P93  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[94] D="Fixed + outreach" | E="Kwale county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=1
    H  entered values: H=1544848  fmt #,##0
    I  entered values: I=1.11  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O94
        values: O=HKI distribution methods for VAS mass di…
    K:L  EMPTY (no value, no formula)
[95] D="Fixed + outreach" | E="Siaya county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=1.07  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O95
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[96] D="Fixed + outreach" | E="Kilifi county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.79  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O96
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[97] D="Fixed + outreach" | E="Kakamega county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.6  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O97
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[98] D="Fixed + outreach" | E="Trans-nzoia county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.61  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O98
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[99] D="Fixed + outreach" | E="Bungoma county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.62  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O99
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[100] D="Fixed + outreach" | E="Busia county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=1.13  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O100
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[101] D="Fixed + outreach" | E="West Pokot county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.76  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O101
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[102] D="Fixed + outreach" | E="Kwale county" | F="Endline evaluation" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019" | Q="HKI, Final Evaluation of Every Child Thrives (ECT) Project in Kenya, 2020"
    B  entered values: B=2019  fmt 0
    C  entered values: C=2
    H  entered values: H=1544848  fmt #,##0
    I:J  entered values: I=1.33, J=0.81  fmt 0.0%
    K  =1-(I102-J102)/I102   <- as written in K102  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: K=0.6090225564
    L  =J102   <- as written in L102  (pattern 2 of 3 in this row)  fmt 0.0%
        values: L=0.81
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O102  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
[103] D="Fixed + outreach" | E="Siaya county" | F="Endline evaluation" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019" | Q="HKI, Final Evaluation of Every Child Thrives (ECT) Project in Kenya, 2020"
    B  entered values: B=2019  fmt 0
    I:J  entered values: I=1.22, J=0.61  fmt 0.0%
    K  =1-(I103-J103)/I103   <- as written in K103  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: K=0.5
    L  =J103   <- as written in L103  (pattern 2 of 3 in this row)  fmt 0.0%
        values: L=0.61
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O103  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,H  EMPTY (no value, no formula)
[104] D="Fixed + outreach" | E="Kilifi county" | F="Endline evaluation" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019" | Q="HKI, Final Evaluation of Every Child Thrives (ECT) Project in Kenya, 2020"
    B  entered values: B=2019  fmt 0
    I:J  entered values: I=1.18, J=0.74  fmt 0.0%
    K  =1-(I104-J104)/I104   <- as written in K104  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: K=0.6271186441
    L  =J104   <- as written in L104  (pattern 2 of 3 in this row)  fmt 0.0%
        values: L=0.74
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O104  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,H  EMPTY (no value, no formula)
[105] D="Fixed + outreach" | E="Kakamega county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.5  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O105
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[106] D="Fixed + outreach" | E="Trans-nzoia county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.69  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O106
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[107] D="Fixed + outreach" | E="Bungoma county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.6  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O107
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[108] D="Fixed + outreach" | E="Busia county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.75  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O108
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[109] D="Fixed + outreach" | E="West Pokot county" | F="Endline evaluation" | G="Not available" | J="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Kenya, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.76  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O109
        values: O=HKI distribution methods for VAS mass di…
    C,H,K:L  EMPTY (no value, no formula)
[110] D="Door-to-door" | E="Bungoma county" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    C  entered values: C=2
    H  entered values: H=198975  fmt #,##0
    I:J  entered values: I=1.0302, J=0.834  fmt 0.0%
    K  =1-(I110-J110)/I110   <- as written in K110  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: K=0.8095515434
    L  =AVERAGE.WEIGHTED(J110:J111,H110:H111)   <- Google-only formula recovered from the export wrapper, as in L110; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.0%
        values: L=0.7872274653
    M  =Sources!A$24   <- as written in M110  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O110  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
[111] D="Door-to-door" | E="Trans-nzoia county" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    H  entered values: H=118968  fmt #,##0
    I:J  entered values: I=1.287, J=0.709  fmt 0.0%
    K  =1-(I111-J111)/I111   <- as written in K111  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: K=0.5508935509
    M  =Sources!A$24   <- as written in M111  (pattern 2 of 3 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O111  (pattern 3 of 3 in this row)
        values: O=HKI, Data report, 2021
    C,L  EMPTY (no value, no formula)
[112] D="Mixed" [note] | E="Bungoma" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H112*I112   <- as written in G112  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=241141.948
    H  entered values: H=205402  fmt #,##0
    I  entered values: I=1.174  fmt 0.0%
    N  =Sources!$A$44   <- as written in N112  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[113] D="Mixed" [note] | E="Elgeyo Marakwet" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H113*I113   <- as written in G113  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=42185.556
    H  entered values: H=57162  fmt #,##0
    I  entered values: I=0.738  fmt 0.0%
    N  =Sources!$A$44   <- as written in N113  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[114] D="Mixed" [note] | E="Kakamega" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H114*I114   <- as written in G114  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=192543.12
    H  entered values: H=209286  fmt #,##0
    I  entered values: I=0.92  fmt 0.0%
    N  =Sources!$A$44   <- as written in N114  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[115] D="Mixed" [note] | E="Kilifi" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H115*I115   <- as written in G115  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=249580.32
    H  entered values: H=189076  fmt #,##0
    I  entered values: I=1.32  fmt 0.0%
    N  =Sources!$A$44   <- as written in N115  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[116] D="Mixed" [note] | E="Kirinyaga" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H116*I116   <- as written in G116  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=58029.568
    H  entered values: H=53336  fmt #,##0
    I  entered values: I=1.088  fmt 0.0%
    N  =Sources!$A$44   <- as written in N116  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[117] D="Mixed" [note] | E="Kwale" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H117*I117   <- as written in G117  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=179635.755
    H  entered values: H=123461  fmt #,##0
    I  entered values: I=1.455  fmt 0.0%
    N  =Sources!$A$44   <- as written in N117  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[118] D="Mixed" [note] | E="Siaya" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H118*I118   <- as written in G118  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=146934.495
    H  entered values: H=120735  fmt #,##0
    I  entered values: I=1.217  fmt 0.0%
    N  =Sources!$A$44   <- as written in N118  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[119] D="Mixed" [note] | E="Taita Taveta" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H119*I119   <- as written in G119  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=41798.648
    H  entered values: H=36158  fmt #,##0
    I  entered values: I=1.156  fmt 0.0%
    N  =Sources!$A$44   <- as written in N119  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[120] D="Mixed" [note] | E="Tharaka Nithi" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H120*I120   <- as written in G120  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=53080.894
    H  entered values: H=36913  fmt #,##0
    I  entered values: I=1.438  fmt 0.0%
    N  =Sources!$A$44   <- as written in N120  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[121] D="Mixed" [note] | E="Trans Nzoia" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H121*I121   <- as written in G121  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=169389.144
    H  entered values: H=122391  fmt #,##0
    I  entered values: I=1.384  fmt 0.0%
    N  =Sources!$A$44   <- as written in N121  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[122] D="Mixed" [note] | E="Uasin Gishu" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H122*I122   <- as written in G122  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=143013.585
    H  entered values: H=130845  fmt #,##0
    I  entered values: I=1.093  fmt 0.0%
    N  =Sources!$A$44   <- as written in N122  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[123] D="Mixed" [note] | E="Bungoma" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H123*I123   <- as written in G123  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=232104.26
    H  entered values: H=205402  fmt #,##0
    I  entered values: I=1.13  fmt 0%
    N  =Sources!$A$44   <- as written in N123  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[124] D="Mixed" [note] | E="Elgeyo Marakwet" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H124*I124   <- as written in G124  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=59219.832
    H  entered values: H=57162  fmt #,##0
    I  entered values: I=1.036  fmt 0.00%
    N  =Sources!$A$44   <- as written in N124  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[125] D="Mixed" [note] | E="Kakamega" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H125*I125   <- as written in G125  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=179148.816
    H  entered values: H=209286  fmt #,##0
    I  entered values: I=0.856  fmt 0.00%
    N  =Sources!$A$44   <- as written in N125  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[126] D="Mixed" [note] | E="Kilifi" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H126*I126   <- as written in G126  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=231807.176
    H  entered values: H=189076  fmt #,##0
    I  entered values: I=1.226  fmt 0.00%
    N  =Sources!$A$44   <- as written in N126  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[127] D="Mixed" [note] | E="Kirinyaga" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H127*I127   <- as written in G127  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=53549.344
    H  entered values: H=53336  fmt #,##0
    I  entered values: I=1.004  fmt 0.00%
    N  =Sources!$A$44   <- as written in N127  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[128] D="Mixed" [note] | E="Kwale" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H128*I128   <- as written in G128  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=149264.349
    H  entered values: H=123461  fmt #,##0
    I  entered values: I=1.209  fmt 0.00%
    N  =Sources!$A$44   <- as written in N128  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[129] D="Mixed" [note] | E="Siaya" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H129*I129   <- as written in G129  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=155265.21
    H  entered values: H=120735  fmt #,##0
    I  entered values: I=1.286  fmt 0.00%
    N  =Sources!$A$44   <- as written in N129  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[130] D="Mixed" [note] | E="Taita Taveta" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H130*I130   <- as written in G130  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=48270.93
    H  entered values: H=36158  fmt #,##0
    I  entered values: I=1.335  fmt 0.00%
    N  =Sources!$A$44   <- as written in N130  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[131] D="Mixed" [note] | E="Tharaka Nithi" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H131*I131   <- as written in G131  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=39829.127
    H  entered values: H=36913  fmt #,##0
    I  entered values: I=1.079  fmt 0.00%
    N  =Sources!$A$44   <- as written in N131  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[132] D="Mixed" [note] | E="Trans Nzoia" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H132*I132   <- as written in G132  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=187258.23
    H  entered values: H=122391  fmt #,##0
    I  entered values: I=1.53  fmt 0%
    N  =Sources!$A$44   <- as written in N132  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[133] D="Mixed" [note] | E="Uasin Gishu" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H133*I133   <- as written in G133  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=162378.645
    H  entered values: H=130845  fmt #,##0
    I  entered values: I=1.241  fmt 0.00%
    N  =Sources!$A$44   <- as written in N133  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[134] D="Mixed" [note] | E="Taita Taveta" | F="Requested by GiveWell" | G:H="Unknown as of Nov 2022" [note]
    B  entered values: B=2022  fmt 0
    C  entered values: C=1
    I:J,L  entered values: I=1.19, J=0.9, L=0.9  fmt 0.00%
    K  =1-(I134-J134)/I134   <- as written in K134  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: K=0.756302521
    M  =Sources!A47   <- as written in M134  (pattern 2 of 2 in this row)
        values: M=HKI, post-event coverage survey report, …
[135] A="Mali" | D="Door-to-door" | E="Sikasso Region" | F="Low performance" | M="Not available" | P="-" | Q="This coverage survey is mentioned in HKI VAS project year 2 report 2015 (pg 53), but not results are reported in that source. This survey is not included in Janmohamed and Doledec 2017."
    B  entered values: B=2014  fmt 0
    C  entered values: C=2
    G:H  entered values: G=1106182, H=1059906  fmt #,##0
    I  =G135/H135   <- as written in I135  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=1.043660476
    J  entered values: J=0.9744  fmt 0.0%
    K  =1-(I135-J135)/I135   <- as written in K135  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.9336369661
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N135  (pattern 3 of 4 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/chmp1e14x5sm40j1i6zdp4f4gtao0sbq","HKI VAS project year 2 report 2015")   <- as written in O135  (pattern 4 of 4 in this row)
        values: O=HKI VAS project year 2 report 2015
    L  EMPTY (no value, no formula)
[136] D="Door-to-door" | E="Ségou region" | F="Requested by GiveWell"
    B  entered values: B=2018  fmt 0
    C  entered values: C=1
    G  =71965+685707   <- as written in G136  (pattern 1 of 6 in this row)  fmt #,##0
        values: G=757672
    H  =61418+552761   <- as written in H136  (pattern 2 of 6 in this row)  fmt #,##0
        values: H=614179
    I  =G136/H136   <- as written in I136  (pattern 3 of 6 in this row)  fmt 0.0%
        values: I=1.233633843
    J  entered values: J=0.862  fmt 0.0%
    K  =1-(I136-J136)/I136   <- as written in K136  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: K=0.6987486643
    L  =AVERAGE.WEIGHTED(J136:J138,H136:H138)   <- Google-only formula recovered from the export wrapper, as in L136; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt 0.0%
        values: L=0.8099640277
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Mali_round_1_2018.pdf","HKI post-event coverage survey report, Mali round 1 2018")   <- as written in M136  (pattern 6 of 6 in this row)
        values: M=HKI post-event coverage survey report, M…
[137] D="Door-to-door" | E="Kayes region" | F="Requested by GiveWell"
    B  entered values: B=2018  fmt 0
    G  =61284+477029   <- as written in G137  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=538313
    H  =63058+451568   <- as written in H137  (pattern 2 of 5 in this row)  fmt #,##0
        values: H=514626
    I  =G137/H137   <- as written in I137  (pattern 3 of 5 in this row)  fmt 0.0%
        values: I=1.046027601
    J  entered values: J=0.794  fmt 0.0%
    K  =1-(I137-J137)/I137   <- as written in K137  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: K=0.7590621887
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Mali_round_1_2018.pdf","HKI post-event coverage survey report, Mali round 1 2018")   <- as written in M137  (pattern 5 of 5 in this row)
        values: M=HKI post-event coverage survey report, M…
    C,L  EMPTY (no value, no formula)
[138] D="Door-to-door" | E="National" | F="Requested by GiveWell"
    B  entered values: B=2018  fmt 0
    G  =552893+4973687   <- as written in G138  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=5526580
    H  =490347+4292845   <- as written in H138  (pattern 2 of 5 in this row)  fmt #,##0
        values: H=4783192
    I  =G138/H138   <- as written in I138  (pattern 3 of 5 in this row)  fmt 0.0%
        values: I=1.155416718
    J  entered values: J=0.805  fmt 0.0%
    K  =1-(I138-J138)/I138   <- as written in K138  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: K=0.6967183249
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Mali_round_1_2018.pdf","HKI post-event coverage survey report, Mali round 1 2018")   <- as written in M138  (pattern 5 of 5 in this row)
        values: M=HKI post-event coverage survey report, M…
    C,L  EMPTY (no value, no formula)
[139] D="Door-to-door" | E="Kayes region" | F="Requested by GiveWell" | G:I="Not available" | K="-"
    B  entered values: B=2018  fmt 0
    C  entered values: C=2
    J  entered values: J=0.8545  fmt 0.0%
    L  =AVERAGE(J139:J140)   <- as written in L139  (pattern 1 of 2 in this row)  fmt 0.0%
        values: L=0.86875
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Mali_round_2_2018.pdf","HKI post-event coverage survey report, Mali round 2 2018")   <- as written in M139  (pattern 2 of 2 in this row)
        values: M=HKI post-event coverage survey report, M…
[140] D="Door-to-door" | E="Ségou region" | F="Requested by GiveWell" | G:I="Not available" | K="-"
    B  entered values: B=2018  fmt 0
    J  entered values: J=0.883  fmt 0.0%
    M  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Mali_round_2_2018.pdf","HKI post-event coverage survey report, Mali round 2 2018")   <- as written in M140
        values: M=HKI post-event coverage survey report, M…
    C,L  EMPTY (no value, no formula)
[141] D="Door-to-door" | E="Kayes region (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Mali, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=1
    H  entered values: H=2701314  fmt #,##0
    I  entered values: I=0.993  fmt 0.0%
    J  ='Coverage (2019-2022)'!E19   <- as written in J141  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.741
    K  =1-(I141-J141)/I141   <- as written in K141  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.746223565
    L  =AVERAGE(J141:J143)   <- as written in L141  (pattern 3 of 4 in this row)  fmt 0.0%
        values: L=0.7396666667
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O141  (pattern 4 of 4 in this row)
        values: O=HKI distribution methods for VAS mass di…
[142] D="Door-to-door" | E="Ségou region (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Mali, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=0.829  fmt 0.0%
    J  ='Coverage (2019-2022)'!E19   <- as written in J142  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.741
    K  =1-(I142-J142)/I142   <- as written in K142  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: K=0.8938480097
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O142  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,H,L  EMPTY (no value, no formula)
[143] D="Door-to-door" | E="Sikasso Region (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | I="Not available" | K="-" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Mali, 2019"
    B  entered values: B=2019  fmt 0
    J  ='Coverage (2019-2022)'!E20   <- as written in J143  (pattern 1 of 2 in this row)  fmt 0.0%
        values: J=0.737
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O143  (pattern 2 of 2 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,H,L  EMPTY (no value, no formula)
[144] D="Door-to-door" | E="Kayes and Segou regions" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    C  entered values: C=2
    H  entered values: H=1712648  fmt #,##0
    I  =average.weighted({0.882,0.863},{780268,932380})   <- Google-only formula recovered from the export wrapper, as in I144; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=0.8716562399
    J  entered values: J=0.688  fmt 0.0%
    K  =1-(I144-J144)/I144   <- as written in K144  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.7893019845
    L  =J144   <- as written in L144  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.688
    M  =Sources!A27   <- as written in M144  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O144  (pattern 5 of 5 in this row)
        values: O=HKI, Data report, 2021
[145] D="Door-to-door" | E="Kayes" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H145*I145   <- as written in G145  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=755057.82
    H  entered values: H=803253  fmt #,##0
    I  entered values: I=0.94  fmt 0%
    J  entered values: J=0.848  fmt 0.0%
    K  =1-(I145-J145)/I145   <- as written in K145  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.9021276596
    L  =J145   <- as written in L145  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.848
    M  ='Coverage (2019-2022)'!K$79   <- as written in M145  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    N  =Sources!$A$44   <- as written in N145  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
[146] D="Door-to-door" | E="Segou" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H146*I146   <- as written in G146  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=854300.7
    H  entered values: H=949223  fmt #,##0
    I  entered values: I=0.9  fmt 0%
    J  entered values: J=0.848  fmt 0.0%
    K  =1-(I146-J146)/I146   <- as written in K146  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.9422222222
    L  =J146   <- as written in L146  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.848
    M  ='Coverage (2019-2022)'!K$79   <- as written in M146  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    N  =Sources!$A$44   <- as written in N146  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[147] D="Door-to-door" | E="Koulikoro" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H147*I147   <- as written in G147  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=1168685.25
    H  entered values: H=1230195  fmt #,##0
    I  entered values: I=0.95  fmt 0%
    J  entered values: J=0.848  fmt 0.0%
    K  =1-(I147-J147)/I147   <- as written in K147  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.8926315789
    L  =J147   <- as written in L147  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.848
    M  ='Coverage (2019-2022)'!K$79   <- as written in M147  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    N  =Sources!$A$44   <- as written in N147  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[148] D="Door-to-door" | E="Kayes" | F="N/A" | J="Not available" | K:M="-"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H148*I148   <- as written in G148  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=779155.41
    H  entered values: H=803253  fmt #,##0
    I  entered values: I=0.97  fmt 0%
    N  =Sources!$A$44   <- as written in N148  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
[149] D="Door-to-door" | E="Segou" | F="N/A" | J="Not available" | K:M="-"
    B  entered values: B=2021  fmt 0
    G  =H149*I149   <- as written in G149  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=901761.85
    H  entered values: H=949223  fmt #,##0
    I  entered values: I=0.95  fmt 0%
    N  =Sources!$A$44   <- as written in N149  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[150] D="Door-to-door" | E="Koulikoro" | F="N/A" | J="Not available" | K:M="-"
    B  entered values: B=2021  fmt 0
    G  =H150*I150   <- as written in G150  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1131779.4
    H  entered values: H=1230195  fmt #,##0
    I  entered values: I=0.92  fmt 0%
    N  =Sources!$A$44   <- as written in N150  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[151] A="Mozambique" | D="Fixed + outreach" | E="National" | F="Monitoring" | M="Not available" | Q="The results of a coverage survey (85.3% coverage) for round 1 in 2013 in Mozambique are included in HKI analysis of PECS data March 2017, but it is reported to be a national-level survey, rather than a survey only of Mandlakazi and Chibuto districts. Janmohamed and Doledec 2017 appears to report on this survey (Pg 11, Table 1), but reports a slightly different coverage rate (85.0%)."
    B  entered values: B=2013  fmt 0
    C  entered values: C=1
    G:H  entered values: G=3886918, H=3989612  fmt #,##0
    I  =G151/H151   <- as written in I151  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=0.9742596523
    J  entered values: J=0.853  fmt 0.0%
    K  =1-(I151-J151)/I151   <- as written in K151  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.8755366169
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N151  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O151  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P151  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[152] D="Fixed + outreach" | E="Gaza province, Mandlakazi and Chibuto districts" | F="Low performance" | M="Not available" | Q="Coverage survey not mentioned in HKI VAS project year 2 report 2015. Coverage survey coverage reported in Janmohamed and Doledec 2017 (82.0%) is slightly different than the coverage reported in HKI analysis of PECS data March 2017."
    B  entered values: B=2014  fmt 0
    C  entered values: C=1
    G  =31373+34338   <- as written in G152  (pattern 1 of 7 in this row)  fmt #,##0
        values: G=65711
    H  =34985+29495   <- as written in H152  (pattern 2 of 7 in this row)  fmt #,##0
        values: H=64480
    I  =G152/H152   <- as written in I152  (pattern 3 of 7 in this row)  fmt 0.0%
        values: I=1.019091191
    J  entered values: J=0.8167  fmt 0.0%
    K  =1-(I152-J152)/I152   <- as written in K152  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: K=0.8014003135
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N152  (pattern 5 of 7 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/chmp1e14x5sm40j1i6zdp4f4gtao0sbq","HKI VAS project year 2 report 2015")   <- as written in O152  (pattern 6 of 7 in this row)
        values: O=HKI VAS project year 2 report 2015
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P152  (pattern 7 of 7 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[153] A="Niger" | D="Door-to-door" | E="Zinder region" | F="Low performance" | G:I="-" | K="-" | M="Not available" | O:P="-" | Q="Not mentioned in HKI VAS project year 2 report 2015 or Janmohamed and Doledec 2017."
    B  entered values: B=2014  fmt 0
    C  entered values: C=1
    J  entered values: J=0.8187  fmt 0.0%
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N153  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    L  EMPTY (no value, no formula)
[154] D="Door-to-door" | E="Six regions (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Niger, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=1
    H  entered values: H=5170238  fmt #,##0
    I  entered values: I=1.044  fmt 0.0%
    J  ='Coverage (2019-2022)'!E21   <- as written in J154  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.936
    K  =1-(I154-J154)/I154   <- as written in K154  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.8965517241
    L  =J154   <- as written in L154  (pattern 3 of 4 in this row)  fmt 0.0%
        values: L=0.936
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O154  (pattern 4 of 4 in this row)
        values: O=HKI distribution methods for VAS mass di…
[155] D="Door-to-door" | E="Dosso region (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Niger, 2019"
    B  entered values: B=2019  fmt 0
    C  entered values: C=2
    H  entered values: H=2081801  fmt #,##0
    I  entered values: I=0.97  fmt 0.0%
    J  ='Coverage (2019-2022)'!E22   <- as written in J155  (pattern 1 of 4 in this row)  fmt 0.0%
        values: J=0.877
    K  =1-(I155-J155)/I155   <- as written in K155  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.9041237113
    L  =AVERAGE(J155:J156)   <- as written in L155  (pattern 3 of 4 in this row)  fmt 0.0%
        values: L=0.877
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O155  (pattern 4 of 4 in this row)
        values: O=HKI distribution methods for VAS mass di…
[156] D="Door-to-door" | E="Zinder region (HKI-supported)" | F="Requested by GiveWell" | G="Not available" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Niger, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=1.06  fmt 0.0%
    J  ='Coverage (2019-2022)'!E23   <- as written in J156  (pattern 1 of 3 in this row)  fmt 0.0%
        values: J=0.877
    K  =1-(I156-J156)/I156   <- as written in K156  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: K=0.8273584906
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O156  (pattern 3 of 3 in this row)
        values: O=HKI distribution methods for VAS mass di…
    C,H,L  EMPTY (no value, no formula)
[157] D="Door-to-door" | E="Marabi region (HKI-supported)" | F="N/A" | G="Not available" | J="Not available" | K="-" | M="See sheet "Coverage (2019)"" | N="HKI, annual report, Niger, 2019"
    B  entered values: B=2019  fmt 0
    I  entered values: I=1.05  fmt 0.0%
    O  =hyperlink("https://docs.google.com/spreadsheets/d/1RaQvinJik4f9J7AwmWlPHbr8o5sTHA5qEoaaisx7OlM/edit#gid=0","HKI distribution methods for VAS mass distribution campaigns [2020]")   <- as written in O157
        values: O=HKI distribution methods for VAS mass di…
    C,H,L  EMPTY (no value, no formula)
[158] D="Door-to-door" | E="Maradi" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H158*I158   <- as written in G158  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1119689.46
    H  entered values: H=1191159  fmt #,##0
    I  entered values: I=0.94  fmt 0%
    N  =Sources!$A$44   <- as written in N158  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[159] D="Door-to-door" | E="Zinder" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H159*I159   <- as written in G159  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1149596.1
    H  entered values: H=1277329  fmt #,##0
    I  entered values: I=0.9  fmt 0%
    N  =Sources!$A$44   <- as written in N159  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[160] D="Door-to-door" | E="Dosso" | F="Requested by GiveWell" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H160*I160   <- as written in G160  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=615153.5
    H  entered values: H=647530  fmt #,##0
    I  entered values: I=0.95  fmt 0%
    N  =Sources!$A$44   <- as written in N160  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[161] D="Door-to-door" | E="Maradi" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H161*I161   <- as written in G161  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=1299649.65
    H  entered values: H=1339845  fmt #,##0
    I  entered values: I=0.97  fmt 0%
    J  entered values: J=0.899  fmt 0.0%
    K  =1-(I158-J161)/I158   <- as written in K161  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.9563829787
    L  =J161   <- as written in L161  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.899
    M  ='Coverage (2019-2022)'!K$80   <- as written in M161  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report N…
    N  =Sources!$A$44   <- as written in N161  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[162] D="Door-to-door" | E="Tahoua" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H162*I162   <- as written in G162  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=1097356.4
    H  entered values: H=1155112  fmt #,##0
    I  entered values: I=0.95  fmt 0%
    J  entered values: J=0.899  fmt 0.0%
    K  =1-(I159-J162)/I159   <- as written in K162  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.9988888889
    L  =J162   <- as written in L162  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.899
    M  ='Coverage (2019-2022)'!K$80   <- as written in M162  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report N…
    N  =Sources!$A$44   <- as written in N162  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[163] D="Door-to-door" | E="Zinder" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H163*I163   <- as written in G163  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=1342037.12
    H  entered values: H=1458736  fmt #,##0
    I  entered values: I=0.92  fmt 0%
    J  entered values: J=0.899  fmt 0.0%
    K  =1-(I160-J163)/I160   <- as written in K163  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.9463157895
    L  =J163   <- as written in L163  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.899
    M  ='Coverage (2019-2022)'!K$80   <- as written in M163  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report N…
    N  =Sources!$A$44   <- as written in N163  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[164] A="Nigeria" | D="Fixed + outreach" | E="Benue State" | F="Monitoring" | M="Not available" | P="-" | Q="Survey results for Benue and Akwa Ibom states appear to be combined in HKI analysis of PECS data March 2017. Coverage surveys from Nigeria not included in Janmohamed and Doledec 2017."
    B  entered values: B=2013  fmt 0
    C  entered values: C=2
    G:H  entered values: G=864515, H=934045  fmt #,##0
    I  =G164/H164   <- as written in I164  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=0.9255603317
    J  entered values: J=0.507  fmt 0.0%
    K  =1-(I164-J164)/I164   <- as written in K164  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.547776285
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N164  (pattern 3 of 4 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O164  (pattern 4 of 4 in this row)
        values: O=HKI VAS project year 1 report 2014
    L  EMPTY (no value, no formula)
[165] D="Fixed + outreach" | E="Akwa Ibom State" | F="Monitoring" | M="Not available" | P="-" | Q="Survey results for Benue and Akwa Ibom states appear to be combined in HKI analysis of PECS data March 2017. Coverage surveys from Nigeria not included in Janmohamed and Doledec 2017."
    B  entered values: B=2013  fmt 0
    G:H  entered values: G=864665, H=891714  fmt #,##0
    I  =G165/H165   <- as written in I165  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=0.9696662831
    J  entered values: J=0.452  fmt 0.0%
    K  =1-(I165-J165)/I165   <- as written in K165  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.4661397512
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N165  (pattern 3 of 4 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O165  (pattern 4 of 4 in this row)
        values: O=HKI VAS project year 1 report 2014
    C,L  EMPTY (no value, no formula)
[166] D="Fixed + outreach" | E="Ebonyi state" | F="Low performance" | M="Not available" | P="-" | Q="Coverage survey mentioned in HKI VAS project year 2 report, but no results reported. Not mentioned in Janmohamed and Doledec 2017."
    B  entered values: B=2014  fmt 0
    C  entered values: C=1
    G:H  entered values: G=299371, H=433735  fmt #,##0
    I  =G166/H166   <- as written in I166  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=0.6902163764
    J  entered values: J=0.5658  fmt 0.0%
    K  =1-(I166-J166)/I166   <- as written in K166  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.8197429377
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N166  (pattern 3 of 4 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/chmp1e14x5sm40j1i6zdp4f4gtao0sbq","HKI VAS project year 2 report 2015")   <- as written in O166  (pattern 4 of 4 in this row)
        values: O=HKI VAS project year 2 report 2015
    L  EMPTY (no value, no formula)
[167] D="Fixed + outreach" | E="Ekiti and Katsina states" | F="Low performance" | G:H="-" [note] | I="-" | K="-" | P="-" | Q="Not mentioned in HKI VAS project year 3 report 2016 or Janmohamed and Doledec 2017."
    B  entered values: B=2015  fmt 0
    C  entered values: C=1
    J  entered values: J=0.5501  fmt 0.0%
    M  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Helen_Keller_International/PECS_Nigeria_2014_R2_Ekiti_and_Katsina.pdf","HKI post-event coverage survey report Nigeria - Ekiti and Katsina states 2014")   <- as written in M167  (pattern 1 of 3 in this row)
        values: M=HKI post-event coverage survey report Ni…
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N167  (pattern 2 of 3 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/h9rlv8hpo8gz86dnc6d0gn11eyeedd6e","HKI VAS project year 3 report 2016")   <- as written in O167  (pattern 3 of 3 in this row)
        values: O=HKI VAS project year 3 report 2016
    L  EMPTY (no value, no formula)
[168] D="Fixed + outreach" | E="Federal Capital Territory (FCT), Abuja" | F="Low performance"
    B  entered values: B=2016  fmt 0
    C  entered values: C=2
    J  entered values: J=0.67  fmt 0.0%
    M  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_Nigeria_PECS_report_2016.pdf","HKI Nigeria PECS report 2016")   <- as written in M168  (pattern 1 of 2 in this row)
        values: M=HKI Nigeria PECS report 2016
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N168  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    G:I,K:L  EMPTY (no value, no formula)
[169] D="Door-to-door" [note] | E="Nasarawa state" | F="Requested by GiveWell" | G="Not available" | N="HKI distribution methods for VAS mass distribution campaigns [2021]"
    B  entered values: B=2020  fmt 0
    C  entered values: C=1
    H  entered values: H=1009834  fmt #,##0
    I:J  entered values: I=0.97, J=0.932  fmt 0.0%
    K  =1-(I169-J169)/I169   <- as written in K169  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: K=0.9608247423
    L  =J169   <- as written in L169  (pattern 2 of 4 in this row)  fmt 0.0%
        values: L=0.932
    M  =Sources!A22   <- as written in M169  (pattern 3 of 4 in this row)
        values: M=HKI, post-event coverage survey report, …
    O  =Sources!$A$28   <- as written in O169  (pattern 4 of 4 in this row)
        values: O=HKI, Data report, 2021
[170] D="Maternal Newborn and Child Health week (MNCHW)" [note] | E="Benue" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=1
    G  =H170*I170   <- as written in G170  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1179670.34
    H  entered values: H=1183220  fmt #,##0
    I  entered values: I=0.997  fmt 0.0%
    N  =Sources!$A$44   <- as written in N170  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[171] D="Maternal Newborn and Child Health week (MNCHW)" [note] | E="Nasarawa" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H171*I171   <- as written in G171  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=921763.947
    H  entered values: H=1136577  fmt #,##0
    I  entered values: I=0.811  fmt 0.0%
    N  =Sources!$A$44   <- as written in N171  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[172] D="Maternal Newborn and Child Health week (MNCHW)" [note] | E="Adamawa" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    C  entered values: C=2
    G  =H172*I172   <- as written in G172  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=861583.512
    H  entered values: H=875593  fmt #,##0
    I  entered values: I=0.984  fmt 0.0%
    N  =Sources!$A$44   <- as written in N172  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    K:M  EMPTY (no value, no formula)
[173] D="Maternal Newborn and Child Health week (MNCHW)" [note] | E="Akwa Ibom" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H173*I173   <- as written in G173  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=1021854.967
    H  entered values: H=1165171  fmt #,##0
    I:J  entered values: I=0.877, J=0.647  fmt 0.0%
    K  =1-(I173-J173)/I173   <- as written in K173  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.7377423033
    L  =J173   <- as written in L173  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.647
    M  ='Coverage (2019-2022)'!K$81   <- as written in M173  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    N  =Sources!$A$44   <- as written in N173  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[174] D="Maternal Newborn and Child Health week (MNCHW)" [note] | E="Benue" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H174*I174   <- as written in G174  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=1148906.62
    H  entered values: H=1183220  fmt #,##0
    I:J  entered values: I=0.971, J=0.681  fmt 0.0%
    K  =1-(I174-J174)/I174   <- as written in K174  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.701338826
    L  =J174   <- as written in L174  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.681
    M  ='Coverage (2019-2022)'!K$81   <- as written in M174  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    N  =Sources!$A$44   <- as written in N174  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[175] D="Maternal Newborn and Child Health week (MNCHW)" [note] | E="Nasarawa" | F="Requested by GiveWell"
    B  entered values: B=2021  fmt 0
    G  =H175*I175   <- as written in G175  (pattern 1 of 5 in this row)  fmt #,##0
        values: G=997914.606
    H  entered values: H=1136577  fmt #,##0
    I:J  entered values: I=0.878, J=0.761  fmt 0.0%
    K  =1-(I175-J175)/I175   <- as written in K175  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.8667425968
    L  =J175   <- as written in L175  (pattern 3 of 5 in this row)  fmt 0.0%
        values: L=0.761
    M  ='Coverage (2019-2022)'!K$81   <- as written in M175  (pattern 4 of 5 in this row)
        values: M=HKI, post-event coverage survey report, …
    N  =Sources!$A$44   <- as written in N175  (pattern 5 of 5 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C  EMPTY (no value, no formula)
[176] D="Maternal Newborn and Child Health week (MNCHW)" [note] | E="Taraba" | F="N/A" | J="Not available"
    B  entered values: B=2021  fmt 0
    G  =H176*I176   <- as written in G176  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=456949.375
    H  entered values: H=630275  fmt #,##0
    I  entered values: I=0.725  fmt 0.0%
    N  =Sources!$A$44   <- as written in N176  (pattern 2 of 2 in this row)
        values: N=HKI, GiveWell Data Report June 2022
    C,K:M  EMPTY (no value, no formula)
[177] A="Senegal" | D="Door-to-door" | E="National" | F="Monitoring" | M="Not available" | P="-" | Q="Coverage survey results reported in HKI analysis of PECS data March 2017 are slightly different (90.07%). Not included in Janmohamed and Doledec 2017."
    B  entered values: B=2013  fmt 0
    C  entered values: C=2
    G:H  entered values: G=2221452, H=2286473  fmt #,##0
    I  =G177/H177   <- as written in I177  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=0.9715627519
    J  entered values: J=0.897  fmt 0.0%
    K  =1-(I177-J177)/I177   <- as written in K177  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.9232548266
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N177  (pattern 3 of 4 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O177  (pattern 4 of 4 in this row)
        values: O=HKI VAS project year 1 report 2014
    L  EMPTY (no value, no formula)
[178] A="Sierra Leone" | D:F="Unclear" | G:H="-" | M="Not available" | N:O="-" | Q="Not mentioned in HKI VAS project year 3 report 2016 or HKI analysis of PECS data March 2017."
    B  entered values: B=2015  fmt 0
    C  entered values: C=1
    I:J  entered values: I=0.985, J=0.88  fmt 0.0%
    K  =1-(I178-J178)/I178   <- as written in K178  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: K=0.8934010152
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P178  (pattern 2 of 2 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[179] A="Tanzania" | D="Fixed + outreach" | E="Dar es Salaam" | F="Low performance" | M="Not available" | Q="Janmohamed and Doledec 2017 appears to refer to the same survey, but reports that it occurred in 2014."
    B  entered values: B=2013  fmt 0
    C  entered values: C=2
    G:H  entered values: G=6746403, H=6700289  fmt #,##0
    I  =G179/H179   <- as written in I179  (pattern 1 of 5 in this row)  fmt 0.0%
        values: I=1.00688239
    J  entered values: J=0.359  fmt 0.0%
    K  =1-(I179-J179)/I179   <- as written in K179  (pattern 2 of 5 in this row)  fmt #,##0.00
        values: K=0.3565461107
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N179  (pattern 3 of 5 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/thjjizx1t7q3ne2m07bu6dogl8ku0d44","HKI VAS project year 1 report 2014")   <- as written in O179  (pattern 4 of 5 in this row)
        values: O=HKI VAS project year 1 report 2014
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P179  (pattern 5 of 5 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[180] D="Fixed + outreach" | E="National" | F="Monitoring" | M="Not available" | P="-" | Q="Not included in Janmohamed and Doledec 2017. Coverage survey not discussed in HKI VAS project year 2 report 2015."
    B  entered values: B=2014  fmt 0
    C  entered values: C=1
    G:H  entered values: G=6568990, H=7453383  fmt #,##0
    I  =G180/H180   <- as written in I180  (pattern 1 of 4 in this row)  fmt 0.0%
        values: I=0.8813434114
    J  entered values: J=0.3435  fmt 0.0%
    K  =1-(I180-J180)/I180   <- as written in K180  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: K=0.3897459214
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N180  (pattern 3 of 4 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    O  =HYPERLINK("https://givewell.box.com/s/chmp1e14x5sm40j1i6zdp4f4gtao0sbq","HKI VAS project year 2 report 2015")   <- as written in O180  (pattern 4 of 4 in this row)
        values: O=HKI VAS project year 2 report 2015
    L  EMPTY (no value, no formula)
[181] D="Fixed + outreach" | E="Dar es Salaam" | F="Low performance" | O="-" | Q="Coverage survey not discussed in detail in HKI VAS project year 3 report 2016."
    B  entered values: B=2015  fmt 0
    C  entered values: C=1
    G  =G179   <- as written in G181  (pattern 1 of 6 in this row)  fmt #,##0
        values: G=6746403
    H  =G181*I181   <- as written in H181  (pattern 2 of 6 in this row)  fmt #,##0
        values: H=6881331.06
    I:J  entered values: I=1.02, J=0.5345  fmt 0.0%
    K  =1-(I181-J181)/I181   <- as written in K181  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: K=0.5240196078
    M  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/Helen_Keller_International/PECS_Tanzania_2015_R1_Dar_Es_Salaam.pdf","HKI post-event coverage survey report Tanzania 2015")   <- as written in M181  (pattern 4 of 6 in this row)
        values: M=HKI post-event coverage survey report Ta…
    N  =HYPERLINK("https://www.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_analysis_of_PECS_data_March_2017.xlsx","HKI analysis of PECS data March 2017")   <- as written in N181  (pattern 5 of 6 in this row)  fmt #,##0
        values: N=HKI analysis of PECS data March 2017
    P  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/tmi.12883/full","Janmohamed and Doledec 2017")   <- as written in P181  (pattern 6 of 6 in this row)
        values: P=Janmohamed and Doledec 2017
    L  EMPTY (no value, no formula)
[183] A="Rows highlighted in purple are surveys of VAS mass campaigns supported by GiveWell-directed funds." [note]
[187] A="Total supplements (from administrative data), 2013-2021"
    B  =sum(G2:G)   <- as written in B187  fmt #,##0
        values: B=85904006.86
[188] A="Total supplements (from administrative data) monitored through coverage surveys, 2013-2021"
    B  =B187-sumif(J2:J,"Not available",G2:G)   <- as written in B188  fmt #,##0
        values: B=57007596.39
[189] A="Percentage of total supplements monitored through coverage surveys, 2013-2021"
    B  =B188/B187   <- as written in B189  fmt 0%
        values: B=0.6636197597
```
