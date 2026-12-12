# Parameters

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameters Sheet" | B="Ajeya" | C="Andrew" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="Josh" | J="Natalie" | K="Rebecca" | L="Sophie" | M="Tim" | N="Anyone"
    O:X  entered values: O=1, P=2, Q=3, R=4, S=5, T=1, U=2, V=3, W=4, X=5
[2] A="Shared"
[3] A="Discount rate" [note] | T="Based on general returns to investment" | U="Low-end of commonly used discount rates" | V="No discount"
    B  =1.5%   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.015
    C:E,G:M,O:Q  entered values: C=0.03, D=0.02, E=0.015, G=0.03, H=0.02, I=0.03, J=0.03, K=0.02, L=0.05, M=0.015, O=0.05, P=0.015, Q=0  fmt 0.0%
    F  entered values: F=0.03  fmt 0%
    Y  =HYPERLINK("https://docs.google.com/document/d/1_NhuiqbcdITySX8_fuU_RTJ3fXfQWoiLFL6_yIw97SQ/edit?usp=sharing","Former Research Analyst Emma Trefethen wrote an internal document about discount rates that many staff found very helpful. You can view it here.")   <- as written in Y3  (pattern 2 of 2 in this row)
        values: Y=Former Research Analyst Emma Trefethen w…
    N,R:S,W:X  EMPTY (no value, no formula)
[5] A="Deworming - General"
[6] A="Treatment effect of deworming on ln(consumption)" [note] | T="Baird et al. 2015, Table 4 Pg 44. Note, this is using Intention-to-Treat effect rather than calculating a Treatment-on-the-Treated effect due to externalities complicating calculation of ToT effects. "The ITT approach is also attractive since previous research showed that untreated respondents within treatment communities experienced significant health and education gains (Miguel and Kremer 2004),…" | U="From a full-sample a regression of total non-agricultural income—not just wage earnings of wage earners. Note that this finding is not significant at a 0.1 significance level. Row 3 of Table IV in Baird et al. 2016 shows an increase in income of $112 over a control group mean of $749. Ln(1+112/749)=.139."
    B:M,O:P  entered values: B=0.13989, C=0.139, D=0.139, E=0.139, F=0.13989, G=0.14, H=0.139, I=0.14, J=0.139, K=0.139, L=0.13989, M=0.139, O=0.269, P=0.139  fmt #,##0.00
    N  EMPTY (no value, no formula)
[7] A="Multiplier for resource sharing within households" [note] | T="Intuitive judgments of household size and income, since we don't have data on these. 1 conservatively assumes only the recipient of deworming benefits (no other household members)." | U="Assumes one additional person (e.g. a child) has the same proportional increase in income." | V="Arbitrary in between guess, e.g. perhaps accounting for it child leaving household or contributing to household income."
    B:K,M,O:Q  entered values: B=2.2, C=2, D=2.2, E=2, F=2, G=2, H=2.2, I=2.2, J=2.2, K=1.7, M=2.2, O=1, P=2, Q=1.4  fmt #,##0.0
    L  =4.337365/2   <- as written in L7  fmt #,##0.0
        values: L=2.1686825
    N  EMPTY (no value, no formula)
[8] A="Replicability adjustment for deworming" [note] | T="Rough midpoint of next two options" | U="Lower end of Ioannidis 2005's theoretical replicability (Table 4 in http://www.plosmedicine.org/article/info:doi/10.1371/journal.pmed.0020124): "Underpowered but well-performed Phase I/II RCT"" | V="High end of Ioannidis 2005's theoretical replicability (Table 4 in http://www.plosmedicine.org/article/info:doi/10.1371/journal.pmed.0020124): "Adequately powered RCT with little bias and 1:1 pre-study odds""
    B:M,O:Q  entered values: B=0.2, C=0.15, D=0.1, E=0.1, F=0.2, G=0.5, H=0.2, I=0.12, J=0.17, K=0.1, L=0.04, M=0.23, O=0.5, P=0.23, Q=0.85  fmt 0%
    N  EMPTY (no value, no formula)
[9] A="Adjustment for years of treatment in Baird et al. vs. years of treatment in charities' programs" [note] | T="Assumes that every year of deworming is as beneficial as each year in the study" | U="Arbitrary middle assumption - assumes that the average year of deworming is 80% as beneficial as each year in the study" | V="Assumes that SCI deworms each child for 10 years, but that only 2.41 (# years in study) are needed to realize benefits (2.41 years from Baird et al 2015, Pg 7) and future years will not result in additional benefits."
    B  =50%   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.5
    C:K,M,O:P  entered values: C=0.5, D=0.7, E=0.75, F=0.5, G=0.5, H=0.65, I=0.5, J=0.5, K=0.5, M=0.5, O=1, P=0.8  fmt 0%
    L  =(1.68+2.41)/10   <- as written in L9  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.409
    Q  =O15/10   <- as written in Q9  (pattern 3 of 3 in this row)  fmt 0.0%
        values: Q=0.241
    N  EMPTY (no value, no formula)
