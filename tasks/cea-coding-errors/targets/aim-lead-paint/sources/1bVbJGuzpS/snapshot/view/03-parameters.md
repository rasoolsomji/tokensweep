# Parameters

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameters Sheet"
[2] B="Yellow indicates subjective inputs" | S="Suggested Inputs" | Y="Source/notes (see sheet "Sources" sheet for links)" | AD="For more, see:"
[3] B="Salmon indicates less subjective inputs" | C="Median Parameters" | E="Ajeya" | F="Andrew" | G="Chelsea" | H="Chris" | I="Elie" | J="Holden" | K="Isabel" | L="Josh" | M="Natalie" | N="Rebecca" | O="Sophie" | P="Tim" | Q="Anyone"
    S:W,Y:AC  entered values: S=1, T=2, U=3, V=4, W=5, Y=1, Z=2, AA=3, AB=4, AC=5
    X  EMPTY (no value, no formula)
[5] A="Shared"
[6] B="Discount rate" [note] | Y="Based on general returns to investment" | Z="Low-end of commonly used discount rates" | AA="No discount"
    C  =median(E6:P6)   <- as written in C6  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.025
    E  =1.5%   <- as written in E6  (pattern 2 of 3 in this row)  fmt 0.0%
        values: E=0.015
    F:H,J:P,S:U  entered values: F=0.03, G=0.02, H=0.015, J=0.03, K=0.02, L=0.03, M=0.03, N=0.02, O=0.05, P=0.015, S=0.05, T=0.015, U=0  fmt 0.0%
    I  entered values: I=0.03  fmt 0%
    AD  =HYPERLINK("https://docs.google.com/document/d/1_NhuiqbcdITySX8_fuU_RTJ3fXfQWoiLFL6_yIw97SQ/edit?usp=sharing","Former Research Analyst Emma Trefethen wrote an internal document about discount rates that many staff found very helpful. You can view it here.")   <- as written in AD6  (pattern 3 of 3 in this row)
        values: AD=Former Research Analyst Emma Trefethen w…
    D,Q:R,V:X,AB:AC  EMPTY (no value, no formula)
[7] B="1 DALY averted is equivalent to increasing ln(consumption) by one unit for one individual for how many years?" [note] | Y="Intuitive estimates. For reference, consider that 3 is similar to considering a permanent 25% increase in income (the developmental gains from deworming) for ~40 people starting in adulthood to be roughly as valuable as saving a life of a young person (reasonably similar to the inverse of the 2.4% figure that was used in DCP2 spreadsheet)."
    C  =median(E7:P7)   <- as written in C7  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=3
    E  =2   <- as written in E7  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=2
    F:P,S:U  entered values: F=4, G=4, H=4, I=3, J=4, K=2, L=3, M=3, N=2.5, O=1.56, P=2, S=3, T=2, U=4  fmt 0.0
    D,Q:R  EMPTY (no value, no formula)
[8] A="Deworming - General"
[9] B="Number of household members that benefit - Deworming" [note] | Y="Intuitive judgments of household size and income, since we don't have data on these. 1 conservatively assumes only the recipient of deworming benefits (no other household members)." | Z="Assumes one additional person (e.g. a child) has the same proportional increase in income." | AA="Arbitrary in between guess, e.g. perhaps accounting for it child leaving household or contributing to household income."
    C  =MEDIAN(E9:P9)   <- as written in C9  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: C=2.18434125
    E:N,P,S:U  entered values: E=2.2, F=2, G=2.2, H=2, I=2, J=2, K=2.2, L=2.2, M=2.2, N=1.7, P=2.2, S=1, T=2, U=1.4  fmt #,##0.0
    O  =4.337365/2   <- as written in O9  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: O=2.1686825
    AD  =HYPERLINK("https://docs.google.com/spreadsheets/d/112uuyYt6QLRZuJojwz6fHv4JQ-GHNeIpiT-SauY3kmM/copy","Google Sheet for Estimating ""Number of Household Members that Benefit"" Value")   <- as written in AD9  (pattern 3 of 3 in this row)
        values: AD=Google Sheet for Estimating "Number of H…
    D,Q:R,V:X,AB:AC  EMPTY (no value, no formula)
[10] B="Proportion of child-years that are as helpful (in terms of developmental effects) as the years in Baird et al." [note] | Y="Assumes that every year of deworming is as beneficial as each year in the study" | Z="Arbitrary middle assumption - assumes that the average year of deworming is 80% as beneficial as each year in the study" | AA="Assumes that SCI deworms each child for 10 years, but that only 2.41 (# years in study) are needed to realize benefits (2.41 years from Baird et al 2015, Pg 7) and future years will not result in additional benefits."
    C  =MEDIAN(E10:P10)   <- as written in C10  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.5
    E  =50%   <- as written in E10  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.5
    F:N,P,S:T  entered values: F=0.5, G=0.7, H=0.75, I=0.5, J=0.5, K=0.65, L=0.5, M=0.5, N=0.5, P=0.5, S=1, T=0.8  fmt 0%
    O  =(1.68+2.41)/10   <- as written in O10  (pattern 3 of 4 in this row)  fmt 0%
        values: O=0.409
    U  =S19/10   <- as written in U10  (pattern 4 of 4 in this row)  fmt 0.0%
        values: U=0.241
    D,Q:R  EMPTY (no value, no formula)
[11] B="Replicability adjustment for deworming" [note] | Y="Rough midpoint of next two options" | Z="Lower end of Ioannidis 2005's theoretical replicability (Table 4 in http://www.plosmedicine.org/article/info:doi/10.1371/journal.pmed.0020124): "Underpowered but well-performed Phase I/II RCT"" | AA="High end of Ioannidis 2005's theoretical replicability (Table 4 in http://www.plosmedicine.org/article/info:doi/10.1371/journal.pmed.0020124): "Adequately powered RCT with little bias and 1:1 pre-study odds""
    C  =MEDIAN(E11:P11)   <- as written in C11  fmt 0%
        values: C=0.16
    E:P,S:U  entered values: E=0.2, F=0.15, G=0.1, H=0.1, I=0.2, J=0.5, K=0.2, L=0.12, M=0.17, N=0.1, O=0.04, P=0.23, S=0.5, T=0.23, U=0.85  fmt 0%
    D,Q:R  EMPTY (no value, no formula)
[12] B="Adjustment for El Niño" [note] | Y="We estimate this magnitude by taking the ratio between the baseline prevalence of any moderate-heavy infection in 1998 (.37 from p. 168) and 1999 (.52 from pg 173), without any adjustment for potential externalities affecting the 1999 prevalence (See Miguel and Kremer 2004)." | Z="We adjust the 1999 baseline prevalence (used in our first option) up by .14 based on an estimate of the externality that treatment had on the control group (though it partially relies on a not statistically significant result; an externality adjustment using only the statistically significant result would be .08) (See Miguel and Kremer Deworming DALY calculation, "Effect on Pupils in Untreated Sch…" | AA="We adjust our first option by using an odds ratio, which we believe may be appropriate given that this adjustment is based on prevalence and the appropriate adjustment for intensity may be more extreme." | AB="We combine both variations (externality adjustment and odds ratio)." | AC="Do not include El Niño adjustment"
    C  =MEDIAN(E12:P12)   <- as written in C12  (pattern 1 of 11 in this row)  fmt 0%
        values: C=0.7115
    E  =71%   <- as written in E12  (pattern 2 of 11 in this row)  fmt 0%
        values: E=0.71
    F  =S12   <- as written in F12  (pattern 3 of 11 in this row)  fmt 0%
        values: F=0.7115384615
    G:I,K:L,P,W  entered values: G=0.7115, H=0.7115, I=0.7115, K=0.71, L=0.7115, P=0.7115, W=1  fmt 0%
    J  =U12   <- as written in J12  (pattern 4 of 11 in this row)  fmt 0%
        values: J=0.5421245421
    M,S  =0.37/0.52   <- as written in M12  (pattern 5 of 11 in this row)  fmt 0%
        values: M=0.7115384615, S=0.7115384615
    N  =S12   <- as written in N12  (pattern 6 of 11 in this row)  fmt 0%
        values: N=0.7115384615
    O  =AVERAGE(H12,M12,F12)   <- as written in O12  (pattern 7 of 11 in this row)  fmt 0%
        values: O=0.711525641
    T  =0.37/(0.52+0.14)   <- as written in T12  (pattern 8 of 11 in this row)  fmt 0.00%
        values: T=0.5606060606
    U  =(0.37/(1-0.37))/(0.52/(1-0.52))   <- as written in U12  (pattern 9 of 11 in this row)  fmt 0.00%
        values: U=0.5421245421
    V  =(0.37/(1-0.37))/((0.52+0.14)/(1-(0.52+0.14)))   <- as written in V12  (pattern 10 of 11 in this row)  fmt 0.00%
        values: V=0.3025493025
    AD  =HYPERLINK("http://www.givewell.org/international/technical/programs/deworming/reanalysis#External_validity","GiveWell's discussion of the El Niño event during Miguel and Kremer's trial")   <- as written in AD12  (pattern 11 of 11 in this row)
        values: AD=GiveWell's discussion of the El Niño eve…
    D,Q:R,X  EMPTY (no value, no formula)
