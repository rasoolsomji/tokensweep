# Deworming

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming Sheet" | B="Ajeya" | C="Andrew" | D="Chelsea" | E="Chris" | F="Elie" | G="Isabel" | H="Josh" | I="Natalie" | J="Rebecca" | K="Sophie" | L="Holden" | M="Tim" | N="Anyone"
[2] A="Long-term income effects"
[3] A="Treatment effect of deworming on ln(consumption)"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A3,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B3  fmt #,##0.000
        values: B=0.13989, C=0.139, D=0.139, E=0.139, F=0.13989, G=0.139, H=0.14, I=0.139, J=0.139, K=0.13989, L=0.14, M=0.139, N=
[4] A="Discount rate"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A4,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B4  fmt 0.0%
        values: B=0.015, C=0.03, D=0.02, E=0.015, F=0.03, G=0.02, H=0.03, I=0.03, J=0.02, K=0.05, L=0.03, M=0.015, N=
[5] A="Average number of years between deworming and the beginning of long term benefits"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A5,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B5  fmt #,##0
        values: B=8, C=8, D=5, E=8, F=8, G=5, H=7.5, I=8, J=8, K=5, L=5, M=5, N=
[6] A="Benefit on one year's income (discounted back because of delay between deworming and working for income)" [note]
    B:N  =B3/(1+B4)^B5   <- as written in B6  fmt 0.000
        values: B=0.1241819091, C=0.1097278836, D=0.1258965826, E=0.1233918462, F=0.1104304578, G=0.1258965826, H=0.1121628021, I=0.1097278836, J=0.1186351616, K=0.1096074754, L=0.1207652298, M=0.1290281852, N=0
[7] A="Duration of long term benefits of deworming (in years)"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A7,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B7  fmt #,##0
        values: B=25, C=25, D=40, E=45, F=40, G=30, H=30, I=40, J=40, K=30, L=20, M=25, N=
[8] A="Present value of lifetime benefits from a year of deworming (in terms of ln(income))" [note]
    B:N  =pv(B4,B7,-B6,,1)   <- as written in B8  fmt 0.000
        values: B=2.611595888, C=1.968029078, D=3.512840578, E=4.076943377, F=2.629152096, G=2.87602996, H=2.264393636, I=2.612425058, J=3.310228134, K=1.769182326, L=1.850582121, M=2.713515039, N=0
[9] A="Multiplier for resource sharing within households"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A9,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B9  fmt #,##0.0
        values: B=2.2, C=2, D=2.2, E=2, F=2, G=2.2, H=2.2, I=2.2, J=1.7, K=2.1686825, L=2, M=2.2, N=
[10] A="Adjustment for El Niño"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A10,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B10  fmt 0%
        values: B=0.71, C=0.7115384615, D=0.7115, E=0.7115, F=0.7115, G=0.71, H=0.7115, I=0.7115384615, J=0.7115384615, K=0.711525641, L=0.5421245421, M=0.7115, N=
[11] A="Adjustment for years of treatment in Baird et al. vs. years of treatment in charities' programs"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A11,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B11  fmt 0%
        values: B=0.5, C=0.5, D=0.7, E=0.75, F=0.5, G=0.65, H=0.5, I=0.5, J=0.5, K=0.409, L=0.5, M=0.5, N=
