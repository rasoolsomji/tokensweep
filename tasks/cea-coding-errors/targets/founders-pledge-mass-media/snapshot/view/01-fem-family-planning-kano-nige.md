# FEM Family Planning (Kano, Nige

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter name"
[3] A="Intervention parameters" | C="Unit" | D="Source" | E="Notes"
[4] A="No. of women of reproductive age reached" | C="No." | D="Info from FEM (note that FEM has especially low cost per person): Freedom Radio reaches 5.6 million listeners (based on third party eval, freedom radio says they reach 10 million), 40% of which are women of reproductive age. I used estimates based off of their Kano campaign only." | I="Assumptions and limitations"
    B  entered values: B=2240000  fmt 0.00
[5] A="Effect of radio intervention (% fewer births per year in treatment vs. control)" | C="%" | D="This is based on RCT in Burkina Faso, from DMI"
    B  entered values: B=0.1  fmt 0.00
[6] A="Generalisability discount" | C="Proportion" | D="I discounted for generalisability: I am uncertain about this value. Survey data is from women who live in rural areas, <5km from health facility, in villages without electricty access. I think these factors likely limit generalisability to Kano." | I="* Does not include additional benefits inc economic benefits, health benefits beyond avoiding fistula (such as avoiding postpartum depression, hypertension, etc), benefits to future children (from larger birth spacing) and wellbeing benefits from women's empowerment."
    B  entered values: B=0.25  fmt 0.00
[7] A="Average no. of births per year per woman of repro age in Kano" | C="No." | D="DHS Nigeria 2018 data" | I="* Does not include government costs of providing contraception."
    B  entered values: B=0.19  fmt 0.00
[8] A="Maternal mortality ratio" | C="Proportion" | D="From Kano state data; this includes deaths from unsafe abortion as well as pregnancy complications" | I="* Super rough way of estimating long-term effects, the probabilites of each scenario are subjective estimates."
    B  entered values: B=0.00576  fmt 0.00
[9] A="Fistula prevalence" | C="Percentage" | D="https://www.sciencedirect.com/science/article/pii/S2214109X14703481" | I="* Not sure how benefits stack up year on year (aka how much of audience in a given year is the same as the last year's audience?) Didn't spend much time here since it has relatively minor effect on overall CE"
    B  entered values: B=0.426  fmt 0.00
[10] A="Mean number of children for someone with fistula" | C="No." | D="https://www.sciencedirect.com/science/article/pii/S2214109X14703481" | I="* Note this is for FEM's current operations in Kano. Benefits are likely to be less in areas with lower maternal mortality (but would obv have to be significantly less to become non cost-effective)."
    B  entered values: B=3.1  fmt 0.00
[11] A="Percentage fistulas that are due to pregnancy" | C="Percentage" | D="https://www.sciencedirect.com/science/article/pii/S2214109X14703481"
    B  entered values: B=71.4  fmt 0.00
[12] A="Disability weight fistula" | C="No." | D="GBD" | E="This is the average disability weight from rectovaginal fistula and vesicovaginal fistula"
    B  entered values: B=0.5925  fmt 0.00
[13] A="Average length of time using contraception" | C="Years" | E="This is quite rough. From paper, most of the women who use contraception at baseline were using implants (~51%), while some were using injectables (~37%) and others were using pills (~9%). I assumed that the average implant lasts around 3 years, and that the women on injectables or pills would use them for around 1 year, then did a weighted average."
    B  entered values: B=1.96  fmt #,##0.00
[15] A="Calculations"
[16] A="Total number fewer births per year" | C="No."
    B  =B17*B4   <- as written in B16  fmt 0.00
        values: B=42560
[17] A="Reduction in average no. of births per year in Kano" | C="Proportion"
    B  =B7*B5   <- as written in B17  fmt 0.00
        values: B=0.019
[18] A="Total fewer births (with generalisability discount)" | C="No." | D="I am discounting by 40% from burkina faso RCT"
    B  =B16*(1-B6)   <- as written in B18  fmt 0.00
        values: B=31920
[19] A="Deaths averted" | C="No."
    B  =B18*B8   <- as written in B19  fmt 0.00
        values: B=183.8592
[20] A="Chance of fistula per pregnancy" | C="No." | D="Fistula prevalence x percentage of fistulas that are due to pregnancy/ average number of children for a person with a fistula"
    B  =((B11/100)*(B9/100))/B10   <- as written in B20  fmt 0.000
        values: B=0.0009811741935
[21] A="Reduction in number of women suffering from fistulas" | C="No." | D="Chance of fistula per pregnancy x number of averted pregnancies"
    B  =B20*B16*(1-B6)   <- as written in B21  fmt 0.00
        values: B=31.31908026
[23] A="Costs"
[24] A="Total costs" | C="$" | D="From email with Anna Christina. This is their approximate cost from campaign in Kano."
    B  entered values: B=400000  fmt 0.00
