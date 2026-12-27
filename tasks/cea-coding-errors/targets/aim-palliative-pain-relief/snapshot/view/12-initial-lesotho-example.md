# Initial Lesotho Example

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="I spelled this out for myself so I could get a handle of the data before inputting it in to the real tabs" | B="This is no longer relevant - please ignore for current model"
[2] B="Lesotho" | C="Source"
[3] A="Population (2025)"
    B  entered values: B=2400000  fmt #,##0
[4] A="% of population who need palliative care each year" | C="https://www.thelancet.com/journals/langlo/article/PIIS2214-109X(24)00146-3/fulltext#:~:text=Moreover%2C%20the%20persistent%20stagnation%20of,for%20palliative%20care%20when%20indicated."
    B  entered values: B=0.01  fmt 0.00%
[5] A="No. People who need palliative care each year"
    B  =B3*B4   <- as written in B5
        values: B=24000
[6] A="HEURISTIC prior: % People whose need is met w/appropriate morphine equivalents" [note] | C="https://mia.as.miami.edu/_assets/pdf/wallmap_0720.pdf"
    B  entered values: B=0.01  fmt 0.00%
[7] A="HEURISTIC prior: Alternative % People whose need is met w/appropriate morphine equivalents" [note] | C="https://www.thelancet.com/commissions-do/palliative-care"
    B  entered values: B=0.05  fmt 0.00%
[8] A="HEURISTIC prior / alt baseline: No. People whose need is met w/appropriate morphine equivalents" [note] | C="https://mia.as.miami.edu/_assets/pdf/wallmap_0720.pdf"
    B  =B5*B6   <- as written in B8
        values: B=240
[9] A="HEURISTIC alternative prior / alt baseline: No. People whose need is met w/appropriate morphine equivalents" [note]
    B  =B5*B7   <- as written in B9
        values: B=1200
[10] A="Preferred baseline: Update to prior (when possible) Actual need met (2019-2021 average opioid consumption data)" | C="https://www.thelancet.com/action/showFullTableHTML?isHtml=true&tableId=tbl1&pii=S2214-109X%2824%2900146-3"
    B  entered values: B=0
[11] A="Number of people treated with opioid analgesics pre-intervention baseline (palliative care)"
    B  =B10*B5   <- as written in B11
        values: B=0
[12] A="Discount to reach of all those in need (40 - 70%). Assume we reach 40% of people" [note] | C="https://docs.google.com/document/d/1ir_1HFOoJ6WRLcwKBHsfZrQFcIMTbfwiovKrcJts2p8/edit?tab=t.0"
    B  entered values: B=0.4  fmt 0.00%
[13] A="Number of people treated with opioid analgesics post-intervention (palliative care) if succeeds" [note]
    B  =B12*B5   <- as written in B13
        values: B=9600
[14] A="P(success)" | C="Guess, HLI also uses 50%"
    B  entered values: B=0.5  fmt 0.00%
[15] A="Expected reach" [note]
    B  =B14*B13   <- as written in B15
        values: B=4800
[16] A="Additional patients treated"
    B  =B15-B11   <- as written in B16
        values: B=4800
[17] A="Average palliative care treatment length (days)" [note] | C="https://docs.google.com/document/d/1ir_1HFOoJ6WRLcwKBHsfZrQFcIMTbfwiovKrcJts2p8/edit?tab=t.0"
    B  entered values: B=14
[18] A="P(diversion)" [note] | C="https://docs.google.com/document/d/1ir_1HFOoJ6WRLcwKBHsfZrQFcIMTbfwiovKrcJts2p8/edit?tab=t.0#heading=h.ewd152tsdupa"
    B  entered values: B=0.013  fmt 0.00%
[19] A="Average DALY cost per year of having diseases at PC stage" | C="Relevant GBD Weights 2023 tab - averaged all sequelae falling into relevant groups. n = 188 diseases (cancer, HIV/AIDS, COPD, neurological diseases etc.). Average DALY cost of these diseases for a year = 0.48 (0.33-0.62)"
    B  entered values: B=0.48
[20] A="Average daily DALY cost" [note]
    B  =B19/365   <- as written in B20
        values: B=0.001315068493
[21] A="Average DALY loss per person w/o PC OR DALY cost avoided per person treated (before diversion)" [note]
    B  =B20*B17   <- as written in B21
        values: B=0.0184109589
[22] A="Total DALYs averted"
    B  =B21*B15   <- as written in B22
        values: B=88.37260274
[23] A="Spillover effect" [note] | C="https://www.happierlivesinstitute.org/wp-content/uploads/2023/02/Pain-relief_-a-shallow-cause-exploration-MASTER-1.pdf"
    B  entered values: B=0.265  fmt 0.00%
[24] A="Average household size" [note] | C="https://www.happierlivesinstitute.org/wp-content/uploads/2023/02/Pain-relief_-a-shallow-cause-exploration-MASTER-1.pdf"
    B  entered values: B=2
