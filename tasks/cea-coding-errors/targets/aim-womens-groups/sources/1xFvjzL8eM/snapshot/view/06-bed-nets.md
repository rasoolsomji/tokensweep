# Bed Nets

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Bednets Sheet" | B="Ajeya" | C="Andrew" | D="Chelsea" | E="Chris" | F="Elie" | G="Isabel" | H="Josh" | I="Natalie" | J="Rebecca" | K="Sophie" | L="Holden" | M="Tim" | N="Anyone"
[2] A="Mortality effect of net distributions"
[3] A="Deaths averted per protected child under 5 according to Lengeler 2004's Summary Effect" [note]
    B,H:N  entered values: B=0.00553, H=0.00553, I=0.00553, J=0.00553, K=0.00553, L=0.00553, M=0.00553, N=0.00553  fmt #,##0.00000
    C:G  =5.53/1000   <- as written in C3  fmt #,##0.00000
        values: C=0.00553, D=0.00553, E=0.00553, F=0.00553, G=0.00553
[4] A="Under 5 all mortality rate 1995 in the countries where RCT studies were done - Burkina Faso, Gambia, Ghana, and Kenya (per 1000)" [note]
    B:N  entered values: B=123.565, C=123.565, D=123.565, E=123.565, F=123.565, G=123.565, H=123.565, I=123.565, J=123.565, K=123.565, L=123.565, M=123.565, N=123.565
[5] A="Under 5 all mortality rate 2015 (per 1000)" [note]
    B:N  entered values: B=63.2938, C=63.2938, D=63.2938, E=63.2938, F=63.2938, G=63.2938, H=63.2938, I=63.2938, J=63.2938, K=63.2938, L=63.2938, M=63.2938, N=63.2938  fmt #,##0
[6] A="Ratio of mortality rate in 2015 compared to 1995"
    B:N  =B5/B4   <- as written in B6  fmt 0%
        values: B=0.5122308097, C=0.5122308097, D=0.5122308097, E=0.5122308097, F=0.5122308097, G=0.5122308097, H=0.5122308097, I=0.5122308097, J=0.5122308097, K=0.5122308097, L=0.5122308097, M=0.5122308097, N=0.5122308097
[7] A="Under 5 all mortality rate 2004 (per 1000)" [note]
    B:N  entered values: B=113.4793, C=113, D=113, E=113.4793, F=113.4793, G=113.4793, H=113.4793, I=113.4793, J=113.4793, K=113.4793, L=113.4793, M=113.4793, N=113.4793  fmt #,##0
[8] A="Ratio of mortality rate in 2004 compared to 1995"
    B:N  =B7/B4   <- as written in B8  fmt 0%
        values: B=0.9183773722, C=0.9144984421, D=0.9144984421, E=0.9183773722, F=0.9183773722, G=0.9183773722, H=0.9183773722, I=0.9183773722, J=0.9183773722, K=0.9183773722, L=0.9183773722, M=0.9183773722, N=0.9183773722
[9] A="Percent of mortality decline between 2004 and 2015 attributable to ITNs"
    B:N  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25  fmt 0%
[10] A="Adjustment for ratio of current child mortality to historical child mortality when RCTs were conducted" [note]
    B:N  =B6+(B8-B6)*B9   <- as written in B10  fmt 0%
        values: B=0.6137674503, C=0.6127977178, D=0.6127977178, E=0.6137674503, F=0.6137674503, G=0.6137674503, H=0.6137674503, I=0.6137674503, J=0.6137674503, K=0.6137674503, L=0.6137674503, M=0.6137674503, N=0.6137674503
[11] A="Efficacy reduction due to insecticide resistance" [note]
    B:N  entered values: B=0.2588, C=0.26, D=0.26, E=0.2588, F=0.2588, G=0.2588, H=0.2588, I=0.2588, J=0.2588, K=0.2588, L=0.2588, M=0.2588, N=0.2588  fmt 0%
