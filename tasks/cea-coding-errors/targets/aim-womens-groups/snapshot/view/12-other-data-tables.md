# Other data tables

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Population in each county" | C="fetched 25/10/23" | F="Birth rate in each country" | H="fetched 25/10/23" | K="Population growth rate, 1950 to 2100" | M="fetched 25/10/2023" | N="Source: https://ourworldindata.org/grapher/population-growth-rates?tab=table" | Q="Purchasing Power Parity" | T="Wage per county"
    V  ="Set at "&$AH$4&" times median salary data"   <- as written in V1
        values: V=Set at 2 times median salary data
[2] A="https://ourworldindata.org/grapher/population-unwpp?tab=table" | F="https://ourworldindata.org/grapher/crude-birth-rate?tab=table&time=2021..latest" | K="There's too much data it makes this template laggy. Recommend copying data from specific target countries from here:" | Q="https://ourworldindata.org/what-are-ppps" | T="https://worldpopulationreview.com/country-rankings/median-income-by-country" | Z="https://wisevoter.com/country-rankings/median-income-by-country/" | AG="RESULTS"
    S  =""   <- as written in S2
        values: S=
[3] K="https://docs.google.com/spreadsheets/d/15pBoqao1aC7r8xlFjMmvVFL_tGGScH8iJGtiM2O0S3A/edit#gid=1656100062" | T="PPP adjusted" | V="Weight:" | Z="Not clear but I assume PPP adjusted" | AD="Weight:"
    W,AE  entered values: W=0.6, AE=0.4  fmt 0%
[4] A="Entity" | B="Code" | C="Year" | D="Population (historical estimates)" | F="Entity" | G="Code" | H="Year" | I="Birth rate (per 1000) - Sex: all - Age: all - Variant: estimates" | K="Entity" | L="Code" | M="Year" | N="Growth rate - Sex: all - Age: all - Variant: estimates" | O="Growth rate - Sex: all - Age: all - Variant: medium" | Q="Country or region" | R="Price level ratio of PPP conversion factor (GDP) to market exchange rate GDP to market exchange rate • 2021" | AG="Times medium:"
    AH  entered values: AH=2
[5] A="Afghanistan" | B="AFG" | F="Afghanistan" | G="AFG" | K="Guinea" | L="GIN" | Q="Afghanistan" | T="#" | U="Country" | V="Median Income" | W="Mean Income" | X="GDP Per Capita (PPP)" | Y="2023 Population" | Z="#" | AA="Country" | AB="Median Income (per day)" | AC="Median Income (per year)" | AD="GDP per capita" | AE="Human Devel- opment Index" | AF="Extreme Poverty Rate" | AG="Country" | AH="Market salary"
    C:D,H:I,M,O,R  entered values: C=2021, D=40099460, H=2021, I=35.842, M=2022, O=2.37, R=0.22
    E,J,N,P  EMPTY (no value, no formula)
