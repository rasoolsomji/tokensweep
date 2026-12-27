# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Total three-year budget, medium scale-up option" | C="Source: https://docs.google.com/spreadsheets/d/1Ciljzc8KceKOjGunuvP1MK-hrpFtY17QS-CuW-BTKLQ/edit?gid=0#gid=0"
    B  entered values: B=4787985.2  fmt "$"#,##0
[3] A="GiveWell Calculations"
[4] A="Budget, in millions" | J="% of total outpatient budget"
[5] E="Percentage of budget" | I="RUTFs"
    B:D  entered values: B=2025, C=2026, D=2027
    J  =H38/J14   <- as written in J5  fmt 0.0%
        values: J=0.8217519431
    F:H  EMPTY (no value, no formula)
[6] A="Outpatient"
    B:D  =B25/1000000   <- as written in B6  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=0.65817, C=0.96657285, D=1.10819889
    E  =sum(B6:D6)/$B$13   <- as written in E6  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.5707916014
    I  =B40   <- as written in I6  (pattern 3 of 4 in this row)
        values: I=Drugs
    J  =H60/J14   <- as written in J6  (pattern 4 of 4 in this row)  fmt 0.0%
        values: J=0.07794000669
    F:H  EMPTY (no value, no formula)
[7] A="Inpatient"
    B:D  =B26/1000000   <- as written in B7  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=0.30725975, C=0.44949457, D=0.51171003
    E  =sum(B7:D7)/$B$13   <- as written in E7  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.2649265395
    I  =B62   <- as written in I7  (pattern 3 of 4 in this row)
        values: I=OTP Equipment + Supplies
    J  =H85/J14   <- as written in J7  (pattern 4 of 4 in this row)  fmt 0.0%
        values: J=0.007577373577
    F:H  EMPTY (no value, no formula)
[8] A="Logistics"
    B:D  =B27/1000000   <- as written in B8  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=0.0342016, C=0.01518377, D=0.01839092
    E  =sum(B8:D8)/$B$13   <- as written in E8  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.01415549279
    I  =B87   <- as written in I8  (pattern 3 of 4 in this row)
        values: I=U6m Counseling Supplies + Incentives
    J  =H92/J14   <- as written in J8  (pattern 4 of 4 in this row)  fmt 0.0%
        values: J=0.003983116798
    F:H  EMPTY (no value, no formula)
[9] A="Monitoring and Evaluation"
    B:D  =B28/1000000   <- as written in B9  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=0.0083304, C=0.01993622, D=0.02177665
    E  =sum(B9:D9)/$B$13   <- as written in E9  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.01045184308
    I  =B94   <- as written in I9  (pattern 3 of 4 in this row)
        values: I=Community Mobilization
    J  =H114/J14   <- as written in J9  (pattern 4 of 4 in this row)  fmt 0.0%
        values: J=0.003905705463
    F:H  EMPTY (no value, no formula)
[10] A="Project and Office Support (Nigeria)"
    B:D  =B29/1000000   <- as written in B10  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=0.01320407, C=0.01440444, D=0.01571394
    E  =sum(B10:D10)/$B$13   <- as written in E10  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.009048158712
    I  =B116   <- as written in I10  (pattern 3 of 4 in this row)
        values: I=ITP Referral Transport
    J  =H122/J14   <- as written in J10  (pattern 4 of 4 in this row)  fmt 0.0%
        values: J=0.002457392174
    F:H  EMPTY (no value, no formula)
[11] A="Strategy, Operations, and Fundraising (US)"
    B:D  =B30/1000000   <- as written in B11  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=0.20234789, C=0.20841833, D=0.21467088
    E  =sum(B11:D11)/$B$13   <- as written in E11  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.1306263645
    I  =B124   <- as written in I11  (pattern 3 of 4 in this row)
        values: I=Staffing
    J  =H147/J14   <- as written in J11  (pattern 4 of 4 in this row)  fmt 0.0%
        values: J=0.07811278328
    F:H  EMPTY (no value, no formula)
[12] A="Total"
    B:D  =SUM(B6:B11)   <- as written in B12  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: B=1.22351371, C=1.67401018, D=1.89046131
    E  =sum(B12:D12)/$B$13   <- as written in E12  (pattern 2 of 4 in this row)  fmt 0%
        values: E=1
    I  =B149   <- as written in I12  (pattern 3 of 4 in this row)
        values: I=Transport Cost for Supervision
    J  =H155/J14   <- as written in J12  (pattern 4 of 4 in this row)  fmt 0.0%
        values: J=0.0005423301764
    F:H  EMPTY (no value, no formula)
