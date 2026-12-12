# Adherence

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Data" | G="Rough modeling of adherence"
[3] A="Information from ACCESS-SMC 2015 and 2016"
[4] B="For those that had SMC at the last cycle, adherence to all 3 doses" | D="Source"
    H,K  entered values: H=2015, K=2016
[5] A="Country" | F="-" | G="Country" | H="ACCESS-SMC's 2015 target population (subset of 3-59 month olds) for SMC" [note] | I="Target population in country as a fraction of total kids targeted" | J="Fraction of all targeted children that reportedly adhered to all 3 doses" | K="ACCESS-SMC's 2016 target population (subset of 3-59 month olds) for SMC" [note] | L="Target population in country as a fraction of total kids targeted" | M="Fraction of all targeted children that reportedly adhered to all 3 doses"
    B:E  entered values: B=2015, C=2016, D=2015, E=2016
[6] A="Burkina Faso" | D="Private ACCESS-SMC coverage information" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Burkina_Faso.pdf" | F="-" | G="Burkina Faso"
    B  entered values: B=0.972  fmt 0.00%
    C  entered values: C=0.97  fmt 0%
    H  entered values: H=649693  fmt #,##0
    I  =H6/$H$13   <- as written in I6  (pattern 1 of 5 in this row)  fmt 0%
        values: I=0.2297816821
    J  =B6*I6   <- as written in J6  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.223347795
    K  ='2016 ACCESS-SMC costs'!B27   <- as written in K6  (pattern 3 of 5 in this row)  fmt #,##0
        values: K=1462033
    L  =Coverage!L22/$K$13   <- as written in L6  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.2501154748
    M  =L6*C6   <- as written in M6  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.2426120105
[7] A="Chad" | D="Private ACCESS-SMC coverage information" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Chad.pdf" | F="-" | G="Chad"
    B:C  entered values: B=0.96, C=0.97  fmt 0%
    H  entered values: H=275000  fmt #,##0
    I  =H7/$H$13   <- as written in I7  (pattern 1 of 5 in this row)  fmt 0%
        values: I=0.09726126427
    J  =B7*I7   <- as written in J7  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.0933708137
    K  ='2016 ACCESS-SMC costs'!C27   <- as written in K7  (pattern 3 of 5 in this row)  fmt #,##0
        values: K=591072
    L  =Coverage!L23/$K$13   <- as written in L7  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.1011169063
    M  =L7*C7   <- as written in M7  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.09808339914
[8] A="Guinea" | D="Private ACCESS-SMC coverage information" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Guinea.pdf" | F="-" | G="Guinea"
    B  entered values: B=0.943  fmt 0.00%
    C  entered values: C=0.98  fmt 0%
    H  entered values: H=210047  fmt #,##0
    I  =H8/$H$13   <- as written in I8  (pattern 1 of 5 in this row)  fmt 0%
        values: I=0.074288861
    J  =B8*I8   <- as written in J8  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.07005439593
    K  ='2016 ACCESS-SMC costs'!D27   <- as written in K8  (pattern 3 of 5 in this row)  fmt #,##0
        values: K=438124
    L  =Coverage!L24/$K$13   <- as written in L8  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.0749515177
    M  =L8*C8   <- as written in M8  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.07345248734
[9] A="Mali" | D="Private ACCESS-SMC coverage information" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Mali.pdf" | F="-" | G="Mali"
    B  entered values: B=0.992  fmt 0.00%
    C  entered values: C=0.97  fmt 0%
    H  entered values: H=809638  fmt #,##0
    I  =H9/$H$13   <- as written in I9  (pattern 1 of 5 in this row)  fmt 0%
        values: I=0.2863506017
    J  =B9*I9   <- as written in J9  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.2840597969
    K  ='2016 ACCESS-SMC costs'!E27   <- as written in K9  (pattern 3 of 5 in this row)  fmt #,##0
        values: K=1479395
    L  =Coverage!L25/$K$13   <- as written in L9  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.2530856573
    M  =L9*C9   <- as written in M9  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.2454930876