[10] A="Adjustment for El Niño" [note] | T="We estimate this magnitude by taking the ratio between the baseline prevalence of any moderate-heavy infection in 1998 (.37 from p. 168) and 1999 (.52 from pg 173), without any adjustment for potential externalities affecting the 1999 prevalence (See Miguel and Kremer 2004)." | U="We adjust our first option by using an odds ratio, which we believe may be appropriate given that this adjustment is based on prevalence and the appropriate adjustment for intensity may be more extreme."
    B  =71%   <- as written in B10  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.71
    C  =O10   <- as written in C10  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.7115384615
    D:I,M  entered values: D=0.7115, E=0.7115, F=0.7115, G=0.5421245421, H=0.71, I=0.7115, M=0.7115  fmt 0%
    J,O  =0.37/0.52   <- as written in J10  (pattern 3 of 7 in this row)  fmt 0%
        values: J=0.7115384615, O=0.7115384615
    K  =O10   <- as written in K10  (pattern 4 of 7 in this row)  fmt 0%
        values: K=0.7115384615
    L  =AVERAGE(E10,J10,C10)   <- as written in L10  (pattern 5 of 7 in this row)  fmt 0%
        values: L=0.711525641
    P  =(0.37/(1-0.37))/(0.52/(1-0.52))   <- as written in P10  (pattern 6 of 7 in this row)  fmt 0.00%
        values: P=0.5421245421
    Y  =HYPERLINK("http://www.givewell.org/international/technical/programs/deworming/reanalysis#External_validity","GiveWell's discussion of the El Niño event during Miguel and Kremer's trial")   <- as written in Y10  (pattern 7 of 7 in this row)
        values: Y=GiveWell's discussion of the El Niño eve…
    N,Q:S,V:X  EMPTY (no value, no formula)
[11] A="Duration of long term benefits of deworming (in years)" [note] | T="Between pessimistic and optimistic" | U="Pessimistic (although not extremely so - wage effects from Baird et al. 2012 were only measured at a single time), assumes wage benefits for workers only last one decade." | V="Optimistic, assumes benefits persist throughout the worker's career. Used in Worms at Work spreadsheet"
    B:J,M  entered values: B=25, C=25, D=40, E=45, F=40, G=20, H=30, I=30, J=40, M=25  fmt #,##0
    K  =Q11   <- as written in K11  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=40
    L  =AVERAGE(E11,J11,C11,10)   <- as written in L11  (pattern 2 of 2 in this row)  fmt #,##0
        values: L=30
    O  entered values: O=25  fmt 0
    P:Q  entered values: P=10, Q=40
    N  EMPTY (no value, no formula)
[12] A="Average number of years between deworming and the beginning of long term benefits" [note] | T="Approximate number of years between the start of the deworming program in Miguel and Kremer 2004 and the Baird et al. 2012 follow-up that found long term benefits (see Baird et al. 2012, Pg 1; "Ten years after the start of the program")" | U="Difference between the average age of children dewormed in Miguel and Kremer 2004 (12.0, see Baird et al. 2012, Pg 49) and hypothesized age of starting work of ~17." | V="Guess based on the approximate number of years between deworming in Miguel and Kremer 2004 and the Baird et al. 2012 follow-up that found long term benefits (approximately 10 years), but adjusted downwards since the length of time between deworming and the start of work may be closer to five years (the average age of dewormed children in Miguel and Kremer was 12.0, see Baird et al. 2012, Pg 49)."
    B:M  entered values: B=8, C=8, D=5, E=8, F=8, G=5, H=5, I=7.5, J=8, K=8, L=5, M=5  fmt #,##0
    O:Q  entered values: O=10, P=5, Q=8
    Y  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/Interventions/Deworming/MK%20Reanalysis/KLPS-Labor_2012-08-05.pdf","Baird et al. 2012")   <- as written in Y12
        values: Y=Baird et al. 2012
    N,R:S,X  EMPTY (no value, no formula)
[13] A="Proportion of dewormed children that benefited from long-term gains in Baird et al." [note] | T="Baird et al 2012 only found a lasting effect in the group of 16.6% of people that ended up working for wages as adults" | U="100% is an appropriate input if you are using the full sample treatment effect on non-agricultural income or the preliminary treatment effect from the unpublished Baird update."
    B:M  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=0.75, K=1, L=1, M=1  fmt 0%
    O:P  entered values: O=0.166, P=1  fmt 0.0%
    N  EMPTY (no value, no formula)
[14] A="Deworming alternate funders adjustment" [note] | T="Best guess. GiveWell does not expect that funding our deworming charities will significantly affect other funders in the short-term."
    B:J,M,O  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, M=0.8913, O=0.95  fmt 0%
    K  =O14   <- as written in K14  (pattern 1 of 2 in this row)  fmt 0%
        values: K=0.95
    L  =O14   <- as written in L14  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.95
    N  EMPTY (no value, no formula)
[15] A="Additional years of treatment assigned to Baird's treatment group" [note] | T="Baird et al 2015, Pg 7"
    B:C,E:H,J,M  entered values: B=2.41, C=2.41, E=2.41, F=2.41, G=2.41, H=2.41, J=2.41, M=2.41  fmt #,##0.00
    D  =O15   <- as written in D15  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: D=2.41
    I,O  entered values: I=2.41, O=2.41
    K  =O15   <- as written in K15  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: K=2.41
    L  =O15   <- as written in L15  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: L=2.41
    N  EMPTY (no value, no formula)