[12] A="Proportion of dewormed children that benefited from long-term gains in Baird et al."
    B:N  =index(Parameters!$A$1:$AAS$87,match($A12,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B12  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=0.75, J=1, K=1, L=1, M=1, N=
[13] A="Replicability adjustment for deworming"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A13,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B13  fmt 0%
        values: B=0.2, C=0.15, D=0.1, E=0.1, F=0.2, G=0.2, H=0.12, I=0.17, J=0.1, K=0.04, L=0.5, M=0.23, N=
[14] A="Additional years of treatment assigned to Baird's treatment group"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A14,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B14  fmt #,##0.00
        values: B=2.41, C=2.41, D=2.41, E=2.41, F=2.41, G=2.41, H=2.41, I=2.41, J=2.41, K=2.41, L=2.41, M=2.41, N=
[15] A="Deworming alternate funders adjustment"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A15,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B15  fmt 0%
        values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.8913, N=
[16] A="Adjusted long term benefits per year of deworming in terms of ln(consumption) — before adjusting for alternate funders" [note]
    B:N  =B8*B9*B10*B11*B12*B13/B14   <- as written in B16  fmt #,##0.00
        values: B=0.1692660903, C=0.08715736819, D=0.159711807, E=0.1805443079, F=0.1552399765, G=0.2423264081, H=0.08824370188, I=0.1081752851, J=0.08307267381, K=0.01853213175, L=0.2081423205, M=0.2026798695, N=#DIV/0!
[17] A="Adjusted long term benefits per year of deworming in terms of ln(consumption)"
    B:N  =B15*B8*B9*B10*B11*B12*B13/B14   <- as written in B17  fmt #,##0.00
        values: B=0.1608027858, C=0.08279949978, D=0.1517262167, E=0.1715170925, F=0.1474779777, G=0.2302100877, H=0.08383151679, I=0.1027665209, J=0.07891904012, K=0.01760552516, L=0.1977352045, M=0.1806485677, N=#DIV/0!
[19] A="Short-term health effects"
[20] A="Value assigned to short-term health benefits from one year of deworming"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A20,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY1,0))   <- as written in B20  fmt #,##0.0000
        values: B=0.001826885, C=0.001826885, D=0.001826885, E=0.001826885, F=0.001826885, G=0.001826885, H=0.001826885, I=0.001826885, J=0.001826885, K=0.001826885, L=0.001826885, M=0.001826885, N=
[21] A="Deworming alternate funders adjustment"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A21,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B21  fmt 0%
        values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.8913, N=
[22] A="Short-term health benefits after adjusting for alternate funders"
    B:N  =B20*B21   <- as written in B22  fmt 0.0000
        values: B=0.00173554075, C=0.00173554075, D=0.00173554075, E=0.00173554075, F=0.00173554075, G=0.00173554075, H=0.00173554075, I=0.00173554075, J=0.00173554075, K=0.00173554075, L=0.00173554075, M=0.001628302601, N=0
[24] A="Deworm the World - charity specific"
[25] A="Proportion of deworming going to children - DtW"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A25,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B25  fmt 0%
        values: B=1, C=1, D=1, E=0.9, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=
[26] A="Worm intensity adjustment - DtW"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A26,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B26  fmt 0%
        values: B=0.153827555, C=0.17, D=0.12, E=0.1235408526, F=0.1235408526, G=0.2145, H=0.17, I=0.17, J=0.09, K=0.17, L=0.09, M=0.1, N=
[27] A="Adjustment for benefit varying by treatment frequency - DtW"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A27,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B27  fmt 0%
        values: B=0.81, C=0.81, D=0.77, E=0.9, F=1, G=0.81, H=1, I=1, J=1, K=0.8733333333, L=0.81, M=1, N=
[28] A="Units of value of short-term health benefits from a year of deworming — DtW"
    B:N  =B22*B26*B27   <- as written in B28  fmt #,##0.0000
        values: B=0.000216248932, C=0.0002389839613, D=0.0001603639653, E=0.0001929691656, F=0.000214410184, G=0.0003015415276, H=0.0002950419275, I=0.0002950419275, J=0.0001561986675, K=0.00025766995, L=0.0001265209207, M=0.0001628302601, N=0
[29] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B:N  =B27*B17*B25*B26   <- as written in B29  fmt 0.00000
        values: B=0.0200360785, C=0.01140149112, D=0.01401950242, E=0.01716338795, F=0.0182195551, G=0.03999785169, H=0.01425135785, I=0.01747030855, J=0.007102713611, K=0.002613833636, L=0.01441489641, M=0.01806485677, N=#DIV/0!
