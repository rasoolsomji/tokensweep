# Reach

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Reach"
[2] A="Estimate" | B="Description" | C="Source" | D="Unit" | E="Inputs/averages" | F="Ghana" [note] | G="Nigeria" | H="Pakistan" | I="Ethiopia" | J="India" | K="Chad" | L="Guinea-Bissau" | M="Sierra Leone" | N="Angola" | O="Côte d'Ivoire"
[3] A="Total Reach / year at scale"
[4] A="Estimated number of births reached / year"
    F:O  =F15   <- as written in F4  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=526701.0975, G=1614597.97, H=2443130.59, I=1260445.295, J=6791700.24, K=165858.435, L=29590.6425, M=161167.1175, N=642337.05, O=628110.63
[5] A="Estimated number of facilities reached / year"
    F:O  =F16   <- as written in F5  fmt #,##0
        values: F=597.1103609, G=3914.848177, H=2917.754971, I=3814, J=14555.143, K=922.8516012, L=51.89338246, M=296.5641392, N=1325.092251, O=1910.175
[6] A="Master Mentors Required"
    F:O  =F5/$E$20   <- as written in F6  fmt #,##0
        values: F=95.58605574, G=626.6930212, H=467.0772902, I=610.5491388, J=2330.002629, K=147.7310567, L=8.307147343, M=47.47429989, N=212.1221638, O=305.7828267
[7] A="In-house Trainers Required"
    F:O  =MAX(1,F6/$E$34)   <- as written in F7  fmt #,##0.0
        values: F=1.911721115, G=12.53386042, H=9.341545803, I=12.21098278, J=46.60005257, K=2.954621134, L=1, M=1, N=4.242443275, O=6.115656535
[8] A="In-house Supervisors Required"
    F:O  =MAX(1,F6/$E$35)   <- as written in F8  fmt #,##0.0
        values: F=6.372403716, G=41.77953475, H=31.13848601, I=40.70327592, J=155.3335086, K=9.848737115, L=1, M=3.164953326, N=14.14147758, O=20.38552178
[9] A="Number of Births that occur in health care facilities + reach"
[10] A="Number of births per year across entire in country in 2023" | C="Our World In Data" | D="Count"
    F:O  =INDEX('Data for Reach - # Births'!$D:$D, MATCH(1, ('Data for Reach - # Births'!$A:$A=F2)*('Data for Reach - # Births'!$C:$C=2023), 0))   <- as written in F10  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=888947, G=7509758, H=6882058, I=4105685, J=23219488, K=819054, L=64679, M=258903, N=1381370, O=997001
[11] A="Proportion of facility deliveries" | C="DHS 2024" | D="%"
    F:O  entered values: F=0.79, G=0.43, H=0.71, I=0.614, J=0.78, K=0.27, L=0.61, M=0.83, N=0.62, O=0.84  fmt 0%
[12] A="Total number of addressable deliveries" | B="The total number of addressable deliveries are those that occur within facilities, as this is an in-service training program." | C="Calculation" | D="Count"
    F:O  =F11*F10   <- as written in F12  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=702268.13, G=3229195.94, H=4886261.18, I=2520890.59, J=18111200.64, K=221144.58, L=39454.19, M=214889.49, N=856449.4, O=837480.84
[13] A="% of births covered at scale" | B="The organization probably won't be able to cover all facilities the country (or may choose not to, for cost-effectiveness or additionality reasons). If a county has fewer than 1,000,000 facility births, we assume we can cover 75% of them. If a country has over 5,000,000, we assume we can cover 37.5% of it (still massive); we assume 50% for the rest." | D="%" | E="Filip update"
    F:O  =IF(F12>5*10^6,0.375,IF(F12<1*10^6,0.75,0.5))   <- as written in F13  fmt 0%
        values: F=0.75, G=0.5, H=0.5, I=0.5, J=0.375, K=0.75, L=0.75, M=0.75, N=0.75, O=0.75
[14] A="Yearly births per facility" | B="Note that this figure is a big driver of cost-effectiveness" | D="Count" | E="Filip update"
    F:O  =F38   <- as written in F14  fmt #,##0
        values: F=882.0833333, G=412.4292685, H=837.3323375, I=330.4785776, J=466.6185855, K=179.7238416, L=570.2199606, M=543.4477612, N=484.7489294, O=328.8236052
[15] A="Number of births reached by program, yearly" | D="Count"
    F:O  =F12*F13   <- as written in F15  fmt [>999999]0,,"M";[>999]0,"K";0
        values: F=526701.0975, G=1614597.97, H=2443130.59, I=1260445.295, J=6791700.24, K=165858.435, L=29590.6425, M=161167.1175, N=642337.05, O=628110.63
[16] A="Facilities supported at scale, per year" | D="Count"
    F:O  =F15/F14   <- as written in F16  fmt #,##0
        values: F=597.1103609, G=3914.848177, H=2917.754971, I=3814, J=14555.143, K=922.8516012, L=51.89338246, M=296.5641392, N=1325.092251, O=1910.175
[19] A="Number of HC faclities Master Mentors (MMs) can train and supervise in a year"
[20] A="Number of HC facilities one MM can train per year" | B="Assuming that MMs work 3 days per week (allow for travel, etc.) for 47 weeks on average. Dividing this by the total number of days required to train 1 HC facility per year, gives us the total number of HC facilities 1 MM can train a year/" | C="Calculation" | D="Count"
    E  =3*47/E21   <- as written in E20  fmt #,##0.0
        values: E=6.246835443