[13] B="Duration of long term benefits of deworming (in years)" [note] | Y="Between pessimistic and optimistic" | Z="Pessimistic (although not extremely so - wage effects from Baird et al. 2012 were only measured at a single time), assumes wage benefits for workers only last one decade." | AA="Optimistic, assumes benefits persist throughout the worker's career. Used in Worms at Work spreadsheet"
    C  =MEDIAN(E13:P13)   <- as written in C13  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=30
    E:M,P  entered values: E=25, F=25, G=40, H=45, I=40, J=20, K=30, L=30, M=40, P=25  fmt #,##0
    N  =U13   <- as written in N13  (pattern 2 of 3 in this row)  fmt #,##0
        values: N=40
    O  =AVERAGE(H13,M13,F13,10)   <- as written in O13  (pattern 3 of 3 in this row)  fmt #,##0
        values: O=30
    S  entered values: S=25  fmt 0
    T:U  entered values: T=10, U=40
    D,Q:R  EMPTY (no value, no formula)
[14] B="Average number of years between deworming and the beginning of long term benefits" [note] | Y="Approximate number of years between the start of the deworming program in Miguel and Kremer 2004 and the Baird et al. 2012 follow-up that found long term benefits (see Baird et al. 2012, Pg 1; "Ten years after the start of the program")" | Z="Difference between the average age of children dewormed in Miguel and Kremer 2004 (12.0, see Baird et al. 2012, Pg 49) and hypothesized age of starting work of ~17." | AA="Guess based on the approximate number of years between deworming in Miguel and Kremer 2004 and the Baird et al. 2012 follow-up that found long term benefits (approximately 10 years), but adjusted downwards since the length of time between deworming and the start of work may be closer to five years (the average age of dewormed children in Miguel and Kremer was 12.0, see Baird et al. 2012, Pg 49)."
    C  =MEDIAN(E14:P14)   <- as written in C14  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=7.75
    E:P  entered values: E=8, F=8, G=5, H=8, I=8, J=5, K=5, L=7.5, M=8, N=8, O=5, P=5  fmt #,##0
    S:U  entered values: S=10, T=5, U=8
    AD  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/Interventions/Deworming/MK%20Reanalysis/KLPS-Labor_2012-08-05.pdf","Baird et al. 2012")   <- as written in AD14  (pattern 2 of 2 in this row)
        values: AD=Baird et al. 2012
    D,Q:R,V:X,AC  EMPTY (no value, no formula)
[15] B="Proportion of dewormed children that benefited from long term gains in Baird et al." [note] | Y="Baird et al 2012 only found a lasting effect in the group of 16.6% of people that ended up working for wages as adults" | Z="100% is an appropriate input if you are using the full sample treatment effect on non-agricultural income or the preliminary treatment effect from the unpublished Baird update."
    C  =MEDIAN(E15:P15)   <- as written in C15  fmt 0%
        values: C=1
    E:P  entered values: E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=0.75, N=1, O=1, P=1  fmt 0%
    S:T  entered values: S=0.166, T=1  fmt 0.0%
    D,Q:R  EMPTY (no value, no formula)
[16] B="Short term health benefits of deworming (DALYs averted per person treated)" [note] | Y="DCP2 spreadsheet, "Average" of scenarios, health impacts: % of people impacted times disability weight. Meant to be the percentage of people who benefit multiplied by the disability weight (which represents a # of DALYs) to get the DALYs gained per pill distributed. Since deworming happens every year the length of time for this benefit is just the single year. The true short term health benefit of…" | Z="Same as Possibility 1 but 3% discount rate" | AA="Same as Possibility 1 but 0% discount rate"
    C  =MEDIAN(E16:P16)   <- as written in C16  (pattern 1 of 5 in this row)  fmt #,##0.0000
        values: C=0.001760818
    E,K:M,S:U  entered values: E=0.001760818, K=0.00168243, L=0.0018, M=0.00168243, S=0.001760818, T=0.00168243, U=0.001826885  fmt 0.000000
    F  =U16   <- as written in F16  (pattern 2 of 5 in this row)  fmt 0.000000
        values: F=0.001826885
    G  =U16   <- as written in G16  (pattern 3 of 5 in this row)  fmt 0.000000
        values: G=0.001826885
    H  =U16   <- as written in H16  (pattern 4 of 5 in this row)  fmt #,##0.0000
        values: H=0.001826885
    I,N:P  entered values: I=0.001760818, N=0, O=0, P=0.001  fmt #,##0.0000
    J  =S16   <- as written in J16  (pattern 5 of 5 in this row)  fmt #,##0.0000
        values: J=0.001760818
    D,Q:R  EMPTY (no value, no formula)
[17] B="Treatment effect of deworming on ln(consumption)" [note] | Y="Baird et al. 2015, Table 4 Pg 44. Note, this is using Intention-to-Treat effect rather than calculating a Treatment-on-the-Treated effect due to externalities complicating calculation of ToT effects. "The ITT approach is also attractive since previous research showed that untreated respondents within treatment communities experienced significant health and education gains (Miguel and Kremer 2004),…" | Z="From a full-sample a regression of total non-agricultural income—not just wage earnings of wage earners. Note that this finding is not significant at a 0.1 significance level. Row 3 of Table IV in Baird et al. 2016 shows an increase in income of $112 over a control group mean of $749. Ln(1+112/749)=.139."
    C  =MEDIAN(E17:P17)   <- as written in C17  fmt #,##0.00
        values: C=0.139445
    E:L,N:P  entered values: E=0.13989, F=0.139, G=0.139, H=0.139, I=0.13989, J=0.14, K=0.13989, L=0.14, N=0.139, O=0.13989, P=0.139  fmt #,##0.00
    M  entered values: M=0.139  fmt 0.00
    S:T  entered values: S=0.269, T=0.139
    D,Q:R  EMPTY (no value, no formula)
[18] B="Deworming alternate funders adjustment" [note] | Y="Best guess. GiveWell does not expect that funding our deworming charities will significantly affect other funders in the short-term."
    C  =MEDIAN(E18:P18)   <- as written in C18  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.95
    E:M,P,S  entered values: E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, P=0.8913, S=0.95  fmt 0%
    N  =S18   <- as written in N18  (pattern 2 of 3 in this row)  fmt 0%
        values: N=0.95
    O  =S18   <- as written in O18  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.95
    D,Q:R  EMPTY (no value, no formula)
[19] B="Additional years of treatment assigned to Baird's treatment group" [note] | Y="Baird et al 2015, Pg 7"
    C  =MEDIAN(E19:P19)   <- as written in C19  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: C=2.41
    E:F,H:K,M,P  entered values: E=2.41, F=2.41, H=2.41, I=2.41, J=2.41, K=2.41, M=2.41, P=2.41  fmt #,##0.00
    G  =S19   <- as written in G19  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: G=2.41
    L,S  entered values: L=2.41, S=2.41
    N  =S19   <- as written in N19  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: N=2.41
    O  =S19   <- as written in O19  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: O=2.41
    D,Q:R  EMPTY (no value, no formula)
[20] A="SCI"
[21] B="Leverage (dollars of impact per dollar spent) - SCI" [note] | Y="It is unclear to what extent SCI leverages government funds, if at all. (Note that the cost per treatment alternatives above allow for different perspectives on whether to count drug donations or government in-kind costs.)"
    C  =MEDIAN(E21:P21)   <- as written in C21  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1
    E:F,H:P,S  entered values: E=1, F=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, S=1  fmt 0%
    G  =S21   <- as written in G21  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
    D,Q:R  EMPTY (no value, no formula)
