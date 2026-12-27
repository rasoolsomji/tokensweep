# Result cost-effectiveness of GF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Global Fund marginal funding: relative cost-effectiveness estimates by program"
[3] A="Program" | B="~% as cost-effective as AMF (pre-funging)" | C="Notes"
[4] A="Malaria: vector control: campaign LLINs" [note] | C="GiveWell rough estimate"
    B  =mround('Comparative cost-effectiveness '!B12,0.05)   <- as written in B4  fmt 0%
        values: B=0.75
[5] A="Malaria: vector control: other LLINs" [note] | C="GiveWell rough estimate"
    B  =mround('Comparative cost-effectiveness '!B23,0.05)   <- as written in B5  fmt 0%
        values: B=0.45
[6] A="Malaria: vector control: indoor residual spraying (IRS)" | C="GiveWell rough estimate"
    B  =mround('Comparative cost-effectiveness '!B52,0.05)   <- as written in B6  fmt 0%
        values: B=0.1
[7] A="Malaria: vector control: other" [note] | C="Rough guess (minor category)"
    B  entered values: B=0.2  fmt 0%
[8] A="Malaria: case management" | C="Guess based on an unpublished GiveWell analysis"
    B  entered values: B=0.4  fmt 0%
[9] A="Malaria: specific prevention interventions (SPI)" [note] | C="Guess based on an unpublished GiveWell analysis"
    B  entered values: B=0.85  fmt 0%
[10] A="Malaria: other" [note] | C="Rough guess (minor category)"
    B  entered values: B=0.2  fmt 0%
[11] A="Tuberculosis" | C="Guess based on an unpublished GiveWell analysis"
    B  entered values: B=0.25  fmt 0%
[12] A="HIV/AIDS" | C="Guess based on an unpublished GiveWell analysis"
    B  entered values: B=0.15  fmt 0%
[14] A="Weighted average Global Fund cost-effectiveness relative to AMF" [note]
    B  entered values: B=0.384  fmt 0%
```
