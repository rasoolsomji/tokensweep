# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Bihar & UP best guess" | D="25th-75th percentile range" | E="Cost-effectiveness over that range"
[2] B="Number of under-5 household contacts in target population over 2-year implementation period"
    C  =sum('Full CEA'!B60:B61)   <- as written in C2  fmt #,##0
        values: C=420728
[3] B="Share of contacts reached" | D="45-75%" | E="6x - 9x"
    C  =AVERAGE.WEIGHTED('Full CEA'!B63:B64,'Full CEA'!B60:B61)   <- Google-only formula recovered from the export wrapper, as in C3; the stored result is all the export keeps  fmt 0%
        values: C=0.6002488544
[4] B="Cost per under-5 child reached" | D="$25-$45" | E="6x - 11x"
    C  ='Full CEA'!B46   <- as written in C4  fmt "$"#,##0
        values: C=34.69194025
[5] B="Total grant amount"
    C  =C2*C3*C4   <- as written in C5  fmt "$"#,##0
        values: C=8761154.628
[6] B="Among under-5 contacts reached, increase in TPT initiation rate (percentage points)" | D="15-55pp" | E="4x - 10x"
    C  ='Full CEA'!B108-'Full CEA'!B102   <- as written in C6  fmt 0%
        values: C=0.3629434507
[7] B="Population-level increase in TPT initiation for under-5 child contacts (percentage points)"
    C  =C3*C6   <- as written in C7  fmt 0%
        values: C=0.2178563905
[8] B="Prevalence of TB infection"
    C  ='Full CEA'!B78   <- as written in C8  fmt 0%
        values: C=0.3
[9] B="Risk of progression from infection to disease in absence of TPT"
    C  ='Full CEA'!B82   <- as written in C9  fmt 0%
        values: C=0.19
[10] B="Effectiveness of TPT in preventing progression from infection to disease" | D="35-75%" | E="5x - 10x"
    C  ='Full CEA'!B166*'Full CEA'!B167*'Full CEA'!B168*'Full CEA'!B169   <- as written in C10  fmt 0%
        values: C=0.5572314
[11] B="Cases of TB disease averted"
    C  =C2*C7*C8*C9*C10   <- as written in C11  fmt 0
        values: C=2911.267796
[12] B="Case fatality ratio for TB disease in absence of TB treatment" | D="25-50%" | E="6x - 11x"
    C  ='Full CEA'!B164   <- as written in C12  fmt 0%
        values: C=0.3480207787
[13] B="Overall case fatality ratio, accounting for TB treatment rate"
    C  =C12*(1-'Full CEA'!B99)+C12*(1-'Full CEA'!B171)*('Full CEA'!B99)   <- as written in C13  fmt 0%
        values: C=0.2570290458
[14] B="Deaths averted via prevention of disease progression"
    C  =C11*C13   <- as written in C14  fmt 0
        values: C=748.2803835
[15] B="Adjustment for deaths averted via increased treatment of TB disease"
    C  ='Full CEA'!B192   <- as written in C15  fmt 0%
        values: C=0.303089266
[16] B="Total number of under-5 deaths directly averted"
    A  entered values: A=0.15  fmt 0%
    C  =C14*(1+C15)   <- as written in C16  fmt 0
        values: C=975.0761356
[17] A="5x" | B="Moral weight for averted deaths"
    C  ='Full CEA'!B200   <- as written in C17  fmt #,##0
        values: C=114
[18] B="Initial cost-effectiveness estimate (multiples of cash)"
    C  =C16*C17/C5/0.00335   <- as written in C18  fmt 0.0
        values: C=3.787365567
[19] B="Benefit streams (% of total)"
[20] B="Direct mortality benefits"
    C  =C16*C17/'Full CEA'!B240   <- as written in C20  fmt 0%
        values: C=0.47858061
[21] B="Morbidity benefits from averted TB disease"
    C  ='Full CEA'!B216/'Full CEA'!B240   <- as written in C21  fmt 0%
        values: C=0.01431445239
[22] B="Benefits from averted post-TB sequelae" | D="3-30%" | E="6x - 9x"
    C  ='Full CEA'!B225/'Full CEA'!B240   <- as written in C22  fmt 0%
        values: C=0.1703293294
[23] B="Long-term increases in income" | D="4-23%" | E="7x - 9x"
    C  ='Full CEA'!B208/'Full CEA'!B240   <- as written in C23  fmt 0%
        values: C=0.1476945435
[24] B="Cost of illness averted"
    C  ='Full CEA'!B231/'Full CEA'!B240   <- as written in C24  fmt 0%
        values: C=0.124825711
[25] B="Benefits for over-5 household contacts"
    C  ='Full CEA'!B236/'Full CEA'!B240   <- as written in C25  fmt 0%
        values: C=0.06640195222
[26] B="Additional adjustments"
[27] B="Adjustment for downstream costs to others and risk of replacing funding from other funders" | D="-2 - -22%" | E="6x - 8x"
    C  ='Full CEA'!B274/'Full CEA'!B240-1   <- as written in C27  fmt 0%
        values: C=-0.04302753281
[28] B="Final cost-effectiveness (multiples of cash)"
    C  =C18/C20*(1+C27)   <- as written in C28  fmt 0.0
        values: C=7.573237391
```
