# Mid 2020 results 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results"
[2] A="Data we currently use to estimate New Incentive's cost effectiveness"
[3] D="Source" | E="Original link" | F="Archive link"
[4] A="Number of enrollments"
[5] A="Number of BCG vaccine disbursements, per year" | D="Calculation"
    C  =C38   <- as written in C5  fmt #,##0
        values: C=85456.71429
[10] A="Repeat enrollments - BCG scars on returning infants"
[11] A="Infant has only 1 BCG scar, % of infants surveyed from June 1 to October 8, 2020" | D="Calculation"
    C  =C49+C50   <- as written in C11  fmt 0.00%
        values: C=0.9737
[12] A="Infant has no BCG scar, % of infants surveyed from June 1 to October 8, 2020" | D="New Incentives, Inquiries dashboard, BCG Scar verification" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Inquiries_dashboard_BCG_Scar_verification.pdf"
    C,E  =C51   <- as written in C12  fmt 0.00%
        values: C=0.026, E=https://datastudio.google.com/u/0/report…
[13] A="Infant has two or more BCG scars, % of infants surveyed from June 1 to October 8, 2020" | D="New Incentives, Inquiries dashboard, BCG Scar verification" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Inquiries_dashboard_BCG_Scar_verification.pdf"
    C,E  =C52   <- as written in C13  fmt 0.00%
        values: C=0.0004, E=https://datastudio.google.com/u/0/report…
[15] A="Data we plan to use as a benchmark to estimate New Incentive's cost effectiveness in the future"
[17] A="Enrollments per immunization day and retention"
[18] A="Retention rate, 1 Nov 2017 to 29 Feb 2020"
[19] B="PENTA1" | D="New Incentives, Progress Dashboard, Second Visit & Immunisation Rate" | E="https://datastudio.google.com/reporting/1fFDdzOXYGtTCqpwgm5y7E5g1xAQgXgYU/page/IQWs" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Progress_Dashboard_Second_Visit_and_Immunisation_Rate.pdf"
    C  entered values: C=0.9297  fmt 0.00%
[20] B="PENTA2" | D="New Incentives, Progress Dashboard, Second Visit & Immunisation Rate" | E="https://datastudio.google.com/reporting/1fFDdzOXYGtTCqpwgm5y7E5g1xAQgXgYU/page/IQWs" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Progress_Dashboard_Second_Visit_and_Immunisation_Rate.pdf"
    C  entered values: C=0.8961  fmt 0.00%
[21] B="PENTA3" | D="New Incentives, Progress Dashboard, Second Visit & Immunisation Rate" | E="https://datastudio.google.com/reporting/1fFDdzOXYGtTCqpwgm5y7E5g1xAQgXgYU/page/IQWs" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Progress_Dashboard_Second_Visit_and_Immunisation_Rate.pdf"
    C  entered values: C=0.8859  fmt 0.00%
[22] B="MEASLES" | D="New Incentives, Progress Dashboard, Second Visit & Immunisation Rate" | E="https://datastudio.google.com/reporting/1fFDdzOXYGtTCqpwgm5y7E5g1xAQgXgYU/page/IQWs" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Progress_Dashboard_Second_Visit_and_Immunisation_Rate.pdf"
    C  entered values: C=0.9131  fmt 0.00%
[24] A="Supply-side issues"
[25] A="Stockouts per 100 disbursement days" | D="Calculation"
    C  =C66   <- as written in C25  fmt #,##0.0
        values: C=8.170954021
[26] A="Runouts per 100 disbursement days" | D="Calculation"
    C  =C69   <- as written in C26  fmt #,##0
        values: C=2.086287219
[27] A="Infants not served per 100 disbursement days" | D="Calculation"
    C  =C70   <- as written in C27  fmt #,##0
        values: C=36.96171764
[29] A="Fraud at the expense of beneficiaries"
[30] A="% of vaccine disbursements for which FOs have taken a picture of the infant, and the caregiver holding cash transfer" | D="Calculation"
    C  =C81   <- as written in C30  fmt 0%
        values: C=0.9994564509
[31] A="% of vaccine disbursements for which caregivers reported "dashing" someone" | D="New Incentives, Disbursement Volume & Program Reach, Beneficiary Transport Cost" | E="https://datastudio.google.com/reporting/1A2r_YZ3CB8RFEb7DV87LnwOoscl-K9eA/page/0lYJB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Volume_and_Program_Reach_Beneficiary_Transport_Cost.csv"
    C  =C88   <- as written in C31  fmt 0.00%
        values: C=0.0011