[13] A="Total, all years"
    B  =SUM(B12:D12)   <- as written in B13  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=4.7879852
    I  =B157   <- as written in I13  (pattern 2 of 3 in this row)
        values: I=Training
    J  =H165/J14   <- as written in J13  (pattern 3 of 3 in this row)  fmt 0.0%
        values: J=0.003729348707
    C:H  EMPTY (no value, no formula)
[14] I="Total"
    J  =sum(H38,H60,H85,H92,H114,H122,H147,H155,H165)   <- as written in J14  fmt [$₦]#,##0.00
        values: J=1085980507
[15] I="Check"
    J  =sum(J5:J13)   <- as written in J15  fmt 0.0%
        values: J=1
[17] A="Source data"
[24]
    B:D  entered values: B=2025, C=2026, D=2027
[25] A="Outpatient"
    B:D  entered values: B=658170, C=966572.85, D=1108198.89  fmt "$"#,##0.00
[26] A="Inpatient"
    B:D  entered values: B=307259.75, C=449494.57, D=511710.03  fmt "$"#,##0.00
[27] A="Logistics"
    B:D  entered values: B=34201.6, C=15183.77, D=18390.92  fmt "$"#,##0.00
[28] A="M+E"
    B:D  entered values: B=8330.4, C=19936.22, D=21776.65  fmt "$"#,##0.00
[29] A="Project and Office Support (Nigeria)"
    B:D  entered values: B=13204.07, C=14404.44, D=15713.94  fmt "$"#,##0.00
[30] A="Strategy, Operations, and Fundraising (US)"
    B:D  entered values: B=202347.89, C=208418.33, D=214670.88  fmt "$"#,##0.00
[31] A="Total"
    B:D  =SUM(B25:B30)   <- as written in B31  fmt "$"#,##0.00
        values: B=1223513.71, C=1674010.18, D=1890461.31
[33] A="Source: Taimaka, 2025 Consolidated Budget, AC 1 - OTP tab"
[34] A="1.1" | B="Therapeutic food and Commodities" | C="Unit Cost" | D="IA Unit Cost" | E="# of avg dispensed weekly sachet" | F="No. of weeks" | G="Quantity" | H="Total Cost (NGN)" | I="Notes"
[35] A="1.1.1a" | B="RUTF (Ctn)" | C="₦75,000.00" | D="₦90,000.00" | H="₦889,560,000.00" | I="Deliberate overestimate on # of sachets per week as a buffer"
    E,G  entered values: E=15, G=9884
    F  entered values: F=7  fmt 0
[36] A="1.1.2c" | B="Water (sachet)" | C="₦20.00" | D="₦24.00" | H="₦2,846,592.00"
    E:G  entered values: E=1, F=1, G=118608
[38] B="Subtotal"
    H  entered values: H=892406592  fmt [$₦]#,##0.00
[40] A="1.2" | B="Drugs" | C="Price per unit" | D="IA Unit Cost" | E="Rate of Consumption - Units of Drug per Admitted Patient" | F="Unit" | G="Quantity" | H="Total Cost (NGN)" | I="Notes"
[41] B="20% Zinc oxide cream" | C="₦360.00" | D="₦432.00" | F="Bottles" | H="₦1,791,504.00"
    E  entered values: E=0.29  fmt 0.00
    G  entered values: G=4147  fmt 0
[42] B="ACT AA (infant)" | C="₦420.00" | D="₦504.00" | F="Sachets" | H="₦1,213,632.00"
    E  entered values: E=0.17  fmt 0.00
    G  entered values: G=2408  fmt 0
[43] B="ACT AA (toddler)" | C="₦480.00" | D="₦576.00" | F="Sachets" | H="₦1,387,008.00"
    E  entered values: E=0.17  fmt 0.00
    G  entered values: G=2408  fmt 0
[44] B="ACT tablets AL 1" | C="₦360.00" | D="₦432.00" | F="Sachets" | H="₦9,218,448.00"
    E  entered values: E=1.51  fmt 0.00
    G  entered values: G=21339  fmt 0