[17] A="Schistosomiasis Control Initiative"
[18] A="Worm intensity adjustment - SCI" [note] | T="We average four different comparisons between SCI and M&K: options 2 and 3 (described in following cells) and the same approach as those two options applied to only hookworm and schisto. To see the underlying data, calculations and additional notes, see Intensity of Worms sheet." | U="Ratio of the average intensity level (normalized to M&K moderate intensity threshold) for each infection type in SCI's recent program areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms. Of all our variations of comparing SCI to M&K, this is the least favorable to SCI." | V="Ratio of the average prevalence level for each infection type in SCI's recent program areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms." | W="Same basic approach as Option 1 (averaging across four different comparisons), but first calculating the ratio of each infection type, and then taking the average. This approach may be preferred in certain cases, for example, if one believed all of the effect was due to a single infection type but was uncertain which (so applied equal weights to get an expected value). To see the underlying data, …" | X="Schistosomiasis intensity" | Y=""Intensity of Worms" sheet"
    B:C,E:H,M  entered values: B=0.184415146, C=0.2, E=0.0896, F=0.112309866, G=0.18, H=0.1679, M=0.121  fmt 0%
    D  =O18   <- as written in D18  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.120988483
    I:J,O:S  entered values: I=0.120988483, J=0.2, O=0.120988483, P=0.1003304715, Q=0.1226371437, R=0.1679247964, S=0.1844151459  fmt 0.00%
    K  =P18   <- as written in K18  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.1003304715
    L  =C18   <- as written in L18  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.2
    N  EMPTY (no value, no formula)
[19] A="Leverage (dollars of impact per dollar spent) - SCI" [note] | T="It is unclear to what extent SCI leverages government funds, if at all. (Note that the cost per treatment alternatives above allow for different perspectives on whether to count drug donations or government in-kind costs.)"
    B:C,E:M,O  entered values: B=1, C=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, O=1  fmt 0%
    D  =O19   <- as written in D19  fmt 0%
        values: D=1
    N  EMPTY (no value, no formula)
[20] A="Cost per person dewormed (per year) - SCI" | T="GiveWell's best guess—excludes the Value assigned to drugs and discounts government contributions by 50%" | U="GiveWell estimate of total cost per treatment for SCI's recent programs, including drug costs and assuming government contributions (e.g. teacher time) account for 30% of total cost. See GiveWell analysis of SCI's cost per treatment" | V="Excluding the cost of drugs (which are often donated) and in-kind government contributions to the programs" | W="Including drug costs, but excluding government costs" | X="Excluding drugs, including government costs"
    B,E,G:H,M,S  entered values: B=0.67, E=0.67, G=0.67, H=0.84, M=0.67, S=0.84  fmt "$"#,##0.00
    C  =O20   <- as written in C20  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: C=0.67
    D  =Q20   <- as written in D20  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: D=0.49
    F,I:J,O:R  entered values: F=0.67, I=0.67, J=0.67, O=0.67, P=1.19, Q=0.49, R=0.83  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
    K  =P20   <- as written in K20  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: K=1.19
    L  =S20   <- as written in L20  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: L=0.84
    Y  =HYPERLINK("http://www.givewell.org/international/top-charities/schistosomiasis-control-initiative#What_do_you_get_for_your_dollar","SCI Review — What do you get for your dollar?")   <- as written in Y20  (pattern 5 of 5 in this row)
        values: Y=SCI Review — What do you get for your do…
    N  EMPTY (no value, no formula)
[21] A="Adjustment for benefit varying by treatment frequency - SCI" [note] | T="See note for corresponding parameter for DtW. We are unsure to what degree this impact may be relevant to SCI but using DtW adjustments may be plausible. Note, recommended treatment frequency for schisto is lower than for STH."
    B:K,M,O  entered values: B=1, C=1, D=0.77, E=0.9, F=1, G=0.81, H=1, I=1, J=1, K=1, M=1, O=1  fmt 0%
    L  =K21   <- as written in L21  (pattern 1 of 2 in this row)  fmt 0%
        values: L=1
    P:R  =P26   <- as written in P21  (pattern 2 of 2 in this row)  fmt 0%
        values: P=0.81, Q=0.77, R=0.71
    N  EMPTY (no value, no formula)
[22] A="Proportion of deworming going to children - SCI" [note] | T="Best guess. Proportion of people treated who are children according to the most recent data we have from SCI. Data was only available for about half of the people treated. Based on data from givewell.org/files/DWDA%202009/SCI/GLO_Treatment_numbers_2015-2016_All_countries_for_Givewell_02092016.xlsx"
    B,D,F,H:J,O  entered values: B=0.85, D=0.83, F=0.8535, H=0.85, I=0.85, J=0.85, O=0.8535  fmt 0%
    C  =O22   <- as written in C22  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.8535
    E,G,M  entered values: E=0.8535, G=0.8535, M=0.85  fmt 0.00%
    K  =O22   <- as written in K22  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.8535
    L  =O22   <- as written in L22  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.8535
    N  EMPTY (no value, no formula)
[24] A="Deworm The World"
[25] A="Worm intensity adjustment - DtW" [note] | T="We average four different comparisons between Deworm the World and M&K: options 2 and 3 (described in following cells) and the same approach as those two options applied to only hookworm and schisto. To see the underlying data, calculations and additional notes, see Intensity of Worms." | U="Ratio of the average intensity level (normalized to M&K moderate intensity threshold) for each infection type in Deworm the World's India programs areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms." | V="(Of all our variations of comparing Deworm the World to M&K, this is the most favorable to DtW.) Ratio of the average prevalence level for each infection type in Deworm the World's India program areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms." | W="Same basic approach as Option 1 (averaging across four different comparisons), but first calculating the ratio of each infection type, and then taking the average. This approach may be preferred in certain cases, for example, if one believed all of the effect was due to a single infection type but was uncertain which (so applied equal weights to get an expected value). To see the underlying data, …" | X="Schistosomiasis intensity" | Y=""Intensity of Worms" sheet"
    B:D,F:K,M  entered values: B=0.153827555, C=0.17, D=0.12, F=0.1235408526, G=0.09, H=0.2145, I=0.17, J=0.17, K=0.09, M=0.1  fmt 0%
    E  =F25   <- as written in E25  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.1235408526
    L  =C25   <- as written in L25  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.17
    O:S  entered values: O=0.2521635618, P=0.2617548335, Q=0.3247218314, R=0.2155960126, S=0.01832874425  fmt 0.00%
    N  EMPTY (no value, no formula)