[21] A="Total number of working days required per MM to train 1 HC facility" | D="Days"
    E  =sum(E22:E27)   <- as written in E21  fmt #,##0.0
        values: E=22.57142857
[22] A="Days for LDHF Training Session 1" | B="Month 1: LDHF Session 1 (4 days)" | C="Gomez 2018" | D="Days"
    E  entered values: E=4  fmt #,##0.0
[23] A="Days for in-facility champion (IFC) training" | B="A 1-day session that prepares 2–3 SBAs at each facility to take on the IFC role. Month 1 onwards: Weekly IFC-led practice sessions begin, supported by mMentoring (phone + SMS) Months 2–12: Weekly IFC-led practice sessions continue, mMentoring continues, periodic MM visits" | C="Gomez 2018" | D="Days"
    E  entered values: E=1  fmt #,##0.0
[24] A="Days for LDHF training Session 2" | B="Month 2: LDHF Session 2 (4 days) → another 4 days of MM presence at the facility" | C="Gomez 2018" | D="Days"
    E  entered values: E=4  fmt #,##0.0
[25] A="Days MM onsite coaching visits per HC facility per year" | B="Estimate that the MMs visit the sites 2 times per year, for 1 day at a time. Plus one day for travel Note that this might not be needed, as the study authors said "We found no significant difference in the mortality rates as a result of a master mentor being present at a study site." Gomez 2018" | C="Subjective Estimate" | D="Days"
    E  entered values: E=4  fmt #,##0.0
[26] A="Days that one MM uses for mMentoring Phonecalls per HC facility per year" | B=""Hierarchy of phone calls to discuss skills practice, cases, and any questions that arise by trainees." "Phone calls made to recipients, duration of call." Per Willcox 2017 study. The Gomez and Willcox papers do not specify the frequency or duration of mMentoring phone calls between master mentors and peer practice coordinators. The papers describe the calls as part of a 12-month period of follow-…" | C="Subjective Estimate" | D="Days"
    E  =2*(46/2)/7   <- as written in E26  fmt #,##0.0
        values: E=6.571428571
[27] A="Days that one MM uses to coordinate with 1 HC facility per year" | B="This line captures MM time spent on activities that support the LDHF sessions but happen outside the actual training days at the facility: scheduling, materials prep, communication with the facility before each visit, follow-up administrative work after each visit, and coordination of the ongoing mentoring schedule. Estimated as: 1 day of prep and coordination associated with LDHF1 1 day of prep a…" | C="Subjective Estimate" | D="Days"
    E  entered values: E=3  fmt #,##0.0
[28] A="mMentoring Text Messages" | B=""Automated practice reminders and interactive SMS based quiz questions on trained content" "Telerivet system license, phone for sending messages, phone calls"" | C:E="-"
[30] A="Number of in-house trainers and supervisors needed" | B="Logic: (1) We employ an in-house trianer; (2) the in-house trainer trains MMs; (3) MMs deliver LDHF training + train & supervise IFCs; (4) in-house supervisors supervise MMs. Correct?"
[31] A="Days for training of MMs" | B="Initial + Refresher. The Willcox 2017 study reported they trained and MMs for 8 days (same for refresher)" | C="Willcox 2017" | D="days" | F="Not used"
    E  entered values: E=16  fmt 0.0
[32] A="Max number of MM training sessions per year per in-house trainer" | B="Assume 70% of their time on training sessions" | D="sessions" | F="How did we get this number? (My calculation would be something like: 250 working days per year / 16 days per training * 70% ~= 11"
    E  entered values: E=5  fmt 0.0
[33] A="Number of MMs per training session" | B="Number of MMs trained per session" | C="Willcox 2017" | D="count"
    E  entered values: E=10  fmt 0.0
[34] A="Number of MMs an in-house trainer can train / year at scale" | D="count"
    E  =E33*E32   <- as written in E34  fmt 0.0
        values: E=50
[35] A="Number of MMs a supervisor can supervise / year at scale" | B="Assumption" | D="count"
    E  entered values: E=15  fmt 0.0
[37] A="Country-specific breakdown of number of births per HC facility" | B="These calculations estimate the total number of births per HC faciliy trained in each country"
[38] A="Number of births per HC facility" | B="Country breakdown below" | C="Calculation" | D="Births per year"
    F  =F218   <- as written in F38  (pattern 1 of 10 in this row)  fmt #,##0
        values: F=882.0833333
    G  =AVERAGE(G61,G65,G71,G77)   <- as written in G38  (pattern 2 of 10 in this row)  fmt #,##0
        values: G=412.4292685
    H  =geomean(H86,H94,H95,H96)   <- as written in H38  (pattern 3 of 10 in this row)  fmt #,##0
        values: H=837.3323375
    I  =I194   <- as written in I38  (pattern 4 of 10 in this row)  fmt #,##0
        values: I=330.4785776
    J  =J182   <- as written in J38  (pattern 5 of 10 in this row)  fmt #,##0
        values: J=466.6185855
    K  =geomean(K112,K113,K121,K122)   <- as written in K38  (pattern 6 of 10 in this row)  fmt #,##0
        values: K=179.7238416
    L  =GEOMEAN(L199:L203)   <- as written in L38  (pattern 7 of 10 in this row)  fmt #,##0
        values: L=570.2199606
    M  =M145   <- as written in M38  (pattern 8 of 10 in this row)  fmt #,##0
        values: M=543.4477612
    N  =N159   <- as written in N38  (pattern 9 of 10 in this row)  fmt #,##0
        values: N=484.7489294
    O  =O212   <- as written in O38  (pattern 10 of 10 in this row)  fmt #,##0
        values: O=328.8236052
