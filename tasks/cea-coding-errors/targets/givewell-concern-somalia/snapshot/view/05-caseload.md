# Caseload

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Somalia Banadir, Gedo, Lower Shabelle"
[2] A="Target SAM caseload, if funding need is met" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell), Q1a: 28,347 SAM children 6-59 months over 18 months at 9 facilities and 4 ICCM+ sites, with GW funding"
    B  =28347   <- as written in B2  fmt #,##0
        values: B=28347
[3] A="Target SAM caseload, if funding need is not met" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell), Q1b: up to 9,120 SAM children over the same period without GW funding"
    B  =9120   <- as written in B3  fmt #,##0
        values: B=9120
[4] A="Additional SAM caseload, if funding need is met"
    B  =B2-B3   <- as written in B4  fmt #,##0
        values: B=19227
[5] A="Additional annual SAM caseload, if funding need is met"
    B  =(B2-B3)*12/18   <- as written in B5  fmt #,##0
        values: B=12818
[9] A="Sense checks of caseload"
[10] A="2024 caseload in GW supported facilities"
[11] A="Average caseload" | F="Facility Name" | G="Level of Service Provision"
    B  =average(H13:H21)   <- as written in B11  fmt #,##0
        values: B=1741.222222
[12] A="Number of facilities fully supported by GW" | H="Total SAM cases for 2024"
    B  entered values: B=5
[13] A="Number of facilities partially supported by GW" | F="Allayassir Mobile Clinic" | G="Mobile"
    B,H  entered values: B=4, H=1963  fmt #,##0
[14] A="Percentage increase in caseload from partial GW support" | F="Faynuus Mobile Clinic" | G="Mobile"
    B  entered values: B=0.3  fmt 0%
    H  entered values: H=1555  fmt #,##0
[15] A="End date of support from non-GW actors" | F="AbdiAziz Health center" | G="Health Centre"
    B  entered values: B=46082  fmt mmmm yyyy
    H  entered values: H=1932  fmt #,##0
[16] A="Percentage of grant period where facilities are partially supported" | F="Gargar HF" | G="Health Centre"
    B  =9/18   <- as written in B16  fmt 0%
        values: B=0.5
    H  entered values: H=2915  fmt #,##0
[17] A="Annual caseload" | F="Halane HF" | G="Health Centre"
    B  =B11*B12+B11*B13*B14*B16+B11*B13*B16   <- as written in B17  fmt #,##0
        values: B=13233.28889
    H  entered values: H=1088  fmt #,##0
[18] A="Ratio to Concern's best guess" | F="Sarinley Mobile Clinic" | G="Mobile"
    B  =B17/B5   <- as written in B18  fmt 0%
        values: B=1.032398884
    H  entered values: H=957  fmt #,##0
[19] F="Wadijir HF" | G="Health Centre"
    H  entered values: H=992  fmt #,##0
[20] A="Historical cost per child" | F="Warmahan HF" | G="Health Centre"
    H  entered values: H=1671  fmt #,##0
[21] A="2024 caseload" | F="Banadir Hospital" | G="Hospital"
    B,H  entered values: B=31136, H=2598  fmt #,##0
[22] A="2024 budget" | F="H+N Services Facilities 20-June-2025.xlsx" | G="Share of caseload from mobile clinics"
    B  entered values: B=4523911.03  fmt "$"#,##0
    H  =sum(H13,H14,H18)/sum(H11:H21)   <- as written in H22  fmt 0.00%
        values: H=0.2855593134
[23] A="2024 cost per child" | G="Percent of children that would be treated anyway, cities, IRC best guess"
    B  =B22/B21   <- as written in B23  fmt "$"#,##0
        values: B=145.2951898
    H  entered values: H=0.3  fmt 0%
[24] A="Expected caseload as a result of grant" | G="Percent of children that would be treated anyway, hard to reach areas, IRC best guess" | I="Initial Questions for IRC - Responses Sept 28 2024.docx"
    B  =Budget!B20/B23   <- as written in B24  fmt #,##0
        values: B=14163.93029
    H  entered values: H=0.05  fmt 0%
[25] A="Ratio to Concern's best guess" | G="Percent of children that would be treated anyway, best guess" | I="Initial Questions for IRC - Responses Sept 28 2024.docx"
    B  =B24/B5   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.105003143
    H  =average.weighted(H23,(1-H22),H24,(H22))   <- Google-only formula recovered from the export wrapper, as in H25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.2286101717
[34] F="Catchment Population" | H="Catchment Population" | I="Under 5 population (GW estimate)"
[35] G="District"
[36] G="Deynile"
    F,H  entered values: F=48276, H=48276  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    I  =H36*17%   <- as written in I36  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=8206.92
[37] G="Afgoi"
    F,H  entered values: F=35207, H=35207  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    I  =H37*17%   <- as written in I37  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=5985.19
[38] G="Bardera"
    F,H  entered values: F=21275, H=21275  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    I  =H38*17%   <- as written in I38  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=3616.75
[39] G="Kahda"
    F,H  entered values: F=27147, H=65711  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    I  =H39*17%   <- as written in I39  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=11170.87
[41] G="Kahda"
    F  entered values: F=65711  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
```
