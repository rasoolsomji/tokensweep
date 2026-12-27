# Parameters

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Yellow indicates subjective inputs"
[3] A="Salmon indicates less subjective inputs"
[4] B="Scenario"
[5] A="Shared" | B="Optimistic" | C="Moderate" | D="Pessimistic" | E="Notes"
[6] A="Discount rate" | E="GiveWell CEA, Nov 2016. Cell C6 of Parameters sheet"
    B:D  entered values: B=0.025, C=0.025, D=0.025  fmt 0.00%
[7] A="Duration of long term benefits of education intervention (in years)" | E="Median duration of benefits for deworming was 30 in GiveWell CEA, Nov 2016. 30 years used in DDK (2017)"
    B:D  entered values: B=40, C=30, D=20
[9] A="Duflo, Dupas and Kremer (DDK), 2017"
[10] A="Average fixed cost of administering scholarship program as proportion of marginal cost (annual school fees)" | E="This is a subjective guess, and will depend largely on the extent to which the policy is scaled up"
    B:D  entered values: B=0.1, C=0.3, D=0.5
[11] A="Replicability adjustment - Ghana scholarships" | E="Replicability likely quite high - it is a high quality study with good data."
    B:D  entered values: B=0.9, C=0.8, D=0.7
[12] A="External validity adjustment - Ghana scholarships" | E="The program is fairly typical for scholarship programs in developing countries"
    B:D  entered values: B=1, C=0.9, D=0.8
[13] A="Value assigned to decreasing a woman's fertility by age 25 by one, relative to doubling consumption of an individual for 1 year" | E="A value of 0.5 means you are indifferent between reducing two women's fertility by one, and doubling another person's consumption for a year"
    B:D  entered values: B=0.2, C=0.1, D=0
[14] A="Value assigned to avoiding a case of unwanted first pregnancy by age 25, relative to doubling consumption of an individual for 1 year" | E="A value of 0.5 means you are indifferent between avoiding two unwanted pregnancies, and doubling another person's consumption for a year"
    B:D  entered values: B=3, C=1.5, D=0.5
[15] A="Value assigned to avoiding a case of a woman living with partner by age 25 by one, relative to doubling consumption of an individual for 1 year" | E="A value of 0.5 means you are indifferent between avoiding two women living with partner, and doubling another person's consumption for a year"
    B:D  entered values: B=0.25, C=0.1, D=0
[16] A="Value assigned to decreasing number of men that had sex with commercial sex worker by one, relative to doubling consumption of an individual for 1 year" | E="A value of 0.5 means you are indifferent between avoiding 2 men having sex with sex worker, and doubling another person's consumption for a year"
    B:D  entered values: B=0.2, C=0.1, D=0
[17] A="Value assigned to decreasing the number of people with an STI in last 12 months by one, relative to doubling consumption of an individual for 1 year" | E="A value of 0.5 means you are indifferent between avoiding two people having an STI, and doubling another person's consumption for a year"
    B:D  entered values: B=0.2, C=0.1, D=0.05
[18] A="Value assigned to people reporting use of (non bednet) mosquito protection by one, relative to doubling consumption of an individual for 1 year" | E="A value of 0.5 means you are indifferent between two people using mosquito protection, and doubling another person's consumption for a year"
    B:D  entered values: B=0.1, C=0.05, D=0
[20] A="Bettinger et al, 2017"
[21] A="Average fixed cost of administering vouchers program as proportion of marginal cost (annual school fees)" | E="This is a subjective guess, and will depend largely on the extent to which the policy is scaled up"
    B:D  entered values: B=0.1, C=0.3, D=0.5
[22] A="Proportion of formal sector annual earnings for those not in SISBEN data" | E="Guess. Accounts for the fact that roughly the bottom 3/8 of people in the SISPRO data are already counted in the SISBEN data, so the remaining 5/8 have higher income"
    B:D  entered values: B=1, C=1.2, D=1.4
[23] A="Proportion of earnings coming from formal sector for those not in SISBEN data" | E="Guess. Pessimistic scenario assumes earn same amount in the informal sector as in formal sector, so is based on months worked in formal sector (Table 4, page 47 of Bettinger et al 2017)"
    B:D  entered values: B=0.75, C=0.6, D=0.46
[24] A="Replicability adjustment - Colombia vouchers" | E="Replicability likely lower than DDK, because of use of two incomplete datasets"
    B:D  entered values: B=0.8, C=0.7, D=0.6
[25] A="External validity adjustment - Colombia vouchers" | E="Setting not typical for where we might fund as Colombia has higher per capita income and education levels, but effects possibly larger in poorer countries."
    B:D  entered values: B=1.2, C=1, D=0.8
[26] A="Value assigned to avoiding a case of teenage birth, relative to doubling consumption of an individual for 1 year" | E="A value of 2 means you are indifferent between one female avoiding teenage birth, and doubling two other people's consumption for a year"
    B:D  entered values: B=6, C=3, D=1
[28] A="Duflo, Dupas and Kremer (DDK), 2015"
[29] A="Average fixed cost of administering scholarship program as proportion of marginal cost (annual school fees)" | E="This is a subjective guess, and will depend largely on the extent to which the policy is scaled up"
    B:D  entered values: B=0.1, C=0.3, D=0.5
[30] A="Replicability adjustment - Kenya uniforms" | E="Replicability similar to Bettinger: although high quality data, it is quite a specific intervention carried out in a controlled setting"
    B:D  entered values: B=0.8, C=0.7, D=0.6
[31] A="External validity adjustment - Kenya uniforms" | E="Specific intervention, not much external evidence on uniform subsidies"
    B:D  entered values: B=0.8, C=0.7, D=0.6
[32] A="Value assigned to avoiding a case of pregnancy by age 16, relative to doubling consumption of an individual for 1 year" | E="A value of 2 means you are indifferent between one female avoiding pregnancy by age 16, and doubling two other people's consumption for a year"
    B:D  entered values: B=12, C=6, D=2
[33] A="Value assigned to avoiding a case of marriage by age 21, relative to doubling consumption of an individual for 1 year" | E="A value of 2 means you are indifferent between one female avoiding marriage by age 21, and doubling two other people's consumption for a year"
    B:D  entered values: B=2, C=1, D=0.5
[35] A="Test Scores - Glewwe and Muralidharan (G&M), 2016"
[36] A="Adjustment factor for expected decrease in cost-effectiveness of more robust estimate" | E="These papers do not report admin and other costs, also costs of scaling up"
    B:D  entered values: B=2, C=5, D=10
[37] A="Adjustment factor for effectiveness of changing test scores vs changing IQ" | E="A value of 10 means that for every SD increase in measured test scores, we would expect this to correspond to a 0.1 SD increase in IQ"
    B:D  entered values: B=5, C=20, D=100
[38] A="Percentage increase in wages/consumption for every 1 point increase in IQ" | E="Same methodology as in the GiveWell's iodine CE estimate, using information from DCP2, 'Economic Benefits of Long-Term Improvements in IQ' section here: https://www.ncbi.nlm.nih.gov/books/NBK11783/"
    B:D  entered values: B=0.01, C=0.0075, D=0.005  fmt 0.00%
[39] A="Average number of years between education intervention and beginning of long term benefits" | E="Kenya study targeted girls in grade 6"
    B:D  entered values: B=5, C=8, D=11
```