[26] A="Adjustment for benefit varying by treatment frequency - DtW" [note] | T="Suggested values: 81%, 77%, or 71%, based on whether you think the second treatment round per year in a high-prevalence area is responsible for 1/4, 1/3, or 1/2 of the total effect of twice annual treatments in that area. The suggested values are based partly on assumptions about DTW's work in future areas, and partly on DTW's past work in India." [note]
    B,D:K,M,O:R  entered values: B=0.81, D=0.77, E=0.9, F=1, G=0.81, H=0.81, I=1, J=1, K=1, M=1, O=1, P=0.81, Q=0.77, R=0.71  fmt 0%
    C  =P26   <- as written in C26  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.81
    L  =AVERAGE(P26,C26,J26)   <- as written in L26  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.8733333333
    Y  =HYPERLINK("http://www.givewell.org/international/top-charities/deworm-world-initiative#comparison","Deworm The World Review — Is the program targeted at areas of need?")   <- as written in Y26  (pattern 3 of 3 in this row)
        values: Y=Deworm The World Review — Is the program…
    N,S,U:X  EMPTY (no value, no formula)
[27] A="Leverage (dollars of impact per dollar spent) - DtW" [note] | T="Best guess, based on impression that for future distributions Deworm the World will not have significant leverage opportunities." | U="GiveWell estimate of leverage DtW achieved through influencing India to conduct national deworming in states that DtW didn't directly work (assuming that DtW deserves 25% of the credit for deworming in new states). See DtWl NDD leverage (unpublished)." | V="Same, assuming 10% credit" | W="Same, assuming 50% credit"
    B,D:K,M,O:R  entered values: B=1, D=1, E=1.17, F=1, G=1, H=1.17, I=1, J=1.1, K=1, M=1.17, O=1, P=1.17, Q=1.07, R=1.35  fmt 0%
    C  =O27   <- as written in C27  (pattern 1 of 3 in this row)  fmt 0%
        values: C=1
    L  =O27   <- as written in L27  (pattern 2 of 3 in this row)  fmt 0%
        values: L=1
    Y  =HYPERLINK("http://www.givewell.org/international/top-charities/deworm-world-initiative#leverage","Deworm The World Review — Leverage")   <- as written in Y27  (pattern 3 of 3 in this row)
        values: Y=Deworm The World Review — Leverage
    N,S,X  EMPTY (no value, no formula)
[28] A="Proportion of deworming going to children - DtW" [note] | T="Deworm the World's programs target children. Adults are sometimes treated, but as far as we know, our cost per treatment estimates are based only on the number of children treated and include the total costs (so no further adjustment is needed)." | U="Rough estimate based on the fact that Deworm the World treats indiviudals ages 2-18 in Kenya and some adults. Treatments for individuals under 5 or over 15 may not lead to long term benefits. We do not have data on what percentage of treatments go to children, but Deworm the World told us it primarily targets 5-15 year olds and that very few adults receive deworming treatments."
    B,D:K,M,O:P  entered values: B=1, D=1, E=0.9, F=1, G=1, H=1, I=1, J=1, K=1, M=1, O=1, P=0.9  fmt 0%
    C  =O28   <- as written in C28  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1
    L  =O28   <- as written in L28  (pattern 2 of 2 in this row)  fmt 0%
        values: L=1
    N  EMPTY (no value, no formula)
[29] A="Cost per person dewormed (per year) - DtW" [note] | T="Best guess. Government costs are weighted at 50% and the costs of donated drugs are excluded to form this figure. All suggested inputs in this section are based on GiveWell's cost estimates for areas where Deworm the World is likely use marginal funding." | U="Estimate of total cost per treatment for Deworm the World's future work." | V="All costs except government costs" | W="Midpoint of the two previous options"
    B,D:J,M  entered values: B=0.65, D=0.53, E=0.5, F=0.5, G=0.8, H=0.65, I=0.67, J=0.5, M=0.525  fmt "$"#,##0.00
    C  =O29   <- as written in C29  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: C=0.5
    K  =P29   <- as written in K29  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: K=0.65
    L  =O29   <- as written in L29  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: L=0.5
    O:R  entered values: O=0.5, P=0.65, Q=0.42, R=0.53  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
    Y  =HYPERLINK("http://www.givewell.org/international/top-charities/deworm-world-initiative#Whatisthecostpertreatment","Deworm The World Review — What is the cost per treatment?")   <- as written in Y29  (pattern 4 of 4 in this row)
        values: Y=Deworm The World Review — What is the co…
    N,S,X  EMPTY (no value, no formula)
[31] A="Sightsavers"
[32] A="Worm intensity adjustment - Sightsavers" [note] | T="Since we have very limited information about the prevalence and intensity of worm infection in Sightsaver's programs, it may be reasonable to use adjutments from SCI which operates in similar areas. This input is the ratio of any prevalence in SCI programs relative to that in Miguel and Kremer 2004." | U="Ratio of the average intensity level (normalized to M&K moderate intensity threshold) for each infection type in SCI's recent program areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms." | V="We have limited data on worm prevalence and no data on worm intensity in Sightsavers' programs. This input is the prevalence of any STH infection in Sightsavers programs relative to the prevalence of any STH in Miguel and Kremer 2004." | W="Midpoint between the schisto prevalence relative to that in Miguel and Kremer 2004 and the STH prevalence relative to that in Miguel and Kremer 2004." | Y=""Intensity of Worms" sheet"
    C:D,F:G,K,M  entered values: C=0.1003304715, D=0.112309866, F=0.112309866, G=0.12, K=0.1, M=0.121  fmt 0%
    E  =E18   <- as written in E32  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.0896
    J,O:R  entered values: J=0.2, O=0.120988483, P=0.1003304715, Q=0.227, R=0.6159152475  fmt 0.00%
    L  =C32   <- as written in L32  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.1003304715
    H:I,N  EMPTY (no value, no formula)