[12] A="Percent of country population with IRS coverage (Current inputs based on 2015 Malaria Atlas Project estimates)" [note]
    B:N  entered values: B=0.0826, C=0.0826, D=0.0826, E=0.0826, F=0.0826, G=0.0826, H=0.0826, I=0.0826, J=0.0826, K=0.0826, L=0.0826, M=0.0826, N=0.0826  fmt 0.00%
[13] A="Reduction in ITN efficacy when ITNs are used in conjunction with IRS" [note]
    B:N  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5  fmt 0%
[14] A="Efficacy reduction attributable to IRS"
    B:N  =B12*B13   <- as written in B14  fmt 0.0%
        values: B=0.0413, C=0.0413, D=0.0413, E=0.0413, F=0.0413, G=0.0413, H=0.0413, I=0.0413, J=0.0413, K=0.0413, L=0.0413, M=0.0413, N=0.0413
[15] A="Adjustment for differences in malaria burdens between geographic areas" [note]
    B:N  entered values: B=0.8559, C=0.86, D=0.86, E=0.8559, F=0.8559, G=0.8559, H=0.8559, I=0.8559, J=0.8559, K=0.8559, L=0.8559, M=0.8559, N=0.8559  fmt 0%
[16] A="Deaths averted per protected child under 5 – adjusted for today's lower rates of child mortality, insecticide resistance, and IRS"
    B:N  =B3*B10*B15*(1-B11)*(1-B14)   <- as written in B16  fmt #,##0.00000
        values: B=0.002064287338, C=0.002067545943, D=0.002067545943, E=0.002064287338, F=0.002064287338, G=0.002064287338, H=0.002064287338, I=0.002064287338, J=0.002064287338, K=0.002064287338, L=0.002064287338, M=0.002064287338, N=0.002064287338