[32] A="% of audits in which suspected clinic staff or FOs fraud was reported" | D="Calculation"
    C  =C93   <- as written in C32  fmt 0%
        values: C=0.0480349345
[34] A="Calculations/further details"
[36] A="Yearly BCG disbursements"
[37] A="BCG disbursements, 1 Nov 2017 to 29 Feb 2020" | D="New Incentives, Vaccinations Dashboard, Comparison Between Periods, RCT period" | E="https://datastudio.google.com/reporting/1jnl9i3cuix9rOj7tvtAPJvFUvUaiFDl6/page/RORr" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Vaccinations_Dashboard_Comparison_Between_Periods_RCT_period.pdf"
    C  =199399   <- as written in C37  fmt #,##0
        values: C=199399
[38] A="Yearly BCG disbursements, based on 1 Nov 2017 to 29 Feb 2020 data" | D="Calculation"
    C  =C37/28*12   <- as written in C38  fmt #,##0
        values: C=85456.71429
[40] A="Suspected fraud (by beneficiaries, clinic staff or FOs) reported in audits"
[41] A="Disbursement days as of 3rd June 2020" | D="New Incentives, Progress Dashboard, Clinic Supply Outages and disbursement days, misc periods" | E="https://datastudio.google.com/reporting/1fFDdzOXYGtTCqpwgm5y7E5g1xAQgXgYU/page/rbWs" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Progress_Dashboard_Clinic_Supply_Outages_and_disbursement_days_misc_periods.pdf"
    C  entered values: C=26896  fmt #,##0
[42] A="Audit data reports as of 3rd June 2020" | D="New Incentives, Master Activities Dashboard" | E="https://datastudio.google.com/u/0/reporting/1WP47g0vvssE1NGFJ6bATCmJta5hHd9gV/page/2fFJB" | F="Unpublished"
    C  entered values: C=1374
[43] A="Audit data reports reporting suspected beneficiary fraud as of 3rd June 2020" | D="New Incentives, Inquiries Dashboard" | E="https://datastudio.google.com/u/0/reporting/1KIqrIqiBWDJQ3BiK1RMzmSPDe4BVMagl/page/hjPJB" | F="Unpublished"
    C  entered values: C=178
[44] A="Audit data reports reporting suspected clinic staff fraud as of 3rd June 2020" | D="New Incentives, Inquiries Dashboard" | E="https://datastudio.google.com/u/0/reporting/1KIqrIqiBWDJQ3BiK1RMzmSPDe4BVMagl/page/hjPJB" | F="Unpublished"
    C  entered values: C=53
[45] A="Audit data reports reporting suspected NI-ABAE staff fraud as of 3rd June 2020" | D="New Incentives, Inquiries Dashboard" | E="https://datastudio.google.com/u/0/reporting/1KIqrIqiBWDJQ3BiK1RMzmSPDe4BVMagl/page/hjPJB" | F="Unpublished"
    C  entered values: C=13
[46] A="Percentage of disbursement days for which an audit was conducted" | E="Calculation"
    C  =C42/C41   <- as written in C46  fmt 0.00%
        values: C=0.0510856633
[48] A="BCG scars on returning infants"
[49] A="Infant has only 1 BCG scar, and the scar is on the left arm, % of infants surveyed from 1st June to 8th October 2020" | D="New Incentives, Inquiries dashboard, BCG Scar verification" | E="https://datastudio.google.com/u/0/reporting/1KIqrIqiBWDJQ3BiK1RMzmSPDe4BVMagl/page/IpGWB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Inquiries_dashboard_BCG_Scar_verification.pdf"
    C  entered values: C=0.9696  fmt 0.00%
[50] A="Infant has only 1 BCG scar, and the scar is on the right arm, % of infants surveyed from 1st June to 8th October 2020" | D="New Incentives, Inquiries dashboard, BCG Scar verification" | E="https://datastudio.google.com/u/0/reporting/1KIqrIqiBWDJQ3BiK1RMzmSPDe4BVMagl/page/IpGWB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Inquiries_dashboard_BCG_Scar_verification.pdf"
    C  entered values: C=0.0041  fmt 0.00%
[51] A="Infant has no BCG scar, % of infants surveyed from 1st June to 8th October 2020" | D="New Incentives, Inquiries dashboard, BCG Scar verification" | E="https://datastudio.google.com/u/0/reporting/1KIqrIqiBWDJQ3BiK1RMzmSPDe4BVMagl/page/IpGWB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Inquiries_dashboard_BCG_Scar_verification.pdf"
    C  entered values: C=0.026  fmt 0.00%
