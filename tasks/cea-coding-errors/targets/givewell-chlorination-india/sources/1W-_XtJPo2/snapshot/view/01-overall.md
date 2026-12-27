# Overall

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] C="Estimated cost-effectiveness (CE) of GF programs (x cash)" | E="Notes"
[3] B="Malaria vector control: LLINs (campaign)" | E="See "Nets" BOTEC"
    C  =NetsIRS!B29   <- as written in C3  fmt 0.0
        values: C=9.734713143
[4] B="Malaria vector control: LLINs (continuous)" | E="See "Nets" BOTEC"
    C  =NetsIRS!B38   <- as written in C4  fmt 0.0
        values: C=5.645130044
[5] B="Malaria vector control: Indoor residual spraying (IRS)" | E="See "IRS" BOTEC"
    C  =NetsIRS!B46   <- as written in C5  fmt 0.0
        values: C=3.197169363
[6] B="Malaria vector control: Other" | E="Guess; this mostly relates to systems strengthening, which we assume is less effective than direct cash."
    C  entered values: C=0.5  fmt 0.0
[7] B="Malaria case management (CM)" | E="See "CM" BOTEC"
    C  =CM!B20   <- as written in C7  fmt 0.0
        values: C=2.51490313
[8] B="Malaria specific prevention interventions (prophylaxis)" | E="See "SMC" BOTEC"
    C  =SMC!B23   <- as written in C8  fmt 0.0
        values: C=13.56593059
[9] B="Malaria (other)" | E="Guess; this mostly relates to systems strengthening, which we assume is less effective than direct cash."
    C  entered values: C=0.5  fmt 0.0
[10] B="HIV/Aids" | E="See "HIV" BOTEC"
    C  =HIV!B18   <- as written in C10  fmt 0.0
        values: C=1.119512317
[11] B="TB" | E="See "TB" BOTEC"
    C  =TB!B15   <- as written in C11  fmt 0.0
        values: C=3.156803624
[13] B="Estimated cost-effectiveness of reallocated GF expenditure (in multiples of cash transfers, i.e. "x cash")"
    C  entered values: C=4.6  fmt 0.0
[14] B="GiveDirectly units of value per $"
    C  entered values: C=0.003355  fmt 0.000000
[15] B="Counterfactual value of GF spend per $"
    C  =C14*C13   <- as written in C15  fmt 0.0000
        values: C=0.015433
```
