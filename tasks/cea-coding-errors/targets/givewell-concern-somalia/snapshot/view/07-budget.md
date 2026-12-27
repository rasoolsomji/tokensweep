# Budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Data on this tab is taken from Concern Worldwide, Somalia 18-month budget, July 3, 2025 (unpublished). Portions highlighted in yellow were added by GiveWell."
[3] A="Budget (USD)"
[4] A="Partner/ Recipient-Concern Worldwide U.S. Inc."
[5] A="Project Title: Enhancing Emergency Nutrition intervention integrated with essential Primary Health care"
[6] A="Country: Somalia"
[7] A="Project start Date-End date -July 1, 2025-December 31, 2026"
[9] A="Summary Budget Categories" | B="Budget in USD" | C="%"
[10] A="1. Salaries"
    B  entered values: B=243802.8  fmt _([$$-409]* #,##0.00_);_([$$-409]* \(#,##0.00\);_([$$-409]* "-"??_);_(@_)
    C  entered values: C=0.08  fmt 0%
[11] A="2. Fringe Benefits"
    B  entered values: B=60570.48  fmt _([$$-409]* #,##0.00_);_([$$-409]* \(#,##0.00\);_([$$-409]* "-"??_);_(@_)
    C  entered values: C=0.02  fmt 0%
[12] A="3. Travel & Transportation"
    B  entered values: B=6908  fmt _([$$-409]* #,##0.00_);_([$$-409]* \(#,##0.00\);_([$$-409]* "-"??_);_(@_)
    C  entered values: C=0  fmt 0%
[13] A="4. Equipment" | B="$ -"
    C  entered values: C=0  fmt 0%
[14] A="5. Supplies"
    B  entered values: B=1200  fmt _([$$-409]* #,##0.00_);_([$$-409]* \(#,##0.00\);_([$$-409]* "-"??_);_(@_)
    C  entered values: C=0  fmt 0%
[15] A="6. Contractual/Sub-grant/"
    B  entered values: B=849572.61  fmt _([$$-409]* #,##0.00_);_([$$-409]* \(#,##0.00\);_([$$-409]* "-"??_);_(@_)
    C  entered values: C=0.28  fmt 0%
[16] A="7. Program Costs"
    B  entered values: B=1493138  fmt _([$$-409]* #,##0.00_);_([$$-409]* \(#,##0.00\);_([$$-409]* "-"??_);_(@_)
    C  entered values: C=0.48  fmt 0%
[17] A="8. Other Direct Costs"
    B  entered values: B=151104.85  fmt _([$$-409]* #,##0.00_);_([$$-409]* \(#,##0.00\);_([$$-409]* "-"??_);_(@_)
    C  entered values: C=0.05  fmt 0%
[18] A="9. Indirect Cost (overhead)"
    B  entered values: B=280629.67  fmt _([$$-409]* #,##0.00_);_([$$-409]* \(#,##0.00\);_([$$-409]* "-"??_);_(@_)
    C  entered values: C=0.09  fmt 0%
[19] A="Total Project Cost"
    B:C  =SUM(B10:B18)   <- as written in B19  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
        values: B=3086926.41, C=1
[20] A="Total Project Cost, annualized"
    B  =B19*12/18   <- as written in B20  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=2057950.94
[21] A="Chance of supply stockouts worth $300,000"
    B  entered values: B=0.1  fmt 0%
[22] A="Total annual project cost, assuming GW backstops additional stockouts"
    B  =300000*B21+B20   <- as written in B22  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=2087950.94
[24] A="Initial grant award, Total Project Cost less $124,000"
    B  =B19-124000   <- as written in B24  fmt _([$$-409]* #,##0_);_([$$-409]* \(#,##0\);_([$$-409]* "-"??_);_(@_)
        values: B=2962926.41
```