[52] A="Infant has two or more BCG scars, % of infants surveyed from 1st June to 8th October 2020" | D="New Incentives, Inquiries dashboard, BCG Scar verification" | E="https://datastudio.google.com/u/0/reporting/1KIqrIqiBWDJQ3BiK1RMzmSPDe4BVMagl/page/IpGWB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Inquiries_dashboard_BCG_Scar_verification.pdf"
    C  entered values: C=0.0004  fmt 0.00%
[55] A="Enrollments per immunization day and retention"
[56] A="Disbursement days, 1 Nov 2017 to 29 Feb 2020" | D="New Incentives, Progress Dashboard, Clinic Supply Outages and disbursement days, RCT period" | E="https://datastudio.google.com/reporting/1fFDdzOXYGtTCqpwgm5y7E5g1xAQgXgYU/page/rbWs" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Progress_Dashboard_Clinic_Supply_Outages_and_disbursement_days_RCT_period.pdf"
    C  entered values: C=24024  fmt #,##0
[57] A="BCG disbursements per disbursement day, based on 1 Nov 2017 to 29 Feb 2020 data" | D="Calculation"
    C  =C37/C56   <- as written in C57  fmt #,##0
        values: C=8.299991675
[59] A="Supply-side issues during RCT"
[60] A="Total stockouts, 1 Oct 2017- 29 Feb 2020" | D="Calculation"
    C  =SUM('Source vaccine supply (12)'!C7:C1837)   <- as written in C60  fmt #,##0
        values: C=2017
[61] A="Total stockouts of directly incentivized vaccines, 1 Oct 2017 - Feb 29 2020" | D="Calculation"
    C  =SUM('Source vaccine supply (22)'!E40:E68)   <- as written in C61  fmt #,##0
        values: C=1685
[62] A="Total stockouts of indirectly incentivized vaccines, 1 Oct 2017 - Feb 29 2020" | D="Calculation"
    C  =SUM('Source vaccine supply (22)'!H40:H68)   <- as written in C62  fmt #,##0
        values: C=332
[63] A="Total runouts, 1 Oct 2017- 29 Feb 2020" | D="Calculation"
    C  =SUM('Source vaccine supply (12)'!D7:D1837)   <- as written in C63  fmt #,##0
        values: C=515
[64] A="Total infants not served, 1 Oct 2017- 29 Feb 2020" | D="Calculation"
    C  =SUM('Source vaccine supply (12)'!E7:E1837)   <- as written in C64  fmt #,##0
        values: C=9124
[65] A="Disbursement days, 1 Oct 2017- 29 Feb 2020" | D="Calculation"
    C  =SUM('Source vaccine supply (22)'!I40:I68)   <- as written in C65  fmt #,##0
        values: C=24685
[66] A="Stockouts of any vaccine per 100 disbursement days" | D="Calculation"
    C  =C60/$C$65*100   <- as written in C66  fmt #,##0.0
        values: C=8.170954021
[67] A="Stockouts of directly incentivized vaccines per 100 disbursement days" | D="Calculation"
    C  =C61/C65*100   <- as written in C67  fmt #,##0.0
        values: C=6.826007697
[68] A="Stockouts of indirectly incentivized vaccines per 100 disbursement days" | D="Calculation"
    C  =C62/C65*100   <- as written in C68  fmt #,##0.0
        values: C=1.344946324
[69] A="Runouts per 100 disbursement days" | D="Calculation"
    C  =C63/$C$65*100   <- as written in C69  fmt #,##0
        values: C=2.086287219
[70] A="Infants not served per 100 disbursement days" | D="Calculation"
    C  =C64/$C$65*100   <- as written in C70  fmt #,##0
        values: C=36.96171764
[71] A="Number of disbursement days with stockout of any vaccine" | D="Calculation"
    C  =SUM('Source vaccine supply (22)'!B40:B68)   <- as written in C71  fmt #,##0
        values: C=1597
[72] A="Number of disbursement days with stockout of directly incentivized vaccines" | D="Calculation"
    C  =SUM('Source vaccine supply (22)'!D40:D68)   <- as written in C72  fmt #,##0
        values: C=1487
[73] A="Number of disbursement days with stockout of indirectly incentivized vaccines" | D="Calculation"
    C  =SUM('Source vaccine supply (22)'!G40:G68)   <- as written in C73  fmt #,##0
        values: C=110
[74] A="% of disbursement days with stockout of any vaccine" | D="Calculation"
    C  =C71/C65*100   <- as written in C74  fmt #,##0.0
        values: C=6.4695159