[39] A="Number of births per HC facility (upper)" | B="Country breakdown below" | C="Calculation" | D="Births per year"
    F  =F220   <- as written in F39  (pattern 1 of 10 in this row)  fmt #,##0
        values: F=1323.125
    G  =G71   <- as written in G39  (pattern 2 of 10 in this row)  fmt #,##0
        values: G=723.3260073
    H  =H86   <- as written in H39  (pattern 3 of 10 in this row)  fmt #,##0
        values: H=1782.439633
    I  =I195   <- as written in I39  (pattern 4 of 10 in this row)  fmt #,##0
        values: I=1665.786733
    J  =J38*1.5   <- as written in J39  (pattern 5 of 10 in this row)  fmt #,##0
        values: J=699.9278782
    K  =K112   <- as written in K39  (pattern 6 of 10 in this row)  fmt #,##0
        values: K=473.1111111
    L  =average(L199:L203)   <- as written in L39  (pattern 7 of 10 in this row)  fmt #,##0
        values: L=892.56
    M  =M144   <- as written in M39  (pattern 8 of 10 in this row)  fmt #,##0
        values: M=817.7179487
    N  =N160   <- as written in N39  (pattern 9 of 10 in this row)  fmt #,##0
        values: N=727.1233941
    O  =O213   <- as written in O39  (pattern 10 of 10 in this row)  fmt #,##0
        values: O=493.2354078
[40] A="Number of births per HC facility (lower bound)" | B="Country breakdown below" | C="Calculation" | D="Births per year"
    F  =F219   <- as written in F40  (pattern 1 of 10 in this row)  fmt #,##0
        values: F=441.0416667
    G  =G65   <- as written in G40  (pattern 2 of 10 in this row)  fmt #,##0
        values: G=110.3461538
    H  =H96   <- as written in H40  (pattern 3 of 10 in this row)  fmt #,##0
        values: H=300
    I  =I196   <- as written in I40  (pattern 4 of 10 in this row)  fmt #,##0
        values: I=245.9748276
    J  =J38*0.5   <- as written in J40  (pattern 5 of 10 in this row)  fmt #,##0
        values: J=233.3092927
    K  =average(K113,K122)   <- as written in K40  (pattern 6 of 10 in this row)  fmt #,##0
        values: K=108.0600139
    L  =average(L199:L201)   <- as written in L40  (pattern 7 of 10 in this row)  fmt #,##0
        values: L=270.4
    M  =M130   <- as written in M40  (pattern 8 of 10 in this row)  fmt #,##0
        values: M=183.3528072
    N  =N161   <- as written in N40  (pattern 9 of 10 in this row)  fmt #,##0
        values: N=242.3744647
    O  =O214   <- as written in O40  (pattern 10 of 10 in this row)  fmt #,##0
        values: O=164.4118026
[43] A="Country Breakdown" | B="The section below is our per-country analysis, estimating the number of births per health care facility. This number then feeds into the total reach."
[44] A="Nigeria"
[45] A="Percent of births occuring with skilled birth providers" | B="These numbers are used to estimate the maximum reach: The skilled birth attendance rate sets an upper bound on reach. A training in Basic Emergency Obstetric and Newborn Care (BEmONC) can only affect births that already occur in delivery-capable facilities."
[46] A="Percent of births in past 2 years that were delivered by a skilled birth provider (doctor/ nurse / midwife)" | C="DHS 2024, pg 204"
    G  =sum(G47:G48)   <- as written in G46  fmt 0%
        values: G=0.46
[47] A="Percent of births in past 2 years that were delivered by a skilled birth provider (doctor)"
    G  entered values: G=0.13  fmt 0%
[48] A="Percent of births in past 2 years that were delivered by a skilled birth provider (nurse / midwife)"
    G  entered values: G=0.33  fmt 0%
[49] A="Percent of births in past 2 years that were delivered by a traditional birth attendant" | C="DHS 2024, pg 204"
    G  entered values: G=0.2  fmt 0%
[50] A="Percent of births in past 2 years that were delivered by a community health worker (CHW)" | C="DHS 2024, pg 204"
    G  entered values: G=0.04  fmt 0%
[51] A="North Central" | B="The region breakdown is here to demonstrate that the potential reach is likely very different, as the percent of births that occurred in health care facilities by a skilled provider varies dramatically between regions." | C="DHS 2024"
    G  entered values: G=0.5  fmt 0%
[52] A="North East" | C="DHS 2024"
    G  entered values: G=0.37  fmt 0.00%
[53] A="North West" | C="DHS 2024"
    G  entered values: G=0.22  fmt 0.00%
[54] A="South East" | C="DHS 2024"
    G  entered values: G=0.87  fmt 0.00%
[55] A="South South" | C="DHS 2024"
    G  entered values: G=0.65  fmt 0.00%
