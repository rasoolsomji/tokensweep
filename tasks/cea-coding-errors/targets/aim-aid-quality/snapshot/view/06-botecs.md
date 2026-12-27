# BOTECs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="0 – IDEA / DESCRIPTION" | H="1 – TOTAL COST (~5-15min)" | J="One-off costs" | L="Annual costs" | T="NET PRESENT VALUE COST" | V="If non-standard CEA use this space if need" | X="2 – TOTAL INCOME DOUBLINGS (15-20 min)" | BJ="3 – TRACTABILITY (2 min)" | BL="If non-standard CEA use this space if need" | BN="If non-standard CEA use this space if need" | BP="If non-standard CEA use this space if need" | BR="If non-standard CEA use this space if need" | BT="If non-standard CEA use this space if need" | BV="If non-standard CEA use this space if need" | BX="INTERIM RESULT 1" | BY="3 – VALIDITY ADJUSTMENTS (3 min)" | CC="INTERIM RESULT 2" | CD="4 – ADJUSTMENT ESTIMATES (3 min)" | CH="ADDITIONAL COMMENTS" | CJ="INPUT DATA – HELD CONSTANT (do not edit)" | CL="RESULTS"
[2] Y="BOTTOM-UP. Use when you know impact on each person" | AJ="TOP-DOWN. Use when you know country-wide impact" | AV="JOINT CALCULATIONS (annual)" | BC="JOINT CALCULATIONS (net present value)" | CJ="Do not edit"
    CM  entered values: CM=2.5
[3] C="Notes / description of what has been modelled / etc" | D="Assumed country CEA modelled in (try not to pick an extreme outlier)" | E="Why you chose this country" | F="One-off policy change or ongoing" | G="Number of years charity lasts" | H="For information – Columns pull up country wage costs and population in case useful" | J="One-off fixed cost – Write advert, new tech, staff training, etc Default = $0" | L="Anuual fixed costs – founders pay, ops, travel, etc. Range: $150k-300k" | N="Default suggest policy costs are:" | P="Per person cost of delivery – Default = $0" | R="Full product + delivery cost, exc. fixed costs, ideally find multiple estimtates, $/per person" | U="Check: Variable costs as a proportion of total costs" [note] | X="Bottom-up: You know impact on each person Top-down: You know country-wide impact" | Y="% relevance to target population e.g. Incidence / prevelance in target population or whole population." | AA="% and # of people reached by the intervention (used for costs). You can input the # directly." | AD="% of people reached who take up intervention (used for effects). Can be 100% if take-up is automatic or if you are inputting intention-to-treat (ITT) effect in column AI." | AF="Total N of people whose incomes will rise. You can input the value directly instead of the formula" | AH="Skip if inputting relative increase directly in column AW" | AJ="% relevance to target population. Default = 100% for top-down" | AL="Total N of people whose incomes will rise. You can input the value directly instead of the formula" | AR="You can input this directly" | AV="You can input this directly" | BA="Total income doublings per year of the intervention having an effect" | BC="Number of years income effect will last (once started)" [note] | BE="Present value of benefit of 1 year of intervention (before delay)" | BF="Total present value (including repeated benefits of ongoing interventions)" [note] | BG="Range: 1 to 35 Default: 3 Notes ↓" [note] | BJ="Default for non-policy intervention: 100% Range for non-policy intervention: 80-100% Default for policy intervention: 30% Range for policy intervention: 20-40%" | BY="Use this box, especially if borrowing a CEA from another source. Default: 85% Notes ↓" | CA="Use this box, especially if borrowing a CEA from another source. Default: 85% Notes ↓" | CD="Range: -15% to 35%. Default: 10% Notes ↓" [note] | CF="Range: -30% to 30% Default: 0%" [note] | CH="Low: 0-33% of inputs are guessed Med: 33-66% of inputs are guessed High: 66-100% of inputs are guessed Or general vibe that you are VERY skeptical of the CEA" | CK="Do not edit these cells" | CL="$/income doubling" | CM="Converted to $/DALY" | CN="DALYs/$1000"
[4]
    G  entered values: G=5  fmt "For policy ideas, default:" 0 "years"
    L  entered values: L=200000  fmt "Default: $"#,###
    N  entered values: N=50000  fmt "=  "[$$]#,##0"  + "
    O  entered values: O=5  fmt #" x local salary"
    T  entered values: T=0.04  fmt "Discount = "0%
    H:K,M,P:S  EMPTY (no value, no formula)