[45] B="ACT tablets AL 2" | C="₦420.00" | D="₦504.00" | F="Sachets" | H="₦1,213,632.00"
    E  entered values: E=0.17  fmt 0.00
    G  entered values: G=2408  fmt 0
[46] B="Amoxicillin susp" | C="₦840.00" | D="₦1,008.00" | F="Bottles" | H="₦34,951,392.00"
    E  entered values: E=2.46  fmt 0.00
    G  entered values: G=34674  fmt 0
[47] B="Cotton wool" | C="₦2,040.00" | D="₦2,448.00" | F="Rolls" | H="₦48,960.00"
    E  entered values: E=0  fmt 0.00
    G  entered values: G=20  fmt 0
[48] B="Examination gloves" | C="₦3,600.00" | D="₦4,320.00" | F="Packs" | H="₦1,041,120.00"
    E  entered values: E=0.02  fmt 0.00
    G  entered values: G=241  fmt 0
[49] B="Loratadine" | C="₦720.00" | D="₦864.00" | F="Bottles" | H="₦3,411,936.00"
    E  entered values: E=0.28  fmt 0.00
    G  entered values: G=3949  fmt 0
[50] B="Malaria RDT" | C="₦4,800.00" | D="₦5,760.00" | F="Packs" | H="₦6,382,080.00"
    E  entered values: E=0.08  fmt 0.00
    G  entered values: G=1108  fmt 0
[51] B="Medicine envelopes" | C="₦600.00" | D="₦720.00" | F="Packs" | H="₦146,160.00"
    E  entered values: E=0.01  fmt 0.00
    G  entered values: G=203  fmt 0
[52] B="Methylated spirit" | C="₦360.00" | D="₦432.00" | F="Bottles" | H="₦41,904.00"
    E  entered values: E=0.01  fmt 0.00
    G  entered values: G=97  fmt 0
[53] B="Nystatin suspension" | C="₦1,080.00" | D="₦1,296.00" | F="Bottles" | H="₦7,353,504.00"
    E  entered values: E=0.4  fmt 0.00
    G  entered values: G=5674  fmt 0
[54] B="ORS" | C="₦360.00" | D="₦432.00" | F="Packs" | H="₦2,080,512.00"
    E  entered values: E=0.34  fmt 0.00
    G  entered values: G=4816  fmt 0
[55] B="Otomed Gutt" | C="₦840.00" | D="₦1,008.00" | F="Bottles" | H="₦5,990,544.00"
    E  entered values: E=0.42  fmt 0.00
    G  entered values: G=5943  fmt 0
[56] B="Paracetamol syrup" | C="₦480.00" | D="₦576.00" | F="Bottles" | H="₦2,774,016.00"
    E  entered values: E=0.34  fmt 0.00
    G  entered values: G=4816  fmt 0
[57] B="Tabs Albendazole 400mg" | C="₦240.00" | D="₦288.00" | F="Tablets" | H="₦1,711,584.00"
    E  entered values: E=0.42  fmt 0.00
    G  entered values: G=5943  fmt 0
[58] B="Tetracycline ointment" | C="₦480.00" | D="₦576.00" | F="Bottles" | H="₦2,693,952.00"
    E  entered values: E=0.33  fmt 0.00
    G  entered values: G=4677  fmt 0
[59] B="Zinc Sulphate" | C="₦300.00" | D="₦360.00" | F="Sachets" | H="₦1,189,440.00"
    E  entered values: E=0.23  fmt 0.00
    G  entered values: G=3304  fmt 0
[60] B="Subtotal"
    H  entered values: H=84641328  fmt [$₦]#,##0.00
[62] A="1.3" | B="OTP Equipment + Supplies" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity/location" | F="Locations" | H="Total Cost (NGN)" | I="Notes"
[63] B="30 Ltrs Hand washing container/bucket with Tape" | C="₦3,800.00" | D="₦4,560.00" | H="₦109,440.00"
    E:F  entered values: E=4, F=6
[64] B="6*7 Mat" | C="₦10,000.00" | D="₦12,000.00" | H="₦288,000.00"
    E:F  entered values: E=4, F=6
[65] B="Antiseptic Soap (SEPTOL) - Ctn" | C="₦12,600.00" | D="₦15,120.00" | H="₦272,160.00"
    E:F  entered values: E=3, F=6
[66] B="Broom" | C="₦200.00" | D="₦240.00" | H="₦14,400.00"
    E:F  entered values: E=10, F=6
