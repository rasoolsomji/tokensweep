# Hypothetical anti IPV campaign 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter name" | C="Unit" | D="Source" | E="Notes"
[2] A="No. of people reached per year" | C="No" | D="FEM botec" | E="Freedom Radio (who work with FEM) can reach ~5.6 million people per year, I am assuming an analagous program could reach similar no of people"
    B  entered values: B=5600000
[3] A="Effect (% less IPV)" | C="%" | D="Snyder et al. 2004" | E="I am unsure of this value. Atm this uses the 5% baseline behavior chance value from meta-analyses of public health campaigns in general (see 'Evidence from meta-analyses of public health campaigns' section of report). It could be the case that IPV differs from the norm, and could be less or more easy to shift behavior relative to things like reducing smoking/ alcohol consumption. There is only a s…"
    B  entered values: B=0.05  fmt 0%
[4] A="Current rate of experiencing IPV per year (Ethiopia)" | C="No" | D="https://apps.who.int/iris/bitstream/handle/10665/77432/WHO_RHR_12.36_eng.pdf;jsessionid=37F4D9DB273393D813793C503C34160B?sequence=1" | E="The 15% figure includes women who report only, real value presumably higher (including all men who experience IPV plus women who don't report)"
    B  =29%/2   <- as written in B4  fmt 0%
        values: B=0.145
[5] A="WELLBYs from experiencing IPV within a given year" | C="WELLBYs" | D="Subjective estimate" | E="I am unsure of this value, in part because I am unclear of the average severity of the IPV reported in the 15% figure. IPV effects many facets of victim's lives (e.g. see Akhil's cause area report on VAWG). Includes increase in risk of depression (e.g. Beydoun et al. 2012), risk of physical injury to victim/ victim's children, economic impacts etc)"
    B  entered values: B=1.5
[7] A="Worst-case scenario: effects for one year only"
[8] A="Cost" | C="$" | D="FEM botec x 1.25" | E="I used FEM's costings, then increased by 25%: this is because my impression is that FEM is an especially lean/ cost-effective organisation"
    B  =383732*1.25   <- as written in B8  fmt 0.00
        values: B=479665
[9] A="WELLBYs saved from IPV w intervention" | C="WELLBYs" | E="I am assuming that 5% fewer ppl suffer IPV in a given year as a result of intervention"
    B  =B3*B2*B5*B4   <- as written in B9
        values: B=60900
[10] A="Cost per WELLBY-equivalent" | C="$/ WELLBY-equivalent"
    B  =B8/B9   <- as written in B10
        values: B=7.876272578
[11] A="GD ranking from WELLBYs" | C="GDX"
    B  =157/B10   <- as written in B11
        values: B=19.93328677
[12] A="Probability that this occurs" | C="probability"
    B  entered values: B=0.7
[14] A="Medium scenario: strongly diminuishing effects over 4 years"
[15] A="Discount rate" | C="rate"
    B  entered values: B=0.6
[16] A="Years of effectiveness" | C="years"
    B  entered values: B=4
[17] A="WELLBYs saved from IPV w intervention" | C="WELLBYs"
    B  =PV(B15,B16,-B9,0,1)   <- as written in B17  fmt #,##0.00
        values: B=137619.7266
[18] A="Cost per WELLBY-equivalent" | C="$/ WELLBY-equivalent"
    B  =B8/B17   <- as written in B18
        values: B=3.485437822
[19] A="GD ranking" | C="GDX"
    B  =157/B18   <- as written in B19
        values: B=45.04455624
[20] A="Probability that this occurs" | C="probability"
    B  entered values: B=0.25
[22] A="Best case scenario: effects over 8 years (e.g. shifts social norms around IPV)"
[23] A="Discount rate" | C="rate"
    B  entered values: B=0.08
[24] A="Years of effectiveness" | C="years"
    B  entered values: B=8
[25] A="WELLBYs saved" | C="WELLBYs"
    B  =PV(B23,B24,-B9,0,1)   <- as written in B25  fmt #,##0.00
        values: B=377967.9366
[26] A="Cost per WELLBY-equivalent" | C="$/ WELLBY-equivalent"
    B  =B8/B25   <- as written in B26
        values: B=1.269062673
[27] A="GD ranking" | C="GDX"
    B  =157/B26   <- as written in B27
        values: B=123.7133542
[28] A="Probability that this occurs" | C="probability"
    B  entered values: B=0.05
[30] A="Overal cost-effectiveness"
    B  =(B12*B11)+(B20*B19)+(B28*B27)   <- as written in B30
        values: B=31.40010751
```