[22] B="Prevalence/intensity adjustment - SCI" [note] | Y="We average four different comparisons between SCI and M&K: options 2 and 3 (described in following cells) and the same approach as those two options applied to only hookworm and schisto. To see the underlying data, calculations and additional notes, see Intensity of Worms sheet." | Z="Ratio of the average intensity level (normalized to M&K moderate intensity threshold) for each infection type in SCI's recent program areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms. Of all our variations of comparing SCI to M&K, this is the least favorable to SCI." | AA="Ratio of the average prevalence level for each infection type in SCI's recent program areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms." | AB="Same basic approach as Option 1 (averaging across four different comparisons), but first calculating the ratio of each infection type, and then taking the average. This approach may be preferred in certain cases, for example, if one believed all of the effect was due to a single infection type but was uncertain which (so applied equal weights to get an expected value). To see the underlying data, …" | AC="Schistosomiasis intensity" | AD="See 'Intensity of worms' sheet, and http://www.givewell.org/international/top-charities/schistosomiasis-control-initiative#baseline; see http://www.givewell.org/international/technical/programs/deworming/reanalysis#Externalvalidity for Miguel and Kremer data (but note that's rate of moderate-to-heavy infections, not any infection; underlying data on any infection and epg is unpublished)"
    C  =MEDIAN(E22:P22)   <- as written in C22  (pattern 1 of 5 in this row)  fmt 0%
        values: C=#REF!
    E  ='Intensity of Worms'!K48   <- as written in E22  (pattern 2 of 5 in this row)  fmt 0%
        values: E=#REF!
    F,H:K,P  entered values: F=0.2, H=0.0896, I=0.112309866, J=0.18, K=0.1679, P=0.121  fmt 0%
    G  =S22   <- as written in G22  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.120988483
    L:M,S:W  entered values: L=0.120988483, M=0.2, S=0.120988483, T=0.1003304715, U=0.1226371437, V=0.1679247964, W=0.01832874425  fmt 0.00%
    N  =T22   <- as written in N22  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0.1003304715
    O  =F22   <- as written in O22  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.2
    D,Q:R  EMPTY (no value, no formula)
[23] B="Cost per person dewormed (per year) - SCI" | Y="GiveWell's best guess—excludes the value of drugs and discounts government contributions by 50%" | Z="GiveWell estimate of total cost per treatment for SCI's recent programs, including drug costs and assuming government contributions (e.g. teacher time) account for 30% of total cost. See GiveWell analysis of SCI's cost per treatment" | AA="Excluding the cost of drugs (which are often donated) and in-kind government contributions to the programs" | AB="Including drug costs, but excluding government costs" | AC="Excluding drugs, including government costs"
    C  =MEDIAN(E23:P23)   <- as written in C23  (pattern 1 of 6 in this row)  fmt "$"#,##0.00
        values: C=0.67
    E,H,J:K,P,W  entered values: E=0.67, H=0.67, J=0.67, K=0.84, P=0.67, W=0.84  fmt "$"#,##0.00
    F  =S23   <- as written in F23  (pattern 2 of 6 in this row)  fmt "$"#,##0.00
        values: F=0.67
    G  =U23   <- as written in G23  (pattern 3 of 6 in this row)  fmt "$"#,##0.00
        values: G=0.49
    I,L:M,S:V  entered values: I=0.67, L=0.67, M=0.67, S=0.67, T=1.19, U=0.49, V=0.83  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
    N  =T23   <- as written in N23  (pattern 4 of 6 in this row)  fmt "$"#,##0.00
        values: N=1.19
    O  =W23   <- as written in O23  (pattern 5 of 6 in this row)  fmt "$"#,##0.00
        values: O=0.84
    AD  =HYPERLINK("http://www.givewell.org/international/top-charities/schistosomiasis-control-initiative#What_do_you_get_for_your_dollar","SCI Review — What do you get for your dollar?")   <- as written in AD23  (pattern 6 of 6 in this row)
        values: AD=SCI Review — What do you get for your do…
    D,Q:R,X  EMPTY (no value, no formula)
[24] B="Adjustment for benefit varying by treatment frequency - SCI" [note] | Y="See note for corresponding parameter for DtW. We are unsure to what degree this impact may be relevant to SCI but using DtW adjustments may be plausible. Note, recommended treatment frequency for schisto is lower than for STH."
    C  =MEDIAN(E24:P24)   <- as written in C24  (pattern 1 of 3 in this row)  fmt 0%
        values: C=1
    E:N,P,S  entered values: E=1, F=1, G=0.77, H=0.9, I=1, J=0.81, K=1, L=1, M=1, N=1, P=1, S=1  fmt 0%
    O  =N24   <- as written in O24  (pattern 2 of 3 in this row)  fmt 0%
        values: O=1
    T:V  =T28   <- as written in T24  (pattern 3 of 3 in this row)  fmt 0%
        values: T=0.81, U=0.77, V=0.71
    D,Q:R  EMPTY (no value, no formula)
[25] B="Proportion of deworming going to children - SCI" [note] | Y="Best guess. Proportion of people treated who are children according to the most recent data we have from SCI. Data was only available for about half of the people treated. Based on data from givewell.org/files/DWDA%202009/SCI/GLO_Treatment_numbers_2015-2016_All_countries_for_Givewell_02092016.xlsx"
    C  =MEDIAN(E25:P25)   <- as written in C25  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.85175
    E,G,I,K:M,S  entered values: E=0.85, G=0.83, I=0.8535, K=0.85, L=0.85, M=0.85, S=0.8535  fmt 0%
    F  =S25   <- as written in F25  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0.8535
    H,J,P  entered values: H=0.8535, J=0.8535, P=0.85  fmt 0.00%
    N  =S25   <- as written in N25  (pattern 3 of 4 in this row)  fmt 0%
        values: N=0.8535
    O  =S25   <- as written in O25  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.8535
    D,Q:R  EMPTY (no value, no formula)
[26] A="Deworm The World"
[27] B="Prevalence/intensity adjustment - DtW" [note] | Y="We average four different comparisons between Deworm the World and M&K: options 2 and 3 (described in following cells) and the same approach as those two options applied to only hookworm and schisto. To see the underlying data, calculations and additional notes, see Intensity of Worms." | Z="Ratio of the average intensity level (normalized to M&K moderate intensity threshold) for each infection type in Deworm the World's India programs areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms." | AA="(Of all our variations of comparing Deworm the World to M&K, this is the most favorable to DtW.) Ratio of the average prevalence level for each infection type in Deworm the World's India program areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms." | AB="Same basic approach as Option 1 (averaging across four different comparisons), but first calculating the ratio of each infection type, and then taking the average. This approach may be preferred in certain cases, for example, if one believed all of the effect was due to a single infection type but was uncertain which (so applied equal weights to get an expected value). To see the underlying data, …" | AC="Schistosomiasis intensity" | AD="See 'Intensity of worms' sheet, and http://www.givewell.org/international/top-charities/deworm-world-initiative#comparison"
    C  =MEDIAN(E27:P27)   <- as written in C27  (pattern 1 of 4 in this row)  fmt 0%
        values: C=#REF!
    E  ='Intensity of Worms'!J68   <- as written in E27  (pattern 2 of 4 in this row)  fmt 0%
        values: E=#REF!
    F:G,I:N,P  entered values: F=0.17, G=0.12, I=0.1235408526, J=0.09, K=0.2145, L=0.17, M=0.17, N=0.09, P=0.1  fmt 0%
    H  =I27   <- as written in H27  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.1235408526
    O  =F27   <- as written in O27  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.17
    S:W  entered values: S=0.2521635618, T=0.2617548335, U=0.3247218314, V=0.2155960126, W=0.1844151459  fmt 0.00%
    D,Q:R  EMPTY (no value, no formula)
[28] B="Adjustment for benefit varying by treatment frequency - DtW" [note] | Y="Suggested values: 81%, 77%, or 71%, based on whether you think the second treatment round per year in a high-prevalence area is responsible for 1/4, 1/3, or 1/2 of the total effect of twice annual treatments in that area. The suggested values are based partly on assumptions about DTW's work in future areas, and partly on DTW's past work in India." [note]
    C  =MEDIAN(E28:P28)   <- as written in C28  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.8866666667
    E,G:N,P,S:V  entered values: E=0.81, G=0.77, H=0.9, I=1, J=0.81, K=0.81, L=1, M=1, N=1, P=1, S=1, T=0.81, U=0.77, V=0.71  fmt 0%
    F  =T28   <- as written in F28  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0.81
    O  =AVERAGE(T28,F28,M28)   <- as written in O28  (pattern 3 of 4 in this row)  fmt 0%
        values: O=0.8733333333
    AD  =HYPERLINK("http://www.givewell.org/international/top-charities/deworm-world-initiative#comparison","Deworm The World Review — Is the program targeted at areas of need?")   <- as written in AD28  (pattern 4 of 4 in this row)
        values: AD=Deworm The World Review — Is the program…
    D,Q:R,W:X,Z:AC  EMPTY (no value, no formula)
