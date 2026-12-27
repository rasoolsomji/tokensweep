# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="1) If this was not a race for Senate control (based on final 538 forecasts)" | C="2) Update on observed election outcome" | D="Comment" | E="3) Updating based on Senatorial nationalization" | F="Comment"
[2] A="Loeffler" | D="Loeffler is leading in the polls from after the election, however slightly"
    B:C,E  entered values: B=0.37, C=0.42, E=0.42
[3] A="Perdue" | D="Of the 20 outcomes with runoff for this seat, 14/17 in 538 forecast are ones where Perdue wins, I weigh that probability with 40% and the "prior" from before with 60%" | F="The strategic advantage for Republicans from playing a different game (needing to win only one) increases win probability by 70%; less than a doubling because of a somewhat Democratically leaning environment."
    B  entered values: B=0.57
    C  =14/17 * 0.4 + B3 * 0.6   <- as written in C3  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.6714117647
    E  =0.67*1.5/(0.67*1.5+0.33)   <- as written in E3  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0.7528089888
[5] A="Democrats win both" | F="First result"
    B:C,E  =(1-B2)*(1-B3)   <- as written in B5
        values: B=0.2709, C=0.1905811765, E=0.1433707865
    D  EMPTY (no value, no formula)
[8] B="https://fivethirtyeight.com/features/republicans-2020-gains-in-the-house-set-them-up-well-for-2022/"
[11] F="Update based on prediction markets and forecasting by Aidan"
    E  entered values: E=0.16
```
