# Calc Adherence adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Adherence"
[2] A="SMC is a three-day course of anti-malarial drugs, with day 1 observed by the community distributor, and days 2 and 3 administered by the child's caregiver. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1." [note]
[3] A="Parameters and assumptions"
[4] C="Source"
[5] A="Adjustment for social desirability bias" | C="This is a rough assumption. Given that adherence rates are reported by caregivers, we assume social desirability bias could cause caregivers to over-report administration of day 2 and day 3 doses. We are uncertain about how much of an adjustment to make here. See here for our review of Malaria Consortium's coverage survey methodology." [note]
    B  entered values: B=0.9  fmt 0%
[6] A="Average reduction in efficacy due to lack of adherence to 2nd and 3rd pills" | C="This is a rough assumption. The first dose is SP+AQ while the second and third doses are just AQ."
    B  entered values: B=0.5  fmt 0%
[8] A="Adherence adjustment calculations"
[9] A="Reported target population size" | B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Notes"
[10] A="Malaria Consortium target population, 2014 (Nigeria)" | E=""Our pioneering seasonal malaria chemoprevention work in Katsina, Nigeria exceeded our target of reaching 240,574 children to reach 277,091 children in 2014." Malaria Consortium, Annual review, 2014"
    D  entered values: D=277091  fmt #,##0
[11] A="ACCESS-SMC target population, 2015" | E="Subset of (3-59 month olds)"
    B:D  entered values: B=649693, C=275000, D=792133  fmt #,##0
[12] A="ACCESS-SMC target population, 2016" | E="Subset of (3-59 month olds)"
    B:C  ='Source 2016 ACCESS-SMC costs'!B27   <- as written in B12  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1462033, C=591072
    D  ='Source 2016 ACCESS-SMC costs'!G27   <- as written in D12  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=1783883
[13] A="Malaria Consortium target population, 2017"
    B:C  ='Source Coverage, 2017-2022'!B62   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1737814, C=634405.892
    D  ='Source Coverage, 2017-2022'!E62   <- as written in D13  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2107860.528
[14] A="Malaria Consortium target population, 2018"
    B:D  ='Source Coverage, 2017-2022'!B111   <- as written in B14  fmt #,##0
        values: B=892245, C=742015, D=2302493
[15] A="Malaria Consortium target population, 2019"
    B:D  ='Source Coverage, 2017-2022'!B172   <- as written in B15  fmt #,##0
        values: B=1323841, C=982616, D=3872293
[16] A="Malaria Consortium target population, 2020"
    B:D  ='Source Coverage, 2017-2022'!B226   <- as written in B16  fmt #,##0
        values: B=1624300, C=964894, D=4313457
[17] A="Malaria Consortium target population, 2021"
    B:C  ='Source Coverage, 2017-2022'!B280   <- as written in B17  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2021753, C=1080566
    D  ='Source Coverage, 2017-2022'!D$280+'Source Coverage, 2017-2022'!E$280   <- as written in D17  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=8041804
[18] A="Malaria Consortium target population, 2022"
    B  ='Source Coverage, 2017-2022'!B340+'Source Coverage, 2017-2022'!C340   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2107982
    C  ='Source Coverage, 2017-2022'!D340   <- as written in C18  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1200706
    D  ='Source Coverage, 2017-2022'!E340+'Source Coverage, 2017-2022'!F340   <- as written in D18  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=10719880
[21] A="Reported adherence rates"
[22] A="% reported dose duration after first day as 2 days, 2014 (Malaria Consortium)" | E="See Table 5.2.4, Pg. 28, Malaria Consortium, Nigeria SMC evaluation report, 2014"
    D  entered values: D=0.858  fmt 0.00%
[23] A="Adherence to all 3 SMC doses, 2015 (ACCESS SMC)"
    B:D  entered values: B=0.97, C=0.97, D=0.842  fmt 0%
[24] A="Adherence to all 3 SMC doses, 2016 (ACCESS SMC)"
    B:D  entered values: B=0.97, C=0.97, D=0.86  fmt 0%
[25] A="Adherence rate from post-round survey, 2020 (Malaria Consortium)"
    B  ='Source Adherence, 2020'!D7   <- as written in B25  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.993
    C  ='Source Adherence, 2020'!D11   <- as written in C25  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.942
    D  ='Source Adherence, 2020'!D13   <- as written in D25  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.944
