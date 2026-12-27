# Adjustments Based on Kaya Guide

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Value"
[2] A="We apply a discount to reflect higher attrition in Kaya Guides’ real-world implementation compared with the RCTs, We used a weighted average of the completion gaps. Early-session differences receive lower weight and later-session differences receive higher weight. The weights applied were: 1 session = 6.66%, 2 sessions = 13.32%, 3 sessions = 19.98%, 4 sessions = 26.64%, and 5 sessions = 33.4%. The…"
[3] A="Total Adjustment to account for the gap between RCT completion rates and real-world completion in Kaya Guides’ implementation." | C="Calculation"
    F  =sum(F4:F8)   <- as written in F3  fmt 0.00%
        values: F=-0.1930114999
[4] A="Upward Adjustment to take into account increase number of participants who complete 1 session" | C="Calculation"
    F  =F11*6.66%   <- as written in F4  fmt 0.00%
        values: F=0.0179283248
[5] A="Upward Adjustment to take into account increase number of participants who completed 2 session" | C="Calculation"
    F  =F12*6.66%*2   <- as written in F5  fmt 0.00%
        values: F=0.06731478064
[6] A="Downard Adjustment to take into account increase number of participants who completed 3 session" | C="Calculation"
    F  =F13*6.66%*3   <- as written in F6  fmt 0.00%
        values: F=-0.001925970785
[7] A="Downard Adjustment to take into account increase number of participants who completed 4 session" | C="Calculation"
    F  =F14*6.66%*4   <- as written in F7  fmt 0.00%
        values: F=-0.09226449851
[8] A="Downard Adjustment to take into account increase number of participants who completed 5 session" | C="Calculation"
    F  =F15*33.4%   <- as written in F8  fmt 0.00%
        values: F=-0.184064136
[10] A="Adjustments on effects based on completion rates for Kaya guides real world implementation data" | B="Kaya Guides reported higher attrition in self-guided module completion but a strong completion rate for counselor calls, averaging 4.5 calls per participant. Much of the module content is covered during these calls, which offsets the lower independent completion. This section estimates the adjustment—upward or downward—needed to account for these differences when comparing effects."
[11] A="Percent Difference in completion rates of 1 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent"
    F  =F40/F18   <- as written in F11  fmt 0%
        values: F=0.2691940661
[12] A="Percent Difference in completion rates of 2 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent"
    F  =F41/F19   <- as written in F12  fmt 0%
        values: F=0.5053662211
[13] A="Percent Difference in completion rates of 3 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent"
    F  =F42/F20   <- as written in F13  fmt 0%
        values: F=-0.009639493418
[14] A="Percent Difference in completion rates of 4 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent"
    F  =F43/F21   <- as written in F14  fmt 0%
        values: F=-0.3463382076
[15] A="Percent Difference in completion rates of 5 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent"
    F  =F44/F22   <- as written in F15  fmt 0%
        values: F=-0.5510902276
[17] A="Percent of individuals who completed different number of sessions in the RCTs" | B="Each RCT reported the percentage of participants who completed each session count, shown below." | D="RCT data"
[18] A="Percent who completed 1 sessions" | C="Calculation" | D="5 RCTs" | E="Percent"
    F  ='Attrition Rates Discount from R'!F9   <- as written in F18  fmt 0.00%
        values: F=0.5546827068
[19] A="Percent who completed 2 sessions" | C="Calculation" | D="5 RCTs" | E="Percent"
    F  ='Attrition Rates Discount from R'!G9   <- as written in F19  fmt 0.00%
        values: F=0.3540666667
[20] A="Percent who completed 3 sessions" | C="Calculation" | D="5 RCTs" | E="Percent"
    F  ='Attrition Rates Discount from R'!H9   <- as written in F20  fmt 0.00%
        values: F=0.3231146617
[21] A="Percent who completed 4 sessions" | C="Calculation" | D="5 RCTs" | E="Percent"
    F  ='Attrition Rates Discount from R'!I9   <- as written in F21  fmt 0.00%
        values: F=0.2891403509
[22] A="Percent who completed 5 sessions" | C="Calculation" | D="5 RCTs" | E="Percent"
    F  ='Attrition Rates Discount from R'!J9   <- as written in F22  fmt 0.00%
        values: F=0.2490478195
[24] A="Kaya Guides 2025 Attrition Rates" | D="Unpublished internal data combining chatbot and call usage."
[25] A="Percent of individuals who completed different number of sessions (either through chatbot or with counselor call) in Kaya Guides implementation" | B="Participants completed an average of 4.5 calls, which covered much of the chatbot content and mitigates concerns about low chatbot completion rates. In the RCTs, “sessions completed” refers to the number of modules completed independently, not the number of calls." | D="Unpublished internal data combining chatbot and call usage."
[26] A="Percent who completed 1 sessions (chatbot or call)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.704  fmt 0.00%
[27] A="Percent who completed 2 sessions (chatbot or call)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.533  fmt 0.00%
[28] A="Percent who completed 3 sessions (chatbot or call)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.32  fmt 0%
[29] A="Percent who completed 4 sessions (chatbot or call)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.189  fmt 0.00%
[30] A="Percent who completed 5 sessions (chatbot or call)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.1118  fmt 0.00%
[32] A="Percent of individuals who completed different number of 'chatbot' modules in Kaya Guides implementation" | D="Unpublished internal data combining chatbot and call usage."
[33] A="Percent who completed 1 sessions (chatbot)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.438  fmt 0.00%
[34] A="Percent who completed 2 sessions (chatbot)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.278  fmt 0.00%
[35] A="Percent who completed 3 sessions (chatbot)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.148  fmt 0.00%
[36] A="Percent who completed 4 sessions (chatbot)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.102  fmt 0.00%
[37] A="Percent who completed 5 sessions (chatbot)" | C="Data input" | D="Kaya Guides" | E="Percent"
    F  entered values: F=0.065  fmt 0.00%
[39] A="Difference in completion rates between RCTs and Kaya Guides" | B="Adjustment based on completion rates for Kaya guides real world data" | D="Unpublished internal data combining chatbot and call usage."
[40] A="Percent Point Difference in completion rates of 1 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent Point Difference"
    F  =F26-F18   <- as written in F40  fmt 0.00%
        values: F=0.1493172932
[41] A="Percent Point Difference in completion rates of 2 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent Point Difference"
    F  =F27-F19   <- as written in F41  fmt 0.00%
        values: F=0.1789333333
[42] A="Percent Point Difference in completion rates of 3 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent Point Difference"
    F  =F28-F20   <- as written in F42  fmt 0.00%
        values: F=-0.003114661654
[43] A="Percent Point Difference in completion rates of 4 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent Point Difference"
    F  =F29-F21   <- as written in F43  fmt 0.00%
        values: F=-0.1001403509
[44] A="Percent Point Difference in completion rates of 5 session between RCTs and Kaya Guides" | C="Calculation" | E="Percent Point Difference"
    F  =F30-F22   <- as written in F44  fmt 0.00%
        values: F=-0.1372478195
```
