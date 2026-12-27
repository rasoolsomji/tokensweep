# Target: GiveWell, Valuing Contraception BOTEC, 2026 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1NH91oN0XpApQCOQ5RFAcYnOvhhpNFSJ2vFXU-LS30bI
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- This workbook estimates the value of one additional year of modern contraception for a woman in a low-income country, in GiveWell's units of value, by adding up health, income and well-being benefits. It does not model a particular grant: the cost of a year of contraception is a typed example of $30 or $60.
- GiveWell's page [Valuing Contraception](https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/valuing-contraception) links it, and its page on family planning mobile outreach cites it. The target `givewell-family-planning-outreach` uses its country results.

## Orientation

The export cuts tab names to 31 characters; the Key tab has the full names. Two names end in a space, which must be kept in cell addresses: `'Unadjusted pregnancies averted '` and `'Guttmacher data center 2015-19 '`.

| Tab | Role |
|---|---|
| Key | Describes the tabs and defines terms. No calculations, no units. Read it first. |
| Model | The model, in column B, with sources in column C. Nine groups of benefit are added up in row 106. Rows 111 to 115 regroup them, rows 118 to 123 compare the result with GiveWell's benchmark, and rows 125 to 137 give 25th and 75th percentiles. |
| Uncertainty analysis | Repeats Model's calculation in 14 columns: six parameters at their 25th and 75th percentile, one at a time, then all six together (N and O). Rows 109 to 112 feed the percentiles in `Model!C133:D136`. |
| Heterogeneity across locations | Repeats Model's calculation for eight countries (C to J) and eight "10% higher" scenarios (K to R). Also holds the maternal, infant and under-five mortality rates Model uses (`B5`, `B8`, `B11`). |
| Pregnancies averted | Averages the survey-based and the study-based estimates of unintended pregnancies averted per year of contraception. Feeds Model. Also projects lifetime births averted (`C24`), used by Model and other tabs. |
| Pregnancies averted studies | Works out the same quantity from five studies and averages them by weight. Feeds Pregnancies averted. |
| Adjusted pregnancies averted mo | The survey-based estimate for 18 countries and their average, with three adjustments entered in B13:B15. Feeds Pregnancies averted, Maternal morbidity and, through a named range, Heterogeneity across locations. |
| Unadjusted pregnancies averted | The same calculation with the three adjustments set to 0. The adjusted tab reads its shares of traditional-method users (column L) and quotes its averages. |
| Guttmacher data center 2015-19 | Hidden. A simpler estimate of the same quantity, from typed Guttmacher figures; its lower block is for ages 15 to 19. Pregnancies averted reads two medians from row 21. |
| AIU 2019 data | Pasted Guttmacher "Adding It Up 2019" data, one row per country (rows 3 to 134). Its only formula, `A1001`, holds an error (see below). |
| Benefits for existing childrenf | Effect of an averted unwanted birth on the schooling of existing children (`B7`). Feeds Model. Rows 10 to 46 are an alternative method that nothing else reads. |
| Maternal mortality calculations | Splits the maternal mortality ratio into deaths per birth, per abortion and per miscarriage. Feeds Model. |
| Mortality benefits due to impro | Reductions in infant, under-five and maternal mortality from better-timed births. Feeds Model. Rows 17 to 33 are an alternative method that nothing else reads. |
| Income effects | Effect of contraception on household income (`B6`) and of schooling on income (`B29`, `B30`). Feeds Model. |
| Household size | Typed household sizes for 18 countries and their median. Feeds Model, Heterogeneity across locations and Benefits for existing childrenf. |
| Maternal morbidity | DALYs lost per birth. Feeds Model. |
| Subjective well-being studies | What two studies of well-being would imply for the value of a year of contraception. A comparison only: nothing reads it. |
| Willingness to pay studies | The same from willingness to pay. A comparison only: nothing reads it. |
| Comparisons to other outcomes | Sets the result beside the value of other outcomes. Maternal morbidity reads four of its disability weights. |
| SMC CEA w reduced resources | Tests how much a model of seasonal malaria chemoprevention would change if averted deaths left fewer resources for siblings. Nothing reads it. |
| Lives that dont occur due to MC | Lets a reader enter a value for lives that do not occur because of contraception, with three worked examples. Nothing reads it. |