[29] B="Leverage (dollars of impact per dollar spent) - DtW" [note] | Y="Best guess, based on impression that for future distributions Deworm the World will not have significant leverage opportunities." | Z="GiveWell estimate of leverage DtW achieved through influencing India to conduct national deworming in states that DtW didn't directly work (assuming that DtW deserves 25% of the credit for deworming in new states). See DtWl NDD leverage (unpublished)." | AA="Same, assuming 10% credit" | AB="Same, assuming 50% credit"
    C  =MEDIAN(E29:P29)   <- as written in C29  (pattern 1 of 4 in this row)  fmt 0%
        values: C=1
    E,G:N,P,S:V  entered values: E=1, G=1, H=1.17, I=1, J=1, K=1.17, L=1, M=1.1, N=1, P=1.17, S=1, T=1.17, U=1.07, V=1.35  fmt 0%
    F  =S29   <- as written in F29  (pattern 2 of 4 in this row)  fmt 0%
        values: F=1
    O  =S29   <- as written in O29  (pattern 3 of 4 in this row)  fmt 0%
        values: O=1
    AD  =HYPERLINK("http://www.givewell.org/international/top-charities/deworm-world-initiative#leverage","Deworm The World Review — Leverage")   <- as written in AD29  (pattern 4 of 4 in this row)
        values: AD=Deworm The World Review — Leverage
    D,Q:R,W:X,AC  EMPTY (no value, no formula)
[30] B="Proportion of deworming going to children - DtW" [note] | Y="Deworm the World's programs target children. Adults are sometimes treated, but as far as we know, our cost per treatment estimates are based only on the number of children treated and include the total costs (so no further adjustment is needed)." | Z="Rough estimate based on the fact that Deworm the World treats indiviudals ages 2-18 in Kenya and some adults. Treatments for individuals under 5 or over 15 may not lead to long term benefits. We do not have data on what percentage of treatments go to children, but Deworm the World told us it primarily targets 5-15 year olds and that very few adults receive deworming treatments."
    C  =MEDIAN(E30:P30)   <- as written in C30  (pattern 1 of 3 in this row)  fmt 0%
        values: C=1
    E,G:N,P,S:T  entered values: E=1, G=1, H=0.9, I=1, J=1, K=1, L=1, M=1, N=1, P=1, S=1, T=0.9  fmt 0%
    F  =S30   <- as written in F30  (pattern 2 of 3 in this row)  fmt 0%
        values: F=1
    O  =S30   <- as written in O30  (pattern 3 of 3 in this row)  fmt 0%
        values: O=1
    D,Q:R  EMPTY (no value, no formula)
[31] B="Cost per person dewormed (per year) - DtW" [note] | Y="Best guess. Government costs are weighted at 50% and the costs of donated drugs are excluded to form this figure. All suggested inputs in this section are based on GiveWell's cost estimates for areas where Deworm the World is likely use marginal funding." | Z="Estimate of total cost per treatment for Deworm the World's future work." | AA="All costs except government costs" | AB="Midpoint of the two previous options"
    C  =MEDIAN(E31:P31)   <- as written in C31  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: C=0.5275
    E,G:M,P  entered values: E=0.65, G=0.53, H=0.5, I=0.5, J=0.8, K=0.65, L=0.67, M=0.5, P=0.525  fmt "$"#,##0.00
    F  =S31   <- as written in F31  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: F=0.5
    N  =T31   <- as written in N31  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: N=0.65
    O  =S31   <- as written in O31  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: O=0.5
    S:V  entered values: S=0.5, T=0.65, U=0.42, V=0.53  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
    AD  =HYPERLINK("http://www.givewell.org/international/top-charities/deworm-world-initiative#Whatisthecostpertreatment","Deworm The World Review — What is the cost per treatment?")   <- as written in AD31  (pattern 5 of 5 in this row)
        values: AD=Deworm The World Review — What is the co…
    D,Q:R,W:X,AC  EMPTY (no value, no formula)
[32] A="Sightsavers"
[33] B="Leverage (dollars of impact per dollar spent) - Sightsavers" [note] | Y="Best guess. It is unclear to what extent Sightsavers leverages government funds, if at all. (Note that the cost per treatment alternatives below allow for different perspectives on whether to count drug donations or government in-kind costs.)"
    C  =iferror(MEDIAN(E33:P33),"n/a")   <- as written in C33  (pattern 1 of 4 in this row)  fmt 0%
        values: C=1
    F  =S33   <- as written in F33  (pattern 2 of 4 in this row)  fmt 0%
        values: F=1
    G,I:J,M:N,P,S  entered values: G=1, I=1, J=1, M=1, N=1, P=1, S=1  fmt 0%
    H  =S33   <- as written in H33  (pattern 3 of 4 in this row)  fmt 0%
        values: H=1
    O  =M33   <- as written in O33  (pattern 4 of 4 in this row)  fmt 0%
        values: O=1
    D:E,K:L,Q:R  EMPTY (no value, no formula)
[34] B="Prevalence/intensity adjustment - Sightsavers" [note] | Y="Since we have very limited information about the prevalence and intensity of worm infection in Sightsaver's programs, it may be reasonable to use adjutments from SCI which operates in similar areas. This input is the ratio of any prevalence in SCI programs relative to that in Miguel and Kremer 2004." | Z="Ratio of the average intensity level (normalized to M&K moderate intensity threshold) for each infection type in SCI's recent program areas compared to M&K. To see the underlying data, calculations and additional notes, see Intensity of Worms." | AA="We have limited data on worm prevalence and no data on worm intensity in Sightsavers' programs. This input is the prevalence of any STH infection in Sightsavers programs relative to the prevalence of any STH in Miguel and Kremer 2004." | AB="Midpoint between the schisto prevalence relative to that in Miguel and Kremer 2004 and the STH prevalence relative to that in Miguel and Kremer 2004." | AD="See 'Intensity of worms' sheet, and http://www.givewell.org/international/top-charities/schistosomiasis-control-initiative#baseline; see http://www.givewell.org/international/technical/programs/deworming/reanalysis#Externalvalidity for Miguel and Kremer data (but note that's rate of moderate-to-heavy infections, not any infection; underlying data on any infection and epg is unpublished)"
    C  =iferror(MEDIAN(E34:P34),"n/a")   <- as written in C34  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.112309866
    F:G,I:J,N,P  entered values: F=0.1003304715, G=0.112309866, I=0.112309866, J=0.12, N=0.1, P=0.121  fmt 0%
    H  =H22   <- as written in H34  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.0896
    M,S:V  entered values: M=0.2, S=0.120988483, T=0.1003304715, U=0.227, V=0.6159152475  fmt 0.00%
    O  =F34   <- as written in O34  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.1003304715
    D:E,K:L,Q:R  EMPTY (no value, no formula)
[35] B="Cost per person dewormed (per year) - Sightsavers" | Y="We have limited data on Sightsaver's costs. The data we do have shows high variation in costs between different countries. We expect Sightsaver's true costs to roughly resemble SCI's—this input comes from our best guess of SCI's costs" | Z="GiveWell's best guess of median overall cost in Sightsaver's programs." | AA="GiveWell's estimate of median overall costs, excluding drugs costs" | AB="GiveWell estimate of total cost per treatment for SCI's recent programs, including drug costs and assuming government contributions (e.g. teacher time) account for 30% of total cost. We expect Sightsavers costs to be roughly similar to SCI's costs."
    C  =iferror(MEDIAN(E35:P35),"n/a")   <- as written in C35  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.04
    F,M  =F23*1.33   <- as written in F35  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: F=0.8911, M=0.8911
    G:J,P  entered values: G=1.04, H=1.04, I=0.8911, J=1.04, P=1.31  fmt "$"#,##0.00
    N:O  =T35   <- as written in N35  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: N=1.31, O=1.04
    S:V  entered values: S=0.67, T=1.31, U=1.04, V=1.19  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
    D:E,K:L,Q:R  EMPTY (no value, no formula)
