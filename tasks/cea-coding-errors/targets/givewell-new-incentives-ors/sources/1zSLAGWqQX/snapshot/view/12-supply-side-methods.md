# Supply side methods

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Last updated: July 2020"
[3] A="Background"
[4] A="Question we are interested in answering" | B="Does the vaccine supply adequately meet demand?"
[5] A="Data we employ to answer the question" | B="Number of stockouts, runouts and infants not served. Data on stockouts and runouts is collected for the following vaccines: BCG (Tuberculosis), OPV (Polio), IPV (Polio), Hepatitis B, PENTA, PCV (Pneumococcal), Measles, and Yellow Fever."
[6] A="Form used to collect the data" | B="Clinic Daily form"
[7] A="Sources"
[8] A="Title" | C="Archive link"
[9] A="Program Protocol 2018-2020" | C="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Program_Protocols_2018_2020.pdf"
[10] A="New Incentives, Progress Dashboard, Clinic Supply Outages and disbursement days, RCT period" | C="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Progress_Dashboard_Clinic_Supply_Outages_and_disbursement_days_RCT_period.pdf"
[11] A="New Incentives, Supply-Side Dashboard, Vials VVM & Expiry Assessment" | C="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Supply_Side_Dashboard_Vials_VVM_and_Expiry_Assessment.pdf"
[13] A="Methods"
[14] A="Level 1 question" | B="Level 2 question" | C="Descriptive information about data collection process (citation with quote in cell notes)" | D="Risk of bias and reasoning for rating"
[15] A="Sample selection: is data collected representative of the program implemented?" | B="What was the targeting method?" | C="New Incentives intended to collect data during all immunization days days during which they disbursed incentives." [note] | D="Low"
[16] B="For what proportion of disbursement days targeted was data collected?" | D="Low"
    C  entered values: C=0.97  fmt 0%
[17] A="Form design: Is the survey designed such that we would expect that data collected would be accurate when protocols are followed?" | B="How objective and reliable is the data collected?" | C="Data on stockouts and runouts is based on FO's personal observation, Tally Sheet review and conversation with nurses. Data on infants not served is based on FO observation." [note] | D="Medium/low. We would guess FO's direct observation is reasonably reliable and Tally Sheet review and nurses reports are less reliable sources. However, we would guess FO would mostly be able to base responses on their direct observation."
[18] B="Is the questionnaire ambiguous?" | C="The questionnaire asks FOs to report whether all caregivers were served and, if not, how many they estimate were not served; it asks which vaccines run out during the immunization day (runouts) and which were not available at the beginning of the day (stockouts)." [note] | D="Low, since questions are unambiguous"
[19] B="Do the enumerators, and/or respondents have a conflict of interest?" | C="We would guess there is no direct conflict of interest for FOs, though nurses might have have a conflict of interest not to report stockouts and runouts" | D="Medium"
[20] A="Data collection implementation: Is the process implemented as intended?" | B="Is there a process for checking the accuracy of the data submitted?" | C="No backchecks are run to confirm the number of stockouts, runouts and infants not served." | D="High"
[21] A="Data capture" | B="In what format was data captured?" | C="Data is captured on mobile phones and submitted at the end of each disbursement day" [note] | D="Low"
```
