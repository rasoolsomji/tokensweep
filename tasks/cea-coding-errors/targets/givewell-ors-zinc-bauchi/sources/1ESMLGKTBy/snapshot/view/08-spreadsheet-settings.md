# Spreadsheet settings

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Names" | C=""Cost per outcomes as good as" + outcome metric (automatic)"
    A  =importrange(Notes!A9,"'Spreadsheet settings'!A1:Z100")   <- Google-only formula recovered from the export wrapper, as in A1; the stored result is all the export keeps
        values: A=Outcome metrics
[2] A="averting the death of an individual under 5 — AMF" | B="Andrew" | C="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
[3] A="averting the death of an individual 5 or older — AMF" | B="Caitlin" | C="Cost per outcome as good as: averting the death of an individual 5 or older — AMF"
[4] A="averting the death of a 3- to 59-month old child— SMC" | B="Chelsea" | C="Cost per outcome as good as: averting the death of a 3- to 59-month old child— SMC"
[5] A="averting the death of a 6- to 59-month old child — HKI" | B="Chris" | C="Cost per outcome as good as: averting the death of a 6- to 59-month old child — HKI"
[6] A="doubling consumption for one person for one year" | B="Elie" | C="Cost per outcome as good as: doubling consumption for one person for one year"
[7] A="increasing ln(consumption) by one unit for one person for one year" | B="Holden" | C="Cost per outcome as good as: increasing ln(consumption) by one unit for one person for one year"
[8] A="increasing consumption by 10% for 100 people for one year" | B="Isabel" | C="Cost per outcome as good as: increasing consumption by 10% for 100 people for one year"
[9] A="increasing consumption by 25% for 100 people for one year" | B="James" | C="Cost per outcome as good as: increasing consumption by 25% for 100 people for one year"
[10] A="short-term health benefits from one year of deworming" | B="Josh" | C="Cost per outcome as good as: short-term health benefits from one year of deworming"
[11] A="short-term health benefits from 1,000 people being dewormed" | B="Natalie" | C="Cost per outcome as good as: short-term health benefits from 1,000 people being dewormed"
[12] B="Sophie"
[13] B="Anyone"
[14] B="Conventional"
```
