# Suvita

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="RFF (over next 3 years)" | E="Source" | F="Notes"
    B  entered values: B=5600000  fmt #,##0.000
[3] A="Hypothetical donation" | C="$" | E="Suvita have a funding gap of approx. 200k (to the end of the year: but this is JUST to maintain current operations, not expand), but may get additional funding"
    B  entered values: B=100000  fmt #,##0.000
[5] A="Parameters"
[6] A="Number of children reached by SMS, at end of 2021" | C="No." | E="Internal source"
    B  entered values: B=450000  fmt #,##0.000
[7] A="Predicted additional no. of children reached by SMS, at end of 2022 (assuming funding gap met)" | C="No." | E="Internal source"
    B  entered values: B=250000  fmt #,##0.000
[8] A="Number of children reached by ambassadors, at end of 2021" | C="No." | E="Internal source"
    B  entered values: B=11057  fmt #,##0.000
[9] A="Predicted additional children reached by ambassadors, at end of 2022 (assuming funding gap met)" | C="No." | E="Internal source"
    B  entered values: B=40000  fmt #,##0.000
[10] A="Number of pregnant women reached for antenatal care, at end of 2021" | C="No." | E="from email with Fiona Conlon to Rosie, Jun 23rd 2022"
    B  entered values: B=32225  fmt #,##0.000
[11] A="Predicted additional number of pregnant women reached for antenatal care, at end of 2022" | C="No." | E="from email with Fiona Conlon to Rosie, Jun 23rd 2022" | F="Could be underestimate: Fiona mentioned that they enrolled 32,225 women in 2021, are on track to hit 60,000+ in 2022"
    B  entered values: B=27775  fmt #,##0.000
[12] A="Total Suvita budget 2022 (this includes costing for the 'predicted additional' children/ women reached)" | C="$" | E="Internal source" | F="Note that the budget also includes sending SMS to the children who were reached in 2021, as well as the children who were newly reached in 2022. For the pregnant women, they are only contacted (for their ANC appointments specifically) for the year they are pregnant."
    B  entered values: B=520000  fmt #,##0.000
[13] A="Hypothetical donation as percentage of total 2022 budget" | C="Proportion"
    B  =B3/B12   <- as written in B13  fmt #,##0.000
        values: B=0.1923076923
[15] A="Effect size parameters (for SMS vaccine uptake, ambassador vaccine uptake, SMS antenatal appointment uptake)"
[16] A="Percentage point increase in vaccination rates (SMS program)" | C="PP" | E="Internal source" | F="You need to update the SMS/ ambassador sheet manually if this value is changed (aka where it says 0.002 near the top)"
    B  entered values: B=2  fmt #,##0.000
[17] A="Percentage point increase in vaccination rates (ambassador program)" | C="PP" | E="Internal source" | F="You need to update the SMS/ ambassador sheet manually if this value is changed (aka where it says 0.002 near the top)"
    B  entered values: B=7.35  fmt #,##0.000
[18] A="Percentage point increase in antenatal healthcare appointments due to SMS reminders (with 50% discount)" | C="PP" | E="https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD007458.pub3/full" | F="10.8 without discount"
    B  entered values: B=5.4  fmt #,##0.000
[19] A="Percentage point decrease infant mortality through attending all 4 ANC appointments (with 66% discount)" | C="PP" | E="https://bmjopen.bmj.com/content/7/11/e017122" | F="I discounted to get the approximate decrease in attending all 4 ANC appointments. I discounted by 66% (rather than higher, e.g. 75%) because the Maharashtra state data shows that most women tend to attend either 0 or all 4 ANC appointments, and because this intervention gives text reminders before every ANC appointment."
    B  =1.47*0.3333   <- as written in B19  fmt #,##0.000
        values: B=0.489951
[20] A="Percentage point decrease neonatal mortality through attending all 4 ANC appointments (with 66% discount)" | C="PP" | E="https://bmjopen.bmj.com/content/7/11/e017123" | F="I discounted to get the approximate decrease in attending all 4 ANC appointments. I discounted by 66% (rather than higher, e.g. 75%) because the Maharashtra state data shows that most women tend to attend either 0 or all 4 ANC appointments, and because this intervention gives text reminders before every ANC appointment."
    B  =0.8*0.3333   <- as written in B20  fmt #,##0.000
        values: B=0.26664
[21] A="Percentage women who don't attend at least 4 ANC visits Maharashtra" | C="percentage" | E="NFHS-5, 2021" | F="the ANC reminders are in Maharashtra only"
    B  entered values: B=29.7  fmt #,##0.000