[26] A="Adherence rate from post-round survey, 2021 (Malaria Consortium)"
    B  =average('Source Adherence, 2021'!C8:C10,'Source Adherence, 2021'!C6)   <- as written in B26  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.97925
    C  ='Source Adherence, 2021'!C16   <- as written in C26  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.963
    D  ='Source Adherence, 2021'!C21   <- as written in D26  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.986
[27] A="Adherence rate from post-round survey, 2022 (Malaria Consortium)"
    B  ='Source Adherence, 2022'!C12   <- as written in B27  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.989
    C  ='Source Adherence, 2022'!C16   <- as written in C27  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.967
    D  ='Source Adherence, 2022'!C28   <- as written in D27  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.978
[29] A="Average adherence rates by country"
[30] A="Weighted average adherence by target population (2020-2022)" | E="We calculate average adherence from the most recent adherence data (2020, 2021, and 2022)"
    B:D  =AVERAGE.WEIGHTED(B25:B27,B16:B18)   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  fmt 0%
        values: B=0.9867033696, C=0.958237474, D=0.9744323899
[31] A="Weighted average adherence after social desirability adjustment" | E="We assume some amount of over-reporting of adherence rates by caregivers."
    B:D  =B30*$B$5   <- as written in B31  fmt 0%
        values: B=0.8880330326, C=0.8624137266, D=0.8769891509
[32] A="Overall adjustment due to lack of adherence to second and third doses" | E="We calculate an overall adjustment based on the lost efficacy from missed doses."
    B:D  =1-(1-B31)*$B$6   <- as written in B32  fmt 0%
        values: B=0.9440165163, C=0.9312068633, D=0.9384945755
[34] A="Average adherence rates by year"
[35] A="Average adherence adjustment (weighted by target population), 2015" | C="We calculate average adherence adjustments per year based on the overall adjustment calculated in row 32, which uses adherence rates from 2020-2022. We then weight each country's adherence adjustment based on the target population for that year's SMC campaign to arrive at an overall yearly average adjustment."
    B  =SUMPRODUCT(B11:D11,$B$32:$D$32)/sum(B11:D11)   <- as written in B35  fmt 0.0%
        values: B=0.9394168853
[36] A="Average adherence adjustment (weighted by target population), 2016"
    B  =SUMPRODUCT(B12:D12,$B$32:$D$32)/sum(B12:D12)   <- as written in B36  fmt 0.0%
        values: B=0.9394759956
[37] A="Average adherence adjustment (weighted by target population), 2017"
    B  =SUMPRODUCT(B13:D13,$B$32:$D$32)/sum(B13:D13)   <- as written in B37  fmt 0.0%
        values: B=0.9396045418
[38] A="Average adherence adjustment (weighted by target population), 2018"
    B  =SUMPRODUCT(B14:D14,$B$32:$D$32)/sum(B14:D14)   <- as written in B38  fmt 0.0%
        values: B=0.938372478
[39] A="Average adherence adjustment (weighted by target population), 2019"
    B  =SUMPRODUCT(B15:D15,$B$32:$D$32)/sum(B15:D15)   <- as written in B39  fmt 0.0%
        values: B=0.9385187145
[40] A="Average adherence adjustment (weighted by target population), 2020"
    B  =SUMPRODUCT(B16:E16,$B$32:$E$32)/sum(B16:D16)   <- as written in B40  fmt 0.0%
        values: B=0.938775253
[41] A="Average adherence adjustment (weighted by target population), 2021"
    B  =SUMPRODUCT(B17:E17,$B$32:$E$32)/sum(B17:D17)   <- as written in B41  fmt 0.0%
        values: B=0.9387897217
[42] A="Average adherence adjustment (weighted by target population), 2022"
    B  =SUMPRODUCT(B18:E18,$B$32:$E$32)/sum(B18:D18)   <- as written in B42  fmt 0.0%
        values: B=0.938700566
