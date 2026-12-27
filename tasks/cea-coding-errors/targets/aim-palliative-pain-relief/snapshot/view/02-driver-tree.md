# Driver Tree

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] N="Number of people treated with opioid analgesics pre-intervention (pallaitive care)" [note]
[4] H="# additional patients"
[7] H="DALY gains (patient)" | K="# additional people treated with opioid analgesics (coverage) / yr" | N="Number of people treated with opioid analgesics post-intervention (palliative care)" [note]
[9] E="Total Benefit (DALY)" [note]
[11] H="Spillover DALY gains (discount of patient DALY * avg # people in the household)" | K="average # additional people in household" [note]
[14] H="Discount for diversion / abuse (1.03%)" [note]
[15] B="Cost:Benefit"
[17] H="Discount for project failiure" [note]
[19] H="Discount for Side effects"
[21] H="Discount for <100% pain relief from morphine trt"
[27] E="Total Costs (USD)" | H="Policy reform (one-off cost)" [note] | K="Staff & consultancy"
[30] K="Workshops & Advocacy Events" [note]
[33] K="Travel & coordination"
[36] K="Materials & Comms" [note]
[43] H="Education & Training" | K="Curriculum design (one-off)"
[46] K="Training delivery (ongoing)" [note]
[49] H="Supply chain" | K="Procurement of morphine powder"
[52] K="Reconstituting & Preparation" | M="Expected length of time of palliative care" [note]
[53] M="PPPSD IPPF lasted 2 - 4 years (at least from what's published on the successful ones) & HLI estimate Pallium's expansion to take 5 years at 200k to expand"
[54] M="cost per patient=fixed cost/patients+variable cost"
[55] K="Lab Set up" [note]
[58] K="Staff (pharmacist & assistants, or healthcare workers?)"
[61] H="Monitoring & evaluation (ongoing)" [note] | K="Creating Templates, distributing to facilities"
[64] K="Audits (every quarter)"
[66] H="Co-founder salaries" [note]
```