[17] A="Replicability adjustment - ITNs" [note]
    B:N  =index(Parameters!$A$1:$AAS$87,match($A17,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B17  fmt 0%
        values: B=0.9, C=0.95, D=0.95, E=0.7, F=0.95, G=1, H=0.9, I=0.95, J=0.85, K=0.8666666667, L=0.85, M=0.95, N=
[18] A="Adjustment for net use in AMF distributions relative to net use in Lengeler" [note]
    B:N  entered values: B=0.8007, C=0.8, D=0.8, E=0.8007, F=0.8007, G=0.8007, H=0.8007, I=0.8007, J=0.8007, K=0.8007, L=0.8007, M=0.8007, N=0.8007  fmt 0%
[19] A="External validity adjustment for declines in malaria mortality (to make ITN model consistent with SMC model) — Autocalculated"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A19,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B19  fmt 0%
        values: B=0.8269230769, C=1, D=0.7692307692, E=0.7692307692, F=0.7692307692, G=0.7692307692, H=0.7692307692, I=0.7692307692, J=0.7692307692, K=0.7692307692, L=1, M=0.7692307692, N=
[20] A="Effective deaths averted per under 5 person-year in community-wide distributions"
    B:N  =B16*B17*B18*B19   <- as written in B20  fmt 0.00000
        values: B=0.001230120337, C=0.001571334917, D=0.001208719167, E=0.0008900095461, F=0.001207870098, G=0.001271442209, H=0.001144297988, I=0.001207870098, J=0.001080725877, K=0.001101916581, L=0.001404943641, M=0.001207870098, N=0
[22] A="Adjustments for estimating marginal impact of AMF distributions"
[23] A="ITN alternative funders adjustment"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A23,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B23  fmt 0%
        values: B=0.78, C=0.78, D=0.78, E=0.6, F=0.78, G=0.78, H=0.78, I=0.78, J=0.78, K=0.78, L=0.78, M=0.75, N=
[24] A="Percent of all individuals owning nets (in absence of a distribution)" [note]
    B:N  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3  fmt 0%
[25] A="Proportion of "extra" nets distributed that are eventually used" [note]
    B:N  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5  fmt 0%
[26] A="Adjustment for unused nets"
    B:N  =(1-B25*B24)   <- as written in B26  fmt 0%
        values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85
[27] A="Adjustment for unused nets and alternate funders"
    B:N  =B23*B26   <- as written in B27  fmt 0%
        values: B=0.663, C=0.663, D=0.663, E=0.51, F=0.663, G=0.663, H=0.663, I=0.663, J=0.663, K=0.663, L=0.663, M=0.6375, N=0
[29] A="Cost per year of protection"
[30] A="Arbitrary donation size"
    B:N  entered values: B=1000000, C=1000000, D=1000000, E=1000000, F=1000000, G=1000000, H=1000000, I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000  fmt "$"#,##0
[31] A="Pre-distribution wastage" [note]
    B:N  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05  fmt 0%
[32] A="Donation size after costs from pre-distribution wastage"
    B:N  =B30*(1-B31)   <- as written in B32  fmt "$"#,##0
        values: B=950000, C=950000, D=950000, E=950000, F=950000, G=950000, H=950000, I=950000, J=950000, K=950000, L=950000, M=950000, N=950000
[33] A="Cost per LLIN" [note]
    B:N  entered values: B=4.85, C=4.85, D=4.85, E=4.85, F=4.85, G=4.85, H=4.85, I=4.85, J=4.85, K=4.85, L=4.85, M=4.85, N=4.85  fmt "$"#,##0.00
[34] A="Number of LLINs distributed per person in the community" [note]
    B:N  =1/1.8   <- as written in B34  fmt 0.00
        values: B=0.5555555556, C=0.5555555556, D=0.5555555556, E=0.5555555556, F=0.5555555556, G=0.5555555556, H=0.5555555556, I=0.5555555556, J=0.5555555556, K=0.5555555556, L=0.5555555556, M=0.5555555556, N=0.5555555556
[35] A="Cost per person covered in a universal distribution"
    B:N  =B33*B34   <- as written in B35  fmt "$"#,##0.00
        values: B=2.694444444, C=2.694444444, D=2.694444444, E=2.694444444, F=2.694444444, G=2.694444444, H=2.694444444, I=2.694444444, J=2.694444444, K=2.694444444, L=2.694444444, M=2.694444444, N=2.694444444
[36] A="Number of people covered"
    B:N  =B32/B35   <- as written in B36  fmt #,##0
        values: B=352577.3196, C=352577.3196, D=352577.3196, E=352577.3196, F=352577.3196, G=352577.3196, H=352577.3196, I=352577.3196, J=352577.3196, K=352577.3196, L=352577.3196, M=352577.3196, N=352577.3196
[37] A="Percent of population under 5 (used for mortality effects and development effects)" [note]
    B:N  entered values: B=0.1740241, C=0.1740241, D=0.1740241, E=0.1740241, F=0.1740241, G=0.1740241, H=0.1740241, I=0.1740241, J=0.1740241, K=0.1740241, L=0.1740241, M=0.1740241, N=0.1740241  fmt 0%
[38] A="Percent of population ages 5-14" [note]
    B:N  entered values: B=0.30426622, C=0.30426622, D=0.30426622, E=0.30426622, F=0.30426622, G=0.30426622, H=0.30426622, I=0.30426622, J=0.30426622, K=0.30426622, L=0.30426622, M=0.30426622, N=0.30426622  fmt 0%
[39] A="Under 5's covered"
    B:N  =B36*B37   <- as written in B39  fmt #,##0
        values: B=61356.95072, C=61356.95072, D=61356.95072, E=61356.95072, F=61356.95072, G=61356.95072, H=61356.95072, I=61356.95072, J=61356.95072, K=61356.95072, L=61356.95072, M=61356.95072, N=61356.95072
[40] A="Children 5-14 covered"
    B:N  =B36*B38   <- as written in B40  fmt #,##0
        values: B=107277.3683, C=107277.3683, D=107277.3683, E=107277.3683, F=107277.3683, G=107277.3683, H=107277.3683, I=107277.3683, J=107277.3683, K=107277.3683, L=107277.3683, M=107277.3683, N=107277.3683
[41] A="Lifespan of an LLIN"
    B,H:N  entered values: B=2.22, H=2.22, I=2.22, J=2.22, K=2.22, L=2.22, M=2.22, N=2.22
    C:G  =2.22   <- as written in C41
        values: C=2.22, D=2.22, E=2.22, F=2.22, G=2.22
[42] A="Person-years of coverage for under 5's"
    B:N  =B39*B41   <- as written in B42  fmt #,##0
        values: B=136212.4306, C=136212.4306, D=136212.4306, E=136212.4306, F=136212.4306, G=136212.4306, H=136212.4306, I=136212.4306, J=136212.4306, K=136212.4306, L=136212.4306, M=136212.4306, N=136212.4306
[43] A="Person-years of coverage for ages 5-14"
    B:N  =B40*B41   <- as written in B43  fmt #,##0
        values: B=238155.7576, C=238155.7576, D=238155.7576, E=238155.7576, F=238155.7576, G=238155.7576, H=238155.7576, I=238155.7576, J=238155.7576, K=238155.7576, L=238155.7576, M=238155.7576, N=238155.7576
[44] A="Person years of protection for under 14's"
    B:N  =B43+B42   <- as written in B44  fmt #,##0
        values: B=374368.1882, C=374368.1882, D=374368.1882, E=374368.1882, F=374368.1882, G=374368.1882, H=374368.1882, I=374368.1882, J=374368.1882, K=374368.1882, L=374368.1882, M=374368.1882, N=374368.1882
[45] A="Cost per person year of protection for under 14's"
    B:N  =B30/B44   <- as written in B45  fmt "$"#,##0.00
        values: B=2.671167133, C=2.671167133, D=2.671167133, E=2.671167133, F=2.671167133, G=2.671167133, H=2.671167133, I=2.671167133, J=2.671167133, K=2.671167133, L=2.671167133, M=2.671167133, N=2.671167133
[46] A="Cost per person-year of protection, adjusted for insecticide resistance: under-14's"
    B:N  =B45/(1-B11)   <- as written in B46  fmt "$"#,##0.00
        values: B=3.603841248, C=3.609685315, D=3.609685315, E=3.603841248, F=3.603841248, G=3.603841248, H=3.603841248, I=3.603841248, J=3.603841248, K=3.603841248, L=3.603841248, M=3.603841248, N=3.603841248
[48] A="Lives saved"
[49] A="Total under-5 lives saved by AMF nets and pre-existing nets"
    B:N  =B42*B20   <- as written in B49  fmt #,##0
        values: B=167.557681, C=214.0353483, D=164.6425756, E=121.2303635, F=164.5269219, G=173.1862336, H=155.8676103, I=164.5269219, J=147.2082986, K=150.0947358, L=191.3707882, M=164.5269219, N=0
[50] A="Cost per under-5 death averted (before adjusting for alternate funders and pre-existing nets)"
    B:N  =B30/B49   <- as written in B50  fmt "$"#,##0
        values: B=5968.094055, C=4672.125459, D=6073.763097, E=8248.758568, F=6078.032629, G=5774.130998, H=6415.701109, I=6078.032629, J=6793.095292, K=6662.458844, L=5225.457917, M=6078.032629, N=#DIV/0!
[51] A="Under-5 lives saved on the margin"
    B:N  =B49*B27   <- as written in B51  fmt #,##0
        values: B=111.0907425, C=141.9054359, D=109.1580276, E=61.82748541, F=109.0813493, G=114.8224729, H=103.3402256, I=109.0813493, J=97.59910196, K=99.51280984, L=126.8788325, M=104.8859127, N=0
[52] A="Marginal cost per under-5 death averted"
    B:N  =B30/B51   <- as written in B52  fmt "$"#,##0
        values: B=9001.650158, C=7046.946394, D=9161.030312, E=16174.03641, F=9167.470029, G=8709.096528, H=9676.77392, I=9167.470029, J=10245.99592, K=10048.95753, L=7881.535319, M=9534.16883, N=#DIV/0!
[54] A="Value assigned to averting the death of an individual under 5 — AMF"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A54,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY1,0))   <- as written in B54  fmt #,##0
        values: B=36.52783105, C=36.52783105, D=36.52783105, E=36.52783105, F=36.52783105, G=36.52783105, H=36.52783105, I=36.52783105, J=36.52783105, K=36.52783105, L=36.52783105, M=36.52783105, N=