[56] A="South West" | C="DHS 2024"
    G  entered values: G=0.82  fmt 0%
[58] A="Estimate 1 - Births per facility - (in hospitals and public health centers (PHCs)"
[59] A="Number of annual births that took place in EmOC facilities in Kabo 2019 study (BauchI)" | C="Kabo 2019"
    G  entered values: G=19383  fmt #,##0
[60] A="Number of centers surveyed in 2015 in Kabo 2019 study (BauchI)" | B="The surveys included 21 hospitals designated by Ministry of Health (MoH) as comprehensive EmOC centers and 38 primary healthcare centers (PHCs) designated as basic EmOC centers." | C="Kabo 2019"
    G  =21+38   <- as written in G60  fmt #,##0
        values: G=59
[61] A="Number of births per HC facility (BauchI)" | B="The paper doesn't split births per facility type, but Table 2 shows hospitals were performing far more signal functions (parenteral antibiotics, C-sections, blood transfusion all near 100% at hospitals vs. patchy at Primary Health Centres), strongly suggesting they handle higher-volume deliveries." | C="Calculation"
    G  =G59/G60   <- as written in G61  fmt #,##0
        values: G=328.5254237
[62] A="Estimate 2 - Births per facility - in Public Health Centers (PHCs)"
[63] A="Number of annual births in all faciliites (PHCs)" | C="Christian Aid 2015"
    G  entered values: G=2869  fmt #,##0
[64] A="Number of PHCs in study with delivery beds" | C="Christian Aid 2015, page 21"
    G  entered values: G=39  fmt #,##0
[65] A="Number of Births per PHC" | B="Number of births/ number HC facilities, multiplied by 1.5. I adjusted this by 1.5x for two reasons: - its important to note that this was over 10 years ago (in 2014), and even then, the trends were shifting upwards in number of births within HC facilities: the "number of women who visited these supported PHCs for deliveries rose from 519 (2011) to 2,869 (2014). " That is a 5x growth within 3 years…" | C="Christian Aid 2015, page 21"
    G  =G63/G64*1.5   <- as written in G65  fmt #,##0
        values: G=110.3461538
[67] A="Estimate 3 - Births per facility - In hospitals + tertiary facilities"
[68] A="Number of PHC in Kabo 2019 study" | C="Kabo 2019"
    G  entered values: G=38  fmt #,##0
[69] A="Estimated number of births in PHCs in 2019 study" | B="Multiply the number of PHCs in Kabo Study * number of births per PHC calculated in Christian Aid 2015 report" | C="Calculation"
    G  =G65*G68   <- as written in G69  fmt #,##0
        values: G=4193.153846
[70] A="Estimated number of births in hospitals in Kabo 2019 study" | B="Total number of births in Kabo 2019 study that took place in both hospitals + PHCs, and subtract the number of estimated births in PHCs. This leaves a ballpark estimate on number of births within hospitals." | C="Calculation"
    G  =G59-G69   <- as written in G70  fmt #,##0
        values: G=15189.84615
[71] A="Estimated births per hospitals in Kabo 2019 study" | B="Total number of birth estimated in hospitals in 2019 kabo study divided by the number of hospitals in the Kabo study (21)." | C="Calculation"
    G  =G70/21   <- as written in G71  fmt #,##0
        values: G=723.3260073
[73] A="Estimate 4 - Births in hospitals and tertiary hospitals nationwide" | B="This was not used in the final calculations, but was done for a sense check."
[74] A="Percent of births within facilities that occur within hospitals and tertiary centers" | B="This estimates that the majority of births occur within hospitals and tertiary centers (87%). We think this could be an over-estimate, as it makes several inferences: - The 2019 Kabo study took place in the Bauchi region, and might not be representative of the rest of the Nigeria regions. - We also used studies from two different areas to create this estimate (from Bauchi (Kabo 2019 study), and fr…" | C="Calculation"
    G  =G71/(G71+G65)   <- as written in G74  fmt #,##0
        values: G=0.8676384327
[75] A="Number of births nationwide that occur within HC facilities and that are within hospitals/tertiary centers" | B="Multipied the 87% estimated number of births occuring within PHCs * the number of total births that occcured within HC facilities"
    G  =G74*G12   <- as written in G75  fmt #,##0
        values: G=2801774.504
[76] A="Number of Secondary and tertiary hospitals (nationwide)" | C="The Gaurdian - Nigeria 2023"
    G  entered values: G=5747  fmt #,##0
[77] A="Number of births per hospitals (Nationwide)" | B="Number of births we estimate to occur within hospitals and tertiary centers in Nigeria divied by the total number of hospitals and tertiary centers in Nigeria"
    G  =G75/G76   <- as written in G77  fmt #,##0
        values: G=487.5194892
[81] A="Pakistan"
[82] A="Number of Hospitals" | C="Khan 2023"
    H  entered values: H=1276  fmt #,##0
[83] A="Basic Health Units" | C="Khan 2023"
    H  entered values: H=5558  fmt #,##0
[84] A="Maternity and Child Health Centers" | C="Khan 2023"
    H  entered values: H=780  fmt #,##0
[85] A="TB Centers" | C="Khan 2023"
    H  entered values: H=416  fmt #,##0
