# Spreadsheet settings

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Reference workbooks" | B="Workbook URL"
[2] A="Leverage calculations" | B="https://docs.google.com/spreadsheets/d/1-YQPfcggL8EQOMl-WrIW58AhaQyLcL8HNtOoMCs_D5Y"
[3] A="Counterfactual value of government funds" | B="https://docs.google.com/spreadsheets/d/15_gs-zfPDRnFHs4uWDOJGzo1pccntqIA4XAK5aa4OBA/edit#gid=1117256084"
[4] A="Main CEA" | B="https://docs.google.com/spreadsheets/d/1-M-QWnWuitPJ29IQ3FaY4aKrsUviZhPynDFlRuJbKoo"
[9] A="Dependencies"
[10] A="Main CEA" | B="Takes personal values from main CEA"
[11] A="Main CEA" | B="Takes CPU5LSE from main CEA to inform guesses of value of education and social security (On "Uganda calculations" sheet)"
[13] A="Dependents"
[14] A="Leverage calculations" | B="Feeds counterfactual value of government funds (in U5LSEs) into leverage calculations"
```