[33] A="Leverage (dollars of impact per dollar spent) - Sightsavers" [note] | T="Best guess. It is unclear to what extent Sightsavers leverages government funds, if at all. (Note that the cost per treatment alternatives below allow for different perspectives on whether to count drug donations or government in-kind costs.)"
    C  =O33   <- as written in C33  (pattern 1 of 3 in this row)  fmt 0%
        values: C=1
    D,F:G,J:K,M,O  entered values: D=1, F=1, G=1, J=1, K=1, M=1, O=1  fmt 0%
    E  =O33   <- as written in E33  (pattern 2 of 3 in this row)  fmt 0%
        values: E=1
    L  =J33   <- as written in L33  (pattern 3 of 3 in this row)  fmt 0%
        values: L=1
    H:I,N  EMPTY (no value, no formula)
[34] A="Cost per person dewormed (per year) - Sightsavers" | T="We have limited data on Sightsaver's costs. The data we do have shows high variation in costs between different countries. We expect Sightsaver's true costs to roughly resemble SCI's—this input comes from our best guess of SCI's costs" | U="GiveWell's best guess of median overall cost in Sightsaver's programs." | V="GiveWell's estimate of median overall costs, excluding drugs costs" | W="GiveWell estimate of total cost per treatment for SCI's recent programs, including drug costs and assuming government contributions (e.g. teacher time) account for 30% of total cost. We expect Sightsavers costs to be roughly similar to SCI's costs."
    C,J  =C20*1.33   <- as written in C34  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.8911, J=0.8911
    D:G,M  entered values: D=1.04, E=1.04, F=0.8911, G=1.04, M=1.31  fmt "$"#,##0.00
    K:L  =P34   <- as written in K34  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: K=1.31, L=1.04
    O:R  entered values: O=0.67, P=1.31, Q=1.04, R=1.19  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
    H:I,N  EMPTY (no value, no formula)
[35] A="Adjustment for benefit varying by treatment frequency - Sightsavers" [note] | T="See note for corresponding parameter for DtW. We are unsure to what degree this impact may be relevant to Sightsavers, but using DtW adjustments may be plausible."
    C:G,J,M,O:R  entered values: C=1, D=0.77, E=0.9, F=1, G=0.81, J=1, M=1, O=1, P=0.81, Q=0.77, R=0.71  fmt 0%
    K  =O35   <- as written in K35  (pattern 1 of 2 in this row)  fmt 0%
        values: K=1
    L  =AVERAGE(C35,J35,P35)   <- as written in L35  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.9366666667
    H:I,N  EMPTY (no value, no formula)
[36] A="Proportion of deworming going to children - Sightsavers" [note] | T="Best guess. We expect that most programs GiveWell funding enables will be school-based programs. A minority of funding may go to community-based MDAs—these programs would treat adults along with children."
    C  =O36   <- as written in C36  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.9
    D:F,J,O  entered values: D=0.9, E=0.9, F=0.85, J=0.8, O=0.9  fmt 0%
    G,M  entered values: G=0.9, M=0.9  fmt 0.00%
    K  =O36   <- as written in K36  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.9
    L  =O36   <- as written in L36  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.9
    H:I,N  EMPTY (no value, no formula)
[38] A="GiveDirectly"
[39] A="Percentage of transfers invested" | T="Best guess based on the increase in asset value relative to the size of the large-arm transfer in GiveDirectly's RCT." | U="Based on balancing self reported data on spending from Give Directly follow-up surveys (http://www.givewell.org/node/2361#Datafromfollowupsurveys) in which investments in buildings, land, livestock, and businesses typically account for ~70% of spending with the RCT results which have investments as $505.94 (USD PPP) (within villages, or $601.88 across villages) on a transfer of $1,525 USDPPP (i.e.…" | V="Moderately conservative"
    B:C,E:J,M,P:Q  entered values: B=0.4, C=0.39, E=0.3, F=0.39, G=0.5, H=0.39, I=0.39, J=0.39, M=0.39, P=0.5, Q=0.25  fmt 0%
    D  =O39   <- as written in D39  (pattern 1 of 5 in this row)  fmt 0%
        values: D=0.3946754098
    K  =33%   <- as written in K39  (pattern 2 of 5 in this row)  fmt 0%
        values: K=0.33
    L  =O39   <- as written in L39  (pattern 3 of 5 in this row)  fmt 0%
        values: L=0.3946754098
    O  =601.88/1525   <- as written in O39  (pattern 4 of 5 in this row)  fmt 0%
        values: O=0.3946754098
    Y  =HYPERLINK("https://www.princeton.edu/~joha/publications/Haushofer_Shapiro_UCT_2016.04.25.pdf","Haushofer & Shapiro 2016")   <- as written in Y39  (pattern 5 of 5 in this row)
        values: Y=Haushofer & Shapiro 2016
    N,R:S,W:X  EMPTY (no value, no formula)
