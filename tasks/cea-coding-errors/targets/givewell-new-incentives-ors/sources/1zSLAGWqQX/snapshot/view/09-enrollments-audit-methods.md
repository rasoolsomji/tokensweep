# Enrollments_audit methods

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Last updated: July 2020"
[3] A="Background"
[4] A="Question we are interested in answering" | B="How many children were enrolled in NI's program?"
[5] A="Data we employ to answer the question" | B="% of audits in which beneficiary, FO or clinic staff fraud was observed. Note that this will include cases of fraud which do not affect the number of infants enrolled (e.g. cases in which beneficiaries reported a false residence settlement)"
[6] A="Survey during which the data is collected" | B="Audit survey"
[8] A="Sources"
[9] A="Title" | B="Archive link"
[10] A="New Incentives, Audit Protocol" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Audit_Protocol.pdf"
[11] A="GiveWell, Questions about M&E" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/GiveWell_Questions_about_MandE.pdf"
[13] A="Methods"
[14] A="Level 1 question" | B="Level 2 question" | C="Descriptive information about data collection process (citation with quote in cell notes)" | D="Risk of bias and reasoning for rating"
[15] A="Sample selection: is data collected representative of the program implemented?" | B="How were clinics/disbursement days selected for audit? During which % of immunization days were audits conducted?" | C="New Incentives reports all clinics are audited, on a rolling basis; they aim to audit each clinic at least once every 8 weeks." [note] | D="Low"
[16] C="New Incentives collects audit data for 5% of the days during which they disbursed incentives." [note] | D="Medium, as only a small % of immunization days are audited."
[17] A="Survey design: Is the survey designed such that we would expect that data collected would be accurate when protocols are followed?" | B="During audits, what was the targeting method for individual respondents?" | C="Responses are based on auditor's observations and interviews with caregivers, FOs and clinics staff. We do not know how caregivers and clinic staff interviewed are selected." [note] | D="n/a"
[18] B="What proportion of those who were targeted for interviews were interviewed?" | C="Unknown" | D="n/a"
[19] B="How objective and reliable is the data collected?" | C="Our understanding is that the main risks are: (i) Disbursements might be provided even though no vaccination was delivered, if child health cards are tampered with; (ii) Vaccinations might include repeated vaccinations for the same children. Responses are based on auditor's observations and interviews with caregivers, NI and clinic staff. Caregivers interviews are conducted away from earshot of cl…" [note] | D="Medium. Our main concern is that we would guess auditors are unlikely to be able to detect the majority of cases of repeat enrollment."
[20] B="Is the questionnaire ambiguous?" | C="The questionnaires used to interview NI staff include a question on whether they suspect fraud by Clinic Staff or Beneficiaries; the questionnaires used to interview beneficiaries include a question on whether they have have observed fraud by Clinic Staff or NI staff. The questionnaire used to interview clinic staff asks about NI staff performance and behaviour, but does not directly ask about NI …" | D="Low, since most questions are unambiguous"
[21] B="Do respondents, and/or auditors have a conflict of interest?" | C="Auditors do not have a direct interest in misreporting fraud. Beneficiaries interviewed about clinic and NI staff fraud might have a conflict of interest if they benefit from the fraud." | D="Low"
[22] A="Survey implementation: Is the process implemented as intended?" | B="Is there a process for checking the accuracy of the data submitted?" | C="No backchecks are conducted on auditor's surveys" | D="High"
[23] A="Data capture" | B="In what format was data captured?" | C="Auditors are required to upload a record of issues identified on online documents within one working day of completing the audit. We do not have information about the format used by auditors to capture information during the audit." [note] | D="Medium"
```