[44] A="Sources"
[45] A="ACCESS-SMC target SMC population size, 2015" | B:C="Private ACCESS-SMC coverage information" | D="Pg. 1, ACCESS-SMC, Nigeria coverage summary report 2015. We do not have details on the methodology for learning about adherence; we believe it is simply self-reported. "Reported adherence to the three day course of SMC was good, with 84% of those who had received SMC reporting that the full course was given." Pg. 2, ACCESS-SMC, Nigeria coverage summary report 2015."
[46] A="ACCESS-SMC target SMC population size, 2016" | B="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Burkina_Faso.pdf" | C="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Chad.pdf" | D="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Nigeria.pdf"
[48] A="Comparative figures from academic literature"
[50] A="Measure" | B="Estimate" | C="Source" | G="More details"
[51] A="% adherence days 2 & 3 of AQ, among people who received initial doses from Village health workers" | C="We do not know details of the methodology. This presentation cites Bojang et al. 2011. See Slide 11, http://www.lshtm.ac.uk/eph/ide/research/teg-symposium/40thanniversary/diader_presentation.pdf" | G=""During the November treatment round, 98% of children were reported to have received both additional AQ doses at home, and 5% of those who received treatment were reported to have vomited the drug." Bojang et al. 2011, Pg 5." [note]
    B  entered values: B=0.98  fmt 0%
[52] A="% of children who took all 3 days of SP-AQ course" | C="We do not know the details of the methodology for how adherence information was collected. "SP-AQ coverage remained higher than 80% each month in the study area, and adherence to SP-AQ (percentage of children who took the full three-day course) was 83% with no difference between arms (n=1140, p=0.38)." Pg. 2, http://www.clintonhealthaccess.org/content/uploads/2016/01/SMC-2014-4Jan2016.pdf" | G="-"
    B  entered values: B=0.83  fmt 0%
[53] A="% of children who took all 3 days of SP-AQ course" | B=""close to 100%"" | C="We do not have details on the methodology, but the authors of this study seem to think the reports on adherence were unreliable: "Reported adherence to the three day course of SMC was very high: close to 100% in all communities and exactly 100% in a number of communities. However, it is unlikely that adherence was in reality this high, as during the qualitative component of this study, some caregi…" | G="-"
[54] A="Adherence to the antimalarial artemether / lumefantrine (AL)" | C="See Table 3, Pg. 7, Banek et al. 2014, a review of adherence to antimalarials. This estimate is taken from the RCT with Study author "Bell" in Malawi 2004-2006, sample size 841. We took the estimate of adherence to AL that used electronic monitoring (MEMS). More detail below. "A single study in Malawi reported using MEMS to measure ACT adherence [67]. The use of MEMS was limited to a subset of pat…" | G="For AL dose schedule, see https://www.drugs.com/dosage/artemether-lumefantrine.html. For adults: "4 tablets as single initial dose, followed by 4 tablets after 8 hours, and then 4 tablets twice a day (morning and evening) for the following 2 days (total course: 24 tablets)". For children, the schedule is similar but with smaller numbers of tablets."
    B  =(92%+90.6%)/2   <- as written in B54  fmt 0%
        values: B=0.913
[55] A="Adherence to artemether-lumefantrine (AL)" | C="Methodology: "Smart blister packs were designed to look identical to locally available AL blister packs and to record the date and time each tablet was removed from packaging. Patients obtaining AL at randomly selected health facilities and drug stores were followed up at home three days later and interviewed about each dose of AL taken. Blister packs were requested for pill count and extraction o…" | G="For AL dose schedule, see https://www.drugs.com/dosage/artemether-lumefantrine.html. For adults: "4 tablets as single initial dose, followed by 4 tablets after 8 hours, and then 4 tablets twice a day (morning and evening) for the following 2 days (total course: 24 tablets)". For children, the schedule is similar but with smaller numbers of tablets."
    B  entered values: B=0.67  fmt 0%
[56] A="Adherence to "once daily" medication" | C="See Figure 1, Pg. 490, Osterberg and Blaschke 2005. It says "Data are from Claxton et al. [2001]". We do not know the details of the methodology for arriving at this estimate." | G="http://www.ub.edu/farmaciaclinica/projectes/webquest/WQ1/docs/osterberg.pdf"
    B  entered values: B=0.78  fmt 0%
[57] A="Unweighted average"
    B  =AVERAGE(B51:B56)   <- as written in B57  fmt 0%
        values: B=0.8346
```