[6] A="Africa" | F="Africa (UN)" | K="Guinea" | L="GIN" | Q="Albania" | U="Luxembourg" | AA="Luxembourg" | AG="Albania"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1393676724, H=2021, I=32.543, M=2023, O=2.35, R=0.41, T=1, Z=1, AE=0.93
    V:X,AB,AD  entered values: V=26321, W=31376, X=124590, AB=69.48, AD=135683  fmt [$$]#,##0
    Y  entered values: Y=654768  fmt #,##0
    AC  =AB6*365.25   <- as written in AC6  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=25377.57
    AF  entered values: AF=0.0028  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG6,U:U,0))/1,INDEX(AC:AC,MATCH(AG6,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG6,AA:AA,0))/1,INDEX(V:V,MATCH(AG6,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG6,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH6; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2835.38616
    E,G,J,N,P,S  EMPTY (no value, no formula)
[7] A="Africa (UN)" | F="Albania" | G="ALB" | K="Guinea" | L="GIN" | Q="Algeria" | U="United Arab Emirates" | AA="Norway" | AG="Algeria"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1393676416, H=2021, I=10.24, M=2024, O=2.36, R=0.3, T=2, Z=2, AE=0.96
    V:X,AB,AD  entered values: V=24292, W=27017, X=70089, AB=65.3, AD=89203  fmt [$$]#,##0
    Y  entered values: Y=9516871  fmt #,##0
    AC  =AB7*365.25   <- as written in AC7  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=23850.825
    AF  entered values: AF=0.0025  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG7,U:U,0))/1,INDEX(AC:AC,MATCH(AG7,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG7,AA:AA,0))/1,INDEX(V:V,MATCH(AG7,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG7,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH7; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1645.1064
    E,J,N,P,S  EMPTY (no value, no formula)
[8] A="Albania" | B="ALB" | F="Algeria" | G="DZA" | K="Guinea" | L="GIN" | Q="Angola" | U="Norway" | AA="United Arab Emirates" | AG="Angola"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2854710, H=2021, I=21.524, M=2025, O=2.33, R=0.3, T=3, Z=3, AE=0.91
    V:X,AB  entered values: V=22684, W=25272, X=70005, AB=65.14  fmt [$$]#,##0
    Y  entered values: Y=5474360  fmt #,##0
    AC  =AB8*365.25   <- as written in AC8  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=23792.385
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG8,U:U,0))/1,INDEX(AC:AC,MATCH(AG8,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG8,AA:AA,0))/1,INDEX(V:V,MATCH(AG8,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG8,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH8; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=539.1972
    E,J,N,P,S,AD,AF  EMPTY (no value, no formula)
[9] A="Algeria" | B="DZA" | F="American Samoa" | G="ASM" | K="Guinea" | L="GIN" | Q="Antigua and Barbuda" | U="Switzerland" | AA="United States of America" | AG="Argentina"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=44177964, H=2021, I=17.175, M=2026, O=2.29, R=0.75, T=4, Z=4, AE=0.92
    V:X,AB,AD  entered values: V=21490, W=25787, X=72376, AB=65.04, AD=69288  fmt [$$]#,##0
    Y  entered values: Y=8796669  fmt #,##0
    AC  =AB9*365.25   <- as written in AC9  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=23755.86
    AF  entered values: AF=0.01  fmt 0%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG9,U:U,0))/1,INDEX(AC:AC,MATCH(AG9,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG9,AA:AA,0))/1,INDEX(V:V,MATCH(AG9,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG9,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH9; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5137.8327
    E,J,N,P,S  EMPTY (no value, no formula)
[10] A="American Samoa" | B="ASM" | F="Andorra" | G="AND" | K="Guinea" | L="GIN" | Q="Argentina" | U="United States of America" | AA="Switzerland" | AG="Armenia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=45056, H=2021, I=7.233, M=2027, O=2.24, R=0.45, T=5, Z=5, AE=0.96
    V:X,AB,AD  entered values: V=19306, W=25332, X=65297, AB=64.35, AD=93457  fmt [$$]#,##0
    Y  entered values: Y=339996563  fmt #,##0
    AC  =AB10*365.25   <- as written in AC10  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=23503.8375
    AF  entered values: AF=0.0003  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG10,U:U,0))/1,INDEX(AC:AC,MATCH(AG10,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG10,AA:AA,0))/1,INDEX(V:V,MATCH(AG10,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG10,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH10; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1469.94048
    E,J,N,P,S  EMPTY (no value, no formula)
[11] A="Andorra" | B="AND" | F="Angola" | G="AGO" | K="Guinea" | L="GIN" | Q="Armenia" | U="Canada" | AA="Austria" | AG="Australia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=79057, H=2021, I=38.809, M=2028, O=2.2, R=0.32, T=6, Z=6, AE=0.92
    V:X,AB,AD  entered values: V=18652, W=22042, X=51668, AB=57.64, AD=53268  fmt [$$]#,##0
    Y  entered values: Y=38781291  fmt #,##0
    AC  =AB11*365.25   <- as written in AC11  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=21053.01
    AF  entered values: AF=0.0057  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG11,U:U,0))/1,INDEX(AC:AC,MATCH(AG11,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG11,AA:AA,0))/1,INDEX(V:V,MATCH(AG11,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG11,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH11; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=38511.8787
    E,J,N,P,S  EMPTY (no value, no formula)
[12] A="Angola" | B="AGO" | F="Anguilla" | G="AIA" | K="Guinea" | L="GIN" | Q="Aruba" | U="Austria" | AA="Iceland" | AG="Austria"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=34503776, H=2021, I=9.568, M=2029, O=2.16, R=0.69, T=7, Z=7, AE=0.96
    V:X,AB,AD  entered values: V=18405, W=20718, X=60418, AB=56.52, AD=68384  fmt [$$]#,##0
    Y  entered values: Y=8958960  fmt #,##0
    AC  =AB12*365.25   <- as written in AC12  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=20643.93
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG12,U:U,0))/1,INDEX(AC:AC,MATCH(AG12,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG12,AA:AA,0))/1,INDEX(V:V,MATCH(AG12,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG12,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH12; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=35424.85128
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[13] A="Anguilla" | B="AIA" | F="Antigua and Barbuda" | G="ATG" | K="Guinea" | L="GIN" | Q="Australia" | U="Sweden" | AA="Canada" | AG="Azerbaijan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=15779, H=2021, I=12.115, M=2030, O=2.12, R=1.07, T=8, Z=8, AE=0.94
    V:X,AB,AD  entered values: V=17625, W=20193, X=56632, AB=55.42, AD=52051  fmt [$$]#,##0
    Y  entered values: Y=10612086  fmt #,##0
    AC  =AB13*365.25   <- as written in AC13  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=20242.155
    AF  entered values: AF=0.0025  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG13,U:U,0))/1,INDEX(AC:AC,MATCH(AG13,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG13,AA:AA,0))/1,INDEX(V:V,MATCH(AG13,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG13,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH13; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2103.48888
    E,J,N,P,S  EMPTY (no value, no formula)
[14] A="Antigua and Barbuda" | B="ATG" | F="Argentina" | G="ARG" | K="Guinea" | L="GIN" | Q="Austria" | U="Denmark" | AA="Germany" | AG="Bangladesh"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=93229, H=2021, I=13.902, M=2031, O=2.09, R=0.91, T=9, Z=9, AE=0.94
    V:X,AB,AD  entered values: V=17432, W=20304, X=62089, AB=54.82, AD=50802  fmt [$$]#,##0
    Y  entered values: Y=5910913  fmt #,##0
    AC  =AB14*365.25   <- as written in AC14  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=20023.005
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG14,U:U,0))/1,INDEX(AC:AC,MATCH(AG14,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG14,AA:AA,0))/1,INDEX(V:V,MATCH(AG14,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG14,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH14; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=913.24488
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[15] A="Argentina" | B="ARG" | F="Armenia" | G="ARM" | K="Guinea" | L="GIN" | Q="Azerbaijan" | U="Netherlands" | AA="Netherlands" | AG="Belarus"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=45276788, H=2021, I=12.049, M=2032, O=2.05, R=0.34, T=10, Z=10, AE=0.94
    V:X,AB,AD  entered values: V=17154, W=19690, X=61285, AB=54.42, AD=58061  fmt [$$]#,##0
    Y  entered values: Y=17618299  fmt #,##0
    AC  =AB15*365.25   <- as written in AC15  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=19876.905
    AF  entered values: AF=0.001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG15,U:U,0))/1,INDEX(AC:AC,MATCH(AG15,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG15,AA:AA,0))/1,INDEX(V:V,MATCH(AG15,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG15,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH15; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4367.61552
    E,J,N,P,S  EMPTY (no value, no formula)
[16] A="Armenia" | B="ARM" | F="Aruba" | G="ABW" | K="Guinea" | L="GIN" | Q="Bahamas" | U="Australia" | AA="Denmark" | AG="Belgium"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2790971, H=2021, I=7.193, M=2033, O=2.02, R=0.83, T=11, Z=11, AE=0.95
    V:X,AB,AD  entered values: V=17076, W=21329, X=53381, AB=54.08, AD=67803  fmt [$$]#,##0
    Y  entered values: Y=26439111  fmt #,##0
    AC  =AB16*365.25   <- as written in AC16  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=19752.72
    AF  entered values: AF=0.0017  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG16,U:U,0))/1,INDEX(AC:AC,MATCH(AG16,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG16,AA:AA,0))/1,INDEX(V:V,MATCH(AG16,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG16,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH16; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=30594.85968
    E,J,N,P,S  EMPTY (no value, no formula)
[17] A="Aruba" | B="ABW" | F="Asia (UN)" | K="Guinea" | L="GIN" | Q="Bahrain" | U="Iceland" | AA="Australia" | AG="Belize"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=106543, H=2021, I=14.319, M=2034, O=1.98, R=0.49, T=12, Z=12, AE=0.95
    V:X,AB,AD  entered values: V=17017, W=19300, X=60132, AB=53.05, AD=59934  fmt [$$]#,##0
    Y  entered values: Y=375318  fmt #,##0
    AC  =AB17*365.25   <- as written in AC17  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=19376.5125
    AF  entered values: AF=0.005  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG17,U:U,0))/1,INDEX(AC:AC,MATCH(AG17,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG17,AA:AA,0))/1,INDEX(V:V,MATCH(AG17,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG17,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH17; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2437.5156
    E,G,J,N,P,S  EMPTY (no value, no formula)
[18] A="Asia" | F="Australia" | G="AUS" | K="Guinea" | L="GIN" | Q="Bangladesh" | U="Germany" | AA="Belgium" | AG="Benin"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=4693332132, H=2021, I=11.542, M=2035, O=1.94, R=0.38, T=13, Z=13, AE=0.94
    V:X,AB,AD  entered values: V=16845, W=19730, X=57530, AB=52.63, AD=51768  fmt [$$]#,##0
    Y  entered values: Y=83294633  fmt #,##0
    AC  =AB18*365.25   <- as written in AC18  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=19223.1075
    AF  entered values: AF=0.0008  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG18,U:U,0))/1,INDEX(AC:AC,MATCH(AG18,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG18,AA:AA,0))/1,INDEX(V:V,MATCH(AG18,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG18,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH18; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=668.03616
    E,J,N,P,S  EMPTY (no value, no formula)
[19] A="Asia (UN)" | F="Austria" | G="AUT" | K="Guinea" | L="GIN" | Q="Barbados" | U="France" | AA="Finland" | AG="Bhutan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=4694576128, H=2021, I=9.498, M=2036, O=1.9, R=1.14, T=14, Z=14, AE=0.94
    V:X,AB,AD  entered values: V=16372, W=19409, X=50992, AB=51.26, AD=53983  fmt [$$]#,##0
    Y  entered values: Y=64756584  fmt #,##0
    AC  =AB19*365.25   <- as written in AC19  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=18722.715
    AF  entered values: AF=0.0006  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG19,U:U,0))/1,INDEX(AC:AC,MATCH(AG19,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG19,AA:AA,0))/1,INDEX(V:V,MATCH(AG19,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG19,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH19; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1444.16844
    E,J,N,P,S  EMPTY (no value, no formula)
[20] A="Australia" | B="AUS" | F="Azerbaijan" | G="AZE" | K="Guinea" | L="GIN" | Q="Belarus" | U="Finland" | AA="Sweden" | AG="Bolivia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=25921094, H=2021, I=12.326, M=2037, O=1.86, R=0.34, T=15, Z=15, AE=0.95
    V:X,AB,AD  entered values: V=16332, W=18742, X=53171, AB=50.57, AD=60239  fmt [$$]#,##0
    Y  entered values: Y=5545475  fmt #,##0
    AC  =AB20*365.25   <- as written in AC20  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=18470.6925
    AF  entered values: AF=0.0069  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG20,U:U,0))/1,INDEX(AC:AC,MATCH(AG20,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG20,AA:AA,0))/1,INDEX(V:V,MATCH(AG20,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG20,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH20; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3212.46072
    E,J,N,P,S  EMPTY (no value, no formula)
[21] A="Austria" | B="AUT" | F="Bahamas" | G="BHS" | K="Guinea" | L="GIN" | Q="Belgium" | U="Belgium" | AA="France" | AG="Bosnia And Herzegovina"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=8922086, H=2021, I=11.445, M=2038, O=1.82, R=0.88, T=16, Z=16, AE=0.91
    V:X,AB,AD  entered values: V=16157, W=17917, X=56348, AB=49.59, AD=43519  fmt [$$]#,##0
    Y  entered values: Y=11686140  fmt #,##0
    AC  =AB21*365.25   <- as written in AC21  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=18112.7475
    AF  entered values: AF=0.0002  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG21,U:U,0))/1,INDEX(AC:AC,MATCH(AG21,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG21,AA:AA,0))/1,INDEX(V:V,MATCH(AG21,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG21,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH21; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5023.6152
    E,J,N,P,S  EMPTY (no value, no formula)
[22] A="Azerbaijan" | B="AZE" | F="Bahrain" | G="BHR" | K="Guinea" | L="GIN" | Q="Belize" | U="United Kingdom" | AA="Malta" | AG="Botswana"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=10312992, H=2021, I=11.926, M=2039, O=1.8, R=0.65, T=17, Z=17, AE=0.92
    V:X,AB,AD  entered values: V=14793, W=18133, X=49931, AB=45.71, AD=33257  fmt [$$]#,##0
    Y  entered values: Y=67736802  fmt #,##0
    AC  =AB22*365.25   <- as written in AC22  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=16695.5775
    AF  entered values: AF=0.001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG22,U:U,0))/1,INDEX(AC:AC,MATCH(AG22,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG22,AA:AA,0))/1,INDEX(V:V,MATCH(AG22,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG22,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1398.36816
    E,J,N,P,S  EMPTY (no value, no formula)
[23] A="Bahamas" | B="BHS" | F="Bangladesh" | G="BGD" | K="Guinea" | L="GIN" | Q="Benin" | U="Malta" | AA="United Kingdom" | AG="Brazil"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=407920, H=2021, I=17.821, M=2040, O=1.77, R=0.36, T=18, Z=18, AE=0.93
    V:X,AB,AD  entered values: V=14543, W=16509, X=47578, AB=45, AD=47334  fmt [$$]#,##0
    Y  entered values: Y=535064  fmt #,##0
    AC  =AB23*365.25   <- as written in AC23  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=16436.25
    AF  entered values: AF=0.003  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG23,U:U,0))/1,INDEX(AC:AC,MATCH(AG23,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG23,AA:AA,0))/1,INDEX(V:V,MATCH(AG23,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG23,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH23; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4423.91166
    E,J,N,P,S  EMPTY (no value, no formula)
[24] A="Bahrain" | B="BHR" | F="Barbados" | G="BRB" | K="Guinea" | L="GIN" | Q="Bermuda" | U="Ireland" | AA="Ireland" | AG="Bulgaria"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1463266, H=2021, I=10.832, M=2041, O=1.74, R=1.29, T=19, Z=19, AE=0.95
    V:X,AB,AD  entered values: V=14520, W=17938, X=89683, AB=44.73, AD=99152  fmt [$$]#,##0
    Y  entered values: Y=5056935  fmt #,##0
    AC  =AB24*365.25   <- as written in AC24  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=16337.6325
    AF  entered values: AF=0.0024  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG24,U:U,0))/1,INDEX(AC:AC,MATCH(AG24,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG24,AA:AA,0))/1,INDEX(V:V,MATCH(AG24,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG24,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5689.41648
    E,J,N,P,S  EMPTY (no value, no formula)
[25] A="Bangladesh" | B="BGD" | F="Belarus" | G="BLR" | K="Guinea" | L="GIN" | Q="Bhutan" | U="Japan" | AA="Cyprus" | AG="Burkina Faso"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=169356240, H=2021, I=9.283, M=2042, O=1.71, R=0.27, T=20, Z=20, AE=0.9
    V:X,AB,AD  entered values: V=14255, W=17095, X=43593, AB=43.2, AD=30798  fmt [$$]#,##0
    Y  entered values: Y=123294513  fmt #,##0
    AC  =AB25*365.25   <- as written in AC25  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=15778.8
    AF  entered values: AF=0.0002  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG25,U:U,0))/1,INDEX(AC:AC,MATCH(AG25,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG25,AA:AA,0))/1,INDEX(V:V,MATCH(AG25,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG25,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=656.454
    E,J,N,P,S  EMPTY (no value, no formula)
[26] A="Barbados" | B="BRB" | F="Belgium" | G="BEL" | K="Guinea" | L="GIN" | Q="Bolivia" | U="Taiwan" | AA="Japan" | AG="Burundi"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=281204, H=2021, I=10.051, M=2043, O=1.67, R=0.38, T=21, Z=21, AE=0.93
    V:W,AB,AD  entered values: V=13605, W=16355, AB=41.49, AD=39285  fmt [$$]#,##0
    Y  entered values: Y=23923276  fmt #,##0
    AC  =AB26*365.25   <- as written in AC26  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=15154.2225
    AF  entered values: AF=0.0073  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG26,U:U,0))/1,INDEX(AC:AC,MATCH(AG26,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG26,AA:AA,0))/1,INDEX(V:V,MATCH(AG26,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG26,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH26; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=309.3546
    E,J,N,P,S,X  EMPTY (no value, no formula)
[27] A="Belarus" | B="BLR" | F="Belize" | G="BLZ" | K="Guinea" | L="GIN" | Q="Bosnia and Herzegovina" | U="Italy" | AA="Italy" | AG="Cameroon"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=9578172, H=2021, I=17.976, M=2044, O=1.64, R=0.41, T=22, Z=22, AE=0.9
    V:X,AB,AD  entered values: V=13170, W=15547, X=45722, AB=40.67, AD=35551  fmt [$$]#,##0
    Y  entered values: Y=58870762  fmt #,##0
    AC  =AB27*365.25   <- as written in AC27  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=14854.7175
    AF  entered values: AF=0.0139  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG27,U:U,0))/1,INDEX(AC:AC,MATCH(AG27,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG27,AA:AA,0))/1,INDEX(V:V,MATCH(AG27,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG27,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH27; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1078.56978
    E,J,N,P,S  EMPTY (no value, no formula)
[28] A="Belgium" | B="BEL" | F="Benin" | G="BEN" | K="Guinea" | L="GIN" | Q="Botswana" | U="Cyprus" | AA="Spain" | AG="Canada"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=11611416, H=2021, I=36.608, M=2045, O=1.61, R=0.42, T=23, Z=23, AE=0.91
    V:X,AB,AD  entered values: V=13053, W=15663, X=41254, AB=40.29, AD=30116  fmt [$$]#,##0
    Y  entered values: Y=1260138  fmt #,##0
    AC  =AB28*365.25   <- as written in AC28  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=14715.9225
    AF  entered values: AF=0.0088  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG28,U:U,0))/1,INDEX(AC:AC,MATCH(AG28,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG28,AA:AA,0))/1,INDEX(V:V,MATCH(AG28,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG28,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH28; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=38576.124
    E,J,N,P,S  EMPTY (no value, no formula)
[29] A="Belize" | B="BLZ" | F="Bermuda" | G="BMU" | K="Guinea" | L="GIN" | Q="Brazil" | U="South Korea" | AA="Slovenia" | AG="Central African Republic"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=400037, H=2021, I=7.755, M=2046, O=1.58, R=0.47, T=24, Z=24, AE=0.92
    V:X,AB,AD  entered values: V=12507, W=14316, X=44011, AB=39.5, AD=29201  fmt [$$]#,##0
    Y  entered values: Y=51784059  fmt #,##0
    AC  =AB29*365.25   <- as written in AC29  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=14427.375
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG29,U:U,0))/1,INDEX(AC:AC,MATCH(AG29,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG29,AA:AA,0))/1,INDEX(V:V,MATCH(AG29,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG29,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH29; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=540.048
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[30] A="Benin" | B="BEN" | F="Bhutan" | G="BTN" | K="Guinea" | L="GIN" | Q="Brunei" | U="Slovenia" | AA="Taiwan" | AG="Chad"
    C:D,H:I,M,O,R,T,Z  entered values: C=2021, D=12996901, H=2021, I=12.482, M=2047, O=1.54, R=0.48, T=25, Z=25
    V:X,AB  entered values: V=11878, W=13056, X=42431, AB=38.27  fmt [$$]#,##0
    Y  entered values: Y=2119675  fmt #,##0
    AC  =AB30*365.25   <- as written in AC30  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=13978.1175
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG30,U:U,0))/1,INDEX(AC:AC,MATCH(AG30,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG30,AA:AA,0))/1,INDEX(V:V,MATCH(AG30,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG30,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH30; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=834.91584
    E,J,N,P,S,AD:AF  EMPTY (no value, no formula)
[31] A="Bermuda" | B="BMU" | F="Bolivia" | G="BOL" | K="Guinea" | L="GIN" | Q="Bulgaria" | U="Spain" | AA="South Korea" | AG="Chile"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=64213, H=2021, I=21.836, M=2048, O=1.52, R=0.44, T=26, Z=26, AE=0.93
    V:X,AB,AD  entered values: V=11786, W=13822, X=43495, AB=37.62, AD=34758  fmt [$$]#,##0
    Y  entered values: Y=47519628  fmt #,##0
    AC  =AB31*365.25   <- as written in AC31  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=13740.705
    AF  entered values: AF=0.0023  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG31,U:U,0))/1,INDEX(AC:AC,MATCH(AG31,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG31,AA:AA,0))/1,INDEX(V:V,MATCH(AG31,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG31,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH31; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=7137.49554
    E,J,N,P,S  EMPTY (no value, no formula)
[32] A="Bhutan" | B="BTN" | F="Bonaire Sint Eustatius and Saba" | G="BES" | K="Guinea" | L="GIN" | Q="Burkina Faso" | U="Israel" | AA="Estonia" | AG="China"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=777500, H=2021, I=10.818, M=2049, O=1.48, R=0.37, T=27, Z=27, AE=0.89
    V:X,AB,AD  entered values: V=10866, W=13271, X=42897, AB=34.65, AD=27281  fmt [$$]#,##0
    Y  entered values: Y=9174520  fmt #,##0
    AC  =AB32*365.25   <- as written in AC32  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=12655.9125
    AF  entered values: AF=0.0023  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG32,U:U,0))/1,INDEX(AC:AC,MATCH(AG32,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG32,AA:AA,0))/1,INDEX(V:V,MATCH(AG32,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG32,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH32; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2036.0496
    E,J,N,P,S  EMPTY (no value, no formula)
[33] A="Bolivia" | B="BOL" | F="Bosnia and Herzegovina" | G="BIH" | K="Guinea" | L="GIN" | Q="Burundi" | U="Estonia" | AA="Czech Republic" | AG="Colombia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=12079474, H=2021, I=8.42, M=2050, O=1.45, R=0.29, T=28, Z=28, AE=0.89
    V:X,AB,AD  entered values: V=10651, W=12540, X=39986, AB=34.56, AD=26378  fmt [$$]#,##0
    Y  entered values: Y=1322765  fmt #,##0
    AC  =AB33*365.25   <- as written in AC33  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=12623.04
    AF  entered values: AF=0.0001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG33,U:U,0))/1,INDEX(AC:AC,MATCH(AG33,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG33,AA:AA,0))/1,INDEX(V:V,MATCH(AG33,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG33,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH33; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2228.3856
    E,J,N,P,S  EMPTY (no value, no formula)
[34] A="Bonaire Sint Eustatius and Saba" | B="BES" | F="Botswana" | G="BWA" | K="Guinea" | L="GIN" | Q="Cambodia" | U="Czech Republic" | AA="Israel" | AG="Comoros"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=26730, H=2021, I=23.576, M=2051, O=1.42, R=0.34, T=29, Z=29, AE=0.92
    V:X,AB,AD  entered values: V=10046, W=11394, X=44295, AB=33.65, AD=51430  fmt [$$]#,##0
    Y  entered values: Y=10495295  fmt #,##0
    AC  =AB34*365.25   <- as written in AC34  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=12290.6625
    AF  entered values: AF=0.0024  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG34,U:U,0))/1,INDEX(AC:AC,MATCH(AG34,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG34,AA:AA,0))/1,INDEX(V:V,MATCH(AG34,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG34,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH34; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1304.14152
    E,J,N,P,S  EMPTY (no value, no formula)
[35] A="Bosnia and Herzegovina" | B="BIH" | F="Brazil" | G="BRA" | K="Guinea" | L="GIN" | Q="Cameroon" | U="Poland" | AA="Lithuania" | AG="Congo"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=3270948, H=2021, I=12.883, M=2052, O=1.39, R=0.41, T=30, Z=30, AE=0.88
    V:X,AB,AD  entered values: V=8885, W=10155, X=35165, AB=30.71, AD=23433  fmt [$$]#,##0
    Y  entered values: Y=41026067  fmt #,##0
    AC  =AB35*365.25   <- as written in AC35  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=11216.8275
    AF  entered values: AF=0.009  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG35,U:U,0))/1,INDEX(AC:AC,MATCH(AG35,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG35,AA:AA,0))/1,INDEX(V:V,MATCH(AG35,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG35,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH35; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1141.76
    E,J,N,P,S  EMPTY (no value, no formula)
[36] A="Botswana" | B="BWA" | F="British Virgin Islands" | G="VGB" | K="Guinea" | L="GIN" | Q="Canada" | U="Portugal" | AA="Portugal" | AG="Costa Rica"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2588424, H=2021, I=7.634, M=2053, O=1.34, R=1, T=31, Z=31, AE=0.87
    V:X,AB,AD  entered values: V=8439, W=10316, X=37918, AB=29.43, AD=24262  fmt [$$]#,##0
    Y  entered values: Y=10247605  fmt #,##0
    AC  =AB36*365.25   <- as written in AC36  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=10749.3075
    AF  entered values: AF=0.0027  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG36,U:U,0))/1,INDEX(AC:AC,MATCH(AG36,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG36,AA:AA,0))/1,INDEX(V:V,MATCH(AG36,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG36,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH36; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5626.38672
    E,J,N,P,S  EMPTY (no value, no formula)
[37] A="Brazil" | B="BRA" | F="Brunei" | G="BRN" | K="Guinea" | L="GIN" | Q="Cape Verde" | U="Lithuania" | AA="Latvia" | AG="Croatia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=214326224, H=2021, I=13.8, M=2054, O=1.31, R=0.49, T=32, Z=32, AE=0.86
    V:X,AB,AD  entered values: V=8267, W=10479, X=40016, AB=26.94, AD=20642  fmt [$$]#,##0
    Y  entered values: Y=2718352  fmt #,##0
    AC  =AB37*365.25   <- as written in AC37  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9839.835
    AF  entered values: AF=0.0034  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG37,U:U,0))/1,INDEX(AC:AC,MATCH(AG37,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG37,AA:AA,0))/1,INDEX(V:V,MATCH(AG37,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG37,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH37; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=8459.08128
    E,J,N,P,S  EMPTY (no value, no formula)
[38] A="British Virgin Islands" | B="VGB" | F="Bulgaria" | G="BGR" | K="Guinea" | L="GIN" | Q="Cayman Islands" | U="Slovakia" | AA="Croatia" | AG="Cyprus"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=31145, H=2021, I=8.435, M=2055, O=1.28, R=1.17, T=33, Z=33, AE=0.86
    V:X,AB,AD  entered values: V=7991, W=8408, X=33515, AB=26.12, AD=17399  fmt [$$]#,##0
    Y  entered values: Y=5795199  fmt #,##0
    AC  =AB38*365.25   <- as written in AC38  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9540.33
    AF  entered values: AF=0.0044  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG38,U:U,0))/1,INDEX(AC:AC,MATCH(AG38,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG38,AA:AA,0))/1,INDEX(V:V,MATCH(AG38,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG38,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH38; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=20366.3808
    E,J,N,P,S  EMPTY (no value, no formula)
[39] A="Brunei" | B="BRN" | F="Burkina Faso" | G="BFA" | K="Guinea" | L="GIN" | Q="Central African Republic" | U="Latvia" | AA="Lebanon" | AG="Czech Republic"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=445382, H=2021, I=35.541, M=2056, O=1.25, R=0.5, T=34, Z=34, AE=0.71
    V:X,AB,AD  entered values: V=7971, W=9727, X=33020, AB=26.12, AD=2670  fmt [$$]#,##0
    Y  entered values: Y=1830211  fmt #,##0
    AC  =AB39*365.25   <- as written in AC39  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9540.33
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG39,U:U,0))/1,INDEX(AC:AC,MATCH(AG39,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG39,AA:AA,0))/1,INDEX(V:V,MATCH(AG39,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG39,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH39; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=13292.1792
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[40] A="Bulgaria" | B="BGR" | F="Burundi" | G="BDI" | K="Guinea" | L="GIN" | Q="Chad" | U="Lebanon" | AA="Hungary" | AG="Democratic Republic of the Congo"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=6885864, H=2021, I=34.842, M=2057, O=1.23, R=0.44, T=35, Z=35, AE=0.85
    V:X,AB,AD  entered values: V=7712, W=9091, X=15195, AB=24.76, AD=18773  fmt [$$]#,##0
    Y  entered values: Y=5353930  fmt #,##0
    AC  =AB40*365.25   <- as written in AC40  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9043.59
    AF  entered values: AF=0.0021  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG40,U:U,0))/1,INDEX(AC:AC,MATCH(AG40,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG40,AA:AA,0))/1,INDEX(V:V,MATCH(AG40,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG40,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH40; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=441.29988
    E,J,N,P,S  EMPTY (no value, no formula)
[41] A="Burkina Faso" | B="BFA" | F="Cambodia" | G="KHM" | K="Guinea" | L="GIN" | Q="Chile" | U="Hungary" | AA="Slovakia" | AG="Denmark"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=22100690, H=2021, I=19.334, M=2058, O=1.18, R=0.57, T=36, Z=36, AE=0.85
    V:X,AB,AD  entered values: V=7684, W=8613, X=34966, AB=24.76, AD=21088  fmt [$$]#,##0
    Y  entered values: Y=10156239  fmt #,##0
    AC  =AB41*365.25   <- as written in AC41  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9043.59
    AF  entered values: AF=0.0017  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG41,U:U,0))/1,INDEX(AC:AC,MATCH(AG41,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG41,AA:AA,0))/1,INDEX(V:V,MATCH(AG41,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG41,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH41; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=38556.6048
    E,J,N,P,S  EMPTY (no value, no formula)
[42] A="Burundi" | B="BDI" | F="Cameroon" | G="CMR" | K="Guinea" | L="GIN" | Q="China" | U="Uruguay" | AA="Greece" | AG="Djibouti"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=12551215, H=2021, I=34.938, M=2059, O=1.16, R=0.65, T=37, Z=37, AE=0.89
    V:X,AB,AD  entered values: V=7533, W=9888, X=22515, AB=24.61, AD=20277  fmt [$$]#,##0
    Y  entered values: Y=3423108  fmt #,##0
    AC  =AB42*365.25   <- as written in AC42  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=8988.8025
    AF  entered values: AF=0.0014  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG42,U:U,0))/1,INDEX(AC:AC,MATCH(AG42,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG42,AA:AA,0))/1,INDEX(V:V,MATCH(AG42,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG42,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH42; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1669.64484
    E,J,N,P,S  EMPTY (no value, no formula)
[43] A="Cambodia" | B="KHM" | F="Canada" | G="CAN" | K="Guinea" | L="GIN" | Q="Colombia" | U="Malaysia" | AA="Panama" | AG="Dominican Republic"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=16589031, H=2021, I=9.82, M=2060, O=1.12, R=0.36, T=38, Z=38, AE=0.81
    V:X,AB,AD  entered values: V=7512, W=10200, X=29619, AB=21.85, AD=14516  fmt [$$]#,##0
    Y  entered values: Y=34308525  fmt #,##0
    AC  =AB43*365.25   <- as written in AC43  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7980.7125
    AF  entered values: AF=0.0122  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG43,U:U,0))/1,INDEX(AC:AC,MATCH(AG43,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG43,AA:AA,0))/1,INDEX(V:V,MATCH(AG43,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG43,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH43; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3271.01526
    E,J,N,P,S  EMPTY (no value, no formula)
[44] A="Cameroon" | B="CMR" | F="Cape Verde" | G="CPV" | K="Guinea" | L="GIN" | Q="Comoros" | U="Croatia" | AA="Malaysia" | AG="Ecuador"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=27198632, H=2021, I=16.951, M=2061, O=1.08, R=0.44, T=39, Z=39, AE=0.8
    V:X,AB,AD  entered values: V=7196, W=8008, X=31130, AB=21.62, AD=11371  fmt [$$]#,##0
    Y  entered values: Y=4008617  fmt #,##0
    AC  =AB44*365.25   <- as written in AC44  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7896.705
    AF  entered values: AF=0.0001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG44,U:U,0))/1,INDEX(AC:AC,MATCH(AG44,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG44,AA:AA,0))/1,INDEX(V:V,MATCH(AG44,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG44,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH44; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3522.34152
    E,J,N,P,S  EMPTY (no value, no formula)
[45] A="Canada" | B="CAN" | F="Cayman Islands" | G="CYM" | K="Guinea" | L="GIN" | Q="Congo" | U="Greece" | AA="Bulgaria" | AG="Egypt"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=38155012, H=2021, I=9.99, M=2062, O=1.06, R=0.64, T=40, Z=40, AE=0.8
    V:X,AB,AD  entered values: V=6936, W=8131, X=32506, AB=20.86, AD=11635  fmt [$$]#,##0
    Y  entered values: Y=10341277  fmt #,##0
    AC  =AB45*365.25   <- as written in AC45  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7619.115
    AF  entered values: AF=0.0079  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG45,U:U,0))/1,INDEX(AC:AC,MATCH(AG45,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG45,AA:AA,0))/1,INDEX(V:V,MATCH(AG45,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG45,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH45; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=946.40166
    E,J,N,P,S  EMPTY (no value, no formula)
[46] A="Cape Verde" | B="CPV" | F="Central African Republic" | G="CAF" | K="Guinea" | L="GIN" | Q="Costa Rica" | U="Belarus" | AA="Uruguay" | AG="El Salvador"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=587936, H=2021, I=42.68, M=2063, O=1.03, R=0.53, T=41, Z=41, AE=0.81
    V:X,AB,AD  entered values: V=6507, W=7359, X=19997, AB=20.38, AD=17021  fmt [$$]#,##0
    Y  entered values: Y=9498238  fmt #,##0
    AC  =AB46*365.25   <- as written in AC46  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7443.795
    AF  entered values: AF=0.001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG46,U:U,0))/1,INDEX(AC:AC,MATCH(AG46,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG46,AA:AA,0))/1,INDEX(V:V,MATCH(AG46,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG46,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH46; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3037.77468
    E,J,N,P,S  EMPTY (no value, no formula)
[47] A="Cayman Islands" | B="CYM" | F="Chad" | G="TCD" | K="Guinea" | L="GIN" | Q="Côte d'Ivoire" | U="Chile" | AA="Seychelles" | AG="Estonia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=68157, H=2021, I=43.357, M=2064, O=1, R=0.44, T=42, Z=42, AE=0.79
    V:X,AB,AD  entered values: V=6293, W=9304, X=27002, AB=19.5, AD=13307  fmt [$$]#,##0
    Y  entered values: Y=19629590  fmt #,##0
    AC  =AB47*365.25   <- as written in AC47  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7122.375
    AF  entered values: AF=0.004  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG47,U:U,0))/1,INDEX(AC:AC,MATCH(AG47,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG47,AA:AA,0))/1,INDEX(V:V,MATCH(AG47,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG47,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH47; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=14888.8545
    E,J,N,P,S  EMPTY (no value, no formula)
[48] A="Central African Republic" | B="CAF" | F="Chile" | G="CHL" | K="Guinea" | L="GIN" | Q="Croatia" | U="Panama" | AA="Romania" | AG="Eswatini"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=5457165, H=2021, I=11.788, M=2065, O=0.97, R=0.52, T=43, Z=43, AE=0.82
    V:X,AB,AD  entered values: V=6254, W=9453, X=32850, AB=19.03, AD=14862  fmt [$$]#,##0
    Y  entered values: Y=4468087  fmt #,##0
    AC  =AB48*365.25   <- as written in AC48  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6950.7075
    AF  entered values: AF=0.02  fmt 0%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG48,U:U,0))/1,INDEX(AC:AC,MATCH(AG48,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG48,AA:AA,0))/1,INDEX(V:V,MATCH(AG48,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG48,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH48; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=893.1399
    E,J,N,P,S  EMPTY (no value, no formula)
[49] A="Chad" | B="TCD" | F="China" | G="CHN" | K="Guinea" | L="GIN" | Q="Curacao" | U="Bosnia And Herzegovina" | AA="Bosnia and Herzegovina" | AG="Ethiopia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=17179744, H=2021, I=7.633, M=2066, O=0.94, R=0.78, T=44, Z=44, AE=0.78
    V:X,AB,AD  entered values: V=5925, W=7131, X=16288, AB=17.6, AD=6916  fmt [$$]#,##0
    Y  entered values: Y=3210847  fmt #,##0
    AC  =AB49*365.25   <- as written in AC49  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6428.4
    AF  entered values: AF=0.0006  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG49,U:U,0))/1,INDEX(AC:AC,MATCH(AG49,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG49,AA:AA,0))/1,INDEX(V:V,MATCH(AG49,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG49,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH49; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=713.71152
    E,J,N,P,S  EMPTY (no value, no formula)
[50] A="Chile" | B="CHL" | F="Colombia" | G="COL" | K="Guinea" | L="GIN" | Q="Cyprus" | U="Bulgaria" | AA="Russia" | AG="Fiji"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=19493184, H=2021, I=14.204, M=2067, O=0.91, R=0.72, T=45, Z=45, AE=0.82
    V:X,AB,AD  entered values: V=5696, W=7474, X=25312, AB=17.41, AD=12173  fmt [$$]#,##0
    Y  entered values: Y=6687717  fmt #,##0
    AC  =AB50*365.25   <- as written in AC50  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6359.0025
    AF  entered values: AF=0.0003  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG50,U:U,0))/1,INDEX(AC:AC,MATCH(AG50,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG50,AA:AA,0))/1,INDEX(V:V,MATCH(AG50,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG50,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH50; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2005.80528
    E,J,N,P,S  EMPTY (no value, no formula)
[51] A="China" | B="CHN" | F="Comoros" | G="COM" | K="Guinea" | L="GIN" | Q="Czech Republic" | U="Russia" | AA="Belarus" | AG="Finland"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1425893504, H=2021, I=29.398, M=2068, O=0.88, R=0.6, T=46, Z=46, AE=0.81
    V:X,AB,AD  entered values: V=5504, W=7275, X=29181, AB=17.24, AD=7304  fmt [$$]#,##0
    Y  entered values: Y=144444359  fmt #,##0
    AC  =AB51*365.25   <- as written in AC51  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6296.91
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG51,U:U,0))/1,INDEX(AC:AC,MATCH(AG51,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG51,AA:AA,0))/1,INDEX(V:V,MATCH(AG51,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG51,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH51; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=33885.04056
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[52] A="Colombia" | B="COL" | F="Congo" | G="COG" | K="Guinea" | L="GIN" | Q="Democratic Republic of the Congo" | U="Costa Rica" | AA="Poland" | AG="France"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=51516560, H=2021, I=30.691, M=2069, O=0.86, R=0.49, T=47, Z=47, AE=0.88
    V:X,AB,AD  entered values: V=5457, W=8440, X=21737, AB=17.24, AD=17841  fmt [$$]#,##0
    Y  entered values: Y=5212173  fmt #,##0
    AC  =AB52*365.25   <- as written in AC52  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6296.91
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG52,U:U,0))/1,INDEX(AC:AC,MATCH(AG52,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG52,AA:AA,0))/1,INDEX(V:V,MATCH(AG52,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG52,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH52; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=29357.47428
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[53] A="Comoros" | B="COM" | F="Cook Islands" | G="COK" | K="Guinea" | L="GIN" | Q="Denmark" | U="Maldives" | AA="Argentina" | AG="Gabon"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=821632, H=2021, I=16.205, M=2070, O=0.83, R=1.05, T=48, Z=48, AE=0.84
    V:X,AB,AD  entered values: V=5409, W=6435, X=20395, AB=17.23, AD=10729  fmt [$$]#,##0
    Y  entered values: Y=521021  fmt #,##0
    AC  =AB53*365.25   <- as written in AC53  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6293.2575
    AF  entered values: AF=0.0146  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG53,U:U,0))/1,INDEX(AC:AC,MATCH(AG53,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG53,AA:AA,0))/1,INDEX(V:V,MATCH(AG53,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG53,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH53; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3511.41318
    E,J,N,P,S  EMPTY (no value, no formula)
[54] A="Congo" | B="COG" | F="Costa Rica" | G="CRI" | K="Guinea" | L="GIN" | Q="Djibouti" | U="Argentina" | AA="Chile" | AG="Gambia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=5835814, H=2021, I=11.873, M=2071, O=0.8, R=0.58, T=49, Z=49, AE=0.86
    V:W,AB,AD  entered values: V=5319, W=6935, AB=17.01, AD=16503  fmt [$$]#,##0
    Y  entered values: Y=45773884  fmt #,##0
    AC  =AB54*365.25   <- as written in AC54  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6212.9025
    AF  entered values: AF=0.0028  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG54,U:U,0))/1,INDEX(AC:AC,MATCH(AG54,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG54,AA:AA,0))/1,INDEX(V:V,MATCH(AG54,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG54,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH54; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=956.6886
    E,J,N,P,S,X  EMPTY (no value, no formula)
[55] A="Cook Islands" | B="COK" | F="Cote d'Ivoire" | G="CIV" | K="Guinea" | L="GIN" | Q="Dominica" | U="Seychelles" | AA="Turkey" | AG="Georgia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=17028, H=2021, I=33.934, M=2072, O=0.77, R=0.64, T=50, Z=50, AE=0.84
    V:X,AB,AD  entered values: V=5314, W=8044, X=30516, AB=16.18, AD=9587  fmt [$$]#,##0
    Y  entered values: Y=107660  fmt #,##0
    AC  =AB55*365.25   <- as written in AC55  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5909.745
    AF  entered values: AF=0.0036  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG55,U:U,0))/1,INDEX(AC:AC,MATCH(AG55,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG55,AA:AA,0))/1,INDEX(V:V,MATCH(AG55,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG55,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH55; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1346.8698
    E,J,N,P,S  EMPTY (no value, no formula)
[56] A="Costa Rica" | B="CRI" | F="Croatia" | G="HRV" | K="Guinea" | L="GIN" | Q="Dominican Republic" | U="Turkey" | AA="Maldives" | AG="Germany"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=5153959, H=2021, I=8.544, M=2073, O=0.74, R=0.41, T=51, Z=51, AE=0.75
    V:X,AB,AD  entered values: V=5251, W=7267, X=28133, AB=15.83, AD=8995  fmt [$$]#,##0
    Y  entered values: Y=85816199  fmt #,##0
    AC  =AB56*365.25   <- as written in AC56  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5781.9075
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG56,U:U,0))/1,INDEX(AC:AC,MATCH(AG56,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG56,AA:AA,0))/1,INDEX(V:V,MATCH(AG56,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG56,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH56; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=31884.51552
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[57] A="Cote d'Ivoire" | B="CIV" | F="Cuba" | G="CUB" | K="Guinea" | L="GIN" | Q="East Timor" | U="Romania" | AA="Montenegro" | AG="Ghana"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=27478250, H=2021, I=8.922, M=2074, O=0.72, R=0.5, T=52, Z=52, AE=0.83
    V:X,AB,AD  entered values: V=5206, W=5949, X=33339, AB=14.62, AD=9367  fmt [$$]#,##0
    Y  entered values: Y=19892812  fmt #,##0
    AC  =AB57*365.25   <- as written in AC57  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5339.955
    AF  entered values: AF=0.0219  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG57,U:U,0))/1,INDEX(AC:AC,MATCH(AG57,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG57,AA:AA,0))/1,INDEX(V:V,MATCH(AG57,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG57,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH57; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1289.8824
    E,J,N,P,S  EMPTY (no value, no formula)
[58] A="Croatia" | B="HRV" | F="Curacao" | G="CUW" | K="Guinea" | L="GIN" | Q="Ecuador" | U="Brazil" | AA="Bolivia" | AG="Greece"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=4060139, H=2021, I=11.401, M=2075, O=0.69, R=0.51, T=53, Z=53, AE=0.69
    V:X,AB,AD  entered values: V=4559, W=7654, X=15299, AB=14.02, AD=3415  fmt [$$]#,##0
    Y  entered values: Y=216422446  fmt #,##0
    AC  =AB58*365.25   <- as written in AC58  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5120.805
    AF  entered values: AF=0.0324  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG58,U:U,0))/1,INDEX(AC:AC,MATCH(AG58,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG58,AA:AA,0))/1,INDEX(V:V,MATCH(AG58,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG58,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH58; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10084.2573
    E,J,N,P,S  EMPTY (no value, no formula)
[59] A="Cuba" | B="CUB" | F="Cyprus" | G="CYP" | K="Guinea" | L="GIN" | Q="Egypt" | U="Saint Lucia" | AA="Costa Rica" | AG="Guatemala"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=11256373, H=2021, I=10.313, M=2076, O=0.66, R=0.29, T=54, Z=54, AE=0.81
    V:X,AB,AD  entered values: V=4519, W=6946, X=16132, AB=13.92, AD=12509  fmt [$$]#,##0
    Y  entered values: Y=180251  fmt #,##0
    AC  =AB59*365.25   <- as written in AC59  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5084.28
    AF  entered values: AF=0.0101  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG59,U:U,0))/1,INDEX(AC:AC,MATCH(AG59,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG59,AA:AA,0))/1,INDEX(V:V,MATCH(AG59,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG59,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH59; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2165.49774
    E,J,N,P,S  EMPTY (no value, no formula)
[60] A="Curacao" | B="CUW" | F="Czechia" | G="CZE" | K="Guinea" | L="GIN" | Q="El Salvador" | U="Ukraine" | AA="Brazil" | AG="Guinea"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=190348, H=2021, I=9.892, M=2077, O=0.64, R=0.46, T=55, Z=55, AE=0.75
    V:X,AB,AD  entered values: V=4434, W=5010, X=13341, AB=13.49, AD=7519  fmt [$$]#,##0
    Y  entered values: Y=36744634  fmt #,##0
    AC  =AB60*365.25   <- as written in AC60  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4927.2225
    AF  entered values: AF=0.0461  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG60,U:U,0))/1,INDEX(AC:AC,MATCH(AG60,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG60,AA:AA,0))/1,INDEX(V:V,MATCH(AG60,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG60,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH60; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=870.0036
    E,J,N,P,S  EMPTY (no value, no formula)
[61] A="Cyprus" | B="CYP" | F="Democratic Republic of Congo" | G="COD" | K="Guinea" | L="GIN" | Q="Equatorial Guinea" | U="Serbia" | AA="Jordan" | AG="Guinea Bissau"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1244193, H=2021, I=42.049, M=2078, O=0.62, R=0.47, T=56, Z=56, AE=0.72
    V:X,AB,AD  entered values: V=4416, W=5252, X=19495, AB=13.39, AD=4406  fmt [$$]#,##0
    Y  entered values: Y=7149077  fmt #,##0
    AC  =AB61*365.25   <- as written in AC61  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4890.6975
    AF  entered values: AF=0.001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG61,U:U,0))/1,INDEX(AC:AC,MATCH(AG61,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG61,AA:AA,0))/1,INDEX(V:V,MATCH(AG61,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG61,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH61; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=388.8
    E,J,N,P,S  EMPTY (no value, no formula)
[62] A="Czechia" | B="CZE" | F="Denmark" | G="DNK" | K="Guinea" | L="GIN" | Q="Eritrea" | R="2017 0.36" | U="Iran" | AA="Serbia" | AG="Guyana"
    C:D,H:I,M,O,T,Z,AE  entered values: C=2021, D=10510748, H=2021, I=10.807, M=2079, O=0.59, T=57, Z=57, AE=0.8
    V:X,AB,AD  entered values: V=4360, W=5924, X=12937, AB=13.2, AD=9215  fmt [$$]#,##0
    Y  entered values: Y=89172767  fmt #,##0
    AC  =AB62*365.25   <- as written in AC62  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4821.3
    AF  entered values: AF=0.0004  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG62,U:U,0))/1,INDEX(AC:AC,MATCH(AG62,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG62,AA:AA,0))/1,INDEX(V:V,MATCH(AG62,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG62,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH62; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1750.76496
    E,J,N,P,S  EMPTY (no value, no formula)
[63] A="Democratic Republic of Congo" | B="COD" | F="Djibouti" | G="DJI" | K="Guinea" | L="GIN" | Q="Estonia" | U="Thailand" | AA="Albania" | AG="Haiti"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=95894120, H=2021, I=22.205, M=2080, O=0.57, R=0.65, T=58, Z=58, AE=0.8
    V:X,AB,AD  entered values: V=4356, W=5670, X=19276, AB=13.08, AD=6494  fmt [$$]#,##0
    Y  entered values: Y=71801279  fmt #,##0
    AC  =AB63*365.25   <- as written in AC63  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4777.47
    AF  entered values: AF=0.0087  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG63,U:U,0))/1,INDEX(AC:AC,MATCH(AG63,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG63,AA:AA,0))/1,INDEX(V:V,MATCH(AG63,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG63,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH63; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1351.0752
    E,J,N,P,S  EMPTY (no value, no formula)
[64] A="Denmark" | B="DNK" | F="Dominica" | G="DMA" | K="Guinea" | L="GIN" | Q="Eswatini" | U="Paraguay" | AA="Saint Lucia" | AG="Honduras"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=5854246, H=2021, I=13.326, M=2081, O=0.55, R=0.41, T=59, Z=59, AE=0.72
    V:X,AB,AD  entered values: V=4334, W=6373, X=13246, AB=13.05, AD=9571  fmt [$$]#,##0
    Y  entered values: Y=6861524  fmt #,##0
    AC  =AB64*365.25   <- as written in AC64  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4766.5125
    AF  entered values: AF=0.0437  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG64,U:U,0))/1,INDEX(AC:AC,MATCH(AG64,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG64,AA:AA,0))/1,INDEX(V:V,MATCH(AG64,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG64,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH64; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1969.0857
    E,J,N,P,S  EMPTY (no value, no formula)
[65] A="Djibouti" | B="DJI" | F="Dominican Republic" | G="DOM" | K="Guinea" | L="GIN" | Q="Ethiopia" | U="Montenegro" | AA="Thailand" | AG="Hungary"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1105562, H=2021, I=18.432, M=2082, O=0.52, R=0.36, T=60, Z=60, AE=0.8
    V:X,AB,AD  entered values: V=4193, W=5123, X=24035, AB=12.89, AD=7233  fmt [$$]#,##0
    Y  entered values: Y=626485  fmt #,##0
    AC  =AB65*365.25   <- as written in AC65  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4708.0725
    AF  entered values: AF=0.0008  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG65,U:U,0))/1,INDEX(AC:AC,MATCH(AG65,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG65,AA:AA,0))/1,INDEX(V:V,MATCH(AG65,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG65,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH65; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=8392.39272
    E,J,N,P,S  EMPTY (no value, no formula)
[66] A="Dominica" | B="DMA" | F="East Timor" | G="TLS" | K="Guinea" | L="GIN" | Q="Fiji" | U="Dominican Republic" | AA="Mauritius" | AG="Iceland"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=72435, H=2021, I=24.944, M=2083, O=0.5, R=0.41, T=61, Z=61, AE=0.8
    V:X,AB,AD  entered values: V=4060, W=5873, X=19227, AB=12.73, AD=8812  fmt [$$]#,##0
    Y  entered values: Y=11332972  fmt #,##0
    AC  =AB66*365.25   <- as written in AC66  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4649.6325
    AF  entered values: AF=0.0013  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG66,U:U,0))/1,INDEX(AC:AC,MATCH(AG66,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG66,AA:AA,0))/1,INDEX(V:V,MATCH(AG66,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG66,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH66; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=43953.29736
    E,J,N,P,S  EMPTY (no value, no formula)
[67] A="Dominican Republic" | B="DOM" | F="Ecuador" | G="ECU" | K="Guinea" | L="GIN" | Q="Finland" | U="North Macedonia" | AA="Ukraine" | AG="India"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=11117873, H=2021, I=16.817, M=2084, O=0.47, R=0.98, T=62, Z=62, AE=0.77
    V:X,AB,AD  entered values: V=3857, W=4279, X=18107, AB=12.6, AD=4836  fmt [$$]#,##0
    Y  entered values: Y=2085679  fmt #,##0
    AC  =AB67*365.25   <- as written in AC67  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4602.15
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG67,U:U,0))/1,INDEX(AC:AC,MATCH(AG67,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG67,AA:AA,0))/1,INDEX(V:V,MATCH(AG67,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG67,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH67; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=352.36398
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[68] A="East Timor" | B="TLS" | F="Egypt" | G="EGY" | K="Guinea" | L="GIN" | Q="France" | U="Mauritius" | AA="North Macedonia" | AG="Iran"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1320944, H=2021, I=22.558, M=2085, O=0.45, R=0.86, T=63, Z=63, AE=0.77
    V:X,AB,AD  entered values: V=3832, W=4969, X=23882, AB=12.4, AD=6721  fmt [$$]#,##0
    Y  entered values: Y=1300557  fmt #,##0
    AC  =AB68*365.25   <- as written in AC68  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4529.1
    AF  entered values: AF=0.0332  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG68,U:U,0))/1,INDEX(AC:AC,MATCH(AG68,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG68,AA:AA,0))/1,INDEX(V:V,MATCH(AG68,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG68,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH68; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2061.1455
    E,J,N,P,S  EMPTY (no value, no formula)
[69] A="Ecuador" | B="ECU" | F="El Salvador" | G="SLV" | K="Guinea" | L="GIN" | Q="Gabon" | U="Peru" | AA="Paraguay" | AG="Iraq"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=17797736, H=2021, I=16.025, M=2086, O=0.42, R=0.57, T=64, Z=64, AE=0.72
    V:X,AB,AD  entered values: V=3678, W=4977, X=13416, AB=12.31, AD=5400  fmt [$$]#,##0
    Y  entered values: Y=34352719  fmt #,##0
    AC  =AB69*365.25   <- as written in AC69  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4496.2275
    AF  entered values: AF=0.0095  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG69,U:U,0))/1,INDEX(AC:AC,MATCH(AG69,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG69,AA:AA,0))/1,INDEX(V:V,MATCH(AG69,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG69,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH69; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2523.12858
    E,J,N,P,S  EMPTY (no value, no formula)
[70] A="Egypt" | B="EGY" | F="Equatorial Guinea" | G="GNQ" | K="Guinea" | L="GIN" | Q="Gambia" | U="Kazakhstan" | AA="Palestine" | AG="Ireland"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=109262184, H=2021, I=30.498, M=2087, O=0.41, R=0.34, T=65, Z=65, AE=0.72
    V:X,AB,AD  entered values: V=3661, W=4313, X=27517, AB=11.42, AD=3664  fmt [$$]#,##0
    Y  entered values: Y=19606633  fmt #,##0
    AC  =AB70*365.25   <- as written in AC70  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4171.155
    AF  entered values: AF=0.0089  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG70,U:U,0))/1,INDEX(AC:AC,MATCH(AG70,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG70,AA:AA,0))/1,INDEX(V:V,MATCH(AG70,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG70,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH70; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=28359.51858
    E,J,N,P,S  EMPTY (no value, no formula)
[71] A="El Salvador" | B="SLV" | F="Eritrea" | G="ERI" | K="Guinea" | L="GIN" | Q="Georgia" | U="Bolivia" | AA="Tunisia" | AG="Israel"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=6314165, H=2021, I=28.624, M=2088, O=0.38, R=0.3, T=66, Z=66, AE=0.73
    V:X,AB,AD  entered values: V=3631, W=4787, X=9110, AB=11.38, AD=3924  fmt [$$]#,##0
    Y  entered values: Y=12388571  fmt #,##0
    AC  =AB71*365.25   <- as written in AC71  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4156.545
    AF  entered values: AF=0.0022  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG71,U:U,0))/1,INDEX(AC:AC,MATCH(AG71,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG71,AA:AA,0))/1,INDEX(V:V,MATCH(AG71,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG71,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH71; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=26988.6414
    E,J,N,P,S  EMPTY (no value, no formula)
[72] A="Equatorial Guinea" | B="GNQ" | F="Estonia" | G="EST" | K="Guinea" | L="GIN" | Q="Germany" | U="Ecuador" | AA="Vietnam" | AG="Italy"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1634473, H=2021, I=10.277, M=2089, O=0.36, R=0.88, T=67, Z=67, AE=0.7
    V:X,AB,AD  entered values: V=3525, W=5046, X=11878, AB=10.92, AD=3694  fmt [$$]#,##0
    Y  entered values: Y=18190484  fmt #,##0
    AC  =AB72*365.25   <- as written in AC72  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3988.53
    AF  entered values: AF=0.0135  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG72,U:U,0))/1,INDEX(AC:AC,MATCH(AG72,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG72,AA:AA,0))/1,INDEX(V:V,MATCH(AG72,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG72,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH72; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=21319.58598
    E,J,N,P,S  EMPTY (no value, no formula)
[73] A="Eritrea" | B="ERI" | F="Eswatini" | G="SWZ" | K="Guinea" | L="GIN" | Q="Ghana" | U="Tunisia" | AA="China" | AG="Côte d'Ivoire"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=3620324, H=2021, I=24.134, M=2090, O=0.35, R=0.4, T=68, Z=68, AE=0.77
    V:X,AB,AD  entered values: V=3366, W=4076, X=11231, AB=10.72, AD=12556  fmt [$$]#,##0
    Y  entered values: Y=12458223  fmt #,##0
    AC  =AB73*365.25   <- as written in AC73  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3915.48
    AF  entered values: AF=0.002  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG73,U:U,0))/1,INDEX(AC:AC,MATCH(AG73,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG73,AA:AA,0))/1,INDEX(V:V,MATCH(AG73,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG73,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH73; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1080.4068
    E,J,N,P,S  EMPTY (no value, no formula)
[74] A="Estonia" | B="EST" | F="Ethiopia" | G="ETH" | K="Guinea" | L="GIN" | Q="Greece" | U="Mexico" | AA="Dominican Republic" | AG="Jamaica"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1328704, H=2021, I=32.383, M=2091, O=0.33, R=0.65, T=69, Z=69, AE=0.77
    V:X,AB,AD  entered values: V=3315, W=4929, X=20944, AB=10.63, AD=8604  fmt [$$]#,##0
    Y  entered values: Y=128455567  fmt #,##0
    AC  =AB74*365.25   <- as written in AC74  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3882.6075
    AF  entered values: AF=0.0057  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG74,U:U,0))/1,INDEX(AC:AC,MATCH(AG74,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG74,AA:AA,0))/1,INDEX(V:V,MATCH(AG74,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG74,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH74; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3129.2331
    E,J,N,P,S  EMPTY (no value, no formula)
[75] A="Eswatini" | B="SWZ" | F="Europe (UN)" | K="Guinea" | L="GIN" | Q="Grenada" | U="Colombia" | AA="Moldova" | AG="Japan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1192273, H=2021, I=9.241, M=2092, O=0.32, R=0.6, T=70, Z=70, AE=0.77
    V:X,AB,AD  entered values: V=3259, W=5201, X=16012, AB=10.52, AD=5315  fmt [$$]#,##0
    Y  entered values: Y=52085168  fmt #,##0
    AC  =AB75*365.25   <- as written in AC75  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3842.43
    AF  entered values: AF=0.0002  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG75,U:U,0))/1,INDEX(AC:AC,MATCH(AG75,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG75,AA:AA,0))/1,INDEX(V:V,MATCH(AG75,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG75,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH75; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=26598.73398
    E,G,J,N,P,S  EMPTY (no value, no formula)
[76] A="Ethiopia" | B="ETH" | F="Falkland Islands" | G="FLK" | K="Guinea" | L="GIN" | Q="Guatemala" | U="Azerbaijan" | AA="Kazakhstan" | AG="Jordan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=120283024, H=2021, I=11.299, M=2093, O=0.29, R=0.51, T=71, Z=71, AE=0.81
    V:X,AB,AD  entered values: V=3193, W=3851, X=15041, AB=10.42, AD=10041  fmt [$$]#,##0
    Y  entered values: Y=10412651  fmt #,##0
    AC  =AB76*365.25   <- as written in AC76  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3805.905
    AF  entered values: AF=0.0001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG76,U:U,0))/1,INDEX(AC:AC,MATCH(AG76,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG76,AA:AA,0))/1,INDEX(V:V,MATCH(AG76,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG76,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH76; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3093.8232
    E,J,N,P,S  EMPTY (no value, no formula)
[77] A="Europe" | F="Faroe Islands" | G="FRO" | K="Guinea" | L="GIN" | Q="Guinea" | U="Jordan" | AA="Iran" | AG="Kazakhstan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=746417727, H=2021, I=15.383, M=2094, O=0.28, R=0.41, T=72, Z=72, AE=0.77
    V:X,AB  entered values: V=3185, W=4025, X=10517, AB=10.31  fmt [$$]#,##0
    Y  entered values: Y=11337052  fmt #,##0
    AC  =AB77*365.25   <- as written in AC77  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3765.7275
    AF  entered values: AF=0.0074  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG77,U:U,0))/1,INDEX(AC:AC,MATCH(AG77,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG77,AA:AA,0))/1,INDEX(V:V,MATCH(AG77,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG77,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH77; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2677.65264
    E,J,N,P,S,AD  EMPTY (no value, no formula)
[78] A="Europe (UN)" | F="Fiji" | G="FJI" | K="Guinea" | L="GIN" | Q="Guinea Bissau" | U="Vietnam" | AA="Trinidad and Tobago" | AG="Kenya"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=745173760, H=2021, I=19.345, M=2095, O=0.25, R=0.4, T=73, Z=73, AE=0.81
    V:X,AB,AD  entered values: V=3149, W=3881, X=8397, AB=10.17, AD=15243  fmt [$$]#,##0
    Y  entered values: Y=98858950  fmt #,##0
    AC  =AB78*365.25   <- as written in AC78  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3714.5925
    AF  entered values: AF=0.0028  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG78,U:U,0))/1,INDEX(AC:AC,MATCH(AG78,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG78,AA:AA,0))/1,INDEX(V:V,MATCH(AG78,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG78,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH78; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=781.848
    E,J,N,P,S  EMPTY (no value, no formula)
[79] A="European Union (27)" | F="Finland" | G="FIN" | K="Guinea" | L="GIN" | Q="Guyana" | U="Moldova" | AA="Jamaica" | AG="Kiribati"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=445051201, H=2021, I=8.481, M=2096, O=0.24, R=0.42, T=74, Z=74, AE=0.71
    V:X,AB,AD  entered values: V=3133, W=3590, X=13626, AB=9.95, AD=4587  fmt [$$]#,##0
    Y  entered values: Y=3435931  fmt #,##0
    AC  =AB79*365.25   <- as written in AC79  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3634.2375
    AF  entered values: AF=0.018  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG79,U:U,0))/1,INDEX(AC:AC,MATCH(AG79,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG79,AA:AA,0))/1,INDEX(V:V,MATCH(AG79,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG79,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH79; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2233.5
    E,J,N,P,S  EMPTY (no value, no formula)
[80] A="Falkland Islands" | B="FLK" | F="France" | G="FRA" | K="Guinea" | L="GIN" | Q="Haiti" | U="El Salvador" | AA="El Salvador" | AG="Kyrgyzstan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=3786, H=2021, I=10.496, M=2097, O=0.22, R=0.58, T=75, Z=75, AE=0.68
    V:X,AB,AD  entered values: V=3095, W=3989, X=9164, AB=9.89, AD=4409  fmt [$$]#,##0
    Y  entered values: Y=6364943  fmt #,##0
    AC  =AB80*365.25   <- as written in AC80  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3612.3225
    AF  entered values: AF=0.0125  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG80,U:U,0))/1,INDEX(AC:AC,MATCH(AG80,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG80,AA:AA,0))/1,INDEX(V:V,MATCH(AG80,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG80,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH80; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=925.69104
    E,J,N,P,S  EMPTY (no value, no formula)
[81] A="Faroe Islands" | B="FRO" | F="French Guiana" | G="GUF" | K="Guinea" | L="GIN" | Q="Honduras" | U="Jamaica" | AA="Gabon" | AG="Laos"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=52915, H=2021, I=25.249, M=2098, O=0.2, R=0.45, T=76, Z=76, AE=0.71
    V:X,AB,AD  entered values: V=2899, W=4429, X=10193, AB=9.67, AD=8017  fmt [$$]#,##0
    Y  entered values: Y=2825544  fmt #,##0
    AC  =AB81*365.25   <- as written in AC81  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3531.9675
    AF  entered values: AF=0.0342  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG81,U:U,0))/1,INDEX(AC:AC,MATCH(AG81,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG81,AA:AA,0))/1,INDEX(V:V,MATCH(AG81,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG81,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH81; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=773.97288
    E,J,N,P,S  EMPTY (no value, no formula)
[82] A="Fiji" | B="FJI" | F="French Polynesia" | G="PYF" | K="Guinea" | L="GIN" | Q="Hong Kong" | U="Trinidad And Tobago" | AA="Iraq" | AG="Latvia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=924615, H=2021, I=12.759, M=2099, O=0.19, R=0.76, T=77, Z=77, AE=0.69
    V:X,AB,AD  entered values: V=2868, W=3711, X=27334, AB=9.61, AD=5048  fmt [$$]#,##0
    Y  entered values: Y=1534937  fmt #,##0
    AC  =AB82*365.25   <- as written in AC82  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3510.0525
    AF  entered values: AF=0.0126  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG82,U:U,0))/1,INDEX(AC:AC,MATCH(AG82,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG82,AA:AA,0))/1,INDEX(V:V,MATCH(AG82,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG82,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH82; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10462.2408
    E,J,N,P,S  EMPTY (no value, no formula)
[83] A="Finland" | B="FIN" | F="Gabon" | G="GAB" | K="Guinea" | L="GIN" | Q="Hungary" | U="Mongolia" | AA="Mexico" | AG="Lebanon"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=5535982, H=2021, I=27.142, M=2100, O=0.17, R=0.51, T=78, Z=78, AE=0.76
    V:X,AB,AD  entered values: V=2800, W=3409, X=12861, AB=9.55, AD=9926  fmt [$$]#,##0
    Y  entered values: Y=3447157  fmt #,##0
    AC  =AB83*365.25   <- as written in AC83  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3488.1375
    AF  entered values: AF=0.0174  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG83,U:U,0))/1,INDEX(AC:AC,MATCH(AG83,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG83,AA:AA,0))/1,INDEX(V:V,MATCH(AG83,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG83,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH83; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4897.13256
    E,J,N,P,S  EMPTY (no value, no formula)
[84] A="France" | B="FRA" | F="Gambia" | G="GMB" | K="Nigeria" | L="NGA" | Q="Iceland" | U="Tonga" | AA="Marshall Islands" | AG="Lesotho"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=64531448, H=2021, I=33.257, M=2022, O=2.39, R=1.19, T=79, Z=79, AE=0.64
    V:X,AB,AD  entered values: V=2782, W=3677, X=6665, AB=9.21, AD=4171  fmt [$$]#,##0
    Y  entered values: Y=107773  fmt #,##0
    AC  =AB84*365.25   <- as written in AC84  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3363.9525
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG84,U:U,0))/1,INDEX(AC:AC,MATCH(AG84,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG84,AA:AA,0))/1,INDEX(V:V,MATCH(AG84,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG84,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH84; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1004.10504
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[85] A="French Guiana" | B="GUF" | F="Georgia" | G="GEO" | K="Nigeria" | L="NGA" | Q="India" | U="Gabon" | AA="Ecuador" | AG="Liberia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=297462, H=2021, I=13.412, M=2023, O=2.37, R=0.31, T=80, Z=80, AE=0.74
    V:X,AB,AD  entered values: V=2779, W=3544, X=15611, AB=9.16, AD=5935  fmt [$$]#,##0
    Y  entered values: Y=2436566  fmt #,##0
    AC  =AB85*365.25   <- as written in AC85  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3345.69
    AF  entered values: AF=0.0358  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG85,U:U,0))/1,INDEX(AC:AC,MATCH(AG85,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG85,AA:AA,0))/1,INDEX(V:V,MATCH(AG85,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG85,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH85; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=778.0506
    E,J,N,P,S  EMPTY (no value, no formula)
[86] A="French Polynesia" | B="PYF" | F="Germany" | G="DEU" | K="Nigeria" | L="NGA" | Q="Indonesia" | U="Morocco" | AA="Venezuela" | AG="Lithuania"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=304038, H=2021, I=9.167, M=2024, O=2.35, R=0.33, T=81, Z=81, AE=0.69
    V:X,AB  entered values: V=2716, W=3721, X=7826, AB=8.49  fmt [$$]#,##0
    Y  entered values: Y=37840044  fmt #,##0
    AC  =AB86*365.25   <- as written in AC86  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3100.9725
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG86,U:U,0))/1,INDEX(AC:AC,MATCH(AG86,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG86,AA:AA,0))/1,INDEX(V:V,MATCH(AG86,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG86,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH86; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10391.6241
    E,J,N,P,S,AD,AF  EMPTY (no value, no formula)
[87] A="Gabon" | B="GAB" | F="Ghana" | G="GHA" | K="Nigeria" | L="NGA" | Q="Iran" | U="Venezuela" | AA="Bhutan" | AG="Luxembourg"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2341185, H=2021, I=27.548, M=2025, O=2.32, R=0.25, T=82, Z=82, AE=0.67
    V:X,AB  entered values: V=2710, W=3741, X=17527, AB=8.26  fmt [$$]#,##0
    Y  entered values: Y=28838499  fmt #,##0
    AC  =AB87*365.25   <- as written in AC87  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3016.965
    AF  entered values: AF=0.0066  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG87,U:U,0))/1,INDEX(AC:AC,MATCH(AG87,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG87,AA:AA,0))/1,INDEX(V:V,MATCH(AG87,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG87,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH87; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=52406.12856
    E,J,N,P,S,AD  EMPTY (no value, no formula)
[88] A="Gambia" | B="GMB" | F="Gibraltar" | G="GIB" | K="Nigeria" | L="NGA" | Q="Iraq" | U="Nicaragua" | AA="Suriname" | AG="Madagascar"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2639922, H=2021, I=10.714, M=2026, O=2.3, R=0.49, T=83, Z=83, AE=0.73
    V:X,AB,AD  entered values: V=2697, W=3913, X=5646, AB=8.14, AD=4836  fmt [$$]#,##0
    Y  entered values: Y=7046310  fmt #,##0
    AC  =AB88*365.25   <- as written in AC88  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2973.135
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG88,U:U,0))/1,INDEX(AC:AC,MATCH(AG88,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG88,AA:AA,0))/1,INDEX(V:V,MATCH(AG88,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG88,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH88; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=249.50784
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[89] A="Georgia" | B="GEO" | F="Greece" | G="GRC" | K="Nigeria" | L="NGA" | Q="Ireland" | U="Algeria" | AA="Kosovo" | AG="Malawi"
    C:D,H:I,M,O,R,T,Z  entered values: C=2021, D=3757984, H=2021, I=7.565, M=2027, O=2.27, R=0.93, T=84, Z=84
    V:X,AB  entered values: V=2612, W=2996, X=12019, AB=8.11  fmt [$$]#,##0
    Y  entered values: Y=45606480  fmt #,##0
    AC  =AB89*365.25   <- as written in AC89  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2962.1775
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG89,U:U,0))/1,INDEX(AC:AC,MATCH(AG89,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG89,AA:AA,0))/1,INDEX(V:V,MATCH(AG89,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG89,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH89; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=400.86774
    E,J,N,P,S,AD:AF  EMPTY (no value, no formula)
[90] A="Germany" | B="DEU" | F="Greenland" | G="GRL" | K="Nigeria" | L="NGA" | Q="Israel" | U="Albania" | AA="Mongolia" | AG="Malaysia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=83408560, H=2021, I=14.388, M=2028, O=2.24, R=1.18, T=85, Z=85, AE=0.74
    V:X,AB,AD  entered values: V=2578, W=3141, X=14648, AB=8.1, AD=4535  fmt [$$]#,##0
    Y  entered values: Y=2832439  fmt #,##0
    AC  =AB90*365.25   <- as written in AC90  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2958.525
    AF  entered values: AF=0.0024  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG90,U:U,0))/1,INDEX(AC:AC,MATCH(AG90,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG90,AA:AA,0))/1,INDEX(V:V,MATCH(AG90,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG90,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH90; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5826.07032
    E,J,N,P,S  EMPTY (no value, no formula)
[91] A="Ghana" | B="GHA" | F="Grenada" | G="GRD" | K="Nigeria" | L="NGA" | Q="Italy" | U="Samoa" | AA="Nicaragua" | AG="Maldives"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=32833036, H=2021, I=15.961, M=2029, O=2.22, R=0.77, T=86, Z=86, AE=0.67
    V:X,AB,AD  entered values: V=2537, W=3418, X=6795, AB=8.07, AD=2091  fmt [$$]#,##0
    Y  entered values: Y=225681  fmt #,##0
    AC  =AB91*365.25   <- as written in AC91  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2947.5675
    AF  entered values: AF=0.0345  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG91,U:U,0))/1,INDEX(AC:AC,MATCH(AG91,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG91,AA:AA,0))/1,INDEX(V:V,MATCH(AG91,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG91,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH91; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5558.163
    E,J,N,P,S  EMPTY (no value, no formula)
[92] A="Gibraltar" | B="GIB" | F="Guadeloupe" | G="GLP" | K="Nigeria" | L="NGA" | Q="Jamaica" | U="Fiji" | AA="Azerbaijan" | AG="Mali"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=32698, H=2021, I=11.268, M=2030, O=2.18, R=0.49, T=87, Z=87, AE=0.75
    V:X,AB,AD  entered values: V=2460, W=3261, X=14289, AB=8.06, AD=5384  fmt [$$]#,##0
    Y  entered values: Y=936375  fmt #,##0
    AC  =AB92*365.25   <- as written in AC92  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2943.915
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG92,U:U,0))/1,INDEX(AC:AC,MATCH(AG92,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG92,AA:AA,0))/1,INDEX(V:V,MATCH(AG92,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG92,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH92; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=733.90008
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[93] A="Greece" | B="GRC" | F="Guam" | G="GUM" | K="Nigeria" | L="NGA" | Q="Japan" | U="Bhutan" | AA="Algeria" | AG="Malta"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=10445368, H=2021, I=16.376, M=2031, O=2.15, R=0.91, T=88, Z=88, AE=0.75
    V:X,AB,AD  entered values: V=2446, W=3189, X=12355, AB=8.04, AD=3765  fmt [$$]#,##0
    Y  entered values: Y=787424  fmt #,##0
    AC  =AB93*365.25   <- as written in AC93  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2936.61
    AF  entered values: AF=0.0032  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG93,U:U,0))/1,INDEX(AC:AC,MATCH(AG93,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG93,AA:AA,0))/1,INDEX(V:V,MATCH(AG93,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG93,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH93; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=21257.56278
    E,J,N,P,S  EMPTY (no value, no formula)
[94] A="Greenland" | B="GRL" | F="Guatemala" | G="GTM" | K="Nigeria" | L="NGA" | Q="Jordan" | U="Sri Lanka" | AA="Peru" | AG="Mauritania"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=56266, H=2021, I=21.12, M=2032, O=2.11, R=0.4, T=89, Z=89, AE=0.76
    V:X,AB,AD  entered values: V=2277, W=3162, X=13656, AB=7.93, AD=6692  fmt [$$]#,##0
    Y  entered values: Y=21893579  fmt #,##0
    AC  =AB94*365.25   <- as written in AC94  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2896.4325
    AF  entered values: AF=0.0219  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG94,U:U,0))/1,INDEX(AC:AC,MATCH(AG94,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG94,AA:AA,0))/1,INDEX(V:V,MATCH(AG94,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG94,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH94; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1354.4442
    E,J,N,P,S  EMPTY (no value, no formula)
[95] A="Grenada" | B="GRD" | F="Guernsey" | G="GGY" | K="Nigeria" | L="NGA" | Q="Kazakhstan" | U="Georgia" | AA="Colombia" | AG="Mauritius"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=124624, H=2021, I=9.734, M=2033, O=2.08, R=0.36, T=90, Z=90, AE=0.75
    V:X,AB,AD  entered values: V=2273, W=2814, X=15655, AB=7.8, AD=6131  fmt [$$]#,##0
    Y  entered values: Y=3728282  fmt #,##0
    AC  =AB95*365.25   <- as written in AC95  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2848.95
    AF  entered values: AF=0.0494  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG95,U:U,0))/1,INDEX(AC:AC,MATCH(AG95,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG95,AA:AA,0))/1,INDEX(V:V,MATCH(AG95,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG95,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH95; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3327.2424
    E,J,N,P,S  EMPTY (no value, no formula)
[96] A="Guadeloupe" | B="GLP" | F="Guinea" | G="GIN" | K="Nigeria" | L="NGA" | Q="Kenya" | U="Armenia" | AA="Morocco" | AG="Mexico"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=396057, H=2021, I=34.425, M=2034, O=2.04, R=0.4, T=91, Z=91, AE=0.68
    V:X,AB,AD  entered values: V=2216, W=2810, X=14257, AB=7.71, AD=3497  fmt [$$]#,##0
    Y  entered values: Y=2777970  fmt #,##0
    AC  =AB96*365.25   <- as written in AC96  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2816.0775
    AF  entered values: AF=0.006  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG96,U:U,0))/1,INDEX(AC:AC,MATCH(AG96,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG96,AA:AA,0))/1,INDEX(V:V,MATCH(AG96,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG96,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH96; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3384.255
    E,J,N,P,S  EMPTY (no value, no formula)
[97] A="Guam" | B="GUM" | F="Guinea-Bissau" | G="GNB" | K="Nigeria" | L="NGA" | Q="Kiribati" | U="Tuvalu" | AA="Syria" | AG="Micronesia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=170546, H=2021, I=31.087, M=2035, O=2, R=0.75, T=92, Z=92, AE=0.58
    V:X,AB  entered values: V=2099, W=2802, X=4470, AB=6.95  fmt [$$]#,##0
    Y  entered values: Y=11396  fmt #,##0
    AC  =AB97*365.25   <- as written in AC97  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2538.4875
    AF  entered values: AF=0.3457  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG97,U:U,0))/1,INDEX(AC:AC,MATCH(AG97,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG97,AA:AA,0))/1,INDEX(V:V,MATCH(AG97,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG97,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH97; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2872.97388
    E,J,N,P,S,AD  EMPTY (no value, no formula)
[98] A="Guatemala" | B="GTM" | F="Guyana" | G="GUY" | K="Nigeria" | L="NGA" | Q="Kosovo" | U="Guatemala" | AA="Honduras" | AG="Moldova"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=17608484, H=2021, I=20.298, M=2036, O=1.96, R=0.4, T=93, Z=93, AE=0.62
    V:X,AB,AD  entered values: V=2036, W=3103, X=9019, AB=6.93, AD=2831  fmt [$$]#,##0
    Y  entered values: Y=18092026  fmt #,##0
    AC  =AB98*365.25   <- as written in AC98  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2531.1825
    AF  entered values: AF=0.1478  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG98,U:U,0))/1,INDEX(AC:AC,MATCH(AG98,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG98,AA:AA,0))/1,INDEX(V:V,MATCH(AG98,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG98,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH98; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2323.40496
    E,J,N,P,S  EMPTY (no value, no formula)
[99] A="Guernsey" | B="GGY" | F="Haiti" | G="HTI" | K="Nigeria" | L="NGA" | Q="Kuwait" | U="Guyana" | AA="Nauru" | AG="Mongolia"
    C:D,H:I,M,O,R,T,Z  entered values: C=2021, D=63092, H=2021, I=23.498, M=2037, O=1.92, R=0.52, T=94, Z=94
    V:X,AB,AD  entered values: V=2003, W=2729, X=13661, AB=6.68, AD=12252  fmt [$$]#,##0
    Y  entered values: Y=813834  fmt #,##0
    AC  =AB99*365.25   <- as written in AC99  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2439.87
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG99,U:U,0))/1,INDEX(AC:AC,MATCH(AG99,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG99,AA:AA,0))/1,INDEX(V:V,MATCH(AG99,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG99,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH99; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2061.6552
    E,J,N,P,S,AE:AF  EMPTY (no value, no formula)
[100] A="Guinea" | B="GIN" | F="High-income countries" | K="Nigeria" | L="NGA" | Q="Kyrgyzstan" | U="Syria" | AA="Fiji" | AG="Montenegro"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=13531909, H=2021, I=9.79, M=2038, O=1.9, R=0.24, T=95, Z=95, AE=0.73
    V:W,AB,AD  entered values: V=1996, W=2606, AB=6.64, AD=5086  fmt [$$]#,##0
    Y  entered values: Y=23227014  fmt #,##0
    AC  =AB100*365.25   <- as written in AC100  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2425.26
    AF  entered values: AF=0.0021  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG100,U:U,0))/1,INDEX(AC:AC,MATCH(AG100,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG100,AA:AA,0))/1,INDEX(V:V,MATCH(AG100,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG100,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH100; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3814.46124
    E,G,J,N,P,S,X  EMPTY (no value, no formula)
[101] A="Guinea-Bissau" | B="GNB" | F="Honduras" | G="HND" | K="Nigeria" | L="NGA" | Q="Laos" | U="Tajikistan" | AA="Armenia" | AG="Morocco"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2060730, H=2021, I=21.071, M=2039, O=1.85, R=0.29, T=96, Z=96, AE=0.76
    V:X,AB,AD  entered values: V=1994, W=2437, X=3529, AB=6.62, AD=4670  fmt [$$]#,##0
    Y  entered values: Y=10143543  fmt #,##0
    AC  =AB101*365.25   <- as written in AC101  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2417.955
    AF  entered values: AF=0.0108  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG101,U:U,0))/1,INDEX(AC:AC,MATCH(AG101,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG101,AA:AA,0))/1,INDEX(V:V,MATCH(AG101,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG101,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH101; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2370.18666
    E,J,N,P,S  EMPTY (no value, no formula)
[102] A="Guyana" | B="GUY" | F="Hong Kong" | G="HKG" | K="Nigeria" | L="NGA" | Q="Latvia" | U="Namibia" | AA="Sri Lanka" | AG="Mozambique"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=804571, H=2021, I=5.727, M=2040, O=1.81, R=0.6, T=97, Z=97, AE=0.78
    V:X,AB,AD  entered values: V=1962, W=4023, X=10063, AB=6.59, AD=3815  fmt [$$]#,##0
    Y  entered values: Y=2604172  fmt #,##0
    AC  =AB102*365.25   <- as written in AC102  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2406.9975
    AF  entered values: AF=0.0057  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG102,U:U,0))/1,INDEX(AC:AC,MATCH(AG102,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG102,AA:AA,0))/1,INDEX(V:V,MATCH(AG102,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG102,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH102; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=396.8352
    E,J,N,P,S  EMPTY (no value, no formula)
[103] A="Haiti" | B="HTI" | F="Hungary" | G="HUN" | K="Nigeria" | L="NGA" | Q="Lebanon" | U="Honduras" | AA="Guatemala" | AG="Myanmar"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=11447575, H=2021, I=9.474, M=2041, O=1.78, R=0.29, T=98, Z=98, AE=0.63
    V:X,AB,AD  entered values: V=1959, W=3109, X=5981, AB=6.17, AD=5026  fmt [$$]#,##0
    Y  entered values: Y=10593798  fmt #,##0
    AC  =AB103*365.25   <- as written in AC103  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2253.5925
    AF  entered values: AF=0.0664  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG103,U:U,0))/1,INDEX(AC:AC,MATCH(AG103,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG103,AA:AA,0))/1,INDEX(V:V,MATCH(AG103,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG103,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH103; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1050.06618
    E,J,N,P,S  EMPTY (no value, no formula)
[104] A="High-income countries" | F="Iceland" | G="ISL" | K="Nigeria" | L="NGA" | Q="Lesotho" | U="Iraq" | AA="Guyana" | AG="Namibia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1219584303, H=2021, I=12.356, M=2042, O=1.74, R=0.43, T=99, Z=99, AE=0.71
    V:X,AB,AD  entered values: V=1951, W=2293, X=11362, AB=6.04, AD=9375  fmt [$$]#,##0
    Y  entered values: Y=45504560  fmt #,##0
    AC  =AB104*365.25   <- as written in AC104  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2206.11
    AF  entered values: AF=0.0601  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG104,U:U,0))/1,INDEX(AC:AC,MATCH(AG104,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG104,AA:AA,0))/1,INDEX(V:V,MATCH(AG104,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG104,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH104; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1926.76608
    E,J,N,P,S  EMPTY (no value, no formula)
[105] A="Honduras" | B="HND" | F="India" | G="IND" | K="Nigeria" | L="NGA" | Q="Liberia" | U="Belize" | AA="Georgia" | AG="Nepal"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=10278346, H=2021, I=16.419, M=2043, O=1.7, R=0.43, T=100, Z=100, AE=0.8
    V:X,AB,AD  entered values: V=1927, W=3246, X=7314, AB=6.03, AD=5042  fmt [$$]#,##0
    Y  entered values: Y=410825  fmt #,##0
    AC  =AB105*365.25   <- as written in AC105  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2202.4575
    AF  entered values: AF=0.0378  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG105,U:U,0))/1,INDEX(AC:AC,MATCH(AG105,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG105,AA:AA,0))/1,INDEX(V:V,MATCH(AG105,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG105,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH105; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=757.8396
    E,J,N,P,S  EMPTY (no value, no formula)
[106] A="Hong Kong" | B="HKG" | F="Indonesia" | G="IDN" | K="Nigeria" | L="NGA" | Q="Libya" | U="Myanmar" | AA="Indonesia" | AG="Netherlands"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=7494580, H=2021, I=16.425, M=2044, O=1.67, R=0.26, T=101, Z=101, AE=0.71
    V:X,AB,AD  entered values: V=1909, W=2296, X=5369, AB=5.74, AD=4292  fmt [$$]#,##0
    Y  entered values: Y=54577997  fmt #,##0
    AC  =AB106*365.25   <- as written in AC106  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2096.535
    AF  entered values: AF=0.0288  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG106,U:U,0))/1,INDEX(AC:AC,MATCH(AG106,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG106,AA:AA,0))/1,INDEX(V:V,MATCH(AG106,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG106,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH106; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=33202.55484
    E,J,N,P,S  EMPTY (no value, no formula)
[107] A="Hungary" | B="HUN" | F="Iran" | G="IRN" | K="Nigeria" | L="NGA" | Q="Lithuania" | U="Kyrgyzstan" | AA="Namibia" | AG="Nicaragua"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=9709784, H=2021, I=13.699, M=2045, O=1.62, R=0.55, T=102, Z=102, AE=0.62
    V:X,AB,AD  entered values: V=1892, W=2235, X=5485, AB=5.68, AD=4729  fmt [$$]#,##0
    Y  entered values: Y=6735347  fmt #,##0
    AC  =AB107*365.25   <- as written in AC107  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2074.62
    AF  entered values: AF=0.1595  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG107,U:U,0))/1,INDEX(AC:AC,MATCH(AG107,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG107,AA:AA,0))/1,INDEX(V:V,MATCH(AG107,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG107,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH107; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1846.16982
    E,J,N,P,S  EMPTY (no value, no formula)
[108] A="Iceland" | B="ISL" | F="Iraq" | G="IRQ" | K="Nigeria" | L="NGA" | Q="Luxembourg" | U="Ghana" | AA="Myanmar" | AG="Niger"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=370338, H=2021, I=27.367, M=2046, O=1.58, R=1.01, T=103, Z=103, AE=0.59
    V:X,AB,AD  entered values: V=1779, W=2422, X=5652, AB=5.47, AD=1187  fmt [$$]#,##0
    Y  entered values: Y=34121985  fmt #,##0
    AC  =AB108*365.25   <- as written in AC108  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1997.9175
    AF  entered values: AF=0.0087  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG108,U:U,0))/1,INDEX(AC:AC,MATCH(AG108,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG108,AA:AA,0))/1,INDEX(V:V,MATCH(AG108,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG108,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH108; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=678.5937
    E,J,N,P,S  EMPTY (no value, no formula)
[109] A="India" | B="IND" | F="Ireland" | G="IRL" | K="Nigeria" | L="NGA" | Q="Macao" | U="Mauritania" | AA="Kyrgyzstan" | AG="Nigeria"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1407563904, H=2021, I=11.764, M=2047, O=1.55, R=0.62, T=104, Z=104, AE=0.69
    V:X,AB,AD  entered values: V=1760, W=2094, X=5427, AB=5.43, AD=1276  fmt [$$]#,##0
    Y  entered values: Y=4862989  fmt #,##0
    AC  =AB109*365.25   <- as written in AC109  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1983.3075
    AF  entered values: AF=0.0056  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG109,U:U,0))/1,INDEX(AC:AC,MATCH(AG109,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG109,AA:AA,0))/1,INDEX(V:V,MATCH(AG109,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG109,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH109; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=703.7562
    E,J,N,P,S  EMPTY (no value, no formula)
[110] A="Indonesia" | B="IDN" | F="Isle of Man" | G="IMN" | K="Nigeria" | L="NGA" | Q="Madagascar" | U="Suriname" | AA="Tajikistan" | AG="North Macedonia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=273753184, H=2021, I=8.529, M=2048, O=1.52, R=0.31, T=105, Z=105, AE=0.69
    V:X,AB,AD  entered values: V=1659, W=2593, X=17256, AB=5.33, AD=897  fmt [$$]#,##0
    Y  entered values: Y=623236  fmt #,##0
    AC  =AB110*365.25   <- as written in AC110  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1946.7825
    AF  entered values: AF=0.0221  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG110,U:U,0))/1,INDEX(AC:AC,MATCH(AG110,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG110,AA:AA,0))/1,INDEX(V:V,MATCH(AG110,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG110,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH110; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3053.1216
    E,J,N,P,S  EMPTY (no value, no formula)
[111] A="Iran" | B="IRN" | F="Israel" | G="ISR" | K="Nigeria" | L="NGA" | Q="Malawi" | U="South Africa" | AA="Mauritania" | AG="Norway"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=87923432, H=2021, I=19.608, M=2049, O=1.48, R=0.39, T=106, Z=106, AE=0.56
    V:X,AB,AD  entered values: V=1624, W=4081, X=13034, AB=5.3, AD=1723  fmt [$$]#,##0
    Y  entered values: Y=60414495  fmt #,##0
    AC  =AB111*365.25   <- as written in AC111  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1935.825
    AF  entered values: AF=0.0535  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG111,U:U,0))/1,INDEX(AC:AC,MATCH(AG111,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG111,AA:AA,0))/1,INDEX(V:V,MATCH(AG111,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG111,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH111; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=52320.6498
    E,J,N,P,S  EMPTY (no value, no formula)
[112] A="Iraq" | B="IRQ" | F="Italy" | G="ITA" | K="Nigeria" | L="NGA" | Q="Malaysia" | U="Botswana" | AA="Philippines" | AG="Pakistan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=43533592, H=2021, I=6.931, M=2050, O=1.46, R=0.38, T=107, Z=107, AE=0.7
    V:X,AB,AD  entered values: V=1596, W=2907, X=18552, AB=5.3, AD=3549  fmt [$$]#,##0
    Y  entered values: Y=2675352  fmt #,##0
    AC  =AB112*365.25   <- as written in AC112  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1935.825
    AF  entered values: AF=0.0381  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG112,U:U,0))/1,INDEX(AC:AC,MATCH(AG112,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG112,AA:AA,0))/1,INDEX(V:V,MATCH(AG112,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG112,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH112; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=745.69404
    E,J,N,P,S  EMPTY (no value, no formula)
[113] A="Ireland" | B="IRL" | F="Jamaica" | G="JAM" | K="Nigeria" | L="NGA" | Q="Maldives" | U="Philippines" | AA="Egypt" | AG="Panama"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=4986525, H=2021, I=11.712, M=2051, O=1.41, R=0.5, T=108, Z=108, AE=0.73
    V:X,AB,AD  entered values: V=1581, W=2199, X=9302, AB=5.07, AD=3876  fmt [$$]#,##0
    Y  entered values: Y=117337368  fmt #,##0
    AC  =AB113*365.25   <- as written in AC113  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1851.8175
    AF  entered values: AF=0.0407  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG113,U:U,0))/1,INDEX(AC:AC,MATCH(AG113,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG113,AA:AA,0))/1,INDEX(V:V,MATCH(AG113,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG113,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH113; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=6389.1102
    E,J,N,P,S  EMPTY (no value, no formula)
[114] A="Isle of Man" | B="IMN" | F="Japan" | G="JPN" | K="Nigeria" | L="NGA" | Q="Mali" | U="Kiribati" | AA="Belize" | AG="Papua New Guinea"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=84286, H=2021, I=6.571, M=2052, O=1.37, R=0.38, T=109, Z=109, AE=0.68
    V:X,AB,AD  entered values: V=1489, W=1858, X=2372, AB=4.92, AD=4420  fmt [$$]#,##0
    Y  entered values: Y=133515  fmt #,##0
    AC  =AB114*365.25   <- as written in AC114  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1797.03
    AF  entered values: AF=0.1439  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG114,U:U,0))/1,INDEX(AC:AC,MATCH(AG114,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG114,AA:AA,0))/1,INDEX(V:V,MATCH(AG114,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG114,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH114; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1199.06424
    E,J,N,P,S  EMPTY (no value, no formula)
[115] A="Israel" | B="ISR" | F="Jersey" | G="JEY" | K="Nigeria" | L="NGA" | Q="Malta" | U="Egypt" | AA="Botswana" | AG="Paraguay"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=8900057, H=2021, I=10.401, M=2053, O=1.33, R=0.69, T=110, Z=110, AE=0.69
    V:W,AB,AD  entered values: V=1485, W=1847, AB=4.84, AD=7348  fmt [$$]#,##0
    Y  entered values: Y=112716598  fmt #,##0
    AC  =AB115*365.25   <- as written in AC115  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1767.81
    AF  entered values: AF=0.1309  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG115,U:U,0))/1,INDEX(AC:AC,MATCH(AG115,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG115,AA:AA,0))/1,INDEX(V:V,MATCH(AG115,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG115,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH115; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3431.13498
    E,J,N,P,S,X  EMPTY (no value, no formula)
[116] A="Italy" | B="ITA" | F="Jordan" | G="JOR" | K="Nigeria" | L="NGA" | Q="Marshall Islands" | U="Micronesia" | AA="Laos" | AG="Peru"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=59240336, H=2021, I=21.95, M=2054, O=1.3, R=0.94, T=111, Z=111, AE=0.61
    V:X,AB,AD  entered values: V=1413, W=1858, X=3547, AB=4.76, AD=2551  fmt [$$]#,##0
    Y  entered values: Y=115224  fmt #,##0
    AC  =AB116*365.25   <- as written in AC116  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1738.59
    AF  entered values: AF=0.0935  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG116,U:U,0))/1,INDEX(AC:AC,MATCH(AG116,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG116,AA:AA,0))/1,INDEX(V:V,MATCH(AG116,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG116,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH116; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3230.75808
    E,J,N,P,S  EMPTY (no value, no formula)
[117] A="Jamaica" | B="JAM" | F="Kazakhstan" | G="KAZ" | K="Nigeria" | L="NGA" | Q="Mauritania" | U="Djibouti" | AA="South Africa" | AG="Philippines"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2827701, H=2021, I=21.535, M=2055, O=1.27, R=0.37, T=112, Z=112, AE=0.71
    V:X,AB,AD  entered values: V=1403, W=1869, X=5779, AB=4.76, AD=6994  fmt [$$]#,##0
    Y  entered values: Y=1136455  fmt #,##0
    AC  =AB117*365.25   <- as written in AC117  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1738.59
    AF  entered values: AF=0.1967  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG117,U:U,0))/1,INDEX(AC:AC,MATCH(AG117,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG117,AA:AA,0))/1,INDEX(V:V,MATCH(AG117,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG117,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH117; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1343.8854
    E,J,N,P,S  EMPTY (no value, no formula)
[118] A="Japan" | B="JPN" | F="Kenya" | G="KEN" | K="Nigeria" | L="NGA" | Q="Mauritius" | U="Comoros" | AA="Vanuatu" | AG="Poland"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=124612528, H=2021, I=27.685, M=2056, O=1.25, R=0.4, T=113, Z=113, AE=0.61
    V:X,AB,AD  entered values: V=1401, W=2050, X=3194, AB=4.67, AD=3127  fmt [$$]#,##0
    Y  entered values: Y=852075  fmt #,##0
    AC  =AB118*365.25   <- as written in AC118  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1705.7175
    AF  entered values: AF=0.1416  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG118,U:U,0))/1,INDEX(AC:AC,MATCH(AG118,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG118,AA:AA,0))/1,INDEX(V:V,MATCH(AG118,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG118,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH118; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=7535.77344
    E,J,N,P,S  EMPTY (no value, no formula)
[119] A="Jersey" | B="JEY" | F="Kiribati" | G="KIR" | K="Nigeria" | L="NGA" | Q="Mexico" | U="Pakistan" | AA="Senegal" | AG="Portugal"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=109634, H=2021, I=27.207, M=2057, O=1.22, R=0.5, T=114, Z=114, AE=0.51
    V:X,AB,AD  entered values: V=1399, W=1797, X=4898, AB=4.44, AD=1606  fmt [$$]#,##0
    Y  entered values: Y=240485658  fmt #,##0
    AC  =AB119*365.25   <- as written in AC119  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1621.71
    AF  entered values: AF=0.275  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG119,U:U,0))/1,INDEX(AC:AC,MATCH(AG119,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG119,AA:AA,0))/1,INDEX(V:V,MATCH(AG119,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG119,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH119; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=12733.84728
    E,J,N,P,S  EMPTY (no value, no formula)
[120] A="Jordan" | B="JOR" | F="Kosovo" | G="OWID_KOS" | K="Nigeria" | L="NGA" | Q="Micronesia" | U="Gambia" | AA="Comoros" | AG="Romania"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=11148288, H=2021, I=11.143, M=2058, O=1.19, R=0.98, T=115, Z=115, AE=0.56
    V:X,AB,AD  entered values: V=1383, W=1784, X=2321, AB=4.39, AD=1495  fmt [$$]#,##0
    Y  entered values: Y=2773168  fmt #,##0
    AC  =AB120*365.25   <- as written in AC120  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1603.4475
    AF  entered values: AF=0.1832  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG120,U:U,0))/1,INDEX(AC:AC,MATCH(AG120,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG120,AA:AA,0))/1,INDEX(V:V,MATCH(AG120,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG120,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH120; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4841.18406
    E,J,N,P,S  EMPTY (no value, no formula)
[121] A="Kazakhstan" | B="KAZ" | F="Kuwait" | G="KWT" | K="Nigeria" | L="NGA" | Q="Moldova" | U="Vanuatu" | AA="Côte d'Ivoire" | AG="Russia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=19196468, H=2021, I=10.41, M=2059, O=1.15, R=0.34, T=116, Z=116, AE=0.55
    V:X,AB,AD  entered values: V=1379, W=1781, X=3292, AB=4.35, AD=2579  fmt [$$]#,##0
    Y  entered values: Y=334506  fmt #,##0
    AC  =AB121*365.25   <- as written in AC121  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1588.8375
    AF  entered values: AF=0.2206  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG121,U:U,0))/1,INDEX(AC:AC,MATCH(AG121,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG121,AA:AA,0))/1,INDEX(V:V,MATCH(AG121,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG121,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH121; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4326.04074
    E,J,N,P,S  EMPTY (no value, no formula)
[122] A="Kenya" | B="KEN" | F="Kyrgyzstan" | G="KGZ" | K="Nigeria" | L="NGA" | Q="Mongolia" | U="Sudan" | AA="Micronesia" | AG="Rwanda"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=53005616, H=2021, I=24.126, M=2060, O=1.13, R=0.36, T=117, Z=117, AE=0.63
    V:X,AB,AD  entered values: V=1277, W=1592, X=4122, AB=4.23, AD=3477  fmt [$$]#,##0
    Y  entered values: Y=48109006  fmt #,##0
    AC  =AB122*365.25   <- as written in AC122  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1545.0075
    AF  entered values: AF=0.1539  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG122,U:U,0))/1,INDEX(AC:AC,MATCH(AG122,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG122,AA:AA,0))/1,INDEX(V:V,MATCH(AG122,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG122,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH122; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=445.51782
    E,J,N,P,S  EMPTY (no value, no formula)
[123] A="Kiribati" | B="KIR" | F="Land-locked developing countries (LLDC)" | K="Nigeria" | L="NGA" | Q="Montenegro" | U="Cameroon" | AA="Nepal" | AG="Saint Lucia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=128883, H=2021, I=31.239, M=2061, O=1.11, R=0.41, T=118, Z=118, AE=0.6
    V:X,AB,AD  entered values: V=1245, W=1841, X=3803, AB=4.2, AD=1223  fmt [$$]#,##0
    Y  entered values: Y=28647293  fmt #,##0
    AC  =AB123*365.25   <- as written in AC123  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1534.05
    AF  entered values: AF=0.0478  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG123,U:U,0))/1,INDEX(AC:AC,MATCH(AG123,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG123,AA:AA,0))/1,INDEX(V:V,MATCH(AG123,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG123,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH123; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=6095.7666
    E,G,J,N,P,S  EMPTY (no value, no formula)
[124] A="Kosovo" | B="OWID_KOS" | F="Laos" | G="LAO" | K="Nigeria" | L="NGA" | Q="Morocco" | U="Haiti" | AA="Djibouti" | AG="Samoa"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1662022, H=2021, I=21.973, M=2062, O=1.1, R=0.43, T=119, Z=119, AE=0.51
    V:X,AB,AD  entered values: V=1162, W=1540, X=3034, AB=4.09, AD=3364  fmt [$$]#,##0
    Y  entered values: Y=11724763  fmt #,##0
    AC  =AB124*365.25   <- as written in AC124  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1493.8725
    AF  entered values: AF=0.1427  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG124,U:U,0))/1,INDEX(AC:AC,MATCH(AG124,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG124,AA:AA,0))/1,INDEX(V:V,MATCH(AG124,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG124,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH124; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3196.62
    E,J,N,P,S  EMPTY (no value, no formula)
[125] A="Kuwait" | B="KWT" | F="Latin America and the Caribbean (UN)" | K="Nigeria" | L="NGA" | Q="Mozambique" | U="Lesotho" | AA="Pakistan" | AG="Sao Tome And Principe"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=4250111, H=2021, I=14.796, M=2063, O=1.06, R=0.36, T=120, Z=120, AE=0.54
    V:X,AB,AD  entered values: V=1157, W=1659, X=2824, AB=4.07, AD=1538  fmt [$$]#,##0
    Y  entered values: Y=2330318  fmt #,##0
    AC  =AB125*365.25   <- as written in AC125  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1486.5675
    AF  entered values: AF=0.0429  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG125,U:U,0))/1,INDEX(AC:AC,MATCH(AG125,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG125,AA:AA,0))/1,INDEX(V:V,MATCH(AG125,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG125,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH125; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1192.5
    E,G,J,N,P,S  EMPTY (no value, no formula)
[126] A="Kyrgyzstan" | B="KGZ" | F="Latvia" | G="LVA" | K="Nigeria" | L="NGA" | Q="Myanmar" | U="Nepal" | AA="Sao Tome And Principe" | AG="Senegal"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=6527742, H=2021, I=9.068, M=2064, O=1.03, R=0.27, T=121, Z=121, AE=0.62
    V:X,AB,AD  entered values: V=1155, W=1428, X=3567, AB=4, AD=2449  fmt [$$]#,##0
    Y  entered values: Y=30896590  fmt #,##0
    AC  =AB126*365.25   <- as written in AC126  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1461
    AF  entered values: AF=0.3545  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG126,U:U,0))/1,INDEX(AC:AC,MATCH(AG126,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG126,AA:AA,0))/1,INDEX(V:V,MATCH(AG126,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG126,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH126; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=993.37224
    E,J,N,P,S  EMPTY (no value, no formula)
[127] A="Laos" | B="LAO" | F="Least developed countries" | K="Nigeria" | L="NGA" | Q="Namibia" | U="Yemen" | AA="Gambia" | AG="Serbia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=7425055, H=2021, I=31.317, M=2065, O=0.99, R=0.48, T=122, Z=122, AE=0.5
    V:X,AB,AD  entered values: V=1150, W=1503, X=3688, AB=3.95, AD=836  fmt [$$]#,##0
    Y  entered values: Y=34449825  fmt #,##0
    AC  =AB127*365.25   <- as written in AC127  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1442.7375
    AF  entered values: AF=0.0798  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG127,U:U,0))/1,INDEX(AC:AC,MATCH(AG127,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG127,AA:AA,0))/1,INDEX(V:V,MATCH(AG127,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG127,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH127; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3937.1832
    E,G,J,N,P,S  EMPTY (no value, no formula)
[128] A="Latin America and the Caribbean (UN)" | F="Lebanon" | G="LBN" | K="Nigeria" | L="NGA" | Q="Nauru" | U="Bangladesh" | AA="Cameroon" | AG="Seychelles"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=656098112, H=2021, I=14.948, M=2066, O=0.96, R=0.81, T=123, Z=123, AE=0.58
    V:X,AB,AD  entered values: V=1131, W=1414, X=4964, AB=3.89, AD=1662  fmt [$$]#,##0
    Y  entered values: Y=172954319  fmt #,##0
    AC  =AB128*365.25   <- as written in AC128  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1420.8225
    AF  entered values: AF=0.2277  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG128,U:U,0))/1,INDEX(AC:AC,MATCH(AG128,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG128,AA:AA,0))/1,INDEX(V:V,MATCH(AG128,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG128,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH128; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5554.362
    E,J,N,P,S  EMPTY (no value, no formula)
[129] A="Latvia" | B="LVA" | F="Lesotho" | G="LSO" | K="Nigeria" | L="NGA" | Q="Nepal" | U="Eswatini" | AA="India" | AG="Sierra Leone"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1873926, H=2021, I=26.107, M=2067, O=0.94, R=0.29, T=124, Z=124, AE=0.63
    V:X,AB,AD  entered values: V=1097, W=2091, X=9003, AB=3.89, AD=2277  fmt [$$]#,##0
    Y  entered values: Y=1210822  fmt #,##0
    AC  =AB129*365.25   <- as written in AC129  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1420.8225
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG129,U:U,0))/1,INDEX(AC:AC,MATCH(AG129,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG129,AA:AA,0))/1,INDEX(V:V,MATCH(AG129,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG129,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH129; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=481.38624
    E,J,N,P,S,AF  EMPTY (no value, no formula)
[130] A="Lebanon" | B="LBN" | F="Less developed regions" | K="Nigeria" | L="NGA" | Q="Netherlands" | U="Laos" | AA="Guinea" | AG="Slovakia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=5592626, H=2021, I=18.363, M=2068, O=0.91, R=0.91, T=125, Z=125, AE=0.47
    V:X,AB,AD  entered values: V=1065, W=1389, X=8172, AB=3.8, AD=1174  fmt [$$]#,##0
    Y  entered values: Y=7633779  fmt #,##0
    AC  =AB130*365.25   <- as written in AC130  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1387.95
    AF  entered values: AF=0.2126  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG130,U:U,0))/1,INDEX(AC:AC,MATCH(AG130,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG130,AA:AA,0))/1,INDEX(V:V,MATCH(AG130,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG130,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH130; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10767.40608
    E,G,J,N,P,S  EMPTY (no value, no formula)
[131] A="Lesotho" | B="LSO" | F="Less developed regions, excluding China" | K="Nigeria" | L="NGA" | Q="New Zealand" | U="Solomon Islands" | AA="Mali" | AG="Slovenia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2281464, H=2021, I=21.385, M=2069, O=0.88, R=1.05, T=126, Z=126, AE=0.43
    V:X,AB,AD  entered values: V=1028, W=1333, X=2780, AB=3.78, AD=918  fmt [$$]#,##0
    Y  entered values: Y=740424  fmt #,##0
    AC  =AB131*365.25   <- as written in AC131  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1380.645
    AF  entered values: AF=0.4226  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG131,U:U,0))/1,INDEX(AC:AC,MATCH(AG131,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG131,AA:AA,0))/1,INDEX(V:V,MATCH(AG131,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG131,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH131; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=17282.985
    E,G,J,N,P,S  EMPTY (no value, no formula)
[132] A="Liberia" | B="LBR" | F="Less developed regions, excluding least developed countries" | K="Nigeria" | L="NGA" | Q="Nicaragua" | U="Côte d'Ivoire" | AA="Ghana" | AG="Solomon Islands"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=5193422, H=2021, I=15.788, M=2070, O=0.85, R=0.33, T=127, Z=127, AE=0.63
    V:X,AB,AD  entered values: V=987, W=1358, X=5443, AB=3.73, AD=2445  fmt [$$]#,##0
    Y  entered values: Y=28873034  fmt #,##0
    AC  =AB132*365.25   <- as written in AC132  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1362.3825
    AF  entered values: AF=0.107  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG132,U:U,0))/1,INDEX(AC:AC,MATCH(AG132,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG132,AA:AA,0))/1,INDEX(V:V,MATCH(AG132,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG132,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH132; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1861.2954
    E,G,J,N,P,S  EMPTY (no value, no formula)
[133] A="Libya" | B="LBY" | F="Liberia" | G="LBR" | K="Nigeria" | L="NGA" | Q="Niger" | U="Timor Leste" | AA="Sudan" | AG="South Africa"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=6735280, H=2021, I=31.287, M=2071, O=0.82, R=0.45, T=128, Z=128, AE=0.51
    V:X,AB,AD  entered values: V=970, W=1147, X=3709, AB=3.66, AD=764  fmt [$$]#,##0
    Y  entered values: Y=1360596  fmt #,##0
    AC  =AB133*365.25   <- as written in AC133  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1336.815
    AF  entered values: AF=0.1362  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG133,U:U,0))/1,INDEX(AC:AC,MATCH(AG133,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG133,AA:AA,0))/1,INDEX(V:V,MATCH(AG133,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG133,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH133; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1603.04256
    E,J,N,P,S  EMPTY (no value, no formula)
[134] A="Liechtenstein" | B="LIE" | F="Libya" | G="LBY" | K="Nigeria" | L="NGA" | Q="Nigeria" | U="Zimbabwe" | AA="Bangladesh" | AG="South Korea"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=39058, H=2021, I=17.828, M=2072, O=0.8, R=0.38, T=129, Z=129, AE=0.66
    V:X,AB,AD  entered values: V=932, W=1429, X=2961, AB=3.58, AD=2503  fmt [$$]#,##0
    Y  entered values: Y=16665409  fmt #,##0
    AC  =AB134*365.25   <- as written in AC134  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1307.595
    AF  entered values: AF=0.0662  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG134,U:U,0))/1,INDEX(AC:AC,MATCH(AG134,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG134,AA:AA,0))/1,INDEX(V:V,MATCH(AG134,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG134,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH134; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=19240.71336
    E,J,N,P,S  EMPTY (no value, no formula)
[135] A="Lithuania" | B="LTU" | F="Liechtenstein" | G="LIE" | K="Nigeria" | L="NGA" | Q="North Macedonia" | U="Ethiopia" | AA="Benin" | AG="South Sudan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2786652, H=2021, I=9.188, M=2073, O=0.78, R=0.37, T=130, Z=130, AE=0.53
    V:X,AB,AD  entered values: V=907, W=1107, X=2319, AB=3.48, AD=1428  fmt [$$]#,##0
    Y  entered values: Y=126527060  fmt #,##0
    AC  =AB135*365.25   <- as written in AC135  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1271.07
    AF  entered values: AF=0.4338  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG135,U:U,0))/1,INDEX(AC:AC,MATCH(AG135,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG135,AA:AA,0))/1,INDEX(V:V,MATCH(AG135,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG135,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH135; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=0
    E,J,N,P,S  EMPTY (no value, no formula)
[136] A="Low-income countries" | F="Lithuania" | G="LTU" | K="Nigeria" | L="NGA" | Q="Norway" | U="Sao Tome And Principe" | AA="Yemen" | AG="Spain"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=698782037, H=2021, I=9.619, M=2074, O=0.75, R=1.13, T=131, Z=131, AE=0.46
    V:X,AB,AD  entered values: V=901, W=1620, X=4145, AB=3.44, AD=691  fmt [$$]#,##0
    Y  entered values: Y=231856  fmt #,##0
    AC  =AB136*365.25   <- as written in AC136  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1256.46
    AF  entered values: AF=0.5469  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG136,U:U,0))/1,INDEX(AC:AC,MATCH(AG136,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG136,AA:AA,0))/1,INDEX(V:V,MATCH(AG136,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG136,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH136; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=19177.79412
    E,J,N,P,S  EMPTY (no value, no formula)
[137] A="Lower-middle-income countries" | F="Low-income countries" | K="Nigeria" | L="NGA" | Q="Oman" | U="Congo" | AA="Angola" | AG="Sri Lanka"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=3411037255, H=2021, I=34.67, M=2075, O=0.72, R=0.52, T=132, Z=132, AE=0.59
    V:X,AB,AD  entered values: V=892, W=1375, X=3835, AB=3.42, AD=2138  fmt [$$]#,##0
    Y  entered values: Y=6106869  fmt #,##0
    AC  =AB137*365.25   <- as written in AC137  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1249.155
    AF  entered values: AF=0.514  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG137,U:U,0))/1,INDEX(AC:AC,MATCH(AG137,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG137,AA:AA,0))/1,INDEX(V:V,MATCH(AG137,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG137,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH137; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1257.65946
    E,G,J,N,P,S  EMPTY (no value, no formula)
[138] A="Luxembourg" | B="LUX" | F="Lower-middle-income countries" | K="Nigeria" | L="NGA" | Q="Pakistan" | U="Chad" | AA="Guinea-Bissau" | AG="Sudan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=639330, H=2021, I=20.53, M=2076, O=0.69, R=0.26, T=133, Z=133, AE=0.48
    V:X,AB,AD  entered values: V=880, W=1182, X=1649, AB=3.31, AD=813  fmt [$$]#,##0
    Y  entered values: Y=18278568  fmt #,##0
    AC  =AB138*365.25   <- as written in AC138  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1208.9775
    AF  entered values: AF=0.6265  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG138,U:U,0))/1,INDEX(AC:AC,MATCH(AG138,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG138,AA:AA,0))/1,INDEX(V:V,MATCH(AG138,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG138,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH138; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=468.33336
    E,G,J,N,P,S  EMPTY (no value, no formula)
[139] A="Macao" | B="MAC" | F="Luxembourg" | G="LUX" | K="Nigeria" | L="NGA" | Q="Palau" | U="Papua New Guinea" | AA="Lesotho" | AG="Suriname"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=686616, H=2021, I=10.361, M=2077, O=0.66, R=0.8, T=134, Z=134, AE=0.51
    V:X,AB,AD  entered values: V=876, W=1162, X=4547, AB=3.24, AD=1166  fmt [$$]#,##0
    Y  entered values: Y=10329931  fmt #,##0
    AC  =AB139*365.25   <- as written in AC139  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1183.41
    AF  entered values: AF=0.285  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG139,U:U,0))/1,INDEX(AC:AC,MATCH(AG139,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG139,AA:AA,0))/1,INDEX(V:V,MATCH(AG139,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG139,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH139; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1310.7924
    E,J,N,P,S  EMPTY (no value, no formula)
[140] A="Madagascar" | B="MDG" | F="Macao" | G="MAC" | K="Nigeria" | L="NGA" | Q="Panama" | U="Kenya" | AA="Togo" | AG="Sweden"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=28915652, H=2021, I=10.114, M=2078, O=0.63, R=0.46, T=135, Z=135, AE=0.54
    V:X,AB,AD  entered values: V=874, W=1197, X=4521, AB=3.21, AD=992  fmt [$$]#,##0
    Y  entered values: Y=55100586  fmt #,##0
    AC  =AB140*365.25   <- as written in AC140  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1172.4525
    AF  entered values: AF=0.4529  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG140,U:U,0))/1,INDEX(AC:AC,MATCH(AG140,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG140,AA:AA,0))/1,INDEX(V:V,MATCH(AG140,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG140,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH140; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=36645.08508
    E,J,N,P,S  EMPTY (no value, no formula)
[141] A="Malawi" | B="MWI" | F="Madagascar" | G="MDG" | K="Nigeria" | L="NGA" | Q="Papua New Guinea" | U="Senegal" | AA="Haiti" | AG="Switzerland"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=19889742, H=2021, I=30.949, M=2079, O=0.61, R=0.66, T=136, Z=136, AE=0.54
    V:X,AB,AD  entered values: V=844, W=1137, X=3545, AB=3.2, AD=1815  fmt [$$]#,##0
    Y  entered values: Y=17763163  fmt #,##0
    AC  =AB141*365.25   <- as written in AC141  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1168.8
    AF  entered values: AF=0.2033  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG141,U:U,0))/1,INDEX(AC:AC,MATCH(AG141,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG141,AA:AA,0))/1,INDEX(V:V,MATCH(AG141,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG141,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH141; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=53955.1947
    E,J,N,P,S  EMPTY (no value, no formula)
[142] A="Malaysia" | B="MYS" | F="Malawi" | G="MWI" | K="Nigeria" | L="NGA" | Q="Paraguay" | U="Guinea" | AA="Kenya" | AG="Syria"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=33573872, H=2021, I=32.859, M=2080, O=0.58, R=0.39, T=137, Z=137, AE=0.58
    V:X,AB,AD  entered values: V=843, W=1036, X=2675, AB=3.1, AD=2007  fmt [$$]#,##0
    Y  entered values: Y=14190612  fmt #,##0
    AC  =AB142*365.25   <- as written in AC142  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1132.275
    AF  entered values: AF=0.3125  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG142,U:U,0))/1,INDEX(AC:AC,MATCH(AG142,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG142,AA:AA,0))/1,INDEX(V:V,MATCH(AG142,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG142,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH142; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J,N,P,S  EMPTY (no value, no formula)
[143] A="Maldives" | B="MDV" | F="Malaysia" | G="MYS" | K="Nigeria" | L="NGA" | Q="Peru" | U="Nigeria" | AA="Liberia" | AG="Taiwan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=521469, H=2021, I=15.24, M=2081, O=0.56, R=0.48, T=138, Z=138, AE=0.48
    V:X,AB,AD  entered values: V=825, W=1021, X=5362, AB=3.1, AD=673  fmt [$$]#,##0
    Y  entered values: Y=223804632  fmt #,##0
    AC  =AB143*365.25   <- as written in AC143  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1132.275
    AF  entered values: AF=0.4817  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG143,U:U,0))/1,INDEX(AC:AC,MATCH(AG143,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG143,AA:AA,0))/1,INDEX(V:V,MATCH(AG143,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG143,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH143; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J,N,P,S  EMPTY (no value, no formula)
[144] A="Mali" | B="MLI" | F="Maldives" | G="MDV" | K="Nigeria" | L="NGA" | Q="Philippines" | U="Uganda" | AA="Solomon Islands" | AG="Tajikistan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=21904990, H=2021, I=14.088, M=2082, O=0.54, R=0.39, T=139, Z=139, AE=0.56
    V:X,AB,AD  entered values: V=804, W=1166, X=2284, AB=3.1, AD=2337  fmt [$$]#,##0
    Y  entered values: Y=48582334  fmt #,##0
    AC  =AB144*365.25   <- as written in AC144  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1132.275
    AF  entered values: AF=0.2294  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG144,U:U,0))/1,INDEX(AC:AC,MATCH(AG144,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG144,AA:AA,0))/1,INDEX(V:V,MATCH(AG144,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG144,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH144; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=829.54746
    E,J,N,P,S  EMPTY (no value, no formula)
[145] A="Malta" | B="MLT" | F="Mali" | G="MLI" | K="Nigeria" | L="NGA" | Q="Poland" | U="South Sudan" | AA="Ethiopia" | AG="Tanzania"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=526751, H=2021, I=41.643, M=2083, O=0.51, R=0.48, T=140, Z=140, AE=0.5
    V:X,AB,AD  entered values: V=793, W=1121, X=1234, AB=3.06, AD=944  fmt [$$]#,##0
    Y  entered values: Y=11088796  fmt #,##0
    AC  =AB145*365.25   <- as written in AC145  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1117.665
    AF  entered values: AF=0.1954  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG145,U:U,0))/1,INDEX(AC:AC,MATCH(AG145,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG145,AA:AA,0))/1,INDEX(V:V,MATCH(AG145,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG145,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH145; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=594.05814
    E,J,N,P,S  EMPTY (no value, no formula)
[146] A="Marshall Islands" | B="MHL" | F="Malta" | G="MLT" | K="Nigeria" | L="NGA" | Q="Portugal" | U="Sierra Leone" | AA="Burkina Faso" | AG="Thailand"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=42074, H=2021, I=8.942, M=2084, O=0.49, R=0.68, T=141, Z=141, AE=0.45
    V:X,AB,AD  entered values: V=765, W=1004, X=1794, AB=3, AD=918  fmt [$$]#,##0
    Y  entered values: Y=8791092  fmt #,##0
    AC  =AB146*365.25   <- as written in AC146  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1095.75
    AF  entered values: AF=0.3282  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG146,U:U,0))/1,INDEX(AC:AC,MATCH(AG146,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG146,AA:AA,0))/1,INDEX(V:V,MATCH(AG146,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG146,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH146; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3417.59004
    E,J,N,P,S  EMPTY (no value, no formula)
[147] A="Martinique" | B="MTQ" | F="Marshall Islands" | G="MHL" | K="Nigeria" | L="NGA" | Q="Puerto Rico" | U="Liberia" | AA="Sierra Leone" | AG="Timor Leste"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=368799, H=2021, I=19.28, M=2085, O=0.46, R=0.91, T=142, Z=142, AE=0.48
    V:X,AB,AD  entered values: V=753, W=945, X=1491, AB=2.96, AD=516  fmt [$$]#,##0
    Y  entered values: Y=5418377  fmt #,##0
    AC  =AB147*365.25   <- as written in AC147  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1081.14
    AF  entered values: AF=0.4006  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG147,U:U,0))/1,INDEX(AC:AC,MATCH(AG147,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG147,AA:AA,0))/1,INDEX(V:V,MATCH(AG147,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG147,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH147; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J,N,P,S  EMPTY (no value, no formula)
[148] A="Mauritania" | B="MRT" | F="Martinique" | G="MTQ" | K="Nigeria" | L="NGA" | Q="Qatar" | U="Burkina Faso" | AA="Nigeria" | AG="Togo"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=4614981, H=2021, I=9.535, M=2086, O=0.43, R=0.66, T=143, Z=143, AE=0.54
    V:X,AB,AD  entered values: V=748, W=1002, X=2274, AB=2.95, AD=2085  fmt [$$]#,##0
    Y  entered values: Y=23251485  fmt #,##0
    AC  =AB148*365.25   <- as written in AC148  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1077.4875
    AF  entered values: AF=0.392  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG148,U:U,0))/1,INDEX(AC:AC,MATCH(AG148,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG148,AA:AA,0))/1,INDEX(V:V,MATCH(AG148,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG148,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH148; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=738.17604
    E,J,N,P,S  EMPTY (no value, no formula)
[149] A="Mauritius" | B="MUS" | F="Mauritania" | G="MRT" | K="Nigeria" | L="NGA" | Q="Romania" | U="Niger" | AA="Eswatini" | AG="Tonga"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=1298922, H=2021, I=33.194, M=2087, O=0.41, R=0.41, T=144, Z=144, AE=0.6
    V:X,AB,AD  entered values: V=738, W=937, X=1278, AB=2.95, AD=4215  fmt [$$]#,##0
    Y  entered values: Y=27202843  fmt #,##0
    AC  =AB149*365.25   <- as written in AC149  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1077.4875
    AF  entered values: AF=0.2753  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG149,U:U,0))/1,INDEX(AC:AC,MATCH(AG149,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG149,AA:AA,0))/1,INDEX(V:V,MATCH(AG149,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG149,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH149; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3672.24
    E,J,N,P,S  EMPTY (no value, no formula)
[150] A="Mayotte" | B="MYT" | F="Mauritius" | G="MUS" | K="Nigeria" | L="NGA" | Q="Russia" | U="Turkmenistan" | AA="Chad" | AG="Trinidad And Tobago"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=316022, H=2021, I=10.343, M=2088, O=0.39, R=0.37, T=145, Z=145, AE=0.39
    V:X,AB,AD  entered values: V=706, W=963, X=15206, AB=2.88, AD=696  fmt [$$]#,##0
    Y  entered values: Y=6516100  fmt #,##0
    AC  =AB150*365.25   <- as written in AC150  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1051.92
    AF  entered values: AF=0.4104  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG150,U:U,0))/1,INDEX(AC:AC,MATCH(AG150,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG150,AA:AA,0))/1,INDEX(V:V,MATCH(AG150,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG150,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH150; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4040.36262
    E,J,N,P,S  EMPTY (no value, no formula)
[151] A="Mexico" | B="MEX" | F="Mayotte" | G="MYT" | K="Nigeria" | L="NGA" | Q="Rwanda" | U="Tanzania" | AA="Zimbabwe" | AG="Tunisia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=126705136, H=2021, I=33.71, M=2089, O=0.36, R=0.33, T=146, Z=146, AE=0.59
    V:X,AB,AD  entered values: V=702, W=992, X=2770, AB=2.65, AD=1737  fmt [$$]#,##0
    Y  entered values: Y=67438106  fmt #,##0
    AC  =AB151*365.25   <- as written in AC151  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=967.9125
    AF  entered values: AF=0.3953  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG151,U:U,0))/1,INDEX(AC:AC,MATCH(AG151,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG151,AA:AA,0))/1,INDEX(V:V,MATCH(AG151,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG151,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH151; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2503.90824
    E,J,N,P,S  EMPTY (no value, no formula)
[152] A="Micronesia (country)" | B="FSM" | F="Mexico" | G="MEX" | K="Nigeria" | L="NGA" | Q="Saint Kitts and Nevis" | U="Benin" | AA="Papua New Guinea" | AG="Turkey"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=113143, H=2021, I=14.857, M=2090, O=0.34, R=0.62, T=147, Z=147, AE=0.56
    V:X,AB,AD  entered values: V=699, W=989, X=3432, AB=2.62, AD=2916  fmt [$$]#,##0
    Y  entered values: Y=13712828  fmt #,##0
    AC  =AB152*365.25   <- as written in AC152  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=956.955
    AF  entered values: AF=0.2618  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG152,U:U,0))/1,INDEX(AC:AC,MATCH(AG152,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG152,AA:AA,0))/1,INDEX(V:V,MATCH(AG152,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG152,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH152; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3418.98876
    E,J,N,P,S  EMPTY (no value, no formula)
[153] A="Moldova" | B="MDA" | F="Micronesia (country)" | G="FSM" | K="Nigeria" | L="NGA" | Q="Saint Lucia" | U="Mali" | AA="Uganda" | AG="Turkmenistan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=3061509, H=2021, I=20.777, M=2091, O=0.32, R=0.66, T=148, Z=148, AE=0.53
    V:X,AB,AD  entered values: V=689, W=861, X=2424, AB=2.47, AD=858  fmt [$$]#,##0
    Y  entered values: Y=23293698  fmt #,##0
    AC  =AB153*365.25   <- as written in AC153  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=902.1675
    AF  entered values: AF=0.3802  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG153,U:U,0))/1,INDEX(AC:AC,MATCH(AG153,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG153,AA:AA,0))/1,INDEX(V:V,MATCH(AG153,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG153,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH153; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=727.7856
    E,J,N,P,S  EMPTY (no value, no formula)
[154] A="Monaco" | B="MCO" | F="Moldova" | G="MDA" | K="Nigeria" | L="NGA" | Q="Saint Vincent and the Grenadines" | U="Togo" | AA="Turkmenistan" | AG="Tuvalu"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=36713, H=2021, I=12.432, M=2092, O=0.3, R=0.58, T=149, Z=149, AE=0.75
    V:X,AB  entered values: V=683, W=964, X=1667, AB=2.4  fmt [$$]#,##0
    Y  entered values: Y=9053799  fmt #,##0
    AC  =AB154*365.25   <- as written in AC154  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=876.6
    AF  entered values: AF=0.0175  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG154,U:U,0))/1,INDEX(AC:AC,MATCH(AG154,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG154,AA:AA,0))/1,INDEX(V:V,MATCH(AG154,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG154,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH154; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4365.92
    E,J,N,P,S,AD  EMPTY (no value, no formula)
[155] A="Mongolia" | B="MNG" | F="Monaco" | G="MCO" | K="Nigeria" | L="NGA" | Q="Samoa" | U="Angola" | AA="Tanzania" | AG="Uganda"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=3347782, H=2021, I=8.805, M=2093, O=0.28, R=0.63, T=150, Z=150, AE=0.55
    V:X,AB,AD  entered values: V=665, W=1066, X=6965, AB=2.33, AD=1136  fmt [$$]#,##0
    Y  entered values: Y=36684202  fmt #,##0
    AC  =AB155*365.25   <- as written in AC155  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=851.0325
    AF  entered values: AF=0.4772  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG155,U:U,0))/1,INDEX(AC:AC,MATCH(AG155,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG155,AA:AA,0))/1,INDEX(V:V,MATCH(AG155,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG155,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH155; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=607.15224
    E,J,N,P,S  EMPTY (no value, no formula)
[156] A="Montenegro" | B="MNE" | F="Mongolia" | G="MNG" | K="Nigeria" | L="NGA" | Q="San Marino" | U="Rwanda" | AA="Niger" | AG="Ukraine"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=627856, H=2021, I=21.413, M=2094, O=0.26, R=0.76, T=151, Z=151, AE=0.4
    V:X,AB,AD  entered values: V=621, W=925, X=2325, AB=2.13, AD=595  fmt [$$]#,##0
    Y  entered values: Y=14094683  fmt #,##0
    AC  =AB156*365.25   <- as written in AC156  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=777.9825
    AF  entered values: AF=0.3929  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG156,U:U,0))/1,INDEX(AC:AC,MATCH(AG156,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG156,AA:AA,0))/1,INDEX(V:V,MATCH(AG156,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG156,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH156; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3060.8568
    E,J,N,P,S  EMPTY (no value, no formula)
[157] A="Montserrat" | B="MSR" | F="Montenegro" | G="MNE" | K="Nigeria" | L="NGA" | Q="Sao Tome and Principe" | U="Uzbekistan" | AA="Rwanda" | AG="United Arab Emirates"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=4438, H=2021, I=11.093, M=2095, O=0.24, R=0.53, T=152, Z=152, AE=0.53
    V:X,AB,AD  entered values: V=591, W=752, X=7308, AB=2.07, AD=834  fmt [$$]#,##0
    Y  entered values: Y=35163944  fmt #,##0
    AC  =AB157*365.25   <- as written in AC157  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=756.0675
    AF  entered values: AF=0.4897  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG157,U:U,0))/1,INDEX(AC:AC,MATCH(AG157,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG157,AA:AA,0))/1,INDEX(V:V,MATCH(AG157,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG157,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH157; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=27946.89864
    E,J,N,P,S  EMPTY (no value, no formula)
[158] A="Morocco" | B="MAR" | F="Montserrat" | G="MSR" | K="Nigeria" | L="NGA" | Q="Saudi Arabia" | U="Zambia" | AA="Burundi" | AG="United Kingdom"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=37076588, H=2021, I=9.079, M=2096, O=0.22, R=0.48, T=153, Z=153, AE=0.43
    V:X,AB,AD  entered values: V=545, W=1045, X=3624, AB=1.7, AD=237  fmt [$$]#,##0
    Y  entered values: Y=20569737  fmt #,##0
    AC  =AB158*365.25   <- as written in AC158  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=620.925
    AF  entered values: AF=0.7953  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG158,U:U,0))/1,INDEX(AC:AC,MATCH(AG158,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG158,AA:AA,0))/1,INDEX(V:V,MATCH(AG158,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG158,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH158; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=29355.57
    E,J,N,P,S  EMPTY (no value, no formula)
[159] A="Mozambique" | B="MOZ" | F="More developed regions" | K="Nigeria" | L="NGA" | Q="Senegal" | U="Mozambique" | AA="Central African Republic" | AG="United States of America"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=32077074, H=2021, I=9.537, M=2097, O=0.2, R=0.43, T=154, Z=154, AE=0.4
    V:X,AB,AD  entered values: V=529, W=947, X=1338, AB=1.68, AD=511  fmt [$$]#,##0
    Y  entered values: Y=33897354  fmt #,##0
    AC  =AB159*365.25   <- as written in AC159  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=613.62
    AF  entered values: AF=0.7076  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG159,U:U,0))/1,INDEX(AC:AC,MATCH(AG159,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG159,AA:AA,0))/1,INDEX(V:V,MATCH(AG159,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG159,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH159; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=42171.888
    E,G,J,N,P,S  EMPTY (no value, no formula)
[160] A="Myanmar" | B="MMR" | F="Morocco" | G="MAR" | K="Nigeria" | L="NGA" | Q="Serbia" | U="Central African Republic" | AA="Mozambique" | AG="Uruguay"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=53798088, H=2021, I=17.545, M=2098, O=0.18, R=0.43, T=155, Z=155, AE=0.45
    V:X,AB,AD  entered values: V=491, W=891, X=986, AB=1.6, AD=500  fmt [$$]#,##0
    Y  entered values: Y=5742315  fmt #,##0
    AC  =AB160*365.25   <- as written in AC160  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=584.4
    AF  entered values: AF=0.6229  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG160,U:U,0))/1,INDEX(AC:AC,MATCH(AG160,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG160,AA:AA,0))/1,INDEX(V:V,MATCH(AG160,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG160,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH160; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10346.29884
    E,J,N,P,S  EMPTY (no value, no formula)
[161] A="Namibia" | B="NAM" | F="Mozambique" | G="MOZ" | K="Nigeria" | L="NGA" | Q="Seychelles" | U="Guinea Bissau" | AA="Zambia" | AG="Uzbekistan"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=2530150, H=2021, I=36.598, M=2099, O=0.16, R=0.46, T=156, Z=156, AE=0.57
    V:X,AB,AD  entered values: V=486, W=797, X=2077, AB=1.57, AD=1121  fmt [$$]#,##0
    Y  entered values: Y=2150842  fmt #,##0
    AC  =AB161*365.25   <- as written in AC161  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=573.4425
    AF  entered values: AF=0.5852  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG161,U:U,0))/1,INDEX(AC:AC,MATCH(AG161,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG161,AA:AA,0))/1,INDEX(V:V,MATCH(AG161,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG161,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH161; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=245.77938
    E,J,N,P,S  EMPTY (no value, no formula)
[162] A="Nauru" | B="NRU" | F="Myanmar" | G="MMR" | K="Nigeria" | L="NGA" | Q="Sierra Leone" | U="Malawi" | AA="Malawi" | AG="Vanuatu"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=12533, H=2021, I=17.103, M=2100, O=0.14, R=0.27, T=157, Z=157, AE=0.51
    V:X,AB,AD  entered values: V=484, W=733, X=1106, AB=1.53, AD=643  fmt [$$]#,##0
    Y  entered values: Y=20931751  fmt #,##0
    AC  =AB162*365.25   <- as written in AC162  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=558.8325
    AF  entered values: AF=0.6755  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG162,U:U,0))/1,INDEX(AC:AC,MATCH(AG162,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG162,AA:AA,0))/1,INDEX(V:V,MATCH(AG162,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG162,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH162; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2958.98652
    E,J,N,P,S  EMPTY (no value, no formula)
[163] A="Nepal" | B="NPL" | F="Namibia" | G="NAM" | K="Sierra Leone" | L="SLE" | Q="Singapore" | U="Burundi" | AA="Somalia" | AG="Venezuela"
    C:D,H:I,M,O,R,T,Z  entered values: C=2021, D=30034988, H=2021, I=27.439, M=2022, O=2.14, R=0.62, T=158, Z=158
    V:X,AB,AD  entered values: V=475, W=640, X=784, AB=1.52, AD=446  fmt [$$]#,##0
    Y  entered values: Y=13238559  fmt #,##0
    AC  =AB163*365.25   <- as written in AC163  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=555.18
    AF  entered values: AF=0.6866  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG163,U:U,0))/1,INDEX(AC:AC,MATCH(AG163,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG163,AA:AA,0))/1,INDEX(V:V,MATCH(AG163,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG163,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH163; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J,N,P,S,AE  EMPTY (no value, no formula)
[164] A="Netherlands" | B="NLD" | F="Nauru" | G="NRU" | K="Sierra Leone" | L="SLE" | Q="Sint Maarten (Dutch part)" | U="Madagascar" | AA="South Sudan" | AG="Vietnam"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=17501696, H=2021, I=27.56, M=2023, O=2.12, R=0.81, T=159, Z=159, AE=0.39
    V:X,AB  entered values: V=398, W=567, X=1719, AB=1.52  fmt [$$]#,##0
    Y  entered values: Y=30325732  fmt #,##0
    AC  =AB164*365.25   <- as written in AC164  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=555.18
    AF  entered values: AF=0.8071  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG164,U:U,0))/1,INDEX(AC:AC,MATCH(AG164,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG164,AA:AA,0))/1,INDEX(V:V,MATCH(AG164,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG164,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH164; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2230.27968
    E,J,N,P,S,AD  EMPTY (no value, no formula)
[165] A="New Caledonia" | B="NCL" | F="Nepal" | G="NPL" | K="Sierra Leone" | L="SLE" | Q="Slovakia" | U="Democratic Republic of the Congo" | AA="Democratic Republic of the Congo" | AG="Yemen"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=287809, H=2021, I=20.402, M=2024, O=2.09, R=0.64, T=160, Z=160, AE=0.48
    V:X,AB,AD  entered values: V=395, W=548, X=1146, AB=1.46, AD=584  fmt [$$]#,##0
    Y  entered values: Y=102262808  fmt #,##0
    AC  =AB165*365.25   <- as written in AC165  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=533.265
    AF  entered values: AF=0.7099  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG165,U:U,0))/1,INDEX(AC:AC,MATCH(AG165,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG165,AA:AA,0))/1,INDEX(V:V,MATCH(AG165,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG165,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH165; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J,N,P,S  EMPTY (no value, no formula)
[166] A="New Zealand" | B="NZL" | F="Netherlands" | G="NLD" | K="Sierra Leone" | L="SLE" | Q="Slovenia" | U="India" | AA="Uzbekistan" | AG="Zambia"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=5129730, H=2021, I=10.316, M=2025, O=2.04, R=0.67, T=161, Z=161, AE=0.73
    W:X,AB,AD  entered values: W=1314, X=6996, AB=1.23, AD=1983  fmt [$$]#,##0
    Y  entered values: Y=1428627663  fmt #,##0
    AC  =AB166*365.25   <- as written in AC166  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=449.2575
    AF  entered values: AF=0.1068  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG166,U:U,0))/1,INDEX(AC:AC,MATCH(AG166,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG166,AA:AA,0))/1,INDEX(V:V,MATCH(AG166,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG166,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH166; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=356.08128
    E,J,N,P,S,V  EMPTY (no value, no formula)
[167] A="Nicaragua" | B="NIC" | F="New Caledonia" | G="NCL" | K="Sierra Leone" | L="SLE" | Q="Solomon Islands" | U="China" | AA="Madagascar" | AG="Zimbabwe"
    C:D,H:I,M,O,R,T,Z,AE  entered values: C=2021, D=6850546, H=2021, I=14.417, M=2026, O=2.01, R=0.87, T=162, Z=162, AE=0.5
    W:X,AB,AD  entered values: W=4246, X=16829, AB=1.12, AD=515  fmt [$$]#,##0
    Y  entered values: Y=1425671352  fmt #,##0
    AC  =AB167*365.25   <- as written in AC167  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=409.08
    AF  entered values: AF=0.7655  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG167,U:U,0))/1,INDEX(AC:AC,MATCH(AG167,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG167,AA:AA,0))/1,INDEX(V:V,MATCH(AG167,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG167,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH167; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1438.4748
    E,J,N,P,S,V  EMPTY (no value, no formula)
[168] A="Niger" | B="NER" | F="New Zealand" | G="NZL" | K="Sierra Leone" | L="SLE" | Q="Somalia"
    C:D,H:I,M,O,R  entered values: C=2021, D=25252722, H=2021, I=12.436, M=2027, O=1.97, R=0.36
    E,J,N,P  EMPTY (no value, no formula)
[169] A="Nigeria" | B="NGA" | F="Nicaragua" | G="NIC" | K="Sierra Leone" | L="SLE" | Q="South Africa"
    C:D,H:I,M,O,R  entered values: C=2021, D=213401328, H=2021, I=20.507, M=2028, O=1.93, R=0.48
    E,J,N,P  EMPTY (no value, no formula)
[170] A="Niue" | B="NIU" | F="Niger" | G="NER" | K="Sierra Leone" | L="SLE" | Q="South Korea"
    C:D,H:I,M,O,R  entered values: C=2021, D=1957, H=2021, I=45.293, M=2029, O=1.9, R=0.74
    E,J,N,P  EMPTY (no value, no formula)
[171] A="North America" | F="Nigeria" | G="NGA" | K="Sierra Leone" | L="SLE" | Q="South Sudan"
    C:D,H:I,M,O  entered values: C=2021, D=597123384, H=2021, I=37.117, M=2030, O=1.86
    E,J,N  EMPTY (no value, no formula)
[172] A="North Korea" | B="PRK" | F="Niue" | G="NIU" | K="Sierra Leone" | L="SLE" | Q="Spain"
    C:D,H:I,M,O,R  entered values: C=2021, D=25971910, H=2021, I=13.96, M=2031, O=1.82, R=0.74
    E,J,N,P  EMPTY (no value, no formula)
[173] A="North Macedonia" | B="MKD" | F="North Korea" | G="PRK" | K="Sierra Leone" | L="SLE" | Q="Sri Lanka"
    C:D,H:I,M,O,R  entered values: C=2021, D=2103329, H=2021, I=13.24, M=2032, O=1.78, R=0.27
    E,J,N,P  EMPTY (no value, no formula)
[174] A="Northern America (UN)" | F="North Macedonia" | G="MKD" | K="Sierra Leone" | L="SLE" | Q="Sudan"
    C:D,H:I,M,O,R  entered values: C=2021, D=375278944, H=2021, I=9.562, M=2033, O=1.75, R=0.18
    E,J,N,P  EMPTY (no value, no formula)
[175] A="Northern Mariana Islands" | B="MNP" | F="Northern America (UN)" | K="Sierra Leone" | L="SLE" | Q="Suriname"
    C:D,H:I,M,O,R  entered values: C=2021, D=49503, H=2021, I=10.93, M=2034, O=1.71, R=0.3
    E,G,J,N,P  EMPTY (no value, no formula)
[176] A="Norway" | B="NOR" | F="Northern Mariana Islands" | G="MNP" | K="Sierra Leone" | L="SLE" | Q="Sweden"
    C:D,H:I,M,O,R  entered values: C=2021, D=5403021, H=2021, I=12.236, M=2035, O=1.67, R=1.02
    E,J,N,P  EMPTY (no value, no formula)
[177] A="Oceania" | F="Norway" | G="NOR" | K="Sierra Leone" | L="SLE" | Q="Switzerland"
    C:D,H:I,M,O,R  entered values: C=2021, D=44492065, H=2021, I=9.979, M=2036, O=1.63, R=1.21
    E,J,N,P  EMPTY (no value, no formula)
[178] A="Oceania (UN)" | F="Oceania (UN)" | K="Sierra Leone" | L="SLE" | Q="Tajikistan"
    C:D,H:I,M,O,R  entered values: C=2021, D=44491724, H=2021, I=15.601, M=2037, O=1.59, R=0.21
    E,G,J,N,P  EMPTY (no value, no formula)
[179] A="Oman" | B="OMN" | F="Oman" | G="OMN" | K="Sierra Leone" | L="SLE" | Q="Tanzania"
    C:D,H:I,M,O,R  entered values: C=2021, D=4520474, H=2021, I=18.419, M=2038, O=1.55, R=0.39
    E,J,N,P  EMPTY (no value, no formula)
[180] A="Pakistan" | B="PAK" | F="Pakistan" | G="PAK" | K="Sierra Leone" | L="SLE" | Q="Thailand"
    C:D,H:I,M,O,R  entered values: C=2021, D=231402112, H=2021, I=27.519, M=2039, O=1.51, R=0.38
    E,J,N,P  EMPTY (no value, no formula)
[181] A="Palau" | B="PLW" | F="Palau" | G="PLW" | K="Sierra Leone" | L="SLE" | Q="Togo"
    C:D,H:I,M,O,R  entered values: C=2021, D=18050, H=2021, I=15.158, M=2040, O=1.47, R=0.42
    E,J,N,P  EMPTY (no value, no formula)
[182] A="Palestine" | B="PSE" | F="Palestine" | G="PSE" | K="Sierra Leone" | L="SLE" | Q="Tonga"
    C:D,H:I,M,O,R  entered values: C=2021, D=5133393, H=2021, I=28.236, M=2041, O=1.44, R=0.66
    E,J,N,P  EMPTY (no value, no formula)
[183] A="Panama" | B="PAN" | F="Panama" | G="PAN" | K="Sierra Leone" | L="SLE" | Q="Trinidad and Tobago"
    C:D,H:I,M,O,R  entered values: C=2021, D=4351264, H=2021, I=17.692, M=2042, O=1.4, R=0.63
    E,J,N,P  EMPTY (no value, no formula)
[184] A="Papua New Guinea" | B="PNG" | F="Papua New Guinea" | G="PNG" | K="Sierra Leone" | L="SLE" | Q="Tunisia"
    C:D,H:I,M,O,R  entered values: C=2021, D=9949438, H=2021, I=25.514, M=2043, O=1.36, R=0.34
    E,J,N,P  EMPTY (no value, no formula)
[185] A="Paraguay" | B="PRY" | F="Paraguay" | G="PRY" | K="Sierra Leone" | L="SLE" | Q="Turkey"
    C:D,H:I,M,O,R  entered values: C=2021, D=6703802, H=2021, I=20.627, M=2044, O=1.33, R=0.31
    E,J,N,P  EMPTY (no value, no formula)
[186] A="Peru" | B="PER" | F="Peru" | G="PER" | K="Sierra Leone" | L="SLE" | Q="Turkmenistan"
    C:D,H:I,M,O,R  entered values: C=2021, D=33715464, H=2021, I=17.622, M=2045, O=1.3, R=0.47
    E,J,N,P  EMPTY (no value, no formula)
[187] A="Philippines" | B="PHL" | F="Philippines" | G="PHL" | K="Sierra Leone" | L="SLE" | Q="Turks and Caicos Islands"
    C:D,H:I,M,O,R  entered values: C=2021, D=113880336, H=2021, I=21.813, M=2046, O=1.27, R=1.03
    E,J,N,P  EMPTY (no value, no formula)
[188] A="Poland" | B="POL" | F="Poland" | G="POL" | K="Sierra Leone" | L="SLE" | Q="Tuvalu"
    C:D,H:I,M,O,R  entered values: C=2021, D=38307724, H=2021, I=9.488, M=2047, O=1.24, R=1.04
    E,J,N,P  EMPTY (no value, no formula)
[189] A="Portugal" | B="PRT" | F="Portugal" | G="PRT" | K="Sierra Leone" | L="SLE" | Q="Uganda"
    C:D,H:I,M,O,R  entered values: C=2021, D=10290109, H=2021, I=7.833, M=2048, O=1.2, R=0.36
    E,J,N,P  EMPTY (no value, no formula)
[190] A="Puerto Rico" | B="PRI" | F="Puerto Rico" | G="PRI" | K="Sierra Leone" | L="SLE" | Q="Ukraine"
    C:D,H:I,M,O,R  entered values: C=2021, D=3256030, H=2021, I=8.144, M=2049, O=1.16, R=0.34
    E,J,N,P  EMPTY (no value, no formula)
[191] A="Qatar" | B="QAT" | F="Qatar" | G="QAT" | K="Sierra Leone" | L="SLE" | Q="United Arab Emirates"
    C:D,H:I,M,O,R  entered values: C=2021, D=2688239, H=2021, I=9.816, M=2050, O=1.13, R=0.58
    E,J,N,P  EMPTY (no value, no formula)
[192] A="Reunion" | B="REU" | F="Reunion" | G="REU" | K="Sierra Leone" | L="SLE" | Q="United Kingdom"
    C:D,H:I,M,O,R  entered values: C=2021, D=966132, H=2021, I=14.562, M=2051, O=1.1, R=0.95
    E,J,N,P  EMPTY (no value, no formula)
[193] A="Romania" | B="ROU" | F="Romania" | G="ROU" | K="Sierra Leone" | L="SLE" | Q="United States of America"
    C:D,H:I,M,O,R  entered values: C=2021, D=19328558, H=2021, I=10.105, M=2052, O=1.07, R=1
    E,J,N,P  EMPTY (no value, no formula)
[194] A="Russia" | B="RUS" | F="Russia" | G="RUS" | K="Sierra Leone" | L="SLE" | Q="Uruguay"
    C:D,H:I,M,O,R  entered values: C=2021, D=145102752, H=2021, I=9.643, M=2053, O=1.04, R=0.69
    E,J,N,P  EMPTY (no value, no formula)
[195] A="Rwanda" | B="RWA" | F="Rwanda" | G="RWA" | K="Sierra Leone" | L="SLE" | Q="Uzbekistan"
    C:D,H:I,M,O,R  entered values: C=2021, D=13461891, H=2021, I=29.976, M=2054, O=1, R=0.23
    E,J,N,P  EMPTY (no value, no formula)
[196] A="Saint Barthelemy" | B="BLM" | F="Saint Barthelemy" | G="BLM" | K="Sierra Leone" | L="SLE" | Q="Vanuatu"
    C:D,H:I,M,O,R  entered values: C=2021, D=10888, H=2021, I=8.161, M=2055, O=0.98, R=0.98
    E,J,N,P  EMPTY (no value, no formula)
[197] A="Saint Helena" | B="SHN" | F="Saint Helena" | G="SHN" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=5428, H=2021, I=7.659, M=2056, O=0.95
    E,J,N  EMPTY (no value, no formula)
[198] A="Saint Kitts and Nevis" | B="KNA" | F="Saint Kitts and Nevis" | G="KNA" | K="Sierra Leone" | L="SLE" | Q="Vietnam"
    C:D,H:I,M,O,R  entered values: C=2021, D=47631, H=2021, I=12.125, M=2057, O=0.92, R=0.32
    E,J,N,P  EMPTY (no value, no formula)
[199] A="Saint Lucia" | B="LCA" | F="Saint Lucia" | G="LCA" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=179663, H=2021, I=11.49, M=2058, O=0.89
    E,J,N  EMPTY (no value, no formula)
[200] A="Saint Martin (French part)" | B="MAF" | F="Saint Martin (French part)" | G="MAF" | K="Sierra Leone" | L="SLE" | Q="Zambia"
    C:D,H:I,M,O,R  entered values: C=2021, D=31964, H=2021, I=15.053, M=2059, O=0.85, R=0.32
    E,J,N,P  EMPTY (no value, no formula)
[201] A="Saint Pierre and Miquelon" | B="SPM" | F="Saint Pierre and Miquelon" | G="SPM" | K="Sierra Leone" | L="SLE" | Q="Zimbabwe"
    C:D,H:I,M,O,R  entered values: C=2021, D=5905, H=2021, I=7.577, M=2060, O=0.82, R=0.76
    E,J,N,P  EMPTY (no value, no formula)
[202] A="Saint Vincent and the Grenadines" | B="VCT" | F="Saint Vincent and the Grenadines" | G="VCT" | K="Sierra Leone" | L="SLE" | Q="West Bank and Gaza"
    C:D,H:I,M,O,R  entered values: C=2021, D=104340, H=2021, I=12.901, M=2061, O=0.79, R=0.59
    E,J,N,P  EMPTY (no value, no formula)
[203] A="Samoa" | B="WSM" | F="Samoa" | G="WSM" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=218781, H=2021, I=27.254, M=2062, O=0.75
    E,J,N  EMPTY (no value, no formula)
[204] A="San Marino" | B="SMR" | F="San Marino" | G="SMR" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=33772, H=2021, I=5.987, M=2063, O=0.73
    E,J,N  EMPTY (no value, no formula)
[205] A="Sao Tome and Principe" | B="STP" | F="Sao Tome and Principe" | G="STP" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=223118, H=2021, I=28.263, M=2064, O=0.69
    E,J,N  EMPTY (no value, no formula)
[206] A="Saudi Arabia" | B="SAU" | F="Saudi Arabia" | G="SAU" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=35950396, H=2021, I=17.473, M=2065, O=0.67
    E,J,N  EMPTY (no value, no formula)
[207] A="Senegal" | B="SEN" | F="Senegal" | G="SEN" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=16876726, H=2021, I=32.573, M=2066, O=0.64
    E,J,N  EMPTY (no value, no formula)
[208] A="Serbia" | B="SRB" | F="Serbia" | G="SRB" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=7296771, H=2021, I=9.266, M=2067, O=0.61
    E,J,N  EMPTY (no value, no formula)
[209] A="Seychelles" | B="SYC" | F="Seychelles" | G="SYC" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=106486, H=2021, I=15.433, M=2068, O=0.59
    E,J,N  EMPTY (no value, no formula)
[210] A="Sierra Leone" | B="SLE" | F="Sierra Leone" | G="SLE" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=8420642, H=2021, I=31.36, M=2069, O=0.56
    E,J,N  EMPTY (no value, no formula)
[211] A="Singapore" | B="SGP" | F="Singapore" | G="SGP" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=5941063, H=2021, I=7.117, M=2070, O=0.53
    E,J,N  EMPTY (no value, no formula)
[212] A="Sint Maarten (Dutch part)" | B="SXM" | F="Sint Maarten (Dutch part)" | G="SXM" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=44061, H=2021, I=7.655, M=2071, O=0.51
    E,J,N  EMPTY (no value, no formula)
[213] A="Slovakia" | B="SVK" | F="Slovakia" | G="SVK" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=5447621, H=2021, I=9.979, M=2072, O=0.48
    E,J,N  EMPTY (no value, no formula)
[214] A="Slovenia" | B="SVN" | F="Slovenia" | G="SVN" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=2119408, H=2021, I=9.044, M=2073, O=0.46
    E,J,N  EMPTY (no value, no formula)
[215] A="Solomon Islands" | B="SLB" | F="Small island developing states (SIDS)" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=707855, H=2021, I=17.179, M=2074, O=0.43
    E,G,J,N  EMPTY (no value, no formula)
[216] A="Somalia" | B="SOM" | F="Solomon Islands" | G="SLB" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=17065588, H=2021, I=29.785, M=2075, O=0.4
    E,J,N  EMPTY (no value, no formula)
[217] A="South Africa" | B="ZAF" | F="Somalia" | G="SOM" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=59392256, H=2021, I=43.561, M=2076, O=0.38
    E,J,N  EMPTY (no value, no formula)
[218] A="South America" | F="South Africa" | G="ZAF" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=434254167, H=2021, I=19.821, M=2077, O=0.35
    E,J,N  EMPTY (no value, no formula)
[219] A="South Korea" | B="KOR" | F="South Korea" | G="KOR" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=51830136, H=2021, I=5.579, M=2078, O=0.32
    E,J,N  EMPTY (no value, no formula)
[220] A="South Sudan" | B="SSD" | F="South Sudan" | G="SSD" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=10748278, H=2021, I=29.107, M=2079, O=0.3
    E,J,N  EMPTY (no value, no formula)
[221] A="Spain" | B="ESP" | F="Spain" | G="ESP" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=47486932, H=2021, I=7.553, M=2080, O=0.27
    E,J,N  EMPTY (no value, no formula)
[222] A="Sri Lanka" | B="LKA" | F="Sri Lanka" | G="LKA" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=21773438, H=2021, I=14.019, M=2081, O=0.26
    E,J,N  EMPTY (no value, no formula)
[223] A="Sudan" | B="SDN" | F="Sudan" | G="SDN" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=45657204, H=2021, I=33.596, M=2082, O=0.23
    E,J,N  EMPTY (no value, no formula)
[224] A="Suriname" | B="SUR" | F="Suriname" | G="SUR" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=612989, H=2021, I=18.154, M=2083, O=0.21
    E,J,N  EMPTY (no value, no formula)
[225] A="Sweden" | B="SWE" | F="Sweden" | G="SWE" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=10467095, H=2021, I=10.868, M=2084, O=0.19
    E,J,N  EMPTY (no value, no formula)
[226] A="Switzerland" | B="CHE" | F="Switzerland" | G="CHE" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=8691409, H=2021, I=10.033, M=2085, O=0.17
    E,J,N  EMPTY (no value, no formula)
[227] A="Syria" | B="SYR" | F="Syria" | G="SYR" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=21324366, H=2021, I=20.111, M=2086, O=0.15
    E,J,N  EMPTY (no value, no formula)
[228] A="Taiwan" | B="TWN" | F="Taiwan" | G="TWN" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=23859904, H=2021, I=7.795, M=2087, O=0.13
    E,J,N  EMPTY (no value, no formula)
[229] A="Tajikistan" | B="TJK" | F="Tajikistan" | G="TJK" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=9750078, H=2021, I=26.749, M=2088, O=0.11
    E,J,N  EMPTY (no value, no formula)
[230] A="Tanzania" | B="TZA" | F="Tanzania" | G="TZA" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=63588332, H=2021, I=36.21, M=2089, O=0.09
    E,J,N  EMPTY (no value, no formula)
[231] A="Thailand" | B="THA" | F="Thailand" | G="THA" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=71601104, H=2021, I=8.999, M=2090, O=0.08
    E,J,N  EMPTY (no value, no formula)
[232] A="Togo" | B="TGO" | F="Togo" | G="TGO" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=8644829, H=2021, I=31.856, M=2091, O=0.06
    E,J,N  EMPTY (no value, no formula)
[233] A="Tokelau" | B="TKL" | F="Tokelau" | G="TKL" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=1869, H=2021, I=18.707, M=2092, O=0.04
    E,J,N  EMPTY (no value, no formula)
[234] A="Tonga" | B="TON" | F="Tonga" | G="TON" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=106034, H=2021, I=23.045, M=2093, O=0.02
    E,J,N  EMPTY (no value, no formula)
[235] A="Trinidad and Tobago" | B="TTO" | F="Trinidad and Tobago" | G="TTO" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=1525671, H=2021, I=11.687, M=2094, O=0
    E,J,N  EMPTY (no value, no formula)
[236] A="Tunisia" | B="TUN" | F="Tunisia" | G="TUN" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=12262949, H=2021, I=16.093, M=2095, O=-0.01
    E,J,N  EMPTY (no value, no formula)
[237] A="Turkey" | B="TUR" | F="Turkey" | G="TUR" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=84775408, H=2021, I=14.678, M=2096, O=-0.02
    E,J,N  EMPTY (no value, no formula)
[238] A="Turkmenistan" | B="TKM" | F="Turkmenistan" | G="TKM" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=6341850, H=2021, I=21.592, M=2097, O=-0.04
    E,J,N  EMPTY (no value, no formula)
[239] A="Turks and Caicos Islands" | B="TCA" | F="Turks and Caicos Islands" | G="TCA" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=45141, H=2021, I=12.476, M=2098, O=-0.05
    E,J,N  EMPTY (no value, no formula)
[240] A="Tuvalu" | B="TUV" | F="Tuvalu" | G="TUV" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=11229, H=2021, I=23.484, M=2099, O=-0.07
    E,J,N  EMPTY (no value, no formula)
[241] A="Uganda" | B="UGA" | F="Uganda" | G="UGA" | K="Sierra Leone" | L="SLE"
    C:D,H:I,M,O  entered values: C=2021, D=45853780, H=2021, I=36.795, M=2100, O=-0.08
    E,J,N  EMPTY (no value, no formula)
[242] A="Ukraine" | B="UKR" | F="Ukraine" | G="UKR"
    C:D,H:I  entered values: C=2021, D=43531424, H=2021, I=7.721
    E  EMPTY (no value, no formula)
[243] A="United Arab Emirates" | B="ARE" | F="United Arab Emirates" | G="ARE"
    C:D,H:I  entered values: C=2021, D=9365149, H=2021, I=10.307
    E  EMPTY (no value, no formula)
[244] A="United Kingdom" | B="GBR" | F="United Kingdom" | G="GBR"
    C:D,H:I  entered values: C=2021, D=67281040, H=2021, I=10.081
    E  EMPTY (no value, no formula)
[245] A="United States" | B="USA" | F="United States" | G="USA"
    C:D,H:I  entered values: C=2021, D=336997632, H=2021, I=11.056
    E  EMPTY (no value, no formula)
[246] A="United States Virgin Islands" | B="VIR" | F="United States Virgin Islands" | G="VIR"
    C:D,H:I  entered values: C=2021, D=100100, H=2021, I=11.444
    E  EMPTY (no value, no formula)
[247] A="Upper-middle-income countries" | F="Upper-middle-income countries"
    C:D,H:I  entered values: C=2021, D=2548718303, H=2021, I=10.584
    E,G  EMPTY (no value, no formula)
[248] A="Uruguay" | B="URY" | F="Uruguay" | G="URY"
    C:D,H:I  entered values: C=2021, D=3426265, H=2021, I=10.473
    E  EMPTY (no value, no formula)
[249] A="Uzbekistan" | B="UZB" | F="Uzbekistan" | G="UZB"
    C:D,H:I  entered values: C=2021, D=34081452, H=2021, I=23.551
    E  EMPTY (no value, no formula)
[250] A="Vanuatu" | B="VUT" | F="Vanuatu" | G="VUT"
    C:D,H:I  entered values: C=2021, D=319146, H=2021, I=29.438
    E  EMPTY (no value, no formula)
[251] A="Venezuela" | B="VEN" | F="Vatican" | G="VAT"
    C:D,H:I  entered values: C=2021, D=28199862, H=2021, I=4.142
    E  EMPTY (no value, no formula)
[252] A="Vietnam" | B="VNM" | F="Venezuela" | G="VEN"
    C:D,H:I  entered values: C=2021, D=97468024, H=2021, I=15.877
    E  EMPTY (no value, no formula)
[253] A="Wallis and Futuna" | B="WLF" | F="Vietnam" | G="VNM"
    C:D,H:I  entered values: C=2021, D=11654, H=2021, I=15.008
    E  EMPTY (no value, no formula)
[254] A="Western Sahara" | B="ESH" | F="Wallis and Futuna" | G="WLF"
    C:D,H:I  entered values: C=2021, D=565590, H=2021, I=11.816
    E  EMPTY (no value, no formula)
[255] A="World" | B="OWID_WRL" | F="Western Sahara" | G="ESH"
    C:D,H:I  entered values: C=2021, D=7909295104, H=2021, I=16.781
    E  EMPTY (no value, no formula)
[256] A="Yemen" | B="YEM" | F="World" | G="OWID_WRL"
    C:D,H:I  entered values: C=2021, D=32981644, H=2021, I=16.94
    E  EMPTY (no value, no formula)
[257] A="Zambia" | B="ZMB" | F="Yemen" | G="YEM"
    C:D,H:I  entered values: C=2021, D=19473132, H=2021, I=30.544
    E  EMPTY (no value, no formula)
[258] A="Zimbabwe" | B="ZWE" | F="Zambia" | G="ZMB"
    C:D,H:I  entered values: C=2021, D=15993525, H=2021, I=34.511
    E  EMPTY (no value, no formula)
[259] F="Zimbabwe" | G="ZWE"
    H:I  entered values: H=2021, I=30.537
```
