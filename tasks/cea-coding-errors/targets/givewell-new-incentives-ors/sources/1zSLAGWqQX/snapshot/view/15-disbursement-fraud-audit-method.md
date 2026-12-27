# Disbursement fraud_audit method

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Last updated: July 2020"
[3] A="Background"
[4] A="Question we are interested in answering" | B="What % of the disbursements reach caregivers?"
[5] A="Data we employ to answer the question" | B="% of audits in which clinic staff or FO fraud was observed"
[6] A="Survey during which the data is collected" | B="Audit survey"
[8] A="Sources"
[9] A="Title" | B="Archive link"
[10] A="New Incentives, Audit Protocol" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Audit_Protocol.pdf"
[11] A="GiveWell, Questions about M&E" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/GiveWell_Questions_about_MandE.pdf"
[12] A="Methods"
[13] A="Level 1 question" | B="Level 2 question" | C="Descriptive information about data collection process (citation with quote in cell notes)" | D="Risk of bias and reasoning for rating"
[14] A="Respondent selection: Are targeted respondents representative of the intervention target population?" | B="How were clinics/immunization days selected for audit? During which % of immunization days were audits conducted?" | C="All clinics are audited, on a rolling basis; New Incentives aims to audit each clinic at least once every 8 weeks." [note] | D="Low"
[15] C="New Incentives collects audit data for 5% of the days during which they disbursed incentives." [note] | D="Medium"
[16] B="During audits, what was the targeting method for individual respondents?" | C="Responses are based on auditor's observations and interviews with caregivers, FOs and clinics staff. We do not know how caregivers and clinic staff interviewed are selected." [note] | D="Medium"
[17] B="What proportion of those who were targeted for interviews were interviewed?" | C="Unknown" | D="n/a"
[18] A="Survey design: Is the survey designed such that we would expect that data collected would be accurate when protocols are followed?" | B="How objective and reliable is the data collected?" | C="Responses are based on auditor's observations and interviews with caregivers, FOs and clinics staff. New Incentives reports beneficiaries interviews are conducted out of earshot of clinic and New Incentives staff. FOs do not know when auditors visits will occur." [note] | D="Medium"
[19] B="Is the questionnaire ambiguous?" | C="The questionnaire used to interview NI staff includes a question on whether they suspect fraud by Clinic Staff; the questionnaires used to interview beneficiaries includes a question on whether they have observed fraud by Clinic Staff or NI staff. The questionnaire used to interview clinic staff asks about NI staff performance and behaviour, but does not directly ask about NI staff fraud." [note] | D="Low, since most questions are unambiguous"
[20] B="Do the enumerators, respondents, and/or auditors have a conflict of interest?" | C="Auditors do not have a direct interest in misreporting fraud. Clinic staff, NI staff and beneficiaries interviewed might have a conflict of interest if they benefit from the fraud." | D="Low"
[21] A="Survey implementation: Is the process implemented as intended?" | B="What is the backcheck process for audit data?" | C="No backchecks are conducted on auditor's surveys." | D="High"
[22] A="Data capture" | B="In what format was data captured?" | C="Auditors are required to upload a record of issues identified on online documents within one working day of completing the audit. We do not have information about the format used by auditors to capture information during the audit." [note] | D="Medium"
```