[22] A="Percentage neonatal mortality rate Maharashtra" | C="percentage" | F="the ANC reminders are in Maharashtra only"
    B  =16.5/10   <- as written in B22  fmt #,##0.000
        values: B=1.65
[23] A="Percentage infant mortality rate Maharashtra" | C="percentage" | F="the ANC reminders are in Maharashtra only"
    B  =23.2/10   <- as written in B23  fmt #,##0.000
        values: B=2.32
[25] A="SMS Vaccine and Ambassador Vaccine: Calculations"
[26] A="Total no. of children reached in 2022 for SMS vaccination reminder" | C="No." | F="The last vaccines on the schedule are in the child's fifth year. So 1/5th of the children from the previous year 'graduate' out of the program"
    B  =(0.8*B6)+B7   <- as written in B26  fmt #,##0.000
        values: B=610000
[27] A="Total no. of children reached in 2022 for ambassador vaccination reminder" | C="No." | F="The last vaccines on the schedule are in the child's fifth year. So 1/5th of the children from the previous year 'graduate' out of the program"
    B  =(0.8*B8)+B9   <- as written in B27  fmt #,##0.000
        values: B=48845.6
[28] A="No. of children reached by SMS as result of filling funding gap" | C="No." | F="In reality, ambassador is more expensive than SMS. Here I average across these two interventions, just to get the average no. of children reached for funding gap. Here, I am estimating the no. of additional children reached by SMS as a result of filling the funding gap. So it's the proportion of the total 2022 budget that the funding gap represents, multiplied by the total no. of children reached …"
    B  =B13*(B26)   <- as written in B28  fmt #,##0.000
        values: B=117307.6923
[29] A="No. of children in Bihar reached by SMS as a result of filling funding gap" | C="No." | F="When this is updated: remember to change this value in the 'SMS/Ambassador' sheet, it doesn't populate automatically. CTRL F 'cohort' is easy way to find correct cells. Atm, approx 60% of Suvita's SMS go to bihar. I have separated out by state, since the two states have different baseline levels of vaccination (so effect of SMS is different). This number automatically goes into the effect sheet."
    B  =0.6*B28   <- as written in B29  fmt #,##0.000
        values: B=70384.61538
[30] A="No. of children in Maharashtra by SMS as a result of filling funding gap" | C="No." | F="When this is updated: remember to change this value in the 'SMS/Ambassador' sheet, it doesn't populate automatically. CTRL F 'cohort' is easy way to find correct cells. Atm approx 40% of suvita's SMS go to Maharashtra. I have separated out by state, since the two states have different baseline levels of vaccination (so effect of SMS is different). This number automatically goes into the effect she…"
    B  =0.4*B28   <- as written in B30  fmt #,##0.000
        values: B=46923.07692
[31] A="No. of children reached by ambassador program as result of filling funding gap" | C="No." | F="Note that the funding gap is not 'all or nothing': with less funding, Suvita will simply scale up on a smaller scale. I therefore worked out the additional no. of children that would be reached with $100000. Since I have the 2022 budget, this includes the cost of contining to message the children that are already enrolled (from 2021) and to add new children (aka who need to be enrolled). I have se…"
    B  =B13*B27   <- as written in B31  fmt #,##0.000
        values: B=9393.384615
[32] A="No. of children in Bihar reached by ambassador program as a result of filling funding gap" | C="No." | F="When this is updated: remember to change this value in the 'SMS/Ambassador' sheet, it doesn't populate automatically. CTRL F 'cohort' is easy way to find correct cells. atm all the ambassador program is in Bihar. I have separated out by state, since the two states have different baseline levels of vaccination (so effect of SMS is different). This number goes into the effect sheet."
    B  =1*B31   <- as written in B32  fmt #,##0.000
        values: B=9393.384615
[33] A="No. of children in Maharashtra reached by ambassador program as a result of filling funding gap" | C="No." | F="When this is updated: remember to change this value in the 'SMS/Ambassador' sheet, it doesn't populate automatically. CTRL F 'cohort' is easy way to find correct cells. atm all the ambassador program in bihar, but i've kept this in for easy updating in subsequent years."
    B  =0*B31   <- as written in B33  fmt #,##0.000
        values: B=0
[34] A="No. of under-5 lives saved through vaccination (SMS reminder)" | C="No." | E="Internal source"
    B  entered values: B=37.448  fmt #,##0.000
[35] A="No. of under-5 lives saved through vaccination (ambassador program)" | C="No." | E="Internal source" | F="when this is updated, remember to add (from the SMS/ ambassadaor: under 5 lives saved sheet) the lives saved in maharahstra from program there (since atm suvita don't use ambassaor in maharashtra, but i expect they will expand to do this soon)"
    B  entered values: B=11.31  fmt #,##0.000
