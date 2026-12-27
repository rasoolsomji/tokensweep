# Target: Ambitious Impact, "2025 - W - #13: Promoting access to effective pain relief in palliative care in LMICs CEA"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/156-AVQqVeM0eBu9lovsOgWAW_pdGzvf1fTaUj9XUB4E
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a new charity would achieve by persuading a government to let palliative care patients have opioid pain relief, and by helping to supply it. It covers ten countries: India, Nigeria, Lesotho, Eswatini, Zambia, Mozambique, Tanzania, Malawi, Ethiopia and Kenya.
- It is linked from Ambitious Impact's report "Improving access to pain relief for people in palliative care in LMICs" (https://zenodo.org/records/18242079).

## Orientation

| Tab | Role |
|---|---|
| Assumptions & Guidance | Shared inputs, all typed: discount rates, inflation factors to 2023 dollars, standard costing adjustments. Feeds Costing, Effects and Results. |
| Driver Tree | Diagram of the model in words. No formulas, so no units. Its notes explain where several inputs come from. |
| Results | Cost per DALY averted by country, before and after adjusting for chance of success. |
| Costing | Costs at full scale by country: staff and overheads, laboratories, training, opioids. |
| Effects | DALYs averted per patient (pain relief, effect on the household, side effects), then per country over 6.5 years. |
| Reach | Population, patients in need, and additional patients treated, by country. Feeds Costing and Effects. |
| Tractability & Counterfactuals | Chance of success, chance that change would come anyway, and years to reach full scale. |
| OLD - Costing | Earlier version of Costing with other countries. Many cells show `#REF!`. Read by no other tab. |
| OLD 2023 CEA | Unfilled copy of an older template. Read by no other tab. |
| Relevant GBD Weights 2023 | 188 disability weights chosen as relevant to palliative care, pasted. The average in `D2` feeds Effects. |
| GBD Weights 2023 (hidden) | Full list of disability weights, pasted. Effects reads one cell (`D1897`). No formulas, so no units. |
| Initial Lesotho Example (hidden) | First draft for one country, marked "no longer relevant" by the author. Read by no other tab. No units. |
| Grouped GBD Weights 2023 (hidden) | The same kind of list as GBD Weights 2023. Read by no other tab. No units. |

**Output cells:** `Results!F10:P10`, US dollars (2023) per DALY averted, adjusted for chance of success. Column F is the average of the ten countries, columns G to P are the countries in the order above. Row 11 gives DALYs per $1,000. Use `--watch 'Results!F10:P10'` with `recalc.py`.

## Things to know

- In row 10 lower is better. The results are costs per DALY, not multiples of a benchmark.
- The average in `Results!F10` is not the average of the country results. It divides average cost by average benefit, so large countries weigh more.
- In the model tabs column F holds the value shared by all countries, or the average where countries differ. A dash in columns G to P means that the shared value is used.
- `OLD - Costing` has only six countries, and its columns do not line up with those of the current tabs.
- Costs and benefits are both discounted for the years it takes to reach full scale, as `(1 - rate)^years`. `Effects` row 32 adds up 6.5 years of benefits with the spreadsheet's `FV` function and a negative rate.
- `Tractability & Counterfactuals` is applied only in rows 10 and 11 of Results, except for the years to full scale, which Costing and Effects also use.
- The notes on cells (`snapshot/notes/`) carry much of the reasoning. Look there before you judge an input unexplained.
- The hidden lists of disability weights have no view file. Read them with `rows.py`, `lookup.py` or `grep` on `snapshot/cells/`.
- `recalc.py` reproduces 539 of the 540 formulas exactly. The other one, in `OLD 2023 CEA`, keeps its stored value.
- `sources/` holds snapshots of 2 public spreadsheets this workbook cites: an earlier estimate for the same idea (cited for `Costing!D21`) and Ambitious Impact's "YLL Calculation" (cited for the table at `Assumptions & Guidance!A25`). **2 more are not public**, listed at the end of `sources/README.md`. They are linked in `Assumptions & Guidance!A98` and `A110`, and one is the "Big Costing Sheet" behind two values in `OLD - Costing`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
