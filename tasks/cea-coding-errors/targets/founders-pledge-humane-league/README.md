# Target: Founders Pledge, THL_cost-effectiveness analysis (The Humane League, November 2018)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1kqg-bpZh7wWakeFDBGB2D0IhV1Z2a8_WDEXSv84MUDw
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what The Humane League (THL) achieved per dollar with its corporate campaigns from 2015 to 2018: cage-free eggs, better welfare for broiler chickens, and an end to chick culling.
- It is linked from the cause area report [Corporate Campaigns for Animal Welfare](https://www.founderspledge.com/downloads/fp-animal-welfare) (PDF, November 2018), which quotes the result as roughly 10 hen-years per dollar. It reflects the judgement of that time.

## Orientation

| Tab | Role |
|---|---|
| Summary sheet | Costs, benefit per bird, birds affected, how many years THL brought each policy forward, the chance that companies follow through, and the result. |
| THL campaigns 2015-8 | Lists of the companies in each group of campaigns, case studies of how many birds some of them affect, and an estimate for the whole group. Feeds the bird numbers in `Summary sheet!B17:B18` and the campaign counts in `B45:B46`. |

**Output cells:** `Summary sheet!B37`, hen-years of shift from battery cages to aviaries (or the equivalent for other birds) per US dollar spent. `Summary sheet!B40:B42` split it by policy, and `B48` is a rough figure for the broiler campaigns alone. Use `--watch 'Summary sheet!B37:B48'` with `recalc.py`.

## Things to know

- `THL campaigns 2015-8` has four blocks: US cage-free (rows 1 to 156), international cage-free (158 to 261), US broilers (263 to 328) and international broilers (330 to 367). Each lists companies by year in side-by-side columns, then the case studies, then an "Estimate".
- The estimates scale the case studies up by the ratio of campaigns to case studies. Campaigns are counted with `COUNTIF(..., "*")` over the lists of names, so a missing or extra name changes the result.
- For the UK the scaling is different: the case study is taken to be an entered share of the total effect.
- Some birds affected are worked out from revenue, by comparison with a similar company.
- Labels often say "hens" for broiler chickens.
- In `Summary sheet`, the benefit per bird is given twice (rows 9 to 13 and 20 to 23). The result reads the second block.
- Many inputs in `Summary sheet` are labelled "subjective input, see report".
- `recalc.py` reproduces 271 of the 272 formulas exactly. The other, `THL campaigns 2015-8!E311`, is a long quotation that it cannot read as a formula. It keeps its stored text, and nothing depends on it.
- `sources/` is empty: the workbook cites web pages, emails and Guesstimate models, not public spreadsheets.
