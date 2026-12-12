# SMC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? Simplified version of our seasonal malaria chemoprevention (SMC) CEA, updated to account for lower burden in countries where GF operates."
[2] A="Source: GiveWell cost-effectiveness model 2023"
[3] A="Notes: This uses the Malaria Consortium CEA in Burkina Faso, with different assumptions about i) baseline burden; ii) implementor adjustments and iii) funging. Aside from these adjustments, we take the rest of the figures at face-value."
[5] A="Seasonal malaria chemoprevention"
[6] B="GF countries" | D="Notes"
[7] A="Cost per child under 5 covered" | D="Taken from Malaria Consortium CEA (line 17)"
    B  entered values: B=6.35  fmt "$"#,##0.00
[8] A="Baseline mortality risk from malaria" | D="Taken from Malaria Consortium CEA (line 66)"
    B  entered values: B=0.0047  fmt 0.0%
[9] A="Treatment effect of SMC on malaria mortality"
    B  entered values: B=0.79  fmt 0%
[10] A="Burden adjustment for GF program areas vs. Burkina Faso" | D="This adjustment accounts for the fact that GF programs are not as targeted to high-burden areas. See Calcs tab for more details."
    B  =Calcs!E146   <- as written in B10  fmt 0%
        values: B=0.6678657529
[11] A="Probability SMC saves a treated child's life per year"
    B  =B8*B9*B10   <- as written in B11  fmt 0.00%
        values: B=0.002479785541
[12] A="Value assigned to averting a death"
    B  entered values: B=116  fmt #,##0
[13] A="Mortality benefits per child treated"
    B  =B12*B11   <- as written in B13  fmt #,##0.00
        values: B=0.2876551227
[14] A="Indirect mortality effects as % of mortality effects"
    B  =509/7718   <- as written in B14  fmt 0%
        values: B=0.06594972791
[15] A="Development effects as % of mortality effects"
    B  =2204/7718   <- as written in B15  fmt 0%
        values: B=0.2855662089
[16] A="Units of value from indirect mortality effects"
    B  =B13*B14   <- as written in B16  fmt #,##0.00
        values: B=0.01897077707
[17] A="Units of value from development effects"
    B  =B13*B15   <- as written in B17  fmt #,##0.00
        values: B=0.08214458285
[18] A="Units of value per $"
    B  =(B13+B16+B17)/B7   <- as written in B18  fmt #,##0.0000
        values: B=0.06122369805
[19] A="Initial CE estimates"
    B  =B18/0.003355   <- as written in B19  fmt #,##0.0
        values: B=18.2484942
[20] A="Implementor level adjustments" | D="We adjust for our relative confidence that funds are used effectively for their intended purpose by implementors. For GiveWell top charities, this adjustment is usually 91-85%. Here we are accounting for slightly lower confidence in GF implementors."
    B  entered values: B=0.7  fmt 0%
[21] A="Intervention level adjustments"
    B  entered values: B=1.18  fmt 0%
[22] A="Leverage and funging adjustments" | D="Guess; it's hard to know how to treat leverage & funging for GF. GF probably crowds out other programs, but comprises a large share of the total funding pool anyway, so assume a fairly high adjustment"
    B  entered values: B=0.9  fmt 0%
[23] A="Bottom-line cost-effectiveness estimate"
    B  =B19*B20*B21*B22   <- as written in B23  fmt 0.0
        values: B=13.56593059
```