[55] A="Units of value from under 5 deaths averted for each dollar donated"
    B:N  =B54/B52   <- as written in B55  fmt #,##0.0000
        values: B=0.004057903875, C=0.00518349779, D=0.003987305992, E=0.002258423941, F=0.003984505097, G=0.004194215891, H=0.003774794302, I=0.003984505097, J=0.003565083507, K=0.003634987106, L=0.00463460856, M=0.003831254901, N=#DIV/0!
[57] A="Ratio of 5 and over malaria deaths to under-5 malaria deaths" [note]
    B:N  entered values: B=0.493, C=0.49, D=0.49, E=0.493, F=0.493, G=0.493, H=0.493, I=0.493, J=0.493, K=0.493, L=0.493, M=0.493, N=0.493  fmt #,##0.00
[58] A="Relative efficacy of ITNs for reducing mortality of individuals age 5 and older" [note]
    B:N  =index(Parameters!$A$1:$AAS$87,match($A58,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B58  fmt 0%
        values: B=0.5, C=0.4, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.6, J=0.25, K=0.05, L=0.25, M=0.5, N=
[59] A="Effective reduction in adult mortality relative to the reduction in child mortality"
    B:N  =B57*B58   <- as written in B59  fmt 0%
        values: B=0.2465, C=0.196, D=0.245, E=0.2465, F=0.2465, G=0.2465, H=0.2465, I=0.2958, J=0.12325, K=0.02465, L=0.12325, M=0.2465, N=0
[60] A="Marginal cost per 5 and over death averted"
    B:N  =B52/B59   <- as written in B60  fmt "$"#,##0
        values: B=36517.85054, C=35953.80813, D=37391.96046, E=65614.75217, F=37190.54779, G=35331.0204, H=39256.68933, I=30992.12315, J=83131.8127, K=407665.62, L=63947.54823, M=38678.1697, N=#DIV/0!
[61] A="Value assigned to averting the death of an individual 5 or older — AMF"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A61,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY1,0))   <- as written in B61  fmt #,##0
        values: B=29.77233069, C=29.77233069, D=29.77233069, E=29.77233069, F=29.77233069, G=29.77233069, H=29.77233069, I=29.77233069, J=29.77233069, K=29.77233069, L=29.77233069, M=29.77233069, N=
