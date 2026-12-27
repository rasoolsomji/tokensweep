# ART

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Source" | D="Optimistic" | E="Best guess" | F="Pessimistic" | G=""Standard" moral weight assumptions" | H="Note"
[2] B="Discount rate" | C="GiveWell CEA Nov 16" | H="Financial costs are discounted, health benefits are not"
    E,G  entered values: E=0.025, G=0.025  fmt 0.00%
[3] A="Benefits to patient"
[4] B="Life expectancy of an HIV patient without ART" | C=""For incident HIV cases the median survival from seroconversion to death was 9.0 years (95% CI 7.5, 10.6). Removing background mortality (as measured in the HIV-negative population) from the mortality experience of the HIV-positive individuals yielded an estimate for net mortality attributable to HIV that would correspond to a median survival of 10.2 years." van der Paal 2007"
    E,G  entered values: E=9, G=9
[5] B="Life expectancy of an HIV patient with ART" | C="Mills et al 2011, see sheet 2 of this workbook"
    E,G  =$D$70   <- as written in E5  fmt 0
        values: E=26.97888864, G=26.97888864
[6] B="Life years gained from ART" | C="calc"
    E,G  =E5-E4   <- as written in E6  fmt 0
        values: E=17.97888864, G=17.97888864
[8] B="DALY estimate for someone with HIV/AIDS, receiving ART" | C="Salomon et al 2015 Pg. e717"
    E  entered values: E=0.078  fmt 0.000
    G  entered values: G=0.078
[9] B="DALY estimate for someone with HIV/AIDS, not receiving ART" | C="Salomon et al 2015 Pg. e717; "we average the DALY weight for "HIV: symptomatic, pre-AIDS" (0.274) with the DALY weight for "AIDS: not receiving antiretroviral treatment" (0.582)""
    E  =(0.274+0.582)/2   <- as written in E9  fmt 0.000
        values: E=0.428
    G  entered values: G=0.428
[11] B="YLD for HIV patient with ART" | C="calc"
    E,G  =E8*E5   <- as written in E11  fmt 0.0
        values: E=2.104353314, G=2.104353314
[12] B="YLD for HIV patient without ART" | C="calc"
    E,G  =E9*E4   <- as written in E12  fmt 0.0
        values: E=3.852, G=3.852
[13] B="YLD gained from ART" | C="calc"
    E,G  =E12-E11   <- as written in E13  fmt 0.0
        values: E=1.747646686, G=1.747646686
[15] B="DALYs averted from lifetime of ART" | C="calc"
    E,G  =E13+E6   <- as written in E15  fmt 0.0
        values: E=19.72653533, G=19.72653533
[16] A="Benefits of reduced transmission"
[17] B="Reduction in rate of transmission" | C="Best guess. See "Does ART reduce the risk of HIV transmission?" section of GiveWell report; 75% chosen as a compromise between single RCT and multiple cohort studies, adjusted downwards to account for not all infections being sexually transmitted"
    D:F  entered values: D=0.96, E=0.75, F=0.42  fmt 0%
[18] B="Additional cases of HIV averted by treating one person with ART" | C="See Prevention model on "Prevention" sheet here: https://docs.google.com/spreadsheets/d/1O2P9rTHGJU57mAXWD8ncEa7zDRAY7fK0n3Z0quHQxqk/edit#gid=1570236816"
    E,G  entered values: E=0.13, G=0.13
[19] A="Total benefits"
[20] B="Value of a malaria death prevented for an individual 5 or older relative to that of a child younger than 5 (median parameter)"
    C  =HYPERLINK("http://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/cost-effectiveness-models","GiveWell cost-effectiveness analyses November 2016")   <- as written in C20  (pattern 1 of 2 in this row)
        values: C=GiveWell cost-effectiveness analyses Nov…
    E  entered values: E=4
    G  ='Moral weights'!B28   <- as written in G20  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=0.8150588148
    D,F  EMPTY (no value, no formula)
[21] B="Value of extending an HIV patient's life for 18 years relative to preventing an adult malaria death" | C="best guess"
    D,F  entered values: D=0.5, F=0.75
    E  =AVERAGE(D21,F21)   <- as written in E21
        values: E=0.625
[22] B="Value of extending an HIV patient's life for 18 years relative to preventing a child malaria death" | C="calc"
    E  =E21*E20   <- as written in E22  (pattern 1 of 2 in this row)
        values: E=2.5
    G  =F21*G20   <- as written in G22  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.6112941111
[24] B="Proportion of eligible people in SSA receiving ART" | C="GiveWell VMMV cost-effectiveness model: "VMMC Extraction""
    E  entered values: E=0.6952  fmt 0.00%
    G  entered values: G=0.6952
[25] B="Value of averting a case of HIV relative to preventing a child malaria death" | C="calc; assumes only benefit is to those who would not have received ART"
    E,G  =E22*(1-E24)   <- as written in E25  fmt 0.00
        values: E=0.762, G=0.1863224451
[26] B="Benefits from reduced transmission (relative to preventing child malaria deaths)"
    E,G  =E25*E18   <- as written in E26  fmt 0.00
        values: E=0.09906, G=0.02422191786