[86] A="Estimate 1: total number of births divided by total number of hospitals + maternity and child health centers" | B="Total number of births (in health care facilities) / the (total number of hospitals + maternity and child health centers) * (75% (assume that 75% of births within HC centers occur at these centers)"
    H  =H12/(H82+H84)*75%   <- as written in H86  fmt #,##0
        values: H=1782.439633
[88] A="Punjab specific"
[89] A="Punjab specific - Number of BHUs" | C="https://www.who.int/news-room/feature-stories/detail/a-journey-to-safer-childbirth-in-pakistan"
    H  entered values: H=2500  fmt #,##0
[90] A="Punjab specific - Number of BHUs equipped with 24-hour basic obstetric care" | C="https://www.who.int/news-room/feature-stories/detail/a-journey-to-safer-childbirth-in-pakistan"
    H  entered values: H=1800  fmt #,##0
[91] A="Percent of BHUs equipped with 24-hour basic obstetric care" | C="calculation" | D="%"
    H  =H90/H89   <- as written in H91  fmt #,##0
        values: H=0.72
[93] A="Sindh specific"
[94] A="Births per month at DHQ hospitals (District Headquarter)" | B="Agha 2019 found 133 births per month, multiplied by 12" | C="Agha 2019" | D="births per month"
    H  =133*12   <- as written in H94  fmt #,##0
        values: H=1596
[95] A="Births per month at THQ hospitals (Tehsil headquarter hospitals)" | B="Agha 2019 found 48 births per month, multiplied by 12" | C="Agha 2019" | D="births per month"
    H  =48*12   <- as written in H95  fmt #,##0
        values: H=576
[96] A="Births per month at private hospitals" | B="Agha 2019 found 25 births per month, multiplied by 12" | C="Agha 2019" | D="births per month"
    H  =25*12   <- as written in H96  fmt #,##0
        values: H=300
[97] A="Births per month at RHCs (Rural health centers)" | B="Agha 2019 found 13 births per month, multiplied by 12" | C="Agha 2019" | D="births per month"
    H  =13*12   <- as written in H97  fmt #,##0
        values: H=156
[98] A="Births per month at BHUs" | B="Agha 2019 found 4 births per month, multiplied by 12" | C="Agha 2019" | D="births per month"
    H  =4*12   <- as written in H98  fmt #,##0
        values: H=48
[99] A="Private maternity homes and clinics" | B="Agha 2019 found 13 births per month, multiplied by 12" | C="Agha 2019" | D="births per month"
    H  =13*12   <- as written in H99  fmt #,##0
        values: H=156
[101] A="Chad"
[102] A="Total number of hospitals" | C="World Bank 2025 (Table 2)"
    K  entered values: K=160  fmt #,##0
[103] A="Total number Health Centers" | C="World Bank 2025 (Table 2)"
    K  entered values: K=1826  fmt #,##0
[104] A="Hospitals providing CEmONC" | C="World Bank 2025 (Table 2)"
    K  entered values: K=69  fmt #,##0
[106] A="Tandjile province"
[107] A="Number of Hospitals" | C="World Bank 2025 (Table 2)"
    K  entered values: K=9  fmt #,##0
[108] A="Number of Health Centers" | C="World Bank 2025 (Table 2)"
    K  entered values: K=111  fmt #,##0
[109] A="Total Births"
[110] A="Hospital Births" | C="World Bank 2025 (appendix 2)"
    K  entered values: K=4258  fmt #,##0
[111] A="Health Center births" | C="World Bank 2025 (appendix 2)"
    K  entered values: K=17524  fmt #,##0
[112] A="Births per hospital" | C="Calculation"
    K  =K110/K107   <- as written in K112  fmt #,##0
        values: K=473.1111111
[113] A="Births per health center" | C="Calculation"
    K  =K111/K108   <- as written in K113  fmt #,##0
        values: K=157.8738739
[115] A="Batha Province"
[116] A="Number of Hospitals" | C="World Bank 2025 (Table 2)"
    K  entered values: K=11  fmt #,##0
[117] A="Number of Health Centers" | C="World Bank 2025 (Table 2)"
    K  entered values: K=130  fmt #,##0
[118] A="Total Births"
[119] A="Hospital births" | C="World Bank 2025 (appendix 2)"
    K  entered values: K=2638  fmt #,##0
[120] A="Health center births" | C="World Bank 2025 (appendix 2)"
    K  entered values: K=7572  fmt #,##0
[121] A="Births per hospitals" | C="Calculation"
    K  =K119/K116   <- as written in K121  fmt #,##0
        values: K=239.8181818
[122] A="Births per health center" | C="Calculation"
    K  =K120/K117   <- as written in K122  fmt #,##0
        values: K=58.24615385
[124] A="Sierra Leone"
[125] A="Number of HC facilites that provide maternal services in entire country" | C="Saffa 2024" | D="Count"
    M  entered values: M=1172  fmt #,##0
[126] A="Maternal and child health that provide maternal service in entire country" | C="Saffa 2024" | D="Count"
    M  entered values: M=684  fmt #,##0
[127] A="Community Health Centers that provide maternal service in entire country" | C="Saffa 2024" | D="Count"
    M  entered values: M=450  fmt #,##0
[128] A="Clinic that provide maternal service in entire country" | C="Saffa 2024" | D="Count"
    M  entered values: M=22  fmt #,##0