[75] A="% of disbursement days with stockout of directly incentivized vaccines" | D="Calculation"
    C  =C72/C65*100   <- as written in C75  fmt #,##0.0
        values: C=6.023901155
[76] A="% of disbursement days with stockout of indirectly incentivized vaccines" | D="Calculation"
    C  =C73/C65*100   <- as written in C76  fmt #,##0.0
        values: C=0.4456147458
[78] A="Disbursement with a picture of caregiver holding cash"
[79] A="Disbursements, 1 Nov 2017 to 29 Feb 2020" | D="New Incentives, Vaccinations Dashboard, Comparison Between Periods, RCT period" | E="https://datastudio.google.com/reporting/1jnl9i3cuix9rOj7tvtAPJvFUvUaiFDl6/page/RORr" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Vaccinations_Dashboard_Comparison_Between_Periods_RCT_period.pdf"
    C  entered values: C=759821  fmt #,##0
[80] A="Photo of infants and caregiver holding cash transfer missing, 1 Nov 2017 to 29 Feb 2020" | D="New Incentives, Cash Management Errors, Error Breakdowns" | E="https://datastudio.google.com/reporting/1LseK3AsgVYg5JAkG_o7_Fi7JThwifJB5/page/QacIB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Cash_Management_Errors_Error_Breakdowns.pdf"
    C  entered values: C=413  fmt #,##0
[81] A="% of disbursements for which photo of infants and caregiver holding cash transfer was submitted, 1 Nov 2017 to 29 Feb 2020" | D="Calculation"
    C  =(C79-C80)/C79   <- as written in C81  fmt 0%
        values: C=0.9994564509
[83] A="Vaccine disbursements for which caregivers reported "dashing" FO and clinic staff"
[84] A="Responses collected on "dashes", 1 Nov 2017 to 29 Feb 2020" | D="New Incentives, Disbursement Volume & Program Reach, Beneficiary Transport Costs and tips" | E="https://datastudio.google.com/reporting/1A2r_YZ3CB8RFEb7DV87LnwOoscl-K9eA/page/0lYJB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Volume_and_Program_Reach_Beneficiary_Transport_Costs_and_tips.pdf"
    C  entered values: C=759821  fmt #,##0
[85] A="% of disbursements for which information on dashes was submitted, 1 Nov 2017 to 29 Feb 2020" | D="Calculation"
    C  =C84/C79   <- as written in C85  fmt 0%
        values: C=1
[87] A="Data on "dashes""
[88] A="% of caregivers reporting "dashing" someone, between 1 Nov 2017 - 29 Feb 2020" | D="New Incentives, Disbursement Volume & Program Reach, Beneficiary Transport Costs and tips" | E="https://datastudio.google.com/reporting/1A2r_YZ3CB8RFEb7DV87LnwOoscl-K9eA/page/0lYJB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Volume_and_Program_Reach_Beneficiary_Transport_Costs_and_tips.pdf"
    C  entered values: C=0.0011  fmt 0.0%
[89] A="% of caregivers reporting "dashing" clinic staff, among those reporting "dashing", between 1 Nov 2017 - 29 feb 2020" | D="New Incentives, Disbursement Volume & Program Reach, Beneficiary Transport Costs and tips" | E="https://datastudio.google.com/reporting/1A2r_YZ3CB8RFEb7DV87LnwOoscl-K9eA/page/0lYJB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Volume_and_Program_Reach_Beneficiary_Transport_Costs_and_tips.pdf"
    C  entered values: C=0.066  fmt 0.00%
[90] A="% of caregivers reporting "dashing" ABAE staff, among those reporting "dashing", between 1 Nov 2017 - 29 feb 2020" | D="New Incentives, Disbursement Volume & Program Reach, Beneficiary Transport Costs and tips" | E="https://datastudio.google.com/reporting/1A2r_YZ3CB8RFEb7DV87LnwOoscl-K9eA/page/0lYJB" | F="http://files.givewell.org/files/DWDA%202009/NewIncentives/New_Incentives_Disbursement_Volume_and_Program_Reach_Beneficiary_Transport_Costs_and_tips.pdf"
    C  entered values: C=0.006  fmt 0.00%
[92] A="Suspected fraud by clinic staff or FOs reported in audits"
[93] A="Percentage of audits reporting suspected fraud by clinic staff or NI staff" | D="Calculation"
    C  =(C44+C45)/C42   <- as written in C93  fmt 0.00%
        values: C=0.0480349345
```
