# Fraud deterrance and mitigation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Last updated: July 2020"
[3] A="Deterrance"
[4] A="Data info"
[5] A="Question" | B="How many children were enrolled in NI's program?"
[6] A="Data we employ to answer the question" | B="Description of the mechanisms put in place to deter fake/repeat BCG vaccinations"
[7] A="Sources"
[9] A="Title" | B="Archive link"
[10] A="Program Protocol 2018-2020" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Program_Protocols_2018_2020.pdf"
[11] A="Console Protocol, unpublished"
[12] A="New Incentives, Console Disbursement Review Fields" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Console_Disbursement_Review_Fields.pdf"
[13] A="GiveWell, Questions about M&E" | B="http://files.givewell.org/files/DWDA%202009/NewIncentives/GiveWell_Questions_about_MandE.pdf"
[14] A="Log of Enquiries, unpublished"
[16] A="Likelihood of fraud occurring given anti-fraud mechanisms in place"
[17] A="Scenario" | B="New Incentives deterrence mechanisms" | C="Likelihood of fraud occurring"
[18] A="Caregivers and clinic staff fill in vaccination dates before the nurse provides the vaccine. And/or caregivers and clinic staff apply a gold dot on the CHC before the nurse provides the vaccine." | B="FOs check that there is a golden dot near all vaccinations. FOs check that the golden pen is used correctly during each immunization day" [note] | C="Low"
[19] A="Caregivers use the same CHC and ABAE ID more than once" | B="FOs mark the CHC with a blue dot in correspondence of the vaccinations given on the day, to mark that infant has already received a CCT for a certain vaccination" [note] | C="Low"
[20] A="Caregivers falsely claim they lost their CHC and ABAE card" | B="Caregivers who lose their CHC and ABAE card are asked to provide their infant's name and their ABAE ID number; FOs then take a picture of the infant's information on the Child Immunisation Register; console agents check whether the information matches New Incentives' records. Caregivers receive disbursements only if the information collected at the clinic matches NI's records." [note] | C="Low"
[21] A="FOs log fake enrollments and disbursements, asking family and friends to pose as beneficiaries, outside immunization days." | B="Console agents check the following information for each immunisation day for which FO submits expenses: (i) CHCs (ii) GPS location (iii) whether the session was approved by the FM; the FM checks if disbursement was scheduled; (iv) Whether a picture of the Clinic Immunization Registry was taken at the end of the day; (v) Console agents also check the time stamp on the beneficiary's photo for each d…" [note] | C="Low"
[22] A="FOs log fake enrollments and disbursements, asking family and friends to pose as beneficiaries, during immunization days." | B="Console agents check disbursement picture to check CHCs" [note] | C="Low"
[23] A="Caregivers re-enroll infants before the BCG scar appears (or if it does not)" | B="Caregivers going to a different clinic: NI estimates that, during the RCT, it would have cost ~400 naira to pay for public transport in between clinics (both ways), which is more than the value of the majority of disbursements. However, they expect the distance between clinics to be shorter as the program scales; we would guess this means that the cost of using public transport to reach different …" [note] | C="Medium/low Based on travel costs, we would guess it is unlikely caregivers enrolled infants in different clinics during the RCT; however, we would guess this risk will increase during the scale up, as the distance between NI's partner clinics decreases; For caregivers returning to the same clinic, we would guess that caregivers aiming to re-enroll an infant might address (a) by providing a false n…"
[24] A="Caregivers of infants who were not enrolled, re-vaccinate infants before the BCG scar appears (or if it does not)" | B="If caregivers return to the same clinic nurses might be able to identify the child on the basis of information logged in the Child Immunisation Register" [note] | C="Low. We would guess the mechanism put in place by New Incentives does not fully address risk of fraud, since caregivers might have originally vaccinated infants in a clinic that does not partner with New Incentives; if they return to the same clinic, they might be able to re-vaccinate the infant by providing a false name. However, we would also guess this type of fraud is most likely to occur as N…"
[25] A="Mitigation"
[26] A="Data info"
[27] A="Question" | B="How many children were enrolled in NI partner clinics?"
[28] A="Data we employ to answer the question" | B="Description of the actions taken to mitigate fake/repeat BCG vaccinations"
[30] A="Data on fraud mitigation measures"
[31] A="Cases of reported NI staff fraud as of June 3, 2020" | D="Inquiries Pool, Log of Enquiries, unpublished"
    C  entered values: C=14
[32] A="Cases of reported NI staff fraud as of June 3, 2020, for which the report includes mitigative measures taken" | D="Overview of Key Investigation Cases, Log of Enquiries, unpublished"
    C  entered values: C=11
[33] A="Cases of reported NI fraud as of June 3, 2020, % for which mitigative measures were reported" | D="Calculation"
    C  =C32/C31   <- as written in C33  fmt 0%
        values: C=0.7857142857
```
