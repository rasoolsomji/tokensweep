# Enrollments_CCTs form methods

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Last updated: July 2020"
[3] A="Background"
[4] A="Question we are interested in answering" | B="How many children were enrolled in NI's program?"
[5] A="Data we employ to answer the question" | B="Number of disbursements made for BCG vaccinations"
[6] A="Form used to collect the data" | B="CCTs for Immunization form"
[8] A="Sources"
[9] A="Title" | C="Original link" | D="Archive link"
[10] A="Program Protocol 2018-2020" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Program_Protocols_2018_2020.pdf"
[11] A="New Incentives, Vaccinations Dashboard, Comparison Between Periods, RCT period" | C="https://datastudio.google.com/reporting/1jnl9i3cuix9rOj7tvtAPJvFUvUaiFDl6/page/RORr" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Vaccinations_Dashboard_Comparison_Between_Periods_RCT_period.pdf"
[12] A="New Incentives, Disbursement Reviews" | C="https://datastudio.google.com/reporting/172rld8bTOpSdT3KHFOYMkM0gncvshOp0/page/9PbJB" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Reviews.pdf"
[13] A="New Incentives, Console Disbursement Review Fields" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Console_Disbursement_Review_Fields.pdf"
[14] A="New Incentives, Disbursement Reviews Errors" | C="https://datastudio.google.com/reporting/172rld8bTOpSdT3KHFOYMkM0gncvshOp0/page/sKXJB" | D="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Reviews_errors.pdf"
[16] A="Methods"
[17] A="Level 1 question" | B="Level 2 question" | C="Descriptive information about data collection process (citation with quote in cell notes)" | D="Risk of bias and reasoning for rating"
[18] A="Respondent selection: Are targeted respondents representative of the intervention target population?" | B="What was the targeting method? What proportion of the target population did they indend to interview?" | C="All infants whose caregivers received disbursements were targeted for data collection." [note] | D="Low"
[19] B="What proportion of those who were targeted for interviews were interviewed?" | C="Forms were submitted for all disbursements." [note] | D="Low"
[20] A="Form design: Is the survey designed such that we would expect that data collected would be accurate when protocols are followed?" | B="How objective and reliable is the data collected?" | C="Our understanding is that the main risks are: (i) Disbursements might be provided even though no vaccination was delivered, if child health cards are tampered with; (ii) Vaccinations might include repeated vaccinations for the same children. To address those concerns, New Incentives uses the following process: - Before providing disbursements, NI checks whether children are enrolled. During the en…" [note] | D="Medium. We would guess New Incentive's anti-fraud procedures prevent most, but not all fraud scenarios. Our main concern is that the disbursement data we have seen might include repeat enrollments. This is because New Incentives identifies children who already received the BCG vaccine by checking whether they have a BCG scar, but BCG scars can take 2-6 weeks to form and ~10% of children do not dev…"
[21] B="Is the questionnaire ambiguous?" | C="The questionnaire asks FOs to confirm infants do not have an old BCG scar and have a fresh BCG injection mark, and that there is a gold dot near the BCG vaccination on the CHC." [note] | D="Low, since questions are unambiguous"
[22] B="Do the enumerators and/or respondents have a conflict of interest?" | C="Yes, respondents have an interest in providing false reports to obtain disbursements. FOs might have an interest in providing false reports to appropriate (part of) the disbursement." | D="Medium. See "Fraud deterrance and mitigation" tab for details."
[23] A="Data collection implementation: Is the process implemented as intended?" | B="Is there a process for checking the accuracy of the data submitted?" | C="Console agents check the pictures FOs take of (1) the fresh BCG mark (and no old BCG scar) (2) the CHC (and ABAE ID stamp). Between Nov 2017 and Feb 2020, console agents reviewed pictures for 94% of disbursements." [note] | D="Low"
[24] B="Do backchecks match original data entry?" | C="Photo shows a fresh BCG scar and no old BCG scar: 97% CHC photo is clear: 98.92% Gold dot is marked correctly: 99.08%" [note] | D="Low"
[25] A="Data capture" | B="In what format was data captured?" | C="Data is captured on mobile phones and submitted at the end of each disbursement day." [note] | D="Low"
```