[62] A="Units of value from 5 and over deaths averted per dollar donated"
    B:N  =B61/B60   <- as written in B62  fmt #,##0.0000
        values: B=0.0008152815745, C=0.0008280716907, D=0.0007962227795, E=0.000453744466, F=0.0008005348794, G=0.0008426682941, H=0.0007584014647, I=0.0009606418552, J=0.000358134025, K=7.303125215e-05, L=0.0004655742325, M=0.0007697450763, N=#DIV/0!
[64] A="Development benefits"
[65] A="Value of development benefits from a year of ITN coverage relative to a year of deworming in Baird"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A65,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B65  fmt 0%
        values: B=0.05, C=0.2, D=0.5, E=0.05, F=0.2, G=0.1, H=0.06666666667, I=0.2, J=0.05, K=0.05, L=0.5, M=0.05, N=
[66] A="Adjusted long term benefits per year of deworming in terms of ln(consumption) — before adjusting for alternate funders"
    B:N  =index(Deworming!$A$1:$ZW$108,match($A66,Deworming!$A$1:$A$108,0),match(B$1,Deworming!$A$1:$ZW$1,0))   <- as written in B66  fmt #,##0.00
        values: B=0.1692660903, C=0.08715736819, D=0.159711807, E=0.1805443079, F=0.1552399765, G=0.2423264081, H=0.08824370188, I=0.1081752851, J=0.08307267381, K=0.01853213175, L=0.2081423205, M=0.2026798695, N=#DIV/0!