[36] B="Adjustment for benefit varying by treatment frequency - Sightsavers" [note] | Y="See note for corresponding parameter for DtW. We are unsure to what degree this impact may be relevant to Sightsavers, but using DtW adjustments may be plausible."
    C  =iferror(MEDIAN(E36:P36),"n/a")   <- as written in C36  (pattern 1 of 3 in this row)  fmt 0%
        values: C=1
    F:J,M,P,S:V  entered values: F=1, G=0.77, H=0.9, I=1, J=0.81, M=1, P=1, S=1, T=0.81, U=0.77, V=0.71  fmt 0%
    N  =S36   <- as written in N36  (pattern 2 of 3 in this row)  fmt 0%
        values: N=1
    O  =AVERAGE(F36,M36,T36)   <- as written in O36  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.9366666667
    D:E,K:L,Q:R  EMPTY (no value, no formula)
[37] B="Proportion of deworming going to children - Sightsavers" [note] | Y="Best guess. We expect that most programs GiveWell funding enables will be school-based programs. A minority of funding may go to community-based MDAs—these programs would treat adults along with children."
    C  =iferror(MEDIAN(E37:P37),"n/a")   <- as written in C37  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.9
    F  =S37   <- as written in F37  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0.9
    G:I,M,S  entered values: G=0.9, H=0.9, I=0.85, M=0.8, S=0.9  fmt 0%
    J,P  entered values: J=0.9, P=0.9  fmt 0.00%
    N  =S37   <- as written in N37  (pattern 3 of 4 in this row)  fmt 0%
        values: N=0.9
    O  =S37   <- as written in O37  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.9
    D:E,K:L,Q:R  EMPTY (no value, no formula)
[38] A="GiveDirectly - Standard Program"
[39] B="Percentage of transfers invested - Standard program" | Y="Best guess based on the increase in asset value relative to the size of the large-arm transfer in GiveDirectly's RCT." | Z="Based on balancing self reported data on spending from Give Directly follow-up surveys (http://www.givewell.org/node/2361#Datafromfollowupsurveys) in which investments in buildings, land, livestock, and businesses typically account for ~70% of spending with the RCT results which have investments as $505.94 (USD PPP) (within villages, or $601.88 across villages) on a transfer of $1,525 USDPPP (i.e.…" | AA="Moderately conservative"
    C  =MEDIAN(E39:P39)   <- as written in C39  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.39
    E:F,H:M,P,T:U  entered values: E=0.4, F=0.39, H=0.3, I=0.39, J=0.5, K=0.39, L=0.39, M=0.39, P=0.39, T=0.5, U=0.25  fmt 0%
    G  =S39   <- as written in G39  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.3946754098
    N  =33%   <- as written in N39  (pattern 3 of 6 in this row)  fmt 0%
        values: N=0.33
    O  =S39   <- as written in O39  (pattern 4 of 6 in this row)  fmt 0%
        values: O=0.3946754098
    S  =601.88/1525   <- as written in S39  (pattern 5 of 6 in this row)  fmt 0%
        values: S=0.3946754098
    AD  =HYPERLINK("https://www.princeton.edu/~joha/publications/Haushofer_Shapiro_UCT_2016.04.25.pdf","Haushofer & Shapiro 2016")   <- as written in AD39  (pattern 6 of 6 in this row)
        values: AD=Haushofer & Shapiro 2016
    D,Q:R,V:X,AB:AC  EMPTY (no value, no formula)
[40] B="Return on investment - Standard program" [note] | Y="Conservative guess, adjusted downward from the roof ROI calculation (see below on this sheet) due to not knowing survey methodology and inconsistent results, and the possibility that iron roofs may be a particularly good investment. See: http://www.givewell.org/node/2360#AvariantofGiveDirectly" | Z="Estimated ROI on an iron roof from the RCT of GiveDirectly's program. See Haushofer & Shapiro 2016, p. 33." | AA="Very conservative"
    C  =MEDIAN(E40:P40)   <- as written in C40  (pattern 1 of 5 in this row)  fmt 0%
        values: C=0.1
    E:F,H:M,P,S:U  entered values: E=0.1, F=0.15, H=0.1, I=0.1, J=0.1, K=0.1, L=0.12, M=0.1, P=0.1, S=0.1, T=0.15, U=0  fmt 0%
    G  =S40   <- as written in G40  (pattern 2 of 5 in this row)  fmt 0%
        values: G=0.1
    N  =S40   <- as written in N40  (pattern 3 of 5 in this row)  fmt 0%
        values: N=0.1
    O  =S40   <- as written in O40  (pattern 4 of 5 in this row)  fmt 0%
        values: O=0.1
    AD  =HYPERLINK("http://www.givewell.org/international/technical/programs/cash-transfers#What_return_on_investment_do_cash-transfer_recipients_earn","Cash Transfers — What return on investment do cash-transfer recipients earn?")   <- as written in AD40  (pattern 5 of 5 in this row)
        values: AD=Cash Transfers — What return on investme…
    D,Q:R,V:X,AB:AC  EMPTY (no value, no formula)
[41] B="Duration of investment benefits (in years) - Standard program" [note] | Y="Low end estimate. Investing for many years is hard for poor individuals that regularly experience income and expense shocks." | Z="Slightly lower than GiveDirectly's estimate of the lifespan of a roof (http://blog.givewell.org/2012/12/19/cost-effectiveness-of-nets-vs-deworming-vs-cash-transfers/)" | AA="GiveDirectly's estimate of the lifespan of a roof." | AB="Same as deworming" | AC="Arbitrary high upper estimate, since Haushofer and Shapiro 2013 reports that "most respondents were unable to put an upper bound on the durability of metal roofs." (http://files.givewell.org/files/DWDA%202009/Interventions/Cash%20Transfers/haushofer_shapiro_uct_2013.11.16.pdf, pg. 34)"
    C  =MEDIAN(E41:P41)   <- as written in C41  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=10
    E:N,P  entered values: E=20, F=15, G=10, H=8, I=20, J=10, K=20, L=10, M=20, N=10, P=10  fmt #,##0
    O  =N41   <- as written in O41  (pattern 2 of 2 in this row)  fmt #,##0
        values: O=10
    S:W  entered values: S=5, T=15, U=20, V=40, W=80
    D,Q:R  EMPTY (no value, no formula)
[42] B="Percent of investment returned when benefits end - Standard program" [note] | Y="Guess based on relative value of an iron roof investment after twenty years." | Z="Assumes half of the money invested will be returned at the end of the period of ROI benefits." | AA="Assumes no return of money invested." | AB="Assumes that all cash invested will be returned at the end of the period of ROI benefits."
    C  =MEDIAN(E42:P42)   <- as written in C42  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.25
    E:N,P,S:V  entered values: E=0.3, F=0.25, G=0, H=0.3, I=0.25, J=0.25, K=0.1, L=0.1, M=0.1, N=0.25, P=0.3, S=0.25, T=0.5, U=0, V=1  fmt 0%
    O  =N42   <- as written in O42  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.25
    D,Q:R  EMPTY (no value, no formula)
[43] B="Transfers as a percentage of total cost - Standard program" [note] | Y="GiveWell's best guess based on cost data from March 2016-July 2016." | Z="Based on incurred expenses over all time periods GiveWell has data for" | AA="GiveDirectly's published estimate on the proportion of public donations that go towards transfers—estimated using a different methodology than GiveWell"
    C  =MEDIAN(E43:P43)   <- as written in C43  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.81
    E:F,H,J:N,P,T:U  entered values: E=0.805, F=0.82, H=0.828, J=0.81, K=0.828, L=0.81, M=0.823, N=0.8, P=0.82, T=0.823, U=0.91  fmt 0%
    G  =S43   <- as written in G43  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.805
    I,S  entered values: I=0.805, S=0.805  fmt 0.0%
    O  =S43   <- as written in O43  (pattern 3 of 4 in this row)  fmt 0%
        values: O=0.805
    AD  =HYPERLINK("http://www.givewell.org/international/top-charities/give-directly#CashRatios","GiveDirectly Review — Cash Ratios")   <- as written in AD43  (pattern 4 of 4 in this row)
        values: AD=GiveDirectly Review — Cash Ratios
    D,Q:R,V:X,AC  EMPTY (no value, no formula)