[129] A="Hospitals that provide maternal service in entire country" | C="Saffa 2024" | D="Count"
    M  entered values: M=88  fmt #,##0
[130] A="Average Number of Births in all HC facilities that provide maternal service in entire country per year" | C="Calculation" | D="Births per year"
    M  =M12/M125   <- as written in M130  fmt #,##0
        values: M=183.3528072
[131] A="Percent of of births that took place in home" | B="1-83% = the total number of births that took place at home 83% of births occured at health facilities, according to UNFPA https://sierraleone.unfpa.org/en/who-we-are-1" | C="UNFPA Sierra Leone | Who we are" | D="%"
    M  =1-83%   <- as written in M131  fmt 0%
        values: M=0.17
[132] A="Expected percent of births took place either at homes or at lower level of health facilities (health posts)" | B="72% of expected births took place either at homes or at lower level of health facilities (health posts) or never been reported in hospitals and CHC/Clinics' (UNFPA 2017) https://sierraleone.unfpa.org/sites/default/files/pub-pdf/EMoNC_Final.pdf" | C="UNFPA Rapid Emergency Obstetric and Newborn Care (EmONC) Assessment 2017" | D="%"
    M  entered values: M=0.72  fmt #,##0
[133] A="Percent of births that took place in comunity health centers (estimate)" | B="100% - (percent of births took place either at homes or lower level community centers - % of births that took place at home)" | C="calculation"
    M  =100%-(M132-M131)   <- as written in M133  fmt 0%
        values: M=0.45
[134] A="Percent of births that took place in hospitals" | C="calculation"
    M  =1-M132   <- as written in M134  fmt 0%
        values: M=0.28
[135] A="Average Number of Births per Hospital (estimate 1)" | C="calculation"
    M  =M134*M10/M129   <- as written in M135  fmt #,##0
        values: M=823.7822727
[136] A="Average Number of Births in Community Health Centers per year (estimate 1)" | C="calculation"
    M  =M133*M10/M127   <- as written in M136  fmt #,##0
        values: M=258.903
[139] A="Number of Hospitals, CHCs and Clinics visited (public and private" | C="Rapid Emergency Obstetric and Newborn Care (EmONC) Assessment UNFPA 2017"
    M  entered values: M=181  fmt #,##0
[140] A="Total Hospitals in UNFPA 2017 Rapid EmONC assessment" | C="Rapid Emergency Obstetric and Newborn Care (EmONC) Assessment UNFPA 2017 , Table 3.1.2"
    M  entered values: M=39  fmt #,##0
[141] A="CHCs in UNFPA 2017 Rapid EmONC assessment" | C="Rapid Emergency Obstetric and Newborn Care (EmONC) Assessment UNFPA 2017 , Table 3.1.2"
    M  entered values: M=134  fmt #,##0
[142] A="Number of Institutional deliveries in hospitals rapid EmONC assessment 2017" | C="Rapid Emergency Obstetric and Newborn Care (EmONC) Assessment UNFPA 2017 , Table 3.3.1"
    M  entered values: M=31891  fmt #,##0
[143] A="Number of Institutional deliveries in Health Centers/Clinics rapid EmONC assessment 2017" | C="Rapid Emergency Obstetric and Newborn Care (EmONC) Assessment UNFPA 2017 , Table 3.3.1"
    M  entered values: M=72822  fmt #,##0
[144] A="Number of births per hospital (estimate 2)" | C="Calculation"
    M  =M142/M140   <- as written in M144  fmt #,##0
        values: M=817.7179487
[145] A="Number of births per Health Center (estimate 2)" | C="Calculation"
    M  =M143/M141   <- as written in M145  fmt #,##0
        values: M=543.4477612
[147] A="Angola"
[148] A="Facility count by tier"
[149] A="Central/specialty hospital hospitais centrais e de especialidade" | C="Saúde projecta abertura de novos hospitais gerais – OPaís" | D="Count"
    N  entered values: N=13  fmt #,##0
[150] A="Institutes (Institutos)" | C="Saúde projecta abertura de novos hospitais gerais – OPaís" | D="Count"
    N  entered values: N=6  fmt #,##0
[151] A="General provincial hopsitals (Hospitais Gerais e Provinciais)" | C="Saúde projecta abertura de novos hospitais gerais – OPaís" | D="Count"
    N  entered values: N=23  fmt #,##0
[152] A="Municipal Hospitals (Hospitais Municipais)" | C="Saúde projecta abertura de novos hospitais gerais – OPaís" | D="Count"
    N  entered values: N=172  fmt #,##0
[153] A="Health Centers (centros de saúde)" | C="Saúde projecta abertura de novos hospitais gerais – OPaís" | D="Count"
    N  entered values: N=800  fmt #,##0
[154] A="Health Posts (2.311 postos de saúde)" | C="Saúde projecta abertura de novos hospitais gerais – OPaís" | D="Count"
    N  entered values: N=2311  fmt #,##0
[155] A="Total" | C="Calculation & Saúde projecta abertura de novos hospitais gerais – OPaís" | D="Count"
    N  =sum(N149:N154)   <- as written in N155  fmt #,##0
        values: N=3325
