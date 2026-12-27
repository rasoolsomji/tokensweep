# Related Studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study Author Year" | B="Effect" | C="Study Name" | D="Location" | E="Sample size (Control + Experiment)" | F="Experiment type" | G="Intervention" | H="Baseline immunization rate" | I="Costs Per Message Sent (USD)" | J="Other Costs in USD (name)" | K="Time of Reminder(s) in Days Before Appointment" | L="Control Group with Health Information" | M="Time Between Last Vaccination and Final Data Collection" | N="Message Text" | O="Alternative Link" | P="Notes"
[2] B="4.1% point increase ITT, not stat sig if don't control for age" | C="Did you get your shots? Experimental evidence on the role of reminders" | D="Guatemala" | F="RCT (cluster-randomized)" | G="CHW reminder with automated lists of patients needing vaccination (cluster-randomized)" | I="N/A" | J="7.50 (full cost per additional child immunized, estimate, ITT), 0.17 (full cost per child up to 6 months)" | K="Varied based on CHW's initiative." | L="No" | M="1 month or more (inferred)" | N="N/A" | P="LATE vs ITT. Poor adherence (only 64% of treatment group says received patient lists and 14% in control group reports receiving lists). This has a CEA. Used administrative records to generate specific reminders for existing patients. Electronic records of healthcare system used for study results data. Dropped 37 of 167 initial clinics beacuse of software retrieval problems and lack of data at base…"
    A  =HYPERLINK("http://www.sciencedirect.com/science/article/pii/S0167629615000880","Busso et al 2015 (CHW reminders)")   <- as written in A2
        values: A=Busso et al 2015 (CHW reminders)
    E  entered values: E=13000
    H  entered values: H=0.68  fmt 0%
[3] A="Thiaw et al 2015" | B="59.9% point increase in VAS; background rate 8.8%" | C="Routine Delivery of Vitamin A Supplementation at Six Months in Senegal Using SMS Reminder Messages" | D="Senegal" | F="RCT (clustered, 6 districts, 180 clusters)" | G="SMS reminder for Vitamin A" | I:K="N/A" | L="No" | M="3 months" | N="N/A" | P="VAS; targeted evaluation of VAS at 6 months; used Telerivet; overall, study included many strategies to increase VAS coverage; distrubted phones in intervention (for patients too?); Table 3 (pg 12) lays out limitations of their data collection, longer discussion of all issues with program in Discussion section (pg 25); for total population estimate, health facilities could add children by text. Th…"
    E  entered values: E=3774
[4] C="Cochrane Review"
    A  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1002/14651858.CD003941.pub2/abstract","Vann et al 2005")   <- as written in A4
        values: A=Vann et al 2005
[5] C="Cochrane Review"
    A  =HYPERLINK("http://www.cochrane.org/CD007458/COMMUN_mobile-phone-messaging-reminders-for-attendance-at-healthcare-appointments","Gurol-Urganci et al. 2013 ")   <- as written in A5
        values: A=Gurol-Urganci et al. 2013
[6] C="Cochrane Review"
    A  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1002/14651858.CD008145.pub3/full","Oyo-Ita et al. 2016")   <- as written in A6
        values: A=Oyo-Ita et al. 2016
[7]
    A  =HYPERLINK("http://www.ncbi.nlm.nih.gov/pubmed/26395786","Brown et al 2015")   <- as written in A7  (pattern 1 of 2 in this row)
        values: A=Brown et al 2015
    O  =HYPERLINK("http://link.springer.com.ez.library.latrobe.edu.au/article/10.1007/s10900-015-0092-3","link")   <- as written in O7  (pattern 2 of 2 in this row)
        values: O=link
[8] C="Cochrane review of automated telephone communication systems for preventive healthcare and management of long-term conditions"
    A  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1002/14651858.CD009921.pub2/full","Posadzki et al. 2016")   <- as written in A8
        values: A=Posadzki et al. 2016
[9] B="29.5% point increase in full vaccination rate" [note] | C="Use of mobile phones for improving vaccination coverage among children living in rural hard-to-reach areas and urban streets of Bangladesh" | D="Bangladesh" | F="Quasi-experimental, pre-post (clustered, 160 clusters), cross-sectional baseline and endline cluster-sampled surveys" [note] | G="Mobile registration and SMS reminder and remind health workers and provide info to health worker supervisors. 12-month program (pre/post evaluation)." | I:J="N/A" | K="1, 0 (opening of clinic), 0 (2 hours before closing of clinic)" | L="No" | M="1 month" | N="N/A" | P="Recruitment was women who gave birth within 1 year prior to data collection. (Retrospective.) We note that characteristics of those surveyed pre/post differed significantly. In urban control areas, mothers surveyed at endline were more educated, more likely to have a male child. In urban intervention areas, mothers surveyed at endline were more educated, owned phones." [note]
    A  =HYPERLINK("http://www.sciencedirect.com/science/article/pii/S0264410X15016667","Uddin et al 2016 (a), rural")   <- as written in A9  (pattern 1 of 2 in this row)
        values: A=Uddin et al 2016 (a), rural
    E  =520+520   <- as written in E9  (pattern 2 of 2 in this row)
        values: E=1040