[30] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A30,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY1,0))   <- as written in B30  fmt #,##0.0
        values: B=0.5770780164, C=0.5770780164, D=0.5770780164, E=0.5770780164, F=0.5770780164, G=0.5770780164, H=0.5770780164, I=0.5770780164, J=0.5770780164, K=0.5770780164, L=0.5770780164, M=0.5770780164, N=
[31] A="Units of value from each year of deworming — DtW"
    B:N  =(B29*B30)+B28   <- as written in B31  fmt 0.0000
        values: B=0.01177862937, C=0.00681853384, D=0.008250710613, E=0.01009758304, F=0.0107285149, G=0.02338342244, H=0.008519187248, I=0.01037677293, J=0.004255018549, K=0.00176605588, L=0.008445040745, M=0.01058766197, N=#DIV/0!
[32] A="Leverage (dollars of impact per dollar spent) - DtW"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A32,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B32  fmt 0%
        values: B=1, C=1, D=1, E=1.17, F=1, G=1.17, H=1, I=1.1, J=1, K=1, L=1, M=1.17, N=
[33] A="Cost per person dewormed (per year) - DtW"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A33,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B33  fmt "$"#,##0.00
        values: B=0.65, C=0.5, D=0.53, E=0.5, F=0.5, G=0.65, H=0.67, I=0.5, J=0.65, K=0.5, L=0.8, M=0.525, N=
[34] A="Units of value for each dollar donated — DtW"
    B:N  =(B31*B32)/B33   <- as written in B34  fmt #,##0.00
        values: B=0.01812096825, C=0.01363706768, D=0.01556737852, E=0.02362834431, F=0.0214570298, G=0.0420901604, H=0.01271520485, I=0.02282890045, J=0.006546182383, K=0.003532111759, L=0.01055630093, M=0.02359536096, N=#DIV/0!
[35] A="Total units of value per $10,000 donated — DtW"
    B:N  =iferror(if(B34*10000>0, B34*10000, "n/a"), "n/a")   <- as written in B35  fmt #,##0.0
        values: B=181.2096825, C=136.3706768, D=155.6737852, E=236.2834431, F=214.570298, G=420.901604, H=127.1520485, I=228.2890045, J=65.46182383, K=35.32111759, L=105.5630093, M=235.9536096, N=n/a
[37] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:N  =iferror((index('Moral weights'!$A$1:$ZY$88,match(CONCATENATE("Value assigned to ",mid($A37, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY$1,0))/B35)*10000," ")   <- as written in B37  fmt "$"#,##0
        values: B=2015.777002, C=2678.569316, D=2346.434309, E=1545.93274, F=1702.371269, G=867.8472762, H=2872.7678, I=1600.069663, J=5580.020372, K=10341.64079, L=3460.287017, M=1548.09376, N=
[39] A="SCI - charity specific"
[40] A="Proportion of deworming going to children - SCI"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A40,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B40  fmt 0%
        values: B=0.85, C=0.8535, D=0.83, E=0.8535, F=0.8535, G=0.85, H=0.85, I=0.85, J=0.8535, K=0.8535, L=0.8535, M=0.85, N=
[41] A="Worm intensity adjustment - SCI"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A41,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B41  fmt 0%
        values: B=0.184415146, C=0.2, D=0.120988483, E=0.0896, F=0.112309866, G=0.1679, H=0.120988483, I=0.2, J=0.1003304715, K=0.2, L=0.18, M=0.121, N=
[42] A="Adjustment for benefit varying by treatment frequency - SCI"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A42,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B42  fmt 0%
        values: B=1, C=1, D=0.77, E=0.9, F=1, G=1, H=1, I=1, J=1, K=1, L=0.81, M=1, N=
[43] A="Units of value of short-term health benefits from a year of deworming — SCI"
    B:N  =B22*B41*B42   <- as written in B43  fmt #,##0.0000
        values: B=0.0003200600008, C=0.00034710815, D=0.0001616849408, E=0.0001399540061, F=0.0001949183491, G=0.0002913972919, H=0.0002099804426, I=0.00034710815, J=0.0001741276218, K=0.00034710815, L=0.0002530418414, M=0.0001970246147, N=0
[44] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — SCI"
    B:N  =B42*B17*B40*B41   <- as written in B44  fmt #,##0.00000
        values: B=0.02520629884, C=0.01413387461, D=0.01173203846, E=0.01180487657, F=0.01413671843, G=0.03285443267, H=0.00862125084, I=0.01747030855, J=0.006757999778, K=0.003005263145, L=0.02460622817, M=0.01857970518, N=#DIV/0!
[45] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A45,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY$1,0))   <- as written in B45  fmt #,##0.0
        values: B=0.5770780164, C=0.5770780164, D=0.5770780164, E=0.5770780164, F=0.5770780164, G=0.5770780164, H=0.5770780164, I=0.5770780164, J=0.5770780164, K=0.5770780164, L=0.5770780164, M=0.5770780164, N=