[40] A="Return on investment" [note] | T="Conservative guess, adjusted downward from the roof ROI calculation (see below on this sheet) due to not knowing survey methodology and inconsistent results, and the possibility that iron roofs may be a particularly good investment. See: http://www.givewell.org/node/2360#AvariantofGiveDirectly" | U="Estimated ROI on an iron roof from the RCT of GiveDirectly's program. See Haushofer & Shapiro 2016, p. 33." | V="Very conservative"
    B:C,E:J,M,O:Q  entered values: B=0.1, C=0.15, E=0.1, F=0.1, G=0.1, H=0.1, I=0.12, J=0.1, M=0.1, O=0.1, P=0.15, Q=0  fmt 0%
    D  =O40   <- as written in D40  (pattern 1 of 4 in this row)  fmt 0%
        values: D=0.1
    K  =O40   <- as written in K40  (pattern 2 of 4 in this row)  fmt 0%
        values: K=0.1
    L  =O40   <- as written in L40  (pattern 3 of 4 in this row)  fmt 0%
        values: L=0.1
    Y  =HYPERLINK("http://www.givewell.org/international/technical/programs/cash-transfers#What_return_on_investment_do_cash-transfer_recipients_earn","Cash Transfers — What return on investment do cash-transfer recipients earn?")   <- as written in Y40  (pattern 4 of 4 in this row)
        values: Y=Cash Transfers — What return on investme…
    N,R:S,W:X  EMPTY (no value, no formula)
[41] A="Duration of investment benefits (in years)" [note] | T="Low end estimate. Investing for many years is hard for poor individuals that regularly experience income and expense shocks." | U="Slightly lower than GiveDirectly's estimate of the lifespan of a roof (http://blog.givewell.org/2012/12/19/cost-effectiveness-of-nets-vs-deworming-vs-cash-transfers/)" | V="GiveDirectly's estimate of the lifespan of a roof." | W="Same as deworming" | X="Arbitrary high upper estimate, since Haushofer and Shapiro 2013 reports that "most respondents were unable to put an upper bound on the durability of metal roofs." (http://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/haushofer_shapiro_uct_2013.11.16.pdf, pg. 34)"
    B:K,M  entered values: B=20, C=15, D=10, E=8, F=20, G=10, H=20, I=10, J=20, K=10, M=10  fmt #,##0
    L  =K41   <- as written in L41  fmt #,##0
        values: L=10
    O:S  entered values: O=5, P=15, Q=20, R=40, S=80
    N  EMPTY (no value, no formula)
[42] A="Percent of investment returned when benefits end" [note] | T="Guess based on relative Value assigned to an iron roof investment after twenty years." | U="Assumes half of the money invested will be returned at the end of the period of ROI benefits." | V="Assumes no return of money invested." | W="Assumes that all cash invested will be returned at the end of the period of ROI benefits."
    B:K,M,O:R  entered values: B=0.3, C=0.25, D=0, E=0.3, F=0.25, G=0.25, H=0.1, I=0.1, J=0.1, K=0.25, M=0.3, O=0.25, P=0.5, Q=0, R=1  fmt 0%
    L  =K42   <- as written in L42  fmt 0%
        values: L=0.25
    N  EMPTY (no value, no formula)
[43] A="Transfers as a percentage of total cost" [note] | T="GiveWell's best guess based on cost data from March 2016-July 2016." | U="Based on incurred expenses over all time periods GiveWell has data for" | V="GiveDirectly's published estimate on the proportion of public donations that go towards transfers—estimated using a different methodology than GiveWell"
    B:C,E,G:K,M,P:Q  entered values: B=0.805, C=0.82, E=0.828, G=0.81, H=0.828, I=0.81, J=0.823, K=0.8, M=0.82, P=0.823, Q=0.91  fmt 0%
    D  =O43   <- as written in D43  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.805
    F,O  entered values: F=0.805, O=0.805  fmt 0.0%
    L  =O43   <- as written in L43  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.805
    Y  =HYPERLINK("http://www.givewell.org/international/top-charities/give-directly#CashRatios","GiveDirectly Review — Cash Ratios")   <- as written in Y43  (pattern 3 of 3 in this row)
        values: Y=GiveDirectly Review — Cash Ratios
    N,R:S,X  EMPTY (no value, no formula)
[45] A="Malaria Consortium"
[46] A="Value of development benefits from 4-months of SMC coverage relative to a year of deworming in Baird" [note] | O="ITNs input for similar parameter" | P="ITNs parameter * 1.2" | T="This parameter is included for similar reasons to why it is included in the AMF CEA. To put SMC and ITNs in similar terms: it seems that ITNs had a relative risk reduction for malaria cases of ~50-60% while SMC had a pooled relative risk reduction for clinical malaria of ~70%. SMC also finds significant effects on reductions in anemia, like ITNs (though I haven't looked at how the magnitudes of th…" | U="Arbitrary discount (because of the way this input works, multiplying by 1.2 would imply that 4-months of SMC coverage for a 3- to 59-month olds is 20% less valuable than one year of ITN coverage for a <14-year old)"
    B  =1/24   <- as written in B46  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.04166666667
    C  =1/6   <- as written in C46  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1666666667
    D  =1/2.4   <- as written in D46  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.4166666667
    E:G,I:K,M  entered values: E=0.05, F=0.2, G=0.5, I=0.06666666667, J=0.2, K=0.05, M=0.05  fmt 0%
    H  =1/12   <- as written in H46  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.08333333333
    L  =L55   <- as written in L46  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0.05