[10] A="Niger" | B:C="NA" | D:F="-" | G="Niger" | H:M="-"
[11] A="Nigeria" | D="Pg. 1, ACCESS-SMC, Nigeria coverage summary report 2015. We do not have details on the methodology for learning about adherence; we believe it is simply self-reported. "Reported adherence to the three day course of SMC was good, with 84% of those who had received SMC reporting that the full course was given." Pg. 2, ACCESS-SMC, Nigeria coverage summary report 2015." | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Nigeria.pdf" | F="-" | G="Nigeria"
    B  entered values: B=0.842  fmt 0.00%
    C  entered values: C=0.86  fmt 0%
    H  entered values: H=792133  fmt #,##0
    I  =H11/$H$13   <- as written in I11  (pattern 1 of 5 in this row)  fmt 0%
        values: I=0.2801594802
    J  =B11*I11   <- as written in J11  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.2358942823
    K  ='2016 ACCESS-SMC costs'!G27   <- as written in K11  (pattern 3 of 5 in this row)  fmt #,##0
        values: K=1783883
    L  =Coverage!L27/$K$13   <- as written in L11  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.3051755627
    M  =L11*C11   <- as written in M11  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.2624509839
[12] A="The Gambia" | D="Private ACCESS-SMC coverage information" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_The_Gambia.pdf" | G="The Gambia"
    B:C  entered values: B=0.98, C=0.99  fmt 0%
    H  entered values: H=90925  fmt #,##0
    I  =H12/$H$13   <- as written in I12  (pattern 1 of 5 in this row)  fmt 0%
        values: I=0.03215811074
    J  =B12*I12   <- as written in J12  (pattern 2 of 5 in this row)  fmt 0%
        values: J=0.03151494853
    K  ='2016 ACCESS-SMC costs'!H27   <- as written in K12  (pattern 3 of 5 in this row)  fmt #,##0
        values: K=90925
    L  =Coverage!L28/$K$13   <- as written in L12  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.01555488114
    M  =L12*C12   <- as written in M12  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.01539933233
    F  EMPTY (no value, no formula)
[13] G="Total"
    H,J:K,M  =sum(H6:H12)   <- as written in H13  fmt #,##0
        values: H=2827436, J=0.9382420324, K=5845432, M=0.9374913009
    I,L  EMPTY (no value, no formula)
[15] A="Information from Malaria Consortium's northern Nigeria SMC work, 2014" | G="Weighted average"
    H  =(J13*H13+M13*K13)/(H13+K13)   <- as written in H15  fmt 0.00%
        values: H=0.9377360464
[17] A="Question" | B="Answer given" | C="Percent who gave this answer" | D="Source" | F="-" | I="Source"
[18] A="1st dose directly observed by community caregivers" | B="Yes" | D="See Table 5.2.4, Pg. 28, Malaria Consortium, Nigeria SMC evaluation report, 2014" | F="-" | G="% of first doses that aren't directly observed" | I="See cell C18 on this sheet"
    C  entered values: C=0.672  fmt 0.00%
    H  entered values: H=0.3  fmt 0%
[19] A="Dose duration after first day" | B="2 days (this is the correct answer)" | D="See Table 5.2.4, Pg. 28, Malaria Consortium, Nigeria SMC evaluation report, 2014" | G="Adherence rate to first doses that aren't directly observed" | I="Arbitrary assumption"
    C  entered values: C=0.858  fmt 0.00%
    H  =H20   <- as written in H19  fmt 0%
        values: H=0.8439624417
[20] G="Adherence rate to second and third doses" | I="Discount from ACCESS-SMC results (see calculation)"
    H  =H15*0.9   <- as written in H20  fmt 0%
        values: H=0.8439624417