[46] A="Units of value from each year of deworming — SCI"
    B:N  =(B44*B45)+B43   <- as written in B46  fmt #,##0.0000
        values: B=0.01486606093, C=0.008503456475, D=0.006931986421, E=0.006952288761, F=0.00835290778, G=0.01925096813, H=0.005185114776, I=0.01042883915, J=0.004074020728, K=0.002081379444, L=0.01445275518, M=0.01091896403, N=#DIV/0!
[47] A="Leverage (dollars of impact per dollar spent) - SCI"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A47,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B47  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=
[48] A="Cost per person dewormed (per year) - SCI"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A48,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B48  fmt "$"#,##0.00
        values: B=0.67, C=0.67, D=0.49, E=0.67, F=0.67, G=0.84, H=0.67, I=0.67, J=1.19, K=0.84, L=0.67, M=0.67, N=
[49] A="Total units of value per dollar donated — SCI"
    B:N  =(B46*B47)/B48   <- as written in B49  fmt #,##0.00
        values: B=0.02218815065, C=0.01269172608, D=0.01414691106, E=0.01037655039, F=0.01246702654, G=0.0229178192, H=0.007738977278, I=0.01556543157, J=0.00342354683, K=0.002477832672, L=0.02157127639, M=0.01629696123, N=#DIV/0!
[50] A="Total units of value per $10,000 donated — SCI"
    B:N  =iferror(if(B49*10000>0, B49*10000, "n/a"), "n/a")   <- as written in B50  fmt #,##0.00
        values: B=221.8815065, C=126.9172608, D=141.4691106, E=103.7655039, F=124.6702654, G=229.178192, H=77.38977278, I=155.6543157, J=34.2354683, K=24.77832672, L=215.7127639, M=162.9696123, N=n/a
