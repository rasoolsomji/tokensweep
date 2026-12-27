# Target: GiveWell, Vouchers Water Quality CEA [February 2023] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1ssm_DfUz48fpfdOEELlCAtIcFQJvLxBhwZbCiVFOyRg
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of giving households with young children vouchers for free chlorine solution (WaterGuard), which they redeem at a clinic. It is a best guess for low-SDI countries as a group (SDI is the Global Burden of Disease project's socio-demographic index), not for one country.
- It is linked from GiveWell's report on [Chlorine Vouchers](https://www.givewell.org/international/technical/programs/chlorine-vouchers). The Start Here tab says "Published June 2023".

## Orientation

| Tab | Role |
|---|---|
| Start Here | General notes and links. It mentions "User inputs" and "Results" tabs, which this workbook does not have. |
| Moral weights | Value of averting a death, by place and age (rows 3 to 13), worked out from deaths by age pasted from row 92 on. Vouchers reads rows 3, 7 and 13 only. |
| Vouchers | The model, in one column (`B`): deaths averted under and over 5, illness, development effects, costs, adjustments, funging, result. |
| Baseline mortality | Death rates for areas served by Dispensers for Safe Water, and over-5 death rates by place. Vouchers reads only `D57`, the over-5 rate for low-SDI countries. |
| Mortality effect size | Pools five chlorination trials into one relative risk (`B12`). Feeds Vouchers and three adjustment tabs. |
| Adult mortality scaling factor | Share of over-5 deaths due to enteric infections, relative to the under-5 share. Vouchers reads column B, low-SDI countries. |
| Morbidity effect size | Relative risk of diarrhoea, adjusted for self-report bias. Feeds Vouchers. |
| Internal validity adjustment | Adjustments for bundled trial interventions and for over-5s, and the cap on the mortality effect (`B11`). Feeds Vouchers. |
| External validity adjustment | Combines the next two tabs. Vouchers reads only the two blocks headed "Vouchers" (`B6` and `B33`). |
| Deaths linked to water quality | Share of deaths due to enteric infections in the target places, against the trial settings. Rows 25 to 696 are pasted Global Burden of Disease data. |
| Adherence adjustments | Rise in water treatment expected from vouchers (rows 5 to 13), against that in the trials (`B117`). The rest covers dispensers (DSW) and in-line chlorination (ILC). |
| Vouchers U5s per HH | Average number of under-5s in a target household, from birth intervals and family sizes by country. Feeds Vouchers. |
| RFMF (inputs) for all countries | Typed cost-effectiveness figures for vouchers, DSW and ILC by country, with a weighted average. No other tab reads it. |
| Vouchers locations | Scales the Vouchers result to about 70 countries by death rates and enteric infections. No other tab reads it. |
| Vouchers costs | Cost per person whose household is offered a voucher (`B20`). Feeds Vouchers. |
| InclusionExclusion | An unfilled template for listing effects considered. No formulas. |

**Output cells:** `Vouchers!B125`, cost-effectiveness in multiples of cash transfers (14.5); `Vouchers!B60`, the same before adjustments and funging; `Vouchers!B136`, cost per life saved in dollars. `Vouchers locations!K4:K73` holds the rough figure for each country. Use `--watch 'Vouchers!B60' 'Vouchers!B125' 'Vouchers!B136' 'Vouchers locations!K4:K73'` with `recalc.py`.

## Things to know

- The workbook is built from GiveWell's model of ILC and DSW, and many rows for those programmes in Kenya, Uganda and Malawi remain. In External validity adjustment, rows 8 to 26 and 35 to 49 feed nothing. In Adherence adjustments, the vouchers block does use two of the counterfactual figures for Kenya (`B71` and `B97`).
- The benchmark is typed: 33.5 units of value per $10,000 given to GiveDirectly (`Vouchers!B59` and `B124`).
- On the Vouchers tab, Start Here says blue marks on-sheet calculations and yellow marks values from Moral weights. The reading view does not show colours.
- Costs are modelled, not taken from a budget. Column C of Vouchers costs labels many inputs as guesses and explains each one.
- Government cost per person (`Vouchers!B92`) is imported from another workbook that is not public. `Vouchers costs!B24` calculates the same figure here and holds the same value, but nothing reads it, so a change there does not move the result.
- The cap `Internal validity adjustment!B11` is also imported. Its source is in `sources/16BHcu3Cdi` (tab "Vouchers low SDI", `F15`) and matches. The cap does not bind at present.
- Vouchers locations covers countries with an SDI below 0.6. Its columns G to K scale the shares and the total in `P3:Q9`, which come from Vouchers. The mortality data were accessed in November 2021.
- The cost-effectiveness figures in RFMF (inputs) for all countries are typed from a workbook that is not public (link in `A1`). They are not the ones in Vouchers locations.
- The Google-only function `AVERAGE.WEIGHTED` is marked in the view as having only a stored result, but `recalc.py` does compute it.
- `recalc.py` reproduces 1,192 of the 1,194 formulas exactly. The other two are the imports above and keep their stored values.
- `sources/` holds snapshots of 13 public spreadsheets this workbook cites. **Four more are not public**, listed at the end of `sources/README.md`. They are cited at `Vouchers!B92`, at `RFMF (inputs) for all countries!A1`, and in the notes on `Adherence adjustments!B82:D82`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
