# Vouchers costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Program costs" | C="Notes"
[2] A="Voucher distribution cost per HH"
[3] A="Calendar/vouchers production cost" | C="Guess, assuming single-paged calendar similar to Dupas et al. 2023" [note]
    B  entered values: B=2  fmt "$"#,##0
[4] A="Cost per household (HH)" | C="Guess. Assuming vouchers are distributed as part of water treatment supply chain cost (see below) at minimal additional cost"
    B  entered values: B=0.1  fmt "$"#,##0.00
[5] A="Total cost per HH calendar/vouchers distribution (annualized)" | C="Assumes 18-month calendar" [note]
    B  =(B3+B4)*(12/18)   <- as written in B5  fmt "$"#,##0.00
        values: B=1.4
[6] A="Calendar/vouchers production cost as % of total cost" | C="Not used in calcs, for interpretation purposes only"
    B  =(B3*12/18)/B5   <- as written in B6  fmt 0%
        values: B=0.9523809524
[7] A="Water treatment redemption cost per HH"
[8] A="Per-clinic supply chain costs (monthly)" [note] | C="Guess, based on a rough assumption of quarterly $100 additional marginal cost of including WaterGuard bottles in overall MoH supply chain logistics and/or separate delivery by NGO."
    B  =100/3   <- as written in B8  fmt "$"#,##0
        values: B=33.33333333
[9] A="Eligible HH covered per clinic" | C="Rough estimate based on dividing Kenya population (50M) by household size (4.7) by total number of health centres and medical clinics (3955), multiplied by a guess that 60% of households have U5s. We assume this intervention would be targeted to contexts where a high percentage of houeholds regularly use health clinic services." [note]
    B  =50227709/Vouchers!B3/(2943+1012)*0.6   <- as written in B9  fmt #,##0
        values: B=1621.251064
[10] A="Voucher redemption rate (%)" [note] | C="Guess, simple mean average of Dupas et al. 2023 and Dupas et al. 2016"
    B  =average(419/872,39.8%)   <- as written in B10  fmt 0%
        values: B=0.4392522936
[11] A="Distribution cost per redeeming HH (monthly)" | C="Calc"
    B  =B8/(B9*B10)   <- as written in B11  fmt "$"#,##0.00
        values: B=0.04680739086
[12] A="Cost per bottle (month-long treatment)" | C="Guess, see estimate below"
    B  =B35   <- as written in B12  fmt "$"#,##0.00
        values: B=0.2634996706
[13] A="HH transport / opportunity cost to redeem voucher (monthly)" | C="Guess, based on Kenya average clinic distance of 4km from HH (assume $1 transport / opportunity cost), divided by 2 to account for 50% of visits otherwise occuring due to antenatal care check-up, sick child, etc." [note]
    B  =1/2   <- as written in B13  fmt "$"#,##0.00
        values: B=0.5
[14] A="Water treatment cost per redeeming HH (annualized)" | C="Calc"
    B  =(B11+B12+B13)*12   <- as written in B14  fmt "$"#,##0.00
        values: B=9.723684738
[15] A="WaterGuard treatment cost as % of total cost" | C="Not used in calcs, for interpretation purposes only"
    B  =(B12*12)/B14   <- as written in B15  fmt 0%
        values: B=0.3251849615
[16] A="Intervention cost per person served (i.e., person's HH offered voucher)"
[17] A="Average HH size" | C="Standard GW input"
    B  entered values: B=4.7  fmt #,##0.0
[18] A="Voucher distribution cost per person (annualized)" | C="Calc"
    B  =B5/B17   <- as written in B18  fmt "$"#,##0.00
        values: B=0.2978723404
[19] A="Water treatment cost per person (annualized)" | C="Calc"
    B  =B14*B10/B17   <- as written in B19  fmt "$"#,##0.00
        values: B=0.9087554943
[20] A="Annual cost per person served (i.e., person's HH offered voucher)" | C="Calc"
    B  =sum(B18:B19)   <- as written in B20  fmt "$"#,##0.00
        values: B=1.206627835
[21] A="Government cost per person served (i.e., person's HH offered voucher)"
[22] A="Storage/Staff time per HH calendar/vouchers distribution (annualized)" | C="Rough guess based on $0.10 per distribution every 18 months"
    B  =0.1*(12/18)   <- as written in B22  fmt "$"#,##0.00
        values: B=0.06666666667
[23] A="Storage/Staff time per water treatment distributed (annualized)" | C="Rough guess based on $0.10 per monthly treatment distributed"
    B  =0.1*12   <- as written in B23  fmt "$"#,##0.00
        values: B=1.2
[24] A="Annual govt. cost per person served (i.e., person's HH offered voucher)" | C="Calc"
    B  =B22+B23*B10   <- as written in B24  fmt "$"#,##0.00
        values: B=0.593769419
[25] A="Estimated cost per 150mL WaterGuard bottle"
[26] A="Source" | B="Price (unadjusted)" | C="Year" | D="Country" | E="Weight (see cell note)" [note] | F="Notes"
[27] A="Kremer et al. 2011" | C="2004-2010" [note] | D="Kenya" [note] | F="Market price"
    B  entered values: B=0.3  fmt "$"#,##0.00
    E  entered values: E=2
[28] A="Albert et al. 2010" | C="2008-2009" [note] | D="Kenya" [note] | F="Estimated market price"
    B  =0.8/6   <- as written in B28  fmt "$"#,##0.00
        values: B=0.1333333333
    E  entered values: E=2
[29] A="Blum et al. 2014" | D="Kenya" [note] | F="Market price"
    B  entered values: B=0.21  fmt "$"#,##0.00
    C,E  entered values: C=2011, E=2
[30] A="Kenya, Wholesale price list, 2022" | D="Kenya" | F="Wholesale price"
    B  entered values: B=0.266  fmt "$"#,##0.00
    C,E  entered values: C=2022, E=5
[31] A="Luoto et al. 2012" | D="Bangladesh" [note] | F="Market price"
    B  =8/69   <- as written in B31  fmt "$"#,##0.00
        values: B=0.115942029
    C,E  entered values: C=2009, E=3
[32] A="Dupas et al. 2016" | C="2007-2008" [note] | D="Kenya" [note] | F="Unclear market/wholesale price, assuming wholesale based on Dupas et al. 2023"
    B  =2.33/12   <- as written in B32  fmt "$"#,##0.00
        values: B=0.1941666667
    E  entered values: E=3
[33] A="Dupas et al. 2023" | C="2018-2019" [note] | D="Malawi" [note] | F="Wholesale price" [note]
    B  entered values: B=0.45  fmt "$"#,##0.00
    E  entered values: E=5
[34] A="Averaged:"
    B  =average(B27:B33)   <- as written in B34  fmt "$"#,##0.00
        values: B=0.2384917184
[35] A="Weighted averaged:"
    B  =AVERAGE.WEIGHTED(B27:B33,E27:E33)   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  fmt "$"#,##0.00
        values: B=0.2634996706
```