[44] B="Weight of standard program in overall cost-effectiveness of GiveDirectly" [note] | Y="The universal basic income program is expected to cost 30 million dollars and all the funding will be secured before the first year of the program. We expect that GiveDirectly will be able to fully fund the UBI program with funding unrelated to GiveWell."
    C  =MEDIAN(E44:P44)   <- as written in C44  fmt 0%
        values: C=1
    E:P,S  entered values: E=1, F=0.9, G=1, H=0.85, I=1, J=1, K=1, L=0.8, M=1, N=1, O=1, P=1, S=1  fmt 0%
    D,Q:R  EMPTY (no value, no formula)
[45] A="GiveDirectly - UBI Program"
[46] B="Percentage of transfers invested - UBI" | Y="This input is the best guess from standard program discounted by 1/3 based on the expectation that people are more likely to spend transfers on immediate consumption when the transfers are monthly rather than lump-sum" | Z="Same as input for standard program—based on balancing self reported data on spending from Give Directly follow-up surveys (http://www.givewell.org/node/2361#Datafromfollowupsurveys) in which investments in buildings, land, livestock, and businesses typically account for ~70% of spending with the RCT results which have investments as $505.94 (USD PPP) (within villages, or $601.88 across villages) o…"
    C  =MEDIAN(E46:P46)   <- as written in C46  (pattern 1 of 5 in this row)  fmt 0%
        values: C=0.130779235
    E  =S39*(2/3)   <- as written in E46  (pattern 2 of 5 in this row)  fmt 0%
        values: E=0.2631169399
    F:K,N,P,T  entered values: F=0.05, G=0.05, H=0.26, I=0, J=0.26, K=0.1, N=0.1, P=0.13, T=0.5  fmt 0%
    L:M,S  =L39*(2/3)   <- as written in L46  (pattern 3 of 5 in this row)  fmt 0%
        values: L=0.26, M=0.26, S=0.2631169399
    O  =O39/3   <- as written in O46  (pattern 4 of 5 in this row)  fmt 0%
        values: O=0.1315584699
    AD  =HYPERLINK("https://www.princeton.edu/~joha/publications/Haushofer_Shapiro_UCT_2016.04.25.pdf","Haushofer & Shapiro 2016")   <- as written in AD46  (pattern 5 of 5 in this row)
        values: AD=Haushofer & Shapiro 2016
    D,Q:R,U:X,AA:AC  EMPTY (no value, no formula)
[47] B="Return on investment - UBI" [note] | Y="Conservative guess, adjusted downward from the roof ROI calculation (see below on this sheet) due to not knowing survey methodology and inconsistent results, and the possibility that iron roofs may be a particularly good investment. See: http://www.givewell.org/node/2360#AvariantofGiveDirectly" | Z="Estimated ROI on an iron roof from the RCT of GiveDirectly's program. See Haushofer & Shapiro 2016, p. 33." | AA="Very conservative"
    C  =MEDIAN(E47:P47)   <- as written in C47  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.1
    E:N,P,S:U  entered values: E=0.1, F=0.1, G=0.1, H=0.1, I=0, J=0.1, K=0.1, L=0.07, M=0.1, N=0.05, P=0.1, S=0.1, T=0.15, U=0  fmt 0%
    O  =O40   <- as written in O47  (pattern 2 of 3 in this row)  fmt 0%
        values: O=0.1
    AD  =HYPERLINK("http://www.givewell.org/international/technical/programs/cash-transfers#What_return_on_investment_do_cash-transfer_recipients_earn","Cash Transfers — What return on investment do cash-transfer recipients earn?")   <- as written in AD47  (pattern 3 of 3 in this row)
        values: AD=Cash Transfers — What return on investme…
    D,Q:R,V:X,AB:AC  EMPTY (no value, no formula)
[48] B="Expected annual consumption increase (without the UBI program)" [note] | Y="This input is highly speculative. Since 2000, per capita GDP in Kenya has grown at about 2% per year on average (holdong prices constant at 2010 levels). See http://data.worldbank.org/indicator/NY.GDP.PCAP.KD. Consumption won't necessarily track with changes in GDP." | Z="Since 2010, per capita GDP has grown at about 3% per year (holding prices constant at 2010 levels). See http://data.worldbank.org/indicator/NY.GDP.PCAP.KD."
    C  =MEDIAN(E48:P48)   <- as written in C48  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.02
    E:M,O:P,S:T  entered values: E=0.02, F=0.03, G=0.03, H=0.02, I=0.02, J=0.02, K=0.03, L=0.02, M=0.02, O=0.01, P=0.02, S=0.02, T=0.03  fmt 0%
    N  =S48   <- as written in N48  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.02
    D,Q:R  EMPTY (no value, no formula)
[49] B="Work participation adjustment" [note] | Y="Appropriate if you think that work paricipation will be unaffected." | Z="Canada's Mincome program and the United State's negative income tax experiments showed very small reductions in labor force participation. There are many external validity concerns, but an input around 95% may be appropriate if you expect similar effects from GiveDirectly's UBI program."
    C  =MEDIAN(E49:P49)   <- as written in C49  (pattern 1 of 3 in this row)  fmt 0%
        values: C=1
    E:M,P,S:T  entered values: E=1, F=1, G=1, H=1, I=0.95, J=1, K=1, L=1, M=1, P=0.95, S=1, T=0.95  fmt 0%
    N  =S49   <- as written in N49  (pattern 2 of 3 in this row)  fmt 0%
        values: N=1
    O  =S49   <- as written in O49  (pattern 3 of 3 in this row)  fmt 0%
        values: O=1
    D,Q:R  EMPTY (no value, no formula)
[50] B="Duration of investment benefits (in years) - UBI" [note] | Y="Low end estimate. Investing for many years is hard for poor individuals that regularly experience income and expense shocks." | Z="Slightly lower than GiveDirectly's estimate of the lifespan of a roof (http://blog.givewell.org/2012/12/19/cost-effectiveness-of-nets-vs-deworming-vs-cash-transfers/)" | AA="GiveDirectly's estimate of the lifespan of a roof." | AB="Same as deworming"
    C  =MEDIAN(E50:P50)   <- as written in C50  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=10
    E,S:V  entered values: E=5, S=5, T=15, U=20, V=40
    F:N,P  entered values: F=10, G=10, H=6, I=0, J=10, K=10, L=10, M=20, N=10, P=15  fmt #,##0
    O  =O41   <- as written in O50  (pattern 2 of 2 in this row)  fmt #,##0
        values: O=10
    D,Q:R  EMPTY (no value, no formula)
[51] B="Percent of investment returned when benefits end - UBI" [note] | Y="Guess based on relative value of an iron roof investment after twenty years." | Z="Assumes half of the money invested will be returned at the end of the period of ROI benefits." | AA="Assumes no return of money invested." | AB="Assumes that all cash invested will be returned at the end of the period of ROI benefits."
    C  =MEDIAN(E51:P51)   <- as written in C51  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.25
    E:N,P,S:V  entered values: E=0.25, F=0.25, G=0, H=0.3, I=0, J=0.25, K=0.25, L=0.1, M=0.1, N=0.25, P=0.25, S=0.25, T=0.5, U=0, V=1  fmt 0%
    O  =O42   <- as written in O51  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.25
    D,Q:R  EMPTY (no value, no formula)
[52] A="Malaria Consortium"
[53] B="DALYs averted per death of a 3- to 59-month old child averted — SMC" [note] | Y="Children under 3 months old are not treated with SMC. So, the median age of death averted (among under-5s) is probably slightly higher with SMC than with ITNs. (According to GBD, ~30% of under-5 malaria deaths occur in the first month of life. However, I'm not sure how many of the deaths averted by bednets are actually in the under-3 month age group.)"
    C  =median(E53:P53)   <- as written in C53  (pattern 1 of 3 in this row)
        values: C=9
    E:N,P  entered values: E=5, F=12, G=28, H=5.5, I=22.5, J=3, K=15, L=15, M=18, N=3.5, P=6
    O  =O63   <- as written in O53  (pattern 2 of 3 in this row)  fmt 0.0
        values: O=3.738571429
    AD  =HYPERLINK("http://www.givewell.org/charities/malaria-consortium","Malaria Consortium Review")   <- as written in AD53  (pattern 3 of 3 in this row)
        values: AD=Malaria Consortium Review
    D,Q:X,Z:AC  EMPTY (no value, no formula)
