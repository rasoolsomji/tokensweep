# Retention methods

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Last updated: July 2020"
[3] A="Background"
[4] A="Question we are interested in answering" | B="How many children who were enrolled in the program return for later vaccinations?"
[5] A="Data we employ to answer the question" | B="Immunization rates, estimated as the percentage of enrolled infants who receive later vaccinations"
[6] A="Form used to collect the data" | B="CCTs for Immunization form"
[8] A="Sources"
[9] A="Title" | C="Original link" | D="Archive link"
[10] A="Program Protocol 2018-2020" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Program_Protocols_2018_2020.pdf"
[11] A="GiveWell, Questions about M&E" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/GiveWell_Questions_about_MandE.pdf"
[12] A="New Incentives, Vaccinations Dashboard, Comparison Between Periods, RCT period" | C="https://datastudio.google.com/reporting/1jnl9i3cuix9rOj7tvtAPJvFUvUaiFDl6/page/RORr" | D="https://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Vaccinations_Dashboard_Comparison_Between_Periods_RCT_period.pdf"
[13] A="New Incentives, Disbursement Reviews" | C="https://datastudio.google.com/reporting/172rld8bTOpSdT3KHFOYMkM0gncvshOp0/page/9PbJB" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Reviews.pdf"
[14] A="New Incentives, Console Disbursement Review Fields" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Console_Disbursement_Review_Fields.pdf"
[15] A="New Incentives, Disbursement Reviews errors" | C="https://datastudio.google.com/reporting/172rld8bTOpSdT3KHFOYMkM0gncvshOp0/page/sKXJB" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Reviews_errors.pdf"
[17] A="Methods"
[18] A="Level 1 question" | B="Level 2 question" | C="Descriptive information about data collection process (citation with quote in cell notes)" | D="Risk of bias and reasoning for rating"
[19] A="Respondent selection: Are targeted respondents representative of the intervention target population?" | B="What was the targeting method? What proportion of the target population did they indend to interview?" | C="All infants whose caregivers received disbursements were targeted for data collection." [note] | D="Low"
[20] B="What proportion of those who were targeted for interviews were interviewed?" | C="Forms were submitted for all vaccinations for which caregivers received disbursements" [note] | D="Low"
[21] A="Form design: Is the survey designed such that we would expect that data collected would be accurate when protocols are followed?" | B="How objective and reliable is the data collected?" | C="Disbursements are only provided to enrolled infants. FOs check that infants are enrolled by inspecting the ABAE ID sticker on the child's CHC. See "Fraud deterrance and mitigation" tab for protocol FOs follow when caregivers have lost their ABAE ID. For each disbursement, FOs record the vaccine received by the infant on the CCT for Immunization form. Our understanding is that the main risks is tha…" [note] | D="Low. We would guess New Incentive's anti-fraud procedures prevent most fraud scenarios. See "Fraud deterrance and mitigation" tab for details."
[22] B="Is the questionnaire ambiguous?" | C="The questionnaire asks FOs to confirm the infant has an ABAE ID card, and to take a picture of the CHC, showing the vaccinations provided and a gold dot near the vaccination." [note] | D="Low, since questions are unambiguous"
[23] B="Do the enumerators and/or respondents have a conflict of interest?" | C="Yes, respondents have an interest in providing false reports to obtain disbursements. FOs might have an interest in providing false reports to appropriate (part of) the disbursement." | D="Medium. See "Fraud deterrance and mitigation" tab for details."
[24] A="Data collection implementation: Is the process implemented as intended?" | B="Is there a process for checking the accuracy of the data submitted?" | C="Console agents check the pictures FOs take of the CHC (and ABAE ID stamp). Between Nov 2017 and Feb 2020, console agents reviewed pictures for 94% of disbursements." [note] | D="Low"
[25] B="Do backchecks match original data entry?" | C="CHC photo is clear: 98.92% Gold dot is marked correctly: 99.08%" [note] | D="Low"
[26] A="Data capture" | B="In what format was data captured?" | C="Data is captured on mobile phones and submitted at the end of each disbursement day" [note] | D="Low"
```