[67] B="Calibrated wooden H/L Board" | C="₦60,000.00" | D="₦72,000.00" | H="₦864,000.00"
    E:F  entered values: E=2, F=6
[68] B="Correcting fluid" | C="₦200.00" | D="₦240.00" | H="₦14,400.00"
    E:F  entered values: E=10, F=6
[69] B="Medium size polytin per bag" | C="₦32,000.00" | D="₦38,400.00" | H="₦460,800.00"
    E:F  entered values: E=2, F=6
[70] B="Mopping Bucket" | C="₦3,500.00" | D="₦4,200.00" | H="₦100,800.00"
    E:F  entered values: E=4, F=6
[71] B="Mops" | C="₦2,500.00" | D="₦3,000.00" | H="₦72,000.00"
    E:F  entered values: E=4, F=6
[72] B="Pens" | C="₦3,500.00" | D="₦4,200.00" | H="₦50,400.00"
    E:F  entered values: E=2, F=6
[73] B="Digital weighing scale" | C="₦10,500.00" | D="₦12,600.00" | H="₦151,200.00"
    E:F  entered values: E=2, F=6
[74] B="Stapler" | C="₦4,500.00" | D="₦5,400.00" | H="₦97,200.00"
    E:F  entered values: E=3, F=6
[75] B="Scissors" | C="₦1,000.00" | D="₦1,200.00" | H="₦21,600.00"
    E:F  entered values: E=3, F=6
[76] B="Staples (boxes)" | C="₦600.00" | D="₦720.00" | H="₦17,280.00"
    E:F  entered values: E=4, F=6
[77] B="Water proof File Jacket (pack)" | C="₦1,500.00" | D="₦1,800.00" | H="₦324,000.00"
    E:F  entered values: E=30, F=6
[78] B="Detergent (ctn)" | C="₦12,600.00" | D="₦15,120.00" | H="₦181,440.00"
    E:F  entered values: E=2, F=6
[79] B="Hand Sanitizer (pcs)" | C="₦1,500.00" | D="₦1,800.00" | H="₦302,400.00"
    E:F  entered values: E=28, F=6
[80] B="Hypo (bleach) ctn" | C="₦8,600.00" | D="₦10,320.00" | H="₦1,424,160.00"
    E:F  entered values: E=23, F=6
[81] B="Izal (ctn)" | C="₦18,000.00" | D="₦21,600.00" | H="₦2,851,200.00"
    E:F  entered values: E=22, F=6
[82] B="MUAC tapes" | C="₦1,200.00" | D="₦1,440.00" | H="₦345,600.00"
    E:F  entered values: E=40, F=6
[83] B="Tripod Metallic Hand washing container holder" | C="₦16,000.00" | D="₦19,200.00" | H="₦230,400.00"
    E:F  entered values: E=2, F=6
[84] B="Notice Board" | C="₦5,000.00" | D="₦6,000.00" | H="₦36,000.00"
    E:F  entered values: E=1, F=6
[85] B="Subtotal"
    H  entered values: H=8228880  fmt [$₦]#,##0.00
[87] A="1.4" | B="U6m Counseling Supplies + Incentives" | C="Unit Cost" | D="IA Unit Cost" | E="# of patients" | F="Quantity" | G="# of weeks" | H="Total Cost (NGN)" | I="Notes"
[88] B="MIYCN counselling cards (80 pages + Extra Binding)" | C="₦9,700.00" | D="₦11,640.00" | H="₦279,360.00" | I="4 sets per facility"
    F  entered values: F=24
[89] B="BMS" | C="₦5,000.00" | D="₦6,000.00" | H="₦1,880,784.00" | I="Based on historical data, ~15% of U6 cases require breastmilk supplementation"
    E:G  entered values: E=104.488, F=3, G=6
[90] B="Individual incentive - cash or in-kind (medium detergent)" | C="₦500.00" | D="₦600.00" | H="₦2,165,443.20" | I="The remainder of U6 cases just receive a small incentive to come back for counseling each week"
    E:G  entered values: E=601.512, F=1, G=6
[92] B="Subtotal"
    H  entered values: H=4325587.2  fmt [$₦]#,##0.00