[54] B="Replicability adustment — SMC" [note] | Y="There were 7 RCTs on SMC with a total sample size of 10,921. The pooled risk reduction estimate of these RCTs is a 71% reduction in clinical malaria. A Cochrane review (Meremikwu et al. 2012) reviewed 6 of the 7 available SMC RCTs (one was released after the Cochrane review was written) and considered the SMC evidence to be high quality. More information is available on the "risk reduction" sheet …" | Z="Arbitrary discount"
    C  =median(E54:P54)   <- as written in C54  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.9
    E:I,K:N,P,S:T  entered values: E=0.9, F=0.9, G=0.9, H=0.7, I=0.9, K=0.9, L=0.9, M=0.85, N=0.85, P=0.8, S=0.9, T=0.8  fmt 0%
    J  =T54   <- as written in J54  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.8
    O  =L54   <- as written in O54  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.9
    D,Q:R  EMPTY (no value, no formula)
[55] B="External validity adjustment — SMC" [note] | Y="The 7 RCTs on SMC were done in areas similar to where Malaria Consortium-supported SMC programs are today and the RCTs were generally done in the mid-2000s. Note that we have a separate adjustment to account for declining child mortality over time. This input should be your best guess of whether the effect found in RCTs is over- or underestimated, only accounting for external validity consideratio…" | Z="Arbitrary discount. One may also want to use this input to discount the impact of SMC if one is particularly worried about drug resistance, potential rebound effects, or potential adverse events that are not included in the CEA. Happy to discuss why we've excluded these."
    C  =median(E55:P55)   <- as written in C55  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.9
    E:I,K:N,P,S:T  entered values: E=0.9, F=0.9, G=1, H=0.7, I=1, K=0.9, L=0.9, M=0.85, N=0.85, P=0.85, S=0.9, T=0.8  fmt 0%
    J  =T55   <- as written in J55  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.8
    O  =L55   <- as written in O55  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.9
    D,Q:R  EMPTY (no value, no formula)
[56] B="Alternate funders adjustment — SMC" | Y="We have not yet done a very detailed investigation of the global funding landscape for SMC, like we have for AMF. On one hand, it seems possible that other funders are less likely to offset donations to SMC, especially in Nigeria where it is expected that the Global Fund won't provide funding due to a recent corruption scandal and where Malaria Consortium would like to use additional funds. On the…" | Z="Alternate funders adjustment that is more similar to deworming, which we expect to have more global room for more funding."
    C  =median(E56:P56)   <- as written in C56  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.9
    E:I,K:M,P,S:T  entered values: E=0.78, F=0.95, G=0.95, H=0.95, I=0.9, K=0.9, L=0.9, M=0.95, P=0.78, S=0.78, T=0.95  fmt 0%
    J  =S56   <- as written in J56  (pattern 2 of 4 in this row)  fmt 0%
        values: J=0.78
    N  =T56   <- as written in N56  (pattern 3 of 4 in this row)  fmt 0%
        values: N=0.95
    O  =L56   <- as written in O56  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.9
    D,Q:R  EMPTY (no value, no formula)
[57] B="Relative value of a year of deworming in Baird to development benefits from 4-months of SMC coverage" [note] | S="ITNs input for similar parameter" | T="ITNs parameter * 1.2" | Y="This parameter is included for similar reasons to why it is included in the AMF CEA. To put SMC and ITNs in similar terms: it seems that ITNs had a relative risk reduction for malaria cases of ~50-60% while SMC had a pooled relative risk reduction for clinical malaria of ~70%. SMC also finds significant effects on reductions in anemia, like ITNs (though I haven't looked at how the magnitudes of th…" | Z="Arbitrary discount (because of the way this input works, multiplying by 1.2 would imply that 4-months of SMC coverage for a 3- to 59-month olds is 20% less valuable than one year of ITN coverage for a <14-year old)"
    C  =median(E57:P57)   <- as written in C57  (pattern 1 of 3 in this row)  fmt 0%
        values: C=13.5
    E:F  =E62*1.2   <- as written in E57  (pattern 2 of 3 in this row)  fmt 0%
        values: E=24, F=6
    G:N,P  entered values: G=2.4, H=20, I=5, J=2, K=12, L=15, M=5, N=20, P=20  fmt 0%
    O  =O62   <- as written in O57  (pattern 3 of 3 in this row)  fmt 0%
        values: O=20
    D  EMPTY (no value, no formula)
[58] B="If malaria were eliminated, the fraction of all-cause mortality that would be averted in 3- to 59-month olds in ACCESS-SMC countries" | Y="There are two methods for estimating the number of deaths that would be averted by anti-malaria interventions like SMC and ITNs. Method 1 is to use cause-specific mortality data to estimate the proportion of deaths that are due to malaria, and then use the estimated effectiveness of an anti-malaria intervention to calculate how many of those malaria deaths would be averted. Method 2 is to take the…" | Z="See the long note in Cell Z71 for an explanation of different methods for estimating malaria mortality. This suggested input uses Method 2: it uses the effect on all-cause mortality seen in the ITNs RCTs, discounts slightly for differences between ITNs and SMC, and then adjusts that effect in similar ways to how the ITNs CEA is adjusted. The ITNs RCTs imply that a much higher percentage of all-cau…" | AA="Average of WHO and GBD estimates of malaria mortality as a % of all-cause mortality across all of sub-Saharan Africa." | AB="Average of first two inputs, which use Method 1 and Method 2 respectively. (This input uses an average of GBD/WHO malaria-specific mortality data and ITNs-like modeling methods.)"
    C  =median(E58:P58)   <- as written in C58  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.4
    E:I,K,M,P,S:U  entered values: E=0.43, F=0.52, G=0.4, H=0.4, I=0.4, K=0.4, M=0.4, P=0.4, S=0.28, T=0.52, U=0.13  fmt 0%
    J  =T58   <- as written in J58  (pattern 2 of 6 in this row)  fmt 0%
        values: J=0.52
    L  =(S58+T58)/2   <- as written in L58  (pattern 3 of 6 in this row)  fmt 0%
        values: L=0.4
    N  =V58   <- as written in N58  (pattern 4 of 6 in this row)  fmt 0%
        values: N=0.4
    O  =AVERAGE(L58,H58)   <- as written in O58  (pattern 5 of 6 in this row)  fmt 0%
        values: O=0.4
    V  =(S58+T58)/2   <- as written in V58  (pattern 6 of 6 in this row)  fmt 0%
        values: V=0.4
    D,Q:R  EMPTY (no value, no formula)
[59] B="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" [note] | Y="The RCTs on SMC find that SMC had: a 71% reduction in clinical malaria incidence, a 73% reduction in severe malaria, and a 70% reduction in clinical malaria in 2 RCTs where SMC was given in addition to bednets. All of these results are highly statistically significant. However, the RCTs on SMC did not find a significant effect on mortality - the Cochrane authors argue that this was likely due to l…" | Z="Arbitrary discount"
    C  =median(E59:P59)   <- as written in C59  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.95
    E:I,K:N,P,S:T  entered values: E=1, F=0.8, G=0.8, H=0.8, I=1, K=1, L=1, M=1, N=0.9, P=1, S=1, T=0.75  fmt 0%
    J  =T59   <- as written in J59  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.75
    O  =AVERAGE(F59,H59,L59)   <- as written in O59  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.8666666667
    D,Q:R  EMPTY (no value, no formula)
[60] B="Relative risk for malaria outcome, intention to treat effect" | Y="Pooled risk reduction for clinical malaria in all 7 RCTs we know of (one released post-Cochrane). Unless otherwise noted, all of these estimates are based on intention to treat analyses. For details, see "Risk reduction" sheet here: https://docs.google.com/spreadsheets/d/1xSQZR0S4nTqrbrmkyMsw3WPbVBUv5oHSRQLs_7EAibc/edit#gid=1353615980" | Z="Pooled risk reduction for severe malaria (in the 2 RCTs that measured it). For details, see "Risk reduction" sheet here: https://docs.google.com/spreadsheets/d/1xSQZR0S4nTqrbrmkyMsw3WPbVBUv5oHSRQLs_7EAibc/edit#gid=1353615980" | AA="Pooled risk reduction for clinical malaria in 3 RCTs that also provided bednets to both the treatment and control groups. For details, see "Risk reduction" sheet here: https://docs.google.com/spreadsheets/d/1xSQZR0S4nTqrbrmkyMsw3WPbVBUv5oHSRQLs_7EAibc/edit#gid=1353615980" | AB="Pooled risk reduction for mortality in 6 RCTs (probably underpowered). The relative risk for mortality in the RCTs was 0.66 (95% CI: 0.31 to 1.39). For details, see "Risk reduction" sheet here: https://docs.google.com/spreadsheets/d/1xSQZR0S4nTqrbrmkyMsw3WPbVBUv5oHSRQLs_7EAibc/edit#gid=1353615980"
    C  =median(E60:P60)   <- as written in C60  (pattern 1 of 4 in this row)
        values: C=0.29
    E:I,K:M,P,S:V  entered values: E=0.29, F=0.29, G=0.29, H=0.29, I=0.29, K=0.29, L=0.29, M=0.29, P=0.29, S=0.29, T=0.27, U=0.3, V=0.66
    J  =S60   <- as written in J60  (pattern 2 of 4 in this row)
        values: J=0.29
    N  =S60   <- as written in N60  (pattern 3 of 4 in this row)
        values: N=0.29
    O  =L60   <- as written in O60  (pattern 4 of 4 in this row)
        values: O=0.29
    D,Q:R  EMPTY (no value, no formula)