[25] A="Non-recipient of PC treatment per household"
    B  entered values: B=2
[26] A="Total annual Benefit for lesotho (DALY)" [note]
    B  =((B21+(B21*B23*B25))*B16)*(1-B18)   <- as written in B26
        values: B=133.4523511
[28] B="= inputs that can change. Model different sensitivities here."
[32] A="Costs"
[33] A="Variable"
[34] A="Opioids"
[35] A="Opioid costs for 90 days of pain relief (USD, 2015)" | C="HLI reference MSH, but the MSH reference = 404 error. https://www.happierlivesinstitute.org/wp-content/uploads/2023/02/Pain-relief_-a-shallow-cause-exploration-MASTER-1.pdf"
    B  entered values: B=8
[36] A="Penalty for not bulk buying (challenge highlighted from expert interview)" | C="wild guess +10%"
    B  entered values: B=1.1  fmt 0.00%
[37] A="Adjusted for penalty"
    B  =B35*B36   <- as written in B37  fmt #,##0.000
        values: B=8.8
[38] A="Currency adjustment 2015 - 2025" | C="guidance tab"
    B  entered values: B=1.256  fmt #,##0.000
[39] A="Opioid cost per day, today's money"
    B  =(B37/90)*B38   <- as written in B39
        values: B=0.1228088889
[40] A="Opioid cost per patient for 14 days treatment, today's money"
    B  =B39*14   <- as written in B40
        values: B=1.719324444
[41] A="20% Overhead (reconstitution, transport, storage, some wastage)"
    B  entered values: B=1.2  fmt 0%
[42] A="Total opioid cost per year"
    B  =B40*B16*B41   <- as written in B42
        values: B=9903.3088
[44] A="Healthcare worker cost per patient (travel, consultation, prescription, administration)" | C="Guess"
    B  entered values: B=20
[45] A="Total healthcare worker cost per year"
    B  =B44*B16   <- as written in B45
        values: B=96000
[47] A="Total variable cost per year"
    B  =sum(B45,B42)   <- as written in B47
        values: B=105903.3088
[53] A="Fixed"
[54] A="Staff"
[55] A="2 x cofounders (2023 USD)" | C="https://docs.google.com/spreadsheets/d/1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60/edit?gid=23421584#gid=23421584"
    B  =36000*2   <- as written in B55
        values: B=72000
[56] A="Currency adjustment 2015 - 2025" | C="guidance tab"
    B  entered values: B=1  fmt #,##0.000
[57] A="Cofounder cost todays money"
    B  =B56*B55   <- as written in B57
        values: B=72000
[58] A="(also consider hiring a local policy analyst for 6-12 months & why - local context)"
[59] A="M&E (annual)" [note] | C="https://docs.google.com/spreadsheets/d/1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60/edit?gid=23421584#gid=23421584"
    B  entered values: B=26640  fmt [$$]#,##0
[61] A="Ongoing Education & Training"
[62] A="Workshops (4 x year)" [note]
[64] A="One off costs"
[65] A="initial set ups" | B="previous ARP fellows had training costs from Hospice Africa, but those sources no longer exist??"
[66] A="Policy reform Total" | C="This is a wild guess"
    B  entered values: B=50000  fmt #,##0
[67] A="Staff & consultancy (assume 1x doctor, MoH, policy analyst FTE for 1 year)??" | C="This is a wild guess"
    B  entered values: B=25000  fmt #,##0
[68] A="Workshops & Advocacy Events" [note]
[69] A="Travel & coordination"
[70] A="Materials & Comms" [note]
[72] A="Education & Training"
[73] A="Curriculum design (one-off)"
[75] A="Supply chain"
[76] A="Lab Set up multiplier (cost of 1st batch vs subsequent batches of opioids) 1st 14 days x additional patients" [note]
    B  entered values: B=4
[87] A="ignore this now"
[88] A="Palliative care package heuristic (staff, medicine, delivery)"
[89] A="baseline cost per capita in LMIC (2017 USD)" | C="https://pdf.sciencedirectassets.com/271074/1-s2.0-S0140673618X00166/1-s2.0-S0140673617325138/main.pdf"
    B  entered values: B=3.75
[90] A="Currency adjustment 2017 - 2025" | C="guidance tab"
    B  entered values: B=1.223
[91] A="cost per capita, today's money"
    B  =B90*B89   <- as written in B91
        values: B=4.58625
[92] A="** purposely adding opioid cost as a seperate line item in addition to account for what's more likely cost."
[93] A="cost per patient, today's money (adjust for % need for PC)"
    B  =B91/B4   <- as written in B93
        values: B=458.625
[94] A="Total healthcare worker cost per year - providing PC"
    B  =B93*B16   <- as written in B94
        values: B=2201400
```