[37] A="Sanity check of SMS reminders effect on mortality (this doesn't go into cost-effectiveness)"
[38] A="Increase in vaccination from intervention (percentage points)" | F="This section doesn't go into cost effectiveness. I know it's ugly to keep here, but i think it's reassuring to show that the somewhat confusing SMS/ Ambassador model (inherited from Suvita/ Givewell) isn't overestimating"
    B  entered values: B=2  fmt #,##0.000
[39] A="current vaccination rate (percent)" | E="Averaged across Bihar and Maharashtra, from NFHS-5"
    B  =(73.5+71)/2   <- as written in B39  fmt #,##0.000
        values: B=72.25
[40] A="children getting vaccinated without intervention"
    B  =B28*(B39/100)   <- as written in B40  fmt #,##0.000
        values: B=84754.80769
[41] A="children getting vaccinated with intervention"
    B  =B28*((B38+B39)/100)   <- as written in B41  fmt #,##0.000
        values: B=87100.96154
[42] A="Extra children vaccinated"
    B  =B41-B40   <- as written in B42  fmt #,##0.000
        values: B=2346.153846
[43] A="Children who would have died without program" | E="McGovern and Canning 2015" | F="Uses mortality reduction rate from previous evaluation, inc their discount of 50%"
    B  =(0.27/2)*B42   <- as written in B43  fmt #,##0.000
        values: B=316.7307692
[45] A="Antenatal care: Calculations"
[46] A="No. of additional pregnant women reached as result of filling funding gap in Maharshtra" | C="No." | F="Similar to the 'no. of children reached by SMS as result of filling funding gap', but for antenatal appointments"
    B  =B13*(B11)   <- as written in B46  fmt #,##0.000
        values: B=5341.346154
[47] A="No. pregnant women who go to 4 ANC without program" | C="No."
    B  =B46*((100-B21)/100)   <- as written in B47  fmt #,##0.000
        values: B=3754.966346
[48] A="No. pregnant women who will go to 4 ANC with program"
    B  =((100-B21+B18)/100)*B46   <- as written in B48  fmt #,##0.000
        values: B=4043.399038
[49] A="Extra women who go to 4 ANC with program"
    B  =B48-B47   <- as written in B49  fmt #,##0.000
        values: B=288.4326923
[50] A="No. of these neonates that would die without program" | C="No." | E="This maybe underestimates, since the baseline rate of neonatal mortality here is the overall rate (i.e. inc BOTH those who get ANC appointments and those who don't)" | F="This is using the figure that I found (from review) that SMS reminders increases appointment attendance by approx. 14%. I use the benefit from attending ALL 4 ANC appointments, since text reminders are sent prior to each appointment. Note that neonate = new born. The infant mortality data (afaik) excludes neonates, so not a double count"
    B  =B49*(B22/100)   <- as written in B50  fmt #,##0.000
        values: B=4.759139423
[51] A="No. of these neonates that die with program" | C="No."
    B  =B49*((B22/100)-(B19/100))   <- as written in B51  fmt #,##0.000
        values: B=3.345960563
[52] A="No. of these infants that would have died without program" | C="No."
    B  =B49*(B23/100)   <- as written in B52  fmt #,##0.000
        values: B=6.691638462
[53] A="No. of these infants that die in program" | C="No."
    B  =B49*((B23/100)-(B19/100))   <- as written in B53  fmt 0.000
        values: B=5.278459601
[54] A="Infants and neonates saved by program" | C="No."
    B  =((B50-B51)+(B52-B53))   <- as written in B54  fmt #,##0.000
        values: B=2.826357721
[56] A="Outcomes"
[57] A="Total no. under 5 deaths averted by program" | C="No"
    B  =B35+B34+B54   <- as written in B57  fmt #,##0.000
        values: B=51.58435772
[58] A="Total value from averting individual under 5 deaths" | C="Value units" | E="Moral weights"
    B  =B57*241.3   <- as written in B58  fmt #,##0.000
        values: B=12447.30552
[60] A="Overall cost-effectiveness"
[61] A="Units of value per dollar spent" | C="Value/$"
    B  =B58/B3   <- as written in B61  fmt #,##0.000
        values: B=0.1244730552
[62] A="GD rating" | C="GD multiples" | E="GiveDirectly CEA"
    B  =B61/0.005867   <- as written in B62  fmt #,##0.000
        values: B=21.2157926
```