[157] A="Percent of health care facilities (in province of Huila) that deliver babies" | B="In Huíla, only 96 of 271 facilities (35.4%) have a delivery room. "A rede sanitária da província é composta por 271 unidades sanitárias. Deste total, 166 prestam serviços de Consulta Pré-Natal (CPN), 144 dispõem de serviços de Planeamento Familiar (PF) e 96 estão dotados com sala de partos"" | C="saúde materno-infantil" | D="%"
    N  =96/271   <- as written in N157  fmt 0%
        values: N=0.3542435424
[158] A="Total number of all HC facilities that deliver babies" | B="In Huíla, only 96 of 271 facilities (35.4%) have a delivery room. If you extrapolate that ratio nationally, you'd get roughly 1,150 of 3,325 facilities equipped for births — though Huíla is a rural province so the national ratio is likely higher. Therefore we multplied this by 150%"
    N  =N157*150%*N155   <- as written in N158  fmt #,##0
        values: N=1766.789668
[159] A="Number of Births per HC facility" | B="Total number of births in HC facilities / number of HC facilities" | C="Calculation" | D="Births per Year"
    N  =N12/N158   <- as written in N159  fmt #,##0
        values: N=484.7489294
[160] A="Number of Births per HC facility (upper bound)" | B="Subjective Estimation of 50% upward adjustment from average estimated above" | C="Calculation" | D="Births per Year"
    N  =N159*1.5   <- as written in N160  fmt #,##0
        values: N=727.1233941
[161] A="Number of Births per HC facility (lower bound)" | B="Subjective Estimation of 50% downward adjustment from average estimated above" | C="Calculation" | D="Births per Year"
    N  =N159*0.5   <- as written in N161  fmt #,##0
        values: N=242.3744647
[163] A="India"
[164] A="Bihar Specific" | B="Chose Bihar as there was accessible data, and is likely to be a target location within India"
[165] A="Total deliveries in Bihar" | C="NHSR India Bihar, Table 1.4"
    J  entered values: J=2207610  fmt #,##0
[166] A="% Institutional deliveries to Total Reported Deliveries" | C="NHSR India Bihar, Table 1.4"
    J  entered values: J=0.848  fmt 0%
[167] A="% Deliveries conducted at Public Institutions to Total Institutional Deliveries" | C="NHSR India Bihar, Table 1.4"
    J  entered values: J=0.883  fmt 0%
[168] A="District Hospitals" | C="NHSR India Bihar, Table 1.3"
    J  entered values: J=36  fmt #,##0
[169] A="Sub District Hospitals" | C="NHSR India Bihar, Table 1.3"
    J  entered values: J=35  fmt #,##0
[170] A="Government Medical Colleges" | C="NHSR India Bihar, Table 1.3"
    J  entered values: J=10  fmt #,##0
[171] A="Number of Community Health Centers - Rural" | C="NHSR India Bihar, Table 1.3"
    J  entered values: J=57  fmt #,##0
[172] A="Nunber of Primary Care centers - Rural" | C="NHSR India Bihar, Table 1.3"
    J  entered values: J=1702  fmt #,##0
[173] A="Number of Sub Centers - Rural" | C="NHSR India Bihar, Table 1.3"
    J  entered values: J=9112  fmt #,##0
[174] A="Urban Primary Health Centers" | C="NHSR India Bihar, Table 1.3"
    J  entered values: J=325  fmt #,##0
[175] A="Total number of health centers (including sub centers)" | C="Calculation"
    J  =sum(J168:J174)   <- as written in J175  fmt #,##0
        values: J=11277
[176] A="Total number of health centers (excluding sub centers)" | C="Calculation"
    J  =sum(J168:J172,J174)   <- as written in J176  fmt #,##0
        values: J=2165
[177] A="Percent of deliveries at home" | C="Mustafa 2021, Table 3"
    J  entered values: J=0.0849  fmt 0%
[178] A="Percent of deliveries at PHCs" | C="Mustafa 2021, Table 3"
    J  entered values: J=0.463  fmt 0%
[179] A="Percent of deliveries at private faciliites" | C="Mustafa 2021, Table 3"
    J  entered values: J=0.2097  fmt #,##0
[180] A="Percent of institutional deliveries that happen outside of PHCs and private facilties" | C="Calculation"
    J  =J178/sum(J177:J179)   <- as written in J180  fmt #,##0
        values: J=0.6111404435
[181] A="Total number of births in facilities (excluding PHCs & private facilities)" | C="Calculation"
    J  =J180*J165*J167*J166   <- as written in J181  fmt #,##0
        values: J=1010229.238
[182] A="Average number of births per health care facility" | C="Calculation"
    J  =J181/J176   <- as written in J182  fmt #,##0
        values: J=466.6185855
[184] A="Ethiopia"
[185] A="Number of Hospitals" | C="Tarekegn 2025"
    I  entered values: I=227  fmt #,##0
[186] A="Number of Health Centers" | C="Tarekegn 2025"
    I  entered values: I=3587  fmt #,##0
[187] A="Number of Health Posts" | C="Tarekegn 2025"
    I  entered values: I=17534  fmt #,##0
[188] A="Percent of births in hospitals (from all HC facility deliveries)" | C="Subjective Estimate"
    I  entered values: I=0.3  fmt 0%
[189] A="Percent of births in health centers (from all HC facility deliveries)" | C="Subjective Estimate"
    I  entered values: I=0.7  fmt 0%
[190] A="Births per HC facility" | C="Calculation"
    I  =I12/(sum(I185:I186))   <- as written in I190  fmt #,##0
        values: I=660.9571552