[26] A="Worst case scenario: effects for one year only"
[27] A="DALY avoided by averting fistulas" | C="DALYS"
    B  =B21*B12   <- as written in B27  fmt 0.00
        values: B=18.55655505
[28] A="DALY equivalents avoided by averting maternal deaths" | C="DALY-equivalents"
    B  =B19*41.1   <- as written in B28  fmt 0.00
        values: B=7556.61312
[29] A="Total no. DALYs avoided (DALY total per year x length of time using contraception)" | C="DALY-equivalents"
    B  =(B28+B27)*B13   <- as written in B29  fmt 0.00
        values: B=14847.33256
[30] A="Total no. WELLBYs, inc discount" | C="WELLBY-equivalents" | D="Using 1 DALY = 3.7 WELLBY conversion"
    B  =B29*3.7   <- as written in B30  fmt 0.00
        values: B=54935.13048
[31] A="$/ WELLBY" | C="$/WELLBY"
    B  =B24/B30   <- as written in B31  fmt 0.00
        values: B=7.281315189
[32] A="GD multiples" | C="GDX" | D="164/$ WELLBY for GD" | E="This includes discount for generalisability from Burkina Faso trial"
    B  =164/B31   <- as written in B32  fmt 0.00
        values: B=22.5234035
[33] A="Probability that this occurs" | C="Probability" | E="This is rough, subjective estimate. For full investigation, would use different weigh to weight probabilites"
    B  entered values: B=0.7  fmt 0.00
[35] A="Best case scenario: effects over 8 years (if contraceptive accesss/ knowledge became new social norm)"
[36] A="Discount rate" | C="rate" | E="I put the discount rate higher than usual, because i think contraceptive access/ knowledge will increase even without this intervention"
    B  entered values: B=0.08  fmt 0.00
[37] A="DALYs avoided by averting fistulas" | C="DALYs"
    B  =PV(B36,B41,-B27,0,1)   <- as written in B37  fmt 0.00
        values: B=115.1688477
[38] A="DALY equivalents by averting maternal deaths" | C="DALY-equivalents"
    B  =PV(B36,B41,-B28,0,1)   <- as written in B38  fmt 0.00
        values: B=46899.13742
[39] A="Total no. WELLBY equivalents" | C="WELLBY-equivalents" | E="Using 1 DALY = 3.7 WELLBY conversion"
    B  =((B37+B38)*3.7)   <- as written in B39  fmt 0.00
        values: B=173952.9332
[40] A="$/WELLBY" | C="$/WELLBY"
    B  =B24/B39   <- as written in B40  fmt 0.00
        values: B=2.29947258
[41] A="Years of effectiveness" | C="years" | E="I assume that within 10 years time, even without this intervnetion there would be widespread contraceptive knowledge/ access"
    B  entered values: B=8  fmt 0.00
[42] A="GD multiples" | C="GDX"
    B  =164/B40   <- as written in B42  fmt 0.00
        values: B=71.3207026
[43] A="Probability that this occurs" | C="Probability" | D="Note: I think it's unlikely, but not impossibly so, that new contraceptive knowledge/ behavior establishes self as new social norm"
    B  entered values: B=0.05  fmt 0.00
[45] A="Medium scenario: strongly diminuishing effects over 4 years"
[46] A="Discount rate" | C="rate" | E="Assuming strongly diminuishing effects"
    B  entered values: B=0.6  fmt 0.00
[47] A="DALYs avoided by averting fistulas" | C="DALYs"
    B  =PV(B46,B51,-B27,0,1)   <- as written in B47  fmt 0.00
        values: B=41.93346523
[48] A="DALY equivalents by averting maternal deaths" | C="DALY-equivalents"
    B  =PV(B46,B51,-B28,0,1)   <- as written in B48  fmt 0.00
        values: B=17076.17457
[49] A="Total no. WELLBYs" | C="WELLBYs" | E="Using 1 DALY = 3.7 WELLBY conversion"
    B  =(B47+B48)*3.7   <- as written in B49  fmt 0.00
        values: B=63336.99973
[50] A="$/WELLBY" | C="$/WELLBY"
    B  =B24/B49   <- as written in B50  fmt 0.00
        values: B=6.315423871
[51] A="Years of effectiveness" | C="years"
    B  entered values: B=4  fmt 0.00
[52] A="GD multiples" | C="GDX"
    B  =164/B50   <- as written in B52  fmt 0.00
        values: B=25.96816989
[53] A="Probability that this occurs" | C="probability" | D="Note: I think it's unlikely, but not impossibly so, that new contraceptive knowledge/ behavior establishes self as new social norm"
    B  entered values: B=0.25  fmt 0.00
[55] A="Overall cost-effectiveness" | C="GDX"
    B  =(B33*B32)+(B42*B43)+(B53*B52)   <- as written in B55  fmt 0.00
        values: B=25.82446005
```