[47] A="Replicability adjustment — SMC" [note] | T="There were 7 RCTs on SMC with a total sample size of 10,921. The pooled risk reduction estimate of these RCTs is a 71% reduction in clinical malaria. A Cochrane review (Meremikwu et al. 2012) reviewed 6 of the 7 available SMC RCTs (one was released after the Cochrane review was written) and considered the SMC evidence to be high quality. More information is available on the "risk reduction" sheet …" | U="Arbitrary discount"
    B:F,H:K,M,O:P  entered values: B=0.9, C=0.9, D=0.9, E=0.7, F=0.9, H=0.9, I=0.9, J=0.85, K=0.85, M=0.8, O=0.9, P=0.8  fmt 0%
    G  =P47   <- as written in G47  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.8
    L  =I47   <- as written in L47  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.9
    N  EMPTY (no value, no formula)
[48] A="External validity adjustment — SMC" [note] | T="The 7 RCTs on SMC were done in areas similar to where Malaria Consortium-supported SMC programs are today and the RCTs were generally done in the mid-2000s. Note that we have a separate adjustment to account for declining child mortality over time. This input should be your best guess of whether the effect found in RCTs is over- or underestimated, only accounting for external validity consideratio…" | U="Arbitrary discount. One may also want to use this input to discount the impact of SMC if one is particularly worried about drug resistance, potential rebound effects, or potential adverse events that are not included in the CEA. Happy to discuss why we've excluded these."
    B:F,H:K,M,O:P  entered values: B=0.9, C=0.9, D=1, E=0.7, F=1, H=0.9, I=0.9, J=0.85, K=0.85, M=0.85, O=0.9, P=0.8  fmt 0%
    G  =P48   <- as written in G48  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.8
    L  =I48   <- as written in L48  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.9
    N  EMPTY (no value, no formula)
[49] A="Alternate funders adjustment — SMC" | T="We have not yet done a very detailed investigation of the global funding landscape for SMC, like we have for AMF. On one hand, it seems possible that other funders are less likely to offset donations to SMC, especially in Nigeria where it is expected that the Global Fund won't provide funding due to a recent corruption scandal and where Malaria Consortium would like to use additional funds. On the…" | U="Alternate funders adjustment that is more similar to deworming, which we expect to have more global room for more funding."
    B:F,H:J,M,O:P  entered values: B=0.78, C=0.95, D=0.95, E=0.95, F=0.9, H=0.9, I=0.9, J=0.95, M=0.78, O=0.78, P=0.95  fmt 0%
    G  =O49   <- as written in G49  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.78
    K  =P49   <- as written in K49  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.95
    L  =I49   <- as written in L49  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.9
    N  EMPTY (no value, no formula)
[50] A="If malaria were eliminated, the fraction of all-cause mortality that would be averted in 3- to 59-month olds in ACCESS-SMC countries" | T="There are two methods for estimating the number of deaths that would be averted by anti-malaria interventions like SMC and ITNs. Method 1 is to use cause-specific mortality data to estimate the proportion of deaths that are due to malaria, and then use the estimated effectiveness of an anti-malaria intervention to calculate how many of those malaria deaths would be averted. Method 2 is to take the…" | U="See the long note in Cell T50 for an explanation of different methods for estimating malaria mortality. This suggested input uses Method 2: it uses the effect on all-cause mortality seen in the ITNs RCTs, discounts slightly for differences between ITNs and SMC, and then adjusts that effect in similar ways to how the ITNs CEA is adjusted. The ITNs RCTs imply that a much higher percentage of all-cau…" | V="Average of WHO and GBD estimates of malaria mortality as a % of all-cause mortality across all of sub-Saharan Africa." | W="Average of first two inputs, which use Method 1 and Method 2 respectively. (This input uses an average of GBD/WHO malaria-specific mortality data and ITNs-like modeling methods.)"
    B:F,H,J,M,O:Q  entered values: B=0.43, C=0.52, D=0.4, E=0.4, F=0.4, H=0.4, J=0.4, M=0.4, O=0.28, P=0.52, Q=0.13  fmt 0%
    G  =P50   <- as written in G50  (pattern 1 of 5 in this row)  fmt 0%
        values: G=0.52
    I  =(O50+P50)/2   <- as written in I50  (pattern 2 of 5 in this row)  fmt 0%
        values: I=0.4
    K  =R50   <- as written in K50  (pattern 3 of 5 in this row)  fmt 0%
        values: K=0.4
    L  =AVERAGE(I50,E50)   <- as written in L50  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.4
    R  =(O50+P50)/2   <- as written in R50  (pattern 5 of 5 in this row)  fmt 0%
        values: R=0.4
    N  EMPTY (no value, no formula)
[51] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | T="The RCTs on SMC find that SMC had: a 71% reduction in clinical malaria incidence, a 73% reduction in severe malaria, and a 70% reduction in clinical malaria in 2 RCTs where SMC was given in addition to bednets. All of these results are highly statistically significant. However, the RCTs on SMC did not find a significant effect on mortality - the Cochrane authors argue that this was likely due to l…" | U="Arbitrary discount"
    B:F,H:K,M,O:P  entered values: B=1, C=0.8, D=0.8, E=0.8, F=1, H=1, I=1, J=1, K=0.9, M=1, O=1, P=0.75  fmt 0%
    G  =P51   <- as written in G51  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.75
    L  =AVERAGE(C51,E51,I51)   <- as written in L51  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.8666666667
    N  EMPTY (no value, no formula)