[191] A="Births per hospital" | C="Calculation"
    I  =I12*I188/I185   <- as written in I191  fmt #,##0
        values: I=3331.573467
[192] A="Births per health centers" | C="Calculation"
    I  =I12*I189/I186   <- as written in I192  fmt #,##0
        values: I=491.9496551
[193] A="Discount for neglectedness" | B="Here, we apply a naive discount to take into account that many of these HC facilities might already be covered. Therefore, it's possible we would only reach smaller health centers." | C="Subjective Estimate"
    I  entered values: I=0.5  fmt 0%
[194] A="Births per HC facility - discounted" | C="Calculation"
    I  =I190*$I$193   <- as written in I194  fmt #,##0
        values: I=330.4785776
[195] A="Births per hospital - discounted" | C="Calculation"
    I  =I191*$I$193   <- as written in I195  fmt #,##0
        values: I=1665.786733
[196] A="Births per heath center - discounted" | C="Calculation"
    I  =I192*$I$193   <- as written in I196  fmt #,##0
        values: I=245.9748276
[198] A="Guinea-Bissau"
[199] A="Births Health Center Type C" | B="Births per month * 12 months" | C="World Bank 2019, Table 4"
    L  =26*12   <- as written in L199  fmt #,##0
        values: L=312
[200] A="Births Health Center Type B" | C="World Bank 2019, Table 4"
    L  =15.8*12   <- as written in L200  fmt #,##0
        values: L=189.6
[201] A="Births per Health Center Type A" | C="World Bank 2019, Table 4"
    L  =25.8*12   <- as written in L201  fmt #,##0
        values: L=309.6
[202] A="Births per regional hospital" | C="World Bank 2019, Table 4"
    L  =135.1*12   <- as written in L202  fmt #,##0
        values: L=1621.2
[203] A="Births per Reference hospital" | C="World Bank 2019, Table 4"
    L  =169.2*12   <- as written in L203  fmt #,##0
        values: L=2030.4
[205] A="Cote d'Ivoire"
[206] A="Number of primary health facilities (établissements de premier contact)" | B="Note" | C="Partenariatouaga 2025 (Presentation)" | D="Count"
    O  entered values: O=3437  fmt #,##0
[207] A="Number of primary health facilities (établissements de premier contact) that can provide delivery services" | B="Estimate that only 70% of these facilities can provide delivery services, naively." | C="Subjective Estimation" | D="Count"
    O  =O206*0.7   <- as written in O207  fmt #,##0
        values: O=2405.9
[208] A="Number of general hospitals" | C="Partenariatouaga 2025 (Presentation)" | D="Count"
    O  entered values: O=114  fmt #,##0
[209] A="Number of regional hospitals" | C="Partenariatouaga 2025 (Presentation)" | D="Count"
    O  entered values: O=22  fmt #,##0
[210] A="Number of university hospitals" | C="Partenariatouaga 2025 (Presentation)" | D="Count"
    O  entered values: O=5  fmt #,##0
[211] A="Total number of HC facilities" | C="Calculation" | D="Count"
    O  =sum(O207:O210)   <- as written in O211  fmt #,##0
        values: O=2546.9
[212] A="Births per HC facilities" | C="Calculation" | D="Births/ year"
    O  =O12/O211   <- as written in O212  fmt #,##0
        values: O=328.8236052
[213] A="Births per HC facilities (upper bound)" | B="Multiplied estimate above by 150%" | C="Calculation" | D="Births/ year"
    O  =150%*O212   <- as written in O213  fmt #,##0
        values: O=493.2354078
[214] A="Births per HC facilities (lower bound)" | B="Multiplied estimate above by 50%" | C="Calculation" | D="Births/ year"
    O  =50%*O212   <- as written in O214  fmt #,##0
        values: O=164.4118026
[216] A="Ghana"
[217] A="Number of Births per HC facility per year in the Gomez 2018 study" | B="In the Gomez 2018 study, they worked in 40 facilities, and observed 38,192 births pre-intervention over 6 months, 36,160 births in the first 6 months of intervention, and 31,498 births in months 7-12 of the intervention. Averaging 38,192, 36,160, and 31,498, and dividing by 6 months and by 40 health care facilities that the Gomez 2018 trial worked in, gives the births per facility per month, and m…" | C="Gomez 2018" | D="Births / facility / year"
    F  =average(38192,36160,31498)/6/40*12   <- as written in F217  fmt #,##0
        values: F=1764.166667
[218] A="Number of Births per HC facility assuming larger scale" | B="The Gomez study likely worked in the HC facilities that had the highest number of births throughout the regions the worked in Ghana. Therefore, as you scale, it's likely that the everage number of births per HC facility would decrease. We give a 50% discount here to the average number of births per HC facility at scale"
    F  =F217*50%   <- as written in F218  fmt #,##0
        values: F=882.0833333
[219] A="Number of births per HC faclity (lower)" | B="Multpied above estimate by 50%, naively" | D="Births / year"
    F  =F218*0.5   <- as written in F219  fmt #,##0
        values: F=441.0416667
[220] A="Number of births per HC faclity (upper)" | B="Multpied above estimate by 150%, naively" | D="Births / year"
    F  =F218*1.5   <- as written in F220  fmt #,##0
        values: F=1323.125
```
