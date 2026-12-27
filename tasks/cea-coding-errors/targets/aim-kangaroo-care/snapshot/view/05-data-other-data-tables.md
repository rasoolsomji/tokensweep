# Data Other data tables

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Population in each county" | C="fetched 25/10/23" | F="Birth rate in each country" | H="fetched 25/10/23" | K="Population growth rate, 1950 to 2100" | M="fetched 25/10/2023" | N="Source: https://ourworldindata.org/grapher/population-growth-rates?tab=table" | Q="Purchasing Power Parity" | T="Wage per county" | AL="GBD 2019 sequelae, health states, health state lay descriptions, and disability weights" | AT="Source:"
    V  ="Set at "&$AH$4&" times median salary data"   <- as written in V1
        values: V=Set at 2 times median salary data
[2] A="https://ourworldindata.org/grapher/population-unwpp?tab=table" | F="https://ourworldindata.org/grapher/crude-birth-rate?tab=table&time=2021..latest" | K="There's too much data it makes this template laggy. Recommend copying data from specific target countries from here:" | Q="https://ourworldindata.org/what-are-ppps" | T="https://worldpopulationreview.com/country-rankings/median-income-by-country" | Z="https://wisevoter.com/country-rankings/median-income-by-country/" | AG="RESULTS"
    S  =""   <- as written in S2
        values: S=
[3] K="https://docs.google.com/spreadsheets/d/15pBoqao1aC7r8xlFjMmvVFL_tGGScH8iJGtiM2O0S3A/edit#gid=1656100062" | T="PPP adjusted" | V="Weight:" | Z="Not clear but I assume PPP adjusted" | AD="Weight:" | AK="#" | AL="Sequela" | AM="Health state name" | AN="Health state lay description" | AO:AP="Disability Weight" | AR="Years = 1 DALY" | AT="https://ghdx.healthdata.org/record/ihme-data/gbd-2019-disability-weights"
    W,AE  entered values: W=0.6, AE=0.4  fmt 0%
[4] A="Entity" | B="Code" | C="Year" | D="Population (historical estimates)" | F="Entity" | G="Code" | H="Year" | I="Birth rate (per 1000) - Sex: all - Age: all - Variant: estimates" | K="Entity" | L="Code" | M="Year" | N="Growth rate - Sex: all - Age: all - Variant: estimates" | O="Growth rate - Sex: all - Age: all - Variant: medium" | Q="Country or region" | R="Price level ratio of PPP conversion factor (GDP) to market exchange rate GDP to market exchange rate • 2021" | AG="Times medium:" | AL="Other sexually transmitted diseases residual" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AH,AK  entered values: AH=2, AK=62
[5] A="Afghanistan" | B="AFG" | F="Afghanistan" | G="AFG" | K="Afghanistan" | L="AFG" | Q="Afghanistan" | T="#" | U="Country" | V="Median Income" | W="Mean Income" | X="GDP Per Capita (PPP)" | Y="2023 Population" | Z="#" | AA="Country" | AB="Median Income (per day)" | AC="Median Income (per year)" | AD="GDP per capita" | AE="Human Devel- opment Index" | AF="Extreme Poverty Rate" | AG="Country" | AH="Market salary" | AL="Other intestinal infectious diseases" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    C:D,H:I,M,O,R,AK  entered values: C=2021, D=40099460, H=2021, I=35.842, M=2022, O=2.67, R=0.22, AK=96
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[6] A="Africa" | F="Africa (UN)" | K="Afghanistan" | L="AFG" | Q="Albania" | U="Luxembourg" | AA="Luxembourg" | AG="Albania" | AL="Moderate motor impairment with epilepsy due to malaria" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=1393676724, H=2021, I=32.543, M=2023, O=2.66, R=0.41, T=1, Z=1, AE=0.93, AK=100
    V:X,AB,AD  entered values: V=26321, W=31376, X=124590, AB=69.48, AD=135683  fmt [$$]#,##0
    Y  entered values: Y=654768  fmt #,##0
    AC  =AB6*365.25   <- as written in AC6  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=25377.57
    AF  entered values: AF=0.0028  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG6,U:U,0))/1,INDEX(AC:AC,MATCH(AG6,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG6,AA:AA,0))/1,INDEX(V:V,MATCH(AG6,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG6,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH6; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2835.38616
    E,G,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[7] A="Africa (UN)" | F="Albania" | G="ALB" | K="Afghanistan" | L="AFG" | Q="Algeria" | U="United Arab Emirates" | AA="Norway" | AG="Algeria" | AL="Moderate motor impairment with epilepsy due to malaria" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=1393676416, H=2021, I=10.24, M=2024, O=2.63, R=0.3, T=2, Z=2, AE=0.96, AK=101
    V:X,AB,AD  entered values: V=24292, W=27017, X=70089, AB=65.3, AD=89203  fmt [$$]#,##0
    Y  entered values: Y=9516871  fmt #,##0
    AC  =AB7*365.25   <- as written in AC7  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=23850.825
    AF  entered values: AF=0.0025  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG7,U:U,0))/1,INDEX(AC:AC,MATCH(AG7,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG7,AA:AA,0))/1,INDEX(V:V,MATCH(AG7,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG7,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH7; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1645.1064
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[8] A="Albania" | B="ALB" | F="Algeria" | G="DZA" | K="Afghanistan" | L="AFG" | Q="Angola" | U="Norway" | AA="United Arab Emirates" | AG="Angola" | AL="Moderate motor impairment with epilepsy due to malaria" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=2854710, H=2021, I=21.524, M=2025, O=2.57, R=0.3, T=3, Z=3, AE=0.91, AK=102
    V:X,AB  entered values: V=22684, W=25272, X=70005, AB=65.14  fmt [$$]#,##0
    Y  entered values: Y=5474360  fmt #,##0
    AC  =AB8*365.25   <- as written in AC8  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=23792.385
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG8,U:U,0))/1,INDEX(AC:AC,MATCH(AG8,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG8,AA:AA,0))/1,INDEX(V:V,MATCH(AG8,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG8,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH8; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=539.1972
    E,J,N,P,S,AD,AF,AI:AJ  EMPTY (no value, no formula)
[9] A="Algeria" | B="DZA" | F="American Samoa" | G="ASM" | K="Afghanistan" | L="AFG" | Q="Antigua and Barbuda" | U="Switzerland" | AA="United States of America" | AG="Argentina" | AL="Moderate motor impairment with blindness and epilepsy due to malaria" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=44177964, H=2021, I=17.175, M=2026, O=2.54, R=0.75, T=4, Z=4, AE=0.92, AK=103
    V:X,AB,AD  entered values: V=21490, W=25787, X=72376, AB=65.04, AD=69288  fmt [$$]#,##0
    Y  entered values: Y=8796669  fmt #,##0
    AC  =AB9*365.25   <- as written in AC9  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=23755.86
    AF  entered values: AF=0.01  fmt 0%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG9,U:U,0))/1,INDEX(AC:AC,MATCH(AG9,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG9,AA:AA,0))/1,INDEX(V:V,MATCH(AG9,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG9,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH9; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5137.8327
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[10] A="American Samoa" | B="ASM" | F="Andorra" | G="AND" | K="Afghanistan" | L="AFG" | Q="Argentina" | U="United States of America" | AA="Switzerland" | AG="Armenia" | AL="Moderate motor impairment with blindness and epilepsy due to malaria" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=45056, H=2021, I=7.233, M=2027, O=2.48, R=0.45, T=5, Z=5, AE=0.96, AK=104
    V:X,AB,AD  entered values: V=19306, W=25332, X=65297, AB=64.35, AD=93457  fmt [$$]#,##0
    Y  entered values: Y=339996563  fmt #,##0
    AC  =AB10*365.25   <- as written in AC10  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=23503.8375
    AF  entered values: AF=0.0003  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG10,U:U,0))/1,INDEX(AC:AC,MATCH(AG10,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG10,AA:AA,0))/1,INDEX(V:V,MATCH(AG10,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG10,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH10; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1469.94048
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[11] A="Andorra" | B="AND" | F="Angola" | G="AGO" | K="Afghanistan" | L="AFG" | Q="Armenia" | U="Canada" | AA="Austria" | AG="Australia" | AL="Moderate motor impairment with blindness and epilepsy due to malaria" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=79057, H=2021, I=38.809, M=2028, O=2.43, R=0.32, T=6, Z=6, AE=0.92, AK=105
    V:X,AB,AD  entered values: V=18652, W=22042, X=51668, AB=57.64, AD=53268  fmt [$$]#,##0
    Y  entered values: Y=38781291  fmt #,##0
    AC  =AB11*365.25   <- as written in AC11  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=21053.01
    AF  entered values: AF=0.0057  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG11,U:U,0))/1,INDEX(AC:AC,MATCH(AG11,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG11,AA:AA,0))/1,INDEX(V:V,MATCH(AG11,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG11,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH11; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=38511.8787
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[12] A="Angola" | B="AGO" | F="Anguilla" | G="AIA" | K="Afghanistan" | L="AFG" | Q="Aruba" | U="Austria" | AA="Iceland" | AG="Austria" | AL="Moderate motor impairment with blindness and epilepsy due to malaria" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=34503776, H=2021, I=9.568, M=2029, O=2.38, R=0.69, T=7, Z=7, AE=0.96, AK=106
    V:X,AB,AD  entered values: V=18405, W=20718, X=60418, AB=56.52, AD=68384  fmt [$$]#,##0
    Y  entered values: Y=8958960  fmt #,##0
    AC  =AB12*365.25   <- as written in AC12  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=20643.93
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG12,U:U,0))/1,INDEX(AC:AC,MATCH(AG12,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG12,AA:AA,0))/1,INDEX(V:V,MATCH(AG12,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG12,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH12; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=35424.85128
    E,J,N,P,S,AF,AI:AJ  EMPTY (no value, no formula)
[13] A="Anguilla" | B="AIA" | F="Antigua and Barbuda" | G="ATG" | K="Afghanistan" | L="AFG" | Q="Australia" | U="Sweden" | AA="Canada" | AG="Azerbaijan" | AL="Moderate motor plus cognitive impairment with epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=15779, H=2021, I=12.115, M=2030, O=2.34, R=1.07, T=8, Z=8, AE=0.94, AK=109
    V:X,AB,AD  entered values: V=17625, W=20193, X=56632, AB=55.42, AD=52051  fmt [$$]#,##0
    Y  entered values: Y=10612086  fmt #,##0
    AC  =AB13*365.25   <- as written in AC13  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=20242.155
    AF  entered values: AF=0.0025  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG13,U:U,0))/1,INDEX(AC:AC,MATCH(AG13,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG13,AA:AA,0))/1,INDEX(V:V,MATCH(AG13,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG13,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH13; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2103.48888
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[14] A="Antigua and Barbuda" | B="ATG" | F="Argentina" | G="ARG" | K="Afghanistan" | L="AFG" | Q="Austria" | U="Denmark" | AA="Germany" | AG="Bangladesh" | AL="Moderate motor plus cognitive impairment with epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=93229, H=2021, I=13.902, M=2031, O=2.28, R=0.91, T=9, Z=9, AE=0.94, AK=110
    V:X,AB,AD  entered values: V=17432, W=20304, X=62089, AB=54.82, AD=50802  fmt [$$]#,##0
    Y  entered values: Y=5910913  fmt #,##0
    AC  =AB14*365.25   <- as written in AC14  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=20023.005
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG14,U:U,0))/1,INDEX(AC:AC,MATCH(AG14,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG14,AA:AA,0))/1,INDEX(V:V,MATCH(AG14,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG14,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH14; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=913.24488
    E,J,N,P,S,AF,AI:AJ  EMPTY (no value, no formula)
[15] A="Argentina" | B="ARG" | F="Armenia" | G="ARM" | K="Afghanistan" | L="AFG" | Q="Azerbaijan" | U="Netherlands" | AA="Netherlands" | AG="Belarus" | AL="Moderate motor plus cognitive impairment with epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=45276788, H=2021, I=12.049, M=2032, O=2.24, R=0.34, T=10, Z=10, AE=0.94, AK=111
    V:X,AB,AD  entered values: V=17154, W=19690, X=61285, AB=54.42, AD=58061  fmt [$$]#,##0
    Y  entered values: Y=17618299  fmt #,##0
    AC  =AB15*365.25   <- as written in AC15  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=19876.905
    AF  entered values: AF=0.001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG15,U:U,0))/1,INDEX(AC:AC,MATCH(AG15,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG15,AA:AA,0))/1,INDEX(V:V,MATCH(AG15,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG15,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH15; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4367.61552
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[16] A="Armenia" | B="ARM" | F="Aruba" | G="ABW" | K="Afghanistan" | L="AFG" | Q="Bahamas" | U="Australia" | AA="Denmark" | AG="Belgium" | AL="Moderate motor plus cognitive impairment with epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=2790971, H=2021, I=7.193, M=2033, O=2.19, R=0.83, T=11, Z=11, AE=0.95, AK=112
    V:X,AB,AD  entered values: V=17076, W=21329, X=53381, AB=54.08, AD=67803  fmt [$$]#,##0
    Y  entered values: Y=26439111  fmt #,##0
    AC  =AB16*365.25   <- as written in AC16  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=19752.72
    AF  entered values: AF=0.0017  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG16,U:U,0))/1,INDEX(AC:AC,MATCH(AG16,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG16,AA:AA,0))/1,INDEX(V:V,MATCH(AG16,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG16,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH16; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=30594.85968
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[17] A="Aruba" | B="ABW" | F="Asia (UN)" | K="Afghanistan" | L="AFG" | Q="Bahrain" | U="Iceland" | AA="Australia" | AG="Belize" | AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=106543, H=2021, I=14.319, M=2034, O=2.14, R=0.49, T=12, Z=12, AE=0.95, AK=113
    V:X,AB,AD  entered values: V=17017, W=19300, X=60132, AB=53.05, AD=59934  fmt [$$]#,##0
    Y  entered values: Y=375318  fmt #,##0
    AC  =AB17*365.25   <- as written in AC17  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=19376.5125
    AF  entered values: AF=0.005  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG17,U:U,0))/1,INDEX(AC:AC,MATCH(AG17,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG17,AA:AA,0))/1,INDEX(V:V,MATCH(AG17,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG17,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH17; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2437.5156
    E,G,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[18] A="Asia" | F="Australia" | G="AUS" | K="Afghanistan" | L="AFG" | Q="Bangladesh" | U="Germany" | AA="Belgium" | AG="Benin" | AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=4693332132, H=2021, I=11.542, M=2035, O=2.1, R=0.38, T=13, Z=13, AE=0.94, AK=114
    V:X,AB,AD  entered values: V=16845, W=19730, X=57530, AB=52.63, AD=51768  fmt [$$]#,##0
    Y  entered values: Y=83294633  fmt #,##0
    AC  =AB18*365.25   <- as written in AC18  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=19223.1075
    AF  entered values: AF=0.0008  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG18,U:U,0))/1,INDEX(AC:AC,MATCH(AG18,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG18,AA:AA,0))/1,INDEX(V:V,MATCH(AG18,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG18,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH18; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=668.03616
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[19] A="Asia (UN)" | F="Austria" | G="AUT" | K="Afghanistan" | L="AFG" | Q="Barbados" | U="France" | AA="Finland" | AG="Bhutan" | AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=4694576128, H=2021, I=9.498, M=2036, O=2.07, R=1.14, T=14, Z=14, AE=0.94, AK=115
    V:X,AB,AD  entered values: V=16372, W=19409, X=50992, AB=51.26, AD=53983  fmt [$$]#,##0
    Y  entered values: Y=64756584  fmt #,##0
    AC  =AB19*365.25   <- as written in AC19  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=18722.715
    AF  entered values: AF=0.0006  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG19,U:U,0))/1,INDEX(AC:AC,MATCH(AG19,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG19,AA:AA,0))/1,INDEX(V:V,MATCH(AG19,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG19,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH19; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1444.16844
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[20] A="Australia" | B="AUS" | F="Azerbaijan" | G="AZE" | K="Afghanistan" | L="AFG" | Q="Belarus" | U="Finland" | AA="Sweden" | AG="Bolivia" | AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=25921094, H=2021, I=12.326, M=2037, O=2.04, R=0.34, T=15, Z=15, AE=0.95, AK=116
    V:X,AB,AD  entered values: V=16332, W=18742, X=53171, AB=50.57, AD=60239  fmt [$$]#,##0
    Y  entered values: Y=5545475  fmt #,##0
    AC  =AB20*365.25   <- as written in AC20  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=18470.6925
    AF  entered values: AF=0.0069  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG20,U:U,0))/1,INDEX(AC:AC,MATCH(AG20,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG20,AA:AA,0))/1,INDEX(V:V,MATCH(AG20,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG20,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH20; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3212.46072
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[21] A="Austria" | B="AUT" | F="Bahamas" | G="BHS" | K="Afghanistan" | L="AFG" | Q="Belgium" | U="Belgium" | AA="France" | AG="Bosnia And Herzegovina" | AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=8922086, H=2021, I=11.445, M=2038, O=1.99, R=0.88, T=16, Z=16, AE=0.91, AK=117
    V:X,AB,AD  entered values: V=16157, W=17917, X=56348, AB=49.59, AD=43519  fmt [$$]#,##0
    Y  entered values: Y=11686140  fmt #,##0
    AC  =AB21*365.25   <- as written in AC21  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=18112.7475
    AF  entered values: AF=0.0002  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG21,U:U,0))/1,INDEX(AC:AC,MATCH(AG21,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG21,AA:AA,0))/1,INDEX(V:V,MATCH(AG21,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG21,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH21; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5023.6152
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[22] A="Azerbaijan" | B="AZE" | F="Bahrain" | G="BHR" | K="Afghanistan" | L="AFG" | Q="Belize" | U="United Kingdom" | AA="Malta" | AG="Botswana" | AL="Severe motor impairment with epilepsy due to malaria" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=10312992, H=2021, I=11.926, M=2039, O=1.96, R=0.65, T=17, Z=17, AE=0.92, AK=119
    V:X,AB,AD  entered values: V=14793, W=18133, X=49931, AB=45.71, AD=33257  fmt [$$]#,##0
    Y  entered values: Y=67736802  fmt #,##0
    AC  =AB22*365.25   <- as written in AC22  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=16695.5775
    AF  entered values: AF=0.001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG22,U:U,0))/1,INDEX(AC:AC,MATCH(AG22,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG22,AA:AA,0))/1,INDEX(V:V,MATCH(AG22,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG22,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1398.36816
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[23] A="Bahamas" | B="BHS" | F="Bangladesh" | G="BGD" | K="Afghanistan" | L="AFG" | Q="Benin" | U="Malta" | AA="United Kingdom" | AG="Brazil" | AL="Severe motor impairment with epilepsy due to malaria" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=407920, H=2021, I=17.821, M=2040, O=1.92, R=0.36, T=18, Z=18, AE=0.93, AK=120
    V:X,AB,AD  entered values: V=14543, W=16509, X=47578, AB=45, AD=47334  fmt [$$]#,##0
    Y  entered values: Y=535064  fmt #,##0
    AC  =AB23*365.25   <- as written in AC23  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=16436.25
    AF  entered values: AF=0.003  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG23,U:U,0))/1,INDEX(AC:AC,MATCH(AG23,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG23,AA:AA,0))/1,INDEX(V:V,MATCH(AG23,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG23,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH23; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4423.91166
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[24] A="Bahrain" | B="BHR" | F="Barbados" | G="BRB" | K="Afghanistan" | L="AFG" | Q="Bermuda" | U="Ireland" | AA="Ireland" | AG="Bulgaria" | AL="Severe motor impairment with epilepsy due to malaria" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=1463266, H=2021, I=10.832, M=2041, O=1.88, R=1.29, T=19, Z=19, AE=0.95, AK=121
    V:X,AB,AD  entered values: V=14520, W=17938, X=89683, AB=44.73, AD=99152  fmt [$$]#,##0
    Y  entered values: Y=5056935  fmt #,##0
    AC  =AB24*365.25   <- as written in AC24  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=16337.6325
    AF  entered values: AF=0.0024  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG24,U:U,0))/1,INDEX(AC:AC,MATCH(AG24,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG24,AA:AA,0))/1,INDEX(V:V,MATCH(AG24,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG24,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5689.41648
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[25] A="Bangladesh" | B="BGD" | F="Belarus" | G="BLR" | K="Afghanistan" | L="AFG" | Q="Bhutan" | U="Japan" | AA="Cyprus" | AG="Burkina Faso" | AL="Severe motor impairment with blindness and epilepsy due to malaria" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=169356240, H=2021, I=9.283, M=2042, O=1.86, R=0.27, T=20, Z=20, AE=0.9, AK=122
    V:X,AB,AD  entered values: V=14255, W=17095, X=43593, AB=43.2, AD=30798  fmt [$$]#,##0
    Y  entered values: Y=123294513  fmt #,##0
    AC  =AB25*365.25   <- as written in AC25  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=15778.8
    AF  entered values: AF=0.0002  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG25,U:U,0))/1,INDEX(AC:AC,MATCH(AG25,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG25,AA:AA,0))/1,INDEX(V:V,MATCH(AG25,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG25,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=656.454
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[26] A="Barbados" | B="BRB" | F="Belgium" | G="BEL" | K="Afghanistan" | L="AFG" | Q="Bolivia" | U="Taiwan" | AA="Japan" | AG="Burundi" | AL="Severe motor impairment with blindness and epilepsy due to malaria" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=281204, H=2021, I=10.051, M=2043, O=1.82, R=0.38, T=21, Z=21, AE=0.93, AK=123
    V:W,AB,AD  entered values: V=13605, W=16355, AB=41.49, AD=39285  fmt [$$]#,##0
    Y  entered values: Y=23923276  fmt #,##0
    AC  =AB26*365.25   <- as written in AC26  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=15154.2225
    AF  entered values: AF=0.0073  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG26,U:U,0))/1,INDEX(AC:AC,MATCH(AG26,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG26,AA:AA,0))/1,INDEX(V:V,MATCH(AG26,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG26,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH26; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=309.3546
    E,J,N,P,S,X,AI:AJ  EMPTY (no value, no formula)
[27] A="Belarus" | B="BLR" | F="Belize" | G="BLZ" | K="Afghanistan" | L="AFG" | Q="Bosnia and Herzegovina" | U="Italy" | AA="Italy" | AG="Cameroon" | AL="Severe motor impairment with blindness and epilepsy due to malaria" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=9578172, H=2021, I=17.976, M=2044, O=1.79, R=0.41, T=22, Z=22, AE=0.9, AK=124
    V:X,AB,AD  entered values: V=13170, W=15547, X=45722, AB=40.67, AD=35551  fmt [$$]#,##0
    Y  entered values: Y=58870762  fmt #,##0
    AC  =AB27*365.25   <- as written in AC27  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=14854.7175
    AF  entered values: AF=0.0139  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG27,U:U,0))/1,INDEX(AC:AC,MATCH(AG27,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG27,AA:AA,0))/1,INDEX(V:V,MATCH(AG27,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG27,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH27; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1078.56978
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[28] A="Belgium" | B="BEL" | F="Benin" | G="BEN" | K="Afghanistan" | L="AFG" | Q="Botswana" | U="Cyprus" | AA="Spain" | AG="Canada" | AL="Severe motor impairment with blindness and epilepsy due to malaria" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=11611416, H=2021, I=36.608, M=2045, O=1.75, R=0.42, T=23, Z=23, AE=0.91, AK=125
    V:X,AB,AD  entered values: V=13053, W=15663, X=41254, AB=40.29, AD=30116  fmt [$$]#,##0
    Y  entered values: Y=1260138  fmt #,##0
    AC  =AB28*365.25   <- as written in AC28  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=14715.9225
    AF  entered values: AF=0.0088  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG28,U:U,0))/1,INDEX(AC:AC,MATCH(AG28,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG28,AA:AA,0))/1,INDEX(V:V,MATCH(AG28,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG28,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH28; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=38576.124
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[29] A="Belize" | B="BLZ" | F="Bermuda" | G="BMU" | K="Afghanistan" | L="AFG" | Q="Brazil" | U="South Korea" | AA="Slovenia" | AG="Central African Republic" | AL="Severe motor plus cognitive impairment with epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=400037, H=2021, I=7.755, M=2046, O=1.72, R=0.47, T=24, Z=24, AE=0.92, AK=128
    V:X,AB,AD  entered values: V=12507, W=14316, X=44011, AB=39.5, AD=29201  fmt [$$]#,##0
    Y  entered values: Y=51784059  fmt #,##0
    AC  =AB29*365.25   <- as written in AC29  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=14427.375
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG29,U:U,0))/1,INDEX(AC:AC,MATCH(AG29,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG29,AA:AA,0))/1,INDEX(V:V,MATCH(AG29,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG29,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH29; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=540.048
    E,J,N,P,S,AF,AI:AJ  EMPTY (no value, no formula)
[30] A="Benin" | B="BEN" | F="Bhutan" | G="BTN" | K="Afghanistan" | L="AFG" | Q="Brunei" | U="Slovenia" | AA="Taiwan" | AG="Chad" | AL="Severe motor plus cognitive impairment with epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AK  entered values: C=2021, D=12996901, H=2021, I=12.482, M=2047, O=1.68, R=0.48, T=25, Z=25, AK=129
    V:X,AB  entered values: V=11878, W=13056, X=42431, AB=38.27  fmt [$$]#,##0
    Y  entered values: Y=2119675  fmt #,##0
    AC  =AB30*365.25   <- as written in AC30  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=13978.1175
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG30,U:U,0))/1,INDEX(AC:AC,MATCH(AG30,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG30,AA:AA,0))/1,INDEX(V:V,MATCH(AG30,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG30,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH30; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=834.91584
    E,J,N,P,S,AD:AF,AI:AJ  EMPTY (no value, no formula)
[31] A="Bermuda" | B="BMU" | F="Bolivia" | G="BOL" | K="Afghanistan" | L="AFG" | Q="Bulgaria" | U="Spain" | AA="South Korea" | AG="Chile" | AL="Severe motor plus cognitive impairment with epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=64213, H=2021, I=21.836, M=2048, O=1.65, R=0.44, T=26, Z=26, AE=0.93, AK=130
    V:X,AB,AD  entered values: V=11786, W=13822, X=43495, AB=37.62, AD=34758  fmt [$$]#,##0
    Y  entered values: Y=47519628  fmt #,##0
    AC  =AB31*365.25   <- as written in AC31  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=13740.705
    AF  entered values: AF=0.0023  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG31,U:U,0))/1,INDEX(AC:AC,MATCH(AG31,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG31,AA:AA,0))/1,INDEX(V:V,MATCH(AG31,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG31,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH31; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=7137.49554
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[32] A="Bhutan" | B="BTN" | F="Bonaire Sint Eustatius and Saba" | G="BES" | K="Afghanistan" | L="AFG" | Q="Burkina Faso" | U="Israel" | AA="Estonia" | AG="China" | AL="Severe motor plus cognitive impairment with epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=777500, H=2021, I=10.818, M=2049, O=1.61, R=0.37, T=27, Z=27, AE=0.89, AK=131
    V:X,AB,AD  entered values: V=10866, W=13271, X=42897, AB=34.65, AD=27281  fmt [$$]#,##0
    Y  entered values: Y=9174520  fmt #,##0
    AC  =AB32*365.25   <- as written in AC32  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=12655.9125
    AF  entered values: AF=0.0023  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG32,U:U,0))/1,INDEX(AC:AC,MATCH(AG32,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG32,AA:AA,0))/1,INDEX(V:V,MATCH(AG32,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG32,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH32; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2036.0496
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[33] A="Bolivia" | B="BOL" | F="Bosnia and Herzegovina" | G="BIH" | K="Afghanistan" | L="AFG" | Q="Burundi" | U="Estonia" | AA="Czech Republic" | AG="Colombia" | AL="Severe motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=12079474, H=2021, I=8.42, M=2050, O=1.58, R=0.29, T=28, Z=28, AE=0.89, AK=132
    V:X,AB,AD  entered values: V=10651, W=12540, X=39986, AB=34.56, AD=26378  fmt [$$]#,##0
    Y  entered values: Y=1322765  fmt #,##0
    AC  =AB33*365.25   <- as written in AC33  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=12623.04
    AF  entered values: AF=0.0001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG33,U:U,0))/1,INDEX(AC:AC,MATCH(AG33,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG33,AA:AA,0))/1,INDEX(V:V,MATCH(AG33,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG33,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH33; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2228.3856
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[34] A="Bonaire Sint Eustatius and Saba" | B="BES" | F="Botswana" | G="BWA" | K="Afghanistan" | L="AFG" | Q="Cambodia" | U="Czech Republic" | AA="Israel" | AG="Comoros" | AL="Severe motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=26730, H=2021, I=23.576, M=2051, O=1.54, R=0.34, T=29, Z=29, AE=0.92, AK=133
    V:X,AB,AD  entered values: V=10046, W=11394, X=44295, AB=33.65, AD=51430  fmt [$$]#,##0
    Y  entered values: Y=10495295  fmt #,##0
    AC  =AB34*365.25   <- as written in AC34  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=12290.6625
    AF  entered values: AF=0.0024  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG34,U:U,0))/1,INDEX(AC:AC,MATCH(AG34,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG34,AA:AA,0))/1,INDEX(V:V,MATCH(AG34,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG34,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH34; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1304.14152
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[35] A="Bosnia and Herzegovina" | B="BIH" | F="Brazil" | G="BRA" | K="Afghanistan" | L="AFG" | Q="Cameroon" | U="Poland" | AA="Lithuania" | AG="Congo" | AL="Severe motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=3270948, H=2021, I=12.883, M=2052, O=1.5, R=0.41, T=30, Z=30, AE=0.88, AK=134
    V:X,AB,AD  entered values: V=8885, W=10155, X=35165, AB=30.71, AD=23433  fmt [$$]#,##0
    Y  entered values: Y=41026067  fmt #,##0
    AC  =AB35*365.25   <- as written in AC35  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=11216.8275
    AF  entered values: AF=0.009  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG35,U:U,0))/1,INDEX(AC:AC,MATCH(AG35,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG35,AA:AA,0))/1,INDEX(V:V,MATCH(AG35,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG35,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH35; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1141.76
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[36] A="Botswana" | B="BWA" | F="British Virgin Islands" | G="VGB" | K="Afghanistan" | L="AFG" | Q="Canada" | U="Portugal" | AA="Portugal" | AG="Costa Rica" | AL="Severe motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=2588424, H=2021, I=7.634, M=2053, O=1.47, R=1, T=31, Z=31, AE=0.87, AK=135
    V:X,AB,AD  entered values: V=8439, W=10316, X=37918, AB=29.43, AD=24262  fmt [$$]#,##0
    Y  entered values: Y=10247605  fmt #,##0
    AC  =AB36*365.25   <- as written in AC36  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=10749.3075
    AF  entered values: AF=0.0027  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG36,U:U,0))/1,INDEX(AC:AC,MATCH(AG36,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG36,AA:AA,0))/1,INDEX(V:V,MATCH(AG36,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG36,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH36; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5626.38672
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[37] A="Brazil" | B="BRA" | F="Brunei" | G="BRN" | K="Afghanistan" | L="AFG" | Q="Cape Verde" | U="Lithuania" | AA="Latvia" | AG="Croatia" | AL="Severe motor plus cognitive impairment with blindness and epilepsy due to malaria" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=214326224, H=2021, I=13.8, M=2054, O=1.43, R=0.49, T=32, Z=32, AE=0.86, AK=136
    V:X,AB,AD  entered values: V=8267, W=10479, X=40016, AB=26.94, AD=20642  fmt [$$]#,##0
    Y  entered values: Y=2718352  fmt #,##0
    AC  =AB37*365.25   <- as written in AC37  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9839.835
    AF  entered values: AF=0.0034  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG37,U:U,0))/1,INDEX(AC:AC,MATCH(AG37,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG37,AA:AA,0))/1,INDEX(V:V,MATCH(AG37,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG37,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH37; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=8459.08128
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[38] A="British Virgin Islands" | B="VGB" | F="Bulgaria" | G="BGR" | K="Afghanistan" | L="AFG" | Q="Cayman Islands" | U="Slovakia" | AA="Croatia" | AG="Cyprus" | AL="Neurocysticercosis with epilepsy" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=31145, H=2021, I=8.435, M=2055, O=1.41, R=1.17, T=33, Z=33, AE=0.86, AK=184
    V:X,AB,AD  entered values: V=7991, W=8408, X=33515, AB=26.12, AD=17399  fmt [$$]#,##0
    Y  entered values: Y=5795199  fmt #,##0
    AC  =AB38*365.25   <- as written in AC38  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9540.33
    AF  entered values: AF=0.0044  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG38,U:U,0))/1,INDEX(AC:AC,MATCH(AG38,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG38,AA:AA,0))/1,INDEX(V:V,MATCH(AG38,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG38,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH38; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=20366.3808
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[39] A="Brunei" | B="BRN" | F="Burkina Faso" | G="BFA" | K="Afghanistan" | L="AFG" | Q="Central African Republic" | U="Latvia" | AA="Lebanon" | AG="Czech Republic" | AL="Neurocysticercosis with epilepsy" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=445382, H=2021, I=35.541, M=2056, O=1.36, R=0.5, T=34, Z=34, AE=0.71, AK=185
    V:X,AB,AD  entered values: V=7971, W=9727, X=33020, AB=26.12, AD=2670  fmt [$$]#,##0
    Y  entered values: Y=1830211  fmt #,##0
    AC  =AB39*365.25   <- as written in AC39  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9540.33
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG39,U:U,0))/1,INDEX(AC:AC,MATCH(AG39,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG39,AA:AA,0))/1,INDEX(V:V,MATCH(AG39,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG39,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH39; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=13292.1792
    E,J,N,P,S,AF,AI:AJ  EMPTY (no value, no formula)
[40] A="Bulgaria" | B="BGR" | F="Burundi" | G="BDI" | K="Afghanistan" | L="AFG" | Q="Chad" | U="Lebanon" | AA="Hungary" | AG="Democratic Republic of the Congo" | AL="Neurocysticercosis with epilepsy" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=6885864, H=2021, I=34.842, M=2057, O=1.34, R=0.44, T=35, Z=35, AE=0.85, AK=186
    V:X,AB,AD  entered values: V=7712, W=9091, X=15195, AB=24.76, AD=18773  fmt [$$]#,##0
    Y  entered values: Y=5353930  fmt #,##0
    AC  =AB40*365.25   <- as written in AC40  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9043.59
    AF  entered values: AF=0.0021  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG40,U:U,0))/1,INDEX(AC:AC,MATCH(AG40,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG40,AA:AA,0))/1,INDEX(V:V,MATCH(AG40,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG40,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH40; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=441.29988
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[41] A="Burkina Faso" | B="BFA" | F="Cambodia" | G="KHM" | K="Afghanistan" | L="AFG" | Q="Chile" | U="Hungary" | AA="Slovakia" | AG="Denmark" | AL="Epilepsy due to echinococcosis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=22100690, H=2021, I=19.334, M=2058, O=1.3, R=0.57, T=36, Z=36, AE=0.85, AK=189
    V:X,AB,AD  entered values: V=7684, W=8613, X=34966, AB=24.76, AD=21088  fmt [$$]#,##0
    Y  entered values: Y=10156239  fmt #,##0
    AC  =AB41*365.25   <- as written in AC41  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=9043.59
    AF  entered values: AF=0.0017  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG41,U:U,0))/1,INDEX(AC:AC,MATCH(AG41,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG41,AA:AA,0))/1,INDEX(V:V,MATCH(AG41,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG41,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH41; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=38556.6048
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[42] A="Burundi" | B="BDI" | F="Cameroon" | G="CMR" | K="Afghanistan" | L="AFG" | Q="China" | U="Uruguay" | AA="Greece" | AG="Djibouti" | AL="Epilepsy due to echinococcosis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=12551215, H=2021, I=34.938, M=2059, O=1.26, R=0.65, T=37, Z=37, AE=0.89, AK=190
    V:X,AB,AD  entered values: V=7533, W=9888, X=22515, AB=24.61, AD=20277  fmt [$$]#,##0
    Y  entered values: Y=3423108  fmt #,##0
    AC  =AB42*365.25   <- as written in AC42  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=8988.8025
    AF  entered values: AF=0.0014  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG42,U:U,0))/1,INDEX(AC:AC,MATCH(AG42,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG42,AA:AA,0))/1,INDEX(V:V,MATCH(AG42,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG42,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH42; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1669.64484
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[43] A="Cambodia" | B="KHM" | F="Canada" | G="CAN" | K="Afghanistan" | L="AFG" | Q="Colombia" | U="Malaysia" | AA="Panama" | AG="Dominican Republic" | AL="Epilepsy due to echinococcosis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,M,O,R,T,Z,AE,AK  entered values: C=2021, D=16589031, H=2021, I=9.82, M=2060, O=1.23, R=0.36, T=38, Z=38, AE=0.81, AK=191
    V:X,AB,AD  entered values: V=7512, W=10200, X=29619, AB=21.85, AD=14516  fmt [$$]#,##0
    Y  entered values: Y=34308525  fmt #,##0
    AC  =AB43*365.25   <- as written in AC43  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7980.7125
    AF  entered values: AF=0.0122  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG43,U:U,0))/1,INDEX(AC:AC,MATCH(AG43,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG43,AA:AA,0))/1,INDEX(V:V,MATCH(AG43,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG43,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH43; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3271.01526
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[44] A="Cameroon" | B="CMR" | F="Cape Verde" | G="CPV" | K="Afghanistan" | L="AFG" | Q="Comoros" | U="Croatia" | AA="Malaysia" | AG="Ecuador" | AL="AIDS with severe anemia" | AM="AIDS cases, not receiving ARV treatment and anemia, severe" | AN="(combined DW)" | AP="(0.47-0.792)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=27198632, H=2021, I=16.951, M=2061, O=1.19, R=0.44, T=39, Z=39, AE=0.8, AK=24, AO=0.642
    V:X,AB,AD  entered values: V=7196, W=8008, X=31130, AB=21.62, AD=11371  fmt [$$]#,##0
    Y  entered values: Y=4008617  fmt #,##0
    AC  =AB44*365.25   <- as written in AC44  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7896.705
    AF  entered values: AF=0.0001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG44,U:U,0))/1,INDEX(AC:AC,MATCH(AG44,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG44,AA:AA,0))/1,INDEX(V:V,MATCH(AG44,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG44,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH44; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3522.34152
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[45] A="Canada" | B="CAN" | F="Cayman Islands" | G="CYM" | K="Afghanistan" | L="AFG" | Q="Congo" | U="Greece" | AA="Bulgaria" | AG="Egypt" | AL="Severe motor plus cognitive impairment with blindness due to malaria" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=38155012, H=2021, I=9.99, M=2062, O=1.15, R=0.64, T=40, Z=40, AE=0.8, AK=126, AO=0.625
    V:X,AB,AD  entered values: V=6936, W=8131, X=32506, AB=20.86, AD=11635  fmt [$$]#,##0
    Y  entered values: Y=10341277  fmt #,##0
    AC  =AB45*365.25   <- as written in AC45  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7619.115
    AF  entered values: AF=0.0079  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG45,U:U,0))/1,INDEX(AC:AC,MATCH(AG45,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG45,AA:AA,0))/1,INDEX(V:V,MATCH(AG45,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG45,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH45; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=946.40166
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[46] A="Cape Verde" | B="CPV" | F="Central African Republic" | G="CAF" | K="Afghanistan" | L="AFG" | Q="Costa Rica" | U="Belarus" | AA="Uruguay" | AG="El Salvador" | AL="Severe motor plus cognitive impairment with blindness due to malaria" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=587936, H=2021, I=42.68, M=2063, O=1.12, R=0.53, T=41, Z=41, AE=0.81, AK=127, AO=0.625
    V:X,AB,AD  entered values: V=6507, W=7359, X=19997, AB=20.38, AD=17021  fmt [$$]#,##0
    Y  entered values: Y=9498238  fmt #,##0
    AC  =AB46*365.25   <- as written in AC46  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7443.795
    AF  entered values: AF=0.001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG46,U:U,0))/1,INDEX(AC:AC,MATCH(AG46,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG46,AA:AA,0))/1,INDEX(V:V,MATCH(AG46,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG46,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH46; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3037.77468
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[47] A="Cayman Islands" | B="CYM" | F="Chad" | G="TCD" | K="Afghanistan" | L="AFG" | Q="Côte d'Ivoire" | U="Chile" | AA="Seychelles" | AG="Estonia" | AL="AIDS with moderate anemia" | AM="AIDS cases, not receiving ARV treatment and anemia, moderate" | AN="(combined DW)" | AP="(0.43-0.758)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=68157, H=2021, I=43.357, M=2064, O=1.09, R=0.44, T=42, Z=42, AE=0.79, AK=23, AO=0.603
    V:X,AB,AD  entered values: V=6293, W=9304, X=27002, AB=19.5, AD=13307  fmt [$$]#,##0
    Y  entered values: Y=19629590  fmt #,##0
    AC  =AB47*365.25   <- as written in AC47  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=7122.375
    AF  entered values: AF=0.004  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG47,U:U,0))/1,INDEX(AC:AC,MATCH(AG47,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG47,AA:AA,0))/1,INDEX(V:V,MATCH(AG47,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG47,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH47; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=14888.8545
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[48] A="Central African Republic" | B="CAF" | F="Chile" | G="CHL" | K="Afghanistan" | L="AFG" | Q="Croatia" | U="Panama" | AA="Romania" | AG="Eswatini" | AL="AIDS with mild anemia" | AM="AIDS cases, not receiving ARV treatment and anemia, mild" | AN="(combined DW)" | AP="(0.409-0.743)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=5457165, H=2021, I=11.788, M=2065, O=1.05, R=0.52, T=43, Z=43, AE=0.82, AK=22, AO=0.583
    V:X,AB,AD  entered values: V=6254, W=9453, X=32850, AB=19.03, AD=14862  fmt [$$]#,##0
    Y  entered values: Y=4468087  fmt #,##0
    AC  =AB48*365.25   <- as written in AC48  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6950.7075
    AF  entered values: AF=0.02  fmt 0%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG48,U:U,0))/1,INDEX(AC:AC,MATCH(AG48,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG48,AA:AA,0))/1,INDEX(V:V,MATCH(AG48,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG48,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH48; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=893.1399
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[49] A="Chad" | B="TCD" | F="China" | G="CHN" | K="Afghanistan" | L="AFG" | Q="Curacao" | U="Bosnia And Herzegovina" | AA="Bosnia and Herzegovina" | AG="Ethiopia" | AL="AIDS without anemia" | AM="AIDS cases, not receiving ARV treatment" | AN="has severe weight loss, weakness, fatigue, cough and fever, and frequent infections, skin rashes and diarrhea." | AP="(0.406-0.743)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=17179744, H=2021, I=7.633, M=2066, O=1.02, R=0.78, T=44, Z=44, AE=0.78, AK=14, AO=0.582
    V:X,AB,AD  entered values: V=5925, W=7131, X=16288, AB=17.6, AD=6916  fmt [$$]#,##0
    Y  entered values: Y=3210847  fmt #,##0
    AC  =AB49*365.25   <- as written in AC49  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6428.4
    AF  entered values: AF=0.0006  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG49,U:U,0))/1,INDEX(AC:AC,MATCH(AG49,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG49,AA:AA,0))/1,INDEX(V:V,MATCH(AG49,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG49,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH49; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=713.71152
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[50] A="Chile" | B="CHL" | F="Colombia" | G="COL" | K="Afghanistan" | L="AFG" | Q="Cyprus" | U="Bulgaria" | AA="Russia" | AG="Fiji" | AL="Severe disfigurement, neurological problems, and cardiovascular complications due to adult tertiary syphilis" | AM="Level 3 disfigurement, moderate motor plus cognitive impairments, and moderate infectious disease, acute episode" | AN="(combined DW)" | AP="(0.402-0.691)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=19493184, H=2021, I=14.204, M=2067, O=1, R=0.72, T=45, Z=45, AE=0.82, AK=38, AO=0.547
    V:X,AB,AD  entered values: V=5696, W=7474, X=25312, AB=17.41, AD=12173  fmt [$$]#,##0
    Y  entered values: Y=6687717  fmt #,##0
    AC  =AB50*365.25   <- as written in AC50  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6359.0025
    AF  entered values: AF=0.0003  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG50,U:U,0))/1,INDEX(AC:AC,MATCH(AG50,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG50,AA:AA,0))/1,INDEX(V:V,MATCH(AG50,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG50,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH50; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2005.80528
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[51] A="China" | B="CHN" | F="Comoros" | G="COM" | K="Afghanistan" | L="AFG" | Q="Czech Republic" | U="Russia" | AA="Belarus" | AG="Finland" | AL="Sleeping sickness due to Trypanosoma brucei gambiense" | AM="Motor plus cognitive impairments, severe" | AN="cannot move around without help, and cannot lift or hold objects, get dressed or sit upright. The person also has very low intelligence, speaks few words, and needs constant supervision and help with all daily activities." | AP="(0.374-0.702)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=1425893504, H=2021, I=29.398, M=2068, O=0.97, R=0.6, T=46, Z=46, AE=0.81, AK=170, AO=0.542
    V:X,AB,AD  entered values: V=5504, W=7275, X=29181, AB=17.24, AD=7304  fmt [$$]#,##0
    Y  entered values: Y=144444359  fmt #,##0
    AC  =AB51*365.25   <- as written in AC51  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6296.91
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG51,U:U,0))/1,INDEX(AC:AC,MATCH(AG51,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG51,AA:AA,0))/1,INDEX(V:V,MATCH(AG51,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG51,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH51; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=33885.04056
    E,J,N,P,S,AF,AI:AJ  EMPTY (no value, no formula)
[52] A="Colombia" | B="COL" | F="Congo" | G="COG" | K="Afghanistan" | L="AFG" | Q="Democratic Republic of the Congo" | U="Costa Rica" | AA="Poland" | AG="France" | AL="Sleeping sickness due to Trypanosoma brucei rhodesiense" | AM="Motor plus cognitive impairments, severe" | AN="cannot move around without help, and cannot lift or hold objects, get dressed or sit upright. The person also has very low intelligence, speaks few words, and needs constant supervision and help with all daily activities." | AP="(0.374-0.702)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=51516560, H=2021, I=30.691, M=2069, O=0.93, R=0.49, T=47, Z=47, AE=0.88, AK=171, AO=0.542
    V:X,AB,AD  entered values: V=5457, W=8440, X=21737, AB=17.24, AD=17841  fmt [$$]#,##0
    Y  entered values: Y=5212173  fmt #,##0
    AC  =AB52*365.25   <- as written in AC52  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6296.91
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG52,U:U,0))/1,INDEX(AC:AC,MATCH(AG52,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG52,AA:AA,0))/1,INDEX(V:V,MATCH(AG52,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG52,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH52; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=29357.47428
    E,J,N,P,S,AF,AI:AJ  EMPTY (no value, no formula)
[53] A="Comoros" | B="COM" | F="Cook Islands" | G="COK" | K="Afghanistan" | L="AFG" | Q="Denmark" | U="Maldives" | AA="Argentina" | AG="Gabon" | AL="Severe disfigurement and neurological problems due to adult tertiary syphilis" | AM="Level 3 disfigurement and moderate motor plus cognitive impairments" | AN="(combined DW)" | AP="(0.378-0.669)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=821632, H=2021, I=16.205, M=2070, O=0.9, R=1.05, T=48, Z=48, AE=0.84, AK=37, AO=0.523
    V:X,AB,AD  entered values: V=5409, W=6435, X=20395, AB=17.23, AD=10729  fmt [$$]#,##0
    Y  entered values: Y=521021  fmt #,##0
    AC  =AB53*365.25   <- as written in AC53  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6293.2575
    AF  entered values: AF=0.0146  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG53,U:U,0))/1,INDEX(AC:AC,MATCH(AG53,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG53,AA:AA,0))/1,INDEX(V:V,MATCH(AG53,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG53,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH53; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3511.41318
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[54] A="Congo" | B="COG" | F="Costa Rica" | G="CRI" | K="Afghanistan" | L="AFG" | Q="Djibouti" | U="Argentina" | AA="Chile" | AG="Gambia" | AL="Severe motor impairment with blindness due to malaria" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=5835814, H=2021, I=11.873, M=2071, O=0.87, R=0.58, T=49, Z=49, AE=0.86, AK=118, AO=0.512
    V:W,AB,AD  entered values: V=5319, W=6935, AB=17.01, AD=16503  fmt [$$]#,##0
    Y  entered values: Y=45773884  fmt #,##0
    AC  =AB54*365.25   <- as written in AC54  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=6212.9025
    AF  entered values: AF=0.0028  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG54,U:U,0))/1,INDEX(AC:AC,MATCH(AG54,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG54,AA:AA,0))/1,INDEX(V:V,MATCH(AG54,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG54,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH54; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=956.6886
    E,J,N,P,S,X,AI:AJ  EMPTY (no value, no formula)
[55] A="Cook Islands" | B="COK" | F="Cote d'Ivoire" | G="CIV" | K="Afghanistan" | L="AFG" | Q="Dominica" | U="Seychelles" | AA="Turkey" | AG="Georgia" | AL="HIV/AIDS - Drug-susceptible Tuberculosis with severe anemia" | AM="Tuberculosis, HIV infected and anemia, severe" | AN="(combined DW)" | AP="(0.353-0.64)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=17028, H=2021, I=33.934, M=2072, O=0.84, R=0.64, T=50, Z=50, AE=0.84, AK=4, AO=0.495
    V:X,AB,AD  entered values: V=5314, W=8044, X=30516, AB=16.18, AD=9587  fmt [$$]#,##0
    Y  entered values: Y=107660  fmt #,##0
    AC  =AB55*365.25   <- as written in AC55  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5909.745
    AF  entered values: AF=0.0036  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG55,U:U,0))/1,INDEX(AC:AC,MATCH(AG55,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG55,AA:AA,0))/1,INDEX(V:V,MATCH(AG55,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG55,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH55; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1346.8698
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[56] A="Costa Rica" | B="CRI" | F="Croatia" | G="HRV" | K="Afghanistan" | L="AFG" | Q="Dominican Republic" | U="Turkey" | AA="Maldives" | AG="Germany" | AL="HIV/AIDS - Multidrug-resistant Tuberculosis without extensive drug resistance with severe anemia" | AM="Tuberculosis, HIV infected and anemia, severe" | AN="(combined DW)" | AP="(0.353-0.64)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=5153959, H=2021, I=8.544, M=2073, O=0.82, R=0.41, T=51, Z=51, AE=0.75, AK=8, AO=0.495
    V:X,AB,AD  entered values: V=5251, W=7267, X=28133, AB=15.83, AD=8995  fmt [$$]#,##0
    Y  entered values: Y=85816199  fmt #,##0
    AC  =AB56*365.25   <- as written in AC56  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5781.9075
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG56,U:U,0))/1,INDEX(AC:AC,MATCH(AG56,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG56,AA:AA,0))/1,INDEX(V:V,MATCH(AG56,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG56,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH56; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=31884.51552
    E,J,N,P,S,AF,AI:AJ  EMPTY (no value, no formula)
[57] A="Cote d'Ivoire" | B="CIV" | F="Cuba" | G="CUB" | K="Afghanistan" | L="AFG" | Q="East Timor" | U="Romania" | AA="Montenegro" | AG="Ghana" | AL="HIV/AIDS - Extensively drug-resistant Tuberculosis with severe anemia" | AM="Tuberculosis, HIV infected and anemia, severe" | AN="(combined DW)" | AP="(0.353-0.64)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=27478250, H=2021, I=8.922, M=2074, O=0.79, R=0.5, T=52, Z=52, AE=0.83, AK=12, AO=0.495
    V:X,AB,AD  entered values: V=5206, W=5949, X=33339, AB=14.62, AD=9367  fmt [$$]#,##0
    Y  entered values: Y=19892812  fmt #,##0
    AC  =AB57*365.25   <- as written in AC57  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5339.955
    AF  entered values: AF=0.0219  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG57,U:U,0))/1,INDEX(AC:AC,MATCH(AG57,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG57,AA:AA,0))/1,INDEX(V:V,MATCH(AG57,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG57,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH57; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1289.8824
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[58] A="Croatia" | B="HRV" | F="Curacao" | G="CUW" | K="Afghanistan" | L="AFG" | Q="Ecuador" | U="Brazil" | AA="Bolivia" | AG="Greece" | AL="HIV/AIDS - Drug-susceptible Tuberculosis with moderate anemia" | AM="Tuberculosis, HIV infected and anemia, moderate" | AN="(combined DW)" | AP="(0.307-0.577)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=4060139, H=2021, I=11.401, M=2075, O=0.76, R=0.51, T=53, Z=53, AE=0.69, AK=3, AO=0.439
    V:X,AB,AD  entered values: V=4559, W=7654, X=15299, AB=14.02, AD=3415  fmt [$$]#,##0
    Y  entered values: Y=216422446  fmt #,##0
    AC  =AB58*365.25   <- as written in AC58  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5120.805
    AF  entered values: AF=0.0324  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG58,U:U,0))/1,INDEX(AC:AC,MATCH(AG58,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG58,AA:AA,0))/1,INDEX(V:V,MATCH(AG58,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG58,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH58; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10084.2573
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[59] A="Cuba" | B="CUB" | F="Cyprus" | G="CYP" | K="Afghanistan" | L="AFG" | Q="Egypt" | U="Saint Lucia" | AA="Costa Rica" | AG="Guatemala" | AL="HIV/AIDS - Multidrug-resistant Tuberculosis without extensive drug resistance with moderate anemia" | AM="Tuberculosis, HIV infected and anemia, moderate" | AN="(combined DW)" | AP="(0.307-0.577)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=11256373, H=2021, I=10.313, M=2076, O=0.74, R=0.29, T=54, Z=54, AE=0.81, AK=7, AO=0.439
    V:X,AB,AD  entered values: V=4519, W=6946, X=16132, AB=13.92, AD=12509  fmt [$$]#,##0
    Y  entered values: Y=180251  fmt #,##0
    AC  =AB59*365.25   <- as written in AC59  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=5084.28
    AF  entered values: AF=0.0101  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG59,U:U,0))/1,INDEX(AC:AC,MATCH(AG59,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG59,AA:AA,0))/1,INDEX(V:V,MATCH(AG59,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG59,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH59; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2165.49774
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[60] A="Curacao" | B="CUW" | F="Czechia" | G="CZE" | K="Afghanistan" | L="AFG" | Q="El Salvador" | U="Ukraine" | AA="Brazil" | AG="Guinea" | AL="HIV/AIDS - Extensively drug-resistant Tuberculosis with moderate anemia" | AM="Tuberculosis, HIV infected and anemia, moderate" | AN="(combined DW)" | AP="(0.307-0.577)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=190348, H=2021, I=9.892, M=2077, O=0.71, R=0.46, T=55, Z=55, AE=0.75, AK=11, AO=0.439
    V:X,AB,AD  entered values: V=4434, W=5010, X=13341, AB=13.49, AD=7519  fmt [$$]#,##0
    Y  entered values: Y=36744634  fmt #,##0
    AC  =AB60*365.25   <- as written in AC60  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4927.2225
    AF  entered values: AF=0.0461  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG60,U:U,0))/1,INDEX(AC:AC,MATCH(AG60,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG60,AA:AA,0))/1,INDEX(V:V,MATCH(AG60,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG60,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH60; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=870.0036
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[61] A="Cyprus" | B="CYP" | F="Democratic Republic of Congo" | G="COD" | K="Afghanistan" | L="AFG" | Q="Equatorial Guinea" | U="Serbia" | AA="Jordan" | AG="Guinea Bissau" | AL="Severe disfigurement and cardiovascular complications due to adult tertiary syphilis" | AM="Level 3 disfigurement and moderate infectious disease, acute episode" | AN="(combined DW)" | AP="(0.306-0.571)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=1244193, H=2021, I=42.049, M=2078, O=0.68, R=0.47, T=56, Z=56, AE=0.72, AK=36, AO=0.435
    V:X,AB,AD  entered values: V=4416, W=5252, X=19495, AB=13.39, AD=4406  fmt [$$]#,##0
    Y  entered values: Y=7149077  fmt #,##0
    AC  =AB61*365.25   <- as written in AC61  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4890.6975
    AF  entered values: AF=0.001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG61,U:U,0))/1,INDEX(AC:AC,MATCH(AG61,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG61,AA:AA,0))/1,INDEX(V:V,MATCH(AG61,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG61,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH61; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=388.8
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[62] A="Czechia" | B="CZE" | F="Denmark" | G="DNK" | K="Afghanistan" | L="AFG" | Q="Eritrea" | R="2017 0.36" | U="Iran" | AA="Serbia" | AG="Guyana" | AL="HIV/AIDS - Drug-susceptible Tuberculosis with mild anemia" | AM="Tuberculosis, HIV infected and anemia, mild" | AN="(combined DW)" | AP="(0.278-0.551)"
    C:D,H:I,M,O,T,Z,AE,AK,AO  entered values: C=2021, D=10510748, H=2021, I=10.807, M=2079, O=0.66, T=57, Z=57, AE=0.8, AK=2, AO=0.411
    V:X,AB,AD  entered values: V=4360, W=5924, X=12937, AB=13.2, AD=9215  fmt [$$]#,##0
    Y  entered values: Y=89172767  fmt #,##0
    AC  =AB62*365.25   <- as written in AC62  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4821.3
    AF  entered values: AF=0.0004  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG62,U:U,0))/1,INDEX(AC:AC,MATCH(AG62,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG62,AA:AA,0))/1,INDEX(V:V,MATCH(AG62,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG62,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH62; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1750.76496
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[63] A="Democratic Republic of Congo" | B="COD" | F="Djibouti" | G="DJI" | K="Afghanistan" | L="AFG" | Q="Estonia" | U="Thailand" | AA="Albania" | AG="Haiti" | AL="HIV/AIDS - Multidrug-resistant Tuberculosis without extensive drug resistance with mild anemia" | AM="Tuberculosis, HIV infected and anemia, mild" | AN="(combined DW)" | AP="(0.278-0.551)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=95894120, H=2021, I=22.205, M=2080, O=0.64, R=0.65, T=58, Z=58, AE=0.8, AK=6, AO=0.411
    V:X,AB,AD  entered values: V=4356, W=5670, X=19276, AB=13.08, AD=6494  fmt [$$]#,##0
    Y  entered values: Y=71801279  fmt #,##0
    AC  =AB63*365.25   <- as written in AC63  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4777.47
    AF  entered values: AF=0.0087  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG63,U:U,0))/1,INDEX(AC:AC,MATCH(AG63,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG63,AA:AA,0))/1,INDEX(V:V,MATCH(AG63,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG63,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH63; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1351.0752
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[64] A="Denmark" | B="DNK" | F="Dominica" | G="DMA" | K="Afghanistan" | L="AFG" | Q="Eswatini" | U="Paraguay" | AA="Saint Lucia" | AG="Honduras" | AL="HIV/AIDS - Extensively drug-resistant Tuberculosis with mild anemia" | AM="Tuberculosis, HIV infected and anemia, mild" | AN="(combined DW)" | AP="(0.278-0.551)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=5854246, H=2021, I=13.326, M=2081, O=0.61, R=0.41, T=59, Z=59, AE=0.72, AK=10, AO=0.411
    V:X,AB,AD  entered values: V=4334, W=6373, X=13246, AB=13.05, AD=9571  fmt [$$]#,##0
    Y  entered values: Y=6861524  fmt #,##0
    AC  =AB64*365.25   <- as written in AC64  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4766.5125
    AF  entered values: AF=0.0437  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG64,U:U,0))/1,INDEX(AC:AC,MATCH(AG64,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG64,AA:AA,0))/1,INDEX(V:V,MATCH(AG64,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG64,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH64; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1969.0857
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[65] A="Djibouti" | B="DJI" | F="Dominican Republic" | G="DOM" | K="Afghanistan" | L="AFG" | Q="Ethiopia" | U="Montenegro" | AA="Thailand" | AG="Hungary" | AL="HIV/AIDS - Drug-susceptible Tuberculosis without anemia" | AM="Tuberculosis, HIV infected" | AN="has a persistent cough and fever, shortness of breath, night sweats, weakness and fatigue and severe weight loss." | AP="(0.274-0.549)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=1105562, H=2021, I=18.432, M=2082, O=0.59, R=0.36, T=60, Z=60, AE=0.8, AK=1, AO=0.408
    V:X,AB,AD  entered values: V=4193, W=5123, X=24035, AB=12.89, AD=7233  fmt [$$]#,##0
    Y  entered values: Y=626485  fmt #,##0
    AC  =AB65*365.25   <- as written in AC65  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4708.0725
    AF  entered values: AF=0.0008  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG65,U:U,0))/1,INDEX(AC:AC,MATCH(AG65,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG65,AA:AA,0))/1,INDEX(V:V,MATCH(AG65,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG65,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH65; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=8392.39272
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[66] A="Dominica" | B="DMA" | F="East Timor" | G="TLS" | K="Afghanistan" | L="AFG" | Q="Fiji" | U="Dominican Republic" | AA="Mauritius" | AG="Iceland" | AL="HIV/AIDS - Multidrug-resistant Tuberculosis without extensive drug resistance without anemia" | AM="Tuberculosis, HIV infected" | AN="has a persistent cough and fever, shortness of breath, night sweats, weakness and fatigue and severe weight loss." | AP="(0.274-0.549)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=72435, H=2021, I=24.944, M=2083, O=0.56, R=0.41, T=61, Z=61, AE=0.8, AK=5, AO=0.408
    V:X,AB,AD  entered values: V=4060, W=5873, X=19227, AB=12.73, AD=8812  fmt [$$]#,##0
    Y  entered values: Y=11332972  fmt #,##0
    AC  =AB66*365.25   <- as written in AC66  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4649.6325
    AF  entered values: AF=0.0013  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG66,U:U,0))/1,INDEX(AC:AC,MATCH(AG66,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG66,AA:AA,0))/1,INDEX(V:V,MATCH(AG66,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG66,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH66; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=43953.29736
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[67] A="Dominican Republic" | B="DOM" | F="Ecuador" | G="ECU" | K="Afghanistan" | L="AFG" | Q="Finland" | U="North Macedonia" | AA="Ukraine" | AG="India" | AL="HIV/AIDS - Extensively drug-resistant Tuberculosis without anemia" | AM="Tuberculosis, HIV infected" | AN="has a persistent cough and fever, shortness of breath, night sweats, weakness and fatigue and severe weight loss." | AP="(0.274-0.549)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=11117873, H=2021, I=16.817, M=2084, O=0.54, R=0.98, T=62, Z=62, AE=0.77, AK=9, AO=0.408
    V:X,AB,AD  entered values: V=3857, W=4279, X=18107, AB=12.6, AD=4836  fmt [$$]#,##0
    Y  entered values: Y=2085679  fmt #,##0
    AC  =AB67*365.25   <- as written in AC67  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4602.15
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG67,U:U,0))/1,INDEX(AC:AC,MATCH(AG67,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG67,AA:AA,0))/1,INDEX(V:V,MATCH(AG67,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG67,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH67; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=352.36398
    E,J,N,P,S,AF,AI:AJ  EMPTY (no value, no formula)
[68] A="East Timor" | B="TLS" | F="Egypt" | G="EGY" | K="Afghanistan" | L="AFG" | Q="France" | U="Mauritius" | AA="North Macedonia" | AG="Iran" | AL="Severe disfigurement due to adult tertiary syphilis" | AM="Disfigurement, level 3" | AN="has an obvious physical deformity that makes others uncomfortable, which causes the person to avoid social contact, feel worried, sleep poorly, and think about suicide." | AP="(0.275-0.546)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=1320944, H=2021, I=22.558, M=2085, O=0.51, R=0.86, T=63, Z=63, AE=0.77, AK=32, AO=0.405
    V:X,AB,AD  entered values: V=3832, W=4969, X=23882, AB=12.4, AD=6721  fmt [$$]#,##0
    Y  entered values: Y=1300557  fmt #,##0
    AC  =AB68*365.25   <- as written in AC68  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4529.1
    AF  entered values: AF=0.0332  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG68,U:U,0))/1,INDEX(AC:AC,MATCH(AG68,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG68,AA:AA,0))/1,INDEX(V:V,MATCH(AG68,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG68,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH68; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2061.1455
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[69] A="Ecuador" | B="ECU" | F="El Salvador" | G="SLV" | K="Afghanistan" | L="AFG" | Q="Gabon" | U="Peru" | AA="Paraguay" | AG="Iraq" | AL="Severe skin disease without itch due to onchocerciasis" | AM="Disfigurement, level 3" | AN="has an obvious physical deformity that makes others uncomfortable, which causes the person to avoid social contact, feel worried, sleep poorly, and think about suicide." | AP="(0.275-0.546)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=17797736, H=2021, I=16.025, M=2086, O=0.48, R=0.57, T=64, Z=64, AE=0.72, AK=198, AO=0.405
    V:X,AB,AD  entered values: V=3678, W=4977, X=13416, AB=12.31, AD=5400  fmt [$$]#,##0
    Y  entered values: Y=34352719  fmt #,##0
    AC  =AB69*365.25   <- as written in AC69  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4496.2275
    AF  entered values: AF=0.0095  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG69,U:U,0))/1,INDEX(AC:AC,MATCH(AG69,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG69,AA:AA,0))/1,INDEX(V:V,MATCH(AG69,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG69,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH69; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2523.12858
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[70] A="Egypt" | B="EGY" | F="Equatorial Guinea" | G="GNQ" | K="Afghanistan" | L="AFG" | Q="Gambia" | U="Kazakhstan" | AA="Palestine" | AG="Ireland" | AL="Severe motor impairment due to malaria" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=109262184, H=2021, I=30.498, M=2087, O=0.46, R=0.34, T=65, Z=65, AE=0.72, AK=98, AO=0.402
    V:X,AB,AD  entered values: V=3661, W=4313, X=27517, AB=11.42, AD=3664  fmt [$$]#,##0
    Y  entered values: Y=19606633  fmt #,##0
    AC  =AB70*365.25   <- as written in AC70  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4171.155
    AF  entered values: AF=0.0089  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG70,U:U,0))/1,INDEX(AC:AC,MATCH(AG70,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG70,AA:AA,0))/1,INDEX(V:V,MATCH(AG70,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG70,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH70; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=28359.51858
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[71] A="El Salvador" | B="SLV" | F="Eritrea" | G="ERI" | K="Afghanistan" | L="AFG" | Q="Georgia" | U="Bolivia" | AA="Tunisia" | AG="Israel" | AL="Symptomatic HIV with severe anemia" | AM="HIV cases, symptomatic, pre-AIDS and anemia, severe" | AN="(combined DW)" | AP="(0.269-0.505)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=6314165, H=2021, I=28.624, M=2088, O=0.44, R=0.3, T=66, Z=66, AE=0.73, AK=21, AO=0.381
    V:X,AB,AD  entered values: V=3631, W=4787, X=9110, AB=11.38, AD=3924  fmt [$$]#,##0
    Y  entered values: Y=12388571  fmt #,##0
    AC  =AB71*365.25   <- as written in AC71  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=4156.545
    AF  entered values: AF=0.0022  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG71,U:U,0))/1,INDEX(AC:AC,MATCH(AG71,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG71,AA:AA,0))/1,INDEX(V:V,MATCH(AG71,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG71,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH71; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=26988.6414
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[72] A="Equatorial Guinea" | B="GNQ" | F="Estonia" | G="EST" | K="Afghanistan" | L="AFG" | Q="Germany" | U="Ecuador" | AA="Vietnam" | AG="Italy" | AL="Moderate motor plus cognitive impairment with blindness due to malaria" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=1634473, H=2021, I=10.277, M=2089, O=0.42, R=0.88, T=67, Z=67, AE=0.7, AK=107, AO=0.351
    V:X,AB,AD  entered values: V=3525, W=5046, X=11878, AB=10.92, AD=3694  fmt [$$]#,##0
    Y  entered values: Y=18190484  fmt #,##0
    AC  =AB72*365.25   <- as written in AC72  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3988.53
    AF  entered values: AF=0.0135  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG72,U:U,0))/1,INDEX(AC:AC,MATCH(AG72,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG72,AA:AA,0))/1,INDEX(V:V,MATCH(AG72,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG72,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH72; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=21319.58598
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[73] A="Eritrea" | B="ERI" | F="Eswatini" | G="SWZ" | K="Afghanistan" | L="AFG" | Q="Ghana" | U="Tunisia" | AA="China" | AG="Côte d'Ivoire" | AL="Moderate motor plus cognitive impairment with blindness due to malaria" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=3620324, H=2021, I=24.134, M=2090, O=0.4, R=0.4, T=68, Z=68, AE=0.77, AK=108, AO=0.351
    V:X,AB,AD  entered values: V=3366, W=4076, X=11231, AB=10.72, AD=12556  fmt [$$]#,##0
    Y  entered values: Y=12458223  fmt #,##0
    AC  =AB73*365.25   <- as written in AC73  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3915.48
    AF  entered values: AF=0.002  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG73,U:U,0))/1,INDEX(AC:AC,MATCH(AG73,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG73,AA:AA,0))/1,INDEX(V:V,MATCH(AG73,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG73,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH73; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1080.4068
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[74] A="Estonia" | B="EST" | F="Ethiopia" | G="ETH" | K="Afghanistan" | L="AFG" | Q="Greece" | U="Mexico" | AA="Dominican Republic" | AG="Jamaica" | AL="Drug-susceptible tuberculosis" | AM="Tuberculosis, not HIV infected" | AN="has a persistent cough and fever, is short of breath, feels weak, and has lost a lot of weight." | AP="(0.224-0.454)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=1328704, H=2021, I=32.383, M=2091, O=0.37, R=0.65, T=69, Z=69, AE=0.77, AK=64, AO=0.333
    V:X,AB,AD  entered values: V=3315, W=4929, X=20944, AB=10.63, AD=8604  fmt [$$]#,##0
    Y  entered values: Y=128455567  fmt #,##0
    AC  =AB74*365.25   <- as written in AC74  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3882.6075
    AF  entered values: AF=0.0057  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG74,U:U,0))/1,INDEX(AC:AC,MATCH(AG74,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG74,AA:AA,0))/1,INDEX(V:V,MATCH(AG74,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG74,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH74; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3129.2331
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[75] A="Eswatini" | B="SWZ" | F="Europe (UN)" | K="Afghanistan" | L="AFG" | Q="Grenada" | U="Colombia" | AA="Moldova" | AG="Japan" | AL="Multidrug-resistant tuberculosis without extensive drug resistance" | AM="Tuberculosis, not HIV infected" | AN="has a persistent cough and fever, is short of breath, feels weak, and has lost a lot of weight." | AP="(0.224-0.454)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=1192273, H=2021, I=9.241, M=2092, O=0.35, R=0.6, T=70, Z=70, AE=0.77, AK=65, AO=0.333
    V:X,AB,AD  entered values: V=3259, W=5201, X=16012, AB=10.52, AD=5315  fmt [$$]#,##0
    Y  entered values: Y=52085168  fmt #,##0
    AC  =AB75*365.25   <- as written in AC75  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3842.43
    AF  entered values: AF=0.0002  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG75,U:U,0))/1,INDEX(AC:AC,MATCH(AG75,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG75,AA:AA,0))/1,INDEX(V:V,MATCH(AG75,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG75,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH75; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=26598.73398
    E,G,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[76] A="Ethiopia" | B="ETH" | F="Falkland Islands" | G="FLK" | K="Afghanistan" | L="AFG" | Q="Guatemala" | U="Azerbaijan" | AA="Kazakhstan" | AG="Jordan" | AL="Extensively drug-resistant tuberculosis" | AM="Tuberculosis, not HIV infected" | AN="has a persistent cough and fever, is short of breath, feels weak, and has lost a lot of weight." | AP="(0.224-0.454)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=120283024, H=2021, I=11.299, M=2093, O=0.33, R=0.51, T=71, Z=71, AE=0.81, AK=66, AO=0.333
    V:X,AB,AD  entered values: V=3193, W=3851, X=15041, AB=10.42, AD=10041  fmt [$$]#,##0
    Y  entered values: Y=10412651  fmt #,##0
    AC  =AB76*365.25   <- as written in AC76  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3805.905
    AF  entered values: AF=0.0001  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG76,U:U,0))/1,INDEX(AC:AC,MATCH(AG76,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG76,AA:AA,0))/1,INDEX(V:V,MATCH(AG76,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG76,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH76; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3093.8232
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[77] A="Europe" | F="Faroe Islands" | G="FRO" | K="Afghanistan" | L="AFG" | Q="Guinea" | U="Jordan" | AA="Iran" | AG="Kazakhstan" | AL="Gastrointestinal bleeding due to typhoid" | AM="Gastric bleeding" | AN="vomits blood and feels nauseous." | AP="(0.209-0.462)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=746417727, H=2021, I=15.383, M=2094, O=0.32, R=0.41, T=72, Z=72, AE=0.77, AK=87, AO=0.325
    V:X,AB  entered values: V=3185, W=4025, X=10517, AB=10.31  fmt [$$]#,##0
    Y  entered values: Y=11337052  fmt #,##0
    AC  =AB77*365.25   <- as written in AC77  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3765.7275
    AF  entered values: AF=0.0074  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG77,U:U,0))/1,INDEX(AC:AC,MATCH(AG77,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG77,AA:AA,0))/1,INDEX(V:V,MATCH(AG77,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG77,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH77; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2677.65264
    E,J,N,P,S,AD,AI:AJ  EMPTY (no value, no formula)
[78] A="Europe (UN)" | F="Fiji" | G="FJI" | K="Afghanistan" | L="AFG" | Q="Guinea Bissau" | U="Vietnam" | AA="Trinidad and Tobago" | AG="Kenya" | AL="Hematemesis due to schistosomiasis" | AM="Gastric bleeding" | AN="vomits blood and feels nauseous." | AP="(0.209-0.462)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=745173760, H=2021, I=19.345, M=2095, O=0.3, R=0.4, T=73, Z=73, AE=0.81, AK=178, AO=0.325
    V:X,AB,AD  entered values: V=3149, W=3881, X=8397, AB=10.17, AD=15243  fmt [$$]#,##0
    Y  entered values: Y=98858950  fmt #,##0
    AC  =AB78*365.25   <- as written in AC78  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3714.5925
    AF  entered values: AF=0.0028  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG78,U:U,0))/1,INDEX(AC:AC,MATCH(AG78,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG78,AA:AA,0))/1,INDEX(V:V,MATCH(AG78,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG78,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH78; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=781.848
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[79] A="European Union (27)" | F="Finland" | G="FIN" | K="Afghanistan" | L="AFG" | Q="Guyana" | U="Moldova" | AA="Jamaica" | AG="Kiribati" | AL="Severe pelvic inflammatory diseases due to chlamydial infection" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=445051201, H=2021, I=8.481, M=2096, O=0.28, R=0.42, T=74, Z=74, AE=0.71, AK=45, AO=0.324
    V:X,AB,AD  entered values: V=3133, W=3590, X=13626, AB=9.95, AD=4587  fmt [$$]#,##0
    Y  entered values: Y=3435931  fmt #,##0
    AC  =AB79*365.25   <- as written in AC79  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3634.2375
    AF  entered values: AF=0.018  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG79,U:U,0))/1,INDEX(AC:AC,MATCH(AG79,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG79,AA:AA,0))/1,INDEX(V:V,MATCH(AG79,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG79,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH79; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2233.5
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[80] A="Falkland Islands" | B="FLK" | F="France" | G="FRA" | K="Afghanistan" | L="AFG" | Q="Haiti" | U="El Salvador" | AA="El Salvador" | AG="Kyrgyzstan" | AL="Severe pelvic inflammatory diseases due to gonococcal infection" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=3786, H=2021, I=10.496, M=2097, O=0.25, R=0.58, T=75, Z=75, AE=0.68, AK=50, AO=0.324
    V:X,AB,AD  entered values: V=3095, W=3989, X=9164, AB=9.89, AD=4409  fmt [$$]#,##0
    Y  entered values: Y=6364943  fmt #,##0
    AC  =AB80*365.25   <- as written in AC80  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3612.3225
    AF  entered values: AF=0.0125  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG80,U:U,0))/1,INDEX(AC:AC,MATCH(AG80,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG80,AA:AA,0))/1,INDEX(V:V,MATCH(AG80,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG80,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH80; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=925.69104
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[81] A="Faroe Islands" | B="FRO" | F="French Guiana" | G="GUF" | K="Afghanistan" | L="AFG" | Q="Honduras" | U="Jamaica" | AA="Gabon" | AG="Laos" | AL="Severe pelvic inflammatory diseases due to other sexually transmitted diseases" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=52915, H=2021, I=25.249, M=2098, O=0.24, R=0.45, T=76, Z=76, AE=0.71, AK=61, AO=0.324
    V:X,AB,AD  entered values: V=2899, W=4429, X=10193, AB=9.67, AD=8017  fmt [$$]#,##0
    Y  entered values: Y=2825544  fmt #,##0
    AC  =AB81*365.25   <- as written in AC81  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3531.9675
    AF  entered values: AF=0.0342  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG81,U:U,0))/1,INDEX(AC:AC,MATCH(AG81,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG81,AA:AA,0))/1,INDEX(V:V,MATCH(AG81,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG81,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH81; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=773.97288
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[82] A="Fiji" | B="FJI" | F="French Polynesia" | G="PYF" | K="Afghanistan" | L="AFG" | Q="Hong Kong" | U="Trinidad And Tobago" | AA="Iraq" | AG="Latvia" | AL="Intestinal perforation due to typhoid" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=924615, H=2021, I=12.759, M=2099, O=0.22, R=0.76, T=77, Z=77, AE=0.69, AK=88, AO=0.324
    V:X,AB,AD  entered values: V=2868, W=3711, X=27334, AB=9.61, AD=5048  fmt [$$]#,##0
    Y  entered values: Y=1534937  fmt #,##0
    AC  =AB82*365.25   <- as written in AC82  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3510.0525
    AF  entered values: AF=0.0126  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG82,U:U,0))/1,INDEX(AC:AC,MATCH(AG82,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG82,AA:AA,0))/1,INDEX(V:V,MATCH(AG82,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG82,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH82; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10462.2408
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[83] A="Finland" | B="FIN" | F="Gabon" | G="GAB" | K="Afghanistan" | L="AFG" | Q="Hungary" | U="Mongolia" | AA="Mexico" | AG="Lebanon" | AL="Symptomatic HIV with moderate anemia" | AM="HIV cases, symptomatic, pre-AIDS and anemia, moderate" | AN="(combined DW)" | AP="(0.217-0.418)"
    C:D,H:I,M,O,R,T,Z,AE,AK,AO  entered values: C=2021, D=5535982, H=2021, I=27.142, M=2100, O=0.2, R=0.51, T=78, Z=78, AE=0.76, AK=20, AO=0.312
    V:X,AB,AD  entered values: V=2800, W=3409, X=12861, AB=9.55, AD=9926  fmt [$$]#,##0
    Y  entered values: Y=3447157  fmt #,##0
    AC  =AB83*365.25   <- as written in AC83  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3488.1375
    AF  entered values: AF=0.0174  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG83,U:U,0))/1,INDEX(AC:AC,MATCH(AG83,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG83,AA:AA,0))/1,INDEX(V:V,MATCH(AG83,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG83,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH83; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4897.13256
    E,J,N,P,S,AI:AJ  EMPTY (no value, no formula)
[84] A="France" | B="FRA" | F="Gambia" | G="GMB" | Q="Iceland" | U="Tonga" | AA="Marshall Islands" | AG="Lesotho" | AL="Guillain-BarrÃ© syndrome due to lower respiratory infections" | AM="Spinal cord lesion below neck level (treated)" | AN="is paralyzed from the waist down, cannot feel or move the legs and has difficulties with urine and bowel control. The person uses a wheelchair to move around." | AP="(0.198-0.414)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=64531448, H=2021, I=33.257, R=1.19, T=79, Z=79, AE=0.64, AK=67, AO=0.296
    V:X,AB,AD  entered values: V=2782, W=3677, X=6665, AB=9.21, AD=4171  fmt [$$]#,##0
    Y  entered values: Y=107773  fmt #,##0
    AC  =AB84*365.25   <- as written in AC84  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3363.9525
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG84,U:U,0))/1,INDEX(AC:AC,MATCH(AG84,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG84,AA:AA,0))/1,INDEX(V:V,MATCH(AG84,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG84,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH84; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1004.10504
    E,J:P,S,AF,AI:AJ  EMPTY (no value, no formula)
[85] A="French Guiana" | B="GUF" | F="Georgia" | G="GEO" | Q="India" | U="Gabon" | AA="Ecuador" | AG="Liberia" | AL="Guillain-BarrÃ© syndrome due to upper respiratory infections" | AM="Spinal cord lesion below neck level (treated)" | AN="is paralyzed from the waist down, cannot feel or move the legs and has difficulties with urine and bowel control. The person uses a wheelchair to move around." | AP="(0.198-0.414)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=297462, H=2021, I=13.412, R=0.31, T=80, Z=80, AE=0.74, AK=70, AO=0.296
    V:X,AB,AD  entered values: V=2779, W=3544, X=15611, AB=9.16, AD=5935  fmt [$$]#,##0
    Y  entered values: Y=2436566  fmt #,##0
    AC  =AB85*365.25   <- as written in AC85  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3345.69
    AF  entered values: AF=0.0358  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG85,U:U,0))/1,INDEX(AC:AC,MATCH(AG85,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG85,AA:AA,0))/1,INDEX(V:V,MATCH(AG85,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG85,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH85; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=778.0506
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[86] A="French Polynesia" | B="PYF" | F="Germany" | G="DEU" | Q="Indonesia" | U="Morocco" | AA="Venezuela" | AG="Lithuania" | AL="Guillain-BarrÃ© syndrome due to diarrheal diseases" | AM="Spinal cord lesion below neck level (treated)" | AN="is paralyzed from the waist down, cannot feel or move the legs and has difficulties with urine and bowel control. The person uses a wheelchair to move around." | AP="(0.198-0.414)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=304038, H=2021, I=9.167, R=0.33, T=81, Z=81, AE=0.69, AK=83, AO=0.296
    V:X,AB  entered values: V=2716, W=3721, X=7826, AB=8.49  fmt [$$]#,##0
    Y  entered values: Y=37840044  fmt #,##0
    AC  =AB86*365.25   <- as written in AC86  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3100.9725
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG86,U:U,0))/1,INDEX(AC:AC,MATCH(AG86,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG86,AA:AA,0))/1,INDEX(V:V,MATCH(AG86,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG86,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH86; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10391.6241
    E,J:P,S,AD,AF,AI:AJ  EMPTY (no value, no formula)
[87] A="Gabon" | B="GAB" | F="Ghana" | G="GHA" | Q="Iran" | U="Venezuela" | AA="Bhutan" | AG="Luxembourg" | AL="Symptomatic HIV with mild anemia" | AM="HIV cases, symptomatic, pre-AIDS and anemia, mild" | AN="(combined DW)" | AP="(0.189-0.379)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=2341185, H=2021, I=27.548, R=0.25, T=82, Z=82, AE=0.67, AK=19, AO=0.277
    V:X,AB  entered values: V=2710, W=3741, X=17527, AB=8.26  fmt [$$]#,##0
    Y  entered values: Y=28838499  fmt #,##0
    AC  =AB87*365.25   <- as written in AC87  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=3016.965
    AF  entered values: AF=0.0066  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG87,U:U,0))/1,INDEX(AC:AC,MATCH(AG87,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG87,AA:AA,0))/1,INDEX(V:V,MATCH(AG87,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG87,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH87; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=52406.12856
    E,J:P,S,AD,AI:AJ  EMPTY (no value, no formula)
[88] A="Gambia" | B="GMB" | F="Gibraltar" | G="GIB" | Q="Iraq" | U="Nicaragua" | AA="Suriname" | AG="Madagascar" | AL="Symptomatic HIV without anemia" | AM="HIV cases, symptomatic, pre-AIDS" | AN="has weight loss, fatigue, and frequent infections." | AP="(0.184-0.377)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=2639922, H=2021, I=10.714, R=0.49, T=83, Z=83, AE=0.73, AK=13, AO=0.274
    V:X,AB,AD  entered values: V=2697, W=3913, X=5646, AB=8.14, AD=4836  fmt [$$]#,##0
    Y  entered values: Y=7046310  fmt #,##0
    AC  =AB88*365.25   <- as written in AC88  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2973.135
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG88,U:U,0))/1,INDEX(AC:AC,MATCH(AG88,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG88,AA:AA,0))/1,INDEX(V:V,MATCH(AG88,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG88,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH88; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=249.50784
    E,J:P,S,AF,AI:AJ  EMPTY (no value, no formula)
[89] A="Georgia" | B="GEO" | F="Greece" | G="GRC" | Q="Ireland" | U="Algeria" | AA="Kosovo" | AG="Malawi" | AL="Severe malaria with severe anemia" | AM="Infectious disease, acute episode, severe, with severe anemia" | AN="(combined DW)" | AP="(0.184-0.359)"
    C:D,H:I,R,T,Z,AK,AO  entered values: C=2021, D=3757984, H=2021, I=7.565, R=0.93, T=84, Z=84, AK=142, AO=0.262
    V:X,AB  entered values: V=2612, W=2996, X=12019, AB=8.11  fmt [$$]#,##0
    Y  entered values: Y=45606480  fmt #,##0
    AC  =AB89*365.25   <- as written in AC89  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2962.1775
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG89,U:U,0))/1,INDEX(AC:AC,MATCH(AG89,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG89,AA:AA,0))/1,INDEX(V:V,MATCH(AG89,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG89,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH89; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=400.86774
    E,J:P,S,AD:AF,AI:AJ  EMPTY (no value, no formula)
[90] A="Germany" | B="DEU" | F="Greenland" | G="GRL" | Q="Israel" | U="Albania" | AA="Mongolia" | AG="Malaysia" | AL="Severe diarrheal diseases" | AM="Diarrhea, severe" | AN="has diarrhea three or more times a day with severe belly cramps. The person is very thirsty and feels nauseous and tired." | AP="(0.164-0.348)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=83408560, H=2021, I=14.388, R=1.18, T=85, Z=85, AE=0.74, AK=86, AO=0.247
    V:X,AB,AD  entered values: V=2578, W=3141, X=14648, AB=8.1, AD=4535  fmt [$$]#,##0
    Y  entered values: Y=2832439  fmt #,##0
    AC  =AB90*365.25   <- as written in AC90  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2958.525
    AF  entered values: AF=0.0024  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG90,U:U,0))/1,INDEX(AC:AC,MATCH(AG90,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG90,AA:AA,0))/1,INDEX(V:V,MATCH(AG90,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG90,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH90; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5826.07032
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[91] A="Ghana" | B="GHA" | F="Grenada" | G="GRD" | Q="Italy" | U="Samoa" | AA="Nicaragua" | AG="Maldives" | AL="Neurological problems and cardiovascular complications due to adult tertiary syphilis" | AM="Moderate motor plus cognitive impairments and moderate infectious disease, acute episode" | AN="(combined DW)" | AP="(0.168-0.333)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=32833036, H=2021, I=15.961, R=0.77, T=86, Z=86, AE=0.67, AK=35, AO=0.243
    V:X,AB,AD  entered values: V=2537, W=3418, X=6795, AB=8.07, AD=2091  fmt [$$]#,##0
    Y  entered values: Y=225681  fmt #,##0
    AC  =AB91*365.25   <- as written in AC91  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2947.5675
    AF  entered values: AF=0.0345  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG91,U:U,0))/1,INDEX(AC:AC,MATCH(AG91,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG91,AA:AA,0))/1,INDEX(V:V,MATCH(AG91,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG91,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH91; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5558.163
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[92] A="Gibraltar" | B="GIB" | F="Guadeloupe" | G="GLP" | Q="Jamaica" | U="Fiji" | AA="Azerbaijan" | AG="Mali" | AL="Moderate motor impairment with blindness due to malaria" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=32698, H=2021, I=11.268, R=0.49, T=87, Z=87, AE=0.75, AK=99, AO=0.236
    V:X,AB,AD  entered values: V=2460, W=3261, X=14289, AB=8.06, AD=5384  fmt [$$]#,##0
    Y  entered values: Y=936375  fmt #,##0
    AC  =AB92*365.25   <- as written in AC92  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2943.915
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG92,U:U,0))/1,INDEX(AC:AC,MATCH(AG92,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG92,AA:AA,0))/1,INDEX(V:V,MATCH(AG92,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG92,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH92; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=733.90008
    E,J:P,S,AF,AI:AJ  EMPTY (no value, no formula)
[93] A="Greece" | B="GRC" | F="Guam" | G="GUM" | Q="Japan" | U="Bhutan" | AA="Algeria" | AG="Malta" | AL="Atrial fibrillation and flutter due to Chagas disease" | AM="Cardiac conduction disorders and cardiac dysrhythmias" | AN="has periods of rapid and irregular heartbeats and occasional fainting." | AP="(0.151-0.312)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=10445368, H=2021, I=16.376, R=0.91, T=88, Z=88, AE=0.75, AK=159, AO=0.224
    V:X,AB,AD  entered values: V=2446, W=3189, X=12355, AB=8.04, AD=3765  fmt [$$]#,##0
    Y  entered values: Y=787424  fmt #,##0
    AC  =AB93*365.25   <- as written in AC93  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2936.61
    AF  entered values: AF=0.0032  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG93,U:U,0))/1,INDEX(AC:AC,MATCH(AG93,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG93,AA:AA,0))/1,INDEX(V:V,MATCH(AG93,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG93,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH93; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=21257.56278
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[94] A="Greenland" | B="GRL" | F="Guatemala" | G="GTM" | Q="Jordan" | U="Sri Lanka" | AA="Peru" | AG="Mauritania" | AL="HIV/AIDS with antiretroviral treatment with severe anemia" | AM="HIV/AIDS cases, receiving ARV treatment and anemia, severe" | AN="(combined DW)" | AP="(0.148-0.295)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=56266, H=2021, I=21.12, R=0.4, T=89, Z=89, AE=0.76, AK=28, AO=0.215
    V:X,AB,AD  entered values: V=2277, W=3162, X=13656, AB=7.93, AD=6692  fmt [$$]#,##0
    Y  entered values: Y=21893579  fmt #,##0
    AC  =AB94*365.25   <- as written in AC94  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2896.4325
    AF  entered values: AF=0.0219  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG94,U:U,0))/1,INDEX(AC:AC,MATCH(AG94,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG94,AA:AA,0))/1,INDEX(V:V,MATCH(AG94,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG94,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH94; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1354.4442
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[95] A="Grenada" | B="GRD" | F="Guernsey" | G="GGY" | Q="Kazakhstan" | U="Georgia" | AA="Colombia" | AG="Mauritius" | AL="Neurological problems due to adult tertiary syphilis" | AM="Motor plus cognitive impairments, moderate" | AN="has some difficulty in moving around, holding objects, dressing and sitting upright, but can walk without help. The person has low intelligence and is slow in learning to speak and to do simple tasks." | AP="(0.134-0.29)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=124624, H=2021, I=9.734, R=0.36, T=90, Z=90, AE=0.75, AK=33, AO=0.203
    V:X,AB,AD  entered values: V=2273, W=2814, X=15655, AB=7.8, AD=6131  fmt [$$]#,##0
    Y  entered values: Y=3728282  fmt #,##0
    AC  =AB95*365.25   <- as written in AC95  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2848.95
    AF  entered values: AF=0.0494  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG95,U:U,0))/1,INDEX(AC:AC,MATCH(AG95,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG95,AA:AA,0))/1,INDEX(V:V,MATCH(AG95,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG95,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH95; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3327.2424
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[96] A="Guadeloupe" | B="GLP" | F="Guinea" | G="GIN" | Q="Kenya" | U="Armenia" | AA="Morocco" | AG="Mexico" | AL="Moderate malaria with severe anemia" | AM="Infectious disease, acute episode, moderate, with severe anemia" | AN="(combined DW)" | AP="(0.133-0.263)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=396057, H=2021, I=34.425, R=0.4, T=91, Z=91, AE=0.68, AK=148, AO=0.192
    V:X,AB,AD  entered values: V=2216, W=2810, X=14257, AB=7.71, AD=3497  fmt [$$]#,##0
    Y  entered values: Y=2777970  fmt #,##0
    AC  =AB96*365.25   <- as written in AC96  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2816.0775
    AF  entered values: AF=0.006  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG96,U:U,0))/1,INDEX(AC:AC,MATCH(AG96,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG96,AA:AA,0))/1,INDEX(V:V,MATCH(AG96,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG96,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH96; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3384.255
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[97] A="Guam" | B="GUM" | F="Guinea-Bissau" | G="GNB" | Q="Kiribati" | U="Tuvalu" | AA="Syria" | AG="Micronesia" | AL="Moderate diarrheal diseases" | AM="Diarrhea, moderate" | AN="has diarrhea three or more times a day, with painful cramps in the belly and feeling thirsty" | AP="(0.125-0.264)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=170546, H=2021, I=31.087, R=0.75, T=92, Z=92, AE=0.58, AK=85, AO=0.188
    V:X,AB  entered values: V=2099, W=2802, X=4470, AB=6.95  fmt [$$]#,##0
    Y  entered values: Y=11396  fmt #,##0
    AC  =AB97*365.25   <- as written in AC97  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2538.4875
    AF  entered values: AF=0.3457  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG97,U:U,0))/1,INDEX(AC:AC,MATCH(AG97,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG97,AA:AA,0))/1,INDEX(V:V,MATCH(AG97,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG97,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH97; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2872.97388
    E,J:P,S,AD,AI:AJ  EMPTY (no value, no formula)
[98] A="Guatemala" | B="GTM" | F="Guyana" | G="GUY" | Q="Kosovo" | U="Guatemala" | AA="Honduras" | AG="Moldova" | AL="Vertigo with moderate hearing loss and ringing due to chronic otitis media" | AM="Vertigo with moderate hearing loss and ringing" | AP="(0.12-0.247)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=17608484, H=2021, I=20.298, R=0.4, T=93, Z=93, AE=0.62, AK=82, AO=0.179
    V:X,AB,AD  entered values: V=2036, W=3103, X=9019, AB=6.93, AD=2831  fmt [$$]#,##0
    Y  entered values: Y=18092026  fmt #,##0
    AC  =AB98*365.25   <- as written in AC98  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2531.1825
    AF  entered values: AF=0.1478  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG98,U:U,0))/1,INDEX(AC:AC,MATCH(AG98,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG98,AA:AA,0))/1,INDEX(V:V,MATCH(AG98,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG98,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH98; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2323.40496
    E,J:P,S,AI:AJ,AN  EMPTY (no value, no formula)
[99] A="Guernsey" | B="GGY" | F="Haiti" | G="HTI" | Q="Kuwait" | U="Guyana" | AA="Nauru" | AG="Mongolia" | AL="Severe heart failure due to Chagas disease" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    C:D,H:I,R,T,Z,AK,AO  entered values: C=2021, D=63092, H=2021, I=23.498, R=0.52, T=94, Z=94, AK=162, AO=0.179
    V:X,AB,AD  entered values: V=2003, W=2729, X=13661, AB=6.68, AD=12252  fmt [$$]#,##0
    Y  entered values: Y=813834  fmt #,##0
    AC  =AB99*365.25   <- as written in AC99  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2439.87
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG99,U:U,0))/1,INDEX(AC:AC,MATCH(AG99,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG99,AA:AA,0))/1,INDEX(V:V,MATCH(AG99,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG99,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH99; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2061.6552
    E,J:P,S,AE:AF,AI:AJ  EMPTY (no value, no formula)
[100] A="Guinea" | B="GIN" | F="High-income countries" | Q="Kyrgyzstan" | U="Syria" | AA="Fiji" | AG="Montenegro" | AL="Severe malaria with moderate anemia" | AM="Infectious disease, acute episode, severe, with moderate anemia" | AN="(combined DW)" | AP="(0.122-0.247)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=13531909, H=2021, I=9.79, R=0.24, T=95, Z=95, AE=0.73, AK=141, AO=0.178
    V:W,AB,AD  entered values: V=1996, W=2606, AB=6.64, AD=5086  fmt [$$]#,##0
    Y  entered values: Y=23227014  fmt #,##0
    AC  =AB100*365.25   <- as written in AC100  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2425.26
    AF  entered values: AF=0.0021  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG100,U:U,0))/1,INDEX(AC:AC,MATCH(AG100,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG100,AA:AA,0))/1,INDEX(V:V,MATCH(AG100,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG100,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH100; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3814.46124
    E,G,J:P,S,X,AI:AJ  EMPTY (no value, no formula)
[101] A="Guinea-Bissau" | B="GNB" | F="Honduras" | G="HND" | Q="Laos" | U="Tajikistan" | AA="Armenia" | AG="Morocco" | AL="Early HIV with severe anemia" | AM="Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.109-0.22)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=2060730, H=2021, I=21.071, R=0.29, T=96, Z=96, AE=0.76, AK=18, AO=0.159
    V:X,AB,AD  entered values: V=1994, W=2437, X=3529, AB=6.62, AD=4670  fmt [$$]#,##0
    Y  entered values: Y=10143543  fmt #,##0
    AC  =AB101*365.25   <- as written in AC101  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2417.955
    AF  entered values: AF=0.0108  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG101,U:U,0))/1,INDEX(AC:AC,MATCH(AG101,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG101,AA:AA,0))/1,INDEX(V:V,MATCH(AG101,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG101,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH101; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2370.18666
    E,J:P,S,AI:AJ,AN  EMPTY (no value, no formula)
[102] A="Guyana" | B="GUY" | F="Hong Kong" | G="HKG" | Q="Latvia" | U="Namibia" | AA="Sri Lanka" | AG="Mozambique" | AL="Mild malaria with severe anemia" | AM="Infectious disease, acute episode, mild, with severe anemia" | AN="(combined DW)" | AP="(0.105-0.214)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=804571, H=2021, I=5.727, R=0.6, T=97, Z=97, AE=0.78, AK=145, AO=0.154
    V:X,AB,AD  entered values: V=1962, W=4023, X=10063, AB=6.59, AD=3815  fmt [$$]#,##0
    Y  entered values: Y=2604172  fmt #,##0
    AC  =AB102*365.25   <- as written in AC102  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2406.9975
    AF  entered values: AF=0.0057  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG102,U:U,0))/1,INDEX(AC:AC,MATCH(AG102,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG102,AA:AA,0))/1,INDEX(V:V,MATCH(AG102,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG102,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH102; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=396.8352
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[103] A="Haiti" | B="HTI" | F="Hungary" | G="HUN" | Q="Lebanon" | U="Honduras" | AA="Guatemala" | AG="Myanmar" | AL="Severe anemia due to malaria parasitemia (PfPR)" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=11447575, H=2021, I=9.474, R=0.29, T=98, Z=98, AE=0.63, AK=153, AO=0.149
    V:X,AB,AD  entered values: V=1959, W=3109, X=5981, AB=6.17, AD=5026  fmt [$$]#,##0
    Y  entered values: Y=10593798  fmt #,##0
    AC  =AB103*365.25   <- as written in AC103  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2253.5925
    AF  entered values: AF=0.0664  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG103,U:U,0))/1,INDEX(AC:AC,MATCH(AG103,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG103,AA:AA,0))/1,INDEX(V:V,MATCH(AG103,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG103,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH103; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1050.06618
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[104] A="High-income countries" | F="Iceland" | G="ISL" | Q="Lesotho" | U="Iraq" | AA="Guyana" | AG="Namibia" | AL="Severe anemia due to malaria vivax (PvPR)" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=1219584303, H=2021, I=12.356, R=0.43, T=99, Z=99, AE=0.71, AK=154, AO=0.149
    V:X,AB,AD  entered values: V=1951, W=2293, X=11362, AB=6.04, AD=9375  fmt [$$]#,##0
    Y  entered values: Y=45504560  fmt #,##0
    AC  =AB104*365.25   <- as written in AC104  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2206.11
    AF  entered values: AF=0.0601  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG104,U:U,0))/1,INDEX(AC:AC,MATCH(AG104,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG104,AA:AA,0))/1,INDEX(V:V,MATCH(AG104,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG104,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH104; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1926.76608
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[105] A="Honduras" | B="HND" | F="India" | G="IND" | Q="Liberia" | U="Belize" | AA="Georgia" | AG="Nepal" | AL="Severe anemia due to schistosomiasis" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=10278346, H=2021, I=16.419, R=0.43, T=100, Z=100, AE=0.8, AK=176, AO=0.149
    V:X,AB,AD  entered values: V=1927, W=3246, X=7314, AB=6.03, AD=5042  fmt [$$]#,##0
    Y  entered values: Y=410825  fmt #,##0
    AC  =AB105*365.25   <- as written in AC105  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2202.4575
    AF  entered values: AF=0.0378  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG105,U:U,0))/1,INDEX(AC:AC,MATCH(AG105,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG105,AA:AA,0))/1,INDEX(V:V,MATCH(AG105,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG105,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH105; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=757.8396
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[106] A="Hong Kong" | B="HKG" | F="Indonesia" | G="IDN" | Q="Libya" | U="Myanmar" | AA="Indonesia" | AG="Netherlands" | AL="Vertigo with moderate hearing loss due to chronic otitis media" | AM="Vertigo with moderate hearing loss" | AP="(0.089-0.189)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=7494580, H=2021, I=16.425, R=0.26, T=101, Z=101, AE=0.71, AK=81, AO=0.137
    V:X,AB,AD  entered values: V=1909, W=2296, X=5369, AB=5.74, AD=4292  fmt [$$]#,##0
    Y  entered values: Y=54577997  fmt #,##0
    AC  =AB106*365.25   <- as written in AC106  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2096.535
    AF  entered values: AF=0.0288  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG106,U:U,0))/1,INDEX(AC:AC,MATCH(AG106,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG106,AA:AA,0))/1,INDEX(V:V,MATCH(AG106,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG106,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH106; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=33202.55484
    E,J:P,S,AI:AJ,AN  EMPTY (no value, no formula)
[107] A="Hungary" | B="HUN" | F="Iran" | G="IRN" | Q="Lithuania" | U="Kyrgyzstan" | AA="Namibia" | AG="Nicaragua" | AL="Severe malaria with mild anemia" | AM="Infectious disease, acute episode, severe, with mild anemia" | AN="(combined DW)" | AP="(0.091-0.192)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=9709784, H=2021, I=13.699, R=0.55, T=102, Z=102, AE=0.62, AK=140, AO=0.137
    V:X,AB,AD  entered values: V=1892, W=2235, X=5485, AB=5.68, AD=4729  fmt [$$]#,##0
    Y  entered values: Y=6735347  fmt #,##0
    AC  =AB107*365.25   <- as written in AC107  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=2074.62
    AF  entered values: AF=0.1595  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG107,U:U,0))/1,INDEX(AC:AC,MATCH(AG107,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG107,AA:AA,0))/1,INDEX(V:V,MATCH(AG107,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG107,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH107; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1846.16982
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[108] A="Iceland" | B="ISL" | F="Iraq" | G="IRQ" | Q="Luxembourg" | U="Ghana" | AA="Myanmar" | AG="Niger" | AL="Severe lower respiratory infections" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=370338, H=2021, I=27.367, R=1.01, T=103, Z=103, AE=0.59, AK=69, AO=0.133
    V:X,AB,AD  entered values: V=1779, W=2422, X=5652, AB=5.47, AD=1187  fmt [$$]#,##0
    Y  entered values: Y=34121985  fmt #,##0
    AC  =AB108*365.25   <- as written in AC108  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1997.9175
    AF  entered values: AF=0.0087  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG108,U:U,0))/1,INDEX(AC:AC,MATCH(AG108,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG108,AA:AA,0))/1,INDEX(V:V,MATCH(AG108,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG108,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH108; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=678.5937
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[109] A="India" | B="IND" | F="Ireland" | G="IRL" | Q="Macao" | U="Mauritania" | AA="Kyrgyzstan" | AG="Nigeria" | AL="Severe typhoid fever" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=1407563904, H=2021, I=11.764, R=0.62, T=104, Z=104, AE=0.69, AK=90, AO=0.133
    V:X,AB,AD  entered values: V=1760, W=2094, X=5427, AB=5.43, AD=1276  fmt [$$]#,##0
    Y  entered values: Y=4862989  fmt #,##0
    AC  =AB109*365.25   <- as written in AC109  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1983.3075
    AF  entered values: AF=0.0056  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG109,U:U,0))/1,INDEX(AC:AC,MATCH(AG109,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG109,AA:AA,0))/1,INDEX(V:V,MATCH(AG109,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG109,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH109; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=703.7562
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[110] A="Indonesia" | B="IDN" | F="Isle of Man" | G="IMN" | Q="Madagascar" | U="Suriname" | AA="Tajikistan" | AG="North Macedonia" | AL="Severe paratyphoid fever" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=273753184, H=2021, I=8.529, R=0.31, T=105, Z=105, AE=0.69, AK=94, AO=0.133
    V:X,AB,AD  entered values: V=1659, W=2593, X=17256, AB=5.33, AD=897  fmt [$$]#,##0
    Y  entered values: Y=623236  fmt #,##0
    AC  =AB110*365.25   <- as written in AC110  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1946.7825
    AF  entered values: AF=0.0221  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG110,U:U,0))/1,INDEX(AC:AC,MATCH(AG110,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG110,AA:AA,0))/1,INDEX(V:V,MATCH(AG110,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG110,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH110; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3053.1216
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[111] A="Iran" | B="IRN" | F="Israel" | G="ISR" | Q="Malawi" | U="South Africa" | AA="Mauritania" | AG="Norway" | AL="Severe acute iNTS" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=87923432, H=2021, I=19.608, R=0.39, T=106, Z=106, AE=0.56, AK=95, AO=0.133
    V:X,AB,AD  entered values: V=1624, W=4081, X=13034, AB=5.3, AD=1723  fmt [$$]#,##0
    Y  entered values: Y=60414495  fmt #,##0
    AC  =AB111*365.25   <- as written in AC111  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1935.825
    AF  entered values: AF=0.0535  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG111,U:U,0))/1,INDEX(AC:AC,MATCH(AG111,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG111,AA:AA,0))/1,INDEX(V:V,MATCH(AG111,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG111,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH111; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=52320.6498
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[112] A="Iraq" | B="IRQ" | F="Italy" | G="ITA" | Q="Malaysia" | U="Botswana" | AA="Philippines" | AG="Pakistan" | AL="Severe malaria" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=43533592, H=2021, I=6.931, R=0.38, T=107, Z=107, AE=0.7, AK=139, AO=0.133
    V:X,AB,AD  entered values: V=1596, W=2907, X=18552, AB=5.3, AD=3549  fmt [$$]#,##0
    Y  entered values: Y=2675352  fmt #,##0
    AC  =AB112*365.25   <- as written in AC112  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1935.825
    AF  entered values: AF=0.0381  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG112,U:U,0))/1,INDEX(AC:AC,MATCH(AG112,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG112,AA:AA,0))/1,INDEX(V:V,MATCH(AG112,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG112,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH112; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=745.69404
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[113] A="Ireland" | B="IRL" | F="Jamaica" | G="JAM" | Q="Maldives" | U="Philippines" | AA="Egypt" | AG="Panama" | AL="Severe visceral leishmaniasis" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=4986525, H=2021, I=11.712, R=0.5, T=108, Z=108, AE=0.73, AK=167, AO=0.133
    V:X,AB,AD  entered values: V=1581, W=2199, X=9302, AB=5.07, AD=3876  fmt [$$]#,##0
    Y  entered values: Y=117337368  fmt #,##0
    AC  =AB113*365.25   <- as written in AC113  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1851.8175
    AF  entered values: AF=0.0407  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG113,U:U,0))/1,INDEX(AC:AC,MATCH(AG113,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG113,AA:AA,0))/1,INDEX(V:V,MATCH(AG113,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG113,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH113; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=6389.1102
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[114] A="Isle of Man" | B="IMN" | F="Japan" | G="JPN" | Q="Mali" | U="Kiribati" | AA="Belize" | AG="Papua New Guinea" | AL="Vertigo with mild hearing loss and ringing due to chronic otitis media" | AM="Vertigo with mild hearing loss and ringing" | AP="(0.086-0.184)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=84286, H=2021, I=6.571, R=0.38, T=109, Z=109, AE=0.68, AK=80, AO=0.132
    V:X,AB,AD  entered values: V=1489, W=1858, X=2372, AB=4.92, AD=4420  fmt [$$]#,##0
    Y  entered values: Y=133515  fmt #,##0
    AC  =AB114*365.25   <- as written in AC114  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1797.03
    AF  entered values: AF=0.1439  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG114,U:U,0))/1,INDEX(AC:AC,MATCH(AG114,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG114,AA:AA,0))/1,INDEX(V:V,MATCH(AG114,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG114,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH114; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1199.06424
    E,J:P,S,AI:AJ,AN  EMPTY (no value, no formula)
[115] A="Israel" | B="ISR" | F="Jersey" | G="JEY" | Q="Malta" | U="Egypt" | AA="Botswana" | AG="Paraguay" | AL="Epididymo-orchitis due to chlamydial infection" | AM="Epididymo-orchitis" | AN="has swelling and tenderness in the testicles and pain during urination." | AP="(0.086-0.18)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=8900057, H=2021, I=10.401, R=0.69, T=110, Z=110, AE=0.69, AK=41, AO=0.128
    V:W,AB,AD  entered values: V=1485, W=1847, AB=4.84, AD=7348  fmt [$$]#,##0
    Y  entered values: Y=112716598  fmt #,##0
    AC  =AB115*365.25   <- as written in AC115  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1767.81
    AF  entered values: AF=0.1309  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG115,U:U,0))/1,INDEX(AC:AC,MATCH(AG115,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG115,AA:AA,0))/1,INDEX(V:V,MATCH(AG115,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG115,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH115; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3431.13498
    E,J:P,S,X,AI:AJ  EMPTY (no value, no formula)
[116] A="Italy" | B="ITA" | F="Jordan" | G="JOR" | Q="Marshall Islands" | U="Micronesia" | AA="Laos" | AG="Peru" | AL="Epididymo-orchitis due to gonococcal infection" | AM="Epididymo-orchitis" | AN="has swelling and tenderness in the testicles and pain during urination." | AP="(0.086-0.18)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=59240336, H=2021, I=21.95, R=0.94, T=111, Z=111, AE=0.61, AK=46, AO=0.128
    V:X,AB,AD  entered values: V=1413, W=1858, X=3547, AB=4.76, AD=2551  fmt [$$]#,##0
    Y  entered values: Y=115224  fmt #,##0
    AC  =AB116*365.25   <- as written in AC116  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1738.59
    AF  entered values: AF=0.0935  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG116,U:U,0))/1,INDEX(AC:AC,MATCH(AG116,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG116,AA:AA,0))/1,INDEX(V:V,MATCH(AG116,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG116,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH116; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3230.75808
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[117] A="Jamaica" | B="JAM" | F="Kazakhstan" | G="KAZ" | Q="Mauritania" | U="Djibouti" | AA="South Africa" | AG="Philippines" | AL="Hydrocele due to lymphatic filariasis" | AM="Epididymo-orchitis" | AN="has swelling and tenderness in the testicles and pain during urination." | AP="(0.086-0.18)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=2827701, H=2021, I=21.535, R=0.37, T=112, Z=112, AE=0.71, AK=194, AO=0.128
    V:X,AB,AD  entered values: V=1403, W=1869, X=5779, AB=4.76, AD=6994  fmt [$$]#,##0
    Y  entered values: Y=1136455  fmt #,##0
    AC  =AB117*365.25   <- as written in AC117  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1738.59
    AF  entered values: AF=0.1967  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG117,U:U,0))/1,INDEX(AC:AC,MATCH(AG117,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG117,AA:AA,0))/1,INDEX(V:V,MATCH(AG117,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG117,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH117; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1343.8854
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[118] A="Japan" | B="JPN" | F="Kenya" | G="KEN" | Q="Mauritius" | U="Comoros" | AA="Vanuatu" | AG="Poland" | AL="HIV/AIDS with antiretroviral treatment with moderate anemia" | AM="HIV/AIDS cases, receiving ARV treatment and anemia, moderate" | AN="(combined DW)" | AP="(0.085-0.176)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=124612528, H=2021, I=27.685, R=0.4, T=113, Z=113, AE=0.61, AK=27, AO=0.125
    V:X,AB,AD  entered values: V=1401, W=2050, X=3194, AB=4.67, AD=3127  fmt [$$]#,##0
    Y  entered values: Y=852075  fmt #,##0
    AC  =AB118*365.25   <- as written in AC118  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1705.7175
    AF  entered values: AF=0.1416  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG118,U:U,0))/1,INDEX(AC:AC,MATCH(AG118,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG118,AA:AA,0))/1,INDEX(V:V,MATCH(AG118,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG118,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH118; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=7535.77344
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[119] A="Jersey" | B="JEY" | F="Kiribati" | G="KIR" | Q="Mexico" | U="Pakistan" | AA="Senegal" | AG="Portugal" | AL="Vertigo with mild hearing loss due to chronic otitis media" | AM="Vertigo with mild hearing loss" | AP="(0.079-0.17)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=109634, H=2021, I=27.207, R=0.5, T=114, Z=114, AE=0.51, AK=79, AO=0.122
    V:X,AB,AD  entered values: V=1399, W=1797, X=4898, AB=4.44, AD=1606  fmt [$$]#,##0
    Y  entered values: Y=240485658  fmt #,##0
    AC  =AB119*365.25   <- as written in AC119  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1621.71
    AF  entered values: AF=0.275  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG119,U:U,0))/1,INDEX(AC:AC,MATCH(AG119,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG119,AA:AA,0))/1,INDEX(V:V,MATCH(AG119,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG119,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH119; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=12733.84728
    E,J:P,S,AI:AJ,AN  EMPTY (no value, no formula)
[120] A="Jordan" | B="JOR" | F="Kosovo" | G="OWID_KOS" | Q="Micronesia" | U="Gambia" | AA="Comoros" | AG="Romania" | AL="Moderate pelvic inflammatory diseases due to chlamydial infection" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=11148288, H=2021, I=11.143, R=0.98, T=115, Z=115, AE=0.56, AK=44, AO=0.114
    V:X,AB,AD  entered values: V=1383, W=1784, X=2321, AB=4.39, AD=1495  fmt [$$]#,##0
    Y  entered values: Y=2773168  fmt #,##0
    AC  =AB120*365.25   <- as written in AC120  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1603.4475
    AF  entered values: AF=0.1832  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG120,U:U,0))/1,INDEX(AC:AC,MATCH(AG120,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG120,AA:AA,0))/1,INDEX(V:V,MATCH(AG120,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG120,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH120; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4841.18406
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[121] A="Kazakhstan" | B="KAZ" | F="Kuwait" | G="KWT" | Q="Moldova" | U="Vanuatu" | AA="Côte d'Ivoire" | AG="Russia" | AL="Moderate pelvic inflammatory diseases due to gonococcal infection" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=19196468, H=2021, I=10.41, R=0.34, T=116, Z=116, AE=0.55, AK=49, AO=0.114
    V:X,AB,AD  entered values: V=1379, W=1781, X=3292, AB=4.35, AD=2579  fmt [$$]#,##0
    Y  entered values: Y=334506  fmt #,##0
    AC  =AB121*365.25   <- as written in AC121  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1588.8375
    AF  entered values: AF=0.2206  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG121,U:U,0))/1,INDEX(AC:AC,MATCH(AG121,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG121,AA:AA,0))/1,INDEX(V:V,MATCH(AG121,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG121,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH121; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4326.04074
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[122] A="Kenya" | B="KEN" | F="Kyrgyzstan" | G="KGZ" | Q="Mongolia" | U="Sudan" | AA="Micronesia" | AG="Rwanda" | AL="Moderate pelvic inflammatory diseases due to other sexually transmitted diseases" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=53005616, H=2021, I=24.126, R=0.36, T=117, Z=117, AE=0.63, AK=60, AO=0.114
    V:X,AB,AD  entered values: V=1277, W=1592, X=4122, AB=4.23, AD=3477  fmt [$$]#,##0
    Y  entered values: Y=48109006  fmt #,##0
    AC  =AB122*365.25   <- as written in AC122  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1545.0075
    AF  entered values: AF=0.1539  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG122,U:U,0))/1,INDEX(AC:AC,MATCH(AG122,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG122,AA:AA,0))/1,INDEX(V:V,MATCH(AG122,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG122,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH122; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=445.51782
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[123] A="Kiribati" | B="KIR" | F="Land-locked developing countries (LLDC)" | Q="Montenegro" | U="Cameroon" | AA="Nepal" | AG="Saint Lucia" | AL="Intestinal perforation due to paratyphoid" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=128883, H=2021, I=31.239, R=0.41, T=118, Z=118, AE=0.6, AK=91, AO=0.114
    V:X,AB,AD  entered values: V=1245, W=1841, X=3803, AB=4.2, AD=1223  fmt [$$]#,##0
    Y  entered values: Y=28647293  fmt #,##0
    AC  =AB123*365.25   <- as written in AC123  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1534.05
    AF  entered values: AF=0.0478  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG123,U:U,0))/1,INDEX(AC:AC,MATCH(AG123,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG123,AA:AA,0))/1,INDEX(V:V,MATCH(AG123,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG123,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH123; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=6095.7666
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[124] A="Kosovo" | B="OWID_KOS" | F="Laos" | G="LAO" | Q="Morocco" | U="Haiti" | AA="Djibouti" | AG="Samoa" | AL="Moderate chronic digestive disease due to Chagas disease" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=1662022, H=2021, I=21.973, R=0.43, T=119, Z=119, AE=0.51, AK=164, AO=0.114
    V:X,AB,AD  entered values: V=1162, W=1540, X=3034, AB=4.09, AD=3364  fmt [$$]#,##0
    Y  entered values: Y=11724763  fmt #,##0
    AC  =AB124*365.25   <- as written in AC124  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1493.8725
    AF  entered values: AF=0.1427  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG124,U:U,0))/1,INDEX(AC:AC,MATCH(AG124,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG124,AA:AA,0))/1,INDEX(V:V,MATCH(AG124,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG124,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH124; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3196.62
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[125] A="Kuwait" | B="KWT" | F="Latin America and the Caribbean (UN)" | Q="Mozambique" | U="Lesotho" | AA="Pakistan" | AG="Sao Tome And Principe" | AL="Ascites due to schistosomiasis" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=4250111, H=2021, I=14.796, R=0.36, T=120, Z=120, AE=0.54, AK=183, AO=0.114
    V:X,AB,AD  entered values: V=1157, W=1659, X=2824, AB=4.07, AD=1538  fmt [$$]#,##0
    Y  entered values: Y=2330318  fmt #,##0
    AC  =AB125*365.25   <- as written in AC125  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1486.5675
    AF  entered values: AF=0.0429  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG125,U:U,0))/1,INDEX(AC:AC,MATCH(AG125,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG125,AA:AA,0))/1,INDEX(V:V,MATCH(AG125,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG125,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH125; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1192.5
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[126] A="Kyrgyzstan" | B="KGZ" | F="Latvia" | G="LVA" | Q="Myanmar" | U="Nepal" | AA="Sao Tome And Principe" | AG="Senegal" | AL="Abdominal problems due to cystic echinococcosis" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=6527742, H=2021, I=9.068, R=0.27, T=121, Z=121, AE=0.62, AK=188, AO=0.114
    V:X,AB,AD  entered values: V=1155, W=1428, X=3567, AB=4, AD=2449  fmt [$$]#,##0
    Y  entered values: Y=30896590  fmt #,##0
    AC  =AB126*365.25   <- as written in AC126  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1461
    AF  entered values: AF=0.3545  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG126,U:U,0))/1,INDEX(AC:AC,MATCH(AG126,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG126,AA:AA,0))/1,INDEX(V:V,MATCH(AG126,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG126,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH126; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=993.37224
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[127] A="Laos" | B="LAO" | F="Least developed countries" | Q="Namibia" | U="Yemen" | AA="Gambia" | AG="Serbia" | AL="Lymphedema due to lymphatic filariasis" | AM="Lymphatic filariasis, symptomatic" | AN="has swollen legs with hard and thick skin, which causes difficulty in moving around." | AP="(0.073-0.154)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=7425055, H=2021, I=31.317, R=0.48, T=122, Z=122, AE=0.5, AK=195, AO=0.109
    V:X,AB,AD  entered values: V=1150, W=1503, X=3688, AB=3.95, AD=836  fmt [$$]#,##0
    Y  entered values: Y=34449825  fmt #,##0
    AC  =AB127*365.25   <- as written in AC127  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1442.7375
    AF  entered values: AF=0.0798  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG127,U:U,0))/1,INDEX(AC:AC,MATCH(AG127,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG127,AA:AA,0))/1,INDEX(V:V,MATCH(AG127,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG127,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH127; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3937.1832
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[128] A="Latin America and the Caribbean (UN)" | F="Lebanon" | G="LBN" | Q="Nauru" | U="Bangladesh" | AA="Cameroon" | AG="Seychelles" | AL="Moderate malaria with moderate anemia" | AM="Infectious disease, acute episode, moderate, with moderate anemia" | AN="(combined DW)" | AP="(0.065-0.142)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=656098112, H=2021, I=14.948, R=0.81, T=123, Z=123, AE=0.58, AK=147, AO=0.099
    V:X,AB,AD  entered values: V=1131, W=1414, X=4964, AB=3.89, AD=1662  fmt [$$]#,##0
    Y  entered values: Y=172954319  fmt #,##0
    AC  =AB128*365.25   <- as written in AC128  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1420.8225
    AF  entered values: AF=0.2277  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG128,U:U,0))/1,INDEX(AC:AC,MATCH(AG128,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG128,AA:AA,0))/1,INDEX(V:V,MATCH(AG128,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG128,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH128; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=5554.362
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[129] A="Latvia" | B="LVA" | F="Lesotho" | G="LSO" | Q="Nepal" | U="Eswatini" | AA="India" | AG="Sierra Leone" | AL="HIV/AIDS with antiretroviral treatment with mild anemia" | AM="HIV/AIDS cases, receiving ARV treatment and anemia, mild" | AN="(combined DW)" | AP="(0.054-0.116)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=1873926, H=2021, I=26.107, R=0.29, T=124, Z=124, AE=0.63, AK=26, AO=0.081
    V:X,AB,AD  entered values: V=1097, W=2091, X=9003, AB=3.89, AD=2277  fmt [$$]#,##0
    Y  entered values: Y=1210822  fmt #,##0
    AC  =AB129*365.25   <- as written in AC129  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1420.8225
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG129,U:U,0))/1,INDEX(AC:AC,MATCH(AG129,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG129,AA:AA,0))/1,INDEX(V:V,MATCH(AG129,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG129,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH129; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=481.38624
    E,J:P,S,AF,AI:AJ  EMPTY (no value, no formula)
[130] A="Lebanon" | B="LBN" | F="Less developed regions" | Q="Netherlands" | U="Laos" | AA="Guinea" | AG="Slovakia" | AL="HIV/AIDS with antiretroviral treatment without anemia" | AM="HIV/AIDS cases, receiving ARV treatment" | AN="has occasional fevers and infections. The person takes daily medication that sometimes causes diarrhea." | AP="(0.052-0.111)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=5592626, H=2021, I=18.363, R=0.91, T=125, Z=125, AE=0.47, AK=25, AO=0.078
    V:X,AB,AD  entered values: V=1065, W=1389, X=8172, AB=3.8, AD=1174  fmt [$$]#,##0
    Y  entered values: Y=7633779  fmt #,##0
    AC  =AB130*365.25   <- as written in AC130  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1387.95
    AF  entered values: AF=0.2126  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG130,U:U,0))/1,INDEX(AC:AC,MATCH(AG130,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG130,AA:AA,0))/1,INDEX(V:V,MATCH(AG130,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG130,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH130; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10767.40608
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[131] A="Lesotho" | B="LSO" | F="Less developed regions, excluding China" | Q="New Zealand" | U="Solomon Islands" | AA="Mali" | AG="Slovenia" | AL="Moderate hearing loss with ringing due to chronic otitis media" | AM="Hearing loss, moderate, with ringing" | AN="is unable to hear and understand another person talking in a noisy place (for example, on an urban street), and has difficulty hearing another person talking even in a quiet place or on the phone, and has annoying ringing in the ears for more than 5 minutes at a time, almost everyday." | AP="(0.049-0.107)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=2281464, H=2021, I=21.385, R=1.05, T=126, Z=126, AE=0.43, AK=78, AO=0.074
    V:X,AB,AD  entered values: V=1028, W=1333, X=2780, AB=3.78, AD=918  fmt [$$]#,##0
    Y  entered values: Y=740424  fmt #,##0
    AC  =AB131*365.25   <- as written in AC131  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1380.645
    AF  entered values: AF=0.4226  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG131,U:U,0))/1,INDEX(AC:AC,MATCH(AG131,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG131,AA:AA,0))/1,INDEX(V:V,MATCH(AG131,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG131,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH131; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=17282.985
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[132] A="Liberia" | B="LBR" | F="Less developed regions, excluding least developed countries" | Q="Nicaragua" | U="Côte d'Ivoire" | AA="Ghana" | AG="Solomon Islands" | AL="Mild diarrheal diseases" | AM="Diarrhea, mild" | AN="has diarrhea three or more times a day with occasional discomfort in the belly." | AP="(0.049-0.104)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=5193422, H=2021, I=15.788, R=0.33, T=127, Z=127, AE=0.63, AK=84, AO=0.074
    V:X,AB,AD  entered values: V=987, W=1358, X=5443, AB=3.73, AD=2445  fmt [$$]#,##0
    Y  entered values: Y=28873034  fmt #,##0
    AC  =AB132*365.25   <- as written in AC132  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1362.3825
    AF  entered values: AF=0.107  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG132,U:U,0))/1,INDEX(AC:AC,MATCH(AG132,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG132,AA:AA,0))/1,INDEX(V:V,MATCH(AG132,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG132,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH132; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1861.2954
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[133] A="Libya" | B="LBY" | F="Liberia" | G="LBR" | Q="Niger" | U="Timor Leste" | AA="Sudan" | AG="South Africa" | AL="Mild diarrhea due to schistosomiasis" | AM="Diarrhea, mild" | AN="has diarrhea three or more times a day with occasional discomfort in the belly." | AP="(0.049-0.104)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=6735280, H=2021, I=31.287, R=0.45, T=128, Z=128, AE=0.51, AK=177, AO=0.074
    V:X,AB,AD  entered values: V=970, W=1147, X=3709, AB=3.66, AD=764  fmt [$$]#,##0
    Y  entered values: Y=1360596  fmt #,##0
    AC  =AB133*365.25   <- as written in AC133  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1336.815
    AF  entered values: AF=0.1362  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG133,U:U,0))/1,INDEX(AC:AC,MATCH(AG133,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG133,AA:AA,0))/1,INDEX(V:V,MATCH(AG133,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG133,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH133; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1603.04256
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[134] A="Liechtenstein" | B="LIE" | F="Libya" | G="LBY" | Q="Nigeria" | U="Zimbabwe" | AA="Bangladesh" | AG="South Korea" | AL="Moderate heart failure due to Chagas disease" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=39058, H=2021, I=17.828, R=0.38, T=129, Z=129, AE=0.66, AK=161, AO=0.072
    V:X,AB,AD  entered values: V=932, W=1429, X=2961, AB=3.58, AD=2503  fmt [$$]#,##0
    Y  entered values: Y=16665409  fmt #,##0
    AC  =AB134*365.25   <- as written in AC134  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1307.595
    AF  entered values: AF=0.0662  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG134,U:U,0))/1,INDEX(AC:AC,MATCH(AG134,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG134,AA:AA,0))/1,INDEX(V:V,MATCH(AG134,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG134,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH134; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=19240.71336
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[135] A="Lithuania" | B="LTU" | F="Liechtenstein" | G="LIE" | Q="North Macedonia" | U="Ethiopia" | AA="Benin" | AG="South Sudan" | AL="Cutaneous and mucocutaneous leishmaniasis" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=2786652, H=2021, I=9.188, R=0.37, T=130, Z=130, AE=0.53, AK=168, AO=0.067
    V:X,AB,AD  entered values: V=907, W=1107, X=2319, AB=3.48, AD=1428  fmt [$$]#,##0
    Y  entered values: Y=126527060  fmt #,##0
    AC  =AB135*365.25   <- as written in AC135  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1271.07
    AF  entered values: AF=0.4338  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG135,U:U,0))/1,INDEX(AC:AC,MATCH(AG135,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG135,AA:AA,0))/1,INDEX(V:V,MATCH(AG135,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG135,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH135; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=0
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[136] A="Low-income countries" | F="Lithuania" | G="LTU" | Q="Norway" | U="Sao Tome And Principe" | AA="Yemen" | AG="Spain" | AL="Early HIV with moderate anemia" | AM="Anemia, moderate; Generic uncomplicated disease anxiety" | AP="(0.04-0.095)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=698782037, H=2021, I=9.619, R=1.13, T=131, Z=131, AE=0.46, AK=17, AO=0.063
    V:X,AB,AD  entered values: V=901, W=1620, X=4145, AB=3.44, AD=691  fmt [$$]#,##0
    Y  entered values: Y=231856  fmt #,##0
    AC  =AB136*365.25   <- as written in AC136  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1256.46
    AF  entered values: AF=0.5469  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG136,U:U,0))/1,INDEX(AC:AC,MATCH(AG136,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG136,AA:AA,0))/1,INDEX(V:V,MATCH(AG136,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG136,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH136; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=19177.79412
    E,J:P,S,AI:AJ,AN  EMPTY (no value, no formula)
[137] A="Lower-middle-income countries" | F="Low-income countries" | Q="Oman" | U="Congo" | AA="Angola" | AG="Sri Lanka" | AL="Moderate motor impairment due to malaria" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=3411037255, H=2021, I=34.67, R=0.52, T=132, Z=132, AE=0.59, AK=97, AO=0.061
    V:X,AB,AD  entered values: V=892, W=1375, X=3835, AB=3.42, AD=2138  fmt [$$]#,##0
    Y  entered values: Y=6106869  fmt #,##0
    AC  =AB137*365.25   <- as written in AC137  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1249.155
    AF  entered values: AF=0.514  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG137,U:U,0))/1,INDEX(AC:AC,MATCH(AG137,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG137,AA:AA,0))/1,INDEX(V:V,MATCH(AG137,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG137,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH137; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1257.65946
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[138] A="Luxembourg" | B="LUX" | F="Lower-middle-income countries" | Q="Pakistan" | U="Chad" | AA="Guinea-Bissau" | AG="Sudan" | AL="Mild malaria with moderate anemia" | AM="Infectious disease, acute episode, mild, with moderate anemia" | AN="(combined DW)" | AP="(0.037-0.085)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=639330, H=2021, I=20.53, R=0.26, T=133, Z=133, AE=0.48, AK=144, AO=0.057
    V:X,AB,AD  entered values: V=880, W=1182, X=1649, AB=3.31, AD=813  fmt [$$]#,##0
    Y  entered values: Y=18278568  fmt #,##0
    AC  =AB138*365.25   <- as written in AC138  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1208.9775
    AF  entered values: AF=0.6265  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG138,U:U,0))/1,INDEX(AC:AC,MATCH(AG138,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG138,AA:AA,0))/1,INDEX(V:V,MATCH(AG138,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG138,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH138; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=468.33336
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[139] A="Macao" | B="MAC" | F="Luxembourg" | G="LUX" | Q="Palau" | U="Papua New Guinea" | AA="Lesotho" | AG="Suriname" | AL="Moderate malaria with mild anemia" | AM="Infectious disease, acute episode, moderate, with mild anemia" | AN="(combined DW)" | AP="(0.034-0.079)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=686616, H=2021, I=10.361, R=0.8, T=134, Z=134, AE=0.51, AK=146, AO=0.054
    V:X,AB,AD  entered values: V=876, W=1162, X=4547, AB=3.24, AD=1166  fmt [$$]#,##0
    Y  entered values: Y=10329931  fmt #,##0
    AC  =AB139*365.25   <- as written in AC139  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1183.41
    AF  entered values: AF=0.285  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG139,U:U,0))/1,INDEX(AC:AC,MATCH(AG139,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG139,AA:AA,0))/1,INDEX(V:V,MATCH(AG139,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG139,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH139; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1310.7924
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[140] A="Madagascar" | B="MDG" | F="Macao" | G="MAC" | Q="Panama" | U="Kenya" | AA="Togo" | AG="Sweden" | AL="Moderate anemia due to malaria parasitemia (PfPR)" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=28915652, H=2021, I=10.114, R=0.46, T=135, Z=135, AE=0.54, AK=151, AO=0.052
    V:X,AB,AD  entered values: V=874, W=1197, X=4521, AB=3.21, AD=992  fmt [$$]#,##0
    Y  entered values: Y=55100586  fmt #,##0
    AC  =AB140*365.25   <- as written in AC140  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1172.4525
    AF  entered values: AF=0.4529  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG140,U:U,0))/1,INDEX(AC:AC,MATCH(AG140,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG140,AA:AA,0))/1,INDEX(V:V,MATCH(AG140,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG140,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH140; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=36645.08508
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[141] A="Malawi" | B="MWI" | F="Madagascar" | G="MDG" | Q="Papua New Guinea" | U="Senegal" | AA="Haiti" | AG="Switzerland" | AL="Moderate anemia due to malaria vivax (PvPR)" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=19889742, H=2021, I=30.949, R=0.66, T=136, Z=136, AE=0.54, AK=152, AO=0.052
    V:X,AB,AD  entered values: V=844, W=1137, X=3545, AB=3.2, AD=1815  fmt [$$]#,##0
    Y  entered values: Y=17763163  fmt #,##0
    AC  =AB141*365.25   <- as written in AC141  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1168.8
    AF  entered values: AF=0.2033  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG141,U:U,0))/1,INDEX(AC:AC,MATCH(AG141,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG141,AA:AA,0))/1,INDEX(V:V,MATCH(AG141,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG141,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH141; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=53955.1947
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[142] A="Malaysia" | B="MYS" | F="Malawi" | G="MWI" | Q="Paraguay" | U="Guinea" | AA="Kenya" | AG="Syria" | AL="Moderate anemia due to schistosomiasis" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=33573872, H=2021, I=32.859, R=0.39, T=137, Z=137, AE=0.58, AK=175, AO=0.052
    V:X,AB,AD  entered values: V=843, W=1036, X=2675, AB=3.1, AD=2007  fmt [$$]#,##0
    Y  entered values: Y=14190612  fmt #,##0
    AC  =AB142*365.25   <- as written in AC142  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1132.275
    AF  entered values: AF=0.3125  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG142,U:U,0))/1,INDEX(AC:AC,MATCH(AG142,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG142,AA:AA,0))/1,INDEX(V:V,MATCH(AG142,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG142,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH142; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[143] A="Maldives" | B="MDV" | F="Malaysia" | G="MYS" | Q="Peru" | U="Nigeria" | AA="Liberia" | AG="Taiwan" | AL="Cardiovascular complications due to adult tertiary syphilis" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=521469, H=2021, I=15.24, R=0.48, T=138, Z=138, AE=0.48, AK=31, AO=0.051
    V:X,AB,AD  entered values: V=825, W=1021, X=5362, AB=3.1, AD=673  fmt [$$]#,##0
    Y  entered values: Y=223804632  fmt #,##0
    AC  =AB143*365.25   <- as written in AC143  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1132.275
    AF  entered values: AF=0.4817  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG143,U:U,0))/1,INDEX(AC:AC,MATCH(AG143,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG143,AA:AA,0))/1,INDEX(V:V,MATCH(AG143,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG143,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH143; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[144] A="Mali" | B="MLI" | F="Maldives" | G="MDV" | Q="Philippines" | U="Uganda" | AA="Solomon Islands" | AG="Tajikistan" | AL="Moderate infection due to initial genital herpes episode" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=21904990, H=2021, I=14.088, R=0.39, T=139, Z=139, AE=0.56, AK=56, AO=0.051
    V:X,AB,AD  entered values: V=804, W=1166, X=2284, AB=3.1, AD=2337  fmt [$$]#,##0
    Y  entered values: Y=48582334  fmt #,##0
    AC  =AB144*365.25   <- as written in AC144  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1132.275
    AF  entered values: AF=0.2294  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG144,U:U,0))/1,INDEX(AC:AC,MATCH(AG144,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG144,AA:AA,0))/1,INDEX(V:V,MATCH(AG144,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG144,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH144; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=829.54746
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[145] A="Malta" | B="MLT" | F="Mali" | G="MLI" | Q="Poland" | U="South Sudan" | AA="Ethiopia" | AG="Tanzania" | AL="Moderate lower respiratory infections" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=526751, H=2021, I=41.643, R=0.48, T=140, Z=140, AE=0.5, AK=68, AO=0.051
    V:X,AB,AD  entered values: V=793, W=1121, X=1234, AB=3.06, AD=944  fmt [$$]#,##0
    Y  entered values: Y=11088796  fmt #,##0
    AC  =AB145*365.25   <- as written in AC145  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1117.665
    AF  entered values: AF=0.1954  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG145,U:U,0))/1,INDEX(AC:AC,MATCH(AG145,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG145,AA:AA,0))/1,INDEX(V:V,MATCH(AG145,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG145,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH145; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=594.05814
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[146] A="Marshall Islands" | B="MHL" | F="Malta" | G="MLT" | Q="Portugal" | U="Sierra Leone" | AA="Burkina Faso" | AG="Thailand" | AL="Moderate upper respiratory infections" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=42074, H=2021, I=8.942, R=0.68, T=141, Z=141, AE=0.45, AK=72, AO=0.051
    V:X,AB,AD  entered values: V=765, W=1004, X=1794, AB=3, AD=918  fmt [$$]#,##0
    Y  entered values: Y=8791092  fmt #,##0
    AC  =AB146*365.25   <- as written in AC146  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1095.75
    AF  entered values: AF=0.3282  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG146,U:U,0))/1,INDEX(AC:AC,MATCH(AG146,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG146,AA:AA,0))/1,INDEX(V:V,MATCH(AG146,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG146,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH146; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3417.59004
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[147] A="Martinique" | B="MTQ" | F="Marshall Islands" | G="MHL" | Q="Puerto Rico" | U="Liberia" | AA="Sierra Leone" | AG="Timor Leste" | AL="Acute typhoid infection" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=368799, H=2021, I=19.28, R=0.91, T=142, Z=142, AE=0.48, AK=89, AO=0.051
    V:X,AB,AD  entered values: V=753, W=945, X=1491, AB=2.96, AD=516  fmt [$$]#,##0
    Y  entered values: Y=5418377  fmt #,##0
    AC  =AB147*365.25   <- as written in AC147  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1081.14
    AF  entered values: AF=0.4006  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG147,U:U,0))/1,INDEX(AC:AC,MATCH(AG147,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG147,AA:AA,0))/1,INDEX(V:V,MATCH(AG147,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG147,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH147; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[148] A="Mauritania" | B="MRT" | F="Martinique" | G="MTQ" | Q="Qatar" | U="Burkina Faso" | AA="Nigeria" | AG="Togo" | AL="Moderate paratyphoid fever" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=4614981, H=2021, I=9.535, R=0.66, T=143, Z=143, AE=0.54, AK=93, AO=0.051
    V:X,AB,AD  entered values: V=748, W=1002, X=2274, AB=2.95, AD=2085  fmt [$$]#,##0
    Y  entered values: Y=23251485  fmt #,##0
    AC  =AB148*365.25   <- as written in AC148  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1077.4875
    AF  entered values: AF=0.392  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG148,U:U,0))/1,INDEX(AC:AC,MATCH(AG148,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG148,AA:AA,0))/1,INDEX(V:V,MATCH(AG148,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG148,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH148; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=738.17604
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[149] A="Mauritius" | B="MUS" | F="Mauritania" | G="MRT" | Q="Romania" | U="Niger" | AA="Eswatini" | AG="Tonga" | AL="Moderate malaria" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=1298922, H=2021, I=33.194, R=0.41, T=144, Z=144, AE=0.6, AK=138, AO=0.051
    V:X,AB,AD  entered values: V=738, W=937, X=1278, AB=2.95, AD=4215  fmt [$$]#,##0
    Y  entered values: Y=27202843  fmt #,##0
    AC  =AB149*365.25   <- as written in AC149  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1077.4875
    AF  entered values: AF=0.2753  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG149,U:U,0))/1,INDEX(AC:AC,MATCH(AG149,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG149,AA:AA,0))/1,INDEX(V:V,MATCH(AG149,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG149,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH149; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3672.24
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[150] A="Mayotte" | B="MYT" | F="Mauritius" | G="MUS" | Q="Russia" | U="Turkmenistan" | AA="Chad" | AG="Trinidad And Tobago" | AL="Acute Chagas disease" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=316022, H=2021, I=10.343, R=0.37, T=145, Z=145, AE=0.39, AK=157, AO=0.051
    V:X,AB,AD  entered values: V=706, W=963, X=15206, AB=2.88, AD=696  fmt [$$]#,##0
    Y  entered values: Y=6516100  fmt #,##0
    AC  =AB150*365.25   <- as written in AC150  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=1051.92
    AF  entered values: AF=0.4104  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG150,U:U,0))/1,INDEX(AC:AC,MATCH(AG150,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG150,AA:AA,0))/1,INDEX(V:V,MATCH(AG150,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG150,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH150; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4040.36262
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[151] A="Mexico" | B="MEX" | F="Mayotte" | G="MYT" | Q="Rwanda" | U="Tanzania" | AA="Zimbabwe" | AG="Tunisia" | AL="Moderate visceral leishmaniasis" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=126705136, H=2021, I=33.71, R=0.33, T=146, Z=146, AE=0.59, AK=166, AO=0.051
    V:X,AB,AD  entered values: V=702, W=992, X=2770, AB=2.65, AD=1737  fmt [$$]#,##0
    Y  entered values: Y=67438106  fmt #,##0
    AC  =AB151*365.25   <- as written in AC151  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=967.9125
    AF  entered values: AF=0.3953  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG151,U:U,0))/1,INDEX(AC:AC,MATCH(AG151,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG151,AA:AA,0))/1,INDEX(V:V,MATCH(AG151,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG151,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH151; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2503.90824
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[152] A="Micronesia (country)" | B="FSM" | F="Mexico" | G="MEX" | Q="Saint Kitts and Nevis" | U="Benin" | AA="Papua New Guinea" | AG="Turkey" | AL="Acute adenolymphangitis due to lymphatic filariasis" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=113143, H=2021, I=14.857, R=0.62, T=147, Z=147, AE=0.56, AK=193, AO=0.051
    V:X,AB,AD  entered values: V=699, W=989, X=3432, AB=2.62, AD=2916  fmt [$$]#,##0
    Y  entered values: Y=13712828  fmt #,##0
    AC  =AB152*365.25   <- as written in AC152  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=956.955
    AF  entered values: AF=0.2618  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG152,U:U,0))/1,INDEX(AC:AC,MATCH(AG152,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG152,AA:AA,0))/1,INDEX(V:V,MATCH(AG152,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG152,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH152; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3418.98876
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[153] A="Moldova" | B="MDA" | F="Micronesia (country)" | G="FSM" | Q="Saint Lucia" | U="Mali" | AA="Uganda" | AG="Turkmenistan" | AL="Controlled, medically managed heart failure due to Chagas disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=3061509, H=2021, I=20.777, R=0.66, T=148, Z=148, AE=0.53, AK=165, AO=0.049
    V:X,AB,AD  entered values: V=689, W=861, X=2424, AB=2.47, AD=858  fmt [$$]#,##0
    Y  entered values: Y=23293698  fmt #,##0
    AC  =AB153*365.25   <- as written in AC153  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=902.1675
    AF  entered values: AF=0.3802  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG153,U:U,0))/1,INDEX(AC:AC,MATCH(AG153,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG153,AA:AA,0))/1,INDEX(V:V,MATCH(AG153,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG153,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH153; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=727.7856
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[154] A="Monaco" | B="MCO" | F="Moldova" | G="MDA" | Q="Saint Vincent and the Grenadines" | U="Togo" | AA="Turkmenistan" | AG="Tuvalu" | AL="Mild heart failure due to Chagas disease" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=36713, H=2021, I=12.432, R=0.58, T=149, Z=149, AE=0.75, AK=160, AO=0.041
    V:X,AB  entered values: V=683, W=964, X=1667, AB=2.4  fmt [$$]#,##0
    Y  entered values: Y=9053799  fmt #,##0
    AC  =AB154*365.25   <- as written in AC154  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=876.6
    AF  entered values: AF=0.0175  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG154,U:U,0))/1,INDEX(AC:AC,MATCH(AG154,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG154,AA:AA,0))/1,INDEX(V:V,MATCH(AG154,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG154,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH154; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=4365.92
    E,J:P,S,AD,AI:AJ  EMPTY (no value, no formula)
[155] A="Mongolia" | B="MNG" | F="Monaco" | G="MCO" | Q="Samoa" | U="Angola" | AA="Tanzania" | AG="Uganda" | AL="Moderate hearing loss due to chronic otitis media" | AM="Hearing loss, moderate" | AN="is unable to hear and understand another person talking in a noisy place (for example, on an urban street), and has difficulty hearing another person talking even in a quiet place or on the phone." | AP="(0.015-0.042)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=3347782, H=2021, I=8.805, R=0.63, T=150, Z=150, AE=0.55, AK=76, AO=0.027
    V:X,AB,AD  entered values: V=665, W=1066, X=6965, AB=2.33, AD=1136  fmt [$$]#,##0
    Y  entered values: Y=36684202  fmt #,##0
    AC  =AB155*365.25   <- as written in AC155  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=851.0325
    AF  entered values: AF=0.4772  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG155,U:U,0))/1,INDEX(AC:AC,MATCH(AG155,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG155,AA:AA,0))/1,INDEX(V:V,MATCH(AG155,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG155,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH155; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=607.15224
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[156] A="Montenegro" | B="MNE" | F="Mongolia" | G="MNG" | Q="San Marino" | U="Rwanda" | AA="Niger" | AG="Ukraine" | AL="Skin disfigurement due to Trypanosoma brucei gambiense" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=627856, H=2021, I=21.413, R=0.76, T=151, Z=151, AE=0.4, AK=169, AO=0.027
    V:X,AB,AD  entered values: V=621, W=925, X=2325, AB=2.13, AD=595  fmt [$$]#,##0
    Y  entered values: Y=14094683  fmt #,##0
    AC  =AB156*365.25   <- as written in AC156  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=777.9825
    AF  entered values: AF=0.3929  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG156,U:U,0))/1,INDEX(AC:AC,MATCH(AG156,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG156,AA:AA,0))/1,INDEX(V:V,MATCH(AG156,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG156,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH156; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=3060.8568
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[157] A="Montserrat" | B="MSR" | F="Montenegro" | G="MNE" | Q="Sao Tome and Principe" | U="Uzbekistan" | AA="Rwanda" | AG="United Arab Emirates" | AL="Skin disfigurement due to Trypanosoma brucei rhodesiense" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=4438, H=2021, I=11.093, R=0.53, T=152, Z=152, AE=0.53, AK=172, AO=0.027
    V:X,AB,AD  entered values: V=591, W=752, X=7308, AB=2.07, AD=834  fmt [$$]#,##0
    Y  entered values: Y=35163944  fmt #,##0
    AC  =AB157*365.25   <- as written in AC157  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=756.0675
    AF  entered values: AF=0.4897  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG157,U:U,0))/1,INDEX(AC:AC,MATCH(AG157,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG157,AA:AA,0))/1,INDEX(V:V,MATCH(AG157,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG157,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH157; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=27946.89864
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[158] A="Morocco" | B="MAR" | F="Montserrat" | G="MSR" | Q="Saudi Arabia" | U="Zambia" | AA="Burundi" | AG="United Kingdom" | AL="Mild skin disease due to onchocerciasis" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=37076588, H=2021, I=9.079, R=0.48, T=153, Z=153, AE=0.43, AK=199, AO=0.027
    V:X,AB,AD  entered values: V=545, W=1045, X=3624, AB=1.7, AD=237  fmt [$$]#,##0
    Y  entered values: Y=20569737  fmt #,##0
    AC  =AB158*365.25   <- as written in AC158  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=620.925
    AF  entered values: AF=0.7953  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG158,U:U,0))/1,INDEX(AC:AC,MATCH(AG158,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG158,AA:AA,0))/1,INDEX(V:V,MATCH(AG158,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG158,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH158; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=29355.57
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[159] A="Mozambique" | B="MOZ" | F="More developed regions" | Q="Senegal" | U="Mozambique" | AA="Central African Republic" | AG="United States of America" | AL="Mild hearing loss with ringing due to chronic otitis media" | AM="Hearing loss, mild, with ringing" | AN="has great difficulty hearing and understanding another person talking in a noisy place (for example, on an urban street), and sometimes has annoying ringing in the ears." | AP="(0.012-0.036)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=32077074, H=2021, I=9.537, R=0.43, T=154, Z=154, AE=0.4, AK=77, AO=0.021
    V:X,AB,AD  entered values: V=529, W=947, X=1338, AB=1.68, AD=511  fmt [$$]#,##0
    Y  entered values: Y=33897354  fmt #,##0
    AC  =AB159*365.25   <- as written in AC159  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=613.62
    AF  entered values: AF=0.7076  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG159,U:U,0))/1,INDEX(AC:AC,MATCH(AG159,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG159,AA:AA,0))/1,INDEX(V:V,MATCH(AG159,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG159,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH159; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=42171.888
    E,G,J:P,S,AI:AJ  EMPTY (no value, no formula)
[160] A="Myanmar" | B="MMR" | F="Morocco" | G="MAR" | Q="Serbia" | U="Central African Republic" | AA="Mozambique" | AG="Uruguay" | AL="Chronic respiratory disease due to cystic echinococcosis" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=53798088, H=2021, I=17.545, R=0.43, T=155, Z=155, AE=0.45, AK=187, AO=0.019
    V:X,AB,AD  entered values: V=491, W=891, X=986, AB=1.6, AD=500  fmt [$$]#,##0
    Y  entered values: Y=5742315  fmt #,##0
    AC  =AB160*365.25   <- as written in AC160  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=584.4
    AF  entered values: AF=0.6229  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG160,U:U,0))/1,INDEX(AC:AC,MATCH(AG160,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG160,AA:AA,0))/1,INDEX(V:V,MATCH(AG160,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG160,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH160; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=10346.29884
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[161] A="Namibia" | B="NAM" | F="Mozambique" | G="MOZ" | Q="Seychelles" | U="Guinea Bissau" | AA="Zambia" | AG="Uzbekistan" | AL="Early HIV with mild anemia" | AM="Anemia, mild; Generic uncomplicated disease anxiety" | AP="(0.008-0.031)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=2530150, H=2021, I=36.598, R=0.46, T=156, Z=156, AE=0.57, AK=16, AO=0.016
    V:X,AB,AD  entered values: V=486, W=797, X=2077, AB=1.57, AD=1121  fmt [$$]#,##0
    Y  entered values: Y=2150842  fmt #,##0
    AC  =AB161*365.25   <- as written in AC161  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=573.4425
    AF  entered values: AF=0.5852  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG161,U:U,0))/1,INDEX(AC:AC,MATCH(AG161,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG161,AA:AA,0))/1,INDEX(V:V,MATCH(AG161,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG161,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH161; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=245.77938
    E,J:P,S,AI:AJ,AN  EMPTY (no value, no formula)
[162] A="Nauru" | B="NRU" | F="Myanmar" | G="MMR" | Q="Sierra Leone" | U="Malawi" | AA="Malawi" | AG="Vanuatu" | AL="Acute otitis media" | AM="Ear pain" | AN="has an ear-ache that causes some difficulty with daily activities." | AP="(0.007-0.024)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=12533, H=2021, I=17.103, R=0.27, T=157, Z=157, AE=0.51, AK=73, AO=0.013
    V:X,AB,AD  entered values: V=484, W=733, X=1106, AB=1.53, AD=643  fmt [$$]#,##0
    Y  entered values: Y=20931751  fmt #,##0
    AC  =AB162*365.25   <- as written in AC162  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=558.8325
    AF  entered values: AF=0.6755  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG162,U:U,0))/1,INDEX(AC:AC,MATCH(AG162,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG162,AA:AA,0))/1,INDEX(V:V,MATCH(AG162,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG162,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH162; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2958.98652
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[163] A="Nepal" | B="NPL" | F="Namibia" | G="NAM" | Q="Singapore" | U="Burundi" | AA="Somalia" | AG="Venezuela" | AL="Severe infectious complications due to chronic otitis media" | AM="Ear pain" | AN="has an ear-ache that causes some difficulty with daily activities." | AP="(0.007-0.024)"
    C:D,H:I,R,T,Z,AK,AO  entered values: C=2021, D=30034988, H=2021, I=27.439, R=0.62, T=158, Z=158, AK=74, AO=0.013
    V:X,AB,AD  entered values: V=475, W=640, X=784, AB=1.52, AD=446  fmt [$$]#,##0
    Y  entered values: Y=13238559  fmt #,##0
    AC  =AB163*365.25   <- as written in AC163  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=555.18
    AF  entered values: AF=0.6866  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG163,U:U,0))/1,INDEX(AC:AC,MATCH(AG163,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG163,AA:AA,0))/1,INDEX(V:V,MATCH(AG163,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG163,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH163; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J:P,S,AE,AI:AJ  EMPTY (no value, no formula)
[164] A="Netherlands" | B="NLD" | F="Nauru" | G="NRU" | Q="Sint Maarten (Dutch part)" | U="Madagascar" | AA="South Sudan" | AG="Vietnam" | AL="Early HIV without anemia" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=17501696, H=2021, I=27.56, R=0.81, T=159, Z=159, AE=0.39, AK=15, AO=0.012
    V:X,AB  entered values: V=398, W=567, X=1719, AB=1.52  fmt [$$]#,##0
    Y  entered values: Y=30325732  fmt #,##0
    AC  =AB164*365.25   <- as written in AC164  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=555.18
    AF  entered values: AF=0.8071  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG164,U:U,0))/1,INDEX(AC:AC,MATCH(AG164,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG164,AA:AA,0))/1,INDEX(V:V,MATCH(AG164,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG164,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH164; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=2230.27968
    E,J:P,S,AD,AI:AJ  EMPTY (no value, no formula)
[165] A="New Caledonia" | B="NCL" | F="Nepal" | G="NPL" | Q="Slovakia" | U="Democratic Republic of the Congo" | AA="Democratic Republic of the Congo" | AG="Yemen" | AL="Mild chronic digestive disease due to Chagas disease" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=287809, H=2021, I=20.402, R=0.64, T=160, Z=160, AE=0.48, AK=163, AO=0.011
    V:X,AB,AD  entered values: V=395, W=548, X=1146, AB=1.46, AD=584  fmt [$$]#,##0
    Y  entered values: Y=102262808  fmt #,##0
    AC  =AB165*365.25   <- as written in AC165  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=533.265
    AF  entered values: AF=0.7099  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG165,U:U,0))/1,INDEX(AC:AC,MATCH(AG165,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG165,AA:AA,0))/1,INDEX(V:V,MATCH(AG165,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG165,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH165; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=#N/A
    E,J:P,S,AI:AJ  EMPTY (no value, no formula)
[166] A="New Zealand" | B="NZL" | F="Netherlands" | G="NLD" | Q="Slovenia" | U="India" | AA="Uzbekistan" | AG="Zambia" | AL="Hepatomegaly due to schistosomiasis" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=5129730, H=2021, I=10.316, R=0.67, T=161, Z=161, AE=0.73, AK=179, AO=0.011
    W:X,AB,AD  entered values: W=1314, X=6996, AB=1.23, AD=1983  fmt [$$]#,##0
    Y  entered values: Y=1428627663  fmt #,##0
    AC  =AB166*365.25   <- as written in AC166  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=449.2575
    AF  entered values: AF=0.1068  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG166,U:U,0))/1,INDEX(AC:AC,MATCH(AG166,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG166,AA:AA,0))/1,INDEX(V:V,MATCH(AG166,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG166,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH166; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=356.08128
    E,J:P,S,V,AI:AJ  EMPTY (no value, no formula)
[167] A="Nicaragua" | B="NIC" | F="New Caledonia" | G="NCL" | Q="Solomon Islands" | U="China" | AA="Madagascar" | AG="Zimbabwe" | AL="Dysuria due to schistosomiasis" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    C:D,H:I,R,T,Z,AE,AK,AO  entered values: C=2021, D=6850546, H=2021, I=14.417, R=0.87, T=162, Z=162, AE=0.5, AK=180, AO=0.011
    W:X,AB,AD  entered values: W=4246, X=16829, AB=1.12, AD=515  fmt [$$]#,##0
    Y  entered values: Y=1425671352  fmt #,##0
    AC  =AB167*365.25   <- as written in AC167  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: AC=409.08
    AF  entered values: AF=0.7655  fmt 0.00%
    AH  =$AH$4*(AVERAGE.WEIGHTED(IFERROR(INDEX(V:V,MATCH(AG167,U:U,0))/1,INDEX(AC:AC,MATCH(AG167,AA:AA,0))),$W$3,IFERROR(INDEX(AC:AC,MATCH(AG167,AA:AA,0))/1,INDEX(V:V,MATCH(AG167,U:U,0))),$AE$3))*INDEX(R:R,MATCH(AG167,Q:Q,0))   <- Google-only formula recovered from the export wrapper, as in AH167; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: AH=1438.4748
    E,J:P,S,V,AI:AJ  EMPTY (no value, no formula)
[168] A="Niger" | B="NER" | F="New Zealand" | G="NZL" | Q="Somalia" | AL="Bladder pathology due to schistosomiasis" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=25252722, H=2021, I=12.436, R=0.36, AK=181, AO=0.011
    E,J:P,S:AJ  EMPTY (no value, no formula)
[169] A="Nigeria" | B="NGA" | F="Nicaragua" | G="NIC" | Q="South Africa" | AL="Hydronephrosis due to schistosomiasis" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=213401328, H=2021, I=20.507, R=0.48, AK=182, AO=0.011
    E,J:P,S:AJ  EMPTY (no value, no formula)
[170] A="Niue" | B="NIU" | F="Niger" | G="NER" | Q="South Korea" | AL="Mild skin disease without itch due to onchocerciasis" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=1957, H=2021, I=45.293, R=0.74, AK=197, AO=0.011
    E,J:P,S:AJ  EMPTY (no value, no formula)
[171] A="North America" | F="Nigeria" | G="NGA" | Q="South Sudan" | AL="Mild hearing loss due to chronic otitis media" | AM="Hearing loss, mild" | AN="has great difficulty hearing and understanding another person talking in a noisy place (for example, on an urban street)." | AP="(0.004-0.019)"
    C:D,H:I,AK,AO  entered values: C=2021, D=597123384, H=2021, I=37.117, AK=75, AO=0.01
    E,J:P,R:AJ  EMPTY (no value, no formula)
[172] A="North Korea" | B="PRK" | F="Niue" | G="NIU" | Q="Spain" | AL="Mild malaria with mild anemia" | AM="Infectious disease, acute episode, mild, with mild anemia" | AN="(combined DW)" | AP="(0.004-0.02)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=25971910, H=2021, I=13.96, R=0.74, AK=143, AO=0.009
    E,J:P,S:AJ  EMPTY (no value, no formula)
[173] A="North Macedonia" | B="MKD" | F="North Korea" | G="PRK" | Q="Sri Lanka" | AL="Primary infertility due to chlamydial infection" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=2103329, H=2021, I=13.24, R=0.27, AK=42, AO=0.008
    E,J:P,S:AJ  EMPTY (no value, no formula)
[174] A="Northern America (UN)" | F="North Macedonia" | G="MKD" | Q="Sudan" | AL="Primary infertility due to gonococcal infection" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=375278944, H=2021, I=9.562, R=0.18, AK=47, AO=0.008
    E,J:P,S:AJ  EMPTY (no value, no formula)
[175] A="Northern Mariana Islands" | B="MNP" | F="Northern America (UN)" | Q="Suriname" | AL="Primary infertility due to other sexually transmitted diseases" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=49503, H=2021, I=10.93, R=0.3, AK=58, AO=0.008
    E,G,J:P,S:AJ  EMPTY (no value, no formula)
[176] A="Norway" | B="NOR" | F="Northern Mariana Islands" | G="MNP" | Q="Sweden" | AL="Mild early syphilis infection" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=5403021, H=2021, I=12.236, R=1.02, AK=29, AO=0.006
    E,J:P,S:AJ  EMPTY (no value, no formula)
[177] A="Oceania" | F="Norway" | G="NOR" | Q="Switzerland" | AL="Mild chlamydial infection" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=44492065, H=2021, I=9.979, R=1.21, AK=39, AO=0.006
    E,J:P,S:AJ  EMPTY (no value, no formula)
[178] A="Oceania (UN)" | F="Oceania (UN)" | Q="Tajikistan" | AL="Mild gonococcal infection" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=44491724, H=2021, I=15.601, R=0.21, AK=51, AO=0.006
    E,G,J:P,S:AJ  EMPTY (no value, no formula)
[179] A="Oman" | B="OMN" | F="Oman" | G="OMN" | Q="Tanzania" | AL="Acute trichomoniasis infection" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=4520474, H=2021, I=18.419, R=0.39, AK=53, AO=0.006
    E,J:P,S:AJ  EMPTY (no value, no formula)
[180] A="Pakistan" | B="PAK" | F="Pakistan" | G="PAK" | Q="Thailand" | AL="Symptomatic genital herpes" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=231402112, H=2021, I=27.519, R=0.38, AK=55, AO=0.006
    E,J:P,S:AJ  EMPTY (no value, no formula)
[181] A="Palau" | B="PLW" | F="Palau" | G="PLW" | Q="Togo" | AL="Mild upper respiratory infections" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=18050, H=2021, I=15.158, R=0.42, AK=71, AO=0.006
    E,J:P,S:AJ  EMPTY (no value, no formula)
[182] A="Palestine" | B="PSE" | F="Palestine" | G="PSE" | Q="Tonga" | AL="Acute paratyphoid infection" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=5133393, H=2021, I=28.236, R=0.66, AK=92, AO=0.006
    E,J:P,S:AJ  EMPTY (no value, no formula)
[183] A="Panama" | B="PAN" | F="Panama" | G="PAN" | Q="Trinidad and Tobago" | AL="Mild malaria" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=4351264, H=2021, I=17.692, R=0.63, AK=137, AO=0.006
    E,J:P,S:AJ  EMPTY (no value, no formula)
[184] A="Papua New Guinea" | B="PNG" | F="Papua New Guinea" | G="PNG" | Q="Tunisia" | AL="Mild schistosomiasis" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=9949438, H=2021, I=25.514, R=0.34, AK=173, AO=0.006
    E,J:P,S:AJ  EMPTY (no value, no formula)
[185] A="Paraguay" | B="PRY" | F="Paraguay" | G="PRY" | Q="Turkey" | AL="Secondary infertility due to chlamydial infection" | AM="Infertility, secondary" | AN="has at least one child, and wants to have more children. The person has a fertile partner, but the couple cannot conceive." | AP="(0.002-0.011)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=6703802, H=2021, I=20.627, R=0.31, AK=43, AO=0.005
    E,J:P,S:AJ  EMPTY (no value, no formula)
[186] A="Peru" | B="PER" | F="Peru" | G="PER" | Q="Turkmenistan" | AL="Secondary infertility due to gonococcal infection" | AM="Infertility, secondary" | AN="has at least one child, and wants to have more children. The person has a fertile partner, but the couple cannot conceive." | AP="(0.002-0.011)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=33715464, H=2021, I=17.622, R=0.47, AK=48, AO=0.005
    E,J:P,S:AJ  EMPTY (no value, no formula)
[187] A="Philippines" | B="PHL" | F="Philippines" | G="PHL" | Q="Turks and Caicos Islands" | AL="Secondary infertility due to other sexually transmitted diseases" | AM="Infertility, secondary" | AN="has at least one child, and wants to have more children. The person has a fertile partner, but the couple cannot conceive." | AP="(0.002-0.011)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=113880336, H=2021, I=21.813, R=1.03, AK=59, AO=0.005
    E,J:P,S:AJ  EMPTY (no value, no formula)
[188] A="Poland" | B="POL" | F="Poland" | G="POL" | Q="Tuvalu" | AL="Mild anemia due to malaria parasitemia (PfPR)" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=38307724, H=2021, I=9.488, R=1.04, AK=149, AO=0.004
    E,J:P,S:AJ  EMPTY (no value, no formula)
[189] A="Portugal" | B="PRT" | F="Portugal" | G="PRT" | Q="Uganda" | AL="Mild anemia due to malaria vivax (PvPR)" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=10290109, H=2021, I=7.833, R=0.36, AK=150, AO=0.004
    E,J:P,S:AJ  EMPTY (no value, no formula)
[190] A="Puerto Rico" | B="PRI" | F="Puerto Rico" | G="PRI" | Q="Ukraine" | AL="Mild anemia due to schistosomiasis" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=3256030, H=2021, I=8.144, R=0.34, AK=174, AO=0.004
    E,J:P,S:AJ  EMPTY (no value, no formula)
[191] A="Qatar" | B="QAT" | F="Qatar" | G="QAT" | Q="United Arab Emirates" | AL="Asymptomatic early syphilis infection" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=2688239, H=2021, I=9.816, R=0.58, AK=30, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[192] A="Reunion" | B="REU" | F="Reunion" | G="REU" | Q="United Kingdom" | AL="Asymptomatic adult tertiary syphilis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=966132, H=2021, I=14.562, R=0.95, AK=34, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[193] A="Romania" | B="ROU" | F="Romania" | G="ROU" | Q="United States of America" | AL="Asymptomatic chlamydial infection" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=19328558, H=2021, I=10.105, R=1, AK=40, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[194] A="Russia" | B="RUS" | F="Russia" | G="RUS" | Q="Uruguay" | AL="Asymptomatic gonococcal infection" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=145102752, H=2021, I=9.643, R=0.69, AK=52, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[195] A="Rwanda" | B="RWA" | F="Rwanda" | G="RWA" | Q="Uzbekistan" | AL="Asymptomatic trichomoniasis infection" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=13461891, H=2021, I=29.976, R=0.23, AK=54, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[196] A="Saint Barthelemy" | B="BLM" | F="Saint Barthelemy" | G="BLM" | Q="Vanuatu" | AL="Asymptomatic genital herpes" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=10888, H=2021, I=8.161, R=0.98, AK=57, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[197] A="Saint Helena" | B="SHN" | F="Saint Helena" | G="SHN" | AL="Latent tuberculosis infection" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=5428, H=2021, I=7.659, AK=63, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[198] A="Saint Kitts and Nevis" | B="KNA" | F="Saint Kitts and Nevis" | G="KNA" | Q="Vietnam" | AL="Asymptomatic malaria parasitemia (PfPR)" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=47631, H=2021, I=12.125, R=0.32, AK=155, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[199] A="Saint Lucia" | B="LCA" | F="Saint Lucia" | G="LCA" | AL="Asymptomatic malaria vivax (PvPR)" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=179663, H=2021, I=11.49, AK=156, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[200] A="Saint Martin (French part)" | B="MAF" | F="Saint Martin (French part)" | G="MAF" | Q="Zambia" | AL="Asymptomatic Chagas disease" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=31964, H=2021, I=15.053, R=0.32, AK=158, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[201] A="Saint Pierre and Miquelon" | B="SPM" | F="Saint Pierre and Miquelon" | G="SPM" | Q="Zimbabwe" | AL="Prevalence of detectable microfiliaria due to lymphatic filariasis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=5905, H=2021, I=7.577, R=0.76, AK=192, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[202] A="Saint Vincent and the Grenadines" | B="VCT" | F="Saint Vincent and the Grenadines" | G="VCT" | Q="West Bank and Gaza" | AL="Asymptomatic onchocerciasis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,R,AK,AO  entered values: C=2021, D=104340, H=2021, I=12.901, R=0.59, AK=196, AO=0
    E,J:P,S:AJ,AN  EMPTY (no value, no formula)
[203] A="Samoa" | B="WSM" | F="Samoa" | G="WSM" | AL="Moderate skin disease due to onchocerciasis" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    C:D,H:I,AK,AO  entered values: C=2021, D=218781, H=2021, I=27.254, AK=200, AO=0.188
    E,J:AJ  EMPTY (no value, no formula)
[204] A="San Marino" | B="SMR" | F="San Marino" | G="SMR" | AL="Severe skin disease due to onchocerciasis" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    C:D,H:I,AK,AO  entered values: C=2021, D=33772, H=2021, I=5.987, AK=201, AO=0.188
    E,J:AJ  EMPTY (no value, no formula)
[205] A="Sao Tome and Principe" | B="STP" | F="Sao Tome and Principe" | G="STP" | AL="Moderate vision impairment due to onchocerciasis" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    C:D,H:I,AK,AO  entered values: C=2021, D=223118, H=2021, I=28.263, AK=202, AO=0.031
    E,J:AJ  EMPTY (no value, no formula)
[206] A="Saudi Arabia" | B="SAU" | F="Saudi Arabia" | G="SAU" | AL="Severe vision impairment due to onchocerciasis" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    C:D,H:I,AK,AO  entered values: C=2021, D=35950396, H=2021, I=17.473, AK=203, AO=0.184
    E,J:AJ  EMPTY (no value, no formula)
[207] A="Senegal" | B="SEN" | F="Senegal" | G="SEN" | AL="Blindness due to onchocerciasis" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    C:D,H:I,AK,AO  entered values: C=2021, D=16876726, H=2021, I=32.573, AK=204, AO=0.187
    E,J:AJ  EMPTY (no value, no formula)
[208] A="Serbia" | B="SRB" | F="Serbia" | G="SRB" | AL="Moderate vision impairment due to trachoma" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    C:D,H:I,AK,AO  entered values: C=2021, D=7296771, H=2021, I=9.266, AK=205, AO=0.031
    E,J:AJ  EMPTY (no value, no formula)
[209] A="Seychelles" | B="SYC" | F="Seychelles" | G="SYC" | AL="Severe vision impairment due to trachoma" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    C:D,H:I,AK,AO  entered values: C=2021, D=106486, H=2021, I=15.433, AK=206, AO=0.184
    E,J:AJ  EMPTY (no value, no formula)
[210] A="Sierra Leone" | B="SLE" | F="Sierra Leone" | G="SLE" | AL="Blindness due to trachoma" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    C:D,H:I,AK,AO  entered values: C=2021, D=8420642, H=2021, I=31.36, AK=207, AO=0.187
    E,J:AJ  EMPTY (no value, no formula)
[211] A="Singapore" | B="SGP" | F="Singapore" | G="SGP" | AL="Post-dengue chronic fatigue syndrome" | AM="Infectious disease, post-acute consequences (fatigue, emotional lability, insomnia)" | AN="is always tired and easily upset. The person feels pain all over the body and is depressed." | AP="(0.148-0.308)"
    C:D,H:I,AK,AO  entered values: C=2021, D=5941063, H=2021, I=7.117, AK=208, AO=0.219
    E,J:AJ  EMPTY (no value, no formula)
[212] A="Sint Maarten (Dutch part)" | B="SXM" | F="Sint Maarten (Dutch part)" | G="SXM" | AL="Moderate dengue" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,AK,AO  entered values: C=2021, D=44061, H=2021, I=7.655, AK=209, AO=0.051
    E,J:AJ  EMPTY (no value, no formula)
[213] A="Slovakia" | B="SVK" | F="Slovakia" | G="SVK" | AL="Severe dengue" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,AK,AO  entered values: C=2021, D=5447621, H=2021, I=9.979, AK=210, AO=0.133
    E,J:AJ  EMPTY (no value, no formula)
[214] A="Slovenia" | B="SVN" | F="Slovenia" | G="SVN" | AL="Asymptomatic yellow fever" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=2119408, H=2021, I=9.044, AK=211, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[215] A="Solomon Islands" | B="SLB" | F="Small island developing states (SIDS)" | AL="Moderate yellow fever" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,AK,AO  entered values: C=2021, D=707855, H=2021, I=17.179, AK=212, AO=0.051
    E,G,J:AJ  EMPTY (no value, no formula)
[216] A="Somalia" | B="SOM" | F="Solomon Islands" | G="SLB" | AL="Severe yellow fever" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,AK,AO  entered values: C=2021, D=17065588, H=2021, I=29.785, AK=213, AO=0.133
    E,J:AJ  EMPTY (no value, no formula)
[217] A="South Africa" | B="ZAF" | F="Somalia" | G="SOM" | AL="Rabies" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,AK,AO  entered values: C=2021, D=59392256, H=2021, I=43.561, AK=214, AO=0.133
    E,J:AJ  EMPTY (no value, no formula)
[218] A="South America" | F="South Africa" | G="ZAF" | AL="Asymptomatic ascariasis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=434254167, H=2021, I=19.821, AK=215, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[219] A="South Korea" | B="KOR" | F="South Korea" | G="KOR" | AL="Heavy infestation of ascariasis" | AM="Intestinal nematode infections, symptomatic" | AN="has cramping pain and a bloated feeling in the belly." | AP="(0.015-0.043)"
    C:D,H:I,AK,AO  entered values: C=2021, D=51830136, H=2021, I=5.579, AK=216, AO=0.027
    E,J:AJ  EMPTY (no value, no formula)
[220] A="South Sudan" | B="SSD" | F="South Sudan" | G="SSD" | AL="Mild abdominopelvic problems due to ascariasis" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    C:D,H:I,AK,AO  entered values: C=2021, D=10748278, H=2021, I=29.107, AK=217, AO=0.011
    E,J:AJ  EMPTY (no value, no formula)
[221] A="Spain" | B="ESP" | F="Spain" | G="ESP" | AL="Severe wasting due to ascariasis" | AM="Severe wasting" | AN="is extremely skinny and has no energy." | AP="(0.082-0.183)"
    C:D,H:I,AK,AO  entered values: C=2021, D=47486932, H=2021, I=7.553, AK=218, AO=0.128
    E,J:AJ  EMPTY (no value, no formula)
[222] A="Sri Lanka" | B="LKA" | F="Sri Lanka" | G="LKA" | AL="Asymptomatic trichuriasis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=21773438, H=2021, I=14.019, AK=219, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[223] A="Sudan" | B="SDN" | F="Sudan" | G="SDN" | AL="Heavy infestation of trichuriasis" | AM="Intestinal nematode infections, symptomatic" | AN="has cramping pain and a bloated feeling in the belly." | AP="(0.015-0.043)"
    C:D,H:I,AK,AO  entered values: C=2021, D=45657204, H=2021, I=33.596, AK=220, AO=0.027
    E,J:AJ  EMPTY (no value, no formula)
[224] A="Suriname" | B="SUR" | F="Suriname" | G="SUR" | AL="Mild abdominopelvic problems due to trichuriasis" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    C:D,H:I,AK,AO  entered values: C=2021, D=612989, H=2021, I=18.154, AK=221, AO=0.011
    E,J:AJ  EMPTY (no value, no formula)
[225] A="Sweden" | B="SWE" | F="Sweden" | G="SWE" | AL="Severe wasting due to trichuriasis" | AM="Severe wasting" | AN="is extremely skinny and has no energy." | AP="(0.082-0.183)"
    C:D,H:I,AK,AO  entered values: C=2021, D=10467095, H=2021, I=10.868, AK=222, AO=0.128
    E,J:AJ  EMPTY (no value, no formula)
[226] A="Switzerland" | B="CHE" | F="Switzerland" | G="CHE" | AL="Asymptomatic hookworm disease" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=8691409, H=2021, I=10.033, AK=223, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[227] A="Syria" | B="SYR" | F="Syria" | G="SYR" | AL="Mild anemia due to hookworm disease" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    C:D,H:I,AK,AO  entered values: C=2021, D=21324366, H=2021, I=20.111, AK=224, AO=0.004
    E,J:AJ  EMPTY (no value, no formula)
[228] A="Taiwan" | B="TWN" | F="Taiwan" | G="TWN" | AL="Moderate anemia due to hookworm disease" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    C:D,H:I,AK,AO  entered values: C=2021, D=23859904, H=2021, I=7.795, AK=225, AO=0.052
    E,J:AJ  EMPTY (no value, no formula)
[229] A="Tajikistan" | B="TJK" | F="Tajikistan" | G="TJK" | AL="Severe anemia due to hookworm disease" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    C:D,H:I,AK,AO  entered values: C=2021, D=9750078, H=2021, I=26.749, AK=226, AO=0.149
    E,J:AJ  EMPTY (no value, no formula)
[230] A="Tanzania" | B="TZA" | F="Tanzania" | G="TZA" | AL="Heavy infestation of hookworm" | AM="Intestinal nematode infections, symptomatic" | AN="has cramping pain and a bloated feeling in the belly." | AP="(0.015-0.043)"
    C:D,H:I,AK,AO  entered values: C=2021, D=63588332, H=2021, I=36.21, AK=227, AO=0.027
    E,J:AJ  EMPTY (no value, no formula)
[231] A="Thailand" | B="THA" | F="Thailand" | G="THA" | AL="Mild abdominopelvic problems due to hookworm disease" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    C:D,H:I,AK,AO  entered values: C=2021, D=71601104, H=2021, I=8.999, AK=228, AO=0.011
    E,J:AJ  EMPTY (no value, no formula)
[232] A="Togo" | B="TGO" | F="Togo" | G="TGO" | AL="Severe wasting due to hookworm disease" | AM="Severe wasting" | AN="is extremely skinny and has no energy." | AP="(0.082-0.183)"
    C:D,H:I,AK,AO  entered values: C=2021, D=8644829, H=2021, I=31.856, AK=229, AO=0.128
    E,J:AJ  EMPTY (no value, no formula)
[233] A="Tokelau" | B="TKL" | F="Tokelau" | G="TKL" | AL="Asymptomatic clonorchiasis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=1869, H=2021, I=18.707, AK=230, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[234] A="Tonga" | B="TON" | F="Tonga" | G="TON" | AL="Asymptomatic fascioliasis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=106034, H=2021, I=23.045, AK=231, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[235] A="Trinidad and Tobago" | B="TTO" | F="Trinidad and Tobago" | G="TTO" | AL="Asymptomatic intestinal fluke infection" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=1525671, H=2021, I=11.687, AK=232, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[236] A="Tunisia" | B="TUN" | F="Tunisia" | G="TUN" | AL="Asymptomatic opisthorchiasis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=12262949, H=2021, I=16.093, AK=233, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[237] A="Turkey" | B="TUR" | F="Turkey" | G="TUR" | AL="Asymptomatic paragonimiasis" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=84775408, H=2021, I=14.678, AK=234, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[238] A="Turkmenistan" | B="TKM" | F="Turkmenistan" | G="TKM" | AL="Mild paragonimiasis due to food-borne trematodiases" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    C:D,H:I,AK,AO  entered values: C=2021, D=6341850, H=2021, I=21.592, AK=235, AO=0.019
    E,J:AJ  EMPTY (no value, no formula)
[239] A="Turks and Caicos Islands" | B="TCA" | F="Turks and Caicos Islands" | G="TCA" | AL="Moderate paragonimiasis due to food-borne trematodiases" | AM="COPD and other chronic respiratory problems, moderate" | AN="has cough, wheezing and shortness of breath, even after light physical activity. The person feels tired and can walk only short distances or climb only a few stairs." | AP="(0.153-0.31)"
    C:D,H:I,AK,AO  entered values: C=2021, D=45141, H=2021, I=12.476, AK=236, AO=0.225
    E,J:AJ  EMPTY (no value, no formula)
[240] A="Tuvalu" | B="TUV" | F="Tuvalu" | G="TUV" | AL="Severe paragonimiasis due to food-borne trematodiases" | AM="COPD and other chronic respiratory problems, severe" | AN="has cough, wheezing and shortness of breath all the time. The person has great difficulty walking even short distances or climbing any stairs, feels tired when at rest, and is anxious." | AP="(0.273-0.556)"
    C:D,H:I,AK,AO  entered values: C=2021, D=11229, H=2021, I=23.484, AK=237, AO=0.408
    E,J:AJ  EMPTY (no value, no formula)
[241] A="Uganda" | B="UGA" | F="Uganda" | G="UGA" | AL="Heavy clonorchiasis due to food-borne trematodiases" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,AK,AO  entered values: C=2021, D=45853780, H=2021, I=36.795, AK=238, AO=0.114
    E,J:AJ  EMPTY (no value, no formula)
[242] A="Ukraine" | B="UKR" | F="Ukraine" | G="UKR" | AL="Heavy fascioliasis due to food-borne trematodiases" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,AK,AO  entered values: C=2021, D=43531424, H=2021, I=7.721, AK=239, AO=0.114
    E,J:AJ  EMPTY (no value, no formula)
[243] A="United Arab Emirates" | B="ARE" | F="United Arab Emirates" | G="ARE" | AL="Heavy intestinal fluke infection due to food-borne trematodiases" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,AK,AO  entered values: C=2021, D=9365149, H=2021, I=10.307, AK=240, AO=0.114
    E,J:AJ  EMPTY (no value, no formula)
[244] A="United Kingdom" | B="GBR" | F="United Kingdom" | G="GBR" | AL="Heavy opisthorchiasis due to food-borne trematodiases" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    C:D,H:I,AK,AO  entered values: C=2021, D=67281040, H=2021, I=10.081, AK=241, AO=0.114
    E,J:AJ  EMPTY (no value, no formula)
[245] A="United States" | B="USA" | F="United States" | G="USA" | AL="Cerebral paragonimiasis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,AK  entered values: C=2021, D=336997632, H=2021, I=11.056, AK=242
    E,J:AJ  EMPTY (no value, no formula)
[246] A="United States Virgin Islands" | B="VIR" | F="United States Virgin Islands" | G="VIR" | AL="Cerebral paragonimiasis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,AK  entered values: C=2021, D=100100, H=2021, I=11.444, AK=243
    E,J:AJ  EMPTY (no value, no formula)
[247] A="Upper-middle-income countries" | F="Upper-middle-income countries" | AL="Cerebral paragonimiasis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,AK  entered values: C=2021, D=2548718303, H=2021, I=10.584, AK=244
    E,G,J:AJ  EMPTY (no value, no formula)
[248] A="Uruguay" | B="URY" | F="Uruguay" | G="URY" | AL="Disfigurement level 1 due to leprosy" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    C:D,H:I,AK,AO  entered values: C=2021, D=3426265, H=2021, I=10.473, AK=245, AO=0.011
    E,J:AJ  EMPTY (no value, no formula)
[249] A="Uzbekistan" | B="UZB" | F="Uzbekistan" | G="UZB" | AL="Disfigurement level 2 due to leprosy" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    C:D,H:I,AK,AO  entered values: C=2021, D=34081452, H=2021, I=23.551, AK=246, AO=0.067
    E,J:AJ  EMPTY (no value, no formula)
[250] A="Vanuatu" | B="VUT" | F="Vanuatu" | G="VUT" | AL="Ebola cases" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    C:D,H:I,AK,AO  entered values: C=2021, D=319146, H=2021, I=29.438, AK=247, AO=0.133
    E,J:AJ  EMPTY (no value, no formula)
[251] A="Venezuela" | B="VEN" | F="Vatican" | G="VAT" | AL="Post-Ebola chronic fatigue syndrome" | AM="Infectious disease, post-acute consequences (fatigue, emotional lability, insomnia)" | AN="is always tired and easily upset. The person feels pain all over the body and is depressed." | AP="(0.148-0.308)"
    C:D,H:I,AK,AO  entered values: C=2021, D=28199862, H=2021, I=4.142, AK=248, AO=0.219
    E,J:AJ  EMPTY (no value, no formula)
[252] A="Vietnam" | B="VNM" | F="Venezuela" | G="VEN" | AL="Guillainâ€“BarrÃ© syndrome due to Zika infection" | AM="Spinal cord lesion below neck level (treated)" | AN="is paralyzed from the waist down, cannot feel or move the legs and has difficulties with urine and bowel control. The person uses a wheelchair to move around." | AP="(0.198-0.414)"
    C:D,H:I,AK,AO  entered values: C=2021, D=97468024, H=2021, I=15.877, AK=249, AO=0.296
    E,J:AJ  EMPTY (no value, no formula)
[253] A="Wallis and Futuna" | B="WLF" | F="Vietnam" | G="VNM" | AL="Congenital Zika syndrome" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,AK  entered values: C=2021, D=11654, H=2021, I=15.008, AK=250
    E,J:AJ  EMPTY (no value, no formula)
[254] A="Western Sahara" | B="ESH" | F="Wallis and Futuna" | G="WLF" | AL="Congenital Zika syndrome" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    C:D,H:I,AK  entered values: C=2021, D=565590, H=2021, I=11.816, AK=251
    E,J:AJ  EMPTY (no value, no formula)
[255] A="World" | B="OWID_WRL" | F="Western Sahara" | G="ESH" | AL="Acute Zika infection" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    C:D,H:I,AK,AO  entered values: C=2021, D=7909295104, H=2021, I=16.781, AK=252, AO=0.051
    E,J:AJ  EMPTY (no value, no formula)
[256] A="Yemen" | B="YEM" | F="World" | G="OWID_WRL" | AL="Asymptomatic Zika infection" | AM="Asymptomatic" | AP="(0-0)"
    C:D,H:I,AK,AO  entered values: C=2021, D=32981644, H=2021, I=16.94, AK=253, AO=0
    E,J:AJ,AN  EMPTY (no value, no formula)
[257] A="Zambia" | B="ZMB" | F="Yemen" | G="YEM" | AL="Moderate pain and limited mobility due to guinea worm" | AM="Musculoskeletal problems, lower limbs, moderate" | AN="has moderate pain in the leg, which makes the person limp, and causes some difficulty walking, standing, lifting and carrying heavy things, getting up and down and sleeping." | AP="(0.054-0.11)"
    C:D,H:I,AK,AO  entered values: C=2021, D=19473132, H=2021, I=30.544, AK=254, AO=0.079
    E,J:AJ  EMPTY (no value, no formula)
[258] A="Zimbabwe" | B="ZWE" | F="Zambia" | G="ZMB" | AL="Mild pain due to Guinea worm emergence" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    C:D,H:I,AK,AO  entered values: C=2021, D=15993525, H=2021, I=34.511, AK=255, AO=0.027
    E,J:AJ  EMPTY (no value, no formula)
[259] F="Zimbabwe" | G="ZWE" | AL="Acute infection due to other neglected tropical diseases" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    H:I,AK  entered values: H=2021, I=30.537, AK=256
    J:AJ  EMPTY (no value, no formula)
[260] AL="Mild anemia due to other neglected tropical diseases" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=257, AO=0.004
[261] AL="Moderate anemia due to other neglected tropical diseases" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=258, AO=0.052
[262] AL="Severe anemia due to other neglected tropical diseases" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=259, AO=0.149
[263] AL="Acute meningitis" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=260, AO=0.133
[264] AL="Acute viral meningitis" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=261, AO=0.133
[265] AL="Mild behavioral problems due to meningitis" | AM="Attention deficit hyperactivity disorder" | AN="is hyperactive and has difficulty concentrating, remembering things, and completing tasks." | AP="(0.028-0.066)"
    AK,AO  entered values: AK=262, AO=0.045
[266] AL="Borderline intellectual disability due to meningitis" | AM="Borderline intellectual functioning" | AN="is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.005-0.02)"
    AK,AO  entered values: AK=263, AO=0.011
[267] AL="Mild intellectual disability due to meningitis" | AM="Intellectual disability / mental retardation, mild" | AN="has low intelligence and is slow in learning at school. As an adult, the person can live independently, but often needs help to raise children and can only work at simple supervised jobs." | AP="(0.026-0.064)"
    AK,AO  entered values: AK=264, AO=0.043
[268] AL="Mild hearing loss due to meningitis" | AM="Hearing loss, mild" | AN="has great difficulty hearing and understanding another person talking in a noisy place (for example, on an urban street)." | AP="(0.004-0.019)"
    AK,AO  entered values: AK=265, AO=0.01
[269] AL="Moderate hearing loss due to meningitis" | AM="Hearing loss, moderate" | AN="is unable to hear and understand another person talking in a noisy place (for example, on an urban street), and has difficulty hearing another person talking even in a quiet place or on the phone." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=266, AO=0.027
[270] AL="Severe hearing loss due to meningitis" | AM="Hearing loss, severe" | AN="is unable to hear and understand another person talking, even in a quiet place, and unable to take part in a phone conversation. Difficulties with communicating and relating to others cause emotional impact at times (for example worry or depression)." | AP="(0.105-0.227)"
    AK,AO  entered values: AK=267, AO=0.158
[271] AL="Profound hearing loss due to meningitis" | AM="Hearing loss, profound" | AN="is unable to hear and understand another person talking, even in a quiet place, is unable to take part in a phone conversation, and has great difficulty hearing anything in any other situation. Difficulties with communicating and relating to othersoften cause worry, depression, and loneliness." | AP="(0.134-0.288)"
    AK,AO  entered values: AK=268, AO=0.204
[272] AL="Complete hearing loss due to meningitis" | AM="Hearing loss, complete" | AN="cannot hear at all in any situation, including even the loudest sounds, and cannot communicate verbally or use a phone. Difficulties with communicating and relating to others often cause worry, depression or loneliness." | AP="(0.144-0.307)"
    AK,AO  entered values: AK=269, AO=0.215
[273] AL="Mild hearing loss with ringing due to meningitis" | AM="Hearing loss, mild, with ringing" | AN="has great difficulty hearing and understanding another person talking in a noisy place (for example, on an urban street), and sometimes has annoying ringing in the ears." | AP="(0.012-0.036)"
    AK,AO  entered values: AK=270, AO=0.021
[274] AL="Moderate hearing loss with ringing due to meningitis" | AM="Hearing loss, moderate, with ringing" | AN="is unable to hear and understand another person talking in a noisy place (for example, on an urban street), and has difficulty hearing another person talking even in a quiet place or on the phone, and has annoying ringing in the ears for more than 5 minutes at a time, almost everyday." | AP="(0.049-0.107)"
    AK,AO  entered values: AK=271, AO=0.074
[275] AL="Severe hearing loss with ringing due to meningitis" | AM="Hearing loss, severe, with ringing" | AN="is unable to hear and understand another person talking, even in a quiet place, and unable to take part in a phone conversation, and has annoying ringing in the ears for more than 5 minutes at a time, almost everyday. Difficulties with communicating and relating to others cause emotional impact at times (for example worry or depression)." | AP="(0.175-0.36)"
    AK,AO  entered values: AK=272, AO=0.261
[276] AL="Profound hearing loss with ringing due to meningitis" | AM="Hearing loss, profound, with ringing" | AN="is unable to hear and understand another person talking, even in a quiet place, is unable to take part in a phone conversation, has great difficulty hearing anything in any other situation, and has annoying ringing in the ears for more than 5 minutes at a time, several times a day. Difficulties with communicating and relating to others often cause worry, depression, or loneliness." | AP="(0.182-0.387)"
    AK,AO  entered values: AK=273, AO=0.277
[277] AL="Complete hearing loss with ringing due to meningitis" | AM="Hearing loss, complete, with ringing" | AN="cannot hear at all in any situation, including even the loudest sounds, and cannot communicate verbally or use a phone, and has very annoying ringing in the ears for more than half of the day. Difficulties with communicating and relating to others often cause worry, depression or loneliness." | AP="(0.212-0.435)"
    AK,AO  entered values: AK=274, AO=0.316
[278] AL="Moderate vision impairment due to meningitis" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=275, AO=0.031
[279] AL="Severe vision impairment due to meningitis" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=276, AO=0.184
[280] AL="Blindness due to meningitis" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=277, AO=0.187
[281] AL="Mild motor impairment due to long term due to meningitis" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=278, AO=0.01
[282] AL="Moderate motor impairment due to meningitis" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=279, AO=0.061
[283] AL="Severe motor impairment due to meningitis" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=280, AO=0.402
[284] AL="Mild motor plus cognitive impairments due to meningitis" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=281, AO=0.031
[285] AL="Moderate motor plus cognitive impairments due to meningitis" | AM="Motor plus cognitive impairments, moderate" | AN="has some difficulty in moving around, holding objects, dressing and sitting upright, but can walk without help. The person has low intelligence and is slow in learning to speak and to do simple tasks." | AP="(0.134-0.29)"
    AK,AO  entered values: AK=282, AO=0.203
[286] AL="Severe motor plus cognitive impairments due to meningitis" | AM="Motor plus cognitive impairments, severe" | AN="cannot move around without help, and cannot lift or hold objects, get dressed or sit upright. The person also has very low intelligence, speaks few words, and needs constant supervision and help with all daily activities." | AP="(0.374-0.702)"
    AK,AO  entered values: AK=283, AO=0.542
[287] AL="Moderately severe hearing loss due to meningitis" | AM="Hearing loss, moderately severe" | AN="(custom DW from hearing loss impairment envelope)" | AP="(0.064-0.129)"
    AK,AO  entered values: AK=284, AO=0.092
[288] AL="Moderately severe hearing loss with ringing due to meningitis" | AM="Hearing loss, moderately severe, with ringing" | AN="(custom DW from hearing loss impairment envelope)" | AP="(0.115-0.231)"
    AK,AO  entered values: AK=285, AO=0.167
[289] AL="Monocular distance vision loss due to meningitis" | AM="Distance vision, monocular" | AN="is blind in one eye and has difficulty judging distances" | AP="(0.009-0.029)"
    AK,AO  entered values: AK=286, AO=0.017
[290] AL="Epilepsy due to meningitis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=287
[291] AL="Epilepsy due to meningitis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=288
[292] AL="Epilepsy due to meningitis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=289
[293] AL="Acute encephalitis" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=290, AO=0.133
[294] AL="Mild behavioral problems due to encephalitis" | AM="Attention deficit hyperactivity disorder" | AN="is hyperactive and has difficulty concentrating, remembering things, and completing tasks." | AP="(0.028-0.066)"
    AK,AO  entered values: AK=291, AO=0.045
[295] AL="Borderline intellectual disability due to encephalitis" | AM="Borderline intellectual functioning" | AN="is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.005-0.02)"
    AK,AO  entered values: AK=292, AO=0.011
[296] AL="Mild intellectual disability due to encephalitis" | AM="Intellectual disability / mental retardation, mild" | AN="has low intelligence and is slow in learning at school. As an adult, the person can live independently, but often needs help to raise children and can only work at simple supervised jobs." | AP="(0.026-0.064)"
    AK,AO  entered values: AK=293, AO=0.043
[297] AL="Moderate vision impairment due to encephalitis" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=294, AO=0.031
[298] AL="Severe vision impairment due to encephalitis" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=295, AO=0.184
[299] AL="Blindness due to encephalitis" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=296, AO=0.187
[300] AL="Mild motor impairment due to long term due to encephalitis" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=297, AO=0.01
[301] AL="Moderate motor impairment due to encephalitis" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=298, AO=0.061
[302] AL="Severe motor impairment due to encephalitis" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=299, AO=0.402
[303] AL="Mild motor plus cognitive impairments due to encephalitis" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=300, AO=0.031
[304] AL="Moderate motor plus cognitive impairments due to encephalitis" | AM="Motor plus cognitive impairments, moderate" | AN="has some difficulty in moving around, holding objects, dressing and sitting upright, but can walk without help. The person has low intelligence and is slow in learning to speak and to do simple tasks." | AP="(0.134-0.29)"
    AK,AO  entered values: AK=301, AO=0.203
[305] AL="Severe motor plus cognitive impairments due to encephalitis" | AM="Motor plus cognitive impairments, severe" | AN="cannot move around without help, and cannot lift or hold objects, get dressed or sit upright. The person also has very low intelligence, speaks few words, and needs constant supervision and help with all daily activities." | AP="(0.374-0.702)"
    AK,AO  entered values: AK=302, AO=0.542
[306] AL="Monocular distance vision loss due to encephalitis" | AM="Distance vision, monocular" | AN="is blind in one eye and has difficulty judging distances" | AP="(0.009-0.029)"
    AK,AO  entered values: AK=303, AO=0.017
[307] AL="Epilepsy due to encephalitis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=304
[308] AL="Epilepsy due to encephalitis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=305
[309] AL="Epilepsy due to encephalitis" | AM="Epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=306
[310] AL="Moderate diphtheria" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=307, AO=0.051
[311] AL="Severe diphtheria" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=308, AO=0.133
[312] AL="Whooping cough" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=309, AO=0.051
[313] AL="Severe tetanus" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=310, AO=0.133
[314] AL="Mild motor impairment due to neonatal tetanus" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=311, AO=0.01
[315] AL="Moderate motor impairment due to neonatal tetanus" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=312, AO=0.061
[316] AL="Severe motor impairment due to neonatal tetanus" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=313, AO=0.402
[317] AL="Mild motor plus cognitive impairments due to neonatal tetanus" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=314, AO=0.031
[318] AL="Moderate motor impairment with blindness due to neonatal tetanus" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    AK,AO  entered values: AK=315, AO=0.236
[319] AL="Moderate motor impairment with epilepsy due to neonatal tetanus" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=316
[320] AL="Moderate motor impairment with epilepsy due to neonatal tetanus" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=317
[321] AL="Moderate motor impairment with epilepsy due to neonatal tetanus" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=318
[322] AL="Moderate motor impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=319
[323] AL="Moderate motor impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=320
[324] AL="Moderate motor impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=321
[325] AL="Moderate motor impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=322
[326] AL="Moderate motor plus cognitive impairment with blindness due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=323, AO=0.351
[327] AL="Moderate motor plus cognitive impairment with blindness due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=324, AO=0.351
[328] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=325
[329] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=326
[330] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=327
[331] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=328
[332] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=329
[333] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=330
[334] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=331
[335] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=332
[336] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=333
[337] AL="Severe motor impairment with blindness due to neonatal tetanus" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    AK,AO  entered values: AK=334, AO=0.512
[338] AL="Severe motor impairment with epilepsy due to neonatal tetanus" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=335
[339] AL="Severe motor impairment with epilepsy due to neonatal tetanus" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=336
[340] AL="Severe motor impairment with epilepsy due to neonatal tetanus" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=337
[341] AL="Severe motor impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=338
[342] AL="Severe motor impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=339
[343] AL="Severe motor impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=340
[344] AL="Severe motor impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=341
[345] AL="Severe motor plus cognitive impairment with blindness due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=342, AO=0.625
[346] AL="Severe motor plus cognitive impairment with blindness due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=343, AO=0.625
[347] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=344
[348] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=345
[349] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=346
[350] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=347
[351] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=348
[352] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=349
[353] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=350
[354] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=351
[355] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal tetanus" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=352
[356] AL="Moderate measles" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=353, AO=0.051
[357] AL="Severe measles" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=354, AO=0.133
[358] AL="Chickenpox" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=355, AO=0.006
[359] AL:AM="Herpes zoster" | AN="has a blistering skin rash that causes pain, with some burning and itching." | AP="(0.035-0.09)"
    AK,AO  entered values: AK=356, AO=0.058
[360] AL="Moderate acute hepatitis A" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=357, AO=0.051
[361] AL="Severe acute hepatitis A" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=358, AO=0.133
[362] AL="Asymptomatic acute hepatitis A" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=359, AO=0
[363] AL="Moderate acute hepatitis B" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=360, AO=0.051
[364] AL="Severe acute hepatitis B" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=361, AO=0.133
[365] AL="Asymptomatic acute hepatitis B" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=362, AO=0
[366] AL="Moderate acute hepatitis C" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=363, AO=0.051
[367] AL="Severe acute hepatitis C" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=364, AO=0.133
[368] AL="Asymptomatic acute hepatitis C" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=365, AO=0
[369] AL="Moderate acute hepatitis E" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=366, AO=0.051
[370] AL="Severe acute hepatitis E" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=367, AO=0.133
[371] AL="Asymptomatic acute hepatitis E" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=368, AO=0
[372] AL="Guillain-BarrÃ© syndrome due to other infectious diseases" | AM="Spinal cord lesion below neck level (treated)" | AN="is paralyzed from the waist down, cannot feel or move the legs and has difficulties with urine and bowel control. The person uses a wheelchair to move around." | AP="(0.198-0.414)"
    AK,AO  entered values: AK=369, AO=0.296
[373] AL="Other infectious diseases" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=370
[374] AL="Mild anemia due to other infectious diseases" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=371, AO=0.004
[375] AL="Moderate anemia due to other infectious diseases" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=372, AO=0.052
[376] AL="Severe anemia due to other infectious diseases" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=373, AO=0.149
[377] AL="Mild anemia due to maternal hemorrhage" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=374, AO=0.004
[378] AL="Moderate anemia due to maternal hemorrhage" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=375, AO=0.052
[379] AL="Severe anemia due to maternal hemorrhage" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=376, AO=0.149
[380] AL="Maternal hemorrhage (< 1L blood lost)" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=377, AO=0.114
[381] AL="Maternal hemorrhage (> 1L blood lost)" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=378, AO=0.324
[382] AL="Infertility due to puerperal sepsis" | AM="Infertility, secondary" | AN="has at least one child, and wants to have more children. The person has a fertile partner, but the couple cannot conceive." | AP="(0.002-0.011)"
    AK,AO  entered values: AK=379, AO=0.005
[383] AL="Other maternal infections" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=380, AO=0.051
[384] AL="Puerperal sepsis" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=381, AO=0.133
[385] AL="Long term sequelae of severe pre-eclampsia" | AM="Tension-type headaches, mild motor plus cognitive impairment" | AN="(combined DW)" | AP="(0.041-0.103)"
    AK,AO  entered values: AK=382, AO=0.067
[386] AL="Long term sequelae of eclampsia" | AM="Tension-type headaches, mild motor plus cognitive impairment" | AN="(combined DW)" | AP="(0.041-0.103)"
    AK,AO  entered values: AK=383, AO=0.067
[387] AL="Other hypertensive disorders of pregnancy" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=384, AO=0.049
[388] AL="Severe pre-eclampsia" | AM="Moderate abdominal pain, tension-type headaches, mild motor plus cognitive impairment" | AN="(combined DW)" | AP="(0.12-0.239)"
    AK,AO  entered values: AK=385, AO=0.174
[389] AL="Eclampsia" | AM="Moderate abdominal pain and severe epilepsy" | AN="(combined DW)" | AP="(0.427-0.753)"
    AK,AO  entered values: AK=386, AO=0.602
[390] AL="Obstructed labor, acute event" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=387, AO=0.324
[391] AL:AM="Rectovaginal fistula" | AN="has an abnormal opening between her vagina and rectum causing flatulence and feces to escape through the vagina. The person gets infections in her vagina, and has pain when urinating." | AP="(0.339-0.657)"
    AK,AO  entered values: AK=388, AO=0.501
[392] AL:AM="Vesicovaginal fistula" | AN="has an abnormal opening between the bladder and the vagina, which makes her unable to control urinating. The woman is anxious and depressed." | AP="(0.227-0.478)"
    AK,AO  entered values: AK=389, AO=0.342
[393] AL="Maternal abortive outcome" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=390, AO=0.114
[394] AL="Ectopic Pregnancy" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=391, AO=0.114
[395] AL="Other maternal disorders" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=392
[396] AL="Mild motor impairment due to neonatal preterm birth complications <28wks" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=393, AO=0.01
[397] AL="Mild motor impairment due to neonatal preterm birth complications 28-32wks" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=394, AO=0.01
[398] AL="Mild motor impairment due to neonatal preterm birth complications 32-36wks" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=395, AO=0.01
[399] AL="Moderate motor impairment due to neonatal preterm birth complications 28-32wks" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=396, AO=0.061
[400] AL="Moderate motor impairment due to neonatal preterm birth complications <28wks" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=397, AO=0.061
[401] AL="Moderate motor impairment due to neonatal preterm birth complications 32-36wks" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=398, AO=0.061
[402] AL="Severe motor impairment due to neonatal preterm birth complications <28wks" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=399, AO=0.402
[403] AL="Severe motor impairment due to neonatal preterm birth complications 32-36wks" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=400, AO=0.402
[404] AL="Severe motor impairment due to neonatal preterm birth complications 28-32wks" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=401, AO=0.402
[405] AL="Mild motor plus cognitive impairments due to neonatal preterm birth complications <28wks" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=402, AO=0.031
[406] AL="Mild motor plus cognitive impairments due to neonatal preterm birth complications 28-32wks" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=403, AO=0.031
[407] AL="Mild motor plus cognitive impairments due to neonatal preterm birth complications 32-36wks" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=404, AO=0.031
[408] AL="Moderate motor impairment with blindness due to neonatal preterm birth complications <28wks" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    AK,AO  entered values: AK=405, AO=0.236
[409] AL="Moderate motor impairment with blindness due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    AK,AO  entered values: AK=406, AO=0.236
[410] AL="Moderate motor impairment with blindness due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    AK,AO  entered values: AK=407, AO=0.236
[411] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=408
[412] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=409
[413] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=410
[414] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=411
[415] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=412
[416] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=413
[417] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=414
[418] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=415
[419] AL="Moderate motor impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=416
[420] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=417
[421] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=418
[422] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=419
[423] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=420
[424] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=421
[425] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=422
[426] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=423
[427] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=424
[428] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=425
[429] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=426
[430] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=427
[431] AL="Moderate motor impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=428
[432] AL="Moderate motor plus cognitive impairment with blindness due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=429, AO=0.351
[433] AL="Moderate motor plus cognitive impairment with blindness due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=430, AO=0.351
[434] AL="Moderate motor plus cognitive impairment with blindness due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=431, AO=0.351
[435] AL="Moderate motor plus cognitive impairment with blindness due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=432, AO=0.351
[436] AL="Moderate motor plus cognitive impairment with blindness due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=433, AO=0.351
[437] AL="Moderate motor plus cognitive impairment with blindness due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=434, AO=0.351
[438] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=435
[439] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=436
[440] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=437
[441] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=438
[442] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=439
[443] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=440
[444] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=441
[445] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=442
[446] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=443
[447] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=444
[448] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=445
[449] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=446
[450] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=447
[451] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=448
[452] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=449
[453] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=450
[454] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=451
[455] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=452
[456] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=453
[457] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=454
[458] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=455
[459] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=456
[460] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=457
[461] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=458
[462] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=459
[463] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=460
[464] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=461
[465] AL="Severe motor impairment with blindness due to neonatal preterm birth complications 28-32wks" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    AK,AO  entered values: AK=462, AO=0.512
[466] AL="Severe motor impairment with blindness due to neonatal preterm birth complications <28wks" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    AK,AO  entered values: AK=463, AO=0.512
[467] AL="Severe motor impairment with blindness due to neonatal preterm birth complications 32-36wks" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    AK,AO  entered values: AK=464, AO=0.512
[468] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=465
[469] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=466
[470] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=467
[471] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=468
[472] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=469
[473] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=470
[474] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=471
[475] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=472
[476] AL="Severe motor impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=473
[477] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=474
[478] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=475
[479] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=476
[480] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=477
[481] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=478
[482] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=479
[483] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=480
[484] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=481
[485] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=482
[486] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=483
[487] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=484
[488] AL="Severe motor impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=485
[489] AL="Severe motor plus cognitive impairment with blindness due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=486, AO=0.625
[490] AL="Severe motor plus cognitive impairment with blindness due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=487, AO=0.625
[491] AL="Severe motor plus cognitive impairment with blindness due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=488, AO=0.625
[492] AL="Severe motor plus cognitive impairment with blindness due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=489, AO=0.625
[493] AL="Severe motor plus cognitive impairment with blindness due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=490, AO=0.625
[494] AL="Severe motor plus cognitive impairment with blindness due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=491, AO=0.625
[495] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=492
[496] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=493
[497] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=494
[498] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=495
[499] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=496
[500] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=497
[501] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=498
[502] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=499
[503] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=500
[504] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=501
[505] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=502
[506] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=503
[507] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=504
[508] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=505
[509] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=506
[510] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=507
[511] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 28-32wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=508
[512] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=509
[513] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=510
[514] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=511
[515] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=512
[516] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications <28wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=513
[517] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=514
[518] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=515
[519] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=516
[520] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=517
[521] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal preterm birth complications 32-36wks" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=518
[522] AL="Mild vision impairment due to retinopathy of prematurity" | AM="Distance vision, mild impairment" | AN="has some difficulty with distance vision, for example reading signs, but no other problems with eyesight." | AP="(0.001-0.007)"
    AK,AO  entered values: AK=519, AO=0.003
[523] AL="Moderate vision impairment due to retinopathy of prematurity" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=520, AO=0.031
[524] AL="Severe vision impairment due to retinopathy of prematurity" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=521, AO=0.184
[525] AL="Blindness due to retinopathy of prematurity" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=522, AO=0.187
[526] AL="Asymptomatic retinopathy of prematurity" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=523, AO=0
[527] AL="Asymptomatic neonatal preterm birth <28 weeks" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=524, AO=0
[528] AL="Asymptomatic neonatal preterm birth 28-<32 wks" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=525, AO=0
[529] AL="Asymptomatic neonatal preterm birth 32-<37wks" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=526, AO=0
[530] AL="Mild motor impairment due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=527, AO=0.01
[531] AL="Moderate motor impairment due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=528, AO=0.061
[532] AL="Severe motor impairment due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=529, AO=0.402
[533] AL="Mild motor plus cognitive impairments due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=530, AO=0.031
[534] AL="Moderate motor impairment with blindness due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    AK,AO  entered values: AK=531, AO=0.236
[535] AL="Moderate motor impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=532
[536] AL="Moderate motor impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=533
[537] AL="Moderate motor impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=534
[538] AL="Moderate motor impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=535
[539] AL="Moderate motor impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=536
[540] AL="Moderate motor impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=537
[541] AL="Moderate motor impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=538
[542] AL="Moderate motor plus cognitive impairment with blindness due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=539, AO=0.351
[543] AL="Moderate motor plus cognitive impairment with blindness due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=540, AO=0.351
[544] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=541
[545] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=542
[546] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=543
[547] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=544
[548] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=545
[549] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=546
[550] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=547
[551] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=548
[552] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=549
[553] AL="Severe motor impairment with blindness due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    AK,AO  entered values: AK=550, AO=0.512
[554] AL="Severe motor impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=551
[555] AL="Severe motor impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=552
[556] AL="Severe motor impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=553
[557] AL="Severe motor impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=554
[558] AL="Severe motor impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=555
[559] AL="Severe motor impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=556
[560] AL="Severe motor impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=557
[561] AL="Severe motor plus cognitive impairment with blindness due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=558, AO=0.625
[562] AL="Severe motor plus cognitive impairment with blindness due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=559, AO=0.625
[563] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=560
[564] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=561
[565] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=562
[566] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=563
[567] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=564
[568] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=565
[569] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=566
[570] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=567
[571] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal encephalopathy due to birth asphyxia and trauma" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=568
[572] AL="Asymptomatic neonatal encephalopathy due to birth asphyxia and trauma" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=569, AO=0
[573] AL="Mild motor impairment due to neonatal sepsis and other neonatal infections" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=570, AO=0.01
[574] AL="Moderate motor impairment due to neonatal sepsis and other neonatal infections" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=571, AO=0.061
[575] AL="Severe motor impairment due to neonatal sepsis and other neonatal infections" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=572, AO=0.402
[576] AL="Mild motor plus cognitive impairments due to neonatal sepsis and other neonatal infections" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=573, AO=0.031
[577] AL="Moderate motor impairment with blindness due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    AK,AO  entered values: AK=574, AO=0.236
[578] AL="Moderate motor impairment with blindness due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    AK,AO  entered values: AK=575, AO=0.236
[579] AL="Moderate motor impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=576
[580] AL="Moderate motor impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=577
[581] AL="Moderate motor impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=578
[582] AL="Moderate motor impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=579
[583] AL="Moderate motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=580
[584] AL="Moderate motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=581
[585] AL="Moderate motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=582
[586] AL="Moderate motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=583
[587] AL="Moderate motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=584
[588] AL="Moderate motor plus cognitive impairment with blindness due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=585, AO=0.351
[589] AL="Moderate motor plus cognitive impairment with blindness due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=586, AO=0.351
[590] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=587
[591] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=588
[592] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=589
[593] AL="Moderate motor plus cognitive impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=590
[594] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=591
[595] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=592
[596] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=593
[597] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=594
[598] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=595
[599] AL="Severe motor impairment with blindness due to neonatal sepsis and other neonatal infections Â" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    AK,AO  entered values: AK=596, AO=0.512
[600] AL="Severe motor impairment with blindness due to neonatal sepsis and other neonatal infections Â" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    AK,AO  entered values: AK=597, AO=0.512
[601] AL="Severe motor impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=598
[602] AL="Severe motor impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=599
[603] AL="Severe motor impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=600
[604] AL="Severe motor impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=601
[605] AL="Severe motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=602
[606] AL="Severe motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=603
[607] AL="Severe motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=604
[608] AL="Severe motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=605
[609] AL="Severe motor impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=606
[610] AL="Severe motor plus cognitive impairment with blindness due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=607, AO=0.625
[611] AL="Severe motor plus cognitive impairment with blindness due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=608, AO=0.625
[612] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=609
[613] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=610
[614] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=611
[615] AL="Severe motor plus cognitive impairment with epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=612
[616] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=613
[617] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=614
[618] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=615
[619] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=616
[620] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to neonatal sepsis and other neonatal infections" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=617
[621] AL="Asymptomatic neonatal sepsis and other neonatal infections" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=618, AO=0
[622] AL="Extreme hyperbilirubinemia due to hemolytic disease and other neonatal jaundice, without kernicterus" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=619, AO=0.324
[623] AL="Moderate motor impairment due to hemolytic disease and other neonatal jaundice" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=620, AO=0.061
[624] AL="Severe motor impairment severe due to hemolytic disease and other neonatal jaundice" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=621, AO=0.402
[625] AL="Moderate motor impairment with blindness due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor impairment with blindness" | AN="(combined DW)" | AP="(0.165-0.323)"
    AK,AO  entered values: AK=622, AO=0.236
[626] AL="Moderate motor impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=623
[627] AL="Moderate motor impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=624
[628] AL="Moderate motor impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=625
[629] AL="Moderate motor impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=626
[630] AL="Moderate motor impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=627
[631] AL="Moderate motor impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=628
[632] AL="Moderate motor impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=629
[633] AL="Moderate motor plus cognitive impairment with blindness due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=630, AO=0.351
[634] AL="Moderate motor plus cognitive impairment with blindness due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.245-0.467)"
    AK,AO  entered values: AK=631, AO=0.351
[635] AL="Moderate motor plus cognitive impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=632
[636] AL="Moderate motor plus cognitive impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=633
[637] AL="Moderate motor plus cognitive impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=634
[638] AL="Moderate motor plus cognitive impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=635
[639] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=636
[640] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=637
[641] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=638
[642] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=639
[643] AL="Moderate motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Moderate motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=640
[644] AL="Severe motor impairment with blindness due to hemolytic disease and other neonatal jaundice" | AM="Severe motor impairment with blindness" | AN="(combined DW)" | AP="(0.365-0.658)"
    AK,AO  entered values: AK=641, AO=0.512
[645] AL="Severe motor impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=642
[646] AL="Severe motor impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=643
[647] AL="Severe motor impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=644
[648] AL="Severe motor impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=645
[649] AL="Severe motor impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=646
[650] AL="Severe motor impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=647
[651] AL="Severe motor impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=648
[652] AL="Severe motor plus cognitive impairment with blindness due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=649, AO=0.625
[653] AL="Severe motor plus cognitive impairment with blindness due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with blindness" | AN="(combined DW)" | AP="(0.454-0.778)"
    AK,AO  entered values: AK=650, AO=0.625
[654] AL="Severe motor plus cognitive impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=651
[655] AL="Severe motor plus cognitive impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=652
[656] AL="Severe motor plus cognitive impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=653
[657] AL="Severe motor plus cognitive impairment with epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=654
[658] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=655
[659] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=656
[660] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=657
[661] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=658
[662] AL="Severe motor plus cognitive impairment with blindness and epilepsy due to hemolytic disease and other neonatal jaundice" | AM="Severe motor plus cognitive impairment with blindness and epilepsy" | AN="(combined DW)" | AO="--"
    AK  entered values: AK=659
[663] AL="Other neonatal disorders" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=660
[664] AL="Moderate wasting with edema" | AM="Kwashiorkor" | AN="is very tired and irritable and has diarrhea." | AP="(0.031-0.079)"
    AK,AO  entered values: AK=661, AO=0.051
[665] AL="Severe wasting without edema" | AM="Severe wasting" | AN="is extremely skinny and has no energy." | AP="(0.082-0.183)"
    AK,AO  entered values: AK=662, AO=0.128
[666] AL="Moderate wasting without edema" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=663, AO=0
[667] AL="Severe wasting with edema" | AM="Kwashiorkor and severe wasting" | AN="(combined DW)" | AP="(0.115-0.238)"
    AK,AO  entered values: AK=664, AO=0.172
[668] AL="Visible goiter without symptoms" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=665, AO=0.011
[669] AL="Visible goiter with profound intellectual disability due to iodine deficiency" | AM="Intellectual disability / mental retardation, profound and Iodine-deficiency goiter" | AN="(combined DW)" | AP="(0.252-0.475)"
    AK,AO  entered values: AK=666, AO=0.358
[670] AL="Visible goiter with severe intellectual disability due to iodine deficiency" | AM="Intellectual disability / mental retardation, severe and Iodine-deficiency goiter" | AN="(combined DW)" | AP="(0.233-0.438)"
    AK,AO  entered values: AK=667, AO=0.326
[671] AL="Asymptomatic vitamin A deficiency" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=668, AO=0
[672] AL="Moderate vision impairment loss due to vitamin A deficiency" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=669, AO=0.031
[673] AL="Severe vision impairment loss due to vitamin A deficiency" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=670, AO=0.184
[674] AL="Blindness due to vitamin A deficiency" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=671, AO=0.187
[675] AL="Vitamin A deficiency with mild anemia" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=672, AO=0.004
[676] AL="Vitamin A deficiency with moderate anemia" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=673, AO=0.052
[677] AL="Vitamin A deficiency with severe anemia" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=674, AO=0.149
[678] AL="Mild iron-deficiency anemia" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=675, AO=0.004
[679] AL="Moderate iron-deficiency anemia" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=676, AO=0.052
[680] AL="Severe iron-deficiency anemia" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=677, AO=0.149
[681] AL="Other nutritional deficiencies" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=678
[682] AL="Diagnosis and primary therapy phase of mouth cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=679, AO=0.288
[683] AL="Metastatic phase of mouth cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=680, AO=0.451
[684] AL="Terminal phase of mouth cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=681, AO=0.54
[685] AL="Controlled phase of mouth cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=682, AO=0.049
[686] AL="Diagnosis and primary therapy phase of nasopharynx cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=683, AO=0.288
[687] AL="Metastatic phase of nasopharynx cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=684, AO=0.451
[688] AL="Terminal phase of nasopharynx cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=685, AO=0.54
[689] AL="Controlled phase of nasopharynx cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=686, AO=0.049
[690] AL="Diagnosis and primary therapy phase of other pharynx cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=687, AO=0.288
[691] AL="Metastatic phase of other pharynx cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=688, AO=0.451
[692] AL="Terminal phase of other pharynx cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=689, AO=0.54
[693] AL="Controlled phase of other pharynx cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=690, AO=0.049
[694] AL="Diagnosis and primary therapy phase of esophageal cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=691, AO=0.288
[695] AL="Metastatic phase of esophageal cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=692, AO=0.451
[696] AL="Terminal phase of esophageal cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=693, AO=0.54
[697] AL="Controlled phase of esophageal cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=694, AO=0.049
[698] AL="Diagnosis and primary therapy phase of stomach cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=695, AO=0.288
[699] AL="Metastatic phase of stomach cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=696, AO=0.451
[700] AL="Terminal phase of stomach cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=697, AO=0.54
[701] AL="Controlled phase of stomach cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=698, AO=0.049
[702] AL="Diagnosis and primary therapy phase of colon and rectum cancers" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=699, AO=0.288
[703] AL="Metastatic phase of colon and rectum cancers" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=700, AO=0.451
[704] AL="Stoma from colon and rectum cancers, beyond 10 years" | AM="Stoma" | AN="has a pouch attached to an opening in the belly to collect and empty stools." | AP="(0.063-0.131)"
    AK,AO  entered values: AK=701, AO=0.095
[705] AL="Terminal phase of colon and rectum cancers" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=702, AO=0.54
[706] AL="Controlled phase of colon and rectum cancers, without stoma" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=703, AO=0.049
[707] AL="Controlled phase of colon and rectum cancers, with stoma" | AM="Stoma and generic medication" | AN="(combined DW)" | AP="(0.094-0.192)"
    AK,AO  entered values: AK=704, AO=0.139
[708] AL="Diagnosis and primary therapy phase of liver cancer due to hepatitis B" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=705, AO=0.288
[709] AL="Metastatic phase of liver cancer due to hepatitis B" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=706, AO=0.451
[710] AL="Terminal phase of liver cancer due to hepatitis B" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=707, AO=0.54
[711] AL="Controlled phase of liver cancer due to hepatitis B" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=708, AO=0.049
[712] AL="Diagnosis and primary therapy phase of liver cancer due to hepatitis C" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=709, AO=0.288
[713] AL="Metastatic phase of liver cancer due to hepatitis C" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=710, AO=0.451
[714] AL="Terminal phase of liver cancer due to hepatitis C" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=711, AO=0.54
[715] AL="Controlled phase of liver cancer due to hepatitis C" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=712, AO=0.049
[716] AL="Diagnosis and primary therapy phase of liver cancer due to alcohol use" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=713, AO=0.288
[717] AL="Metastatic phase of liver cancer due to alcohol use" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=714, AO=0.451
[718] AL="Terminal phase of liver cancer due to alcohol use" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=715, AO=0.54
[719] AL="Controlled phase of liver cancer due to alcohol use" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=716, AO=0.049
[720] AL="Diagnosis and primary therapy phase of liver cancer due to NASH" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=717, AO=0.288
[721] AL="Metastatic phase of liver cancer due to NASH" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=718, AO=0.451
[722] AL="Terminal phase of liver cancer due to NASH" | AM="Terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and has constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.389-0.727)"
    AK,AO  entered values: AK=719, AO=0.569
[723] AL="Controlled phase of liver cancer due to NASH" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=720, AO=0.049
[724] AL="Diagnosis and primary therapy phase of hepatoblastoma" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=721, AO=0.288
[725] AL="Metastatic phase of hepatoblastoma" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=722, AO=0.451
[726] AL="Terminal phase of hepatoblastoma" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=723, AO=0.54
[727] AL="Controlled phase of hepatoblastoma" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=724, AO=0.049
[728] AL="Diagnosis and primary therapy phase of liver cancer due to other causes" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=725, AO=0.288
[729] AL="Metastatic phase of liver cancer due to other causes" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=726, AO=0.451
[730] AL="Terminal phase of liver cancer due to other causes" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=727, AO=0.54
[731] AL="Controlled phase of liver cancer due to other causes" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=728, AO=0.049
[732] AL="Diagnosis and primary therapy phase of gallbladder and biliary tract cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=729, AO=0.288
[733] AL="Metastatic phase of gallbladder and biliary tract cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=730, AO=0.451
[734] AL="Terminal phase of gallbladder and biliary tract cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=731, AO=0.54
[735] AL="Controlled phase of gallbladder and biliary tract cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=732, AO=0.049
[736] AL="Diagnosis and primary therapy phase of pancreatic cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=733, AO=0.288
[737] AL="Metastatic phase of pancreatic cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=734, AO=0.451
[738] AL="Terminal phase of pancreatic cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=735, AO=0.54
[739] AL="Controlled phase of pancreatic cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=736, AO=0.049
[740] AL="Diagnosis and primary therapy phase of larynx cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=737, AO=0.288
[741] AL="Metastatic phase of larynx cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=738, AO=0.451
[742] AL="Terminal phase of larynx cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=739, AO=0.54
[743] AL="Laryngectomy from larynx cancer, beyond 10 years" | AM="Speech problems" | AN="has difficulty speaking, and others find it difficult to understand." | AP="(0.032-0.078)"
    AK,AO  entered values: AK=740, AO=0.051
[744] AL="Controlled phase of larynx cancer, without laryngectomy" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=741, AO=0.049
[745] AL="Controlled phase of larynx cancer, with laryngectomy" | AM="Speech problems and generic medication" | AN="(combined DW)" | AP="(0.063-0.145)"
    AK,AO  entered values: AK=742, AO=0.098
[746] AL="Diagnosis and primary therapy phase of lung, bronchus, and trachea cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=743, AO=0.288
[747] AL="Metastatic phase of lung, bronchus, and trachea cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=744, AO=0.451
[748] AL="Terminal phase of lung, bronchus, and trachea cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=745, AO=0.54
[749] AL="Controlled phase of lung, bronchus, and trachea cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=746, AO=0.049
[750] AL="Diagnosis and primary therapy phase of malignant skin melanoma" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=747, AO=0.288
[751] AL="Metastatic phase of malignant skin melanoma" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=748, AO=0.451
[752] AL="Terminal phase of malignant skin melanoma" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=749, AO=0.54
[753] AL="Controlled phase of malignant skin melanoma" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=750, AO=0.049
[754] AL="Mild disfigurement due to squamous cell carcinoma" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=751, AO=0.011
[755] AL="Moderate disfigurement due to squamous cell carcinoma" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    AK,AO  entered values: AK=752, AO=0.067
[756] AL="Severe disfigurement due to squamous cell carcinoma" | AM="Disfigurement, level 3, with itch/pain" | AN="has an obvious physical deformity that is very painful and itchy. The physical deformity makes others uncomfortable, which causes the person to avoid social contact, feel worried, sleep poorly, and think about suicide." | AP="(0.401-0.731)"
    AK,AO  entered values: AK=753, AO=0.576
[757] AL="Disfigurement due to basal cell carcinoma" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=754, AO=0.011
[758] AL="Basal cell carcinoma without disfigurement" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=755, AO=0
[759] AL="Diagnosis and primary therapy phase of soft tissue and other extraosseous sarcomas" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=756, AO=0.288
[760] AL="Metastatic phase of soft tissue and other extraosseous sarcomas" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=757, AO=0.451
[761] AL="Terminal phase of soft tissue and other extraosseous sarcomas" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=758, AO=0.54
[762] AL="Controlled phase of soft tissue and other extraosseous sarcomas" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=759, AO=0.049
[763] AL="Diagnosis and primary therapy phase of malignant bone tumors" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=760, AO=0.288
[764] AL="Metastatic phase of malignant bone tumors" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=761, AO=0.451
[765] AL="Terminal phase of malignant bone tumors" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=762, AO=0.54
[766] AL="Controlled phase of malignant bone tumors" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=763, AO=0.049
[767] AL="Diagnosis and primary therapy phase of breast cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=764, AO=0.288
[768] AL="Metastatic phase of breast cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=765, AO=0.451
[769] AL="Mastectomy from breast cancer, beyond 10 years" | AM="Mastectomy" | AN="had one of her breasts removed and sometimes has pain or swelling in the arms." | AP="(0.02-0.057)"
    AK,AO  entered values: AK=766, AO=0.036
[770] AL="Terminal phase of breast cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=767, AO=0.54
[771] AL="Controlled phase of breast cancer, without mastectomy" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=768, AO=0.049
[772] AL="Controlled phase of breast cancer, with mastectomy" | AM="Mastectomy and generic medication" | AN="(combined DW)" | AP="(0.052-0.124)"
    AK,AO  entered values: AK=769, AO=0.083
[773] AL="Diagnosis and primary therapy phase of cervical cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=770, AO=0.288
[774] AL="Metastatic phase of cervical cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=771, AO=0.451
[775] AL="Terminal phase of cervical cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=772, AO=0.54
[776] AL="Controlled phase of cervical cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=773, AO=0.049
[777] AL="Diagnosis and primary therapy phase of uterine cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=774, AO=0.288
[778] AL="Metastatic phase of uterine cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=775, AO=0.451
[779] AL="Terminal phase of uterine cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=776, AO=0.54
[780] AL="Controlled phase of uterine cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=777, AO=0.049
[781] AL="Diagnosis and primary therapy phase of ovarian cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=778, AO=0.288
[782] AL="Metastatic phase of ovarian cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=779, AO=0.451
[783] AL="Terminal phase of ovarian cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=780, AO=0.54
[784] AL="Controlled phase of ovarian cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=781, AO=0.049
[785] AL="Diagnosis and primary therapy phase of prostate cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=782, AO=0.288
[786] AL="Metastatic phase of prostate cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=783, AO=0.451
[787] AL="Terminal phase of prostate cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=784, AO=0.54
[788] AL="Controlled phase of prostate cancer, without impotence or incontinence" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=785, AO=0.049
[789] AL="Controlled phase of prostate cancer, with impotence" | AM="Impotence and generic medication" | AN="(combined DW)" | AP="(0.04-0.1)"
    AK,AO  entered values: AK=786, AO=0.065
[790] AL="Controlled phase of prostate cancer, with incontinence" | AM="Incontinence and generic medication" | AN="(combined DW)" | AP="(0.124-0.248)"
    AK,AO  entered values: AK=787, AO=0.181
[791] AL="Incontinence from prostate cancer, beyond 10 years" | AM="Urinary incontinence" | AN="cannot control urinating." | AP="(0.094-0.198)"
    AK,AO  entered values: AK=788, AO=0.139
[792] AL="Impotence from prostate cancer, beyond 10 years" | AM="Impotence" | AN="has difficulty in obtaining or maintaining an erection." | AP="(0.009-0.03)"
    AK,AO  entered values: AK=789, AO=0.017
[793] AL="Diagnosis and primary therapy phase of testicular cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=790, AO=0.288
[794] AL="Metastatic phase of testicular cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=791, AO=0.451
[795] AL="Terminal phase of testicular cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=792, AO=0.54
[796] AL="Controlled phase of testicular cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=793, AO=0.049
[797] AL="Diagnosis and primary therapy phase of kidney cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=794, AO=0.288
[798] AL="Metastatic phase of kidney cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=795, AO=0.451
[799] AL="Terminal phase of kidney cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=796, AO=0.54
[800] AL="Controlled phase of kidney cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=797, AO=0.049
[801] AL="Diagnosis and primary therapy phase of bladder cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=798, AO=0.288
[802] AL="Metastatic phase of bladder cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=799, AO=0.451
[803] AL="Terminal phase of bladder cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=800, AO=0.54
[804] AL="Incontinence from bladder cancer, beyond 10 years" | AM="Urinary incontinence" | AN="cannot control urinating." | AP="(0.094-0.198)"
    AK,AO  entered values: AK=801, AO=0.139
[805] AL="Controlled phase of bladder cancer, without incontinence" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=802, AO=0.049
[806] AL="Controlled phase of bladder cancer, with incontinence" | AM="Incontinence and generic medication" | AN="(combined DW)" | AP="(0.124-0.248)"
    AK,AO  entered values: AK=803, AO=0.181
[807] AL="Diagnosis and primary therapy phase of brain and central nervous system cancers" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=804, AO=0.288
[808] AL="Metastatic phase of brain and central nervous system cancers" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=805, AO=0.451
[809] AL="Terminal phase of brain and central nervous system cancers" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=806, AO=0.54
[810] AL="Controlled phase of brain and central nervous system cancers" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=807, AO=0.049
[811] AL="Diagnosis and primary therapy phase of retinoblastoma" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=808, AO=0.288
[812] AL="Metastatic phase of retinoblastoma" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=809, AO=0.451
[813] AL="Terminal phase of retinoblastoma" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=810, AO=0.54
[814] AL="Controlled phase of retinoblastoma" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=811, AO=0.049
[815] AL="Diagnosis and primary therapy phase of other eye cancers" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=812, AO=0.288
[816] AL="Metastatic phase of other eye cancers" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=813, AO=0.451
[817] AL="Terminal phase of other eye cancers" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=814, AO=0.54
[818] AL="Controlled phase of other eye cancers" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=815, AO=0.049
[819] AL="Diagnosis and primary therapy phase of neuroblastoma and other peripheral nervous cell tumors" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=816, AO=0.288
[820] AL="Metastatic phase of neuroblastoma and other peripheral nervous cell tumors" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=817, AO=0.451
[821] AL="Terminal phase of neuroblastoma and other peripheral nervous cell tumors" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=818, AO=0.54
[822] AL="Controlled phase of neuroblastoma and other peripheral nervous cell tumors" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=819, AO=0.049
[823] AL="Diagnosis and primary therapy phase of thyroid cancer" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=820, AO=0.288
[824] AL="Metastatic phase of thyroid cancer" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=821, AO=0.451
[825] AL="Terminal phase of thyroid cancer" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=822, AO=0.54
[826] AL="Controlled phase of thyroid cancer" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=823, AO=0.049
[827] AL="Diagnosis and primary therapy phase of mesothelioma" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=824, AO=0.288
[828] AL="Metastatic phase of mesothelioma" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=825, AO=0.451
[829] AL="Terminal phase of mesothelioma" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=826, AO=0.54
[830] AL="Controlled phase of mesothelioma" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=827, AO=0.049
[831] AL="Diagnosis and primary therapy phase of Hodgkin disease" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=828, AO=0.288
[832] AL="Metastatic phase of Hodgkin disease" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=829, AO=0.451
[833] AL="Terminal phase of Hodgkin disease" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=830, AO=0.54
[834] AL="Controlled phase of Hodgkin disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=831, AO=0.049
[835] AL="Diagnosis and primary therapy phase of Burkitt lymphoma" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=832, AO=0.288
[836] AL="Metastatic phase of Burkitt lymphoma" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=833, AO=0.451
[837] AL="Terminal phase of Burkitt lymphoma" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=834, AO=0.54
[838] AL="Controlled phase of Burkitt lymphoma" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=835, AO=0.049
[839] AL="Diagnosis and primary therapy phase of other non-Hodgkin lymphoma" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=836, AO=0.288
[840] AL="Metastatic phase of other non-Hodgkin lymphoma" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=837, AO=0.451
[841] AL="Terminal phase of other non-Hodgkin lymphoma" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=838, AO=0.54
[842] AL="Controlled phase of other non-Hodgkin lymphoma" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=839, AO=0.049
[843] AL="Diagnosis and primary therapy phase of multiple myeloma" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=840, AO=0.288
[844] AL="Metastatic phase of multiple myeloma" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=841, AO=0.451
[845] AL="Terminal phase of multiple myeloma" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=842, AO=0.54
[846] AL="Controlled phase of multiple myeloma" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=843, AO=0.049
[847] AL="Diagnosis and primary therapy phase of acute lymphoid leukemia" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=844, AO=0.288
[848] AL="Metastatic phase of acute lymphoid leukemia" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=845, AO=0.451
[849] AL="Terminal phase of acute lymphoid leukemia" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=846, AO=0.54
[850] AL="Controlled phase of acute lymphoid leukemia" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=847, AO=0.049
[851] AL="Diagnosis and primary therapy phase of chronic lymphoid leukemia" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=848, AO=0.288
[852] AL="Metastatic phase of chronic lymphoid leukemia" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=849, AO=0.451
[853] AL="Terminal phase of chronic lymphoid leukemia" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=850, AO=0.54
[854] AL="Controlled phase of chronic lymphoid leukemia" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=851, AO=0.049
[855] AL="Diagnosis and primary therapy phase of acute myeloid leukemia" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=852, AO=0.288
[856] AL="Metastatic phase of acute myeloid leukemia" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=853, AO=0.451
[857] AL="Terminal phase of acute myeloid leukemia" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=854, AO=0.54
[858] AL="Controlled phase of acute myeloid leukemia" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=855, AO=0.049
[859] AL="Diagnosis and primary therapy phase of chronic myeloid leukemia" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=856, AO=0.288
[860] AL="Metastatic phase of chronic myeloid leukemia" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=857, AO=0.451
[861] AL="Terminal phase of chronic myeloid leukemia" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=858, AO=0.54
[862] AL="Controlled phase of chronic myeloid leukemia" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=859, AO=0.049
[863] AL="Diagnosis and primary therapy phase of other leukemia" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=860, AO=0.288
[864] AL="Metastatic phase of other leukemia" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=861, AO=0.451
[865] AL="Terminal phase of other leukemia" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=862, AO=0.54
[866] AL="Controlled phase of other leukemia" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=863, AO=0.049
[867] AL="Diagnosis and primary therapy phase of other malignant neoplasms" | AM="Cancer, diagnosis and primary therapy" | AN="has pain, nausea, fatigue, weight loss and high anxiety." | AP="(0.193-0.399)"
    AK,AO  entered values: AK=864, AO=0.288
[868] AL="Metastatic phase of other malignant neoplasms" | AM="Cancer, metastatic" | AN="has severe pain, extreme fatigue, weight loss and high anxiety." | AP="(0.307-0.6)"
    AK,AO  entered values: AK=865, AO=0.451
[869] AL="Terminal phase of other malignant neoplasms" | AM="Terminal phase, with medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and regularly uses strong medication to avoid constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.377-0.687)"
    AK,AO  entered values: AK=866, AO=0.54
[870] AL="Controlled phase of other malignant neoplasms" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=867, AO=0.049
[871] AL="Myelodysplastic, myeloproliferative, and other hematopoietic neoplasms" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=868, AO=0.049
[872] AL="Benign and in situ intestinal neoplasms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=869, AO=0
[873] AL="Benign and in situ cervical and uterine neoplasms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=870, AO=0
[874] AL="Other benign and in situ neoplasms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=871, AO=0
[875] AL="Rheumatic heart disease, without heart failure" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=872, AO=0.049
[876] AL="Mild heart failure due to rheumatic heart disease" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=873, AO=0.041
[877] AL="Moderate heart failure due to rheumatic heart disease" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=874, AO=0.072
[878] AL="Severe heart failure due to rheumatic heart disease" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=875, AO=0.179
[879] AL="Controlled, medically managed heart failure due to rheumatic heart disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=876, AO=0.049
[880] AL="Asymptomatic ischemic heart disease following myocardial infarction" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=877, AO=0
[881] AL="Mild angina due to ischemic heart disease" | AM="Angina pectoris, mild" | AN="has chest pain that occurs with strenuous physical activity, such as running or lifting heavy objects. After a brief rest, the pain goes away." | AP="(0.02-0.052)"
    AK,AO  entered values: AK=878, AO=0.033
[882] AL="Moderate angina due to ischemic heart disease" | AM="Angina pectoris, moderate" | AN="has chest pain that occurs with moderate physical activity, such as walking uphill or more than half a kilometer (around a quarter-mile) on level ground. After a brief rest, the pain goes away." | AP="(0.052-0.113)"
    AK,AO  entered values: AK=879, AO=0.08
[883] AL="Severe angina due to ischemic heart disease" | AM="Angina pectoris, severe" | AN="has chest pain that occurs with minimal physical activity, such as walking only a short distance. After a brief rest, the pain goes away. The person avoids most physical activities because of the pain." | AP="(0.11-0.24)"
    AK,AO  entered values: AK=880, AO=0.167
[884] AL="Asymptomatic angina due to ischemic heart disease" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=881, AO=0
[885] AL="Mild heart failure due to ischemic heart disease" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=882, AO=0.041
[886] AL="Moderate heart failure due to ischemic heart disease" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=883, AO=0.072
[887] AL="Severe heart failure due to ischemic heart disease" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=884, AO=0.179
[888] AL="Controlled, medically managed heart failure due ischemic heart disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=885, AO=0.049
[889] AL="Acute myocardial infarction first 2 days" | AM="Acute myocardial infarction, days 1-2" | AN="has severe chest pain that becomes worse with any physical activity,. The person feels nauseous, short of breath, and very anxious." | AP="(0.288-0.579)"
    AK,AO  entered values: AK=886, AO=0.432
[890] AL="Acute myocardial infarction 3 to 28 days" | AM="Acute myocardial infarction, days 3-28" | AN="gets short of breath after heavy physical activity, and tires easily, but has no problems when at rest. The person has to take medication every day and has some anxiety." | AP="(0.049-0.105)"
    AK,AO  entered values: AK=887, AO=0.074
[891] AL="Acute ischemic stroke severity level 1" | AM="Stroke, long-term consequences, mild" | AN="has some difficulty in moving around and some weakness in one hand, but is able to walk without help." | AP="(0.01-0.032)"
    AK,AO  entered values: AK=888, AO=0.019
[892] AL="Acute ischemic stroke severity level 2" | AM="Stroke, long-term consequences, moderate" | AN="has some difficulty in moving around, and in using the hands for lifting and holding things, dressing and grooming." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=889, AO=0.07
[893] AL="Acute ischemic stroke severity level 3" | AM="Stroke, long-term consequences, moderate plus cognition problems" | AN="has some difficulty in moving around, in using the hands for lifting and holding things, dressing and grooming, and in speaking. The person is often forgetful and confused." | AP="(0.206-0.437)"
    AK,AO  entered values: AK=890, AO=0.316
[894] AL="Acute ischemic stroke severity level 4" | AM="Stroke, long-term consequences, severe" | AN="is confined to bed or a wheelchair, has difficulty speaking and depends on others for feeding, toileting and dressing." | AP="(0.377-0.707)"
    AK,AO  entered values: AK=891, AO=0.552
[895] AL="Acute ischemic stroke severity level 5" | AM="Stroke, long-term consequences, severe plus cognition problems" | AN="is confined to bed or a wheelchair, depends on others for feeding, toileting and dressing, and has difficulty speaking, thinking clearly and remembering things." | AP="(0.411-0.744)"
    AK,AO  entered values: AK=892, AO=0.588
[896] AL="Chronic ischemic stroke severity level 1" | AM="Stroke, long-term consequences, mild" | AN="has some difficulty in moving around and some weakness in one hand, but is able to walk without help." | AP="(0.01-0.032)"
    AK,AO  entered values: AK=893, AO=0.019
[897] AL="Chronic ischemic stroke severity level 2" | AM="Stroke, long-term consequences, moderate" | AN="has some difficulty in moving around, and in using the hands for lifting and holding things, dressing and grooming." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=894, AO=0.07
[898] AL="Chronic ischemic stroke severity level 3" | AM="Stroke, long-term consequences, moderate plus cognition problems" | AN="has some difficulty in moving around, in using the hands for lifting and holding things, dressing and grooming, and in speaking. The person is often forgetful and confused." | AP="(0.206-0.437)"
    AK,AO  entered values: AK=895, AO=0.316
[899] AL="Chronic ischemic stroke severity level 4" | AM="Stroke, long-term consequences, severe" | AN="is confined to bed or a wheelchair, has difficulty speaking and depends on others for feeding, toileting and dressing." | AP="(0.377-0.707)"
    AK,AO  entered values: AK=896, AO=0.552
[900] AL="Chronic ischemic stroke severity level 5" | AM="Stroke, long-term consequences, severe plus cognition problems" | AN="is confined to bed or a wheelchair, depends on others for feeding, toileting and dressing, and has difficulty speaking, thinking clearly and remembering things." | AP="(0.411-0.744)"
    AK,AO  entered values: AK=897, AO=0.588
[901] AL="Asymptomatic chronic ischemic stroke" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=898, AO=0
[902] AL="Acute intracerebral hemorrhage severity level 1" | AM="Stroke, long-term consequences, mild" | AN="has some difficulty in moving around and some weakness in one hand, but is able to walk without help." | AP="(0.01-0.032)"
    AK,AO  entered values: AK=899, AO=0.019
[903] AL="Acute intracerebral hemorrhage severity level 2" | AM="Stroke, long-term consequences, moderate" | AN="has some difficulty in moving around, and in using the hands for lifting and holding things, dressing and grooming." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=900, AO=0.07
[904] AL="Acute intracerebral hemorrhage severity level 3" | AM="Stroke, long-term consequences, moderate plus cognition problems" | AN="has some difficulty in moving around, in using the hands for lifting and holding things, dressing and grooming, and in speaking. The person is often forgetful and confused." | AP="(0.206-0.437)"
    AK,AO  entered values: AK=901, AO=0.316
[905] AL="Acute intracerebral hemorrhage severity level 4" | AM="Stroke, long-term consequences, severe" | AN="is confined to bed or a wheelchair, has difficulty speaking and depends on others for feeding, toileting and dressing." | AP="(0.377-0.707)"
    AK,AO  entered values: AK=902, AO=0.552
[906] AL="Acute intracerebral hemorrhage severity level 5" | AM="Stroke, long-term consequences, severe plus cognition problems" | AN="is confined to bed or a wheelchair, depends on others for feeding, toileting and dressing, and has difficulty speaking, thinking clearly and remembering things." | AP="(0.411-0.744)"
    AK,AO  entered values: AK=903, AO=0.588
[907] AL="Chronic intracerebral hemorrhage severity level 1" | AM="Stroke, long-term consequences, mild" | AN="has some difficulty in moving around and some weakness in one hand, but is able to walk without help." | AP="(0.01-0.032)"
    AK,AO  entered values: AK=904, AO=0.019
[908] AL="Chronic intracerebral hemorrhage severity level 2" | AM="Stroke, long-term consequences, moderate" | AN="has some difficulty in moving around, and in using the hands for lifting and holding things, dressing and grooming." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=905, AO=0.07
[909] AL="Chronic intracerebral hemorrhage severity level 3" | AM="Stroke, long-term consequences, moderate plus cognition problems" | AN="has some difficulty in moving around, in using the hands for lifting and holding things, dressing and grooming, and in speaking. The person is often forgetful and confused." | AP="(0.206-0.437)"
    AK,AO  entered values: AK=906, AO=0.316
[910] AL="Chronic intracerebral hemorrhage severity level 4" | AM="Stroke, long-term consequences, severe" | AN="is confined to bed or a wheelchair, has difficulty speaking and depends on others for feeding, toileting and dressing." | AP="(0.377-0.707)"
    AK,AO  entered values: AK=907, AO=0.552
[911] AL="Chronic intracerebral hemorrhage severity level 5" | AM="Stroke, long-term consequences, severe plus cognition problems" | AN="is confined to bed or a wheelchair, depends on others for feeding, toileting and dressing, and has difficulty speaking, thinking clearly and remembering things." | AP="(0.411-0.744)"
    AK,AO  entered values: AK=908, AO=0.588
[912] AL="Asymptomatic chronic intracerebral hemorrhage" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=909, AO=0
[913] AL="Acute subarachnoid hemorrhage severity level 1" | AM="Stroke, long-term consequences, mild" | AN="has some difficulty in moving around and some weakness in one hand, but is able to walk without help." | AP="(0.01-0.032)"
    AK,AO  entered values: AK=910, AO=0.019
[914] AL="Acute subarachnoid hemorrhage severity level 2" | AM="Stroke, long-term consequences, moderate" | AN="has some difficulty in moving around, and in using the hands for lifting and holding things, dressing and grooming." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=911, AO=0.07
[915] AL="Acute subarachnoid hemorrhage severity level 3" | AM="Stroke, long-term consequences, moderate plus cognition problems" | AN="has some difficulty in moving around, in using the hands for lifting and holding things, dressing and grooming, and in speaking. The person is often forgetful and confused." | AP="(0.206-0.437)"
    AK,AO  entered values: AK=912, AO=0.316
[916] AL="Acute subarachnoid hemorrhage severity level 4" | AM="Stroke, long-term consequences, severe" | AN="is confined to bed or a wheelchair, has difficulty speaking and depends on others for feeding, toileting and dressing." | AP="(0.377-0.707)"
    AK,AO  entered values: AK=913, AO=0.552
[917] AL="Acute subarachnoid hemorrhage severity level 5" | AM="Stroke, long-term consequences, severe plus cognition problems" | AN="is confined to bed or a wheelchair, depends on others for feeding, toileting and dressing, and has difficulty speaking, thinking clearly and remembering things." | AP="(0.411-0.744)"
    AK,AO  entered values: AK=914, AO=0.588
[918] AL="Chronic subarachnoid hemorrhage severity level 1" | AM="Stroke, long-term consequences, mild" | AN="has some difficulty in moving around and some weakness in one hand, but is able to walk without help." | AP="(0.01-0.032)"
    AK,AO  entered values: AK=915, AO=0.019
[919] AL="Chronic subarachnoid hemorrhage severity level 2" | AM="Stroke, long-term consequences, moderate" | AN="has some difficulty in moving around, and in using the hands for lifting and holding things, dressing and grooming." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=916, AO=0.07
[920] AL="Chronic subarachnoid hemorrhage severity level 3" | AM="Stroke, long-term consequences, moderate plus cognition problems" | AN="has some difficulty in moving around, in using the hands for lifting and holding things, dressing and grooming, and in speaking. The person is often forgetful and confused." | AP="(0.206-0.437)"
    AK,AO  entered values: AK=917, AO=0.316
[921] AL="Chronic subarachnoid hemorrhage severity level 4" | AM="Stroke, long-term consequences, severe" | AN="is confined to bed or a wheelchair, has difficulty speaking and depends on others for feeding, toileting and dressing." | AP="(0.377-0.707)"
    AK,AO  entered values: AK=918, AO=0.552
[922] AL="Chronic subarachnoid hemorrhage severity level 5" | AM="Stroke, long-term consequences, severe plus cognition problems" | AN="is confined to bed or a wheelchair, depends on others for feeding, toileting and dressing, and has difficulty speaking, thinking clearly and remembering things." | AP="(0.411-0.744)"
    AK,AO  entered values: AK=919, AO=0.588
[923] AL="Asymptomatic chronic subarachnoid hemorrhage" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=920, AO=0
[924] AL="Mild heart failure due to hypertensive heart disease" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=921, AO=0.041
[925] AL="Moderate heart failure due to hypertensive heart disease" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=922, AO=0.072
[926] AL="Severe heart failure due to hypertensive heart disease" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=923, AO=0.179
[927] AL="Controlled, medically managed heart failure due to hypertensive heart disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=924, AO=0.049
[928] AL="Mild heart failure due to calcific aortic valve disease" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=925, AO=0.041
[929] AL="Moderate heart failure due to calcific aortic valve disease" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=926, AO=0.072
[930] AL="Severe heart failure due to calcific aortic valve disease" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=927, AO=0.179
[931] AL="Controlled, medically managed heart failure due to calcific aortic valve disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=928, AO=0.049
[932] AL="Calcific aortic valve disease after valve intervention" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=929, AO=0.049
[933] AL="Asymptomatic calcific aortic valve disease" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=930, AO=0
[934] AL="Mild heart failure due to degenerative mitral valve disease" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=931, AO=0.041
[935] AL="Moderate heart failure due to degenerative mitral valve disease" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=932, AO=0.072
[936] AL="Severe heart failure due to degenerative mitral valve disease" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=933, AO=0.179
[937] AL="Controlled, medically managed heart failure due to degenerative mitral valve disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=934, AO=0.049
[938] AL="Degenerative mitral valve disease after valve intervention" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=935, AO=0.049
[939] AL="Asymptomatic degenerative mitral valve disease" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=936, AO=0
[940] AL="Mild heart failure due to other non-rheumatic valve disease" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=937, AO=0.041
[941] AL="Moderate heart failure due to other non-rheumatic valve disease" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=938, AO=0.072
[942] AL="Severe heart failure due to other non-rheumatic valve disease" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=939, AO=0.179
[943] AL="Controlled, medically managed heart failure due to other non-rheumatic valve disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=940, AO=0.049
[944] AL="Acute myocarditis" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=941, AO=0.051
[945] AL="Mild heart failure due to myocarditis" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=942, AO=0.041
[946] AL="Moderate heart failure due to myocarditis" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=943, AO=0.072
[947] AL="Severe heart failure due to myocarditis" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=944, AO=0.179
[948] AL="Controlled, medically managed heart failure due to myocarditis" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=945, AO=0.049
[949] AL="Mild heart failure due to alcoholic cardiomyopathy" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=946, AO=0.041
[950] AL="Moderate heart failure due to alcoholic cardiomyopathy" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=947, AO=0.072
[951] AL="Severe heart failure due to alcoholic cardiomyopathy" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=948, AO=0.179
[952] AL="Controlled, medically managed heart failure due to alcoholic cardiomyopathy" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=949, AO=0.049
[953] AL="Mild heart failure due to other cardiomyopathy" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=950, AO=0.041
[954] AL="Moderate heart failure due to other cardiomyopathy" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=951, AO=0.072
[955] AL="Severe heart failure due to other cardiomyopathy" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=952, AO=0.179
[956] AL="Controlled, medically managed heart failure due to other cardiomyopathy" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=953, AO=0.049
[957] AL="Mild heart failure due to Pulmonary Arterial Hypertension" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=954, AO=0.041
[958] AL="Moderate heart failure due to Pulmonary Arterial Hypertension" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=955, AO=0.072
[959] AL="Severe heart failure due to Pulmonary Arterial Hypertension" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=956, AO=0.179
[960] AL="Controlled, medically managed heart failure due to Pulmonary Arterial Hypertension" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=957, AO=0.049
[961] AL="Symptomatic atrial fibrillation and flutter" | AM="Cardiac conduction disorders and cardiac dysrhythmias" | AN="has periods of rapid and irregular heartbeats and occasional fainting." | AP="(0.151-0.312)"
    AK,AO  entered values: AK=958, AO=0.224
[962] AL="Asymptomatic atrial fibrillation and flutter" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=959, AO=0
[963] AL="Symptomatic claudication due to peripheral arterial disease" | AM="Claudication" | AN="has cramping pains in the legs after walking a medium distance. The pain goes away after a short rest." | AP="(0.007-0.025)"
    AK,AO  entered values: AK=960, AO=0.014
[964] AL="Asymptomatic peripheral arterial disease" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=961, AO=0
[965] AL="Moderate endocarditis" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=962, AO=0.051
[966] AL="Severe endocarditis" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=963, AO=0.133
[967] AL="Mild heart failure due to endocarditis" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=964, AO=0.041
[968] AL="Moderate heart failure due to endocarditis" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=965, AO=0.072
[969] AL="Severe heart failure due to endocarditis" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=966, AO=0.179
[970] AL="Controlled, medically managed heart failure due to endocarditis" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=967, AO=0.049
[971] AL="Mild heart failure due to other cardiovascular diseases" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=968, AO=0.041
[972] AL="Moderate heart failure due to other cardiovascular diseases" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=969, AO=0.072
[973] AL="Severe heart failure due to other cardiovascular diseases" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=970, AO=0.179
[974] AL="Controlled, medically managed heart failure due to other cardiovascular disease" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=971, AO=0.049
[975] AL="Mild other cardiovascular diseases" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=972, AO=0.041
[976] AL="Moderate other cardiovascular diseases" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=973, AO=0.072
[977] AL="Severe other cardiovascular diseases" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=974, AO=0.179
[978] AL="Asymptomatic other cardiovascular diseases" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=975, AO=0
[979] AL="Mild heart failure due to severe chronic obstructive pulmonary disease" | AM="Severe COPD and other chronic respiratory, with mild heart failure" | AP="(0.3-0.577)"
    AK,AO  entered values: AK=976, AO=0.432
[980] AL="Moderate heart failure due to severe chronic obstructive pulmonary disease" | AM="Severe COPD and other chronic respiratory, with moderate heart failure" | AP="(0.315-0.597)"
    AK,AO  entered values: AK=977, AO=0.45
[981] AL="Severe heart failure due to severe chronic obstructive pulmonary disease" | AM="Severe COPD and other chronic respiratory, with severe heart failure" | AP="(0.365-0.666)"
    AK,AO  entered values: AK=978, AO=0.512
[982] AL="Controlled, medically managed heart failure due to severe chronic obstructive pulmonary disease" | AM="COPD and other chronic respiratory problems, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.301-0.581)"
    AK,AO  entered values: AK=979, AO=0.437
[983] AL="Mild chronic obstructive pulmonary disease" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=980, AO=0.019
[984] AL="Moderate chronic obstructive pulmonary disease" | AM="COPD and other chronic respiratory problems, moderate" | AN="has cough, wheezing and shortness of breath, even after light physical activity. The person feels tired and can walk only short distances or climb only a few stairs." | AP="(0.153-0.31)"
    AK,AO  entered values: AK=981, AO=0.225
[985] AL="Severe chronic obstructive pulmonary disease without heart failure" | AM="COPD and other chronic respiratory problems, severe" | AN="has cough, wheezing and shortness of breath all the time. The person has great difficulty walking even short distances or climbing any stairs, feels tired when at rest, and is anxious." | AP="(0.273-0.556)"
    AK,AO  entered values: AK=982, AO=0.408
[986] AL="Asymptomatic chronic obstructive pulmonary disease" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=983, AO=0
[987] AL="Mild heart failure due to severe silicosis" | AM="Severe COPD and other chronic respiratory, with mild heart failure" | AP="(0.3-0.577)"
    AK,AO  entered values: AK=984, AO=0.432
[988] AL="Moderate heart failure due to severe silicosis" | AM="Severe COPD and other chronic respiratory, with moderate heart failure" | AP="(0.315-0.597)"
    AK,AO  entered values: AK=985, AO=0.45
[989] AL="Severe heart failure due to severe silicosis" | AM="Severe COPD and other chronic respiratory, with severe heart failure" | AP="(0.365-0.666)"
    AK,AO  entered values: AK=986, AO=0.512
[990] AL="Controlled, medically managed heart failure due to severe silicosis" | AM="COPD and other chronic respiratory problems, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.301-0.581)"
    AK,AO  entered values: AK=987, AO=0.437
[991] AL="Mild silicosis" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=988, AO=0.019
[992] AL="Moderate silicosis" | AM="COPD and other chronic respiratory problems, moderate" | AN="has cough, wheezing and shortness of breath, even after light physical activity. The person feels tired and can walk only short distances or climb only a few stairs." | AP="(0.153-0.31)"
    AK,AO  entered values: AK=989, AO=0.225
[993] AL="Severe silicosis without heart failure" | AM="COPD and other chronic respiratory problems, severe" | AN="has cough, wheezing and shortness of breath all the time. The person has great difficulty walking even short distances or climbing any stairs, feels tired when at rest, and is anxious." | AP="(0.273-0.556)"
    AK,AO  entered values: AK=990, AO=0.408
[994] AL="Asymptomatic silicosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=991, AO=0
[995] AL="Mild asbestosis" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=992, AO=0.019
[996] AL="Moderate asbestosis" | AM="COPD and other chronic respiratory problems, moderate" | AN="has cough, wheezing and shortness of breath, even after light physical activity. The person feels tired and can walk only short distances or climb only a few stairs." | AP="(0.153-0.31)"
    AK,AO  entered values: AK=993, AO=0.225
[997] AL="Severe asbestosis without heart failure" | AM="COPD and other chronic respiratory problems, severe" | AN="has cough, wheezing and shortness of breath all the time. The person has great difficulty walking even short distances or climbing any stairs, feels tired when at rest, and is anxious." | AP="(0.273-0.556)"
    AK,AO  entered values: AK=994, AO=0.408
[998] AL="Asymptomatic asbestosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=995, AO=0
[999] AL="Mild heart failure due to severe asbestosis" | AM="Severe COPD and other chronic respiratory, with mild heart failure" | AP="(0.3-0.577)"
    AK,AO  entered values: AK=996, AO=0.432
[1000] AL="Moderate heart failure due to severe asbestosis" | AM="Severe COPD and other chronic respiratory, with moderate heart failure" | AP="(0.315-0.597)"
    AK,AO  entered values: AK=997, AO=0.45
[1001] AL="Severe heart failure due to severe asbestosis" | AM="Severe COPD and other chronic respiratory, with severe heart failure" | AP="(0.365-0.666)"
    AK,AO  entered values: AK=998, AO=0.512
[1002] AL="Controlled, medically managed heart failure due to severe asbestosis" | AM="COPD and other chronic respiratory problems, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.301-0.581)"
    AK,AO  entered values: AK=999, AO=0.437
[1003] AL="Mild coal workers pneumoconiosis" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=1000, AO=0.019
[1004] AL="Moderate coal workers pneumoconiosis" | AM="COPD and other chronic respiratory problems, moderate" | AN="has cough, wheezing and shortness of breath, even after light physical activity. The person feels tired and can walk only short distances or climb only a few stairs." | AP="(0.153-0.31)"
    AK,AO  entered values: AK=1001, AO=0.225
[1005] AL="Severe coal workers pneumoconiosis without heart failure" | AM="COPD and other chronic respiratory problems, severe" | AN="has cough, wheezing and shortness of breath all the time. The person has great difficulty walking even short distances or climbing any stairs, feels tired when at rest, and is anxious." | AP="(0.273-0.556)"
    AK,AO  entered values: AK=1002, AO=0.408
[1006] AL="Asymptomatic coal workers pneumoconiosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1003, AO=0
[1007] AL="Mild heart failure due to severe coal workers pneumoconiosis" | AM="Severe COPD and other chronic respiratory, with mild heart failure" | AP="(0.3-0.577)"
    AK,AO  entered values: AK=1004, AO=0.432
[1008] AL="Moderate heart failure due to severe coal workers pneumoconiosis" | AM="Severe COPD and other chronic respiratory, with moderate heart failure" | AP="(0.315-0.597)"
    AK,AO  entered values: AK=1005, AO=0.45
[1009] AL="Severe heart failure due to severe coal workers pneumoconiosis" | AM="Severe COPD and other chronic respiratory, with severe heart failure" | AP="(0.365-0.666)"
    AK,AO  entered values: AK=1006, AO=0.512
[1010] AL="Controlled, medically managed heart failure due to severe coal workers pneumoconiosis" | AM="COPD and other chronic respiratory problems, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.301-0.581)"
    AK,AO  entered values: AK=1007, AO=0.437
[1011] AL="Mild heart failure due to severe other pneumoconiosis" | AM="Severe COPD and other chronic respiratory, with mild heart failure" | AP="(0.3-0.577)"
    AK,AO  entered values: AK=1008, AO=0.432
[1012] AL="Moderate heart failure due to severe other pneumoconiosis" | AM="Severe COPD and other chronic respiratory, with moderate heart failure" | AP="(0.315-0.597)"
    AK,AO  entered values: AK=1009, AO=0.45
[1013] AL="Severe heart failure due to severe other pneumoconiosis" | AM="Severe COPD and other chronic respiratory, with severe heart failure" | AP="(0.365-0.666)"
    AK,AO  entered values: AK=1010, AO=0.512
[1014] AL="Controlled, medically managed heart failure due to severe other pneumoconiosis" | AM="COPD and other chronic respiratory problems, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.301-0.581)"
    AK,AO  entered values: AK=1011, AO=0.437
[1015] AL="Mild other pneumoconiosis" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=1012, AO=0.019
[1016] AL="Moderate other pneumoconiosis" | AM="COPD and other chronic respiratory problems, moderate" | AN="has cough, wheezing and shortness of breath, even after light physical activity. The person feels tired and can walk only short distances or climb only a few stairs." | AP="(0.153-0.31)"
    AK,AO  entered values: AK=1013, AO=0.225
[1017] AL="Severe other pneumoconiosis without heart failure" | AM="COPD and other chronic respiratory problems, severe" | AN="has cough, wheezing and shortness of breath all the time. The person has great difficulty walking even short distances or climbing any stairs, feels tired when at rest, and is anxious." | AP="(0.273-0.556)"
    AK,AO  entered values: AK=1014, AO=0.408
[1018] AL="Asymptomatic other pneumoconiosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1015, AO=0
[1019] AL="Asymptomatic asthma" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1016, AO=0
[1020] AL="Controlled asthma" | AM="Asthma, controlled" | AN="has wheezing and cough once a month, which does not cause difficulty with daily activities." | AP="(0.007-0.026)"
    AK,AO  entered values: AK=1017, AO=0.015
[1021] AL="Partially controlled asthma" | AM="Asthma, partially controlled" | AN="has wheezing and cough once a week, which causes some difficulty with daily activities." | AP="(0.022-0.055)"
    AK,AO  entered values: AK=1018, AO=0.036
[1022] AL="Uncontrolled asthma" | AM="Asthma, uncontrolled" | AN="has wheezing, cough and shortness of breath more than twice a week, which causes difficulty with daily activities and sometimes wakes the person at night." | AP="(0.086-0.192)"
    AK,AO  entered values: AK=1019, AO=0.133
[1023] AL="Mild heart failure due to severe interstitial lung disease and pulmonary sarcoidosis" | AM="Severe COPD and other chronic respiratory, with mild heart failure" | AP="(0.3-0.577)"
    AK,AO  entered values: AK=1020, AO=0.432
[1024] AL="Moderate heart failure due to severe interstitial lung disease and pulmonary sarcoidosis" | AM="Severe COPD and other chronic respiratory, with moderate heart failure" | AP="(0.315-0.597)"
    AK,AO  entered values: AK=1021, AO=0.45
[1025] AL="Severe heart failure due to severe interstitial lung disease and pulmonary sarcoidosis" | AM="Severe COPD and other chronic respiratory, with severe heart failure" | AP="(0.365-0.666)"
    AK,AO  entered values: AK=1022, AO=0.512
[1026] AL="Controlled, medically managed heart failure due to severe interstitial lung disease and pulmonary sarcoidosis" | AM="COPD and other chronic respiratory problems, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.301-0.581)"
    AK,AO  entered values: AK=1023, AO=0.437
[1027] AL="Mild interstitial lung disease and pulmonary sarcoidosis" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=1024, AO=0.019
[1028] AL="Moderate interstitial lung disease and pulmonary sarcoidosis" | AM="COPD and other chronic respiratory problems, moderate" | AN="has cough, wheezing and shortness of breath, even after light physical activity. The person feels tired and can walk only short distances or climb only a few stairs." | AP="(0.153-0.31)"
    AK,AO  entered values: AK=1025, AO=0.225
[1029] AL="Severe interstitial lung disease and pulmonary sarcoidosis without heart failure" | AM="COPD and other chronic respiratory problems, severe" | AN="has cough, wheezing and shortness of breath all the time. The person has great difficulty walking even short distances or climbing any stairs, feels tired when at rest, and is anxious." | AP="(0.273-0.556)"
    AK,AO  entered values: AK=1026, AO=0.408
[1030] AL="Asymptomatic interstitial lung disease and pulmonary sarcoidosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1027, AO=0
[1031] AL="Other chronic respiratory diseases" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=1028
[1032] AL="Cirrhosis and other chronic liver diseases due to hepatitis B, decompensated, without anemia" | AM="Decompensated cirrhosis of the liver" | AN="has a swollen belly and swollen legs. The person feels weakness, fatigue and loss of appetite." | AP="(0.123-0.25)"
    AK,AO  entered values: AK=1029, AO=0.178
[1033] AL="Cirrhosis and other chronic liver diseases due to hepatitis B, decompensated, with mild anemia" | AM="Decompensated cirrhosis of the liver and mild anemia" | AN="(combined DW)" | AP="(0.126-0.252)"
    AK,AO  entered values: AK=1030, AO=0.181
[1034] AL="Cirrhosis and other chronic liver diseases due to hepatitis B, decompensated, with moderate anemia" | AM="Decompensated cirrhosis of the liver and moderate anemia" | AN="(combined DW)" | AP="(0.156-0.298)"
    AK,AO  entered values: AK=1031, AO=0.22
[1035] AL="Cirrhosis and other chronic liver diseases due to hepatitis B, decompensated, with severe anemia" | AM="Decompensated cirrhosis of the liver and severe anemia" | AN="(combined DW)" | AP="(0.212-0.404)"
    AK,AO  entered values: AK=1032, AO=0.3
[1036] AL="Cirrhosis and other chronic liver diseases due to hepatitis B, compensated" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1033, AO=0
[1037] AL="Chronic hepatitis B without cirrhosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1034, AO=0
[1038] AL="Cirrhosis and other chronic liver diseases due to hepatitis C, decompensated, with no anemia" | AM="Decompensated cirrhosis of the liver" | AN="has a swollen belly and swollen legs. The person feels weakness, fatigue and loss of appetite." | AP="(0.123-0.25)"
    AK,AO  entered values: AK=1035, AO=0.178
[1039] AL="Cirrhosis and other chronic liver diseases due to hepatitis C, decompensated, with mild anemia" | AM="Decompensated cirrhosis of the liver and mild anemia" | AN="(combined DW)" | AP="(0.126-0.252)"
    AK,AO  entered values: AK=1036, AO=0.181
[1040] AL="Cirrhosis and other chronic liver diseases due to hepatitis C, decompensated, with moderate anemia" | AM="Decompensated cirrhosis of the liver and moderate anemia" | AN="(combined DW)" | AP="(0.156-0.298)"
    AK,AO  entered values: AK=1037, AO=0.22
[1041] AL="Cirrhosis and other chronic liver diseases due to hepatitis C, decompensated, with severe anemia" | AM="Decompensated cirrhosis of the liver and severe anemia" | AN="(combined DW)" | AP="(0.212-0.404)"
    AK,AO  entered values: AK=1038, AO=0.3
[1042] AL="Cirrhosis and other chronic liver diseases due to hepatitis C, compensated" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1039, AO=0
[1043] AL="Chronic hepatitis C without cirrhosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1040, AO=0
[1044] AL="Cirrhosis and other chronic liver diseases due to alcohol, decompensated, without anemia" | AM="Decompensated cirrhosis of the liver" | AN="has a swollen belly and swollen legs. The person feels weakness, fatigue and loss of appetite." | AP="(0.123-0.25)"
    AK,AO  entered values: AK=1041, AO=0.178
[1045] AL="Cirrhosis and other chronic liver diseases due to alcohol, decompensated, with mild anemia" | AM="Decompensated cirrhosis of the liver and mild anemia" | AN="(combined DW)" | AP="(0.126-0.252)"
    AK,AO  entered values: AK=1042, AO=0.181
[1046] AL="Cirrhosis and other chronic liver diseases due to alcohol, decompensated, with moderate anemia" | AM="Decompensated cirrhosis of the liver and moderate anemia" | AN="(combined DW)" | AP="(0.156-0.298)"
    AK,AO  entered values: AK=1043, AO=0.22
[1047] AL="Cirrhosis and other chronic liver diseases due to alcohol, decompensated, with severe anemia" | AM="Decompensated cirrhosis of the liver and severe anemia" | AN="(combined DW)" | AP="(0.212-0.404)"
    AK,AO  entered values: AK=1044, AO=0.3
[1048] AL="Cirrhosis and other chronic liver diseases due to alcohol, compensated" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1045, AO=0
[1049] AL="Non-alcoholic fatty liver disease (NAFLD) / Non-alcoholic steatohepatitis (NASH)" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1046, AO=0
[1050] AL="Cirrhosis and other chronic liver diseases due to NASH, decompensated, with no anemia" | AM="Decompensated cirrhosis of the liver" | AN="has a swollen belly and swollen legs. The person feels weakness, fatigue and loss of appetite." | AP="(0.123-0.25)"
    AK,AO  entered values: AK=1047, AO=0.178
[1051] AL="Cirrhosis and other chronic liver diseases due to NASH, decompensated, with mild anemia" | AM="Decompensated cirrhosis of the liver and mild anemia" | AN="(combined DW)" | AP="(0.126-0.252)"
    AK,AO  entered values: AK=1048, AO=0.181
[1052] AL="Cirrhosis and other chronic liver diseases due to NASH, decompensated, with moderate anemia" | AM="Decompensated cirrhosis of the liver and moderate anemia" | AN="(combined DW)" | AP="(0.156-0.298)"
    AK,AO  entered values: AK=1049, AO=0.22
[1053] AL="Cirrhosis and other chronic liver diseases due to NASH, decompensated, with severe anemia" | AM="Decompensated cirrhosis of the liver and severe anemia" | AN="(combined DW)" | AP="(0.212-0.404)"
    AK,AO  entered values: AK=1050, AO=0.3
[1054] AL="Cirrhosis and other chronic liver diseases due to NASH, compensated" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1051, AO=0
[1055] AL="Cirrhosis and other chronic liver diseases due to other, decompensated, with no anemia" | AM="Decompensated cirrhosis of the liver" | AN="has a swollen belly and swollen legs. The person feels weakness, fatigue and loss of appetite." | AP="(0.123-0.25)"
    AK,AO  entered values: AK=1052, AO=0.178
[1056] AL="Cirrhosis and other chronic liver diseases due to other, decompensated, with mild anemia" | AM="Decompensated cirrhosis of the liver and mild anemia" | AN="(combined DW)" | AP="(0.126-0.252)"
    AK,AO  entered values: AK=1053, AO=0.181
[1057] AL="Cirrhosis and other chronic liver diseases due to other, decompensated, with moderate anemia" | AM="Decompensated cirrhosis of the liver and moderate anemia" | AN="(combined DW)" | AP="(0.156-0.298)"
    AK,AO  entered values: AK=1054, AO=0.22
[1058] AL="Cirrhosis and other chronic liver diseases due to other, decompensated, with severe anemia" | AM="Decompensated cirrhosis of the liver and severe anemia" | AN="(combined DW)" | AP="(0.212-0.404)"
    AK,AO  entered values: AK=1055, AO=0.3
[1059] AL="Cirrhosis and other chronic liver diseases due to other cause, compensated" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1056, AO=0
[1060] AL="Severe, acute, uncomplicated PUD with no anemia" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1057, AO=0.324
[1061] AL="Severe, acute, uncomplicated PUD with mild anemia" | AM="Abdominopelvic problem, severe and mild anemia" | AN="(combined DW)" | AP="(0.224-0.443)"
    AK,AO  entered values: AK=1058, AO=0.327
[1062] AL="Severe, acute, uncomplicated PUD with moderate anemia" | AM="Abdominopelvic problem, severe and moderate anemia" | AN="(combined DW)" | AP="(0.254-0.476)"
    AK,AO  entered values: AK=1059, AO=0.359
[1063] AL="Severe, acute, uncomplicated PUD with severe anemia" | AM="Abdominopelvic problem, severe and severe anemia" | AN="(combined DW)" | AP="(0.302-0.556)"
    AK,AO  entered values: AK=1060, AO=0.423
[1064] AL="Complicated PUD with no anemia" | AM="Gastric bleeding" | AN="vomits blood and feels nauseous." | AP="(0.209-0.462)"
    AK,AO  entered values: AK=1061, AO=0.325
[1065] AL="Mildly symptomatic PUD with no anemia" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1062, AO=0.011
[1066] AL="Moderately symptomatic PUD with no anemia" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1063, AO=0.114
[1067] AL="Asymptomatic PUD with mild anemia" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=1064, AO=0.004
[1068] AL="Asymptomatic PUD with moderate anemia" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=1065, AO=0.052
[1069] AL="Asymptomatic PUD with severe anemia" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=1066, AO=0.149
[1070] AL="Asymptomatic PUD with no anemia" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1067, AO=0
[1071] AL="Mildly symptomatic PUD with mild anemia" | AM="Mild abdominal pain with mild anemia" | AN="(combined DW)" | AP="(0.007-0.029)"
    AK,AO  entered values: AK=1068, AO=0.015
[1072] AL="Mildly symptomatic PUD with moderate anemia" | AM="Mild abdominal pain with moderate anemia" | AN="(combined DW)" | AP="(0.04-0.093)"
    AK,AO  entered values: AK=1069, AO=0.062
[1073] AL="Mildly symptomatic PUD with severe anemia" | AM="Mild abdominal pain with severe anemia" | AN="(combined DW)" | AP="(0.109-0.219)"
    AK,AO  entered values: AK=1070, AO=0.158
[1074] AL="Moderately symptomatic PUD with severe anemia" | AM="Mild abdominal pain with severe anemia" | AN="(combined DW)" | AP="(0.109-0.219)"
    AK,AO  entered values: AK=1071, AO=0.158
[1075] AL="Moderately symptomatic PUD with mild anemia" | AM="Moderate abdominal pain with mild anemia" | AN="(combined DW)" | AP="(0.081-0.163)"
    AK,AO  entered values: AK=1072, AO=0.118
[1076] AL="Moderately symptomatic PUD with moderate anemia" | AM="Moderate abdominal pain with moderate anemia" | AN="(combined DW)" | AP="(0.109-0.22)"
    AK,AO  entered values: AK=1073, AO=0.16
[1077] AL="Complicated PUD with mild anemia" | AM="Gastric bleeding and anemia, mild" | AN="(combined DW)" | AP="(0.213-0.463)"
    AK,AO  entered values: AK=1074, AO=0.327
[1078] AL="Complicated PUD with moderate anemia" | AM="Gastric bleeding and anemia, moderate" | AN="(combined DW)" | AP="(0.242-0.497)"
    AK,AO  entered values: AK=1075, AO=0.359
[1079] AL="Complicated PUD with severe anemia" | AM="Gastric bleeding and anemia, severe" | AN="(combined DW)" | AP="(0.293-0.57)"
    AK,AO  entered values: AK=1076, AO=0.424
[1080] AL="Severe, acute, uncomplicated gastritis/duodenitis with no anemia" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1077, AO=0.324
[1081] AL="Severe, acute, uncomplicated gastritis/duodenitis with mild anemia" | AM="Abdominopelvic problem, severe and mild anemia" | AN="(combined DW)" | AP="(0.224-0.443)"
    AK,AO  entered values: AK=1078, AO=0.327
[1082] AL="Severe, acute, uncomplicated gastritis/duodenitis with moderate anemia" | AM="Abdominopelvic problem, severe and moderate anemia" | AN="(combined DW)" | AP="(0.254-0.476)"
    AK,AO  entered values: AK=1079, AO=0.359
[1083] AL="Severe, acute, uncomplicated gastritis/duodenitis with severe anemia" | AM="Abdominopelvic problem, severe and severe anemia" | AN="(combined DW)" | AP="(0.302-0.556)"
    AK,AO  entered values: AK=1080, AO=0.423
[1084] AL="Complicated gastritis/duodenitis with no anemia" | AM="Gastric bleeding" | AN="vomits blood and feels nauseous." | AP="(0.209-0.462)"
    AK,AO  entered values: AK=1081, AO=0.325
[1085] AL="Mildly symptomatic gastritis/duodenitis with no anemia" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1082, AO=0.011
[1086] AL="Moderately symptomatic gastritis/duodenitis with no anemia" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1083, AO=0.114
[1087] AL="Asymptomatic gastritis/duodenitis with mild anemia" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=1084, AO=0.004
[1088] AL="Asymptomatic gastritis/duodenitis with moderate anemia" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=1085, AO=0.052
[1089] AL="Asymptomatic gastritis/duodenitis with severe anemia" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=1086, AO=0.149
[1090] AL="Asymptomatic gastritis/duodenitis with no anemia" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1087, AO=0
[1091] AL="Mildy symptomatic gastritis/duodenitis with mild anemia" | AM="Mild abdominal pain with mild anemia" | AN="(combined DW)" | AP="(0.007-0.029)"
    AK,AO  entered values: AK=1088, AO=0.015
[1092] AL="Mildly symptomatic gastritis/duodenitis with moderate anemia" | AM="Mild abdominal pain with moderate anemia" | AN="(combined DW)" | AP="(0.04-0.093)"
    AK,AO  entered values: AK=1089, AO=0.062
[1093] AL="Mildy symptomatic gastritis/duodenitis with severe anemia" | AM="Mild abdominal pain with severe anemia" | AN="(combined DW)" | AP="(0.109-0.219)"
    AK,AO  entered values: AK=1090, AO=0.158
[1094] AL="Moderately symptomatic gastritis/duodenitis with mild anemia" | AM="Moderate abdominal pain with mild anemia" | AN="(combined DW)" | AP="(0.081-0.163)"
    AK,AO  entered values: AK=1091, AO=0.118
[1095] AL="Moderately symptomatic gastritis/duodenitis with moderate anemia" | AM="Moderate abdominal pain with moderate anemia" | AN="(combined DW)" | AP="(0.109-0.22)"
    AK,AO  entered values: AK=1092, AO=0.16
[1096] AL="Moderately symptomatic gastritis/duodenitis with severe anemia" | AM="Moderate abdominal pain with severe anemia" | AN="(combined DW)" | AP="(0.171-0.334)"
    AK,AO  entered values: AK=1093, AO=0.246
[1097] AL="Complicated gastritis/duodenitis with mild anemia" | AM="Gastric bleeding and anemia, mild" | AN="(combined DW)" | AP="(0.213-0.463)"
    AK,AO  entered values: AK=1094, AO=0.327
[1098] AL="Complicated gastritis/duodenitis with moderate anemia" | AM="Gastric bleeding and anemia, moderate" | AN="(combined DW)" | AP="(0.242-0.497)"
    AK,AO  entered values: AK=1095, AO=0.359
[1099] AL="Complicated gastritis/duodenitis with severe anemia" | AM="Gastric bleeding and anemia, severe" | AN="(combined DW)" | AP="(0.293-0.57)"
    AK,AO  entered values: AK=1096, AO=0.424
[1100] AL="Mild to moderate GERD, symptomatic days" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1097, AO=0.011
[1101] AL="Mild to moderate GERD, asymptomatic days" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1098, AO=0
[1102] AL="Severe GERD, asymptomatic days" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1099, AO=0
[1103] AL="Severe GERD, symptomatic days" | AM="Often has a burning sensation in the back of the chest after eating" | AN="Standard" | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1100, AO=0.026
[1104] AL="Appendicitis" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1101, AO=0.324
[1105] AL="Paralytic ileus and intestinal obstruction" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1102, AO=0.324
[1106] AL="Mild symptomatic inguinal, femoral and abdominal hernia" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1103, AO=0.011
[1107] AL="Moderate symptomatic inguinal, femoral and abdominal hernia" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1104, AO=0.114
[1108] AL="Severe symptomatic inguinal, femoral and abdominal hernia" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1105, AO=0.324
[1109] AL="Asymptomatic symptomatic inguinal, femoral and abdominal hernia" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1106, AO=0
[1110] AL="Ulcerative colitis with mild anemia" | AM="Crohn disease or ulcerative colitis" | AN="has cramping abdominal pain, has diarrhea several times a day, and feels very tired for two months every year. When the person does not have symptoms, there is anxiety about them returning." | AP="(0.156-0.32)"
    AK,AO  entered values: AK=1107, AO=0.231
[1111] AL="Ulcerative colitis with moderate anemia" | AM="Crohn disease or ulcerative colitis" | AN="has cramping abdominal pain, has diarrhea several times a day, and feels very tired for two months every year. When the person does not have symptoms, there is anxiety about them returning." | AP="(0.156-0.32)"
    AK,AO  entered values: AK=1108, AO=0.231
[1112] AL="Ulcerative colitis with severe anemia" | AM="Crohn disease or ulcerative colitis" | AN="has cramping abdominal pain, has diarrhea several times a day, and feels very tired for two months every year. When the person does not have symptoms, there is anxiety about them returning." | AP="(0.156-0.32)"
    AK,AO  entered values: AK=1109, AO=0.231
[1113] AL="Ulcerative colitis without anemia" | AM="Crohn disease or ulcerative colitis" | AN="has cramping abdominal pain, has diarrhea several times a day, and feels very tired for two months every year. When the person does not have symptoms, there is anxiety about them returning." | AP="(0.156-0.32)"
    AK,AO  entered values: AK=1110, AO=0.231
[1114] AL="Asymptomatic ulcerative colitis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1111, AO=0
[1115] AL="Crohn's disease with mild anemia" | AM="Crohn disease or ulcerative colitis" | AN="has cramping abdominal pain, has diarrhea several times a day, and feels very tired for two months every year. When the person does not have symptoms, there is anxiety about them returning." | AP="(0.156-0.32)"
    AK,AO  entered values: AK=1112, AO=0.231
[1116] AL="Crohn's disease with moderate anemia" | AM="Crohn disease or ulcerative colitis" | AN="has cramping abdominal pain, has diarrhea several times a day, and feels very tired for two months every year. When the person does not have symptoms, there is anxiety about them returning." | AP="(0.156-0.32)"
    AK,AO  entered values: AK=1113, AO=0.231
[1117] AL="Crohn's disease with severe anemia" | AM="Crohn disease or ulcerative colitis" | AN="has cramping abdominal pain, has diarrhea several times a day, and feels very tired for two months every year. When the person does not have symptoms, there is anxiety about them returning." | AP="(0.156-0.32)"
    AK,AO  entered values: AK=1114, AO=0.231
[1118] AL="Crohn's disease without anemia" | AM="Crohn disease or ulcerative colitis" | AN="has cramping abdominal pain, has diarrhea several times a day, and feels very tired for two months every year. When the person does not have symptoms, there is anxiety about them returning." | AP="(0.156-0.32)"
    AK,AO  entered values: AK=1115, AO=0.231
[1119] AL="Asymptomatic Crohn's disease" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1116, AO=0
[1120] AL="Vascular intestinal disorders" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1117, AO=0.324
[1121] AL="Mild symptomatic episodes gallbladder and biliary diseases" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1118, AO=0.011
[1122] AL="Moderate symptomatic episodes gallbladder and biliary diseases" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1119, AO=0.114
[1123] AL="Severe symptomatic episodes gallbladder and biliary diseases" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1120, AO=0.324
[1124] AL="Asymptomatic gallbladder and biliary diseases" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1121, AO=0
[1125] AL="Acute pancreatitis" | AM="Infectious disease, acute episode, severe and abdominopelvic problem, severe" | AN="(combined DW)" | AP="(0.296-0.541)"
    AK,AO  entered values: AK=1122, AO=0.413
[1126] AL="Mild chronic pancreatitis" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1123, AO=0.011
[1127] AL="Moderate chronic pancreatitis" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1124, AO=0.114
[1128] AL="Severe chronic pancreatitis" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1125, AO=0.324
[1129] AL="Asymptomatic chronic pancreatitis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1126, AO=0
[1130] AL="Other digestive diseases" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=1127
[1131] AL="Mild Alzheimer's disease and other dementias" | AM="Dementia, mild" | AN="has some trouble remembering recent events, and finds it hard to concentrate and make decisions and plans." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=1128, AO=0.069
[1132] AL="Moderate Alzheimer's disease and other dementias" | AM="Dementia, moderate" | AN="has memory problems and confusion, feels disoriented, at times hears voices that are not real, and needs help with some daily activities." | AP="(0.252-0.508)"
    AK,AO  entered values: AK=1129, AO=0.377
[1133] AL="Severe Alzheimer's disease and other dementias" | AM="Dementia, severe" | AN="has complete memory loss; no longer recognizes close family members; and requires help with all daily activities." | AP="(0.304-0.595)"
    AK,AO  entered values: AK=1130, AO=0.449
[1134] AL="Mild Parkinson's disease" | AM="Parkinson disease, mild" | AN="has mild tremors and moves a little slowly, but is able to walk and do daily activities without assistance." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=1131, AO=0.01
[1135] AL="Moderate Parkinson's disease" | AM="Parkinson disease, moderate" | AN="has moderate tremors and moves slowly, which causes some difficulty in walking and daily activities. The person has some trouble swallowing, talking, sleeping, and remembering things." | AP="(0.181-0.372)"
    AK,AO  entered values: AK=1132, AO=0.267
[1136] AL="Severe Parkinson's disease" | AM="Parkinson disease, severe" | AN="has severe tremors and moves very slowly, which causes great difficulty in walking and daily activities. The person falls easily and has a lot of difficulty talking, swallowing, sleeping, and remembering things." | AP="(0.396-0.73)"
    AK,AO  entered values: AK=1133, AO=0.575
[1137] AL="Idiopathic, seizure-free, treated epilepsy" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=1134, AO=0.049
[1138] AL="Idiopathic, severe epilepsy" | AM="Epilepsy, seizures >= once a month" | AN="has sudden seizures one or more times each month, with violent muscle contractions and stiffness, loss of consciousness, and loss of urine or bowel control. Between seizures the person has memory loss and difficulty concentrating." | AP="(0.375-0.71)"
    AK,AO  entered values: AK=1135, AO=0.552
[1139] AL="Idiopathic, less severe epilepsy" | AM="Epilepsy, seizures 1-11 per year" | AN="has sudden seizures two to five times a year, with violent muscle contractions and stiffness, loss of consciousness, and loss of urine or bowel control." | AP="(0.173-0.367)"
    AK,AO  entered values: AK=1136, AO=0.263
[1140] AL="Mild multiple sclerosis" | AM="Multiple sclerosis, mild" | AN="has mild loss of feeling in one hand, is a little unsteady while walking, has slight loss of vision in one eye, and often needs to urinate urgently." | AP="(0.124-0.253)"
    AK,AO  entered values: AK=1137, AO=0.183
[1141] AL="Moderate multiple sclerosis" | AM="Multiple sclerosis, moderate" | AN="needs help walking, has difficulty with writing and arm coordination, has loss of vision in one eye and cannot control urinating." | AP="(0.313-0.613)"
    AK,AO  entered values: AK=1138, AO=0.463
[1142] AL="Severe multiple sclerosis" | AM="Multiple sclerosis, severe" | AN="has slurred speech and difficulty swallowing. The person has weak arms and hands, very limited and stiff leg movement, has loss of vision in both eyes and cannot control urinating." | AP="(0.534-0.858)"
    AK,AO  entered values: AK=1139, AO=0.719
[1143] AL="Asymptomatic multiple sclerosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1140, AO=0
[1144] AL="Mild respiratory problems due to motor neuron disease" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=1141, AO=0.019
[1145] AL="Moderate respiratory problems due to motor neuron disease" | AM="COPD and other chronic respiratory problems, moderate" | AN="has cough, wheezing and shortness of breath, even after light physical activity. The person feels tired and can walk only short distances or climb only a few stairs." | AP="(0.153-0.31)"
    AK,AO  entered values: AK=1142, AO=0.225
[1146] AL="Severe respiratory problems due to motor neuron disease" | AM="COPD and other chronic respiratory problems, severe" | AN="has cough, wheezing and shortness of breath all the time. The person has great difficulty walking even short distances or climbing any stairs, feels tired when at rest, and is anxious." | AP="(0.273-0.556)"
    AK,AO  entered values: AK=1143, AO=0.408
[1147] AL="Diagnosis of motor neuron disease" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=1144, AO=0.012
[1148] AL="Speech problems due to motor neuron disease" | AM="Speech problems" | AN="has difficulty speaking, and others find it difficult to understand." | AP="(0.032-0.078)"
    AK,AO  entered values: AK=1145, AO=0.051
[1149] AL="Mild motor impairment due to motor neuron disease" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=1146, AO=0.01
[1150] AL="Moderate motor impairment due to motor neuron disease" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=1147, AO=0.061
[1151] AL="Severe motor impairment due to motor neuron disease" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=1148, AO=0.402
[1152] AL="Mild motor impairment, mild respiratory problems, and speech problems due to motor neuron disease" | AM="Mild motor impairment with mild respiratory problems and speech problems" | AN="(combined dw)" | AP="(0.049-0.123)"
    AK,AO  entered values: AK=1149, AO=0.079
[1153] AL="Mild motor impairment, moderate respiratory problems, and speech problems due to motor neuron disease" | AM="Mild motor impairment with moderate respiratory problems and speech problems" | AN="(combined dw)" | AP="(0.191-0.369)"
    AK,AO  entered values: AK=1150, AO=0.272
[1154] AL="Mild motor impairment, severe respiratory problems and speech problems due to motor neuron disease" | AM="Mild motor impairment with severe respiratory problems and speech problems" | AN="(combined DW)" | AP="(0.311-0.585)"
    AK,AO  entered values: AK=1151, AO=0.444
[1155] AL="Moderate motor impairment, mild respiratory problems, and speech problems due to motor neuron disease" | AM="Moderate motor impairment with mild respiratory problems and speech problems" | AN="(combined DW)" | AP="(0.081-0.183)"
    AK,AO  entered values: AK=1152, AO=0.126
[1156] AL="Moderate motor impairment, moderate respiratory problems, and speech problems due to motor neuron disease" | AM="Moderate motor impairment with moderate respiratory problems and speech problems" | AN="(combined DW)" | AP="(0.221-0.414)"
    AK,AO  entered values: AK=1153, AO=0.309
[1157] AL="Moderate motor impairment, severe respiratory problems, and speech problems due to motor neuron disease" | AM="Moderate motor impairment with severe respiratory problems and speech problems" | AN="(combined DW)" | AP="(0.339-0.611)"
    AK,AO  entered values: AK=1154, AO=0.472
[1158] AL="Severe motor impairment, mild respiratory problems, and speech problems due to motor neuron disease" | AM="Severe motor impairment with mild respiratory problems and speech problems" | AN="(combined DW)" | AP="(0.316-0.58)"
    AK,AO  entered values: AK=1155, AO=0.443
[1159] AL="Severe motor impairment, moderate respiratory problems, and speech problems due to motor neuron disease" | AM="Severe motor impairment with moderate respiratory problems and speech problems" | AN="(combined DW)" | AP="(0.412-0.705)"
    AK,AO  entered values: AK=1156, AO=0.557
[1160] AL="Severe motor impairment, severe respiratory problems, and speech problems due to motor neuron disease" | AM="Severe motor impairment with severe respiratory problems and speech problems" | AN="(combined DW)" | AP="(0.495-0.809)"
    AK,AO  entered values: AK=1157, AO=0.659
[1161] AL="Mild motor impairment and mild respiratory problems due to motor neuron disease" | AM="Mild motor impairment and mild respiratory problems" | AN="(combined DW)" | AP="(0.05-0.117)"
    AK,AO  entered values: AK=1158, AO=0.079
[1162] AL="Mild motor impairment and moderate respiratory problems due to motor neuron disease" | AM="Mild motor impairment and moderate respiratory problems" | AN="(combined DW)" | AP="(0.19-0.371)"
    AK,AO  entered values: AK=1159, AO=0.272
[1163] AL="Mild motor impairment and severe respiratory problems due to motor neuron disease" | AM="Mild motor impairment and severe respiratory problems" | AN="(combined DW)" | AP="(0.311-0.587)"
    AK,AO  entered values: AK=1160, AO=0.443
[1164] AL="Moderate motor impairment and mild respiratory problems due to motor neuron disease" | AM="Moderate motor impairment and mild respiratory problems" | AN="(combined DW)" | AP="(0.015-0.051)"
    AK,AO  entered values: AK=1161, AO=0.029
[1165] AL="Moderate motor impairment and moderate respiratory problems due to motor neuron disease" | AM="Moderate motor impairment and moderate respiratory problems" | AN="(combined DW)" | AP="(0.16-0.322)"
    AK,AO  entered values: AK=1162, AO=0.233
[1166] AL="Moderate motor impairment and severe respiratory problems due to motor neuron disease" | AM="Moderate motor impairment and severe respiratory problems" | AN="(combined DW)" | AP="(0.281-0.559)"
    AK,AO  entered values: AK=1163, AO=0.414
[1167] AL="Severe motor impairment and mild respiratory problems due to motor neuron disease" | AM="Severe motor impairment and mild respiratory problems" | AN="(combined DW)" | AP="(0.286-0.553)"
    AK,AO  entered values: AK=1164, AO=0.413
[1168] AL="Severe motor impairment and moderate respiratory problems due to motor neuron disease" | AM="Severe motor impairment and moderate respiratory problems" | AN="(combined DW)" | AP="(0.382-0.685)"
    AK,AO  entered values: AK=1165, AO=0.534
[1169] AL="Severe motor impairment and severe respiratory problems due to motor neuron disease" | AM="Severe motor impairment and severe respiratory problems" | AN="(combined DW)" | AP="(0.47-0.796)"
    AK,AO  entered values: AK=1166, AO=0.641
[1170] AL="Mild motor impairment and speech problems due to motor neuron disease" | AM="Mild motor impairment and speech problems" | AN="(combined DW)" | AP="(0.038-0.094)"
    AK,AO  entered values: AK=1167, AO=0.061
[1171] AL="Moderate motor impairment and speech problems due to motor neuron disease" | AM="Moderate motor impairment and speech problems" | AN="(combined DW)" | AP="(0.071-0.158)"
    AK,AO  entered values: AK=1168, AO=0.109
[1172] AL="Severe motor impairment and speech problems due to motor neuron disease" | AM="Severe motor impairment and speech problems" | AN="(combined DW)" | AP="(0.306-0.572)"
    AK,AO  entered values: AK=1169, AO=0.432
[1173] AL="Mild respiratory problems and speech problems due to motor neuron disease" | AM="Mild respiratory and speech problems" | AN="(combined DW)" | AP="(0.043-0.106)"
    AK,AO  entered values: AK=1170, AO=0.069
[1174] AL="Moderate respiratory problems and speech problems due to motor neuron disease" | AM="Moderate respiratory and speech problems" | AN="(combined DW)" | AP="(0.184-0.36)"
    AK,AO  entered values: AK=1171, AO=0.265
[1175] AL="Severe respiratory problems and speech problems due to motor neuron disease" | AM="Severe respiratory and speech problems" | AN="(combined DW)" | AP="(0.304-0.581)"
    AK,AO  entered values: AK=1172, AO=0.438
[1176] AL="Symptomatic medication overuse headache due to migraine" | AM="Headache, medication overuse" | AN="has daily headaches, felt as dull pain and often lasting all day, with poor sleep, nausea and fatigue. The person takes medicine for the headaches, which provides little relief but is needed to avoid having worse symptoms." | AP="(0.146-0.313)"
    AK,AO  entered values: AK=1173, AO=0.223
[1177] AL="Asymptomatic medication overuse headache due to migraine" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1174, AO=0
[1178] AL="Symptomatic probable migraine" | AM="Headache, migraine" | AN="has severe, throbbing head pain and nausea that cause great difficulty in daily activities and sometimes confine the person to bed. Moving around, light, and noise make it worse." | AP="(0.294-0.588)"
    AK,AO  entered values: AK=1175, AO=0.441
[1179] AL="Symptomatic definite migraine" | AM="Headache, migraine" | AN="has severe, throbbing head pain and nausea that cause great difficulty in daily activities and sometimes confine the person to bed. Moving around, light, and noise make it worse." | AP="(0.294-0.588)"
    AK,AO  entered values: AK=1176, AO=0.441
[1180] AL="Asymptomatic probable migraine" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1177, AO=0
[1181] AL="Asymptomatic definite migraine" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1178, AO=0
[1182] AL="Symptomatic medication overuse headache due to tension-type headache" | AM="Headache, medication overuse" | AN="has daily headaches, felt as dull pain and often lasting all day, with poor sleep, nausea and fatigue. The person takes medicine for the headaches, which provides little relief but is needed to avoid having worse symptoms." | AP="(0.146-0.313)"
    AK,AO  entered values: AK=1179, AO=0.223
[1183] AL="Asymptomatic medication overuse headache due to tension-type headache" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1180, AO=0
[1184] AL="Symptomatic probable tension-type headache" | AM="Headache, tension-type" | AN="has a moderate headache that also affects the neck, which causes difficulty in daily activities." | AP="(0.022-0.057)"
    AK,AO  entered values: AK=1181, AO=0.037
[1185] AL="Symptomatic definite tension-type headache" | AM="Headache, tension-type" | AN="has a moderate headache that also affects the neck, which causes difficulty in daily activities." | AP="(0.022-0.057)"
    AK,AO  entered values: AK=1182, AO=0.037
[1186] AL="Asymptomatic probable tension-type headache" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1183, AO=0
[1187] AL="Asymptomatic definite tension-type headache" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1184, AO=0
[1188] AL="Guillain-BarrÃ© syndrome due to other neurological disorders" | AM="Spinal cord lesion below neck level (treated)" | AN="is paralyzed from the waist down, cannot feel or move the legs and has difficulties with urine and bowel control. The person uses a wheelchair to move around." | AP="(0.198-0.414)"
    AK,AO  entered values: AK=1185, AO=0.296
[1189] AL="Other neurological disorders" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=1186
[1190] AL="Schizophrenia acute state" | AM="Schizophrenia, acute state" | AN="hears and sees things that are not real and is afraid, confused, and sometimes violent. The person has great difficulty with communication and daily activities, and sometimes wants to harm or kill himself (or herself)." | AP="(0.606-0.9)"
    AK,AO  entered values: AK=1187, AO=0.778
[1191] AL="Schizophrenia residual state" | AM="Schizophrenia, residual state" | AN="hears and sees things that are not real and has trouble communicating. The person can be forgetful, has difficulty with daily activities, and thinks about hurting himself (or herself)." | AP="(0.411-0.754)"
    AK,AO  entered values: AK=1188, AO=0.588
[1192] AL="Mild major depressive disorder" | AM="Major depressive disorder, mild episode" | AN="feels persistent sadness and has lost interest in usual activities. The person sometimes sleeps badly, feels tired, or has trouble concentrating but still manages to function in daily life with extra effort." | AP="(0.099-0.209)"
    AK,AO  entered values: AK=1189, AO=0.145
[1193] AL="Moderate major depressive disorder" | AM="Major depressive disorder, moderate episode" | AN="has constant sadness and has lost interest in usual activities. The person has some difficulty in daily life, sleeps badly, has trouble concentrating, and sometimes thinks about harming himself (or herself)." | AP="(0.267-0.531)"
    AK,AO  entered values: AK=1190, AO=0.396
[1194] AL="Severe major depressive disorder" | AM="Major depressive disorder, severe episode" | AN="has overwhelming, constant sadness and cannot function in daily life. The person sometimes loses touch with reality and wants to harm or kill himself (or herself)." | AP="(0.477-0.807)"
    AK,AO  entered values: AK=1191, AO=0.658
[1195] AL="Major depressive disorder, currently without symptoms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1192, AO=0
[1196] AL="Symptomatic dysthymia" | AM="Major depressive disorder, mild episode" | AN="feels persistent sadness and has lost interest in usual activities. The person sometimes sleeps badly, feels tired, or has trouble concentrating but still manages to function in daily life with extra effort." | AP="(0.099-0.209)"
    AK,AO  entered values: AK=1193, AO=0.145
[1197] AL="Dysthymia, currently without symptoms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1194, AO=0
[1198] AL="Bipolar disorder depressive state" | AM="Major depressive disorder, moderate episode" | AN="has constant sadness and has lost interest in usual activities. The person has some difficulty in daily life, sleeps badly, has trouble concentrating, and sometimes thinks about harming himself (or herself)." | AP="(0.267-0.531)"
    AK,AO  entered values: AK=1195, AO=0.396
[1199] AL="Bipolar disorder manic state" | AM="Bipolar disorder, manic episode" | AN="is hyperactive, hears and believes things that are not real, and engages in impulsive and aggressive behavior that endanger the person and others." | AP="(0.341-0.646)"
    AK,AO  entered values: AK=1196, AO=0.492
[1200] AL="Bipolar disorder residual state" | AM="Bipolar disorder, residual state" | AN="has mild mood swings, irritability and some difficulty with daily activities." | AP="(0.018-0.051)"
    AK,AO  entered values: AK=1197, AO=0.032
[1201] AL="Mild anxiety disorders" | AM="Anxiety disorders, mild" | AN="feels mildly anxious and worried, which makes it slightly difficult to concentrate, remember things, and sleep. The person tires easily but is able to perform daily activities." | AP="(0.018-0.046)"
    AK,AO  entered values: AK=1198, AO=0.03
[1202] AL="Moderate anxiety disorders" | AM="Anxiety disorders, moderate" | AN="feels anxious and worried, which makes it difficult to concentrate, remember things, and sleep. The person tires easily and finds it difficult to perform daily activities." | AP="(0.091-0.186)"
    AK,AO  entered values: AK=1199, AO=0.133
[1203] AL="Severe anxiety disorders" | AM="Anxiety disorders, severe" | AN="constantly feels very anxious and worried, which makes it difficult to concentrate, remember things and sleep. The person has lost pleasure in life and thinks about suicide." | AP="(0.362-0.677)"
    AK,AO  entered values: AK=1200, AO=0.523
[1204] AL="Anxiety disorders, currently without symptoms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1201, AO=0
[1205] AL:AM="Anorexia nervosa" | AN="feels an overwhelming need to starve and exercises excessively to lose weight. The person is very thin, weak and anxious." | AP="(0.15-0.312)"
    AK,AO  entered values: AK=1202, AO=0.224
[1206] AL:AM="Bulimia nervosa" | AN="has uncontrolled overeating followed by guilt, starving, and vomiting to lose weight." | AP="(0.149-0.311)"
    AK,AO  entered values: AK=1203, AO=0.223
[1207] AL="Autism spectrum disorders without intellectual disability" | AM="Autism spectrum disorder without intellectual disability" | AN="(combined DW)" | AP="(0.087-0.184)"
    AK,AO  entered values: AK=1204, AO=0.13
[1208] AL="Autism spectrum disorders with borderline intellectual disability" | AM="Autism spectrum disorder with borderline intellectual disability" | AN="(combined DW)" | AP="(0.095-0.194)"
    AK,AO  entered values: AK=1205, AO=0.139
[1209] AL="Autism spectrum disorders with mild intellectual disability" | AM="Autism spectrum disorder with mild intellectual disability" | AN="(combined DW)" | AP="(0.116-0.226)"
    AK,AO  entered values: AK=1206, AO=0.166
[1210] AL="Autism spectrum disorders with moderate intellectual disability" | AM="Autism spectrum disorder with moderate intellectual disability" | AN="(combined DW)" | AP="(0.152-0.293)"
    AK,AO  entered values: AK=1207, AO=0.216
[1211] AL="Autism spectrum disorders with severe intellectual disability" | AM="Autism spectrum disorder with severe intellectual disability" | AN="(combined DW)" | AP="(0.188-0.367)"
    AK,AO  entered values: AK=1208, AO=0.268
[1212] AL="Autism spectrum disorders with profound intellectual disability" | AM="Autism spectrum disorder with profound intellectual disability" | AN="(combined DW)" | AP="(0.209-0.405)"
    AK,AO  entered values: AK=1209, AO=0.303
[1213] AL="Symptomatic attention-deficit/hyperactivity disorder" | AM="Attention deficit hyperactivity disorder" | AN="is hyperactive and has difficulty concentrating, remembering things, and completing tasks." | AP="(0.028-0.066)"
    AK,AO  entered values: AK=1210, AO=0.045
[1214] AL="Attention-deficit/hyperactivity disorder, currently without symptoms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1211, AO=0
[1215] AL="Symptomatic conduct disorder" | AM="Conduct disorder" | AN="has frequent behavior problems, which are sometimes violent. The person often has difficulty interacting with other people and feels irritable." | AP="(0.159-0.341)"
    AK,AO  entered values: AK=1212, AO=0.241
[1216] AL="Conduct disorder, currently without symptoms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1213, AO=0
[1217] AL="Borderline idiopathic developmental intellectual disability" | AM="Borderline intellectual functioning" | AN="is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1214, AO=0.011
[1218] AL="Mild idiopathic developmental intellectual disability" | AM="Intellectual disability / mental retardation, mild" | AN="has low intelligence and is slow in learning at school. As an adult, the person can live independently, but often needs help to raise children and can only work at simple supervised jobs." | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1215, AO=0.043
[1219] AL="Moderate idiopathic developmental intellectual disability" | AM="Intellectual disability / mental retardation, moderate" | AN="has low intelligence, and is slow in learning to speak and to do even simple tasks. As an adult, the person requires a lot of support to live independently and raise children. The person can only work at the simplest supervised jobs." | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1216, AO=0.1
[1220] AL="Severe idiopathic developmental intellectual disability" | AM="Intellectual disability / mental retardation, severe" | AN="has very low intelligence and cannot speak more than a few words, needs constant supervision and help with most daily activities, and can do only the simplest tasks." | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1217, AO=0.16
[1221] AL="Profound idiopathic developmental intellectual disability" | AM="Intellectual disability / mental retardation, profound" | AN="has very low intelligence, has almost no language, and does not understand even the most basic requests or instructions. The person requires constant supervision and help for all activities." | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1218, AO=0.2
[1222] AL="Mild other mental disorders" | AM="Anxiety disorders, mild" | AN="feels mildly anxious and worried, which makes it slightly difficult to concentrate, remember things, and sleep. The person tires easily but is able to perform daily activities." | AP="(0.018-0.046)"
    AK,AO  entered values: AK=1219, AO=0.03
[1223] AL="Moderate other mental disorders" | AM="Anxiety disorders, moderate" | AN="feels anxious and worried, which makes it difficult to concentrate, remember things, and sleep. The person tires easily and finds it difficult to perform daily activities." | AP="(0.091-0.186)"
    AK,AO  entered values: AK=1220, AO=0.133
[1224] AL="Severe other mental disorders" | AM="Anxiety disorders, severe" | AN="constantly feels very anxious and worried, which makes it difficult to concentrate, remember things and sleep. The person has lost pleasure in life and thinks about suicide." | AP="(0.362-0.677)"
    AK,AO  entered values: AK=1221, AO=0.523
[1225] AL="Other mental disorders, currently without symptoms" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1222, AO=0
[1226] AL="Mild alcohol dependence" | AM="Alcohol use disorder, mild" | AN="drinks a lot of alcohol and sometimes has difficulty controlling the urge to drink. While intoxicated, the person has difficulty performing daily activities." | AP="(0.16-0.327)"
    AK,AO  entered values: AK=1223, AO=0.235
[1227] AL="Moderate alcohol dependence" | AM="Alcohol use disorder, moderate" | AN="drinks a lot, gets drunk almost every week and has great difficulty controlling the urge to drink. Drinking and recovering cause great difficulty in daily activities, sleep loss, and fatigue." | AP="(0.248-0.508)"
    AK,AO  entered values: AK=1224, AO=0.373
[1228] AL="Severe alcohol dependence" | AM="Alcohol use disorder, severe" | AN="gets drunk almost every day and is unable to control the urge to drink. Drinking and recovering replace most daily activities. The person has difficulty thinking, remembering and communicating, and feels constant pain and fatigue." | AP="(0.396-0.732)"
    AK,AO  entered values: AK=1225, AO=0.57
[1229] AL="Very mild alcohol dependence" | AM="Alcohol use disorder, very mild" | AN="drinks alcohol daily and has difficulty controlling the urge to drink. When sober, the person functions normally." | AP="(0.082-0.177)"
    AK,AO  entered values: AK=1226, AO=0.123
[1230] AL="Asymptomatic alcohol dependence" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1227, AO=0
[1231] AL="Mild fetal alcohol syndrome" | AM="Fetal alcohol syndrome, mild" | AN="is a little slow in developing physically and mentally, which causes some difficulty in learning but no other difficulties in daily activities." | AP="(0.008-0.03)"
    AK,AO  entered values: AK=1228, AO=0.016
[1232] AL="Moderate fetal alcohol syndrome" | AM="Fetal alcohol syndrome, moderate" | AN="is slow in developing physically and mentally, which causes some difficulty in daily activities." | AP="(0.035-0.083)"
    AK,AO  entered values: AK=1229, AO=0.056
[1233] AL="Severe fetal alcohol syndrome" | AM="Fetal alcohol syndrome, severe" | AN="is very slow in developing physically and mentally, which causes great difficulty in daily activities." | AP="(0.119-0.257)"
    AK,AO  entered values: AK=1230, AO=0.179
[1234] AL="Asymptomatic fetal alcohol syndrome" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1231, AO=0
[1235] AL="Severe opioid dependence" | AM="Heroin and other opioid dependence" | AN="uses heroin daily and has difficulty controlling the habit. When the effects wear off, the person feels severe nausea, agitation, vomiting and fever. The person has a lot of difficulty in daily activities." | AP="(0.51-0.843)"
    AK,AO  entered values: AK=1232, AO=0.697
[1236] AL="Mild opioid dependence" | AM="Heroin and other opioid dependence, mild" | AN="uses heroin (or methadone)Ã‚Â daily and has difficulty controlling the habit. When not using, the person functions normally." | AP="(0.221-0.473)"
    AK,AO  entered values: AK=1233, AO=0.335
[1237] AL="Asymptomatic opioid dependence" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1234, AO=0
[1238] AL="Severe cocaine dependence" | AM="Cocaine dependence" | AN="uses cocaine and has difficulty controlling the habit. The person sometimes has mood swings, anxiety, paranoia, hallucinations and sleep problems, and has some difficulty in daily activities." | AP="(0.324-0.634)"
    AK,AO  entered values: AK=1235, AO=0.479
[1239] AL="Mild cocaine dependence" | AM="Cocaine dependence, mild" | AN="uses cocaine at least once a week and has some difficulty controlling the habit. When not using, the person functions normally." | AP="(0.074-0.165)"
    AK,AO  entered values: AK=1236, AO=0.116
[1240] AL="Asymptomatic cocaine dependence" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1237, AO=0
[1241] AL="Severe amphetamine dependence" | AM="Amphetamine dependence" | AN="uses stimulants (drugs) and has difficulty controlling the habit. The person sometimes has depression, hallucinations and mood swings, and has difficulty in daily activities." | AP="(0.329-0.637)"
    AK,AO  entered values: AK=1238, AO=0.486
[1242] AL="Mild amphetamine dependence" | AM="Amphetamine dependence, mild" | AN="uses stimulants (drugs) at least once a week and has some difficulty controlling the habit. When not using, the person functions normally." | AP="(0.051-0.114)"
    AK,AO  entered values: AK=1239, AO=0.079
[1243] AL="Asymptomatic amphetamine dependence" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1240, AO=0
[1244] AL="Severe cannabis dependence" | AM="Cannabis dependence" | AN="uses marijuana daily and has difficulty controlling the habit. The person sometimes has mood swings, anxiety and hallucinations, and has some difficulty in daily activities." | AP="(0.178-0.364)"
    AK,AO  entered values: AK=1241, AO=0.266
[1245] AL="Mild cannabis dependence" | AM="Cannabis dependence, mild" | AN="uses marijuana at least once a week and has some difficulty controlling the habit. When not using, the person functions normally." | AP="(0.024-0.06)"
    AK,AO  entered values: AK=1242, AO=0.039
[1246] AL="Asymptomatic cannabis dependence" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1243, AO=0
[1247] AL="Other drug use disorders" | AM="Cocaine dependence, mild" | AN="uses cocaine at least once a week and has some difficulty controlling the habit. When not using, the person functions normally." | AP="(0.074-0.165)"
    AK,AO  entered values: AK=1244, AO=0.116
[1248] AL="Uncomplicated diabetes mellitus type 1" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=1245, AO=0.049
[1249] AL="Moderate vision impairment due to diabetes mellitus type 1 retinopathy" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=1246, AO=0.031
[1250] AL="Severe vision impairment due to diabetes mellitus type 1 retinopathy" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=1247, AO=0.184
[1251] AL="Blindness due to diabetes mellitus type 1 retinopathy" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=1248, AO=0.187
[1252] AL="Diabetic neuropathy due to diabetes mellitus type 1, without diabetic foot or amputation" | AM="Diabetic neuropathy" | AN="has pain, tingling and numbness in the arms, legs, hands and feet. The person sometimes gets cramps and muscle weakness." | AP="(0.089-0.187)"
    AK,AO  entered values: AK=1249, AO=0.133
[1253] AL="Diabetic foot due to neuropathy due to diabetes mellitus type 1" | AM="Diabetic neuropathy with diabetic foot" | AP="(0.103-0.208)"
    AK,AO  entered values: AK=1250, AO=0.15
[1254] AL="Diabetic neuropathy and amputation with treatment due to diabetes mellitus type 1" | AM="Diabetic neuropathy with treated amputation" | AP="(0.114-0.229)"
    AK,AO  entered values: AK=1251, AO=0.167
[1255] AL="Diabetic neuropathy and amputation without treatment due to diabetes mellitus type 1" | AM="Diabetic neuropathy with untreated amputation" | AP="(0.198-0.379)"
    AK,AO  entered values: AK=1252, AO=0.282
[1256] AL="Uncomplicated diabetes mellitus type 2" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=1253, AO=0.049
[1257] AL="Moderate vision impairment due to diabetes mellitus type 2 retinopathy" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=1254, AO=0.031
[1258] AL="Severe vision impairment due to diabetes mellitus type 2 retinopathy" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=1255, AO=0.184
[1259] AL="Blindness due to diabetes mellitus type 2 retinopathy" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=1256, AO=0.187
[1260] AL="Diabetic neuropathy due to diabetes mellitus type 2, without diabetic foot or amputation" | AM="Diabetic neuropathy" | AN="has pain, tingling and numbness in the arms, legs, hands and feet. The person sometimes gets cramps and muscle weakness." | AP="(0.089-0.187)"
    AK,AO  entered values: AK=1257, AO=0.133
[1261] AL="Diabetic foot due to neuropathy due to diabetes mellitus type 2" | AM="Diabetic neuropathy with diabetic foot" | AP="(0.103-0.208)"
    AK,AO  entered values: AK=1258, AO=0.15
[1262] AL="Diabetic neuropathy and amputation with treatment due to diabetes mellitus type 2" | AM="Diabetic neuropathy with treated amputation" | AP="(0.114-0.229)"
    AK,AO  entered values: AK=1259, AO=0.167
[1263] AL="Diabetic neuropathy and amputation without treatment due to diabetes mellitus type 2" | AM="Diabetic neuropathy with untreated amputation" | AP="(0.198-0.379)"
    AK,AO  entered values: AK=1260, AO=0.282
[1264] AL="Stage 1-2 chronic kidney disease with preserved GFR due to type 1 diabetes mellitus" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1261, AO=0
[1265] AL="End-stage renal disease after transplant due to type 1 diabetes mellitus" | AM="End-stage renal disease, with kidney transplant" | AN="sometimes feels tired and down, and has some difficulty with daily activities." | AP="(0.014-0.039)"
    AK,AO  entered values: AK=1262, AO=0.024
[1266] AL="End-stage renal disease on dialysis without anemia due to type 1 diabetes mellitus" | AM="End-stage renal disease, on dialysis" | AN="is tired and has itching, cramps, headache, joint pains and shortness of breath. The person needs intensive medical care every other day lasting about half a day." | AP="(0.398-0.725)"
    AK,AO  entered values: AK=1263, AO=0.571
[1267] AL="End-stage renal disease on dialysis and mild anemia due to type 1 diabetes mellitus" | AM="End-stage renal disease, on dialysis and mild anemia" | AN="(combined DW)" | AP="(0.403-0.726)"
    AK,AO  entered values: AK=1264, AO=0.573
[1268] AL="End-stage renal disease on dialysis and moderate anemia due to type 1 diabetes mellitus" | AM="End-stage renal disease, on dialysis and moderate anemia" | AN="(combined DW)" | AP="(0.424-0.742)"
    AK,AO  entered values: AK=1265, AO=0.593
[1269] AL="End-stage renal disease on dialysis and severe anemia due to type 1 diabetes mellitus" | AM="End-stage renal disease, on dialysis and severe anemia" | AN="(combined DW)" | AP="(0.462-0.781)"
    AK,AO  entered values: AK=1266, AO=0.633
[1270] AL="Stage 3 chronic kidney disease and mild anemia due to type 1 diabetes mellitus" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=1267, AO=0.004
[1271] AL="Stage 3 chronic kidney disease and moderate anemia due to type 1 diabetes mellitus" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=1268, AO=0.052
[1272] AL="Stage 3 chronic kidney disease and severe anemia due to type 1 diabetes mellitus" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=1269, AO=0.149
[1273] AL="Stage 3 chronic kidney disease without anemia due to type 1 diabetes mellitus" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1270, AO=0
[1274] AL="Stage 4 chronic kidney disease untreated without anemia due to type 1 diabetes mellitus" | AM="Chronic kidney disease (stage IV)" | AN="tires easily, has nausea, reduced appetite and difficulty sleeping." | AP="(0.07-0.147)"
    AK,AO  entered values: AK=1271, AO=0.104
[1275] AL="Stage 4 chronic kidney disease untreated and mild anemia due to type 1 diabetes mellitus" | AM="Mild anemia with Stage IV CKD" | AP="(0.072-0.151)"
    AK,AO  entered values: AK=1272, AO=0.108
[1276] AL="Stage 4 chronic kidney disease untreated and moderate anemia due to type 1 diabetes mellitus" | AM="Moderate anemia with Stage IV CKD" | AP="(0.103-0.207)"
    AK,AO  entered values: AK=1273, AO=0.15
[1277] AL="Stage 4 chronic kidney disease untreated and severe anemia due to type 1 diabetes mellitus" | AM="Severe anemia with Stage IV CKD" | AP="(0.165-0.324)"
    AK,AO  entered values: AK=1274, AO=0.237
[1278] AL="Stage 5 chronic kidney disease untreated without anemia due to type 1 diabetes mellitus" | AM="Terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and has constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.389-0.727)"
    AK,AO  entered values: AK=1275, AO=0.569
[1279] AL="Stage 5 chronic kidney disease untreated and mild anemia due to type 1 diabetes mellitus" | AM="Mild anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.391-0.727)"
    AK,AO  entered values: AK=1276, AO=0.57
[1280] AL="Stage 5 chronic kidney disease untreated and moderate anemia due to type 1 diabetes mellitus" | AM="Moderate anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.414-0.743)"
    AK,AO  entered values: AK=1277, AO=0.591
[1281] AL="Stage 5 chronic kidney disease untreated and severe anemia due to type 1 diabetes mellitus" | AM="Severe anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.456-0.782)"
    AK,AO  entered values: AK=1278, AO=0.631
[1282] AL="Stage 1-2 chronic kidney disease with preserved GFR due to type 2 diabetes mellitus" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1279, AO=0
[1283] AL="End-stage renal disease after transplant due to type 2 diabetes mellitus" | AM="End-stage renal disease, with kidney transplant" | AN="sometimes feels tired and down, and has some difficulty with daily activities." | AP="(0.014-0.039)"
    AK,AO  entered values: AK=1280, AO=0.024
[1284] AL="End-stage renal disease on dialysis without anemia due to type 2 diabetes mellitus" | AM="End-stage renal disease, on dialysis" | AN="is tired and has itching, cramps, headache, joint pains and shortness of breath. The person needs intensive medical care every other day lasting about half a day." | AP="(0.398-0.725)"
    AK,AO  entered values: AK=1281, AO=0.571
[1285] AL="End-stage renal disease on dialysis and mild anemia due to type 2 diabetes mellitus" | AM="End-stage renal disease, on dialysis and mild anemia" | AN="(combined DW)" | AP="(0.403-0.726)"
    AK,AO  entered values: AK=1282, AO=0.573
[1286] AL="End-stage renal disease on dialysis and moderate anemia due to type 2 diabetes mellitus" | AM="End-stage renal disease, on dialysis and moderate anemia" | AN="(combined DW)" | AP="(0.424-0.742)"
    AK,AO  entered values: AK=1283, AO=0.593
[1287] AL="End-stage renal disease on dialysis and severe anemia due to type 2 diabetes mellitus" | AM="End-stage renal disease, on dialysis and severe anemia" | AN="(combined DW)" | AP="(0.462-0.781)"
    AK,AO  entered values: AK=1284, AO=0.633
[1288] AL="Stage 3 chronic kidney disease and mild anemia due to type 2 diabetes mellitus" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=1285, AO=0.004
[1289] AL="Stage 3 chronic kidney disease and moderate anemia due to type 2 diabetes mellitus" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=1286, AO=0.052
[1290] AL="Stage 3 chronic kidney disease and severe anemia due to type 2 diabetes mellitus" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=1287, AO=0.149
[1291] AL="Stage 3 chronic kidney disease without anemia due to type 2 diabetes mellitus" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1288, AO=0
[1292] AL="Stage 4 chronic kidney disease untreated without anemia due to type 2 diabetes mellitus" | AM="Chronic kidney disease (stage IV)" | AN="tires easily, has nausea, reduced appetite and difficulty sleeping." | AP="(0.07-0.147)"
    AK,AO  entered values: AK=1289, AO=0.104
[1293] AL="Stage 4 chronic kidney disease untreated and mild anemia due to type 2 diabetes mellitus" | AM="Mild anemia with Stage IV CKD" | AP="(0.072-0.151)"
    AK,AO  entered values: AK=1290, AO=0.108
[1294] AL="Stage 4 chronic kidney disease untreated and moderate anemia due to type 2 diabetes mellitus" | AM="Moderate anemia with Stage IV CKD" | AP="(0.103-0.207)"
    AK,AO  entered values: AK=1291, AO=0.15
[1295] AL="Stage 4 chronic kidney disease untreated and severe anemia due to type 2 diabetes mellitus" | AM="Severe anemia with Stage IV CKD" | AP="(0.165-0.324)"
    AK,AO  entered values: AK=1292, AO=0.237
[1296] AL="Stage 5 chronic kidney disease untreated without anemia due to type 2 diabetes mellitus" | AM="Terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and has constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.389-0.727)"
    AK,AO  entered values: AK=1293, AO=0.569
[1297] AL="Stage 5 chronic kidney disease untreated and mild anemia due to type 2 diabetes mellitus" | AM="Mild anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.391-0.727)"
    AK,AO  entered values: AK=1294, AO=0.57
[1298] AL="Stage 5 chronic kidney disease untreated and moderate anemia due to type 2 diabetes mellitus" | AM="Moderate anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.414-0.743)"
    AK,AO  entered values: AK=1295, AO=0.591
[1299] AL="Stage 5 chronic kidney disease untreated and severe anemia due to type 2 diabetes mellitus" | AM="Severe anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.456-0.782)"
    AK,AO  entered values: AK=1296, AO=0.631
[1300] AL="Stage 1-2 chronic kidney disease with preserved GFR due to hypertension" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1297, AO=0
[1301] AL="End-stage renal disease after transplant due to hypertension" | AM="End-stage renal disease, with kidney transplant" | AN="sometimes feels tired and down, and has some difficulty with daily activities." | AP="(0.014-0.039)"
    AK,AO  entered values: AK=1298, AO=0.024
[1302] AL="End-stage renal disease on dialysis without anemia due to hypertension" | AM="End-stage renal disease, on dialysis" | AN="is tired and has itching, cramps, headache, joint pains and shortness of breath. The person needs intensive medical care every other day lasting about half a day." | AP="(0.398-0.725)"
    AK,AO  entered values: AK=1299, AO=0.571
[1303] AL="End-stage renal disease on dialysis and mild anemia due to hypertension" | AM="End-stage renal disease, on dialysis and mild anemia" | AN="(combined DW)" | AP="(0.403-0.726)"
    AK,AO  entered values: AK=1300, AO=0.573
[1304] AL="End-stage renal disease on dialysis and moderate anemia due to hypertension" | AM="End-stage renal disease, on dialysis and moderate anemia" | AN="(combined DW)" | AP="(0.424-0.742)"
    AK,AO  entered values: AK=1301, AO=0.593
[1305] AL="End-stage renal disease on dialysis and severe anemia due to hypertension" | AM="End-stage renal disease, on dialysis and severe anemia" | AN="(combined DW)" | AP="(0.462-0.781)"
    AK,AO  entered values: AK=1302, AO=0.633
[1306] AL="Stage 3 chronic kidney disease and mild anemia due to hypertension" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=1303, AO=0.004
[1307] AL="Stage 3 chronic kidney disease and moderate anemia due to hypertension" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=1304, AO=0.052
[1308] AL="Stage 3 chronic kidney disease and severe anemia due to hypertension" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=1305, AO=0.149
[1309] AL="Stage 3 chronic kidney disease without anemia due to hypertension" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1306, AO=0
[1310] AL="Stage 4 chronic kidney disease untreated without anemia due to hypertension" | AM="Chronic kidney disease (stage IV)" | AN="tires easily, has nausea, reduced appetite and difficulty sleeping." | AP="(0.07-0.147)"
    AK,AO  entered values: AK=1307, AO=0.104
[1311] AL="Stage 4 chronic kidney disease untreated and mild anemia due to hypertension" | AM="Mild anemia with Stage IV CKD" | AP="(0.072-0.151)"
    AK,AO  entered values: AK=1308, AO=0.108
[1312] AL="Stage 4 chronic kidney disease untreated and moderate anemia due to hypertension" | AM="Moderate anemia with Stage IV CKD" | AP="(0.103-0.207)"
    AK,AO  entered values: AK=1309, AO=0.15
[1313] AL="Stage 4 chronic kidney disease untreated and severe anemia due to hypertension" | AM="Severe anemia with Stage IV CKD" | AP="(0.165-0.324)"
    AK,AO  entered values: AK=1310, AO=0.237
[1314] AL="Stage 5 chronic kidney disease untreated without anemia due to hypertension" | AM="Terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and has constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.389-0.727)"
    AK,AO  entered values: AK=1311, AO=0.569
[1315] AL="Stage 5 chronic kidney disease untreated and mild anemia due to hypertension" | AM="Mild anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.391-0.727)"
    AK,AO  entered values: AK=1312, AO=0.57
[1316] AL="Stage 5 chronic kidney disease untreated and moderate anemia due to hypertension" | AM="Moderate anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.414-0.743)"
    AK,AO  entered values: AK=1313, AO=0.591
[1317] AL="Stage 5 chronic kidney disease untreated and severe anemia due to hypertension" | AM="Severe anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.456-0.782)"
    AK,AO  entered values: AK=1314, AO=0.631
[1318] AL="Stage 1-2 chronic kidney disease with preserved GFR due to glomerulonephritis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1315, AO=0
[1319] AL="End-stage renal disease after transplant due to glomerulonephritis" | AM="End-stage renal disease, with kidney transplant" | AN="sometimes feels tired and down, and has some difficulty with daily activities." | AP="(0.014-0.039)"
    AK,AO  entered values: AK=1316, AO=0.024
[1320] AL="End-stage renal disease on dialysis without anemia due to glomerulonephritis" | AM="End-stage renal disease, on dialysis" | AN="is tired and has itching, cramps, headache, joint pains and shortness of breath. The person needs intensive medical care every other day lasting about half a day." | AP="(0.398-0.725)"
    AK,AO  entered values: AK=1317, AO=0.571
[1321] AL="End-stage renal disease on dialysis and mild anemia due to glomerulonephritis" | AM="End-stage renal disease, on dialysis and mild anemia" | AN="(combined DW)" | AP="(0.403-0.726)"
    AK,AO  entered values: AK=1318, AO=0.573
[1322] AL="End-stage renal disease on dialysis and moderate anemia due to glomerulonephritis" | AM="End-stage renal disease, on dialysis and moderate anemia" | AN="(combined DW)" | AP="(0.424-0.742)"
    AK,AO  entered values: AK=1319, AO=0.593
[1323] AL="End-stage renal disease on dialysis and severe anemia due to glomerulonephritis" | AM="End-stage renal disease, on dialysis and severe anemia" | AN="(combined DW)" | AP="(0.462-0.781)"
    AK,AO  entered values: AK=1320, AO=0.633
[1324] AL="Stage 3 chronic kidney disease and mild anemia due to glomerulonephritis" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=1321, AO=0.004
[1325] AL="Stage 3 chronic kidney disease and moderate anemia due to glomerulonephritis" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=1322, AO=0.052
[1326] AL="Stage 3 chronic kidney disease and severe anemia due to glomerulonephritis" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=1323, AO=0.149
[1327] AL="Stage 3 chronic kidney disease without anemia due to glomerulonephritis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1324, AO=0
[1328] AL="Stage 4 chronic kidney disease untreated without anemia due to glomerulonephritis" | AM="Chronic kidney disease (stage IV)" | AN="tires easily, has nausea, reduced appetite and difficulty sleeping." | AP="(0.07-0.147)"
    AK,AO  entered values: AK=1325, AO=0.104
[1329] AL="Stage 4 chronic kidney disease untreated and mild anemia due to glomerulonephritis" | AM="Mild anemia with Stage IV CKD" | AP="(0.072-0.151)"
    AK,AO  entered values: AK=1326, AO=0.108
[1330] AL="Stage 4 chronic kidney disease untreated and moderate anemia due to glomerulonephritis" | AM="Moderate anemia with Stage IV CKD" | AP="(0.103-0.207)"
    AK,AO  entered values: AK=1327, AO=0.15
[1331] AL="Stage 4 chronic kidney disease untreated and severe anemia due to glomerulonephritis" | AM="Severe anemia with Stage IV CKD" | AP="(0.165-0.324)"
    AK,AO  entered values: AK=1328, AO=0.237
[1332] AL="Stage 5 chronic kidney disease untreated without anemia due to glomerulonephritis" | AM="Terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and has constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.389-0.727)"
    AK,AO  entered values: AK=1329, AO=0.569
[1333] AL="Stage 5 chronic kidney disease untreated and mild anemia due to glomerulonephritis" | AM="Mild anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.391-0.727)"
    AK,AO  entered values: AK=1330, AO=0.57
[1334] AL="Stage 5 chronic kidney disease untreated and moderate anemia due to glomerulonephritis" | AM="Moderate anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.414-0.743)"
    AK,AO  entered values: AK=1331, AO=0.591
[1335] AL="Stage 5 chronic kidney disease untreated and severe anemia due to glomerulonephritis" | AM="Severe anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.456-0.782)"
    AK,AO  entered values: AK=1332, AO=0.631
[1336] AL="Stage 1-2 chronic kidney disease with preserved GFR due to other causes" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1333, AO=0
[1337] AL="End-stage renal disease after transplant due to other and unspecified causes" | AM="End-stage renal disease, with kidney transplant" | AN="sometimes feels tired and down, and has some difficulty with daily activities." | AP="(0.014-0.039)"
    AK,AO  entered values: AK=1334, AO=0.024
[1338] AL="End-stage renal disease on dialysis without anemia due to other and unspecified causes" | AM="End-stage renal disease, on dialysis" | AN="is tired and has itching, cramps, headache, joint pains and shortness of breath. The person needs intensive medical care every other day lasting about half a day." | AP="(0.398-0.725)"
    AK,AO  entered values: AK=1335, AO=0.571
[1339] AL="End-stage renal disease on dialysis and mild anemia due to other and unspecified causes" | AM="End-stage renal disease, on dialysis and mild anemia" | AN="(combined DW)" | AP="(0.403-0.726)"
    AK,AO  entered values: AK=1336, AO=0.573
[1340] AL="End-stage renal disease on dialysis and moderate anemia due to other and unspecified causes" | AM="End-stage renal disease, on dialysis and moderate anemia" | AN="(combined DW)" | AP="(0.424-0.742)"
    AK,AO  entered values: AK=1337, AO=0.593
[1341] AL="End-stage renal disease on dialysis and severe anemia due to other and unspecified causes" | AM="End-stage renal disease, on dialysis and severe anemia" | AN="(combined DW)" | AP="(0.462-0.781)"
    AK,AO  entered values: AK=1338, AO=0.633
[1342] AL="Stage 3 chronic kidney disease and mild anemia due to other causes" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=1339, AO=0.004
[1343] AL="Stage 3 chronic kidney disease and moderate anemia due to other causes" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=1340, AO=0.052
[1344] AL="Stage 3 chronic kidney disease and severe anemia due to other causes" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=1341, AO=0.149
[1345] AL="Stage 3 chronic kidney disease without anemia due to other causes" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1342, AO=0
[1346] AL="Stage 4 chronic kidney disease untreated without anemia due to other causes" | AM="Chronic kidney disease (stage IV)" | AN="tires easily, has nausea, reduced appetite and difficulty sleeping." | AP="(0.07-0.147)"
    AK,AO  entered values: AK=1343, AO=0.104
[1347] AL="Stage 4 chronic kidney disease untreated and mild anemia due to other causes" | AM="Mild anemia with Stage IV CKD" | AP="(0.072-0.151)"
    AK,AO  entered values: AK=1344, AO=0.108
[1348] AL="Stage 4 chronic kidney disease untreated and moderate anemia due to other causes" | AM="Moderate anemia with Stage IV CKD" | AP="(0.103-0.207)"
    AK,AO  entered values: AK=1345, AO=0.15
[1349] AL="Stage 4 chronic kidney disease untreated and severe anemia due to other causes" | AM="Severe anemia with Stage IV CKD" | AP="(0.165-0.324)"
    AK,AO  entered values: AK=1346, AO=0.237
[1350] AL="Stage 5 chronic kidney disease untreated without anemia due to other causes" | AM="Terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="has lost a lot of weight and has constant pain. The person has no appetite, feels nauseous, and needs to spend most of the day in bed." | AP="(0.389-0.727)"
    AK,AO  entered values: AK=1347, AO=0.569
[1351] AL="Stage 5 chronic kidney disease untreated and mild anemia due to other causes" | AM="Mild anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.391-0.727)"
    AK,AO  entered values: AK=1348, AO=0.57
[1352] AL="Stage 5 chronic kidney disease untreated and moderate anemia due to other causes" | AM="Moderate anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.414-0.743)"
    AK,AO  entered values: AK=1349, AO=0.591
[1353] AL="Stage 5 chronic kidney disease untreated and severe anemia due to other causes" | AM="Severe anemia and terminal phase, without medication (for cancers, end-stage kidney/liver disease)" | AN="(combined DW)" | AP="(0.456-0.782)"
    AK,AO  entered values: AK=1350, AO=0.631
[1354] AL="Acute glomerulonephritis" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=1351, AO=0.051
[1355] AL="Mild atopic dermatitis" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1352, AO=0.027
[1356] AL="Moderate atopic dermatitis" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    AK,AO  entered values: AK=1353, AO=0.188
[1357] AL="Severe atopic dermatitis" | AM="Disfigurement, level 3, with itch/pain" | AN="has an obvious physical deformity that is very painful and itchy. The physical deformity makes others uncomfortable, which causes the person to avoid social contact, feel worried, sleep poorly, and think about suicide." | AP="(0.401-0.731)"
    AK,AO  entered values: AK=1354, AO=0.576
[1358] AL="Mild contact dermatitis" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1355, AO=0.027
[1359] AL="Moderate contact dermatitis" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    AK,AO  entered values: AK=1356, AO=0.188
[1360] AL="Asymptomatic contact dermatitis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1357, AO=0
[1361] AL="Symptomatic seborrhoeic dermatitis" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1358, AO=0.027
[1362] AL="Asymptomatic seborrhoeic dermatitis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1359, AO=0
[1363] AL="Mild psoriasis" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1360, AO=0.027
[1364] AL="Moderate psoriasis" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    AK,AO  entered values: AK=1361, AO=0.188
[1365] AL="Severe psoriasis" | AM="Disfigurement, level 3, with itch/pain" | AN="has an obvious physical deformity that is very painful and itchy. The physical deformity makes others uncomfortable, which causes the person to avoid social contact, feel worried, sleep poorly, and think about suicide." | AP="(0.401-0.731)"
    AK,AO  entered values: AK=1362, AO=0.576
[1366] AL="Mild cellulitis" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1363, AO=0.006
[1367] AL="Moderate cellulitis" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=1364, AO=0.051
[1368] AL="Severe cellulitis" | AM="Infectious disease, acute episode, severe" | AN="has a high fever and pain, and feels very weak, which causes great difficulty with daily activities." | AP="(0.088-0.19)"
    AK,AO  entered values: AK=1365, AO=0.133
[1369] AL="Impetigo" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1366, AO=0.006
[1370] AL="Abscess and other bacterial skin diseases" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1367, AO=0.006
[1371] AL="Scabies" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1368, AO=0.027
[1372] AL="Tinea capitis" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1369, AO=0.006
[1373] AL="Other fungal skin diseases" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1370, AO=0.006
[1374] AL="Mild viral warts" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1371, AO=0.006
[1375] AL="Severe viral warts" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    AK,AO  entered values: AK=1372, AO=0.067
[1376] AL="Mild molluscum contagiosum" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1373, AO=0.006
[1377] AL="Severe molluscum contagiosum" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    AK,AO  entered values: AK=1374, AO=0.067
[1378] AL="Mild acne vulgaris" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1375, AO=0.011
[1379] AL="Non-disabling symptomatic acne" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1376, AO=0.011
[1380] AL="Moderate acne vulgaris" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    AK,AO  entered values: AK=1377, AO=0.067
[1381] AL="Severe acne vulgaris" | AM="Disfigurement, level 3" | AN="has an obvious physical deformity that makes others uncomfortable, which causes the person to avoid social contact, feel worried, sleep poorly, and think about suicide." | AP="(0.275-0.546)"
    AK,AO  entered values: AK=1378, AO=0.405
[1382] AL="Mild alopecia areata" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1379, AO=0.011
[1383] AL="Severe alopecia areata" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    AK,AO  entered values: AK=1380, AO=0.067
[1384] AL="Pruritus" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1381, AO=0.011
[1385] AL="Mild urticaria" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1382, AO=0.027
[1386] AL="Severe urticaria" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    AK,AO  entered values: AK=1383, AO=0.188
[1387] AL="Mild decubitus ulcer" | AM="Disfigurement, level 1 with itch/pain" | AN="has a slight, visible physical deformity that is sometimes sore or itchy. Others notice the deformity, which causes some worry and discomfort." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1384, AO=0.027
[1388] AL="Moderate decubitus ulcer" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    AK,AO  entered values: AK=1385, AO=0.188
[1389] AL="Severe decubitus ulcer" | AM="Disfigurement, level 3, with itch/pain" | AN="has an obvious physical deformity that is very painful and itchy. The physical deformity makes others uncomfortable, which causes the person to avoid social contact, feel worried, sleep poorly, and think about suicide." | AP="(0.401-0.731)"
    AK,AO  entered values: AK=1386, AO=0.576
[1390] AL="Symptomatic other skin and subcutaneous diseases" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1387, AO=0.011
[1391] AL="Asymptomatic other skin and subcutaneous diseases" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1388, AO=0
[1392] AL="Moderate vision impairment due to glaucoma" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=1389, AO=0.031
[1393] AL="Severe vision impairment due to glaucoma" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=1390, AO=0.184
[1394] AL="Blindness due to glaucoma" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=1391, AO=0.187
[1395] AL="Moderate vision impairment due to cataract" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=1392, AO=0.031
[1396] AL="Severe vision impairment due to cataract" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=1393, AO=0.184
[1397] AL="Blindness due to cataract" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=1394, AO=0.187
[1398] AL="Moderate vision impairment due to macular degeneration" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=1395, AO=0.031
[1399] AL="Severe vision impairment due to macular degeneration" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=1396, AO=0.184
[1400] AL="Blindness due to macular degeneration" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=1397, AO=0.187
[1401] AL="Moderate vision impairment due to uncorrected refractive error" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=1398, AO=0.031
[1402] AL="Severe vision impairment due to uncorrected refractive error" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=1399, AO=0.184
[1403] AL="Blindness due to uncorrected refractive error" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=1400, AO=0.187
[1404] AL="Near vision loss" | AM="Presbyopia" | AN="has difficulty seeing things that are nearer than 3 feet, but has no difficulty with seeing things at a distance." | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1401, AO=0.011
[1405] AL="Moderate vision impairment due to other vision loss" | AM="Distance vision, moderate impairment" | AN="has vision problems that make it difficult to recognize faces or objects across a room." | AP="(0.019-0.049)"
    AK,AO  entered values: AK=1402, AO=0.031
[1406] AL="Severe vision impairment due to other vision loss" | AM="Distance vision, severe impairment" | AN="has severe vision loss, which causes difficulty in daily activities, some emotional impact (for example worry), and some difficulty going outside the home without assistance." | AP="(0.125-0.258)"
    AK,AO  entered values: AK=1403, AO=0.184
[1407] AL="Blindness due to other vision loss" | AM="Distance vision blindness" | AN="is completely blind, which causes great difficulty in some daily activities, worry and anxiety, and great difficulty going outside the home without assistance." | AP="(0.124-0.26)"
    AK,AO  entered values: AK=1404, AO=0.187
[1408] AL="Mild hearing loss due to age-related and other hearing loss" | AM="Hearing loss, mild" | AN="has great difficulty hearing and understanding another person talking in a noisy place (for example, on an urban street)." | AP="(0.004-0.019)"
    AK,AO  entered values: AK=1405, AO=0.01
[1409] AL="Moderate hearing loss due to age-related and other hearing loss" | AM="Hearing loss, moderate" | AN="is unable to hear and understand another person talking in a noisy place (for example, on an urban street), and has difficulty hearing another person talking even in a quiet place or on the phone." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1406, AO=0.027
[1410] AL="Severe hearing loss due to age-related and other hearing loss" | AM="Hearing loss, severe" | AN="is unable to hear and understand another person talking, even in a quiet place, and unable to take part in a phone conversation. Difficulties with communicating and relating to others cause emotional impact at times (for example worry or depression)." | AP="(0.105-0.227)"
    AK,AO  entered values: AK=1407, AO=0.158
[1411] AL="Profound hearing loss due to age-related and other hearing loss" | AM="Hearing loss, profound" | AN="is unable to hear and understand another person talking, even in a quiet place, is unable to take part in a phone conversation, and has great difficulty hearing anything in any other situation. Difficulties with communicating and relating to othersoften cause worry, depression, and loneliness." | AP="(0.134-0.288)"
    AK,AO  entered values: AK=1408, AO=0.204
[1412] AL="Complete hearing loss due to age-related and other hearing loss" | AM="Hearing loss, complete" | AN="cannot hear at all in any situation, including even the loudest sounds, and cannot communicate verbally or use a phone. Difficulties with communicating and relating to others often cause worry, depression or loneliness." | AP="(0.144-0.307)"
    AK,AO  entered values: AK=1409, AO=0.215
[1413] AL="Mild hearing loss with ringing due to age-related and other hearing loss" | AM="Hearing loss, mild, with ringing" | AN="has great difficulty hearing and understanding another person talking in a noisy place (for example, on an urban street), and sometimes has annoying ringing in the ears." | AP="(0.012-0.036)"
    AK,AO  entered values: AK=1410, AO=0.021
[1414] AL="Moderate hearing loss with ringing due to age-related and other hearing loss" | AM="Hearing loss, moderate, with ringing" | AN="is unable to hear and understand another person talking in a noisy place (for example, on an urban street), and has difficulty hearing another person talking even in a quiet place or on the phone, and has annoying ringing in the ears for more than 5 minutes at a time, almost everyday." | AP="(0.049-0.107)"
    AK,AO  entered values: AK=1411, AO=0.074
[1415] AL="Severe hearing loss with ringing due to age-related and other hearing loss" | AM="Hearing loss, severe, with ringing" | AN="is unable to hear and understand another person talking, even in a quiet place, and unable to take part in a phone conversation, and has annoying ringing in the ears for more than 5 minutes at a time, almost everyday. Difficulties with communicating and relating to others cause emotional impact at times (for example worry or depression)." | AP="(0.175-0.36)"
    AK,AO  entered values: AK=1412, AO=0.261
[1416] AL="Profound hearing loss with ringing due to age-related and other hearing loss" | AM="Hearing loss, profound, with ringing" | AN="is unable to hear and understand another person talking, even in a quiet place, is unable to take part in a phone conversation, has great difficulty hearing anything in any other situation, and has annoying ringing in the ears for more than 5 minutes at a time, several times a day. Difficulties with communicating and relating to others often cause worry, depression, or loneliness." | AP="(0.182-0.387)"
    AK,AO  entered values: AK=1413, AO=0.277
[1417] AL="Complete hearing loss with ringing due to age-related and other hearing loss" | AM="Hearing loss, complete, with ringing" | AN="cannot hear at all in any situation, including even the loudest sounds, and cannot communicate verbally or use a phone, and has very annoying ringing in the ears for more than half of the day. Difficulties with communicating and relating to others often cause worry, depression or loneliness." | AP="(0.212-0.435)"
    AK,AO  entered values: AK=1414, AO=0.316
[1418] AL="Moderately severe hearing loss due to age-related and other hearing loss" | AM="Hearing loss, moderately severe" | AN="(custom DW from hearing loss impairment envelope)" | AP="(0.064-0.129)"
    AK,AO  entered values: AK=1415, AO=0.092
[1419] AL="Moderately severe hearing loss with ringing due to age-related and other hearing loss" | AM="Hearing loss, moderately severe, with ringing" | AN="(custom DW from hearing loss impairment envelope)" | AP="(0.115-0.231)"
    AK,AO  entered values: AK=1416, AO=0.167
[1420] AL="Mild chronic other sense organ diseases" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1417, AO=0.011
[1421] AL="Asymptomatic chronic other sense organ diseases" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1418, AO=0
[1422] AL="Moderate chronic other sense organ diseases" | AM="Vertigo" | AP="(0.074-0.158)"
    AK,AO  entered values: AK=1419, AO=0.113
[1423] AL="Mild acute other sense organ diseases" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1420, AO=0.006
[1424] AL="Moderate acute other sense organ diseases" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=1421, AO=0.051
[1425] AL="Asymptomatic acute other sense organ diseases" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1422, AO=0
[1426] AL="Mild rheumatoid arthritis" | AM="Musculoskeletal problems, upper limbs, moderate" | AN="has moderate pain and stiffness in the arms and hands, which causes difficulty lifting, carrying, and holding things, and trouble sleeping because of the pain." | AP="(0.08-0.163)"
    AK,AO  entered values: AK=1423, AO=0.117
[1427] AL="Moderate rheumatoid arthritis" | AM="Musculoskeletal problems, generalized, moderate" | AN="has pain and deformity in most joints, causing difficulty moving around, getting up and down, and using the hands for lifting and carrying. The person often feels fatigue." | AP="(0.216-0.44)"
    AK,AO  entered values: AK=1424, AO=0.317
[1428] AL="Severe rheumatoid arthritis" | AM="Musculoskeletal problems, generalized, severe" | AN="has severe, constant pain and deformity in most joints, causing difficulty moving around, getting up and down, eating, dressing, lifting, carrying and using the hands. The person often feels sadness, anxiety and extreme fatigue." | AP="(0.403-0.739)"
    AK,AO  entered values: AK=1425, AO=0.581
[1429] AL="Asymptomatic rheumatoid arthritis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1426, AO=0
[1430] AL="Mild osteoarthritis of the hip" | AM="Musculoskeletal problems, lower limbs, mild" | AN="has pain in the leg, which causes some difficulty running, walking long distances, and getting up and down." | AP="(0.013-0.037)"
    AK,AO  entered values: AK=1427, AO=0.023
[1431] AL="Moderate osteoarthritis of the hip" | AM="Musculoskeletal problems, lower limbs, moderate" | AN="has moderate pain in the leg, which makes the person limp, and causes some difficulty walking, standing, lifting and carrying heavy things, getting up and down and sleeping." | AP="(0.054-0.11)"
    AK,AO  entered values: AK=1428, AO=0.079
[1432] AL="Severe osteoarthritis of the hip" | AM="Musculoskeletal problems, lower limbs, severe" | AN="has severe pain in the leg, which makes the person limp and causes a lot of difficulty walking, standing, lifting and carrying heavy things, getting up and down, and sleeping." | AP="(0.112-0.232)"
    AK,AO  entered values: AK=1429, AO=0.165
[1433] AL="Asymptomatic osteoarthritis of the hip" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1430, AO=0
[1434] AL="Mild osteoarthritis of the knee" | AM="Musculoskeletal problems, lower limbs, mild" | AN="has pain in the leg, which causes some difficulty running, walking long distances, and getting up and down." | AP="(0.013-0.037)"
    AK,AO  entered values: AK=1431, AO=0.023
[1435] AL="Moderate osteoarthritis of the knee" | AM="Musculoskeletal problems, lower limbs, moderate" | AN="has moderate pain in the leg, which makes the person limp, and causes some difficulty walking, standing, lifting and carrying heavy things, getting up and down and sleeping." | AP="(0.054-0.11)"
    AK,AO  entered values: AK=1432, AO=0.079
[1436] AL="Severe osteoarthritis of the knee" | AM="Musculoskeletal problems, lower limbs, severe" | AN="has severe pain in the leg, which makes the person limp and causes a lot of difficulty walking, standing, lifting and carrying heavy things, getting up and down, and sleeping." | AP="(0.112-0.232)"
    AK,AO  entered values: AK=1433, AO=0.165
[1437] AL="Asymptomatic osteoarthritis of the knee" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1434, AO=0
[1438] AL="Mild osteoarthritis of the hand and foot" | AM="Musculoskeletal problems, lower limbs, mild" | AN="has pain in the leg, which causes some difficulty running, walking long distances, and getting up and down." | AP="(0.013-0.037)"
    AK,AO  entered values: AK=1435, AO=0.023
[1439] AL="Moderate osteoarthritis of the hand and foot" | AM="Musculoskeletal problems, lower limbs, moderate" | AN="has moderate pain in the leg, which makes the person limp, and causes some difficulty walking, standing, lifting and carrying heavy things, getting up and down and sleeping." | AP="(0.054-0.11)"
    AK,AO  entered values: AK=1436, AO=0.079
[1440] AL="Severe osteoarthritis of the hand and foot" | AM="Musculoskeletal problems, lower limbs, severe" | AN="has severe pain in the leg, which makes the person limp and causes a lot of difficulty walking, standing, lifting and carrying heavy things, getting up and down, and sleeping." | AP="(0.112-0.232)"
    AK,AO  entered values: AK=1437, AO=0.165
[1441] AL="Asymptomatic osteoarthritis of the hand and foot" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1438, AO=0
[1442] AL="Mild osteoarthritis other" | AM="Musculoskeletal problems, lower limbs, mild" | AN="has pain in the leg, which causes some difficulty running, walking long distances, and getting up and down." | AP="(0.013-0.037)"
    AK,AO  entered values: AK=1439, AO=0.023
[1443] AL="Moderate osteoarthritis other" | AM="Musculoskeletal problems, lower limbs, moderate" | AN="has moderate pain in the leg, which makes the person limp, and causes some difficulty walking, standing, lifting and carrying heavy things, getting up and down and sleeping." | AP="(0.054-0.11)"
    AK,AO  entered values: AK=1440, AO=0.079
[1444] AL="Severe osteoarthritis other" | AM="Musculoskeletal problems, lower limbs, severe" | AN="has severe pain in the leg, which makes the person limp and causes a lot of difficulty walking, standing, lifting and carrying heavy things, getting up and down, and sleeping." | AP="(0.112-0.232)"
    AK,AO  entered values: AK=1441, AO=0.165
[1445] AL="Asymptomatic osteoarthritis other" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1442, AO=0
[1446] AL="Severe low back pain with leg pain" | AM="Back pain, severe, with leg pain" | AN="has severe back and leg pain, which causes difficulty dressing, sitting, standing, walking, and lifting things. The person sleeps poorly and feels worried." | AP="(0.219-0.446)"
    AK,AO  entered values: AK=1443, AO=0.325
[1447] AL="Most severe low back pain with leg pain" | AM="Back pain, most severe, with leg pain" | AN="has constant back and leg pain, which causes difficulty dressing, sitting, standing, walking, and lifting things. The person sleeps poorly, is worried, and has lost some enjoyment in life." | AP="(0.256-0.518)"
    AK,AO  entered values: AK=1444, AO=0.384
[1448] AL:AM="Mild low back pain with leg pain" | AN="(combined DW)" | AP="(0.011-0.035)"
    AK,AO  entered values: AK=1445, AO=0.02
[1449] AL:AM="Moderate low back pain with leg pain" | AN="(combined DW)" | AP="(0.035-0.079)"
    AK,AO  entered values: AK=1446, AO=0.054
[1450] AL="Severe low back pain without leg pain" | AM="Back pain, severe, without leg pain" | AN="has severe back pain, which causes difficulty dressing, sitting, standing, walking, and lifting things. The person sleeps poorly and feels worried." | AP="(0.182-0.373)"
    AK,AO  entered values: AK=1447, AO=0.272
[1451] AL="Most severe low back pain without leg pain" | AM="Back pain, most severe, without leg pain" | AN="has constant back pain, which causes difficulty dressing, sitting, standing, walking, and lifting things. The person sleeps poorly, is worried, and has lost some enjoyment in life." | AP="(0.25-0.506)"
    AK,AO  entered values: AK=1448, AO=0.372
[1452] AL="Mild low back pain without leg pain" | AM="Low back pain, mild" | AN="has mild back pain, which causes some difficulty dressing, standing, and lifting things." | AP="(0.011-0.035)"
    AK,AO  entered values: AK=1449, AO=0.02
[1453] AL="Moderate low back pain without leg pain" | AM="Low back pain, moderate" | AN="has moderate back pain, which causes difficulty dressing, sitting, standing, walking, and lifting things." | AP="(0.035-0.079)"
    AK,AO  entered values: AK=1450, AO=0.054
[1454] AL="Mild neck pain" | AM="Neck pain, mild" | AN="has neck pain, and has difficulty turning the head and lifting things." | AP="(0.034-0.078)"
    AK,AO  entered values: AK=1451, AO=0.053
[1455] AL="Severe neck pain" | AM="Neck pain, severe" | AN="has severe neck pain, and difficulty turning the head and lifting things. The person gets headaches and arm pain, sleeps poorly, and feels tired and worried." | AP="(0.153-0.317)"
    AK,AO  entered values: AK=1452, AO=0.229
[1456] AL="Moderate neck pain" | AM="Neck pain, moderate" | AN="has constant neck pain, and has difficulty turning the head, holding arms up, and lifting things" | AP="(0.075-0.162)"
    AK,AO  entered values: AK=1453, AO=0.114
[1457] AL="Most severe neck pain" | AM="Neck pain, most severe" | AN="has constant neck pain and arm pain, and difficulty turning the head, holding arms up, and lifting things. The person gets headaches, sleeps poorly, and feels tired and worried." | AP="(0.202-0.415)"
    AK,AO  entered values: AK=1454, AO=0.304
[1458] AL="Polyarticular gout" | AM="Musculoskeletal problems, generalized, severe" | AN="has severe, constant pain and deformity in most joints, causing difficulty moving around, getting up and down, eating, dressing, lifting, carrying and using the hands. The person often feels sadness, anxiety and extreme fatigue." | AP="(0.403-0.739)"
    AK,AO  entered values: AK=1455, AO=0.581
[1459] AL="Symptomatic episodes of gout" | AM="Gout, acute" | AN="has severe pain and swelling in the leg, making it very difficult to get up and down, stand, walk, lift, and carry heavy things. The person has trouble sleeping because of the pain." | AP="(0.196-0.409)"
    AK,AO  entered values: AK=1456, AO=0.295
[1460] AL="Asymptomatic gout" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1457, AO=0
[1461] AL="Other musculoskeletal disorders severity level 1" | AM="Musculoskeletal problems, lower limbs, mild" | AN="has pain in the leg, which causes some difficulty running, walking long distances, and getting up and down." | AP="(0.013-0.037)"
    AK,AO  entered values: AK=1458, AO=0.023
[1462] AL="Other musculoskeletal disorders severity level 4" | AM="Musculoskeletal problems, lower limbs, severe" | AN="has severe pain in the leg, which makes the person limp and causes a lot of difficulty walking, standing, lifting and carrying heavy things, getting up and down, and sleeping." | AP="(0.112-0.232)"
    AK,AO  entered values: AK=1459, AO=0.165
[1463] AL="Other musculoskeletal disorders severity level 2" | AM="Musculoskeletal problems, upper limbs, mild" | AN="has mild pain and stiffness in the arms and hands. The person has some difficulty lifting, carrying and holding things." | AP="(0.017-0.045)"
    AK,AO  entered values: AK=1460, AO=0.028
[1464] AL="Other musculoskeletal disorders severity level 3" | AM="Musculoskeletal problems, upper limbs, moderate" | AN="has moderate pain and stiffness in the arms and hands, which causes difficulty lifting, carrying, and holding things, and trouble sleeping because of the pain." | AP="(0.08-0.163)"
    AK,AO  entered values: AK=1461, AO=0.117
[1465] AL="Other musculoskeletal disorders severity level 5" | AM="Musculoskeletal problems, generalized, moderate" | AN="has pain and deformity in most joints, causing difficulty moving around, getting up and down, and using the hands for lifting and carrying. The person often feels fatigue." | AP="(0.216-0.44)"
    AK,AO  entered values: AK=1462, AO=0.317
[1466] AL="Other musculoskeletal disorders severity level 6" | AM="Musculoskeletal problems, generalized, severe" | AN="has severe, constant pain and deformity in most joints, causing difficulty moving around, getting up and down, eating, dressing, lifting, carrying and using the hands. The person often feels sadness, anxiety and extreme fatigue." | AP="(0.403-0.739)"
    AK,AO  entered values: AK=1463, AO=0.581
[1467] AL="Asymptomatic other musculoskeletal disorders" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1464, AO=0
[1468] AL="Severe motor and cognitive impairment due to anencephaly" | AM="Motor plus cognitive impairments, severe" | AN="cannot move around without help, and cannot lift or hold objects, get dressed or sit upright. The person also has very low intelligence, speaks few words, and needs constant supervision and help with all daily activities." | AP="(0.374-0.702)"
    AK,AO  entered values: AK=1465, AO=0.542
[1469] AL="Incontinence due to encephalocele" | AM="Urinary incontinence" | AN="cannot control urinating." | AP="(0.094-0.198)"
    AK,AO  entered values: AK=1466, AO=0.139
[1470] AL="Borderline intellectual disability due to encephalocele" | AM="Borderline intellectual functioning" | AN="is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1467, AO=0.011
[1471] AL="Mild intellectual disability due to encephalocele" | AM="Intellectual disability / mental retardation, mild" | AN="has low intelligence and is slow in learning at school. As an adult, the person can live independently, but often needs help to raise children and can only work at simple supervised jobs." | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1468, AO=0.043
[1472] AL="Moderate intellectual disability due to encephalocele" | AM="Intellectual disability / mental retardation, moderate" | AN="has low intelligence, and is slow in learning to speak and to do even simple tasks. As an adult, the person requires a lot of support to live independently and raise children. The person can only work at the simplest supervised jobs." | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1469, AO=0.1
[1473] AL="Severe intellectual disability due to encephalocele" | AM="Intellectual disability / mental retardation, severe" | AN="has very low intelligence and cannot speak more than a few words, needs constant supervision and help with most daily activities, and can do only the simplest tasks." | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1470, AO=0.16
[1474] AL="Profound intellectual disability due to encephalocele" | AM="Intellectual disability / mental retardation, profound" | AN="has very low intelligence, has almost no language, and does not understand even the most basic requests or instructions. The person requires constant supervision and help for all activities." | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1471, AO=0.2
[1475] AL="Mild motor impairment due to encephalocele" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=1472, AO=0.01
[1476] AL="Moderate motor impairment due to encephalocele" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=1473, AO=0.061
[1477] AL="Severe motor impairment due to encephalocele" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=1474, AO=0.402
[1478] AL="Mild motor impairment and mild intellectual disability due to encephalocele" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=1475, AO=0.031
[1479] AL="Moderate motor impairment and moderate intellectual disability due to encephalocele" | AM="Motor plus cognitive impairments, moderate" | AN="has some difficulty in moving around, holding objects, dressing and sitting upright, but can walk without help. The person has low intelligence and is slow in learning to speak and to do simple tasks." | AP="(0.134-0.29)"
    AK,AO  entered values: AK=1476, AO=0.203
[1480] AL="Severe motor impairment and incontinence due to encephalocele" | AM="Severe motor impairment with incontinence" | AN="(combined DW)" | AP="(0.346-0.629)"
    AK,AO  entered values: AK=1477, AO=0.483
[1481] AL="Mild motor impairment and profound intellectual disability due to encephalocele" | AM="Severe motor impairment with incontinence" | AN="(combined DW)" | AP="(0.346-0.629)"
    AK,AO  entered values: AK=1478, AO=0.483
[1482] AL="Moderate motor impairment and profound intellectual disability due to encephalocele" | AM="Severe motor impairment with incontinence" | AN="(combined DW)" | AP="(0.346-0.629)"
    AK,AO  entered values: AK=1479, AO=0.483
[1483] AL="Severe motor impairment and profound intellectual disability due to encephalocele" | AM="Severe motor impairment with incontinence" | AN="(combined DW)" | AP="(0.346-0.629)"
    AK,AO  entered values: AK=1480, AO=0.483
[1484] AL="Mild motor impairment, profound intellectual disability and incontinence due to encephalocele" | AM="Severe motor impairment with incontinence" | AN="(combined DW)" | AP="(0.346-0.629)"
    AK,AO  entered values: AK=1481, AO=0.483
[1485] AL="Asymptomatic encephalocele following treatment" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1482, AO=0
[1486] AL="Severe motor impairment, mild intellectual disability and incontinence due to encephalocele" | AM="Severe motor impairment with mild intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.367-0.647)"
    AK,AO  entered values: AK=1483, AO=0.505
[1487] AL="Severe motor impairment, moderate intellectual disability and incontinence due to encephalocele" | AM="Severe motor impairment with moderate intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.391-0.675)"
    AK,AO  entered values: AK=1484, AO=0.534
[1488] AL="Severe motor impairment, severe intellectual disability and incontinence due to encephalocele" | AM="Severe motor impairment with severe intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.418-0.71)"
    AK,AO  entered values: AK=1485, AO=0.564
[1489] AL="Severe motor impairment, profound intellectual disability and incontinence due to encephalocele" | AM="Severe motor impairment with severe intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.418-0.71)"
    AK,AO  entered values: AK=1486, AO=0.564
[1490] AL="Severe motor impairment and mild intellectual disability due to encephalocele" | AM="Severe motor impairment with mild intellectual disability" | AN="(combined DW)" | AP="(0.3-0.567)"
    AK,AO  entered values: AK=1487, AO=0.427
[1491] AL="Severe motor impairment and moderate intellectual disability due to encephalocele" | AM="Severe motor impairment with moderate intellectual disability" | AN="(combined DW)" | AP="(0.324-0.603)"
    AK,AO  entered values: AK=1488, AO=0.461
[1492] AL="Severe motor impairment and severe intellectual disability due to encephalocele" | AM="Severe motor impairment with severe intellectual disability" | AN="(combined DW)" | AP="(0.355-0.641)"
    AK,AO  entered values: AK=1489, AO=0.496
[1493] AL="Borderline intellectual disability and incontinence due to encephalocele" | AM="Borderline intellectual functioning and urinary incontinence" | AN="(combined DW)" | AP="(0.101-0.206)"
    AK,AO  entered values: AK=1490, AO=0.148
[1494] AL="Mild intellectual disability and incontinence due to encephalocele" | AM="Mild intellectual disability and urinary incontinence" | AN="(combined DW)" | AP="(0.12-0.242)"
    AK,AO  entered values: AK=1491, AO=0.176
[1495] AL="Moderate intellectual disability and incontinence due to encephalocele" | AM="Moderate intellectual disability and urinary incontinence" | AN="(combined DW)" | AP="(0.156-0.304)"
    AK,AO  entered values: AK=1492, AO=0.225
[1496] AL="Severe intellectual disability and incontinence due to encephalocele" | AM="Severe intellectual disability and urinary incontinence" | AN="(combined DW)" | AP="(0.194-0.376)"
    AK,AO  entered values: AK=1493, AO=0.276
[1497] AL="Profound intellectual disability and incontinence due to encephalocele" | AM="Profound intellectual disability and urinary incontinence" | AN="(combined DW)" | AP="(0.217-0.418)"
    AK,AO  entered values: AK=1494, AO=0.311
[1498] AL="Mild motor impairment and borderline intellectual disability due to encephalocele" | AM="Mild motor impairment and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.01-0.039)"
    AK,AO  entered values: AK=1495, AO=0.021
[1499] AL="Moderate motor impairment and borderline intellectual disability due to encephalocele" | AM="Moderate motor impairment and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.045-0.106)"
    AK,AO  entered values: AK=1496, AO=0.071
[1500] AL="Severe motor impairment and borderline intellectual disability due to encephalocele" | AM="Severe motor impairment and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.279-0.55)"
    AK,AO  entered values: AK=1497, AO=0.408
[1501] AL="Moderate motor impairment and mild intellectual disability due to encephalocele" | AM="Moderate motor impairment and mild intellectual functioning" | AN="(combined DW)" | AP="(0.066-0.146)"
    AK,AO  entered values: AK=1498, AO=0.101
[1502] AL="Mild motor impairment and moderate intellectual disability due to encephalocele" | AM="Mild motor impairment and moderate intellectual functioning" | AN="(combined DW)" | AP="(0.073-0.154)"
    AK,AO  entered values: AK=1499, AO=0.109
[1503] AL="Mild motor impairment and severe intellectual disability due to encephalocele" | AM="Mild motor impairment and severe intellectual functioning" | AN="(combined DW)" | AP="(0.113-0.237)"
    AK,AO  entered values: AK=1500, AO=0.169
[1504] AL="Moderate motor impairment and severe intellectual disability due to encephalocele" | AM="Moderate motor impairment and severe intellectual functioning" | AN="(combined DW)" | AP="(0.145-0.293)"
    AK,AO  entered values: AK=1501, AO=0.211
[1505] AL="Mild motor impairment, borderline intellectual disability and incontinence due to encephalocele" | AM="Mild motor impairment, borderline intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.108-0.218)"
    AK,AO  entered values: AK=1502, AO=0.157
[1506] AL="Moderate motor impairment, borderline intellectual disability and incontinence due to encephalocele" | AM="Moderate motor impairment, borderline intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.139-0.273)"
    AK,AO  entered values: AK=1503, AO=0.2
[1507] AL="Severe motor impairment, borderline intellectual disability and incontinence due to encephalocele" | AM="Severe motor impairment, borderline intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.353-0.632)"
    AK,AO  entered values: AK=1504, AO=0.489
[1508] AL="Mild motor impairment, mild intellectual disability and incontinence due to encephalocele" | AM="Mild motor impairment, mild intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.128-0.253)"
    AK,AO  entered values: AK=1505, AO=0.184
[1509] AL="Moderate motor impairment, mild intellectual disability and incontinence due to encephalocele" | AM="Moderate motor impairment, mild intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.191-0.364)"
    AK,AO  entered values: AK=1506, AO=0.272
[1510] AL="Mild motor impairment, moderate intellectual disability and incontinence due to encephalocele" | AM="Mild motor impairment, moderate intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.161-0.314)"
    AK,AO  entered values: AK=1507, AO=0.233
[1511] AL="Moderate motor impairment, moderate intellectual disability and incontinence due to encephalocele" | AM="Moderate motor impairment, moderate intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.191-0.364)"
    AK,AO  entered values: AK=1508, AO=0.272
[1512] AL="Mild motor impairment, severe intellectual disability and incontinence due to encephalocele" | AM="Mild motor impairment, servere intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.201-0.385)"
    AK,AO  entered values: AK=1509, AO=0.284
[1513] AL="Moderate motor impairment, severe intellectual disability and incontinence due to encephalocele" | AM="Moderate motor impairment, servere intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.228-0.429)"
    AK,AO  entered values: AK=1510, AO=0.32
[1514] AL="Mild motor impairment and incontinence due to encephalocele" | AM="Mild motor impairment and urinary incontinence" | AN="(combined DW)" | AP="(0.1-0.207)"
    AK,AO  entered values: AK=1511, AO=0.148
[1515] AL="Moderate motor impairment and incontinence due to encephalocele" | AM="Moderate motor impairment and urinary incontinence" | AN="(combined DW)" | AP="(0.132-0.263)"
    AK,AO  entered values: AK=1512, AO=0.191
[1516] AL="Moderate motor impairment, profound intellectual disability and incontinence due to encephalocele" | AM="Mild motor impairment, profound intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.224-0.426)"
    AK,AO  entered values: AK=1513, AO=0.318
[1517] AL="Mild motor impairment due to spina bifida" | AM="Motor impairment, mild" | AN="has some difficulty in moving around but is able to walk without help." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=1514, AO=0.01
[1518] AL="Moderate motor impairment due to spina bifida" | AM="Motor impairment, moderate" | AN="has some difficulty in moving around, and difficulty in lifting and holding objects, dressing and sitting upright, but is able to walk without help." | AP="(0.04-0.089)"
    AK,AO  entered values: AK=1515, AO=0.061
[1519] AL="Severe motor impairment due to spina bifida" | AM="Motor impairment, severe" | AN="is unable to move around without help, and is not able to lift or hold objects, get dressed or sit upright." | AP="(0.268-0.545)"
    AK,AO  entered values: AK=1516, AO=0.402
[1520] AL="Mild motor impairment and mild intellectual disability due to spina bifida" | AM="Motor plus cognitive impairments, mild" | AN="has some difficulty in moving around but is able to walk without help. The person is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.018-0.05)"
    AK,AO  entered values: AK=1517, AO=0.031
[1521] AL="Moderate motor impairment and moderate intellectual disability due to spina bifida" | AM="Motor plus cognitive impairments, moderate" | AN="has some difficulty in moving around, holding objects, dressing and sitting upright, but can walk without help. The person has low intelligence and is slow in learning to speak and to do simple tasks." | AP="(0.134-0.29)"
    AK,AO  entered values: AK=1518, AO=0.203
[1522] AL="Severe motor impairment and incontinence due to spina bifida" | AM="Severe motor impairment with incontinence" | AN="(combined DW)" | AP="(0.346-0.629)"
    AK,AO  entered values: AK=1519, AO=0.483
[1523] AL="Severe motor impairment, mild intellectual disability and incontinence due to spina bifida" | AM="Severe motor impairment with mild intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.367-0.647)"
    AK,AO  entered values: AK=1520, AO=0.505
[1524] AL="Severe motor impairment, moderate intellectual disability and incontinence due to spina bifida" | AM="Severe motor impairment with moderate intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.391-0.675)"
    AK,AO  entered values: AK=1521, AO=0.534
[1525] AL="Severe motor impairment, severe intellectual disability and incontinence due to spina bifida" | AM="Severe motor impairment with severe intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.418-0.71)"
    AK,AO  entered values: AK=1522, AO=0.564
[1526] AL="Severe motor impairment, profound intellectual disability and incontinence due to spina bifida" | AM="Severe motor impairment with profound intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.435-0.73)"
    AK,AO  entered values: AK=1523, AO=0.584
[1527] AL="Severe motor impairment and mild intellectual disability due to spina bifida" | AM="Severe motor impairment with mild intellectual disability" | AN="(combined DW)" | AP="(0.3-0.567)"
    AK,AO  entered values: AK=1524, AO=0.427
[1528] AL="Severe motor impairment and moderate intellectual disability due to spina bifida" | AM="Severe motor impairment with moderate intellectual disability" | AN="(combined DW)" | AP="(0.324-0.603)"
    AK,AO  entered values: AK=1525, AO=0.461
[1529] AL="Severe motor impairment and severe intellectual disability due to spina bifida" | AM="Severe motor impairment with severe intellectual disability" | AN="(combined DW)" | AP="(0.355-0.641)"
    AK,AO  entered values: AK=1526, AO=0.496
[1530] AL="Severe motor impairment and profound intellectual disability due to spina bifida" | AM="Severe motor impairment with profound intellectual disability" | AN="(combined DW)" | AP="(0.37-0.668)"
    AK,AO  entered values: AK=1527, AO=0.519
[1531] AL="Mild motor impairment and borderline intellectual disability due to spina bifida" | AM="Mild motor impairment and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.01-0.039)"
    AK,AO  entered values: AK=1528, AO=0.021
[1532] AL="Moderate motor impairment and borderline intellectual disability due to spina bifida" | AM="Moderate motor impairment and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.045-0.106)"
    AK,AO  entered values: AK=1529, AO=0.071
[1533] AL="Severe motor impairment and borderline intellectual disability due to spina bifida" | AM="Severe motor impairment and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.279-0.55)"
    AK,AO  entered values: AK=1530, AO=0.408
[1534] AL="Moderate motor impairment and mild intellectual disability due to spina bifida" | AM="Moderate motor impairment and mild intellectual functioning" | AN="(combined DW)" | AP="(0.066-0.146)"
    AK,AO  entered values: AK=1531, AO=0.101
[1535] AL="Mild motor impairment and moderate intellectual disability due to spina bifida" | AM="Mild motor impairment and moderate intellectual functioning" | AN="(combined DW)" | AP="(0.073-0.154)"
    AK,AO  entered values: AK=1532, AO=0.109
[1536] AL="Mild motor impairment and severe intellectual disability due to spina bifida" | AM="Mild motor impairment and severe intellectual functioning" | AN="(combined DW)" | AP="(0.113-0.237)"
    AK,AO  entered values: AK=1533, AO=0.169
[1537] AL="Moderate motor impairment and severe intellectual disability due to spina bifida" | AM="Moderate motor impairment and severe intellectual functioning" | AN="(combined DW)" | AP="(0.145-0.293)"
    AK,AO  entered values: AK=1534, AO=0.211
[1538] AL="Mild motor impairment, borderline intellectual disability and incontinence due to spina bifida" | AM="Mild motor impairment, borderline intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.108-0.218)"
    AK,AO  entered values: AK=1535, AO=0.157
[1539] AL="Moderate motor impairment, borderline intellectual disability and incontinence due to spina bifida" | AM="Moderate motor impairment, borderline intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.139-0.273)"
    AK,AO  entered values: AK=1536, AO=0.2
[1540] AL="Severe motor impairment, borderline intellectual disability and incontinence due to spina bifida" | AM="Severe motor impairment, borderline intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.353-0.632)"
    AK,AO  entered values: AK=1537, AO=0.489
[1541] AL="Mild motor impairment, mild intellectual disability and incontinence due to spina bifida" | AM="Mild motor impairment, mild intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.128-0.253)"
    AK,AO  entered values: AK=1538, AO=0.184
[1542] AL="Moderate motor impairment, mild intellectual disability and incontinence due to spina bifida" | AM="Moderate motor impairment, mild intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.191-0.364)"
    AK,AO  entered values: AK=1539, AO=0.272
[1543] AL="Mild motor impairment, moderate intellectual disability and incontinence due to spina bifida" | AM="Mild motor impairment, moderate intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.161-0.314)"
    AK,AO  entered values: AK=1540, AO=0.233
[1544] AL="Moderate motor impairment, moderate intellectual disability and incontinence due to spina bifida" | AM="Moderate motor impairment, moderate intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.191-0.364)"
    AK,AO  entered values: AK=1541, AO=0.272
[1545] AL="Mild motor impairment, severe intellectual disability and incontinence due to spina bifida" | AM="Mild motor impairment, servere intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.201-0.385)"
    AK,AO  entered values: AK=1542, AO=0.284
[1546] AL="Moderate motor impairment, severe intellectual disability and incontinence due to spina bifida" | AM="Moderate motor impairment, servere intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.228-0.429)"
    AK,AO  entered values: AK=1543, AO=0.32
[1547] AL="Mild motor impairment and incontinence due to spina bifida" | AM="Mild motor impairment and urinary incontinence" | AN="(combined DW)" | AP="(0.1-0.207)"
    AK,AO  entered values: AK=1544, AO=0.148
[1548] AL="Moderate motor impairment and incontinence due to spina bifida" | AM="Moderate motor impairment and urinary incontinence" | AN="(combined DW)" | AP="(0.132-0.263)"
    AK,AO  entered values: AK=1545, AO=0.191
[1549] AL="Mild motor impairment, profound intellectual disability and incontinence due to spina bifida" | AM="Mild motor impairment, profound intellectual functioning, and urinary incontinence" | AN="(combined DW)" | AP="(0.224-0.426)"
    AK,AO  entered values: AK=1546, AO=0.318
[1550] AL="Mild motor impairment and profound intellectual disability due to spina bifida" | AM="Mild motor impairment with profound intellectual disability" | AN="(combined DW)" | AP="(0.142-0.289)"
    AK,AO  entered values: AK=1547, AO=0.208
[1551] AL="Moderate motor impairment and profound intellectual disability due to spina bifida" | AM="Moderate motor impairment with profound intellectual disability" | AN="(combined DW)" | AP="(0.174-0.338)"
    AK,AO  entered values: AK=1548, AO=0.249
[1552] AL="Moderate motor impairment, profound intellectual disability and incontinence due to spina bifida" | AM="Moderate motor impairment with profound intellectual disability and incontinence" | AN="(combined DW)" | AP="(0.254-0.465)"
    AK,AO  entered values: AK=1549, AO=0.352
[1553] AL="Congenital heart disease without heart failure or intellectual disability due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease" | AN="(custom DW from MEPS)" | AP="(0.024-0.107)"
    AK,AO  entered values: AK=1550, AO=0.061
[1554] AL="Congenital heart disease and mild heart failure without intellectual disability due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and mild heart failure" | AN="(combined DW)" | AP="(0.026-0.062)"
    AK,AO  entered values: AK=1551, AO=0.041
[1555] AL="Congenital heart disease and moderate heart failure without intellectual disability due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and moderate heart failure" | AN="(combined DW)" | AP="(0.047-0.103)"
    AK,AO  entered values: AK=1552, AO=0.072
[1556] AL="Congenital heart disease and severe heart failure without intellectual disability due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and severe heart failure" | AN="(combined DW)" | AP="(0.122-0.251)"
    AK,AO  entered values: AK=1553, AO=0.179
[1557] AL="Congenital heart disease, boderline intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, borderline intellectual functioning, and mild heart failure" | AN="(combined DW)" | AP="(0.032-0.081)"
    AK,AO  entered values: AK=1554, AO=0.052
[1558] AL="Congenital heart disease, boderline intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, borderline intellectual functioning, and mild heart failure" | AN="(combined DW)" | AP="(0.032-0.081)"
    AK,AO  entered values: AK=1555, AO=0.052
[1559] AL="Congenital heart disease, borderline intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, borderline intellectual functioning, and moderate heart failure" | AN="(combined DW)" | AP="(0.053-0.12)"
    AK,AO  entered values: AK=1556, AO=0.082
[1560] AL="Congenital heart disease, borderline intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, borderline intellectual functioning, and moderate heart failure" | AN="(combined DW)" | AP="(0.053-0.12)"
    AK,AO  entered values: AK=1557, AO=0.082
[1561] AL="Congenital heart disease, borderline intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease,borderline intellectual functioning, and severe heart failure" | AN="(combined DW)" | AP="(0.13-0.258)"
    AK,AO  entered values: AK=1558, AO=0.188
[1562] AL="Congenital heart disease, borderline intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease,borderline intellectual functioning, and severe heart failure" | AN="(combined DW)" | AP="(0.13-0.258)"
    AK,AO  entered values: AK=1559, AO=0.188
[1563] AL="Congenital heart disease, mild intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, mild intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.052-0.121)"
    AK,AO  entered values: AK=1560, AO=0.082
[1564] AL="Congenital heart disease, mild intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, mild intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.052-0.121)"
    AK,AO  entered values: AK=1561, AO=0.082
[1565] AL="Congenital heart disease, mild intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, mild intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.072-0.161)"
    AK,AO  entered values: AK=1562, AO=0.111
[1566] AL="Congenital heart disease, mild intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, mild intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.072-0.161)"
    AK,AO  entered values: AK=1563, AO=0.111
[1567] AL="Congenital heart disease, mild intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, mild intellectual disability, and servere heart failure" | AN="(combined DW)" | AP="(0.148-0.291)"
    AK,AO  entered values: AK=1564, AO=0.214
[1568] AL="Congenital heart disease, mild intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, mild intellectual disability, and servere heart failure" | AN="(combined DW)" | AP="(0.148-0.291)"
    AK,AO  entered values: AK=1565, AO=0.214
[1569] AL="Congenital heart disease, moderate intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, moderate intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.093-0.191)"
    AK,AO  entered values: AK=1566, AO=0.137
[1570] AL="Congenital heart disease, moderate intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, moderate intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.093-0.191)"
    AK,AO  entered values: AK=1567, AO=0.137
[1571] AL="Congenital heart disease, moderate intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, moderate intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1568, AO=0.164
[1572] AL="Congenital heart disease, moderate intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, moderate intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1569, AO=0.164
[1573] AL="Congenital heart disease, moderate intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, moderate intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.182-0.352)"
    AK,AO  entered values: AK=1570, AO=0.261
[1574] AL="Congenital heart disease, moderate intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, moderate intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.182-0.352)"
    AK,AO  entered values: AK=1571, AO=0.261
[1575] AL="Congenital heart disease, severe intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, severe intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.134-0.269)"
    AK,AO  entered values: AK=1572, AO=0.195
[1576] AL="Congenital heart disease, severe intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, severe intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.134-0.269)"
    AK,AO  entered values: AK=1573, AO=0.195
[1577] AL="Congenital heart disease, severe intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, severe intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.151-0.302)"
    AK,AO  entered values: AK=1574, AO=0.22
[1578] AL="Congenital heart disease, severe intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, severe intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.151-0.302)"
    AK,AO  entered values: AK=1575, AO=0.22
[1579] AL="Congenital heart disease, severe intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, severe intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.22-0.419)"
    AK,AO  entered values: AK=1576, AO=0.31
[1580] AL="Congenital heart disease, severe intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, severe intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.22-0.419)"
    AK,AO  entered values: AK=1577, AO=0.31
[1581] AL="Congenital heart disease, profound intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, profound intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.162-0.317)"
    AK,AO  entered values: AK=1578, AO=0.233
[1582] AL="Congenital heart disease, profound intellectual disability and mild heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, profound intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.162-0.317)"
    AK,AO  entered values: AK=1579, AO=0.233
[1583] AL="Congenital heart disease, profound intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, profound intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.181-0.351)"
    AK,AO  entered values: AK=1580, AO=0.257
[1584] AL="Congenital heart disease, profound intellectual disability and moderate heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, profound intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.181-0.351)"
    AK,AO  entered values: AK=1581, AO=0.257
[1585] AL="Congenital heart disease, profound intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, profound intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.239-0.457)"
    AK,AO  entered values: AK=1582, AO=0.342
[1586] AL="Congenital heart disease, profound intellectual disability and severe heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease, profound intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.239-0.457)"
    AK,AO  entered values: AK=1583, AO=0.342
[1587] AL="Congenital heart disease and borderline intellectual disability without heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1584, AO=0.011
[1588] AL="Congenital heart disease and mild intellectual disability without heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild" | AN="(combined DW)" | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1585, AO=0.043
[1589] AL="Congenital heart disease and moderate intellectual disability without heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate" | AN="(combined DW)" | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1586, AO=0.1
[1590] AL="Congenital heart disease and severe intellectual disability without heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe" | AN="(combined DW)" | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1587, AO=0.16
[1591] AL="Congenital heart disease and profound intellectual disability without heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound" | AN="(combined DW)" | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1588, AO=0.2
[1592] AL="Congenital heart disease and controlled, medically managed heart failure without intellectual disability due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.031-0.072)"
    AK,AO  entered values: AK=1589, AO=0.049
[1593] AL="Congenital heart disease, boderline intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and borderline intellectual functioning and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.037-0.09)"
    AK,AO  entered values: AK=1590, AO=0.059
[1594] AL="Congenital heart disease, boderline intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and borderline intellectual functioning and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.037-0.09)"
    AK,AO  entered values: AK=1591, AO=0.059
[1595] AL="Congenital heart disease, mild intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.056-0.133)"
    AK,AO  entered values: AK=1592, AO=0.089
[1596] AL="Congenital heart disease, mild intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.056-0.133)"
    AK,AO  entered values: AK=1593, AO=0.089
[1597] AL="Congenital heart disease, moderate intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.098-0.199)"
    AK,AO  entered values: AK=1594, AO=0.144
[1598] AL="Congenital heart disease, moderate intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.098-0.199)"
    AK,AO  entered values: AK=1595, AO=0.144
[1599] AL="Congenital heart disease, profound intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.138-0.276)"
    AK,AO  entered values: AK=1596, AO=0.201
[1600] AL="Congenital heart disease, profound intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.138-0.276)"
    AK,AO  entered values: AK=1597, AO=0.201
[1601] AL="Congenital heart disease, severe intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.167-0.325)"
    AK,AO  entered values: AK=1598, AO=0.239
[1602] AL="Congenital heart disease, severe intellectual disability and controlled, medically managed heart failure due to critical malformations of great vessels, congenital valvular heart disease and patent ductus arteriosus" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.167-0.325)"
    AK,AO  entered values: AK=1599, AO=0.239
[1603] AL="Congenital heart disease without intellectual disability or heart failure due to other congenital cardiovascular anomalies" | AM="Congenital heart disease" | AN="(custom DW from MEPS)" | AP="(0.024-0.107)"
    AK,AO  entered values: AK=1600, AO=0.061
[1604] AL="Congenital heart disease and borderline intellectual disability without heart failure due to other congenital cardiovascular anomalies" | AM="Congenital heart disease and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1601, AO=0.011
[1605] AL="Congenital heart disease and mild intellectual disability without heart failure due to other congenital cardiovascular anomalies" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild" | AN="(combined DW)" | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1602, AO=0.043
[1606] AL="Congenital heart disease and moderate intellectual disability without heart failure due to other congenital cardiovascular anomalies" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate" | AN="(combined DW)" | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1603, AO=0.1
[1607] AL="Congenital heart disease and severe intellectual disability without heart failure due to other congenital cardiovascular anomalies" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe" | AN="(combined DW)" | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1604, AO=0.16
[1608] AL="Congenital heart disease and profound intellectual disability without heart failure due to other congenital cardiovascular anomalies" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound" | AN="(combined DW)" | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1605, AO=0.2
[1609] AL="Congenital heart disease without intellectual disability or heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease" | AN="(custom DW from MEPS)" | AP="(0.024-0.107)"
    AK,AO  entered values: AK=1606, AO=0.061
[1610] AL="Congenital heart disease and mild heart failure without intellectual disability due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and mild heart failure" | AN="(combined DW)" | AP="(0.026-0.062)"
    AK,AO  entered values: AK=1607, AO=0.041
[1611] AL="Congenital heart disease and moderate heart failure without intellectual disability due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and moderate heart failure" | AN="(combined DW)" | AP="(0.047-0.103)"
    AK,AO  entered values: AK=1608, AO=0.072
[1612] AL="Congenital heart disease and severe heart failure without intellectual disability due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and severe heart failure" | AN="(combined DW)" | AP="(0.122-0.251)"
    AK,AO  entered values: AK=1609, AO=0.179
[1613] AL="Congenital heart disease, boderline intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, borderline intellectual functioning, and mild heart failure" | AN="(combined DW)" | AP="(0.032-0.081)"
    AK,AO  entered values: AK=1610, AO=0.052
[1614] AL="Congenital heart disease, boderline intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, borderline intellectual functioning, and mild heart failure" | AN="(combined DW)" | AP="(0.032-0.081)"
    AK,AO  entered values: AK=1611, AO=0.052
[1615] AL="Congenital heart disease, borderline intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, borderline intellectual functioning, and moderate heart failure" | AN="(combined DW)" | AP="(0.053-0.12)"
    AK,AO  entered values: AK=1612, AO=0.082
[1616] AL="Congenital heart disease, borderline intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, borderline intellectual functioning, and moderate heart failure" | AN="(combined DW)" | AP="(0.053-0.12)"
    AK,AO  entered values: AK=1613, AO=0.082
[1617] AL="Congenital heart disease, borderline intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease,borderline intellectual functioning, and severe heart failure" | AN="(combined DW)" | AP="(0.13-0.258)"
    AK,AO  entered values: AK=1614, AO=0.188
[1618] AL="Congenital heart disease, borderline intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease,borderline intellectual functioning, and severe heart failure" | AN="(combined DW)" | AP="(0.13-0.258)"
    AK,AO  entered values: AK=1615, AO=0.188
[1619] AL="Congenital heart disease, mild intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, mild intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.052-0.121)"
    AK,AO  entered values: AK=1616, AO=0.082
[1620] AL="Congenital heart disease, mild intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, mild intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.052-0.121)"
    AK,AO  entered values: AK=1617, AO=0.082
[1621] AL="Congenital heart disease, mild intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, mild intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.072-0.161)"
    AK,AO  entered values: AK=1618, AO=0.111
[1622] AL="Congenital heart disease, mild intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, mild intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.072-0.161)"
    AK,AO  entered values: AK=1619, AO=0.111
[1623] AL="Congenital heart disease, mild intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, mild intellectual disability, and servere heart failure" | AN="(combined DW)" | AP="(0.148-0.291)"
    AK,AO  entered values: AK=1620, AO=0.214
[1624] AL="Congenital heart disease, mild intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, mild intellectual disability, and servere heart failure" | AN="(combined DW)" | AP="(0.148-0.291)"
    AK,AO  entered values: AK=1621, AO=0.214
[1625] AL="Congenital heart disease, moderate intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, moderate intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.093-0.191)"
    AK,AO  entered values: AK=1622, AO=0.137
[1626] AL="Congenital heart disease, moderate intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, moderate intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.093-0.191)"
    AK,AO  entered values: AK=1623, AO=0.137
[1627] AL="Congenital heart disease, moderate intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, moderate intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1624, AO=0.164
[1628] AL="Congenital heart disease, moderate intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, moderate intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1625, AO=0.164
[1629] AL="Congenital heart disease, moderate intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, moderate intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.182-0.352)"
    AK,AO  entered values: AK=1626, AO=0.261
[1630] AL="Congenital heart disease, moderate intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, moderate intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.182-0.352)"
    AK,AO  entered values: AK=1627, AO=0.261
[1631] AL="Congenital heart disease, severe intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, severe intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.134-0.269)"
    AK,AO  entered values: AK=1628, AO=0.195
[1632] AL="Congenital heart disease, severe intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, severe intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.134-0.269)"
    AK,AO  entered values: AK=1629, AO=0.195
[1633] AL="Congenital heart disease, severe intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, severe intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.151-0.302)"
    AK,AO  entered values: AK=1630, AO=0.22
[1634] AL="Congenital heart disease, severe intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, severe intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.151-0.302)"
    AK,AO  entered values: AK=1631, AO=0.22
[1635] AL="Congenital heart disease, severe intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, severe intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.22-0.419)"
    AK,AO  entered values: AK=1632, AO=0.31
[1636] AL="Congenital heart disease, severe intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, severe intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.22-0.419)"
    AK,AO  entered values: AK=1633, AO=0.31
[1637] AL="Congenital heart disease, profound intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, profound intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.162-0.317)"
    AK,AO  entered values: AK=1634, AO=0.233
[1638] AL="Congenital heart disease, profound intellectual disability and mild heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, profound intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.162-0.317)"
    AK,AO  entered values: AK=1635, AO=0.233
[1639] AL="Congenital heart disease, profound intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, profound intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.181-0.351)"
    AK,AO  entered values: AK=1636, AO=0.257
[1640] AL="Congenital heart disease, profound intellectual disability and moderate heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, profound intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.181-0.351)"
    AK,AO  entered values: AK=1637, AO=0.257
[1641] AL="Congenital heart disease, profound intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, profound intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.239-0.457)"
    AK,AO  entered values: AK=1638, AO=0.342
[1642] AL="Congenital heart disease, profound intellectual disability and severe heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease, profound intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.239-0.457)"
    AK,AO  entered values: AK=1639, AO=0.342
[1643] AL="Congenital heart disease and borderline intellectual disability without heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1640, AO=0.011
[1644] AL="Congenital heart disease and mild intellectual disability without heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild" | AN="(combined DW)" | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1641, AO=0.043
[1645] AL="Congenital heart disease and moderate intellectual disability without heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate" | AN="(combined DW)" | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1642, AO=0.1
[1646] AL="Congenital heart disease and severe intellectual disability without heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe" | AN="(combined DW)" | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1643, AO=0.16
[1647] AL="Congenital heart disease and profound intellectual disability without heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound" | AN="(combined DW)" | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1644, AO=0.2
[1648] AL="Congenital heart disease and controlled, medically managed heart failure without intellectual disability due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.031-0.072)"
    AK,AO  entered values: AK=1645, AO=0.049
[1649] AL="Congenital heart disease, boderline intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and borderline intellectual functioning and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.037-0.09)"
    AK,AO  entered values: AK=1646, AO=0.059
[1650] AL="Congenital heart disease, boderline intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and borderline intellectual functioning and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.037-0.09)"
    AK,AO  entered values: AK=1647, AO=0.059
[1651] AL="Congenital heart disease, mild intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.056-0.133)"
    AK,AO  entered values: AK=1648, AO=0.089
[1652] AL="Congenital heart disease, mild intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.056-0.133)"
    AK,AO  entered values: AK=1649, AO=0.089
[1653] AL="Congenital heart disease, moderate intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.098-0.199)"
    AK,AO  entered values: AK=1650, AO=0.144
[1654] AL="Congenital heart disease, moderate intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.098-0.199)"
    AK,AO  entered values: AK=1651, AO=0.144
[1655] AL="Congenital heart disease, profound intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.138-0.276)"
    AK,AO  entered values: AK=1652, AO=0.201
[1656] AL="Congenital heart disease, profound intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.138-0.276)"
    AK,AO  entered values: AK=1653, AO=0.201
[1657] AL="Congenital heart disease, severe intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.167-0.325)"
    AK,AO  entered values: AK=1654, AO=0.239
[1658] AL="Congenital heart disease, severe intellectual disability and controlled, medically managed heart failure due to severe congenital heart anomalies excluding single ventricle heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.167-0.325)"
    AK,AO  entered values: AK=1655, AO=0.239
[1659] AL="Congenital heart disease without intellectual disability or heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease" | AN="(custom DW from MEPS)" | AP="(0.024-0.107)"
    AK,AO  entered values: AK=1656, AO=0.061
[1660] AL="Congenital heart disease and mild heart failure without intellectual disability due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and mild heart failure" | AN="(combined DW)" | AP="(0.026-0.062)"
    AK,AO  entered values: AK=1657, AO=0.041
[1661] AL="Congenital heart disease and moderate heart failure without intellectual disability due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and moderate heart failure" | AN="(combined DW)" | AP="(0.047-0.103)"
    AK,AO  entered values: AK=1658, AO=0.072
[1662] AL="Congenital heart disease and severe heart failure without intellectual disability due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and severe heart failure" | AN="(combined DW)" | AP="(0.122-0.251)"
    AK,AO  entered values: AK=1659, AO=0.179
[1663] AL="Congenital heart disease, boderline intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, borderline intellectual functioning, and mild heart failure" | AN="(combined DW)" | AP="(0.032-0.081)"
    AK,AO  entered values: AK=1660, AO=0.052
[1664] AL="Congenital heart disease, boderline intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, borderline intellectual functioning, and mild heart failure" | AN="(combined DW)" | AP="(0.032-0.081)"
    AK,AO  entered values: AK=1661, AO=0.052
[1665] AL="Congenital heart disease, borderline intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, borderline intellectual functioning, and moderate heart failure" | AN="(combined DW)" | AP="(0.053-0.12)"
    AK,AO  entered values: AK=1662, AO=0.082
[1666] AL="Congenital heart disease, borderline intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, borderline intellectual functioning, and moderate heart failure" | AN="(combined DW)" | AP="(0.053-0.12)"
    AK,AO  entered values: AK=1663, AO=0.082
[1667] AL="Congenital heart disease, borderline intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease,borderline intellectual functioning, and severe heart failure" | AN="(combined DW)" | AP="(0.13-0.258)"
    AK,AO  entered values: AK=1664, AO=0.188
[1668] AL="Congenital heart disease, borderline intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease,borderline intellectual functioning, and severe heart failure" | AN="(combined DW)" | AP="(0.13-0.258)"
    AK,AO  entered values: AK=1665, AO=0.188
[1669] AL="Congenital heart disease, mild intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, mild intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.052-0.121)"
    AK,AO  entered values: AK=1666, AO=0.082
[1670] AL="Congenital heart disease, mild intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, mild intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.052-0.121)"
    AK,AO  entered values: AK=1667, AO=0.082
[1671] AL="Congenital heart disease, mild intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, mild intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.072-0.161)"
    AK,AO  entered values: AK=1668, AO=0.111
[1672] AL="Congenital heart disease, mild intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, mild intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.072-0.161)"
    AK,AO  entered values: AK=1669, AO=0.111
[1673] AL="Congenital heart disease, mild intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, mild intellectual disability, and servere heart failure" | AN="(combined DW)" | AP="(0.148-0.291)"
    AK,AO  entered values: AK=1670, AO=0.214
[1674] AL="Congenital heart disease, mild intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, mild intellectual disability, and servere heart failure" | AN="(combined DW)" | AP="(0.148-0.291)"
    AK,AO  entered values: AK=1671, AO=0.214
[1675] AL="Congenital heart disease, moderate intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, moderate intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.093-0.191)"
    AK,AO  entered values: AK=1672, AO=0.137
[1676] AL="Congenital heart disease, moderate intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, moderate intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.093-0.191)"
    AK,AO  entered values: AK=1673, AO=0.137
[1677] AL="Congenital heart disease, moderate intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, moderate intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1674, AO=0.164
[1678] AL="Congenital heart disease, moderate intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, moderate intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1675, AO=0.164
[1679] AL="Congenital heart disease, moderate intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, moderate intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.182-0.352)"
    AK,AO  entered values: AK=1676, AO=0.261
[1680] AL="Congenital heart disease, moderate intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, moderate intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.182-0.352)"
    AK,AO  entered values: AK=1677, AO=0.261
[1681] AL="Congenital heart disease, severe intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, severe intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.134-0.269)"
    AK,AO  entered values: AK=1678, AO=0.195
[1682] AL="Congenital heart disease, severe intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, severe intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.134-0.269)"
    AK,AO  entered values: AK=1679, AO=0.195
[1683] AL="Congenital heart disease, severe intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, severe intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.151-0.302)"
    AK,AO  entered values: AK=1680, AO=0.22
[1684] AL="Congenital heart disease, severe intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, severe intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.151-0.302)"
    AK,AO  entered values: AK=1681, AO=0.22
[1685] AL="Congenital heart disease, severe intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, severe intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.22-0.419)"
    AK,AO  entered values: AK=1682, AO=0.31
[1686] AL="Congenital heart disease, severe intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, severe intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.22-0.419)"
    AK,AO  entered values: AK=1683, AO=0.31
[1687] AL="Congenital heart disease, profound intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, profound intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.162-0.317)"
    AK,AO  entered values: AK=1684, AO=0.233
[1688] AL="Congenital heart disease, profound intellectual disability and mild heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, profound intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.162-0.317)"
    AK,AO  entered values: AK=1685, AO=0.233
[1689] AL="Congenital heart disease, profound intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, profound intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.181-0.351)"
    AK,AO  entered values: AK=1686, AO=0.257
[1690] AL="Congenital heart disease, profound intellectual disability and moderate heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, profound intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.181-0.351)"
    AK,AO  entered values: AK=1687, AO=0.257
[1691] AL="Congenital heart disease, profound intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, profound intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.239-0.457)"
    AK,AO  entered values: AK=1688, AO=0.342
[1692] AL="Congenital heart disease, profound intellectual disability and severe heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease, profound intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.239-0.457)"
    AK,AO  entered values: AK=1689, AO=0.342
[1693] AL="Congenital heart disease and borderline intellectual disability without heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1690, AO=0.011
[1694] AL="Congenital heart disease and mild intellectual disability without heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild" | AN="(combined DW)" | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1691, AO=0.043
[1695] AL="Congenital heart disease and moderate intellectual disability without heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate" | AN="(combined DW)" | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1692, AO=0.1
[1696] AL="Congenital heart disease and severe intellectual disability without heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe" | AN="(combined DW)" | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1693, AO=0.16
[1697] AL="Congenital heart disease and profound intellectual disability without heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound" | AN="(combined DW)" | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1694, AO=0.2
[1698] AL="Congenital heart disease and controlled, medically managed heart failure without intellectual disability due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.031-0.072)"
    AK,AO  entered values: AK=1695, AO=0.049
[1699] AL="Congenital heart disease, boderline intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and borderline intellectual functioning and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.037-0.09)"
    AK,AO  entered values: AK=1696, AO=0.059
[1700] AL="Congenital heart disease, boderline intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and borderline intellectual functioning and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.037-0.09)"
    AK,AO  entered values: AK=1697, AO=0.059
[1701] AL="Congenital heart disease, mild intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.056-0.133)"
    AK,AO  entered values: AK=1698, AO=0.089
[1702] AL="Congenital heart disease, mild intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.056-0.133)"
    AK,AO  entered values: AK=1699, AO=0.089
[1703] AL="Congenital heart disease, moderate intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.098-0.199)"
    AK,AO  entered values: AK=1700, AO=0.144
[1704] AL="Congenital heart disease, moderate intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.098-0.199)"
    AK,AO  entered values: AK=1701, AO=0.144
[1705] AL="Congenital heart disease, profound intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.138-0.276)"
    AK,AO  entered values: AK=1702, AO=0.201
[1706] AL="Congenital heart disease, profound intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.138-0.276)"
    AK,AO  entered values: AK=1703, AO=0.201
[1707] AL="Congenital heart disease, severe intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.167-0.325)"
    AK,AO  entered values: AK=1704, AO=0.239
[1708] AL="Congenital heart disease, severe intellectual disability and controlled, medically managed heart failure due to single ventricle and single ventricle pathway heart defects" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.167-0.325)"
    AK,AO  entered values: AK=1705, AO=0.239
[1709] AL="Congenital heart disease without heart failure or intellectual disability due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease" | AN="(custom DW from MEPS)" | AP="(0.024-0.107)"
    AK,AO  entered values: AK=1706, AO=0.061
[1710] AL="Asymptomatic ventricular septal defect and atrial septal defect" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1707, AO=0
[1711] AL="Congenital heart disease and mild heart failure without intellectual disability due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and mild heart failure" | AN="(combined DW)" | AP="(0.026-0.062)"
    AK,AO  entered values: AK=1708, AO=0.041
[1712] AL="Congenital heart disease and moderate heart failure without intellectual disability due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and moderate heart failure" | AN="(combined DW)" | AP="(0.047-0.103)"
    AK,AO  entered values: AK=1709, AO=0.072
[1713] AL="Congenital heart disease and severe heart without intellectual disability due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and severe heart failure" | AN="(combined DW)" | AP="(0.122-0.251)"
    AK,AO  entered values: AK=1710, AO=0.179
[1714] AL="Congenital heart disease, boderline intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, borderline intellectual functioning, and mild heart failure" | AN="(combined DW)" | AP="(0.032-0.081)"
    AK,AO  entered values: AK=1711, AO=0.052
[1715] AL="Congenital heart disease, boderline intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, borderline intellectual functioning, and mild heart failure" | AN="(combined DW)" | AP="(0.032-0.081)"
    AK,AO  entered values: AK=1712, AO=0.052
[1716] AL="Congenital heart disease, borderline intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, borderline intellectual functioning, and moderate heart failure" | AN="(combined DW)" | AP="(0.053-0.12)"
    AK,AO  entered values: AK=1713, AO=0.082
[1717] AL="Congenital heart disease, borderline intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, borderline intellectual functioning, and moderate heart failure" | AN="(combined DW)" | AP="(0.053-0.12)"
    AK,AO  entered values: AK=1714, AO=0.082
[1718] AL="Congenital heart disease, borderline intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease,borderline intellectual functioning, and severe heart failure" | AN="(combined DW)" | AP="(0.13-0.258)"
    AK,AO  entered values: AK=1715, AO=0.188
[1719] AL="Congenital heart disease, borderline intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease,borderline intellectual functioning, and severe heart failure" | AN="(combined DW)" | AP="(0.13-0.258)"
    AK,AO  entered values: AK=1716, AO=0.188
[1720] AL="Congenital heart disease, mild intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, mild intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.052-0.121)"
    AK,AO  entered values: AK=1717, AO=0.082
[1721] AL="Congenital heart disease, mild intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, mild intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.052-0.121)"
    AK,AO  entered values: AK=1718, AO=0.082
[1722] AL="Congenital heart disease, mild intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, mild intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.072-0.161)"
    AK,AO  entered values: AK=1719, AO=0.111
[1723] AL="Congenital heart disease, mild intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, mild intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.072-0.161)"
    AK,AO  entered values: AK=1720, AO=0.111
[1724] AL="Congenital heart disease, mild intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, mild intellectual disability, and servere heart failure" | AN="(combined DW)" | AP="(0.148-0.291)"
    AK,AO  entered values: AK=1721, AO=0.214
[1725] AL="Congenital heart disease, mild intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, mild intellectual disability, and servere heart failure" | AN="(combined DW)" | AP="(0.148-0.291)"
    AK,AO  entered values: AK=1722, AO=0.214
[1726] AL="Congenital heart disease, moderate intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, moderate intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.093-0.191)"
    AK,AO  entered values: AK=1723, AO=0.137
[1727] AL="Congenital heart disease, moderate intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, moderate intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.093-0.191)"
    AK,AO  entered values: AK=1724, AO=0.137
[1728] AL="Congenital heart disease, moderate intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, moderate intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1725, AO=0.164
[1729] AL="Congenital heart disease, moderate intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, moderate intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1726, AO=0.164
[1730] AL="Congenital heart disease, moderate intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, moderate intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.182-0.352)"
    AK,AO  entered values: AK=1727, AO=0.261
[1731] AL="Congenital heart disease, moderate intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, moderate intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.182-0.352)"
    AK,AO  entered values: AK=1728, AO=0.261
[1732] AL="Congenital heart disease, severe intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, severe intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.134-0.269)"
    AK,AO  entered values: AK=1729, AO=0.195
[1733] AL="Congenital heart disease, severe intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, severe intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.134-0.269)"
    AK,AO  entered values: AK=1730, AO=0.195
[1734] AL="Congenital heart disease, severe intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, severe intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.151-0.302)"
    AK,AO  entered values: AK=1731, AO=0.22
[1735] AL="Congenital heart disease, severe intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, severe intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.151-0.302)"
    AK,AO  entered values: AK=1732, AO=0.22
[1736] AL="Congenital heart disease, severe intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, severe intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.22-0.419)"
    AK,AO  entered values: AK=1733, AO=0.31
[1737] AL="Congenital heart disease, severe intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, severe intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.22-0.419)"
    AK,AO  entered values: AK=1734, AO=0.31
[1738] AL="Congenital heart disease, profound intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, profound intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.162-0.317)"
    AK,AO  entered values: AK=1735, AO=0.233
[1739] AL="Congenital heart disease, profound intellectual disability and mild heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, profound intellectual disability, and mild heart failure" | AN="(combined DW)" | AP="(0.162-0.317)"
    AK,AO  entered values: AK=1736, AO=0.233
[1740] AL="Congenital heart disease, profound intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, profound intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.181-0.351)"
    AK,AO  entered values: AK=1737, AO=0.257
[1741] AL="Congenital heart disease, profound intellectual disability and moderate heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, profound intellectual disability, and moderate heart failure" | AN="(combined DW)" | AP="(0.181-0.351)"
    AK,AO  entered values: AK=1738, AO=0.257
[1742] AL="Congenital heart disease, profound intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, profound intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.239-0.457)"
    AK,AO  entered values: AK=1739, AO=0.342
[1743] AL="Congenital heart disease, profound intellectual disability and severe heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease, profound intellectual disability, and severe heart failure" | AN="(combined DW)" | AP="(0.239-0.457)"
    AK,AO  entered values: AK=1740, AO=0.342
[1744] AL="Congenital heart disease and borderline intellectual disability without heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and borderline intellectual functioning" | AN="(combined DW)" | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1741, AO=0.011
[1745] AL="Congenital heart disease and mild intellectual disability without heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild" | AN="(combined DW)" | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1742, AO=0.043
[1746] AL="Congenital heart disease and moderate intellectual disability without heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate" | AN="(combined DW)" | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1743, AO=0.1
[1747] AL="Congenital heart disease and severe intellectual disability without heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe" | AN="(combined DW)" | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1744, AO=0.16
[1748] AL="Congenital heart disease and profound intellectual disability without heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound" | AN="(combined DW)" | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1745, AO=0.2
[1749] AL="Congenital heart disease and controlled, medically managed heart failure without intellectual disability due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.031-0.072)"
    AK,AO  entered values: AK=1746, AO=0.049
[1750] AL="Congenital heart disease, boderline intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and borderline intellectual functioning and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.037-0.09)"
    AK,AO  entered values: AK=1747, AO=0.059
[1751] AL="Congenital heart disease, boderline intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and borderline intellectual functioning and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.037-0.09)"
    AK,AO  entered values: AK=1748, AO=0.059
[1752] AL="Congenital heart disease, mild intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.056-0.133)"
    AK,AO  entered values: AK=1749, AO=0.089
[1753] AL="Congenital heart disease, mild intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, mild and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.056-0.133)"
    AK,AO  entered values: AK=1750, AO=0.089
[1754] AL="Congenital heart disease, moderate intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.098-0.199)"
    AK,AO  entered values: AK=1751, AO=0.144
[1755] AL="Congenital heart disease, moderate intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, moderate and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.098-0.199)"
    AK,AO  entered values: AK=1752, AO=0.144
[1756] AL="Congenital heart disease, profound intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.138-0.276)"
    AK,AO  entered values: AK=1753, AO=0.201
[1757] AL="Congenital heart disease, profound intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, severe and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.138-0.276)"
    AK,AO  entered values: AK=1754, AO=0.201
[1758] AL="Congenital heart disease, severe intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.167-0.325)"
    AK,AO  entered values: AK=1755, AO=0.239
[1759] AL="Congenital heart disease, severe intellectual disability and controlled, medically managed heart failure due to ventricular septal defect and atrial septal defect" | AM="Congenital heart disease and Intellectual disability / mental retardation, profound and generic uncomplicated disease: worry and daily medication" | AN="(combined DW)" | AP="(0.167-0.325)"
    AK,AO  entered values: AK=1756, AO=0.239
[1760] AL="Disfigurement level 1 due to orofacial clefts" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1757, AO=0.011
[1761] AL="Disfigurement level 2 due to orofacial clefts" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    AK,AO  entered values: AK=1758, AO=0.067
[1762] AL="Disfigurement level 2 and speech problems due to orofacial clefts" | AM="Speech problems with disfigurement level 2" | AN="(combined DW)" | AP="(0.076-0.164)"
    AK,AO  entered values: AK=1759, AO=0.115
[1763] AL="Mild dementia due to Down syndrome" | AM="Dementia, mild" | AN="has some trouble remembering recent events, and finds it hard to concentrate and make decisions and plans." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=1760, AO=0.069
[1764] AL="Moderate dementia due to Down syndrome" | AM="Dementia, moderate" | AN="has memory problems and confusion, feels disoriented, at times hears voices that are not real, and needs help with some daily activities." | AP="(0.252-0.508)"
    AK,AO  entered values: AK=1761, AO=0.377
[1765] AL="Severe dementia due to Down syndrome" | AM="Dementia, severe" | AN="has complete memory loss; no longer recognizes close family members; and requires help with all daily activities." | AP="(0.304-0.595)"
    AK,AO  entered values: AK=1762, AO=0.449
[1766] AL="Borderline intellectual disability due to Down syndrome" | AM="Borderline intellectual functioning" | AN="is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1763, AO=0.011
[1767] AL="Mild intellectual disability due to Down syndrome" | AM="Intellectual disability / mental retardation, mild" | AN="has low intelligence and is slow in learning at school. As an adult, the person can live independently, but often needs help to raise children and can only work at simple supervised jobs." | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1764, AO=0.043
[1768] AL="Moderate intellectual disability due to Down syndrome" | AM="Intellectual disability / mental retardation, moderate" | AN="has low intelligence, and is slow in learning to speak and to do even simple tasks. As an adult, the person requires a lot of support to live independently and raise children. The person can only work at the simplest supervised jobs." | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1765, AO=0.1
[1769] AL="Severe intellectual disability due to Down syndrome" | AM="Intellectual disability / mental retardation, severe" | AN="has very low intelligence and cannot speak more than a few words, needs constant supervision and help with most daily activities, and can do only the simplest tasks." | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1766, AO=0.16
[1770] AL="Profound intellectual disability due to Down syndrome" | AM="Intellectual disability / mental retardation, profound" | AN="has very low intelligence, has almost no language, and does not understand even the most basic requests or instructions. The person requires constant supervision and help for all activities." | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1767, AO=0.2
[1771] AL="Isolated congenital heart disease due to Down syndrome" | AM="Congenital heart disease" | AN="(custom DW from MEPS)" | AP="(0.024-0.107)"
    AK,AO  entered values: AK=1768, AO=0.061
[1772] AL="Asymptomatic Down syndrome" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1769, AO=0
[1773] AL="Borderline intellectual disability with congenital heart disease due to Down syndrome" | AM="Borderline intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1770, AO=0.011
[1774] AL="Mild intellectual disability with congenital heart disease due to Down syndrome" | AM="Mild intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1771, AO=0.043
[1775] AL="Moderate intellectual disability with congenital heart disease due to Down syndrome" | AM="Moderate intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1772, AO=0.1
[1776] AL="Severe intellectual disability with congenital heart disease due to Down syndrome" | AM="Severe intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1773, AO=0.16
[1777] AL="Profound intellectual disability with congenital heart disease due to Down syndrome" | AM="Profound intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1774, AO=0.2
[1778] AL="Congenital heart disease and mild dementia due to Down syndrome" | AM="Congenital heart disease and mild dementia" | AN="(combined DW)" | AP="(0.046-0.099)"
    AK,AO  entered values: AK=1775, AO=0.069
[1779] AL="Congenital heart disease and moderate dementia due to Down syndrome" | AM="Congenital heart disease and moderate dementia" | AN="(combined DW)" | AP="(0.252-0.508)"
    AK,AO  entered values: AK=1776, AO=0.377
[1780] AL="Congenital heart disease and severe dementia due to Down syndrome" | AM="Congenital heart disease and severe dementia" | AN="(combined DW)" | AP="(0.304-0.595)"
    AK,AO  entered values: AK=1777, AO=0.449
[1781] AL="Borderline intellectual disability, mild dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, mild dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.051-0.115)"
    AK,AO  entered values: AK=1778, AO=0.079
[1782] AL="Mild intellectual disability, mild dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, mild dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.071-0.159)"
    AK,AO  entered values: AK=1779, AO=0.109
[1783] AL="Moderate intellectual disability, mild dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, mild dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.11-0.222)"
    AK,AO  entered values: AK=1780, AO=0.162
[1784] AL="Severe intellectual disability, mild dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, mild dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.149-0.299)"
    AK,AO  entered values: AK=1781, AO=0.218
[1785] AL="Profound intellectual disability, mild dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, mild dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.178-0.346)"
    AK,AO  entered values: AK=1782, AO=0.255
[1786] AL="Borderline intellectual disability, moderate dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, moderate dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.262-0.517)"
    AK,AO  entered values: AK=1783, AO=0.384
[1787] AL="Mild intellectual disability, moderate dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, moderate dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.281-0.536)"
    AK,AO  entered values: AK=1784, AO=0.403
[1788] AL="Moderate intellectual disability, moderate dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, moderate dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.311-0.576)"
    AK,AO  entered values: AK=1785, AO=0.438
[1789] AL="Severe intellectual disability, moderate dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, moderate dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.34-0.614)"
    AK,AO  entered values: AK=1786, AO=0.475
[1790] AL="Profound intellectual disability, moderate dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, moderate dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.358-0.645)"
    AK,AO  entered values: AK=1787, AO=0.499
[1791] AL="Borderline intellectual disability, severe dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, severe dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.316-0.597)"
    AK,AO  entered values: AK=1788, AO=0.455
[1792] AL="Mild intellectual disability, severe dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, severe dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.332-0.615)"
    AK,AO  entered values: AK=1789, AO=0.472
[1793] AL="Moderate intellectual disability, severe dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, severe dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.355-0.646)"
    AK,AO  entered values: AK=1790, AO=0.503
[1794] AL="Severe intellectual disability, severe dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, severe dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.384-0.681)"
    AK,AO  entered values: AK=1791, AO=0.535
[1795] AL="Profound intellectual disability, severe dementia, and congenital heart disease due to Down syndrome" | AM="Congenital heart disease, severe dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.401-0.703)"
    AK,AO  entered values: AK=1792, AO=0.557
[1796] AL="Borderline intellectual disability and mild dementia due to Down syndrome" | AM="Mild dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.051-0.115)"
    AK,AO  entered values: AK=1793, AO=0.079
[1797] AL="Mild intellectual disability and mild dementia due to Down syndrome" | AM="Mild dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.071-0.159)"
    AK,AO  entered values: AK=1794, AO=0.109
[1798] AL="Moderate intellectual disability and mild dementia due to Down syndrome" | AM="Mild dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.11-0.222)"
    AK,AO  entered values: AK=1795, AO=0.162
[1799] AL="Severe intellectual disability and mild dementia due to Down syndrome" | AM="Mild dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.149-0.299)"
    AK,AO  entered values: AK=1796, AO=0.218
[1800] AL="Profound intellectual disability and mild dementia due to Down syndrome" | AM="Mild dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.178-0.346)"
    AK,AO  entered values: AK=1797, AO=0.255
[1801] AL="Borderline intellectual disability and moderate dementia due to Down syndrome" | AM="Moderate dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.262-0.517)"
    AK,AO  entered values: AK=1798, AO=0.384
[1802] AL="Mild intellectual disability and moderate dementia due to Down syndrome" | AM="Moderate dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.281-0.536)"
    AK,AO  entered values: AK=1799, AO=0.403
[1803] AL="Moderate intellectual disability and moderate dementia due to Down syndrome" | AM="Moderate dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.311-0.576)"
    AK,AO  entered values: AK=1800, AO=0.438
[1804] AL="Severe intellectual disability and moderate dementia due to Down syndrome" | AM="Moderate dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.34-0.614)"
    AK,AO  entered values: AK=1801, AO=0.475
[1805] AL="Profound intellectual disability and moderate dementia due to Down syndrome" | AM="Moderate dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.358-0.645)"
    AK,AO  entered values: AK=1802, AO=0.499
[1806] AL="Borderline intellectual disability and severe dementia due to Down syndrome" | AM="Severe dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.316-0.597)"
    AK,AO  entered values: AK=1803, AO=0.455
[1807] AL="Mild intellectual disability and severe dementia due to Down syndrome" | AM="Severe dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.332-0.615)"
    AK,AO  entered values: AK=1804, AO=0.472
[1808] AL="Moderate intellectual disability and severe dementia due to Down syndrome" | AM="Severe dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.355-0.646)"
    AK,AO  entered values: AK=1805, AO=0.503
[1809] AL="Severe intellectual disability and severe dementia due to Down syndrome" | AM="Severe dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.384-0.681)"
    AK,AO  entered values: AK=1806, AO=0.535
[1810] AL="Profound intellectual disability and severe dementia due to Down syndrome" | AM="Severe dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.401-0.703)"
    AK,AO  entered values: AK=1807, AO=0.557
[1811] AL="Primary infertility due to Turner syndrome" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    AK,AO  entered values: AK=1808, AO=0.008
[1812] AL="Congenital heart disease due to Turner syndrome" | AM="Congenital heart disease" | AN="(custom DW from MEPS)" | AP="(0.024-0.107)"
    AK,AO  entered values: AK=1809, AO=0.061
[1813] AL="Congenital heart disease with infertility due to Turner syndrome" | AM="Congenital heart disease with primary infertility" | AN="(combined DW)" | AP="(0.031-0.114)"
    AK,AO  entered values: AK=1810, AO=0.068
[1814] AL="Asymptomatic Turner syndrome" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1811, AO=0
[1815] AL="Primary infertility due to Klinefelter syndrome" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    AK,AO  entered values: AK=1812, AO=0.008
[1816] AL="Borderline intellectual disability due to Klinefelter syndrome" | AM="Borderline intellectual functioning" | AN="is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1813, AO=0.011
[1817] AL="Mild intellectual disability due to Klinefelter syndrome" | AM="Intellectual disability / mental retardation, mild" | AN="has low intelligence and is slow in learning at school. As an adult, the person can live independently, but often needs help to raise children and can only work at simple supervised jobs." | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1814, AO=0.043
[1818] AL="Mild intellectual disability with infertility due to Klinefelter syndrome" | AM="Mild intellectual disability with primary infertility" | AN="(combined DW)" | AP="(0.03-0.078)"
    AK,AO  entered values: AK=1815, AO=0.05
[1819] AL="Mild intellectual disability with infertility due to Klinefelter syndrome" | AM="Mild intellectual disability with primary infertility" | AN="(combined DW)" | AP="(0.03-0.078)"
    AK,AO  entered values: AK=1816, AO=0.05
[1820] AL="Borderline intellectual disability with infertility due to Klinefelter syndrome" | AM="Borderline intellectual disability with primary infertility" | AN="(combined DW)" | AP="(0.009-0.034)"
    AK,AO  entered values: AK=1817, AO=0.018
[1821] AL="Borderline intellectual disability with infertility due to Klinefelter syndrome" | AM="Borderline intellectual disability with primary infertility" | AN="(combined DW)" | AP="(0.009-0.034)"
    AK,AO  entered values: AK=1818, AO=0.018
[1822] AL="Asymptomatic Klinefelter syndrome" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1819, AO=0
[1823] AL="Mild dementia due to other chromosomal abnormalities" | AM="Dementia, mild" | AN="has some trouble remembering recent events, and finds it hard to concentrate and make decisions and plans." | AP="(0.046-0.099)"
    AK,AO  entered values: AK=1820, AO=0.069
[1824] AL="Moderate dementia due to other chromosomal abnormalities" | AM="Dementia, moderate" | AN="has memory problems and confusion, feels disoriented, at times hears voices that are not real, and needs help with some daily activities." | AP="(0.252-0.508)"
    AK,AO  entered values: AK=1821, AO=0.377
[1825] AL="Severe dementia due to other chromosomal abnormalities" | AM="Dementia, severe" | AN="has complete memory loss; no longer recognizes close family members; and requires help with all daily activities." | AP="(0.304-0.595)"
    AK,AO  entered values: AK=1822, AO=0.449
[1826] AL="Borderline intellectual disability due to other chromosomal abnormalities" | AM="Borderline intellectual functioning" | AN="is slow in learning at school. As an adult, the person has some difficulty doing complex or unfamiliar tasks but otherwise functions independently." | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1823, AO=0.011
[1827] AL="Mild intellectual disability due to other chromosomal abnormalities" | AM="Intellectual disability / mental retardation, mild" | AN="has low intelligence and is slow in learning at school. As an adult, the person can live independently, but often needs help to raise children and can only work at simple supervised jobs." | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1824, AO=0.043
[1828] AL="Moderate intellectual disability due to other chromosomal abnormalities" | AM="Intellectual disability / mental retardation, moderate" | AN="has low intelligence, and is slow in learning to speak and to do even simple tasks. As an adult, the person requires a lot of support to live independently and raise children. The person can only work at the simplest supervised jobs." | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1825, AO=0.1
[1829] AL="Severe intellectual disability due to other chromosomal abnormalities" | AM="Intellectual disability / mental retardation, severe" | AN="has very low intelligence and cannot speak more than a few words, needs constant supervision and help with most daily activities, and can do only the simplest tasks." | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1826, AO=0.16
[1830] AL="Profound intellectual disability due to other chromosomal abnormalities" | AM="Intellectual disability / mental retardation, profound" | AN="has very low intelligence, has almost no language, and does not understand even the most basic requests or instructions. The person requires constant supervision and help for all activities." | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1827, AO=0.2
[1831] AL="Severe motor and cognitive impairment due to Edward Syndrome or Patau Syndrome" | AM="Motor plus cognitive impairments, severe" | AN="cannot move around without help, and cannot lift or hold objects, get dressed or sit upright. The person also has very low intelligence, speaks few words, and needs constant supervision and help with all daily activities." | AP="(0.374-0.702)"
    AK,AO  entered values: AK=1828, AO=0.542
[1832] AL="Isolated congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease" | AN="(custom DW from MEPS)" | AP="(0.024-0.107)"
    AK,AO  entered values: AK=1829, AO=0.061
[1833] AL="Asymptomatic other chromosomal abnormalities" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1830, AO=0
[1834] AL="Borderline intellectual disability with congenital heart disease due to other chromosomal abnormalities" | AM="Borderline intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.005-0.02)"
    AK,AO  entered values: AK=1831, AO=0.011
[1835] AL="Mild intellectual disability with congenital heart disease due to other chromosomal abnormalities" | AM="Mild intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1832, AO=0.043
[1836] AL="Moderate intellectual disability with congenital heart disease due to other chromosomal abnormalities" | AM="Moderate intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.066-0.142)"
    AK,AO  entered values: AK=1833, AO=0.1
[1837] AL="Severe intellectual disability with congenital heart disease due to other chromosomal abnormalities" | AM="Severe intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.107-0.226)"
    AK,AO  entered values: AK=1834, AO=0.16
[1838] AL="Profound intellectual disability with congenital heart disease due to other chromosomal abnormalities" | AM="Profound intellectual disability with congenital heart disease" | AN="(combined DW)" | AP="(0.133-0.283)"
    AK,AO  entered values: AK=1835, AO=0.2
[1839] AL="Congenital heart disease and mild dementia due to other chromosomal abnormalities" | AM="Congenital heart disease and mild dementia" | AN="(combined DW)" | AP="(0.046-0.099)"
    AK,AO  entered values: AK=1836, AO=0.069
[1840] AL="Congenital heart disease and moderate dementia due to other chromosomal abnormalities" | AM="Congenital heart disease and moderate dementia" | AN="(combined DW)" | AP="(0.252-0.508)"
    AK,AO  entered values: AK=1837, AO=0.377
[1841] AL="Congenital heart disease and severe dementia due to other chromosomal abnormalities" | AM="Congenital heart disease and severe dementia" | AN="(combined DW)" | AP="(0.304-0.595)"
    AK,AO  entered values: AK=1838, AO=0.449
[1842] AL="Borderline intellectual disability, mild dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, mild dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.051-0.115)"
    AK,AO  entered values: AK=1839, AO=0.079
[1843] AL="Mild intellectual disability, mild dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, mild dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.071-0.159)"
    AK,AO  entered values: AK=1840, AO=0.109
[1844] AL="Moderate intellectual disability, mild dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, mild dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.11-0.222)"
    AK,AO  entered values: AK=1841, AO=0.162
[1845] AL="Severe intellectual disability, mild dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, mild dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.149-0.299)"
    AK,AO  entered values: AK=1842, AO=0.218
[1846] AL="Profound intellectual disability, mild dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, mild dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.178-0.346)"
    AK,AO  entered values: AK=1843, AO=0.255
[1847] AL="Borderline intellectual disability, moderate dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, moderate dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.262-0.517)"
    AK,AO  entered values: AK=1844, AO=0.384
[1848] AL="Mild intellectual disability, moderate dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, moderate dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.281-0.536)"
    AK,AO  entered values: AK=1845, AO=0.403
[1849] AL="Moderate intellectual disability, moderate dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, moderate dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.311-0.576)"
    AK,AO  entered values: AK=1846, AO=0.438
[1850] AL="Severe intellectual disability, moderate dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, moderate dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.34-0.614)"
    AK,AO  entered values: AK=1847, AO=0.475
[1851] AL="Profound intellectual disability, moderate dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, moderate dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.358-0.645)"
    AK,AO  entered values: AK=1848, AO=0.499
[1852] AL="Borderline intellectual disability, severe dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, severe dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.316-0.597)"
    AK,AO  entered values: AK=1849, AO=0.455
[1853] AL="Mild intellectual disability, severe dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, severe dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.332-0.615)"
    AK,AO  entered values: AK=1850, AO=0.472
[1854] AL="Moderate intellectual disability, severe dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, severe dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.355-0.646)"
    AK,AO  entered values: AK=1851, AO=0.503
[1855] AL="Severe intellectual disability, severe dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, severe dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.384-0.681)"
    AK,AO  entered values: AK=1852, AO=0.535
[1856] AL="Profound intellectual disability, severe dementia, and congenital heart disease due to other chromosomal abnormalities" | AM="Congenital heart disease, severe dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.401-0.703)"
    AK,AO  entered values: AK=1853, AO=0.557
[1857] AL="Borderline intellectual disability and mild dementia due to other chromosomal abnormalities" | AM="Mild dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.051-0.115)"
    AK,AO  entered values: AK=1854, AO=0.079
[1858] AL="Mild intellectual disability and mild dementia due to other chromosomal abnormalities" | AM="Mild dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.071-0.159)"
    AK,AO  entered values: AK=1855, AO=0.109
[1859] AL="Moderate intellectual disability and mild dementia due to other chromosomal abnormalities" | AM="Mild dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.11-0.222)"
    AK,AO  entered values: AK=1856, AO=0.162
[1860] AL="Severe intellectual disability and mild dementia due to other chromosomal abnormalities" | AM="Mild dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.149-0.299)"
    AK,AO  entered values: AK=1857, AO=0.218
[1861] AL="Profound intellectual disability and mild dementia due to other chromosomal abnormalities" | AM="Mild dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.178-0.346)"
    AK,AO  entered values: AK=1858, AO=0.255
[1862] AL="Borderline intellectual disability and moderate dementia due to other chromosomal abnormalities" | AM="Moderate dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.262-0.517)"
    AK,AO  entered values: AK=1859, AO=0.384
[1863] AL="Mild intellectual disability and moderate dementia due to other chromosomal abnormalities" | AM="Moderate dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.281-0.536)"
    AK,AO  entered values: AK=1860, AO=0.403
[1864] AL="Moderate intellectual disability and moderate dementia due to other chromosomal abnormalities" | AM="Moderate dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.311-0.576)"
    AK,AO  entered values: AK=1861, AO=0.438
[1865] AL="Severe intellectual disability and moderate dementia due to other chromosomal abnormalities" | AM="Moderate dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.34-0.614)"
    AK,AO  entered values: AK=1862, AO=0.475
[1866] AL="Profound intellectual disability and moderate dementia due to other chromosomal abnormalities" | AM="Moderate dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.358-0.645)"
    AK,AO  entered values: AK=1863, AO=0.499
[1867] AL="Borderline intellectual disability and severe dementia due to other chromosomal abnormalities" | AM="Severe dementia, borderline intellectual disability" | AN="(combined DW)" | AP="(0.316-0.597)"
    AK,AO  entered values: AK=1864, AO=0.455
[1868] AL="Mild intellectual disability and severe dementia due to other chromosomal abnormalities" | AM="Severe dementia, mild intellectual disability" | AN="(combined DW)" | AP="(0.332-0.615)"
    AK,AO  entered values: AK=1865, AO=0.472
[1869] AL="Moderate intellectual disability and severe dementia due to other chromosomal abnormalities" | AM="Severe dementia, moderate intellectual disability" | AN="(combined DW)" | AP="(0.355-0.646)"
    AK,AO  entered values: AK=1866, AO=0.503
[1870] AL="Severe intellectual disability and severe dementia due to other chromosomal abnormalities" | AM="Severe dementia, severe intellectual disability" | AN="(combined DW)" | AP="(0.384-0.681)"
    AK,AO  entered values: AK=1867, AO=0.535
[1871] AL="Profound intellectual disability and severe dementia due to other chromosomal abnormalities" | AM="Severe dementia, profound intellectual disability" | AN="(combined DW)" | AP="(0.401-0.703)"
    AK,AO  entered values: AK=1868, AO=0.557
[1872] AL="Severe motor and cognitive impairment with congenital heart disease due to Edward Syndrome or Patau Syndrome" | AM="Severe motor plus cognitive impairments and congenital heart disease" | AN="(combined DW)" | AP="(0.374-0.702)"
    AK,AO  entered values: AK=1869, AO=0.542
[1873] AL="Disfigurement level 1 due to polydactyly and syndactyly" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1870, AO=0.011
[1874] AL="Disfigurement level 2 due to congenital limb deficiency" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    AK,AO  entered values: AK=1871, AO=0.067
[1875] AL="Disfigurement level 2 with pain due to congenital limb deficiency" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    AK,AO  entered values: AK=1872, AO=0.188
[1876] AL="Disfigurement level 2 and mild motor impairment due to congenital limb deficiency" | AM="Level 2 disfigurement with mild motor impairment" | AN="(combined DW)" | AP="(0.051-0.112)"
    AK,AO  entered values: AK=1873, AO=0.076
[1877] AL="Disfigurement level 2 and moderate motor impairment due to congenital limb deficiency" | AM="Level 2 disfigurement with moderate motor impairment" | AN="(combined DW)" | AP="(0.083-0.175)"
    AK,AO  entered values: AK=1874, AO=0.124
[1878] AL="Disfigurement level 2 with pain and mild motor impairment due to congenital limb deficiency" | AM="Level 2 disfigurement with itch/pain and mild motor impairment" | AN="(combined DW)" | AP="(0.132-0.275)"
    AK,AO  entered values: AK=1875, AO=0.196
[1879] AL="Disfigurement level 2 with pain and moderate motor impairment due to congenital limb deficiency" | AM="Level 2 disfigurement with itch/pain and moderate motor impairment" | AN="(combined DW)" | AP="(0.163-0.324)"
    AK,AO  entered values: AK=1876, AO=0.237
[1880] AL="Disfigurement level 2 due to other congenital musculoskeletal anomalies" | AM="Disfigurement, level 2" | AN="has a visible physical deformity that causes others to stare and comment. As a result, the person is worried and has trouble sleeping and concentrating." | AP="(0.044-0.096)"
    AK,AO  entered values: AK=1877, AO=0.067
[1881] AL="Disfigurement level 2 with pain due to other congenital musculoskeletal anomalies" | AM="Disfigurement, level 2, with itch/pain" | AN="has a visible physical deformity that is sore and itchy. Other people stare and comment, which causes the person to worry. The person has trouble sleeping and concentrating." | AP="(0.125-0.267)"
    AK,AO  entered values: AK=1878, AO=0.188
[1882] AL="Disfigurement level 2 and mild motor impairment due to other congenital musculoskeletal anomalies" | AM="Level 2 disfigurement with mild motor impairment" | AN="(combined DW)" | AP="(0.051-0.112)"
    AK,AO  entered values: AK=1879, AO=0.076
[1883] AL="Disfigurement level 2 and moderate motor impairment due to other congenital musculoskeletal anomalies" | AM="Level 2 disfigurement with moderate motor impairment" | AN="(combined DW)" | AP="(0.083-0.175)"
    AK,AO  entered values: AK=1880, AO=0.124
[1884] AL="Disfigurement level 2 with pain and mild motor impairment due to other congenital musculoskeletal anomalies" | AM="Level 2 disfigurement with itch/pain and mild motor impairment" | AN="(combined DW)" | AP="(0.132-0.275)"
    AK,AO  entered values: AK=1881, AO=0.196
[1885] AL="Disfigurement level 2 with pain and moderate motor impairment due to other congenital musculoskeletal anomalies" | AM="Level 2 disfigurement with itch/pain and moderate motor impairment" | AN="(combined DW)" | AP="(0.163-0.324)"
    AK,AO  entered values: AK=1882, AO=0.237
[1886] AL="Incontinence due to congenital anomalies of the urinary tract" | AM="Urinary incontinence" | AN="cannot control urinating." | AP="(0.094-0.198)"
    AK,AO  entered values: AK=1883, AO=0.139
[1887] AL="Impotence due to congenital genital anomalies" | AM="Impotence" | AN="has difficulty in obtaining or maintaining an erection." | AP="(0.009-0.03)"
    AK,AO  entered values: AK=1884, AO=0.017
[1888] AL="Impotence due to congenital anomalies of the urinary tract" | AM="Impotence" | AN="has difficulty in obtaining or maintaining an erection." | AP="(0.009-0.03)"
    AK,AO  entered values: AK=1885, AO=0.017
[1889] AL="Primary infertility due to congenital genital anomalies" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    AK,AO  entered values: AK=1886, AO=0.008
[1890] AL="Recurrent urinary tract infections or other abdominal issues due to congenital genital anomalies" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1887, AO=0.011
[1891] AL="Recurrent urinary tract infections or other abdominal issues due to congenital anomalies of the urinary tract" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1888, AO=0.011
[1892] AL="Atypical genitalia due to congenital genital anomalies" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1889, AO=0.011
[1893] AL="Atypical genitalia due to congenital anomalies of the urinary tract" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1890, AO=0.011
[1894] AL="Asymptomatic congenital genital anomalies" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1891, AO=0
[1895] AL="Asymptomatic congenital anomalies of the urinary tract" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1892, AO=0
[1896] AL="Atypical genitalia and primary infertility due to congenital genital anomalies" | AM="Disfigurement level 1 and primary infertility" | AN="(combined DW)" | AP="(0.009-0.035)"
    AK,AO  entered values: AK=1893, AO=0.018
[1897] AL="Primary infertility and recurrent urinary tract infections or other abdominal issues due to congenital genital anomalies" | AM="Mild abdominal pain and primary infertility" | AN="(combined DW)" | AP="(0.009-0.036)"
    AK,AO  entered values: AK=1894, AO=0.018
[1898] AL="Atypical genitalia, infertility, impotence, and recurrent urinary tract infections or other abdominal issues and impotence due to congenital genital anomalies" | AM="Mild abdominopelvic problem, primary infertility, impotence, and level 1 disfigurement" | AN="(combined DW)" | AP="(0.023-0.083)"
    AK,AO  entered values: AK=1895, AO=0.046
[1899] AL="Infertility, impotence, and recurrent urinary tract infections or other abdominal issues and impotence due to congenital genital anomalies" | AM="Mild abdominopelvic problem, primary infertility, and impotence" | AN="(combined DW)" | AP="(0.018-0.064)"
    AK,AO  entered values: AK=1896, AO=0.035
[1900] AL="Impotence and recurrent urinary tract infections or other abdominal issues due to congenital genital anomalies" | AM="Mild abdominopelvic problem and impotence" | AN="(combined DW)" | AP="(0.014-0.05)"
    AK,AO  entered values: AK=1897, AO=0.028
[1901] AL="Impotence and recurrent urinary tract infections or other abdominal issues due to congenital anomalies of the urinary tract" | AM="Mild abdominopelvic problem and impotence" | AN="(combined DW)" | AP="(0.014-0.05)"
    AK,AO  entered values: AK=1898, AO=0.028
[1902] AL="Atypical genitalia, recurrent urinary tract infections or other abdominal issues and infertility due to congenital genital anomalies" | AM="Mild abdominopelvic problem, level 1 disfigurement and primary infertility" | AN="(combined DW)" | AP="(0.014-0.055)"
    AK,AO  entered values: AK=1899, AO=0.029
[1903] AL="Atypical genitalia, infertility and impotence due to congenital genital anomalies" | AM="Mild abdominopelvic problem, level 1 disfigurement and primary infertility" | AN="(combined DW)" | AP="(0.014-0.055)"
    AK,AO  entered values: AK=1900, AO=0.029
[1904] AL="Atypical genitalia and impotence due to congenital genital anomalies" | AM="Level 1 disfigurement and impotence" | AN="(combined DW)" | AP="(0.014-0.05)"
    AK,AO  entered values: AK=1901, AO=0.028
[1905] AL="Atypical genitalia and impotence due to congenital anomalies of the urinary tract" | AM="Level 1 disfigurement and impotence" | AN="(combined DW)" | AP="(0.014-0.05)"
    AK,AO  entered values: AK=1902, AO=0.028
[1906] AL="Atypical genitalia, recurrent urinary tract infections or other abdominal issues and impotence due to congenital genital anomalies" | AM="Mild abdominopelvic problem, level 1 disfigurement and impotence" | AN="(combined DW)" | AP="(0.02-0.07)"
    AK,AO  entered values: AK=1903, AO=0.039
[1907] AL="Atypical genitalia, recurrent urinary tract infections or other abdominal issues and impotence due to congenital anomalies of the urinary tract" | AM="Mild abdominopelvic problem, level 1 disfigurement and impotence" | AN="(combined DW)" | AP="(0.02-0.07)"
    AK,AO  entered values: AK=1904, AO=0.039
[1908] AL="Infertility and impotence due to congenital genital anomalies" | AM="Primary infertility and impotence" | AN="(combined DW)" | AP="(0.012-0.045)"
    AK,AO  entered values: AK=1905, AO=0.025
[1909] AL="Atypical genital and recurrent urinary tract infections and other abdominal issues due to congenital genital anomalies" | AM="Mild abdominopelvic problem and level 1 disfigurement" | AN="(combined DW)" | AP="(0.011-0.041)"
    AK,AO  entered values: AK=1906, AO=0.022
[1910] AL="Atypical genital and recurrent urinary tract infections and other abdominal issues due to congenital anomalies of the urinary tract" | AM="Mild abdominopelvic problem and level 1 disfigurement" | AN="(combined DW)" | AP="(0.011-0.041)"
    AK,AO  entered values: AK=1907, AO=0.022
[1911] AL="Atypical genitalia and incontinence due to congenital anomalies of the urinary tract" | AM="Mild abdominopelvic problem and level 1 disfigurement" | AN="(combined DW)" | AP="(0.011-0.041)"
    AK,AO  entered values: AK=1908, AO=0.022
[1912] AL="Incontinence and recurrent urinary tract infections or other abdominal issues due to congenital anomalies of the urinary tract" | AM="Level 1 disfigurement and urinary incontinence" | AN="(combined DW)" | AP="(0.101-0.206)"
    AK,AO  entered values: AK=1909, AO=0.149
[1913] AL="Incontinence and impotence due to congenital anomalies of the urinary tract" | AM="urinary incontinence and impotence" | AN="(combined DW)" | AP="(0.105-0.214)"
    AK,AO  entered values: AK=1910, AO=0.154
[1914] AL="Atypical genitalia, recurrent urinary tract infections or other abdominal issues and incontinence due to congenital anomalies of the urinary tract" | AM="Mild abdominopelvic problem, urinary incontinence, and level 1 disfigurement" | AN="(combined DW)" | AP="(0.108-0.218)"
    AK,AO  entered values: AK=1911, AO=0.158
[1915] AL="Atypical genitalia, incontinence and impotence due to congenital anomalies of the urinary tract" | AM="Mild abdominopelvic problem, urinary incontinence, and level 1 disfigurement" | AN="(combined DW)" | AP="(0.108-0.218)"
    AK,AO  entered values: AK=1912, AO=0.158
[1916] AL="Incontinence, impotence, and recurrent urinary tract infections or other abdominal issues and impotence due to congenital anomalies of the urinary tract" | AM="Mild abdominopelvic problem, urinary incontinence, and impotence" | AN="(combined DW)" | AP="(0.112-0.225)"
    AK,AO  entered values: AK=1913, AO=0.163
[1917] AL="Atypical genitalia, incontinence, impotence, and recurrent urinary tract infections or other abdominal issues and impotence due to congenital anomalies of the urinary tract" | AM="Mild abdominopelvic problem, urinary incontinence, impotence, and level 1 disfigurement" | AN="(combined DW)" | AP="(0.118-0.239)"
    AK,AO  entered values: AK=1914, AO=0.172
[1918] AL="Mild chronic respiratory problems and breathlessness due to congenital diaphragmatic hernia" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=1915, AO=0.019
[1919] AL="Developmental delay or mild intellectual disability due to congenital diaphragmatic hernia" | AM="Intellectual disability / mental retardation, mild" | AN="has low intelligence and is slow in learning at school. As an adult, the person can live independently, but often needs help to raise children and can only work at simple supervised jobs." | AP="(0.026-0.064)"
    AK,AO  entered values: AK=1916, AO=0.043
[1920] AL="Chronic abdominal pain due to congenital diaphragmatic hernia" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1917, AO=0.011
[1921] AL="Disfigurement due to congenital diaphragmatic hernia" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1918, AO=0.011
[1922] AL="Asymptomatic congenital diaphragmatic hernia" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1919, AO=0
[1923] AL="Chronic abdominal pain and disfigurement due to congenital diaphragmatic hernia" | AM="Level 1 disfigurement with itch/pain and mild abdominopelvic problem" | AN="(combined DW)" | AP="(0.02-0.062)"
    AK,AO  entered values: AK=1920, AO=0.037
[1924] AL="Chronic abdominal pain and mild chronic respiratory problems due to congenital diaphragmatic hernia" | AM="Mild abdominopelvic problem and mild COPD and other chronic respiratory problems" | AN="(combined DW)" | AP="(0.016-0.053)"
    AK,AO  entered values: AK=1921, AO=0.03
[1925] AL="Chronic abdominal pain and developmental delay due to congenital diaphragmatic hernia" | AM="Mild abdominopelvic problem and mild intellectual disability" | AN="(combined DW)" | AP="(0.032-0.083)"
    AK,AO  entered values: AK=1922, AO=0.053
[1926] AL="Disfigurement and mild chronic respiratory problems due to congenital diaphragmatic hernia" | AM="Level 1 disfigurement with itch/pain and mild COPD and other chronic respiratory problems" | AN="(combined DW)" | AP="(0.026-0.073)"
    AK,AO  entered values: AK=1923, AO=0.045
[1927] AL="Disfigurement and developmental delay due to congenital diaphragmatic hernia" | AM="Level 1 disfigurement with itch/pain and mild intellectual disability" | AN="(combined DW)" | AP="(0.041-0.102)"
    AK,AO  entered values: AK=1924, AO=0.068
[1928] AL="Mild chronic respiratory problems and developmental delay due to congenital diaphragmatic hernia" | AM="Mild intellectual disability and mild COPD and other chronic respiratory problem" | AN="(combined DW)" | AP="(0.037-0.093)"
    AK,AO  entered values: AK=1925, AO=0.061
[1929] AL="Chronic abdominal pain, disfigurement and chronic respiratory problems due to congenital diaphragmatic hernia" | AM="Mild abdominopelvic problem, mild COPD and other chronic respiratory problems, and level 1 disfigurement with itch/pain" | AN="(combined DW)" | AP="(0.031-0.092)"
    AK,AO  entered values: AK=1926, AO=0.056
[1930] AL="Chronic abdominal pain, chronic respiratory problems and developmental delay due to congenital diaphragmatic hernia" | AM="Mild abdominopelvic problem, mild COPD and other chronic respiratory problems, and level 1 disfigurement with itch/pain" | AN="(combined DW)" | AP="(0.031-0.092)"
    AK,AO  entered values: AK=1927, AO=0.056
[1931] AL="Chronic abdominal pain, disfigurement and developmental delay due to congenital diaphragmatic hernia" | AM="Mild abdominopelvic problem, mild intellectual disability, and level 1 disfigurement with itch/pain" | AN="(combined DW)" | AP="(0.046-0.12)"
    AK,AO  entered values: AK=1928, AO=0.078
[1932] AL="Disfigurement, chronic respiratory problems and developmental delay due to congenital diaphragmatic hernia" | AM="Mild COPD and other chronic respiratory problems, mild intellectual disability, and level 1 disfigurement with itch/pain" | AN="(combined DW)" | AP="(0.052-0.131)"
    AK,AO  entered values: AK=1929, AO=0.086
[1933] AL="Chronic abdominal pain, disfigurement, developmental delay and chronic respiratory problems due to congenital diaphragmatic hernia" | AM="Mild abdominopelvic problem, mild COPD and other chronic respiratory problems, mild intellectual disability, and level 1 disfigurement with itch/pain" | AN="(combined DW)" | AP="(0.057-0.148)"
    AK,AO  entered values: AK=1930, AO=0.096
[1934] AL="Chronic respiratory problems including difficulty breaking and recurrent upper respiratory infections due to atresia and/or stenosis of the digestive tract" | AM="COPD and other chronic respiratory problems, mild" | AN="has cough and shortness of breath after heavy physical activity, but is able to walk long distances and climb stairs." | AP="(0.011-0.033)"
    AK,AO  entered values: AK=1931, AO=0.019
[1935] AL="Dysphagia or acid reflux due to congenital atresia and/or stenosis of the digestive tract" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1932, AO=0.011
[1936] AL="Chronic abdominal pain due to congenital atresia and/or stenosis of the digestive tract" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1933, AO=0.114
[1937] AL="Asymptomatic congenital atresia and/or stenosis of the digestive tract" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1934, AO=0
[1938] AL="Chronic respiratory problems and dysphagia or acid reflux due to congenital atresia and/or stenosis of the digestive tract" | AM="Mild abdominopelvic problem and mild COPD and other chronic respiratory problems" | AN="(combined DW)" | AP="(0.016-0.053)"
    AK,AO  entered values: AK=1935, AO=0.03
[1939] AL="Chronic respiratory problems and abdominal pain due to congenital atresia and/or stenosis of the digestive tract" | AM="Mild abdominopelvic problem and mild COPD and other chronic respiratory problems" | AN="(combined DW)" | AP="(0.016-0.053)"
    AK,AO  entered values: AK=1936, AO=0.03
[1940] AL="Dysphagia or acid reflux, chronic abdominal pain and chronic respiratory problems due to congenital atresia and/or stenosis of the digestive tract" | AM="Mild abdominopelvic problem, moderate abdominopelvic problem, and mild COPD and other chronic respiratory problems" | AN="(combined DW)" | AP="(0.096-0.198)"
    AK,AO  entered values: AK=1937, AO=0.141
[1941] AL="Dysphagia or acid reflux and chronic abdominal pain due to congenital atresia and/or stenosis of the digestive tract" | AM="Mild abdominopelvic problem and moderate abdominopelvic problem" | AN="(combined DW)" | AP="(0.085-0.171)"
    AK,AO  entered values: AK=1938, AO=0.124
[1942] AL="Chronic abdominal pain due to congenital malformations of the abdominal wall" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1939, AO=0.011
[1943] AL="Constipation due to congenital malformations of the abdominal wall" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1940, AO=0.114
[1944] AL="Disfigurement from scars following treatment for congenital malformations of the abdominal wall" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1941, AO=0.011
[1945] AL="Asymptomatic congenital malformations of the abdominal wall after treatment" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1942, AO=0
[1946] AL="Chronic abdominal pain and concern about scars due to congenital malformations of the abdominal wall" | AM="Moderate abdominopelvic problem and level 1 disfigurement" | AN="(combined DW)" | AP="(0.085-0.172)"
    AK,AO  entered values: AK=1943, AO=0.124
[1947] AL="Constipation and concern about scars due to congenital malformations of the abdominal wall" | AM="Mild abdominopelvic problem and level 1 disfigurement" | AN="(combined DW)" | AP="(0.011-0.041)"
    AK,AO  entered values: AK=1944, AO=0.022
[1948] AL="Constipation, chronic abdominal pain and concern about scars due to congenital malformations of the abdominal wall" | AM="Mild abdominopelvic problem, moderate abdominopelvic problem, and level 1 disfigurement" | AN="(combined DW)" | AP="(0.143-0.283)"
    AK,AO  entered values: AK=1945, AO=0.206
[1949] AL="Constipation and chronic abdominal pain due to congenital malformations of the abdominal wall" | AM="Mild abdominopelvic problem and moderate abdominopelvic problem" | AN="(combined DW)" | AP="(0.085-0.171)"
    AK,AO  entered values: AK=1946, AO=0.124
[1950] AL="Acid reflux, dyspahgia, and/or constipation due to other congenital malformations of the digestive tract" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1947, AO=0.011
[1951] AL="Chronic abdominal pain and/or nausea due to other congenital malformations of the digestive tract" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1948, AO=0.114
[1952] AL="Asymptomatic other congenital malformations of the digestive tract" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1949, AO=0
[1953] AL="Chronic abdominal pain and/or nausea with acid reflux, dyspahgia, and/or constipation due to other congenital malformations of the digestive tract" | AM="Mild abdominopelvic problem and moderate abdominopelvic problem" | AN="(combined DW)" | AP="(0.085-0.171)"
    AK,AO  entered values: AK=1950, AO=0.124
[1954] AL="Other congenital birth defects" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=1951
[1955] AL="Mild hearing loss due to other congenital anomalies" | AM="Hearing loss, mild" | AN="has great difficulty hearing and understanding another person talking in a noisy place (for example, on an urban street)." | AP="(0.004-0.019)"
    AK,AO  entered values: AK=1952, AO=0.01
[1956] AL="Moderate hearing loss due to other congenital anomalies" | AM="Hearing loss, moderate" | AN="is unable to hear and understand another person talking in a noisy place (for example, on an urban street), and has difficulty hearing another person talking even in a quiet place or on the phone." | AP="(0.015-0.042)"
    AK,AO  entered values: AK=1953, AO=0.027
[1957] AL="Severe hearing loss due to other congenital anomalies" | AM="Hearing loss, severe" | AN="is unable to hear and understand another person talking, even in a quiet place, and unable to take part in a phone conversation. Difficulties with communicating and relating to others cause emotional impact at times (for example worry or depression)." | AP="(0.105-0.227)"
    AK,AO  entered values: AK=1954, AO=0.158
[1958] AL="Profound hearing loss due to other congenital anomalies" | AM="Hearing loss, profound" | AN="is unable to hear and understand another person talking, even in a quiet place, is unable to take part in a phone conversation, and has great difficulty hearing anything in any other situation. Difficulties with communicating and relating to othersoften cause worry, depression, and loneliness." | AP="(0.134-0.288)"
    AK,AO  entered values: AK=1955, AO=0.204
[1959] AL="Complete hearing loss due to other congenital anomalies" | AM="Hearing loss, complete" | AN="cannot hear at all in any situation, including even the loudest sounds, and cannot communicate verbally or use a phone. Difficulties with communicating and relating to others often cause worry, depression or loneliness." | AP="(0.144-0.307)"
    AK,AO  entered values: AK=1956, AO=0.215
    AR  =1/AO1959   <- as written in AR1959
        values: AR=4.651162791
    AQ  EMPTY (no value, no formula)
[1960] AL="Mild hearing loss with ringing due to other congenital anomalies" | AM="Hearing loss, mild, with ringing" | AN="has great difficulty hearing and understanding another person talking in a noisy place (for example, on an urban street), and sometimes has annoying ringing in the ears." | AP="(0.012-0.036)"
    AK,AO  entered values: AK=1957, AO=0.021
[1961] AL="Moderate hearing loss with ringing due to other congenital anomalies" | AM="Hearing loss, moderate, with ringing" | AN="is unable to hear and understand another person talking in a noisy place (for example, on an urban street), and has difficulty hearing another person talking even in a quiet place or on the phone, and has annoying ringing in the ears for more than 5 minutes at a time, almost everyday." | AP="(0.049-0.107)"
    AK,AO  entered values: AK=1958, AO=0.074
[1962] AL="Severe hearing loss with ringing due to other congenital anomalies" | AM="Hearing loss, severe, with ringing" | AN="is unable to hear and understand another person talking, even in a quiet place, and unable to take part in a phone conversation, and has annoying ringing in the ears for more than 5 minutes at a time, almost everyday. Difficulties with communicating and relating to others cause emotional impact at times (for example worry or depression)." | AP="(0.175-0.36)"
    AK,AO  entered values: AK=1959, AO=0.261
[1963] AL="Profound hearing loss with ringing due to other congenital anomalies" | AM="Hearing loss, profound, with ringing" | AN="is unable to hear and understand another person talking, even in a quiet place, is unable to take part in a phone conversation, has great difficulty hearing anything in any other situation, and has annoying ringing in the ears for more than 5 minutes at a time, several times a day. Difficulties with communicating and relating to others often cause worry, depression, or loneliness." | AP="(0.182-0.387)"
    AK,AO  entered values: AK=1960, AO=0.277
[1964] AL="Complete hearing loss with ringing due to other congenital anomalies" | AM="Hearing loss, complete, with ringing" | AN="cannot hear at all in any situation, including even the loudest sounds, and cannot communicate verbally or use a phone, and has very annoying ringing in the ears for more than half of the day. Difficulties with communicating and relating to others often cause worry, depression or loneliness." | AP="(0.212-0.435)"
    AK,AO  entered values: AK=1961, AO=0.316
[1965] AL="Moderately severe hearing loss due to other congenital anomalies" | AM="Hearing loss, moderately severe" | AN="(custom DW from hearing loss impairment envelope)" | AP="(0.064-0.129)"
    AK,AO  entered values: AK=1962, AO=0.092
[1966] AL="Moderately severe hearing loss with ringing due to other congenital anomalies" | AM="Hearing loss, moderately severe, with ringing" | AN="(custom DW from hearing loss impairment envelope)" | AP="(0.115-0.231)"
    AK,AO  entered values: AK=1963, AO=0.167
[1967] AL="Mild urinary tract infections" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=1964, AO=0.006
[1968] AL="Moderate urinary tract infections" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=1965, AO=0.051
[1969] AL="Mild urolithiasis episodes" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1966, AO=0.011
[1970] AL="Moderate urolithiasis episodes" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1967, AO=0.114
[1971] AL="Severe urolithiasis episodes" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1968, AO=0.324
[1972] AL="Symptomatic benign prostatic hyperplasia" | AM="Benign prostatic hypertrophy, symptomatic cases" | AN="feels the urge to urinate frequently, but when passing urine it comes out slowly and sometimes is painful." | AP="(0.043-0.097)"
    AK,AO  entered values: AK=1969, AO=0.067
[1973] AL="Asymptomatic benign prostatic hyperplasia" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1970, AO=0
[1974] AL="Idiopathic primary male infertility" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    AK,AO  entered values: AK=1971, AO=0.008
[1975] AL="Idiopathic secondary male infertility" | AM="Infertility, secondary" | AN="has at least one child, and wants to have more children. The person has a fertile partner, but the couple cannot conceive." | AP="(0.002-0.011)"
    AK,AO  entered values: AK=1972, AO=0.005
[1976] AL="Other urinary diseases" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=1973
[1977] AL="Mild abdominal pain due to uterine fibroids, without anemia" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1974, AO=0.011
[1978] AL="Asymptomatic uterine fibroids" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1975, AO=0
[1979] AL="Mild abdominal pain due to uterine fibroids, with mild anemia" | AM="Mild abdominal pain with mild anemia" | AN="(combined DW)" | AP="(0.007-0.029)"
    AK,AO  entered values: AK=1976, AO=0.015
[1980] AL="Mild abdominal pain due to uterine fibroids, with moderate anemia" | AM="Mild abdominal pain with moderate anemia" | AN="(combined DW)" | AP="(0.04-0.093)"
    AK,AO  entered values: AK=1977, AO=0.062
[1981] AL="Mild abdominal pain due to uterine fibroids, with severe anemia" | AM="Mild abdominal pain with severe anemia" | AN="(combined DW)" | AP="(0.109-0.219)"
    AK,AO  entered values: AK=1978, AO=0.158
[1982] AL="Primary infertility due to polycystic ovarian syndrome" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    AK,AO  entered values: AK=1979, AO=0.008
[1983] AL="Hirsutism and secondary infertility due to polycystic ovarian syndrome" | AM="Infertility, secondary" | AN="has at least one child, and wants to have more children. The person has a fertile partner, but the couple cannot conceive." | AP="(0.002-0.011)"
    AK,AO  entered values: AK=1980, AO=0.005
[1984] AL="Hirsutism due to polycystic ovarian syndrome" | AM="Disfigurement, level 1" | AN="has a slight, visible physical deformity that others notice, which causes some worry and discomfort." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1981, AO=0.011
[1985] AL="Asymptomatic polycystic ovarian syndrome" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1982, AO=0
[1986] AL="Hirsutism and primary infertility due to polycystic ovarian syndrome" | AM="Disfigurement level 1 and primary infertility" | AN="(combined DW)" | AP="(0.009-0.035)"
    AK,AO  entered values: AK=1983, AO=0.018
[1987] AL="Secondary infertility due to polycystic ovarian syndrome" | AM="Disfigurement level 1 and secondary infertility" | AN="(combined DW)" | AP="(0.007-0.031)"
    AK,AO  entered values: AK=1984, AO=0.016
[1988] AL="Idiopathic primary female infertility" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    AK,AO  entered values: AK=1985, AO=0.008
[1989] AL="Idiopathic secondary female infertility" | AM="Infertility, secondary" | AN="has at least one child, and wants to have more children. The person has a fertile partner, but the couple cannot conceive." | AP="(0.002-0.011)"
    AK,AO  entered values: AK=1986, AO=0.005
[1990] AL="Primary infertility due to endometriosis" | AM="Infertility, primary" | AN="wants to have a child and has a fertile partner, but the couple cannot conceive." | AP="(0.003-0.015)"
    AK,AO  entered values: AK=1987, AO=0.008
[1991] AL="Secondary infertility due to endometriosis" | AM="Infertility, secondary" | AN="has at least one child, and wants to have more children. The person has a fertile partner, but the couple cannot conceive." | AP="(0.002-0.011)"
    AK,AO  entered values: AK=1988, AO=0.005
[1992] AL="Mild abdominal pain due to endometriosis" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1989, AO=0.011
[1993] AL="Moderate abdominal pain due to endometriosis" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=1990, AO=0.114
[1994] AL="Severe abdominal pain due to endometriosis" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=1991, AO=0.324
[1995] AL="Asymptomatic endometriosis" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=1992, AO=0
[1996] AL="Mild abdominal pain and primary infertility due to endometriosis" | AM="Mild abdominal pain and primary infertility" | AN="(combined DW)" | AP="(0.009-0.036)"
    AK,AO  entered values: AK=1993, AO=0.018
[1997] AL="Moderate abdominal pain and primary infertility due to endometriosis" | AM="Moderate abdominal pain and primary infertility" | AN="(combined DW)" | AP="(0.083-0.168)"
    AK,AO  entered values: AK=1994, AO=0.121
[1998] AL="Severe abdominal pain and primary infertility due to endometriosis" | AM="Severe abdominal pain and primary infertility" | AN="(combined DW)" | AP="(0.227-0.445)"
    AK,AO  entered values: AK=1995, AO=0.329
[1999] AL="Mild abdominal pain and secondary infertility due to endometriosis" | AM="Mild abdominal pain and secondary infertility" | AN="(combined DW)" | AP="(0.007-0.031)"
    AK,AO  entered values: AK=1996, AO=0.016
[2000] AL="Moderate abdominal pain and secondary infertility due to endometriosis" | AM="Moderate abdominal pain and secondary infertility" | AN="(combined DW)" | AP="(0.081-0.164)"
    AK,AO  entered values: AK=1997, AO=0.119
[2001] AL="Severe abdominal pain and secondary infertility due to endometriosis" | AM="Severe abdominal pain and secondary infertility" | AN="(combined DW)" | AP="(0.225-0.444)"
    AK,AO  entered values: AK=1998, AO=0.328
[2002] AL="Abdominal pain due to genital prolapse" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=1999, AO=0.011
[2003] AL="Stress incontinence due to genital prolapse" | AM="Stress incontinence" | AN="loses small amounts of urine without meaning to when coughing, sneezing, laughing or during physical exercise." | AP="(0.011-0.035)"
    AK,AO  entered values: AK=2000, AO=0.02
[2004] AL="Asymptomatic genital prolapse" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2001, AO=0
[2005] AL="Abdominal pain and stress incontinence due to genital prolapse" | AM="Mild abdominal pain and stress incontinence" | AN="(combined DW)" | AP="(0.016-0.054)"
    AK,AO  entered values: AK=2002, AO=0.031
[2006] AL="Depression due to premenstrual syndrome" | AM="Major depressive disorder, mild episode" | AN="feels persistent sadness and has lost interest in usual activities. The person sometimes sleeps badly, feels tired, or has trouble concentrating but still manages to function in daily life with extra effort." | AP="(0.099-0.209)"
    AK,AO  entered values: AK=2003, AO=0.145
[2007] AL="Abdominal pain due to premenstrual syndrome" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=2004, AO=0.011
[2008] AL="Asymptomatic premenstrual syndrome" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2005, AO=0
[2009] AL="Abdominal pain and depression due to premenstrual syndrome" | AM="Mild abdominal pain and mild depression" | AN="(combined DW)" | AP="(0.107-0.22)"
    AK,AO  entered values: AK=2006, AO=0.155
[2010] AL="Mild other gynecological disorders" | AM="Abdominopelvic problem, mild" | AN="has some pain in the belly that causes nausea but does not interfere with daily activities." | AP="(0.005-0.021)"
    AK,AO  entered values: AK=2007, AO=0.011
[2011] AL="Menstrual disorders without anemia" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2008, AO=0
[2012] AL="Moderate other gynecological disorders" | AM="Abdominopelvic problem, moderate" | AN="has pain in the belly and feels nauseous. The person has difficulties with daily activities." | AP="(0.078-0.159)"
    AK,AO  entered values: AK=2009, AO=0.114
[2013] AL="Severe other gynecological disorders" | AM="Abdominopelvic problem, severe" | AN="has severe pain in the belly and feels nauseous. The person is anxious and unable to carry out daily activities." | AP="(0.22-0.442)"
    AK,AO  entered values: AK=2010, AO=0.324
[2014] AL="Asymptomatic other gynecological disorders" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2011, AO=0
[2015] AL="Mild anemia due to menstrual disorders" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=2012, AO=0.004
[2016] AL="Moderate anemia due to menstrual disorders" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=2013, AO=0.052
[2017] AL="Severe anemia due to menstrual disorders" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=2014, AO=0.149
[2018] AL="Mild heart failure due to thalassemias" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=2015, AO=0.041
[2019] AL="Moderate heart failure due to thalassemias" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=2016, AO=0.072
[2020] AL="Severe heart failure due to thalassemias" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=2017, AO=0.179
[2021] AL="Controlled, medically managed heart failure due to thalassemias" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=2018, AO=0.049
[2022] AL="Hemoglobin H disease, without anemia" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2019, AO=0.012
[2023] AL="Beta-thalassemia major, without anemia" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2020, AO=0.012
[2024] AL="Hemoglobin E/Beta-thalassemia, without anemia" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2021, AO=0.012
[2025] AL="Beta-thalassemia major, severe infection with severe anemia" | AM="Infectious disease, acute episode, severe; Generic uncomplicated disease anxiety; Anemia, severe" | AP="(0.19-0.37)"
    AK,AO  entered values: AK=2022, AO=0.271
[2026] AL="Hemoglobin E/beta-thalassemia, severe infection with severe anemia" | AM="Infectious disease, acute episode, severe; Generic uncomplicated disease anxiety; Anemia, severe" | AP="(0.19-0.37)"
    AK,AO  entered values: AK=2023, AO=0.271
[2027] AL="Hemoglobin H disease, severe infection with severe anemia" | AM="Infectious disease, acute episode, severe; Generic uncomplicated disease anxiety; Anemia, severe" | AP="(0.19-0.37)"
    AK,AO  entered values: AK=2024, AO=0.271
[2028] AL="Beta-thalassemia major, with mild anemia" | AM="Anemia, mild; Generic uncomplicated disease anxiety" | AP="(0.008-0.031)"
    AK,AO  entered values: AK=2025, AO=0.016
[2029] AL="Hemoglobin E/beta-thalassemia, with mild anemia" | AM="Anemia, mild; Generic uncomplicated disease anxiety" | AP="(0.008-0.031)"
    AK,AO  entered values: AK=2026, AO=0.016
[2030] AL="Hemoglobin H disease, with mild anemia" | AM="Anemia, mild; Generic uncomplicated disease anxiety" | AP="(0.008-0.031)"
    AK,AO  entered values: AK=2027, AO=0.016
[2031] AL="Beta-thalassemia major, with moderate anemia" | AM="Anemia, moderate; Generic uncomplicated disease anxiety" | AP="(0.04-0.095)"
    AK,AO  entered values: AK=2028, AO=0.063
[2032] AL="Hemoglobin E/beta-thalassemia, with moderate anemia" | AM="Anemia, moderate; Generic uncomplicated disease anxiety" | AP="(0.04-0.095)"
    AK,AO  entered values: AK=2029, AO=0.063
[2033] AL="Hemoglobin H disease, with moderate anemia" | AM="Anemia, moderate; Generic uncomplicated disease anxiety" | AP="(0.04-0.095)"
    AK,AO  entered values: AK=2030, AO=0.063
[2034] AL="Beta-thalassemia major, with severe anemia" | AM="Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.109-0.22)"
    AK,AO  entered values: AK=2031, AO=0.159
[2035] AL="Hemoglobin E/beta-thalassemia, with severe anemia" | AM="Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.109-0.22)"
    AK,AO  entered values: AK=2032, AO=0.159
[2036] AL="Hemoglobin H disease, with severe anemia" | AM="Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.109-0.22)"
    AK,AO  entered values: AK=2033, AO=0.159
[2037] AL="Mild anemia due to B-thalassemia trait" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=2034, AO=0.004
[2038] AL="Mild anemia due to hemoglobin E trait" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=2035, AO=0.004
[2039] AL="Moderate anemia due to B-thalassemia trait" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=2036, AO=0.052
[2040] AL="Moderate anemia due to hemoglobin E trait" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=2037, AO=0.052
[2041] AL="Severe anemia due to B-thalassemia trait" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=2038, AO=0.149
[2042] AL="Severe anemia due to hemoglobin E trait" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=2039, AO=0.149
[2043] AL="Asymptomatic B-thalassemia trait" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2040, AO=0
[2044] AL="Asymptomatic hemoglobin E trait" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2041, AO=0
[2045] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, without anemia" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2042, AO=0.012
[2046] AL="Other combined sequelae of homozygous sickle cell and severe sickle cell/beta-thalassemia" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2043, AO=0.012
[2047] AL="Hemoglobin SC disease, without anemia" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2044, AO=0.012
[2048] AL="Other combined sequelae of hemoglobin SC disease" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2045, AO=0.012
[2049] AL="Mild sickle cell/beta-thalassemia, without anemia" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2046, AO=0.012
[2050] AL="Other combined sequelae of mild sickle cell/beta-thalassemia exclusivity adjustment" | AM="Generic uncomplicated disease: anxiety about diagnosis" | AN="has a disease diagnosis that causes some worry but minimal interference with daily activities." | AP="(0.006-0.023)"
    AK,AO  entered values: AK=2047, AO=0.012
[2051] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with vaso-occlusive crisis, without anemia" | AM="Generic uncomplicated disease anxiety and severe abdominopelvic problem" | AP="(0.231-0.448)"
    AK,AO  entered values: AK=2048, AO=0.333
[2052] AL="Hemoglobin SC disease, with vaso-occlusive crisis, without anemia" | AM="Generic uncomplicated disease anxiety and severe abdominopelvic problem" | AP="(0.231-0.448)"
    AK,AO  entered values: AK=2049, AO=0.333
[2053] AL="Mild sickle cell/beta-thalassemia, with vaso-occlusive crisis, without anemia" | AM="Generic uncomplicated disease anxiety and severe abdominopelvic problem" | AP="(0.231-0.448)"
    AK,AO  entered values: AK=2050, AO=0.333
[2054] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with stroke, without anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke" | AP="(0.219-0.443)"
    AK,AO  entered values: AK=2051, AO=0.325
[2055] AL="Hemoglobin SC disease, with stroke, without anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke" | AP="(0.219-0.443)"
    AK,AO  entered values: AK=2052, AO=0.325
[2056] AL="Mild sickle cell/beta-thalassemia, with stroke, without anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke" | AP="(0.219-0.443)"
    AK,AO  entered values: AK=2053, AO=0.325
[2057] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with vaso-occlusive crisis and stroke, without anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke; severe abdominopelvic problem" | AP="(0.39-0.685)"
    AK,AO  entered values: AK=2054, AO=0.541
[2058] AL="Hemoglobin SC disease, with vaso-occlusive crisis and stroke, without anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke; severe abdominopelvic problem" | AP="(0.39-0.685)"
    AK,AO  entered values: AK=2055, AO=0.541
[2059] AL="Mild sickle cell/beta-thalassemia, with vaso-occlusive crisis and stroke, without anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke; severe abdominopelvic problem" | AP="(0.39-0.685)"
    AK,AO  entered values: AK=2056, AO=0.541
[2060] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with vaso-occlusive crisis and severe anemia" | AM="Moderate abdominal pain; Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.309-0.562)"
    AK,AO  entered values: AK=2057, AO=0.431
[2061] AL="Hemoglobin SC disease, with vaso-occlusive crisis and severe anemia" | AM="Moderate abdominal pain; Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.309-0.562)"
    AK,AO  entered values: AK=2058, AO=0.431
[2062] AL="Mild sickle cell/beta-thalassemia, with vaso-occlusive crisis and severe anemia" | AM="Moderate abdominal pain; Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.309-0.562)"
    AK,AO  entered values: AK=2059, AO=0.431
[2063] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with stroke and severe anemia" | AM="Generic uncomplicated disease anxiety; Long-term consequences due to stroke; Anemia, severe" | AP="(0.302-0.554)"
    AK,AO  entered values: AK=2060, AO=0.424
[2064] AL="Hemoglobin SC disease, with stroke and severe anemia" | AM="Generic uncomplicated disease anxiety; Long-term consequences due to stroke; Anemia, severe" | AP="(0.302-0.554)"
    AK,AO  entered values: AK=2061, AO=0.424
[2065] AL="Mild sickle cell/beta-thalassemia, with stroke and severe anemia" | AM="Generic uncomplicated disease anxiety; Long-term consequences due to stroke; Anemia, severe" | AP="(0.302-0.554)"
    AK,AO  entered values: AK=2062, AO=0.424
[2066] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with vaso-occlusive crisis, stroke, and severe anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke; severe abdominopelvic problem; Anemia, severe" | AP="(0.454-0.747)"
    AK,AO  entered values: AK=2063, AO=0.607
[2067] AL="Hemoglobin SC disease, with vaso-occlusive crisis, stroke, and severe anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke; severe abdominopelvic problem; Anemia, severe" | AP="(0.454-0.747)"
    AK,AO  entered values: AK=2064, AO=0.607
[2068] AL="Mild sickle cell/beta-thalassemia, with vaso-occlusive crisis, stroke, and severe anemia" | AM="Generic uncomplicated disease anxiety; long-term consequences due to stroke; severe abdominopelvic problem; Anemia, severe" | AP="(0.454-0.747)"
    AK,AO  entered values: AK=2065, AO=0.607
[2069] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with mild anemia" | AM="Anemia, mild; Generic uncomplicated disease anxiety" | AP="(0.008-0.031)"
    AK,AO  entered values: AK=2066, AO=0.016
[2070] AL="Hemoglobin SC disease, with mild anemia" | AM="Anemia, mild; Generic uncomplicated disease anxiety" | AP="(0.008-0.031)"
    AK,AO  entered values: AK=2067, AO=0.016
[2071] AL="Mild sickle cell/beta-thalassemia, with mild anemia" | AM="Anemia, mild; Generic uncomplicated disease anxiety" | AP="(0.008-0.031)"
    AK,AO  entered values: AK=2068, AO=0.016
[2072] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with moderate anemia" | AM="Anemia, moderate; Generic uncomplicated disease anxiety" | AP="(0.04-0.095)"
    AK,AO  entered values: AK=2069, AO=0.063
[2073] AL="Hemoglobin SC disease, with moderate anemia" | AM="Anemia, moderate; Generic uncomplicated disease anxiety" | AP="(0.04-0.095)"
    AK,AO  entered values: AK=2070, AO=0.063
[2074] AL="Mild sickle cell/beta-thalassemia, with moderate anemia" | AM="Anemia, moderate; Generic uncomplicated disease anxiety" | AP="(0.04-0.095)"
    AK,AO  entered values: AK=2071, AO=0.063
[2075] AL="Homozygous sickle cell and severe sickle cell/beta-thalassemia, with severe anemia" | AM="Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.109-0.22)"
    AK,AO  entered values: AK=2072, AO=0.159
[2076] AL="Hemoglobin SC disease, with severe anemia" | AM="Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.109-0.22)"
    AK,AO  entered values: AK=2073, AO=0.159
[2077] AL="Mild sickle cell/beta-thalassemia, with severe anemia" | AM="Anemia, severe; Generic uncomplicated disease anxiety" | AP="(0.109-0.22)"
    AK,AO  entered values: AK=2074, AO=0.159
[2078] AL="Mild anemia due to sickle cell trait" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=2075, AO=0.004
[2079] AL="Moderate anemia due to sickle cell trait" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=2076, AO=0.052
[2080] AL="Severe anemia due to sickle cell trait" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=2077, AO=0.149
[2081] AL="Asymptomatic sickle cell trait" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2078, AO=0
[2082] AL="Mild heart failure due to G6PD deficiency" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=2079, AO=0.041
[2083] AL="Moderate heart failure due to G6PD deficiency" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=2080, AO=0.072
[2084] AL="Severe heart failure due to G6PD deficiency" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=2081, AO=0.179
[2085] AL="Mild anemia due to G6PD deficiency" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=2082, AO=0.004
[2086] AL="Moderate anemia due to G6PD deficiency" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=2083, AO=0.052
[2087] AL="Severe anemia due to G6PD deficiency" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=2084, AO=0.149
[2088] AL="Controlled, medically managed heart failure due to G6PD deficiency" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=2085, AO=0.049
[2089] AL="Asymptomatic G6PD deficiency" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2086, AO=0
[2090] AL="Mild anemia due to hemizygous G6PD trait" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=2087, AO=0.004
[2091] AL="Moderate anemia due to hemizygous G6PD trait" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=2088, AO=0.052
[2092] AL="Severe anemia due to hemizygous G6PD trait" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=2089, AO=0.149
[2093] AL="Asymptomatic hemizygous G6PD trait" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2090, AO=0
[2094] AL="Mild heart failure due to other hemoglobinopathies and hemolytic anemias" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=2091, AO=0.041
[2095] AL="Moderate heart failure due to other hemoglobinopathies and hemolytic anemias" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=2092, AO=0.072
[2096] AL="Severe heart failure due to other hemoglobinopathies and hemolytic anemias" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=2093, AO=0.179
[2097] AL="Mild anemia due to other hemoglobinopathies and hemolytic anemias" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=2094, AO=0.004
[2098] AL="Moderate anemia due to other hemoglobinopathies and hemolytic anemias" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=2095, AO=0.052
[2099] AL="Severe anemia due to other hemoglobinopathies and hemolytic anemias" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=2096, AO=0.149
[2100] AL="Controlled, medically managed heart failure due to other hemoglobinopathies and hemolytic anemias" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=2097, AO=0.049
[2101] AL="Other hemoglobinopathies and hemolytic anemias residual" | AM="Post-COMO calculation for residuals (YLL/YLD ratio, other methods)" | AO="--"
    AK  entered values: AK=2098
[2102] AL="Mild anemia due to endocrine, metabolic, blood, and immune disorders" | AM="Anemia, mild" | AN="feels slightly tired and weak at times, but this does not interfere with normal daily activities." | AP="(0.001-0.008)"
    AK,AO  entered values: AK=2099, AO=0.004
[2103] AL="Moderate anemia due to endocrine, metabolic, blood, and immune disorders" | AM="Anemia, moderate" | AN="feels moderate fatigue, weakness, and shortness of breath after exercise, making daily activities more difficult." | AP="(0.034-0.076)"
    AK,AO  entered values: AK=2100, AO=0.052
[2104] AL="Severe anemia due to endocrine, metabolic, blood, and immune disorders" | AM="Anemia, severe" | AN="feels very weak, tired and short of breath, and has problems with activities that require physical effort or deep concentration." | AP="(0.101-0.209)"
    AK,AO  entered values: AK=2101, AO=0.149
[2105] AL="Asymptomatic endocrine, metabolic, blood, and immune disorders" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2102, AO=0
[2106] AL="Severe endocrine, metabolic, blood, and immune disorders" | AM="Thrombocytopenic purpura" | AN="easily bruises and sometimes bleeds from the gums and nose; feels weak and has some difficulty with daily activities." | AP="(0.106-0.226)"
    AK,AO  entered values: AK=2103, AO=0.159
[2107] AL="Mild endocrine, metabolic, blood, and immune disorders" | AM="Hypothyroidism" | AN="has low energy and feels cold." | AP="(0.01-0.032)"
    AK,AO  entered values: AK=2104, AO=0.019
[2108] AL="Moderate endocrine, metabolic, blood, and immune disorders" | AM="Hyperthyroidism" | AN="feels nervous, has palpitations, sweats a lot and has difficulty sleeping." | AP="(0.096-0.202)"
    AK,AO  entered values: AK=2105, AO=0.145
[2109] AL="Mild heart failure due to endocrine, metabolic, blood, and immune disorders" | AM="Heart failure, mild" | AN="is short of breath and easily tires with moderate physical activity, such as walking uphill or more than a quarter-mile on level ground. The person feels comfortable at rest or during activities requiring less effort." | AP="(0.026-0.062)"
    AK,AO  entered values: AK=2106, AO=0.041
[2110] AL="Moderate heart failure due to endocrine, metabolic, blood, and immune disorders" | AM="Heart failure, moderate" | AN="is short of breath and easily tires with minimal physical activity, such as walking only a short distance. The person feels comfortable at rest but avoids moderate activity." | AP="(0.047-0.103)"
    AK,AO  entered values: AK=2107, AO=0.072
[2111] AL="Severe heart failure due to endocrine, metabolic, blood, and immune disorders" | AM="Heart failure, severe" | AN="is short of breath and feels tired when at rest. The person avoids any physical activity, for fear of worsening the breathing problems." | AP="(0.122-0.251)"
    AK,AO  entered values: AK=2108, AO=0.179
[2112] AL="Controlled, medically managed heart failure due to endocrine, metabolic, blood, and immune disorders" | AM="Generic uncomplicated disease: worry and daily medication" | AN="has a chronic disease that requires medication every day and causes some worry but minimal interference with daily activities." | AP="(0.031-0.072)"
    AK,AO  entered values: AK=2109, AO=0.049
[2113] AL="Pain due to caries of deciduous teeth" | AM="Dental caries, symptomatic" | AN="has a toothache, which causes some difficulty in eating." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=2110, AO=0.01
[2114] AL="Asymptomatic caries of deciduous teeth" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2111, AO=0
[2115] AL="Pain due to caries of permanent teeth" | AM="Dental caries, symptomatic" | AN="has a toothache, which causes some difficulty in eating." | AP="(0.005-0.019)"
    AK,AO  entered values: AK=2112, AO=0.01
[2116] AL="Asymptomatic caries of permanent teeth" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2113, AO=0
[2117] AL="Chronic periodontal diseases" | AM="Periodontitis" | AN="has minor bleeding of the gums from time to time, with mild discomfort." | AP="(0.003-0.014)"
    AK,AO  entered values: AK=2114, AO=0.007
[2118] AL="Difficulty eating due to edentulism and severe tooth loss" | AM="Severe tooth loss" | AN="has lost more than 20 teeth including front and back, and has great difficulty in eating meat, fruits, and vegetables." | AP="(0.045-0.095)"
    AK,AO  entered values: AK=2115, AO=0.067
[2119] AL="Asymptomatic edentulism and severe tooth loss" | AM="Asymptomatic" | AP="(0-0)"
    AK,AO  entered values: AK=2116, AO=0
[2120] AL="Mild other oral disorders" | AM="Infectious disease, acute episode, mild" | AN="has a low fever and mild discomfort , but no difficulty with daily activities." | AP="(0.002-0.012)"
    AK,AO  entered values: AK=2117, AO=0.006
[2121] AL="Severe other oral disorders" | AM="Infectious disease, acute episode, moderate" | AN="has a fever and aches, and feels weak, which causes some difficulty with daily activities." | AP="(0.032-0.074)"
    AK,AO  entered values: AK=2118, AO=0.051
```