[27] A="Costs"
[28] B="Annual per person cost of delivering anti-retroviral therapy" | C=""In 2014, treatment costs for the national ART program were estimated at US$480 per person.[14] This cost is expected to rise to US$600 per person by 2030" Million Saved; "The Masa program costs $357 per patient for the government in 2011 [40]." Mirelman, Glassman, Temin 2016". We chose the 2014 estimate because it was more recent"
    D:F  entered values: D=357, E=480, F=480
    G  =E28   <- as written in G28
        values: G=480
[29] B="Proportion of patients who adhere to ART" | C="“Our pooled analysis of African studies (12 116 patients total) indicated a pooled estimate of 77% (95% confidence interval, 68%-85%; I2, 98.4%).” Mills 2006, P 679"
    E,G  entered values: E=0.77, G=0.77  fmt 0.00%
[30] B="Annual per person cost after accounting for imperfect adherence" | C="calc"
    E,G  =E28/E29   <- as written in E30  fmt 0
        values: E=623.3766234, G=623.3766234
[31] B="Cost of lifetime of ART" | C="calc"
    E,G  =E30*E5   <- as written in E31  fmt 0
        values: E=16818.0085, G=16818.0085
[32] B="Discounted cost of lifetime of ART (use this)"
    E,G  =PV(E2,E5,-E30)   <- as written in E32  fmt 0
        values: E=12126.7342, G=12126.7342
[33] A="Cost-effectiveness"
[34] B="$/DALY" | C="calc"
    E,G  =E32/E15   <- as written in E34  fmt 0
        values: E=614.7422241, G=614.7422241
[36] B="Cost per under-5 life saved equivalent" | C="calc"
    E,G  =E32/(E22+E26)   <- as written in E36  fmt 0
        values: E=4665.81541, G=19081.71257
[37] B="GiveDirectly cost per under-5 life saved equivalent (median parameters)"
    C  =HYPERLINK("http://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/cost-effectiveness-models","GiveWell cost-effectiveness analyses November 2016")   <- as written in C37
        values: C=GiveWell cost-effectiveness analyses Nov…
    E,G  entered values: E=7702, G=7702
    D,F  EMPTY (no value, no formula)
[38] B="Multiple versus cash" | C="calc"
    E,G  =E37/E36   <- as written in E38  fmt 0.0
        values: E=1.650729684, G=0.403632534
[39] A="Sources"
[41]
    B  =HYPERLINK("http://journals.lww.com/aidsonline/Fulltext/2007/11006/HIV_1_disease_progression_and_mortality_before_the.4.aspx","van der Paal 2007")   <- as written in B41
        values: B=van der Paal 2007
[42]
    B  =HYPERLINK("http://annals.org/aim/article/747069/life-expectancy-persons-receiving-combination-antiretroviral-therapy-low-income-countries","Mills et al 2011")   <- as written in B42
        values: B=Mills et al 2011
[43]
    B  =HYPERLINK("http://www.thelancet.com/journals/langlo/article/PIIS2214-109X(15)00069-8/abstract","Salomon et al 2015")   <- as written in B43
        values: B=Salomon et al 2015
[44]
    B  =HYPERLINK("https://www.cgdev.org/publication/estimating-avertable-disease-burden-and-cost-effectiveness-millions-saved-third-edition","Mirelman, Glassman, Temin 2016")   <- as written in B44
        values: B=Mirelman, Glassman, Temin 2016
[45]
    B  =HYPERLINK("http://millionssaved.cgdev.org/case-studies/botswanas-mass-antiretroviral-therapy-program","Millions Saved")   <- as written in B45
        values: B=Millions Saved
[47]
    A  ="Recreating Mirelman, Glassman, Temin 2016"   <- as written in A47
        values: A=Recreating Mirelman, Glassman, Temin 201…
[48] B="Deaths averted"
    E  entered values: E=143637
[49] B="Cost (USD)"
    E  entered values: E=813000000
[50] B="Cost per life saved equivalent"
    E  =E49/E48   <- as written in E50  fmt 0
        values: E=5660.101506
[52] B="Cost per under-5 life saved equivalent"
    E  =E50/E22   <- as written in E52
        values: E=2264.040602
[53] B="Multiple versus cash"
    E  =E37/E52   <- as written in E53  fmt 0.0
        values: E=3.401882454
[58] B="For sources for these calculations, see "Sheet2" here: https://docs.google.com/spreadsheets/d/1O2P9rTHGJU57mAXWD8ncEa7zDRAY7fK0n3Z0quHQxqk/edit#gid=791744129"
[59] B="Age" | C="N" | D="Life expectancy" | E="General life expectancy"
[60] B="14-19"
    C:E  entered values: C=333, D=26.2, E=45.9
[61] B="20-24"
    C:E  entered values: C=866, D=26.7, E=41.6
[62] B="25-29"
    C:E  entered values: C=2620, D=28.1, E=37.4
[63] B="30-34"
    C:E  entered values: C=4801, D=28.2, E=33.5
[64] B="35-39"
    C:E  entered values: C=4973, D=27.9, E=30.1
[65] B="40-44"
    C:E  entered values: C=3944, D=26.9, E=27.1
[66] B="45-49"
    C:E  entered values: C=2348, D=25.4, E=24.3
[67] B="50-54"
    C:E  entered values: C=1271, D=24, E=21.3
[68] B=">55"
    C:E  entered values: C=1159, D=22.6, E=10
[70] B="Weighted average"
    D:E  entered values: D=26.97888864, E=29.68497423
```