[52] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:N  =iferror((index('Moral weights'!$A$1:$ZY$88,match(CONCATENATE("Value assigned to ",mid($A52, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY$1,0))/B50)*10000," ")   <- as written in B52  fmt "$"#,##0
        values: B=1646.276503, C=2878.08221, D=2582.035816, E=3520.228755, F=2929.955346, G=1593.86156, H=4719.981691, I=2346.727804, J=10669.58709, K=14741.84737, L=1693.355108, M=2241.389087, N=
[54] A="Sightsavers - charity specific"
[55] A="Proportion of deworming going to children - Sightsavers"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A55,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B55  fmt 0%
        values: B=, C=0.9, D=0.9, E=0.9, F=0.85, G=, H=, I=0.8, J=0.9, K=0.9, L=0.9, M=0.9, N=
[56] A="Worm intensity adjustment - Sightsavers"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A56,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B56  fmt 0%
        values: B=, C=0.1003304715, D=0.112309866, E=0.0896, F=0.112309866, G=, H=, I=0.2, J=0.1, K=0.1003304715, L=0.12, M=0.121, N=
[57] A="Adjustment for benefit varying by treatment frequency - Sightsavers"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A57,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B57  fmt 0%
        values: B=, C=1, D=0.77, E=0.9, F=1, G=, H=, I=1, J=1, K=0.9366666667, L=0.81, M=1, N=
[58] A="Units of value of short-term health benefits from a year of deworming — Sightsavers"
    B:N  =B22*B56*B57   <- as written in B58  fmt #,##0.0000
        values: B=0, C=0.0001741276218, D=0.0001500871287, E=0.0001399540061, F=0.000194918349, G=0, H=0, I=0.00034710815, J=0.000173554075, K=0.0001630995391, L=0.0001686945609, M=0.0001970246147, N=0
[59] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — Sightsavers"
    B:N  =B57*B56*B55*B17   <- as written in B59  fmt #,##0.00000
        values: B=0, C=0.00747658157, D=0.01180896328, E=0.0124480245, F=0.01407874712, G=0, H=0, I=0.01644264334, J=0.007102713611, K=0.00148905045, L=0.01729787569, M=0.01967262902, N=#DIV/0!
[60] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A60,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY$1,0))   <- as written in B60  fmt #,##0.0
        values: B=0.5770780164, C=0.5770780164, D=0.5770780164, E=0.5770780164, F=0.5770780164, G=0.5770780164, H=0.5770780164, I=0.5770780164, J=0.5770780164, K=0.5770780164, L=0.5770780164, M=0.5770780164, N=
[61] A="Units of value from each year of deworming — Sightsavers"
    B:N  =(B59*B60)+B58   <- as written in B61  fmt #,##0.0000
        values: B=0, C=0.004488698483, D=0.006964780236, E=0.007323435294, F=0.008319453808, G=0, H=0, I=0.009835796153, J=0.004272373956, K=0.001022397819, L=0.01015091835, M=0.01154966635, N=#DIV/0!
[62] A="Leverage (dollars of impact per dollar spent) - Sightsavers"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A62,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B62  fmt 0%
        values: B=, C=1, D=1, E=1, F=1, G=, H=, I=1, J=1, K=1, L=1, M=1, N=
[63] A="Cost per person dewormed (per year) - Sightsavers"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A63,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B63  fmt "$"#,##0.00
        values: B=, C=0.8911, D=1.04, E=1.04, F=0.8911, G=, H=, I=0.8911, J=1.31, K=1.04, L=1.04, M=1.31, N=
[64] A="Total units of value per dollar donated — Sightsavers"
    B:N  =(B61*B62)/B63   <- as written in B64  fmt #,##0.0000
        values: B=#DIV/0!, C=0.00503725562, D=0.006696904073, E=0.007041764706, F=0.009336161832, G=#DIV/0!, H=#DIV/0!, I=0.01103781411, J=0.003261354165, K=0.0009830748262, L=0.009760498413, M=0.008816539195, N=#DIV/0!
[65] A="Total units of value per $10,000 donated — Sightsavers"
    B:N  =iferror(if(B64*10000>0, B64*10000, "n/a"), "n/a")   <- as written in B65  fmt #,##0.00
        values: B=n/a, C=50.3725562, D=66.96904073, E=70.41764706, F=93.36161832, G=n/a, H=n/a, I=110.3781411, J=32.61354165, K=9.830748262, L=97.60498413, M=88.16539195, N=n/a