[6] A="Idea" | B="CEA by" | C="Notes / description" | D="Country" | E="Notes" | H="Population" | I="Salary in country" | J="One-off fixed costs" | K="Notes" | L="CE fixed costs" | M="Notes" | N="Policy costs" | O="Notes" | P="Extra pp cost" | Q="Notes" | R="TOTAL ANNUAL COST (not incl. setup)" | S="Notes" | T="NPV TOTAL COST" | U="% of total cost" | V="#" | W="Note" | X="Calculation" | Y="% of population intervention is relevant for" | Z="Notes" | AA="% of relevant population reached by the intervention" | AB="Total # of people reached" | AC="Notes" | AD="% uptake among relevant population" | AE="Notes" | AF="Total N affected" | AG="Notes" | AH="$ income increase" | AI="Notes" | AJ="% of population intervention is relevant for" | AK="Notes" | AL="Total N affected" | AM="Notes" | AN="$ total benefit (per year)" | AO="Notes" | AP="Total GDP" | AQ="Notes" | AR="% GDP increase" | AS="Notes" | AT="Labor share of income" | AU="Notes" | AV="% income increase (per year)" | AW="Notes" | AX="Fertility rate (FR)" [note] | AY="Multiplier for resource sharing" [note] | AZ="Comment" | BA="INCOME DOUBLINGS PER YEAR" | BB="Notes" | BC="# yrs last" | BD="Notes" | BE="NPV 1 year" | BF="NPV all years" | BG="Years delay in benefit" | BH="Notes" | BI="NPV all years, with delay" | BJ="% chance of success" | BK="Note" | BL="#" | BM="Note" | BN="#" | BO="Note" | BP="CALC" | BQ="Note" | BR="#" | BS="Note" | BT="CALC" | BU="Note" | BV="#" | BW="Note" | BX="Interim $/income doubling" | BY="Internal" | CA="External" | CC="Interim $/income doubling" | CD="Externalities" | CF="Government + other actor costs" | CH="Speculativeness" | CI="Other notes" | CJ="For externalities" | CK="For other actor costs" | CL="RESULTS"
[7] A="Tertiary scholarships" | B="Vicky" | C="Tertiary scholarships in Indonesia - NZ aid project" | D="Indonesia" | E="Recipient country" | F="Ongoing" | M="Default" | Q="Based on scholarship amounts in 3ie's summary table (Table 4.3, p141-146): 412.8 USD in Kenya, 5000 Francs in Benin (8.31 USD), 20,000/4 Francs in Benin (8.31 USD), 320,000/4 Francs Benin (13.29 USD), 20 USD per year in Cambodia (60 USD total over 3 years), 100 rupees in India (1.19 USD), 1500 yuan per year in China (633.34 USD total over 3 years), 1500 yuan in China (633.34 USD total over 3 years…" | X="Bottom-up" | AG="NZ aid grant amount - fixed costs / cost per person" | AW="Using lower-end estimate from most cited study on the income effects of improved test scores: 1 SD improvement in test scores leads to a 10-45% income increase (Hanushek et al., 2016) 3ie's meta analysis of many education interventions looks at the evidence for merit-based scholarships and finds that the improve maths test scores by 0.11 SDs, language test scores by 0.04 SDs and composite test sco…" | AZ="Using UN projection for 2035 https://www.macrotrends.net/global-metrics/countries/IND/indonesia/fertility-rate" | BD="This is what we modeled in the lesson plans CEA" | BH="You finish tertiary education and then get a job" | BK="Default" | BZ="Default" | CB="Studies are based on earlier years of education" | CE="Positive health effects of increased education" | CH="Medium"
    G  =IF(F7="one-off policy change",$G$4,IF(F7="ongoing","ongoing",""))   <- as written in G7  (pattern 1 of 25 in this row)  fmt 0
        values: G=ongoing
    H,BG  entered values: H=277749853, BG=3  fmt #,##0
    I  =IF(D7="","",INDEX('NEW median salaries'!F:F,MATCH(D7,'NEW median salaries'!A:A,0)))   <- as written in I7  (pattern 2 of 25 in this row)  fmt [$$]#,##0
        values: I=6152.372222
    L,N  entered values: L=200000, N=0  fmt [$$]#,##0
    P  =AVERAGE(412.8,8.31,8.31,13.29,60,1.19,633.34,633.34,633.34)   <- as written in P7  (pattern 3 of 25 in this row)  fmt [$$]#,##0.00
        values: P=267.1022222
    R  =IF(L7="","",L7+N7+(AB7*P7))   <- as written in R7  (pattern 4 of 25 in this row)  fmt [$$]#,##0
        values: R=2672672
    T  =IF(G7="ongoing", J7 + R7/$T$4, J7 + R7*((1-(1-$T$4)^(G7))/($T$4)))   <- as written in T7  (pattern 5 of 25 in this row)  fmt [$$]#,##0
        values: T=66816800
    U  =IF(T7="","",IF(G7="ongoing", P7*AB7/$T$4, P7*AB7*((1-(1-$T$4)^(G7))/($T$4)))/T7)   <- as written in U7  (pattern 6 of 25 in this row)  fmt 0%
        values: U=0.9251685205
    AB  =AF7   <- as written in AB7  (pattern 7 of 25 in this row)  fmt #,##0
        values: AB=9257.399581
    AF  =(2672672-200000)/P7   <- as written in AF7  (pattern 8 of 25 in this row)  fmt #,##0
        values: AF=9257.399581
    AL  =AJ7*H7   <- as written in AL7  (pattern 9 of 25 in this row)  fmt #,##0
        values: AL=0
    AP  =IF(D7="","",INDEX('Total GDP'!A:A,MATCH(D7,#REF!,0)))   <- as written in AP7  (pattern 10 of 25 in this row)  fmt [$$]#,##0
        values: AP=#REF!
    AR  =IFERROR(AN7/AP7, "")   <- as written in AR7  (pattern 11 of 25 in this row)  fmt 0.00%
        values: AR=
    AT  =IF(D7="","",INDEX('Labor share'!B:B,MATCH(D7,#REF!,0)))   <- as written in AT7  (pattern 12 of 25 in this row)  fmt 0%
        values: AT=#REF!
    AV  =10%*AVERAGE(0.11,0.04,0.1)   <- as written in AV7  (pattern 13 of 25 in this row)  fmt 0.00%
        values: AV=0.008333333333
    AX  entered values: AX=2.042  fmt #,##0.00
    AY  =(AX7+2)/1.5   <- as written in AY7  (pattern 14 of 25 in this row)  fmt #,##0.00
        values: AY=2.694666667
    BA  =IF(X7="Bottom-up",AF7,AL7)*LOG(1+AV7, 2) *AY7   <- as written in BA7  (pattern 15 of 25 in this row)  fmt #,##0
        values: BA=298.6648026
    BC  entered values: BC=30
    BE  =(BA7)*((1-(1-$T$4)^(BC7))/($T$4))   <- as written in BE7  (pattern 16 of 25 in this row)  fmt #,##0
        values: BE=5272.49669
    BF  =IF(F7="Ongoing", BE7/$T$4, BE7)   <- as written in BF7  (pattern 17 of 25 in this row)  fmt #,##0
        values: BF=131812.4173
    BI  =BF7*((1-$T$4)^BG7)   <- as written in BI7  (pattern 18 of 25 in this row)  fmt #,##0
        values: BI=116619.1908
    BJ,BY,CA,CD  entered values: BJ=1, BY=0.85, CA=0.7, CD=0.15  fmt 0%
    BX  =(T7/BI7)/BJ7   <- as written in BX7  (pattern 19 of 25 in this row)  fmt [$$]#,##0.00
        values: BX=572.948582
    CC  =BX7/(BY7*CA7)   <- as written in CC7  (pattern 20 of 25 in this row)  fmt [$$]#,##0.00
        values: CC=962.9387933
    CJ  =CC7/(1+CD7)   <- as written in CJ7  (pattern 21 of 25 in this row)  fmt [$$]#,##0.00
        values: CJ=837.3380811
    CK  =CJ7*(1+CF7)   <- as written in CK7  (pattern 22 of 25 in this row)  fmt [$$]#,##0.00
        values: CK=837.3380811
    CL  =CK7   <- as written in CL7  (pattern 23 of 25 in this row)  fmt [$$]#,##0
        values: CL=837.3380811
    CM  =CL7*$CM$2   <- as written in CM7  (pattern 24 of 25 in this row)  fmt [$$]#,##0
        values: CM=2093.345203
    CN  =1000/CM7   <- as written in CN7  (pattern 25 of 25 in this row)  fmt #,##0.0
        values: CN=0.4777042977
    J:K,O,S,V:W,Y:AA,AC:AE,AH:AK,AM:AO,AQ,AS,AU,BB,BL:BO,BQ:BW,CF:CG,CI  EMPTY (no value, no formula)
[8] A="Teacher training" | B="Vicky" | C="Teacher training program - Sweden aid recipient" | D="Afghanistan" | E="Recipient country" | F="Ongoing" | K="Best guess" | M="Default" | Q="Cost per pupil average based on two estimates: CC and https://www.sciencedirect.com/science/article/pii/S0305750X18300287?via%3Dihub" | X="Bottom-up" | Z="Aiming to train 15,730 teachers and there is a student:teacher ratio of 48.79:1 (source)" | AE="Estimated 40% of teachers do not attend schools (source) 80% adherence to training (best guess)" | AW="Improvement in test scores: 0.13 SD https://files.eric.ed.gov/fulltext/ED599620.pdf 3ie's meta analysis found smaller effects: "(Early Grade Maths Assessment (EGMA): SMD = 0.04, 95% CI [-0.02, 0.11]; Geometry test: SMD = 0.07, 95% CI [0.01, 0.14]); Language arts: SMD = 0.08, 95% CI [0.02, 0.15])." (p380) Using lower-end estimate from most cited study on the income effects of improved test scores: …" | AZ="Using UN projection for 2035 https://www.macrotrends.net/global-metrics/countries/AFG/afghanistan/fertility-rate" | BD="This is what we modeled in the lesson plans CEA" | BH="Number of years from primary education to getting a job" | BK="Default" | BZ="Default" | CB="Afghanistan is a conflict zone which will make things for difficult" | CE="Positive health effects of increased education" | CH="Medium"
    G  =IF(F8="one-off policy change",$G$4,IF(F8="ongoing","ongoing",""))   <- as written in G8  (pattern 1 of 23 in this row)  fmt 0
        values: G=ongoing
    H,BG  entered values: H=32890171, BG=9  fmt #,##0
    I  =IF(D8="","",INDEX('NEW median salaries'!F:F,MATCH(D8,'NEW median salaries'!A:A,0)))   <- as written in I8  (pattern 2 of 23 in this row)  fmt [$$]#,##0
        values: I=7827.001811
    J,L,N  entered values: J=100000, L=200000, N=0  fmt [$$]#,##0
    P  =average(5.63,7.75)   <- as written in P8  (pattern 3 of 23 in this row)  fmt [$$]#,##0.00
        values: P=6.69
    R  =IF(L8="","",L8+N8+(AB8*P8))   <- as written in R8  (pattern 4 of 23 in this row)  fmt [$$]#,##0
        values: R=5334352.223
    T  =IF(G8="ongoing", J8 + R8/$T$4, J8 + R8*((1-(1-$T$4)^(G8))/($T$4)))   <- as written in T8  (pattern 5 of 23 in this row)  fmt [$$]#,##0
        values: T=133458805.6
    U  =IF(T8="","",IF(G8="ongoing", P8*Y8/$T$4, P8*Y8*((1-(1-$T$4)^(G8))/($T$4)))/T8)   <- as written in U8  (pattern 6 of 23 in this row)  fmt 0%
        values: U=0.961785961
    Y  =15730*48.79   <- as written in Y8  (pattern 7 of 23 in this row)  fmt #,##0
        values: Y=767466.7
    AB  =Y8   <- as written in AB8  (pattern 8 of 23 in this row)  fmt #,##0
        values: AB=767466.7
    AD  =(1-40%)*0.8   <- as written in AD8  (pattern 9 of 23 in this row)  fmt 0%
        values: AD=0.48
    AF  =AB8*AD8   <- as written in AF8  (pattern 10 of 23 in this row)  fmt #,##0
        values: AF=368384.016
    AV  =10%*AVERAGE(0.13,0.04,0.07,0.08)   <- as written in AV8  (pattern 11 of 23 in this row)  fmt 0.00%
        values: AV=0.008
    AX  entered values: AX=2.798  fmt #,##0.00
    AY  =(AX8+2)/1.5   <- as written in AY8  (pattern 12 of 23 in this row)  fmt #,##0.00
        values: AY=3.198666667
    BA  =IF(X8="Bottom-up",AF8,AL8)*LOG(1+AV8, 2) *AY8   <- as written in BA8  (pattern 13 of 23 in this row)  fmt #,##0
        values: BA=13545.74431
    BC  entered values: BC=30
    BE  =(BA8)*((1-(1-$T$4)^(BC8))/($T$4))   <- as written in BE8  (pattern 14 of 23 in this row)  fmt #,##0
        values: BE=239130.5953
    BF  =IF(F8="Ongoing", BE8/$T$4, BE8)   <- as written in BF8  (pattern 15 of 23 in this row)  fmt #,##0
        values: BF=5978264.883
    BI  =BF8*((1-$T$4)^BG8)   <- as written in BI8  (pattern 16 of 23 in this row)  fmt #,##0
        values: BI=4140151.668
    BJ,BY,CA,CD  entered values: BJ=1, BY=0.85, CA=0.7, CD=0.15  fmt 0%
    BX  =(T8/BI8)/BJ8   <- as written in BX8  (pattern 17 of 23 in this row)  fmt [$$]#,##0.00
        values: BX=32.23524554
    CC  =BX8/(BY8*CA8)   <- as written in CC8  (pattern 18 of 23 in this row)  fmt [$$]#,##0.00
        values: CC=54.17688326
    CJ  =CC8/(1+CD8)   <- as written in CJ8  (pattern 19 of 23 in this row)  fmt [$$]#,##0.00
        values: CJ=47.11033327
    CK  =CJ8*(1+CF8)   <- as written in CK8  (pattern 20 of 23 in this row)  fmt [$$]#,##0.00
        values: CK=47.11033327
    CL  =CK8   <- as written in CL8  (pattern 21 of 23 in this row)  fmt [$$]#,##0
        values: CL=47.11033327
    CM  =CL8*$CM$2   <- as written in CM8  (pattern 22 of 23 in this row)  fmt [$$]#,##0
        values: CM=117.7758332
    CN  =1000/CM8   <- as written in CN8  (pattern 23 of 23 in this row)  fmt #,##0.0
        values: CN=8.490706226
    O,S,V:W,AA,AC,AG:AU,BB,BL:BW,CF:CG,CI  EMPTY (no value, no formula)
[9] A="Vocational education programs" | B="Vicky" | C="Vocational education programs in Tonga" | D="Tonga" | E="Recipient country" | F="Ongoing" | K="Best guess" | M="Default" | Q="1,500 Yuan (p31) to USD" | X="Bottom-up" | AC="Same reach at STEP in Ethiopia (source)" | AE="Same as STEP in Ethiopia (source)" | AW="Weighted average of many estimates: 0 or negative from China (source, p9) 19.6% income increase, 10% income increase, 150% income increase from Australia aid review of TVET (source, p71) 12-15% income increase from medium-low quality studies in systematic review (source) 0 from Ethiopia impact assessment (source) Improvement in test scores of 0.4 SDs (source) -> Income increase of 4% using Hanushe…" | AZ="Using UN projection for 2035 https://www.macrotrends.net/global-metrics/countries/TON/tonga/fertility-rate" | BD="As above" | BZ="Very low quality studies" | CB="Default" | CE="Positive health effects of increased education" | CH="High"
    G  =IF(F9="one-off policy change",$G$4,IF(F9="ongoing","ongoing",""))   <- as written in G9  (pattern 1 of 20 in this row)  fmt 0
        values: G=ongoing
    H,AB,BG  entered values: H=100179, AB=4700, BG=3  fmt #,##0
    I  =IF(D9="","",INDEX('NEW median salaries'!F:F,MATCH(D9,'NEW median salaries'!A:A,0)))   <- as written in I9  (pattern 2 of 20 in this row)  fmt [$$]#,##0
        values: I=6525.566857
    J,L  entered values: J=100000, L=200000  fmt [$$]#,##0
    N  =50000+(5*I9)   <- as written in N9  (pattern 3 of 20 in this row)  fmt [$$]#,##0
        values: N=82627.83428
    P  entered values: P=206.35  fmt [$$]#,##0.00
    R  =IF(L9="","",L9+N9+(AB9*P9))   <- as written in R9  (pattern 4 of 20 in this row)  fmt [$$]#,##0
        values: R=1252472.834
    T  =IF(G9="ongoing", J9 + R9/$T$4, J9 + R9*((1-(1-$T$4)^(G9))/($T$4)))   <- as written in T9  (pattern 5 of 20 in this row)  fmt [$$]#,##0
        values: T=31411820.86
    U  =IF(T9="","",IF(G9="ongoing", P9*AB9/$T$4, P9*AB9*((1-(1-$T$4)^(G9))/($T$4)))/T9)   <- as written in U9  (pattern 6 of 20 in this row)  fmt 0%
        values: U=0.7718790041
    AD,BJ,BY,CA,CD  entered values: AD=0.42, BJ=0.4, BY=0.4, CA=0.85, CD=0.15  fmt 0%
    AF  =AB9*AD9   <- as written in AF9  (pattern 7 of 20 in this row)  fmt #,##0
        values: AF=1974
    AV  =0.8*0+0.2*AVERAGE(19.6%,10%,12%,15%,4%)   <- as written in AV9  (pattern 8 of 20 in this row)  fmt 0.00%
        values: AV=0.02424
    AX  entered values: AX=3.039  fmt #,##0.00
    AY  =(AX9+2)/1.5   <- as written in AY9  (pattern 9 of 20 in this row)  fmt #,##0.00
        values: AY=3.359333333
    BA  =IF(X9="Bottom-up",AF9,AL9)*LOG(1+AV9, 2) *AY9   <- as written in BA9  (pattern 10 of 20 in this row)  fmt #,##0
        values: BA=229.1374921
    BC  entered values: BC=30
    BE  =(BA9)*((1-(1-$T$4)^(BC9))/($T$4))   <- as written in BE9  (pattern 11 of 20 in this row)  fmt #,##0
        values: BE=4045.092217
    BF  =IF(F9="Ongoing", BE9/$T$4, BE9)   <- as written in BF9  (pattern 12 of 20 in this row)  fmt #,##0
        values: BF=101127.3054
    BI  =BF9*((1-$T$4)^BG9)   <- as written in BI9  (pattern 13 of 20 in this row)  fmt #,##0
        values: BI=89470.9677
    BX  =(T9/BI9)/BJ9   <- as written in BX9  (pattern 14 of 20 in this row)  fmt [$$]#,##0.00
        values: BX=877.709878
    CC  =BX9/(BY9*CA9)   <- as written in CC9  (pattern 15 of 20 in this row)  fmt [$$]#,##0.00
        values: CC=2581.499641
    CJ  =CC9/(1+CD9)   <- as written in CJ9  (pattern 16 of 20 in this row)  fmt [$$]#,##0.00
        values: CJ=2244.782297
    CK  =CJ9*(1+CF9)   <- as written in CK9  (pattern 17 of 20 in this row)  fmt [$$]#,##0.00
        values: CK=2244.782297
    CL  =CK9   <- as written in CL9  (pattern 18 of 20 in this row)  fmt [$$]#,##0
        values: CL=2244.782297
    CM  =CL9*$CM$2   <- as written in CM9  (pattern 19 of 20 in this row)  fmt [$$]#,##0
        values: CM=5611.955741
    CN  =1000/CM9   <- as written in CN9  (pattern 20 of 20 in this row)  fmt #,##0.0
        values: CN=0.178190999
    O,S,V:W,Y:AA,AG:AU,BB,BH,BK:BW,CF:CG,CI  EMPTY (no value, no formula)
[10]
    U  =IF(T10="","",IF(G10="ongoing", P10*AB10/$T$4, P10*AB10*((1-(1-$T$4)^(G10))/($T$4)))/T10)   <- as written in U10  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X10="Bottom-up",AF10,AL10)*LOG(1+AV10, 2) *AY10   <- as written in BA10  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA10)*((1-(1-$T$4)^(BC10))/($T$4))   <- as written in BE10  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F10="Ongoing", BE10/$T$4, BE10)   <- as written in BF10  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF10*((1-$T$4)^BG10)   <- as written in BI10  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T10/BI10)/BJ10   <- as written in BX10  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX10/(BY10*CA10)   <- as written in CC10  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC10/(1+CD10)   <- as written in CJ10  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ10*(1+CF10)   <- as written in CK10  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK10   <- as written in CL10  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL10*$CM$2   <- as written in CM10  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM10   <- as written in CN10  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[11]
    U  =IF(T11="","",IF(G11="ongoing", P11*AB11/$T$4, P11*AB11*((1-(1-$T$4)^(G11))/($T$4)))/T11)   <- as written in U11  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X11="Bottom-up",AF11,AL11)*LOG(1+AV11, 2) *AY11   <- as written in BA11  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA11)*((1-(1-$T$4)^(BC11))/($T$4))   <- as written in BE11  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F11="Ongoing", BE11/$T$4, BE11)   <- as written in BF11  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF11*((1-$T$4)^BG11)   <- as written in BI11  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T11/BI11)/BJ11   <- as written in BX11  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX11/(BY11*CA11)   <- as written in CC11  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC11/(1+CD11)   <- as written in CJ11  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ11*(1+CF11)   <- as written in CK11  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK11   <- as written in CL11  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL11*$CM$2   <- as written in CM11  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM11   <- as written in CN11  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[12]
    U  =IF(T12="","",IF(G12="ongoing", P12*AB12/$T$4, P12*AB12*((1-(1-$T$4)^(G12))/($T$4)))/T12)   <- as written in U12  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X12="Bottom-up",AF12,AL12)*LOG(1+AV12, 2) *AY12   <- as written in BA12  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA12)*((1-(1-$T$4)^(BC12))/($T$4))   <- as written in BE12  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F12="Ongoing", BE12/$T$4, BE12)   <- as written in BF12  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF12*((1-$T$4)^BG12)   <- as written in BI12  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T12/BI12)/BJ12   <- as written in BX12  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX12/(BY12*CA12)   <- as written in CC12  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC12/(1+CD12)   <- as written in CJ12  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ12*(1+CF12)   <- as written in CK12  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK12   <- as written in CL12  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL12*$CM$2   <- as written in CM12  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM12   <- as written in CN12  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[13]
    U  =IF(T13="","",IF(G13="ongoing", P13*AB13/$T$4, P13*AB13*((1-(1-$T$4)^(G13))/($T$4)))/T13)   <- as written in U13  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X13="Bottom-up",AF13,AL13)*LOG(1+AV13, 2) *AY13   <- as written in BA13  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA13)*((1-(1-$T$4)^(BC13))/($T$4))   <- as written in BE13  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F13="Ongoing", BE13/$T$4, BE13)   <- as written in BF13  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF13*((1-$T$4)^BG13)   <- as written in BI13  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T13/BI13)/BJ13   <- as written in BX13  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX13/(BY13*CA13)   <- as written in CC13  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC13/(1+CD13)   <- as written in CJ13  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ13*(1+CF13)   <- as written in CK13  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK13   <- as written in CL13  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL13*$CM$2   <- as written in CM13  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM13   <- as written in CN13  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[14]
    U  =IF(T14="","",IF(G14="ongoing", P14*AB14/$T$4, P14*AB14*((1-(1-$T$4)^(G14))/($T$4)))/T14)   <- as written in U14  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X14="Bottom-up",AF14,AL14)*LOG(1+AV14, 2) *AY14   <- as written in BA14  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA14)*((1-(1-$T$4)^(BC14))/($T$4))   <- as written in BE14  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F14="Ongoing", BE14/$T$4, BE14)   <- as written in BF14  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF14*((1-$T$4)^BG14)   <- as written in BI14  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T14/BI14)/BJ14   <- as written in BX14  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX14/(BY14*CA14)   <- as written in CC14  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC14/(1+CD14)   <- as written in CJ14  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ14*(1+CF14)   <- as written in CK14  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK14   <- as written in CL14  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL14*$CM$2   <- as written in CM14  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM14   <- as written in CN14  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[15]
    U  =IF(T15="","",IF(G15="ongoing", P15*AB15/$T$4, P15*AB15*((1-(1-$T$4)^(G15))/($T$4)))/T15)   <- as written in U15  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X15="Bottom-up",AF15,AL15)*LOG(1+AV15, 2) *AY15   <- as written in BA15  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA15)*((1-(1-$T$4)^(BC15))/($T$4))   <- as written in BE15  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F15="Ongoing", BE15/$T$4, BE15)   <- as written in BF15  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF15*((1-$T$4)^BG15)   <- as written in BI15  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T15/BI15)/BJ15   <- as written in BX15  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX15/(BY15*CA15)   <- as written in CC15  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC15/(1+CD15)   <- as written in CJ15  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ15*(1+CF15)   <- as written in CK15  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK15   <- as written in CL15  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL15*$CM$2   <- as written in CM15  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM15   <- as written in CN15  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[16]
    U  =IF(T16="","",IF(G16="ongoing", P16*AB16/$T$4, P16*AB16*((1-(1-$T$4)^(G16))/($T$4)))/T16)   <- as written in U16  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X16="Bottom-up",AF16,AL16)*LOG(1+AV16, 2) *AY16   <- as written in BA16  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA16)*((1-(1-$T$4)^(BC16))/($T$4))   <- as written in BE16  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F16="Ongoing", BE16/$T$4, BE16)   <- as written in BF16  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF16*((1-$T$4)^BG16)   <- as written in BI16  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T16/BI16)/BJ16   <- as written in BX16  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX16/(BY16*CA16)   <- as written in CC16  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC16/(1+CD16)   <- as written in CJ16  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ16*(1+CF16)   <- as written in CK16  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK16   <- as written in CL16  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL16*$CM$2   <- as written in CM16  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM16   <- as written in CN16  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[17]
    U  =IF(T17="","",IF(G17="ongoing", P17*AB17/$T$4, P17*AB17*((1-(1-$T$4)^(G17))/($T$4)))/T17)   <- as written in U17  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X17="Bottom-up",AF17,AL17)*LOG(1+AV17, 2) *AY17   <- as written in BA17  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA17)*((1-(1-$T$4)^(BC17))/($T$4))   <- as written in BE17  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F17="Ongoing", BE17/$T$4, BE17)   <- as written in BF17  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF17*((1-$T$4)^BG17)   <- as written in BI17  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T17/BI17)/BJ17   <- as written in BX17  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX17/(BY17*CA17)   <- as written in CC17  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC17/(1+CD17)   <- as written in CJ17  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ17*(1+CF17)   <- as written in CK17  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK17   <- as written in CL17  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL17*$CM$2   <- as written in CM17  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM17   <- as written in CN17  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[18]
    U  =IF(T18="","",IF(G18="ongoing", P18*AB18/$T$4, P18*AB18*((1-(1-$T$4)^(G18))/($T$4)))/T18)   <- as written in U18  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X18="Bottom-up",AF18,AL18)*LOG(1+AV18, 2) *AY18   <- as written in BA18  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA18)*((1-(1-$T$4)^(BC18))/($T$4))   <- as written in BE18  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F18="Ongoing", BE18/$T$4, BE18)   <- as written in BF18  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF18*((1-$T$4)^BG18)   <- as written in BI18  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T18/BI18)/BJ18   <- as written in BX18  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX18/(BY18*CA18)   <- as written in CC18  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC18/(1+CD18)   <- as written in CJ18  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ18*(1+CF18)   <- as written in CK18  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK18   <- as written in CL18  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL18*$CM$2   <- as written in CM18  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM18   <- as written in CN18  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