[61] A="AMF"
[62] B="Relative value of a year of deworming in Baird to development benefits from a year of ITN coverage" [note] | Y="GiveWell assumption. This implies that a year of having a bednet available as a child is half as good as a year of deworming treatment as a child." | Z="Implies that a year of having a bednet available as a child is equally valuable to a year of deworming as a child."
    C  =MEDIAN(E62:P62)   <- as written in C62  (pattern 1 of 2 in this row)  fmt 0%
        values: C=12.5
    E  =2000%   <- as written in E62  (pattern 2 of 2 in this row)  fmt 0%
        values: E=20
    F:P,S:T  entered values: F=5, G=2, H=20, I=5, J=2, K=10, L=15, M=5, N=20, O=20, P=20, S=2, T=1  fmt 0%
    D,Q:R  EMPTY (no value, no formula)
[63] B="DALYs averted per death of an under-5 averted — AMF" [note] | Y="This number is the average of male and female life expectancy at age 5, using 5% discounting and standard age weights (valuing years in the middle of the life cycle more highly). To experiment with different % discounts, and different age-weights, see 'YLL per death' sheet." | Z="From Lopez et al. 2006, Table 5.1 pg 402. This number is the average of male and female life expectancy at age 5, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). To experiment with different % discounts, and different age-weights, see 'YLL per death' sheet." | AA="Conservative estimate, related to the fact that in cases where family size is a conscious choice, parents may choose to have more children following the death of a child. For more information on the relation between child mortality rates and fertility, see http://blog.givewell.org/2014/04/17/david-roodmans-draft-writeup-on-the-mortality-fertility-connection/." | AB="This number is the average of male and female life expectancy at age 5, using no discounting and uniform age weights (valuing all years the same). To experiment with different % discounts and different age-weights, see 'YLL per death' sheet." | AD=""YLL per death" tab"
    C  =MEDIAN(E63:P63)   <- as written in C63  (pattern 1 of 4 in this row)  fmt 0
        values: C=6.625
    E,G:N,P  entered values: E=4, G=26.16, H=4, I=15, J=3, K=12, L=13, M=15, N=3, P=5  fmt 0
    F  =33/4   <- as written in F63  (pattern 2 of 4 in this row)  fmt 0
        values: F=8.25
    O  =26.17/AVERAGE(4,10)   <- as written in O63  (pattern 3 of 4 in this row)  fmt 0.0
        values: O=3.738571429
    S  entered values: S=24.16  fmt 0.00
    T  =AVERAGE(36.46,36.59)   <- as written in T63  (pattern 4 of 4 in this row)  fmt 0.00
        values: T=36.525
    U:V  entered values: U=12, V=76.66
    D,Q:R  EMPTY (no value, no formula)
[64] B="Value of a malaria death prevented for an individual 5 or older relative to that of a child younger than 5" [note] | Y="Given the subjective nature of this values judgment, suggested inputs are not provided"
    C  =MEDIAN(E64:P64)   <- as written in C64  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: C=4
    E  =4   <- as written in E64  (pattern 2 of 3 in this row)  fmt 0
        values: E=4
    F:L,P  entered values: F=3, G=2, H=6, I=4, J=10, K=3, L=3, P=6.4  fmt 0
    M:N  entered values: M=3.5, N=5  fmt 0.0
    O  =16.08/O63   <- as written in O64  (pattern 3 of 3 in this row)  fmt 0.0
        values: O=4.301108139
    D  EMPTY (no value, no formula)
[65] B="Relative efficacy of ITNs for reducing mortality of individuals age 5 and older" [note] | Y="Conservative assumption. Implies that ITNs have no impact on malaria mortality for individuals age 5 and older." | Z="Assumes ITNs have some effect on indiviudals 5 and older mortality, but applies a discount for the lack of evidence on the link between 5 and over mortality and ITN coverage." | AA="Implies that ITNs reduce baseline age 5 and over malaria deaths by the same percentage that under 5 malaria deaths are reduced by."
    C  =MEDIAN(E65:P65)   <- as written in C65  fmt 0%
        values: C=0.5
    E:P,S:U  entered values: E=0.5, F=0.4, G=0.5, H=0.5, I=0.5, J=0.25, K=0.5, L=0.5, M=0.6, N=0.25, O=0.05, P=0.5, S=0, T=0.5, U=1  fmt 0%
    D,Q:R  EMPTY (no value, no formula)
[66] B="Replicability adjustment - ITNs" [note] | Y="Appropriate if Lengeler's summary effect definitely captured the true effect of ITNs." | Z="Arbitrary discount"
    C  =MEDIAN(E66:P66)   <- as written in C66  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.925
    E  =90%   <- as written in E66  (pattern 2 of 3 in this row)  fmt 0%
        values: E=0.9
    F:N,P,S:T  entered values: F=0.95, G=0.95, H=0.7, I=0.95, J=0.85, K=1, L=0.9, M=0.95, N=0.85, P=0.95, S=1, T=0.85  fmt 0%
    O  =AVERAGE(F66,H66,M66)   <- as written in O66  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.8666666667
    D,Q:R  EMPTY (no value, no formula)
[67] B="ITN alternative funders adjustment" [note] | Y="Based on GiveWell's most recent analysis of distributions that AMF could have funded but did not fund. See https://docs.google.com/spreadsheets/d/14k7XhbrDA_7Ponj_jdeI3HVXohwtYYworwYNCPWlgeI/edit?usp=sharing"
    C  =MEDIAN(E67:P67)   <- as written in C67  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.78
    E  =78%   <- as written in E67  (pattern 2 of 6 in this row)  fmt 0%
        values: E=0.78
    F:I,K:M,P,S  entered values: F=0.78, G=0.78, H=0.6, I=0.78, K=0.78, L=0.78, M=0.78, P=0.75, S=0.78  fmt 0%
    J  =S67   <- as written in J67  (pattern 3 of 6 in this row)  fmt 0%
        values: J=0.78
    N  =S67   <- as written in N67  (pattern 4 of 6 in this row)  fmt 0%
        values: N=0.78
    O  =S67   <- as written in O67  (pattern 5 of 6 in this row)  fmt 0%
        values: O=0.78
    AD  =HYPERLINK("https://docs.google.com/spreadsheets/d/14k7XhbrDA_7Ponj_jdeI3HVXohwtYYworwYNCPWlgeI/edit?usp=sharing","AMF ITN alternative funders adjustment spreadsheet")   <- as written in AD67  (pattern 6 of 6 in this row)
        values: AD=AMF ITN alternative funders adjustment s…
    D,Q:R,T:X,Z:AB  EMPTY (no value, no formula)
[68] B="External validity adjustment for declines in malaria mortality (to make ITN model consistent with SMC model) — Autocalculated" [note]
    C,E:P  =if(C58/0.52>0,C58/0.52,1)   <- as written in C68  fmt 0%
        values: C=0.7692307692, E=0.8269230769, F=1, G=0.7692307692, H=0.7692307692, I=0.7692307692, J=1, K=0.7692307692, L=0.7692307692, M=0.7692307692, N=0.7692307692, O=0.7692307692, P=0.7692307692
    D  EMPTY (no value, no formula)
[70]
    B  =HYPERLINK("https://docs.google.com/spreadsheets/d/1KiWfiAGX_QZhRbC9xkzf3I8IqsXC5kkr-nwY_feVlcM/edit#gid=1034883018","Click the ""Results"" tab below to view results or click here to open results in a new tab")   <- as written in B70
        values: B=Click the "Results" tab below to view re…
```