[67] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:N  =iferror((index('Moral weights'!$A$1:$ZY$88,match(CONCATENATE("Value assigned to ",mid($A67, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY$1,0))/B65)*10000," ")   <- as written in B67  fmt "$"#,##0
        values: B=, C=7251.534131, D=5454.435461, E=5187.31207, F=3912.510485, G=, H=, I=3309.335589, J=11200.20372, K=37156.71491, L=3742.414527, M=4143.103121, N=
[69] A="Contribution of each outcome to overall cost-effectiveness"
[70] A="Percent of cost-effectiveness coming from short-term health effects — DtW"
    B:N  =iferror(B28/B31," ")   <- as written in B70  fmt 0.0%
        values: B=0.01835943091, C=0.0350491714, D=0.01943638225, E=0.01911043117, F=0.01998507585, G=0.01289552581, H=0.03463263794, I=0.02843291739, J=0.03670928004, K=0.1459013574, L=0.01498168268, M=0.0153792462, N=
[71] A="Percent of cost-effectiveness coming from short-term health effects — SCI"
    B:N  =iferror(B43/B46," ")   <- as written in B71  fmt 0.0%
        values: B=0.02152957681, C=0.04081965387, D=0.02332447454, E=0.02013063768, F=0.02333538861, G=0.0151367604, H=0.04049677812, I=0.03328348869, J=0.04274097591, K=0.1667683185, L=0.01750820782, M=0.01804425898, N=
[72] A="Percent of cost-effectiveness coming from short-term health effects — Sightsavers"
    B:N  =iferror(B58/B61," ")   <- as written in B72  fmt 0.0%
        values: B=, C=0.0387924523, D=0.02154944214, E=0.01911043117, F=0.02342922426, G=, H=, I=0.03529029523, J=0.04062239794, K=0.1595264935, L=0.01661865016, M=0.01705890099, N=
[74] A="Percent of cost-effectiveness coming from eventual income & consumption gains — DtW"
    B:N  =IFERROR(1-B70, " ")   <- as written in B74  fmt 0.0%
        values: B=0.9816405691, C=0.9649508286, D=0.9805636178, E=0.9808895688, F=0.9800149242, G=0.9871044742, H=0.9653673621, I=0.9715670826, J=0.96329072, K=0.8540986426, L=0.9850183173, M=0.9846207538, N=
[75] A="Percent of cost-effectiveness coming from eventual income & consumption gains — SCI"
    B:N  =iferror(1-B71, " ")   <- as written in B75  fmt 0.0%
        values: B=0.9784704232, C=0.9591803461, D=0.9766755255, E=0.9798693623, F=0.9766646114, G=0.9848632396, H=0.9595032219, I=0.9667165113, J=0.9572590241, K=0.8332316815, L=0.9824917922, M=0.981955741, N=
[76] A="Percent of cost-effectiveness coming from eventual income & consumption gains — Sightsavers"
    B:N  =iferror(1-B72, " ")   <- as written in B76  fmt 0.0%
        values: B=, C=0.9612075477, D=0.9784505579, E=0.9808895688, F=0.9765707757, G=, H=, I=0.9647097048, J=0.9593776021, K=0.8404735065, L=0.9833813498, M=0.982941099, N=
[78] A="Intuition checks"
[79] A="Aggregate adjustment to Baird development effect — DtW"
    B:N  =if(B10*B12*B13*B11*B26*B27>0, B10*B12*B13*B11*B26*B27, " ")   <- as written in B79  fmt 0.00%
        values: B=0.008846622688, C=0.007348413462, D=0.004601982, E=0.005933203872, F=0.008789931662, G=0.0160366635, H=0.0072573, I=0.007711298077, J=0.003201923077, K=0.001728235065, L=0.00988021978, M=0.00818225, N=
[80] A="Aggregate adjustment to Baird development effect — SCI"
    B:N  =if(B10*B11*B12*B13*B41*B42>0, B10*B11*B12*B13*B41*B42, " ")   <- as written in B80  fmt 0.00%
        values: B=0.01309347537, C=0.01067307692, D=0.004639890176, E=0.004303152, F=0.007990846966, G=0.01549717, H=0.005164998341, I=0.009072115385, J=0.003569449468, K=0.002328111897, L=0.01976043956, M=0.0099005225, N=
[81] A="Aggregate adjustment to Baird development effect — Sightsavers"
    B:N  =if(B10*B11*B13*B12*B56*B57>0, B10*B11*B13*B12*B56*B57, " ")   <- as written in B81  fmt 0.00%
        values: B=, C=0.005354174202, D=0.004307066513, E=0.004303152, F=0.007990846963, G=, H=, I=0.009072115385, J=0.003557692308, K=0.001093935643, L=0.01317362637, M=0.0099005225, N=
```
