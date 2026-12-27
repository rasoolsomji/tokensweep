# Target: GiveWell, Uduma in-line chlorination CEA (February 2025) [public]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1aFQ8FqBV2TH34lLGqcelBTrLuJVsHg63gH9LgYB2r4M
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of adding in-line chlorination (ILC) to the rural water systems run by Uduma, a water service company, in Mali, Burkina Faso and Côte d'Ivoire.
- It is linked from GiveWell's page on a pilot grant, [Uduma, In-line Chlorination Pilot](https://www.givewell.org/research/grants/uduma-in-line-chlorination-pilot-november-2024). The workbook describes some costs as rough guesses or placeholders (see below).

## Orientation

| Tab | Role |
|---|---|
| Uduma simple CEA | A shortened restatement of the model per under-5 child, one column per country. Row 43 compares its result with Uduma CEA. |
| Uduma CEA | The model. Columns F to I are the Uduma programme, C to E are weighted averages of them, K to M are an older model of another programme for reference. |
| Uduma simple CEA (ITT) | Hidden, no units. Another version of the simple CEA; no other tab reads it. |
| Parameters -> | An empty divider. |
| Moral weights | Value of averting a death, by country and age. Rows 1 to 163 serve the Uduma countries, with GBD deaths by age pasted from row 64. Rows 166 on are an older block that serves the reference columns K to M. Also holds the value of cash transfers per dollar (`B3`). |
| Baseline mortality | Population shares and mortality rates by age group, and deaths averted at ages 5 to 14. Feeds Uduma CEA. |
| Mortality effect | Pools five chlorination trials into one relative risk (`B12`). Feeds Uduma CEA and the adjustment tabs. |
| External validity adjustments | Combines Water-linked mortality and Adherence adjustments, by country. Feeds Uduma CEA and the simple CEA. |
| Adherence adjustments | Rise in water treatment expected from Uduma's programme (rows 5 to 32), against that in the trials (`B110`). Rows 34 on work out the inputs from Evidence Action's programmes, surveys and the trials. |
| Water-linked mortality | Share of under-5 deaths due to enteric infections in each country, against the trial settings, averaged over three data sources. Pasted data from row 29 on. Feeds External validity adjustments and Over-5 mortality scaling. |
| Over-5 mortality scaling | Share of over-5 deaths due to enteric infections, relative to the under-5 share. Feeds Uduma CEA, Baseline mortality and Internal validity adjustments. |
| Morbidity effect | Relative risk of diarrhoea, adjusted for self-report bias, and pasted GBD illness rates. Feeds Uduma CEA. |
| Internal validity adjustments | Adjustments for bundled trial interventions and for over-5s. Feeds Uduma CEA. |
| LeverageFunging | How other funders respond to GiveWell's spending. Feeds Uduma CEA. |
| Uduma costs | Costs paid by GiveWell and by others, people served and costs per person, over ten years and over four. Feeds Uduma CEA, LeverageFunging and the simple CEA. |

**Output cells:** `Uduma CEA!C2:I2`, cost-effectiveness in multiples of unconditional cash transfers. `C2` is the overall figure; `G2:I2` are Mali, Burkina Faso and Côte d'Ivoire (row 113 holds the calculation). `Uduma simple CEA!I42:K42` restates the three countries. Use `--watch 'Uduma CEA!C2:I2'` with `recalc.py`.

## Things to know

- In Uduma CEA, column F is Mali counting only large piped systems, and G is all of Mali. Columns C to E average over places, weighted by GiveWell's ten-year cost (`Uduma costs` row 9). The notes on `D1` and `F1` explain the piped-system columns.
- **Columns K to M of Uduma CEA are not part of the result.** They are headed "DSW for reference" (Dispensers for Safe Water in Kenya, Uganda and Malawi). Many of their cells show `#REF!`, because tabs they once read are gone or an import fails. `Uduma simple CEA!H15` and `H38` read two cells there that still hold numbers.
- In the Uduma columns, income effects come from rows 41 to 53. Rows 56 to 67 hold another method; for those columns nothing reads its result, and only K to M use it.
- `Uduma simple CEA!I25:K25` also show `#REF!`. Nothing reads them.
- In Internal validity adjustments, the headers of rows 4 to 8 name Evidence Action's programmes, and rows 39 to 44 are imports that show `#REF!`. The Uduma columns read rows 11, 24 and 35.
- In Adherence adjustments, rows 49 to 59 are a second version of the counterfactual in rows 22 to 32. Nothing reads its result.
- Costs per person count GiveWell's spending only (`Uduma costs` row 18). The four-year versions in `Uduma costs` do not feed the result.
- Column G of Uduma costs gives the source of each row. It calls the monitoring costs a placeholder and the 15% share of operating costs a rough guess. Installation costs, device numbers, customers and operating costs come from unpublished Uduma figures.
- Mortality uses 2022 GBD figures; some populations are for 2021. The column headers say which.
- The Google-only function `AVERAGE.WEIGHTED` is marked in the view as having only a stored result, but `recalc.py` does compute it.
- `recalc.py` reproduces 1,551 of the 1,564 formulas exactly. The other 13 are imports from other workbooks (`IMPORTRANGE`) and keep their stored values. Only one of them feeds the result: `Moral weights!B3`, the value of cash transfers per dollar. Its source workbook is not in `sources/` here, but a snapshot is in `targets/givewell-iron-folic-acid/sources/18ROI6dRdK`, where `GiveDirectly!B87` holds the same value.
- `sources/` holds snapshots of 10 public spreadsheets this workbook cites. **Two more are not public**, listed at the end of `sources/README.md`: the mortality plausibility model behind `Internal validity adjustments!C39:C44`, and a water quality model behind `Uduma CEA!K106:M106`. Neither affects the Uduma columns. A typed value whose row cites one of those, or an unpublished Uduma figure, cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
