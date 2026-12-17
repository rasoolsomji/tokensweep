# Disbursement days methods

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Last updated: July 2020"
[3] A="Background"
[4] A="Question we are interested in answering" | B="During how many immunization days did New Incentives disburse incentives?"
[5] A="Data we employ to answer the question" | B="Number of immunization days FOs report disbursing incentives."
[6] A="Form used to collect the data" | B="Clinic Daily forms"
[7] A="Sources"
[8] A="Title" | B="Archive link"
[9] A="GiveWell, Questions about M&E" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/GiveWell_Questions_about_MandE.pdf"
[10] A="Program Protocol 2018-2020" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Program_Protocols_2018_2020.pdf"
[11] A="Copy of Log Inquiries, "Inquiries Pool" tab" | B="Unpublished"
[12] A="Console Agents Protocol" | B="Unpublished"
[14] A="Methods"
[15] A="Level 1 question" | B="Level 2 question" | C="Descriptive information about data collection process (citation with quote in cell notes)" | D="Risk of bias and reasoning for rating"
[16] A="Sample selection: is data collected representative of the program implemented?" | B="What was the targeting method for this survey?" | C="New Incentives intended to collect data for all immunization days during which they disbursed incentives." [note] | D="Low"
[17] B="For what proportion of disbursement days targeted was data collected?" | C="For each disbursement reviewed, console agents check that a Clinic Daily form is submitted, and that there are no duplicate forms. If the form is missing three days after the disbursement, the protocol requires the case to be submitted for investigation. We reviewed the list of investigations and found that all cases console agents had submitted for investigation had been resolved, and judged to b…" [note] | D="Low, since we would guess the process described makes it likely forms were submitted for all disbursement days, and that only one form was submitted for each disbursement day."
[18] A="Form design: Is the survey designed such that we would expect that data collected would be accurate when protocols are followed?" | B="How objective and reliable is the data collected?" | C="For each immunization day on which FOs disburse incentives, they submit a "Clinic Daily" form. This includes pictures of the Child Immunisation Register (CIR) showing the names of two infants who received disbursements during that day. The picture of the CIR includes the day of vaccination." [note] | D="Low. Our main concern is the risk for conflict of interest; however, as we explain below, we don't think this is a likely scenario."
[19] B="Is the questionnaire ambiguous?" | C="The questionnaire asks FOs to report whether the CIR is available for review, to enter the ABAE ID on the infants whose pictures were selected for the cross-check, and to report whether the vaccination dates on the CIR match the photo." [note] | D="Low, since questions are unambiguous"
[20] B="Do the enumerators have a conflict of interest?" | C="We would guess FOs have a conflict of interest, as they might report fake disbursement days as a way of committing fraud. However, we woud guess anti-fraud mechanisms put in place by New Incentives make this scenario unlikey. See "Fraud deterrance and mitigation" tab, row 12, for details." | D="Low"
[21] A="Data collection implementation: Is the process implemented as intended?" | B="Is there a process for checking the accuracy of the data submitted?" | C="Console agents confirm that a Clinic Daily form is submitted for each disbursement reviewed. If the form is missing three days after the disbursement, the protocol requires the case to be submitted for investigation. No backchecks are run to confirm pictures of the CIR match infants name and date for the disbursements provided. We have not spotchecked these pictures." [note] | D="Low/medium. Our main concern is that console agents do not check whether pictures of the CIR match infants name and date for the disbursements provided. However, we would guess the risk is low overall, because of the anti-fraud mechanisms mentioned above."
[22] A="Data capture" | B="In what format was data captured?" | C="Data is captured on mobile phones and submitted at the end of each disbursement day." [note] | D="Low"
```