**Output cells:** `Model!B106` (units of value per year of modern contraception), `Model!B120:B121` (the same as multiples of GiveWell's benchmark, at $30 and $60 per year of contraception) and `Heterogeneity across locations!B154:J154` (the $30 multiple for low-income countries and each country). Use `--watch 'Model!B106' 'Model!B120:B121' 'Heterogeneity across locations!B154:J154'` with `recalc.py`.

## Things to know

- `Heterogeneity across locations`: column B is the low-income-country average and mostly reads Model. C to J are Nigeria, Malawi, Indonesia, Burkina Faso, Togo, DRC, Chad and Sierra Leone.
- The benchmark is 0.00333 units of value per dollar (`Model!B118`), typed again in `Heterogeneity across locations` row 152 and in `SMC CEA w reduced resources` row 48.
- `Uncertainty analysis` takes its labels and the six varied parameters from Model, but many of its other parameters are typed again in its column B. Changing one of those in Model does not change it there.
- In `Uncertainty analysis` and `Heterogeneity across locations`, the sheet says that orange marks a parameter that was changed relative to Model. The snapshot does not show colours.
- In `Model` rows 133 to 136 the 25th and 75th percentiles take a figure from `Uncertainty analysis` and add or subtract a typed amount. Column E calls them guesstimates.
- The lookups in the two survey-based tabs use column numbers of `AIU 2019 data`: 7 is `wra` (women aged 15 to 49), 21 `upreg`, 44 to 47 the shares of unintended pregnancies by method used, 67 `modmethods`, 82 `tradmethods`, 83 `nomethod` and 84 `noneed`. Row 1 of the data holds these short names and row 2 the full ones.
- Three named ranges appear in formulas:
  - `AIU2019Headers` is `'AIU 2019 data'!$A$1:$OJ$1`
  - `AIU2019_data` is `'AIU 2019 data'!$A$1:$OJ$134`
  - `CountryAdjustedPregnanciesAverted` is `'Adjusted pregnancies averted mo'!$A$17:$Q$36`
- The formulas that use them do so through `QUERY`, which `recalc.py` cannot evaluate, so they keep their stored values: `Heterogeneity across locations!C2:J3` and `Adjusted pregnancies averted mo!B18:C35`. So a change to the number of pregnancies averted (`Model!B4` or anything behind it) moves column B of the heterogeneity tab, but leaves row 2 of the country columns where it was. Their results are then not to be relied on. The formulas are written out in the view; to test one, set the cells to an ordinary formula that does the same.
- `AIU 2019 data` has no units: it is pasted data. Its one formula, in `A1001`, shows `#REF!`. It asks for a tab, `Sheet23`, that is not in the workbook. No result depends on it.
- `Lives that dont occur due to MC!B6` is left as text for the reader to replace, so `B7:B9` show text, not numbers.
- `recalc.py` reproduces 4,172 of the 4,225 formulas exactly. The other 53 are the ones above and keep their stored values.
- `sources/` holds snapshots of 16 public spreadsheets this workbook cites. **Two more are not public**, listed at the end of `sources/README.md`: the deworming model cited for the household resource-sharing multiplier (`Model!B25`, repeated in `Uncertainty analysis!B27`), and the secondary school vouchers BOTEC cited for two adjustments (`Income effects!B23:B24`). A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- Several of the cited workbooks are targets of their own (`givewell-maternal-newborn-care`, `givewell-clubfoot`, `givewell-support-moral-weights`, `givewell-support-givedirectly-cash`). An error inside one of them belongs there.
