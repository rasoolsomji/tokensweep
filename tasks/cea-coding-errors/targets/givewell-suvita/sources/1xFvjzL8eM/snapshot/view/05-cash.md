# Cash

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cash Transfers Sheet" | B="Ajeya" | C="Andrew" | D="Chelsea" | E="Chris" | F="Elie" | G="Isabel" | H="Josh" | I="Natalie" | J="Rebecca" | K="Sophie" | L="Holden" | M="Tim" | N="Anyone"
[2] A="Total size of transfer (nominal USD)" [note]
    B:N  entered values: B=1000, C=1000, D=1000, E=1000, F=1000, G=1000, H=1000, I=1000, J=1000, K=1000, L=1000, M=1000, N=1000  fmt "$"#,##0
[3] A="Average household size" [note]
    B:N  entered values: B=4.7, C=4.7, D=4.7, E=4.7, F=4.7, G=4.7, H=4.7, I=4.7, J=4.7, K=4.7, L=4.7, M=4.7, N=4.7  fmt #,##0.0
[4] A="Size of transfer per person (nominal USD)"
    B:N  =B2/B3   <- as written in B4  fmt "$"#,##0.00
        values: B=212.7659574, C=212.7659574, D=212.7659574, E=212.7659574, F=212.7659574, G=212.7659574, H=212.7659574, I=212.7659574, J=212.7659574, K=212.7659574, L=212.7659574, M=212.7659574, N=212.7659574
[5] A="Percentage of transfers invested"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A5,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B5  fmt 0%
        values: B=0.4, C=0.39, D=0.3946754098, E=0.3, F=0.39, G=0.39, H=0.39, I=0.39, J=0.33, K=0.3946754098, L=0.5, M=0.39, N=
[6] A="Amount invested (nominal USD)"
    B:N  =B4*B5   <- as written in B6  fmt "$"#,##0
        values: B=85.10638298, C=82.9787234, D=83.97349145, E=63.82978723, F=82.9787234, G=82.9787234, H=82.9787234, I=82.9787234, J=70.21276596, K=83.97349145, L=106.3829787, M=82.9787234, N=0
[7] A="Initial increase in consumption (nominal USD)"
    B:N  =(1-B5)*B4   <- as written in B7  fmt "$"#,##0
        values: B=127.6595745, C=129.787234, D=128.792466, E=148.9361702, F=129.787234, G=129.787234, H=129.787234, I=129.787234, J=142.5531915, K=128.792466, L=106.3829787, M=129.787234, N=212.7659574
[8] A="Return on investment"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A8,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B8  fmt 0%
        values: B=0.1, C=0.15, D=0.1, E=0.1, F=0.1, G=0.1, H=0.12, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=
[9] A="Annual increase in consumption made possible by investment returns (nominal USD)"
    B:N  =B6*B8   <- as written in B9  fmt "$"#,##0.00
        values: B=8.510638298, C=12.44680851, D=8.397349145, E=6.382978723, F=8.29787234, G=8.29787234, H=9.957446809, I=8.29787234, J=7.021276596, K=8.397349145, L=10.63829787, M=8.29787234, N=0
[10] A="Baseline annual consumption per capita (in nominal USD)" [note]
    B:N  entered values: B=285.9222881, C=285.9222881, D=285.9222881, E=285.9222881, F=285.9222881, G=285.9222881, H=285.9222881, I=285.9222881, J=285.9222881, K=285.9222881, L=285.9222881, M=285.9222881, N=285.9222881  fmt "$"#,##0.00
[11] A="Initial increase in ln(consumption)"
    B:N  =LN(B10+B7)-LN(B10)   <- as written in B11  fmt #,##0.00
        values: B=0.3691354157, C=0.3742666983, D=0.3718708904, E=0.419300541, F=0.3742666983, G=0.3742666983, H=0.3742666983, I=0.3742666983, J=0.4045134586, K=0.3718708904, L=0.3163202247, M=0.3742666983, N=0.5562610881
[12] A="Future annual increase in ln(consumption) — from returns on investments"
    B:N  =LN(B10+B9)-LN(B10)   <- as written in B12  fmt 0.00
        values: B=0.02933116902, C=0.04261124536, D=0.02894632431, E=0.02207863654, F=0.02860827816, G=0.02860827816, H=0.03423301681, I=0.02860827816, J=0.02425992454, K=0.02894632431, L=0.03653148077, M=0.02860827816, N=0
[13] A="Discount rate"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A13,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B13  fmt 0.00%
        values: B=0.015, C=0.03, D=0.02, E=0.015, F=0.03, G=0.02, H=0.03, I=0.03, J=0.02, K=0.05, L=0.03, M=0.015, N=
[14] A="Duration of investment benefits (in years)"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A14,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B14  fmt #,##0
        values: B=20, C=15, D=10, E=8, F=20, G=20, H=10, I=20, J=10, K=10, L=10, M=10, N=
[15] A="Present value of future increases in ln(consumption) (excluding the last year)"
    B:N  =PV(B13,B14-1,-B12)   <- as written in B15  fmt 0.00
        values: B=0.4817987207, C=0.4813397442, D=0.2362667508, E=0.1456795678, F=0.4097792292, G=0.4485338024, H=0.2665419976, I=0.4097792292, J=0.1980152466, K=0.2057453114, L=0.2844380884, M=0.2391800051, N=0
[16] A="Percent of investment returned when benefits end"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A16,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B16  fmt 0%
        values: B=0.3, C=0.25, D=0, E=0.3, F=0.25, G=0.1, H=0.1, I=0.1, J=0.25, K=0.25, L=0.25, M=0.3, N=
