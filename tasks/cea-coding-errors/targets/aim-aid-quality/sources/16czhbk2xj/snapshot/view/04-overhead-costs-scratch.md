# Overhead Costs (Scratch)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A=""Current" Overhead Costs" | D="Realistic Longterm Overhead Costs" | I="(Research excluded across the board b/c should come from a different funding stream entirely I think)"
[2] A="ED" | D="ED" | I="Used on another sheet"
    B,E  entered values: B=39000, E=80000  fmt "$"#,##0.00
[3] A="Comms/Fundraising" | D="Comms/Fundraising"
    B,E  entered values: B=32500, E=80000  fmt "$"#,##0.00
[4] A="Operations manager" | D="Operations manager"
    B,E  entered values: B=32500, E=60000  fmt "$"#,##0.00
[5] A="Professional fees" | D="Professional fees"
    B,E  entered values: B=5150, E=10000  fmt "$"#,##0.00
[6] A="Accounting/tech/website" | D="Accounting/tech/website"
    B,E  entered values: B=2340, E=2340  fmt "$"#,##0.00
[7] A="Bank fees" | D="Bank fees"
    B,E  entered values: B=1100, E=1100  fmt "$"#,##0.00
[8] A="Travel" | D="Travel"
    B,E  entered values: B=4000, E=6000  fmt "$"#,##0.00
[9] A="Legal" | D="Legal"
    B,E  entered values: B=2000, E=2000  fmt "$"#,##0.00
[10] A="Audit" | D="Audit"
    B,E  entered values: B=15000, E=15000  fmt "$"#,##0.00
[11] A="Misc" | D="Misc"
    B,E  entered values: B=400, E=400  fmt "$"#,##0.00
[13] A="Total" | D="Total"
    B,E  =sum(B2:B11)   <- as written in B13  fmt "$"#,##0.00
        values: B=133990, E=256840
[14] D="Plus 20% uncertainty adjustment" | G="Adding this here b/c I worry I am not fully costing things that will later become relevant. Used on main sheet."
    E  =1.2*E13   <- as written in E14  fmt "$"#,##0.00
        values: E=308208
```