[10] B="27.1% point increase in full vaccination rate" [note] | C="Use of mobile phones for improving vaccination coverage among children living in rural hard-to-reach areas and urban streets of Bangladesh" | D="Bangladesh" | F="Quasi-experimental, pre-post (clustered, 160 clusters), cross-sectional baseline and endline cluster-sampled surveys" [note] | G="Mobile registration and SMS reminder and remind health workers and provide info to health worker supervisors. 12-month program (pre/post evaluation)." | I:J="N/A" | K="1, 0 (opening of clinic), 0 (2 hours before closing of clinic)" | L="No" | M="1 month" | N="N/A" | P="Recruitment was women who gave birth within 1 year prior to data collection. (Retrospective.) We note that characteristics of those surveyed pre/post differed significantly. In urban control areas, mothers surveyed at endline were more educated, more likely to have a male child. In urban intervention areas, mothers surveyed at endline were more educated, owned phones." [note]
    A  =HYPERLINK("http://www.sciencedirect.com/science/article/pii/S0264410X15016667","Uddin et al 2016 (b), urban")   <- as written in A10  (pattern 1 of 2 in this row)
        values: A=Uddin et al 2016 (b), urban
    E  =522+520   <- as written in E10  (pattern 2 of 2 in this row)
        values: E=1042
[11] A="Atnafu et al. 2017" | B="No effect on immunization rates" [note] | C="The role of mHealth intervention on maternal and child health service delivery: findings from a randomized controlled field trial in rural Ethiopia" | D="Ethiopia" | F="community-based RCT" [note] | G="SMS to health workers" [note] | H="76.2-88.6%" [note] | I:K="Not discussed" | L="No" | M="13m after beginning of trial" [note] | N="Not discussed" | P="This trial differs from the others: SMS messages were sent to health extension workers, not caregivers; also major change in vaccination processes during trial" [note]
    E  entered values: E=3240
[12] A="Ibraheem et al. 2021" | B="9.3% point increase in immunization completion rates from SMS reiminders only relative to controls" [note] | C="Effects of call reminders, short message services (SMS) reminders, and SMS immunization facts on childhood routine vaccination timing and completion in Ilorin, Nigeria" | D="Nigeria" | F="Quasi-experimental study in which mother-infant pairs presenting for the first vaccination appointment were randomized into four (three interventions, one control) groups" | G="SMS reminders (one treatment arm) were made a day before the appointment." [note] | H="Not measured" | I:J="Not discussed" | K="1 day before appointment" | L="No" | M="0 (last data collection was at the nine months' vaccination appointment)" | N="“Dear parent, your child is due for the next vaccines tomorrow. Please bring your child for vaccination at the hospital at 8 am. Thank you.”" | P="Small loss to follow-up excluded from final analysis (20 out of original 560). High control baseline vaccination rates; likely selection effects in caregivers selected into the study; urban setting" [note]
    E  entered values: E=540
[13] A="Yunusa et al. 2022" | B="25.3% point increase in completion rates from 3 doses of the penta vaccine" [note] | C="Effect of mobile phone text message and call reminders in the completeness of pentavalent vaccines in Kano state, Nigeria" | D="Nigeria" | F="Quasi-experimental study where 6 LGAs were allocated to intervention/treatment arms, 3 each. Mothers of children <3 weeks of age" | G="Mobile reminders (SMS and follow-up calls) were sent to mothers 3 days before and on the date of child's appointment date for Penta1, Penta2 and Penta3" | H:J="N/A" | K="3, 0" | L:N="N/A" | P="We could only identify the abstract after a quick search. Because the experiment was quasi-experimental, we did not investigate further"
    E  =161+92   <- as written in E13
        values: E=253
[15] A="Lester RT, Ritvo P, Mills EJ, et al. Effects of a mobile phone short message service on antiretroviral treatment adherence in Kenya (WelTel Kenya1): a randomised trial. Lancet 2010; 376: 1838–45."
[16] A="Pop-Eleches C, Thirumurthy H, Habyarimana JP, et al. Mobile phone technologies improve adherence to antiretroviral treatment in a resource-limited setting: a randomized controlled trial of text message reminders. AIDS 2011; 25: 825–34."
[17] A="Odeny TA, Bailey RC, Bukusi EA, et al. Text messaging to improve attendance at post-operative clinic visits after adult male circumcision for HIV prevention: a randomized controlled trial. PLoS One 2012; 7: e43832."
[18] A="Odeny TA, Bukusi EA, Cohen CR, Yuhas K, Camlin CS, McClelland RS. Texting improves testing: a randomized trial of two-way SMS to increase postpartum prevention of mother-to-child transmission retention and infant HIV testing. AIDS 2014; 28: 2307–12."
[19] A="Zurovac D, Sudoi RK, Akhwale WS, et al. The effect of mobile phone text-message reminders on Kenyan health workers’ adherence to malaria treatment guidelines: a cluster randomised trial. Lancet 2011; 378: 795–803."
[20] A="Mugo PM, Wahome EW, Gichuru EN, et al. Effect of text message, phone call, and in-person appointment reminders on uptake of repeat HIV testing among outpatients screened for acute HIV infection in Kenya: a randomized controlled trial. PLoS One 2016; 11: e0153612."
```