[94] A="1.5" | B="Community Mobilization" | C="Unit Cost" | D="IA Unit Cost" | H="Total Cost (NGN)" | I="Notes"
[95] A="1.5.1" | B="Transport"
[96] B="Site" | C="Unit Cost" | D="IA Unit Cost" | E="Number of visits requiring transport per month" | H="Total Cost (NGN)"
[97] B="Jalingo/Ashaka" | C="₦1,500.00" | D="₦1,800.00" | H="₦108,000.00"
    E  entered values: E=5
[98] B="Sangaru/Bajoga" | C="₦1,500.00" | D="₦1,800.00" | H="₦108,000.00"
    E  entered values: E=5
[99] B="Kuri" | C="₦2,000.00" | D="₦2,400.00" | H="₦144,000.00"
    E  entered values: E=5
[100] B="Kurjale" | C="₦2,000.00" | D="₦2,400.00" | H="₦144,000.00"
    E  entered values: E=5
[101] B="New sites" | D="₦2,100.00" | H="₦252,000.00"
    E  entered values: E=5
[102] B="1.5.1 Subtotal" | H="₦504,000.00"
[104] B="Item/Description" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | F="# of times per year" | G="# of locations" | H="Total Cost (NGN)"
[105] A="1.5.2" | B="Community dialogue refreshments" | C="₦500.00" | D="₦600.00" | H="₦3,240,000.00" | I="150 participants per dialogue"
    E:G  entered values: E=150, F=6, G=6
[106] A="1.5.3" | B="Community Mobilization Equipment/Field Training"
[107] B="Poly file jacket (psc)" | C="₦500.00" | D="₦600.00" | H="₦28,800.00"
    E:G  entered values: E=4, F=2, G=6
[108] B="Stapler for each CM lead" | C="₦4,500.00" | D="₦5,400.00" | H="₦32,400.00"
    E:G  entered values: E=1, F=1, G=6
[109] B="Staple pins" | C="₦600.00" | D="₦720.00" | H="₦4,320.00"
    E:G  entered values: E=1, F=1, G=6
[110] B="CMs counseling cards" | C="₦10,000.00" | D="₦12,000.00" | H="₦288,000.00"
    E:G  entered values: E=4, F=1, G=6
[111] B="Quarterly refresher-training CMs" | C="₦500.00" | D="₦600.00" | H="₦144,000.00"
    E:G  entered values: E=10, F=4, G=6
[112] B="1.5.3 Subtotal" | H="₦497,520.00"
[114] B="Subtotal"
    H  entered values: H=4241520  fmt [$₦]#,##0.00
[116] A="1.6" | B="ITP Referral Transport" | C="Unit Cost" | D="IA Unit Cost" | E="Estimated Caseload %" | F="# of patients" | H="Total Cost (NGN)" | I="Notes"
[117] B="Kuri" | C="₦600.00" | D="₦720.00" | H="₦762,480.00"
    E  entered values: E=0.167  fmt 0.0%
    F  entered values: F=1059  fmt 0
[118] B="Kurjale" | C="₦800.00" | D="₦960.00" | H="₦1,016,640.00"
    E  entered values: E=0.167  fmt 0.0%
    F  entered values: F=1059  fmt 0
[119] B="Jalingo" | C="₦500.00" | D="₦600.00" | H="₦635,400.00"
    E  entered values: E=0.167  fmt 0.0%
    F  entered values: F=1059  fmt 0
[120] B="Sangaru" | C="₦200.00" | D="₦240.00" | H="₦254,160.00"
    E  entered values: E=0.167  fmt 0.0%
    F  entered values: F=1059  fmt 0
[121] B="New sites" | D="₦630.00" | H="₦1,334,340.00"
    E  entered values: E=0.333  fmt 0.0%
    F  entered values: F=2118  fmt 0
[122] B="Subtotal"
    H  entered values: H=2668680  fmt [$₦]#,##0.00
[124] A="1.8" | B="Staffing" | C="Monthly Salary" | D="IA Monthly Salary" | E="# of persons" | F="# of locations" | H="Total Cost (NGN)" | I="Notes"
[125] A="1.8.1" | B="Contract Staff - Facility"
[126] B="Lead Triage Officer" | C="₦117,000.00" | D="₦140,400.00" | H="₦10,108,800.00"
    E:F  entered values: E=1, F=6
[127] B="Triage Officer" | C="₦100,100.00" | D="₦120,120.00" | H="₦25,945,920.00"
    E:F  entered values: E=3, F=6