[19]
    U  =IF(T19="","",IF(G19="ongoing", P19*AB19/$T$4, P19*AB19*((1-(1-$T$4)^(G19))/($T$4)))/T19)   <- as written in U19  (pattern 1 of 12 in this row)  fmt 0%
        values: U=
    BA  =IF(X19="Bottom-up",AF19,AL19)*LOG(1+AV19, 2) *AY19   <- as written in BA19  (pattern 2 of 12 in this row)  fmt #,##0
        values: BA=0
    BE  =(BA19)*((1-(1-$T$4)^(BC19))/($T$4))   <- as written in BE19  (pattern 3 of 12 in this row)  fmt #,##0
        values: BE=0
    BF  =IF(F19="Ongoing", BE19/$T$4, BE19)   <- as written in BF19  (pattern 4 of 12 in this row)  fmt #,##0
        values: BF=0
    BI  =BF19*((1-$T$4)^BG19)   <- as written in BI19  (pattern 5 of 12 in this row)  fmt #,##0
        values: BI=0
    BX  =(T19/BI19)/BJ19   <- as written in BX19  (pattern 6 of 12 in this row)  fmt [$$]#,##0.00
        values: BX=#DIV/0!
    CC  =BX19/(BY19*CA19)   <- as written in CC19  (pattern 7 of 12 in this row)  fmt [$$]#,##0.00
        values: CC=#DIV/0!
    CJ  =CC19/(1+CD19)   <- as written in CJ19  (pattern 8 of 12 in this row)  fmt [$$]#,##0.00
        values: CJ=#DIV/0!
    CK  =CJ19*(1+CF19)   <- as written in CK19  (pattern 9 of 12 in this row)  fmt [$$]#,##0.00
        values: CK=#DIV/0!
    CL  =CK19   <- as written in CL19  (pattern 10 of 12 in this row)  fmt [$$]#,##0
        values: CL=#DIV/0!
    CM  =CL19*$CM$2   <- as written in CM19  (pattern 11 of 12 in this row)  fmt [$$]#,##0
        values: CM=#DIV/0!
    CN  =1000/CM19   <- as written in CN19  (pattern 12 of 12 in this row)  fmt #,##0.0
        values: CN=#DIV/0!
    V:AZ,BB:BD,BG:BH,BJ:BW,BY:CB,CD:CI  EMPTY (no value, no formula)
```