[52] A="Relative risk for malaria outcome, intention to treat effect" | T="Pooled risk reduction for clinical malaria in all 7 RCTs we know of (one released post-Cochrane). Unless otherwise noted, all of these estimates are based on intention to treat analyses. For details, see "Risk reduction" sheet here: https://docs.google.com/spreadsheets/d/1xSQZR0S4nTqrbrmkyMsw3WPbVBUv5oHSRQLs_7EAibc/edit#gid=1353615980" | U="Pooled risk reduction for severe malaria (in the 2 RCTs that measured it). For details, see "Risk reduction" sheet here: https://docs.google.com/spreadsheets/d/1xSQZR0S4nTqrbrmkyMsw3WPbVBUv5oHSRQLs_7EAibc/edit#gid=1353615980" | V="Pooled risk reduction for clinical malaria in 3 RCTs that also provided bednets to both the treatment and control groups. For details, see "Risk reduction" sheet here: https://docs.google.com/spreadsheets/d/1xSQZR0S4nTqrbrmkyMsw3WPbVBUv5oHSRQLs_7EAibc/edit#gid=1353615980" | W="Pooled risk reduction for mortality in 6 RCTs (probably underpowered). The relative risk for mortality in the RCTs was 0.66 (95% CI: 0.31 to 1.39). For details, see "Risk reduction" sheet here: https://docs.google.com/spreadsheets/d/1xSQZR0S4nTqrbrmkyMsw3WPbVBUv5oHSRQLs_7EAibc/edit#gid=1353615980"
    B:F,H:J,M,O:R  entered values: B=0.29, C=0.29, D=0.29, E=0.29, F=0.29, H=0.29, I=0.29, J=0.29, M=0.29, O=0.29, P=0.27, Q=0.3, R=0.66
    G  =O52   <- as written in G52  (pattern 1 of 3 in this row)
        values: G=0.29
    K  =O52   <- as written in K52  (pattern 2 of 3 in this row)
        values: K=0.29
    L  =I52   <- as written in L52  (pattern 3 of 3 in this row)
        values: L=0.29
    N  EMPTY (no value, no formula)
[54] A="Against Malaria Foundation"
[55] A="Value of development benefits from a year of ITN coverage relative to a year of deworming in Baird" [note] | T="GiveWell assumption. This implies that a year of having a bednet available as a child is half as good as a year of deworming treatment as a child." | U="Implies that a year of having a bednet available as a child is equally valuable to a year of deworming as a child."
    B:M,O:P  entered values: B=0.05, C=0.2, D=0.5, E=0.05, F=0.2, G=0.5, H=0.1, I=0.06666666667, J=0.2, K=0.05, L=0.05, M=0.05, O=0.5, P=1  fmt 0%
    N  EMPTY (no value, no formula)
[56] A="Relative efficacy of ITNs for reducing mortality of individuals age 5 and older" [note] | T="Conservative assumption. Implies that ITNs have no impact on malaria mortality for individuals age 5 and older." | U="Assumes ITNs have some effect on indiviudals 5 and older mortality, but applies a discount for the lack of evidence on the link between 5 and over mortality and ITN coverage." | V="Implies that ITNs reduce baseline age 5 and over malaria deaths by the same percentage that under 5 malaria deaths are reduced by."
    B:M,O:Q  entered values: B=0.5, C=0.4, D=0.5, E=0.5, F=0.5, G=0.25, H=0.5, I=0.5, J=0.6, K=0.25, L=0.05, M=0.5, O=0, P=0.5, Q=1  fmt 0%
    N  EMPTY (no value, no formula)
[57] A="Replicability adjustment - ITNs" [note] | T="Appropriate if Lengeler's summary effect definitely captured the true effect of ITNs." | U="Arbitrary discount"
    B  =90%   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:K,M,O:P  entered values: C=0.95, D=0.95, E=0.7, F=0.95, G=0.85, H=1, I=0.9, J=0.95, K=0.85, M=0.95, O=1, P=0.85  fmt 0%
    L  =AVERAGE(C57,E57,J57)   <- as written in L57  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.8666666667
    N  EMPTY (no value, no formula)
[58] A="ITN alternative funders adjustment" [note] | T="Based on GiveWell's most recent analysis of distributions that AMF could have funded but did not fund. See https://docs.google.com/spreadsheets/d/14k7XhbrDA_7Ponj_jdeI3HVXohwtYYworwYNCPWlgeI/edit?usp=sharing"
    B  =78%   <- as written in B58  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.78
    C:F,H:J,M,O  entered values: C=0.78, D=0.78, E=0.6, F=0.78, H=0.78, I=0.78, J=0.78, M=0.75, O=0.78  fmt 0%
    G  =O58   <- as written in G58  (pattern 2 of 5 in this row)  fmt 0%
        values: G=0.78
    K  =O58   <- as written in K58  (pattern 3 of 5 in this row)  fmt 0%
        values: K=0.78
    L  =O58   <- as written in L58  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.78
    Y  =HYPERLINK("https://docs.google.com/spreadsheets/d/14k7XhbrDA_7Ponj_jdeI3HVXohwtYYworwYNCPWlgeI/edit?usp=sharing","AMF ITN alternative funders adjustment spreadsheet")   <- as written in Y58  (pattern 5 of 5 in this row)
        values: Y=AMF ITN alternative funders adjustment s…
    N,P:S,U:W  EMPTY (no value, no formula)
[59] A="External validity adjustment for declines in malaria mortality (to make ITN model consistent with SMC model) — Autocalculated" [note]
    B:M  =if(B50/0.52>0,B50/0.52,1)   <- as written in B59  fmt 0%
        values: B=0.8269230769, C=1, D=0.7692307692, E=0.7692307692, F=0.7692307692, G=1, H=0.7692307692, I=0.7692307692, J=0.7692307692, K=0.7692307692, L=0.7692307692, M=0.7692307692
```