[17] A="Present value of ln(consumption) increase in the last year"
    B:N  =(LN(B10+B6*(B8+B16))-LN(B10))/(1+B13)^B14   <- as written in B17  fmt #,##0.000
        values: B=0.08352128795, C=0.07049419212, D=0.02374606794, E=0.07592793204, F=0.05356312603, G=0.03796960402, H=0.04605324569, I=0.03123884794, J=0.06764050674, K=0.06006881769, L=0.09108911081, M=0.09463489092, N=0
[18] A="Present value of all future increases in ln(consumption)"
    B:N  =B17+B15   <- as written in B18  fmt #,##0.00
        values: B=0.5653200086, C=0.5518339363, D=0.2600128187, E=0.2216074998, F=0.4633423552, G=0.4865034064, H=0.3125952433, I=0.4410180771, J=0.2656557533, K=0.2658141291, L=0.3755271992, M=0.333814896, N=0
[19] A="Total present value of cash transfer"
    B:N  =B18+B11   <- as written in B19  fmt #,##0.00
        values: B=0.9344554243, C=0.9261006346, D=0.6318837091, E=0.6409080408, F=0.8376090535, G=0.8607701047, H=0.6868619416, I=0.8152847754, J=0.6701692119, K=0.6376850194, L=0.6918474238, M=0.7080815943, N=0.5562610881
[20] A="Transfers as a percentage of total cost"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A20,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B20  fmt 0%
        values: B=0.805, C=0.82, D=0.805, E=0.828, F=0.805, G=0.828, H=0.81, I=0.823, J=0.8, K=0.805, L=0.81, M=0.82, N=
[21] A="Units of increase in ln(consumption) for each dollar donated"
    B:N  =B19*B20/B4   <- as written in B21  fmt #,##0.0000
        values: B=0.003535512098, C=0.003569191846, D=0.002390732013, E=0.002494157732, F=0.003169093854, G=0.003349772939, H=0.002614883412, I=0.00315360304, J=0.002519836237, K=0.002412681271, L=0.002633863142, M=0.002728946464, N=0
[22] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A22,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY1,0))   <- as written in B22  fmt #,##0.0
        values: B=0.5770780164, C=0.5770780164, D=0.5770780164, E=0.5770780164, F=0.5770780164, G=0.5770780164, H=0.5770780164, I=0.5770780164, J=0.5770780164, K=0.5770780164, L=0.5770780164, M=0.5770780164, N=
[23] A="Units of value per dollar donated"
    B:K  =B21*B22   <- as written in B23  fmt 0.0000
        values: B=0.002040266308, C=0.00205970215, D=0.001379638888, E=0.001439323596, F=0.001828814395, G=0.001933080323, H=0.001508991732, I=0.001819874987, J=0.001454142097, K=0.001392305322
[24] A="Total units of value per $10,000 donated"
    B:N  =iferror(if(B21*B22*10000>0, B21*B22*10000, "n/a"),"n/a")   <- as written in B24  fmt 0.0
        values: B=20.40266308, C=20.5970215, D=13.79638888, E=14.39323596, F=18.28814395, G=19.33080323, H=15.08991732, I=18.19874987, J=14.54142097, K=13.92305322, L=15.19944518, M=15.74815012, N=n/a
[26] A="Outcome metric (select below)"
[27] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:N  =iferror((index('Moral weights'!$A$1:$ZY$88,match(CONCATENATE("Value assigned to ",mid($A27, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY$1,0))/B24)*10000," ")   <- as written in B27  fmt "$"#,##0
        values: B=17903.46236, C=17734.52101, D=26476.37101, E=25378.47024, F=19973.50368, G=18896.17861, H=24206.78011, I=20071.61554, J=25119.84979, K=26235.50343, L=24032.34502, M=23194.99799, N=
[29] A="Contribution of each outcome to overall cost-effectiveness"
[30] A="Percent of cash's cost-effectiveness coming from short-term consumption increases"
    B:N  =if(B5<>"", iferror(B11/(B11+B18)," "), "")   <- as written in B30  fmt 0%
        values: B=0.3950273133, C=0.4041317804, D=0.5885115964, E=0.6542288664, F=0.4468274271, G=0.4348044806, H=0.5448936324, I=0.4590625381, J=0.6035989888, K=0.583157639, L=0.4572109598, M=0.5285643651, N=
[31] A="Percent of cash's cost-effectiveness coming from investment returns in the future"
    B:N  =if(B5<>"", iferror(B18/(B18+B11)," "), "")   <- as written in B31  fmt 0%
        values: B=0.6049726867, C=0.5958682196, D=0.4114884036, E=0.3457711336, F=0.5531725729, G=0.5651955194, H=0.4551063676, I=0.5409374619, J=0.3964010112, K=0.416842361, L=0.5427890402, M=0.4714356349, N=
[35] A="Other calculations"
[37] A="Median of GW staff estimates for "Units of increase in ln(consumption) for each dollar donated""
    B  =median(B21:M21)   <- as written in B37  fmt #,##0.0000
        values: B=0.002681404803
[38] A="Average household size in GD target population"
    B  =B3   <- as written in B38  fmt #,##0.0
        values: B=4.7
[39] A="Doubling one person's consumption is equivalent to X units of increase in ln(consumption)"
    B  =ln(2)-ln(1)   <- as written in B39  fmt 0.0000
        values: B=0.6931471806
[40] A="It costs about $X to double a GD household's consumption for the equivalent of one year"
    B  =(B38*B39)/B37   <- as written in B40  fmt "$"#,##0.00
        values: B=1214.957079
```