[67] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A67,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY1,0))   <- as written in B67  fmt #,##0.0
        values: B=0.5770780164, C=0.5770780164, D=0.5770780164, E=0.5770780164, F=0.5770780164, G=0.5770780164, H=0.5770780164, I=0.5770780164, J=0.5770780164, K=0.5770780164, L=0.5770780164, M=0.5770780164, N=
[68] A="Units of value from developmental benefits per dollar donated"
    B:N  =(B65*B66*B67*B27)/B46   <- as written in B68  fmt #,##0.0000
        values: B=0.0008985088815, C=0.001847620701, D=0.008464196631, E=0.0007372127874, F=0.003296218336, G=0.00257266449, H=0.0006245610071, I=0.002296891345, J=0.0004409715797, K=9.837342458e-05, L=0.01104874126, M=0.001034498078, N=#DIV/0!
[70] A="Overall benefits"
[71] A="Total units of value per $10,000 donated"
    B:N  =iferror(if((B68+B62+B55)>0,(B68+B62+B55)*10000, "n/a"),"n/a")   <- as written in B71  fmt #,##0.00
        values: B=57.71694331, C=78.59190181, D=132.477254, E=34.49381195, F=80.81258312, G=76.09548675, H=51.57756774, I=72.42038297, J=43.64189112, K=38.06391782, L=161.4892405, M=56.35498054, N=n/a
[73] A="Outcome metric (select below)"
[74] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:N  =iferror((index('Moral weights'!$A$1:$ZY$88,match(CONCATENATE("Value assigned to ",mid($A74, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY$1,0))/B71)*10000," ")   <- as written in B74  fmt "$"#,##0
        values: B=6328.788214, C=4647.785613, D=2757.290776, E=10589.67652, F=4520.067253, G=4800.262488, H=7082.115861, I=5043.860521, J=8369.901055, K=9596.445438, L=2261.9359, M=6481.739626, N=
[76] A="Contribution of each outcome to overall cost-effectiveness"
[77] A="Percent of bed nets' cost-effectiveness coming from development effects"
    B:N  =iferror(B68/(B62+B55+B68)," ")   <- as written in B77  fmt 0%
        values: B=0.1556750635, C=0.2350904684, D=0.6389169743, E=0.2137232001, F=0.4078842933, G=0.3380837156, H=0.1210915975, I=0.3171608946, J=0.1010431877, K=0.025844272, L=0.6841781672, M=0.1835681722, N=
[78] A="Percent of bed nets' cost-effectiveness coming from age 5 and over mortality reduction"
    B:N  =iferror(B62/(B68+B62+B55)," ")   <- as written in B78  fmt 0%
        values: B=0.1412551545, C=0.105363488, D=0.06010260293, E=0.1315437293, F=0.09906067205, G=0.110738275, H=0.1470409517, I=0.1326479944, J=0.08206198581, K=0.01918647799, L=0.02883004657, M=0.1365886509, N=
[79] A="Percent of bed nets' cost-effectiveness coming from under 5 mortality reduction"
    B:N  =iferror(B55/(B68+B62+B55)," ")   <- as written in B79  fmt 0%
        values: B=0.703069782, C=0.6595460436, D=0.3009804227, E=0.6547330706, F=0.4930550346, G=0.5511780094, H=0.7318674508, I=0.550191111, J=0.8168948265, K=0.95496925, L=0.2869917863, M=0.6798431769, N=
[81] A="Intuition check"
[82] A="Aggregate adjustment to Lengeler 2004 summary effect"
    B:N  =if(B20/B3>0, B20/B3, "")   <- as written in B82  fmt 0%
        values: B=0.2224449072, C=0.2841473629, D=0.2185748945, E=0.1609420517, F=0.2184213559, G=0.2299172168, H=0.2069254951, I=0.2184213559, J=0.1954296343, K=0.1992615879, L=0.2540585245, M=0.2184213559, N=
```