[21] G="Average reduction in efficacy due to lack of adherence to 2nd and 3rd pills" | I="Guess. The first dose is SP+AQ while the second and third doses are just AQ."
    H  entered values: H=0.5  fmt 0%
[22] A="Information from academic literature about adherence"
[23] G="Overall adherence adjustment" | I="Calculation"
    H  =1-(H18-H18*H19)-((1-H20)*H21)   <- as written in H23  fmt 0%
        values: H=0.8751699534
[24] A="Measure" | B="Estimate" | C="Source" | D="More details"
[25] A="% adherence days 2 & 3 of AQ, among people who received initial doses from Village health workers" | C="We do not know details of the methodology. This presentation cites Bojang et al. 2011. See Slide 11, http://www.lshtm.ac.uk/eph/ide/research/teg-symposium/40thanniversary/diader_presentation.pdf" | D="-"
    B  entered values: B=0.98  fmt 0%
[26] A="% of children who took all 3 days of SP-AQ course" | C="We don't know the details of the methodology for how adherence information was collected. "SP-AQ coverage remained higher than 80% each month in the study area, and adherence to SP-AQ (percentage of children who took the full three-day course) was 83% with no difference between arms (n=1140, p=0.38)." Pg. 2, http://www.clintonhealthaccess.org/content/uploads/2016/01/SMC-2014-4Jan2016.pdf" | D="-"
    B  entered values: B=0.83  fmt 0%
[27] A="% of children who took all 3 days of SP-AQ course" | B=""close to 100%"" | C="We don't have details on the methodology, but the authors of this study seem to think the reports on adherence were unreliable: "Reported adherence to the three day course of SMC was very high: close to 100% in all communities and exactly 100% in a number of communities. However, it is unlikely that adherence was in reality this high, as during the qualitative component of this study, some caregiv…" | D="-"
[28] A="Adherence to the antimalarial artemether / lumefantrine (AL)" | C="See Table 3, Pg. 7, Banek et al. 2014, a review of adherence to antimalarials. This estimate is taken from the RCT with Study author "Bell" in Malawi 2004-2006, sample size 841. We took the estimate of adherence to AL that used electronic monitoring (MEMS). More detail below. "A single study in Malawi reported using MEMS to measure ACT adherence [67]. The use of MEMS was limited to a subset of pat…" | D="For AL dose schedule, see https://www.drugs.com/dosage/artemether-lumefantrine.html. For adults: "4 tablets as single initial dose, followed by 4 tablets after 8 hours, and then 4 tablets twice a day (morning and evening) for the following 2 days (total course: 24 tablets)". For children, the schedule is similar but with smaller numbers of tablets." | E="-"
    B  =(92%+90.6%)/2   <- as written in B28  fmt 0%
        values: B=0.913
[29] A="Adherence to artemether-lumefantrine (AL)" | C="Methodology: "Smart blister packs were designed to look identical to locally available AL blister packs and to record the date and time each tablet was removed from packaging. Patients obtaining AL at randomly selected health facilities and drug stores were followed up at home three days later and interviewed about each dose of AL taken. Blister packs were requested for pill count and extraction o…" | D="For AL dose schedule, see https://www.drugs.com/dosage/artemether-lumefantrine.html. For adults: "4 tablets as single initial dose, followed by 4 tablets after 8 hours, and then 4 tablets twice a day (morning and evening) for the following 2 days (total course: 24 tablets)". For children, the schedule is similar but with smaller numbers of tablets." | E:F="-"
    B  entered values: B=0.67  fmt 0%
[30] A="Adherence to "once daily" medication" | C="See Figure 1, Pg. 490, Osterberg and Blaschke 2005. It says "Data are from Claxton et al. [2001]". We do not know the details of the methodology for arriving at this estimate." | D="http://www.ub.edu/farmaciaclinica/projectes/webquest/WQ1/docs/osterberg.pdf" | E="https://www.ncbi.nlm.nih.gov/pubmed/11558866" | F="-"
    B  entered values: B=0.78  fmt 0%
```