[128] B="Lead Community Mobilizer" | C="₦58,500.00" | D="₦70,200.00" | H="₦5,054,400.00"
    E:F  entered values: E=1, F=6
[129] B="MIYCN Counselor" | C="₦83,200.00" | D="₦99,840.00" | H="₦7,188,480.00"
    E:F  entered values: E=1, F=6
[130] B="1.8.1 Subtotal" | H="₦48,297,600.00"
[132] A="1.8.2" | B="Stipended Personnel and Facility Support"
[133] B="Cleaner" | C="₦5,200.00" | D="₦6,240.00" | H="₦449,280.00"
    E:F  entered values: E=1, F=6
[134] B="Security" | C="₦5,200.00" | D="₦6,240.00" | H="₦449,280.00"
    E:F  entered values: E=1, F=6
[135] B="CHIPS agent" | C="₦15,000.00" | D="₦18,000.00" | H="₦5,184,000.00" | I="Community Mobilization"
    E:F  entered values: E=4, F=6
[136] B="Health facility general usage/maintenance" | C="₦50,500.00" | D="₦60,600.00" | H="₦4,363,200.00"
    F  entered values: F=6
[137] B="1.8.2 Subtotal" | H="₦10,445,760.00"
[139] A="1.8.4" | B="Contract Staff - Program"
[140] B="OTP Director" | C="₦910,000.00" | D="₦1,092,000.00" | H="₦13,104,000.00"
    E  entered values: E=1
[141] B="OTP Supervisor" | C="₦336,800.00" | D="₦404,160.00" | H="₦4,849,920.00"
    E  entered values: E=1
[142] B="CM Program Officer (Deba)" | C="₦223,900.00" | D="₦268,680.00" | H="₦3,224,160.00"
    E  entered values: E=1
[143] B="CM Program Officer (Bajoga)" | C="₦170,400.00" | D="₦204,480.00" | H="₦2,453,760.00"
    E  entered values: E=1
[144] B="MIYCF Program Officer" | C="₦170,400.00" | D="₦204,480.00" | H="₦2,453,760.00"
    E  entered values: E=1
[145] B="1.8.4 Subtotal" | H="₦26,085,600.00"
[147] B="Subtotal"
    H  entered values: H=84828960  fmt [$₦]#,##0.00
[149] A="1.9" | B="Transport Cost for Supervision" | C="Unit cost/month" | D="IA Unit Cost" | E="# of months" | H="Total Cost (NGN)" | I="Notes"
[150] B="Average TRR for Director" | C="₦10,000.00" | D="₦12,000.00" | H="₦144,000.00"
    E  entered values: E=12
[151] B="Average TRR for supervisors" | C="₦4,300.00" | D="₦5,160.00" | H="₦61,920.00"
    E  entered values: E=12
[152] B="Average TRR for POs, Deba" | C="₦11,350.00" | D="₦13,620.00" | H="₦163,440.00"
    E  entered values: E=12
[153] B="Average TRR for POs, Bajoga" | C="₦15,250.00" | D="₦18,300.00" | H="₦219,600.00"
    E  entered values: E=12
[155] B="Subtotal"
    H  entered values: H=588960  fmt [$₦]#,##0.00
[157] A="1.10" | B="Training" | C="Unit cost" | D="IA Unit Cost" | E="# of participants" | F="# of days" | H="Total Cost (NGN)"
[158] B="Hall" | C="₦100,000.00" | D="₦120,000.00" | H="₦360,000.00"
    F  entered values: F=3
[159] B="Breakfast" | C="₦2,000.00" | D="₦2,400.00" | H="₦504,000.00"
    E:F  entered values: E=70, F=3
[160] B="Lunch" | C="₦3,500.00" | D="₦4,200.00" | H="₦882,000.00"
    E:F  entered values: E=70, F=3
[161] B="Transportation (average)" | C="₦4,500.00" | D="₦5,400.00" | H="₦324,000.00"
    E  entered values: E=60
[162] B="Allowance (Internal staff)" | C="₦9,000.00" | D="₦10,800.00" | H="₦1,944,000.00"
    E:F  entered values: E=60, F=3
[163] B="Allowance (External facilitators)" | C="₦15,000.00" | D="₦18,000.00" | H="₦36,000.00"
    E:F  entered values: E=2, F=1
[165] B="Subtotal"
    H  entered values: H=4050000  fmt [$₦]#,##0.00
```
