# Target: Threshold CEA: PATH Accelerator Grant for Malaria Vaccines [January 2025] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1x-1uXKKs89mHUW7Z3r3DyhUDD4ZoezNDJ-6lGcPm27Q
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model asks how much a grant to PATH, for technical help with malaria vaccine rollout, would have to raise vaccine coverage to reach GiveWell's cost-effectiveness threshold. It covers Burkina Faso, DRC, Mozambique, Nigeria and Uganda.
- **GiveWell says it is out of date.** The first row of the Key tab says it reflects GiveWell's understanding when it made the grant in March 2024.
- It is linked from GiveWell's page on the grant: https://www.givewell.org/research/grants/path-technical-assistance-to-support-malaria-vaccines-rollout-march-2024

## Orientation

| Tab | Role |
|---|---|
| Key | Says what the model is for and that it is out of date, describes the tabs, defines terms, units and type tags. No calculations. Read it first. Some tab names in it differ from the real ones: "Effects on mortality" is Effect on malaria mortality, and there is no "Counterfactual malaria" tab. |
| CEA | The model. One column per country (I to M), column H for totals and values shared by all countries. |
| Children vaccinated | Vaccine coverage each year from 2024 to 2029 with and without the grant, and the extra children vaccinated. Feeds CEA, Costs and Income increases. |
| Costs | Cost per extra child vaccinated, for PATH, domestic governments and Gavi. Feeds CEA and LeverageFunging. |
| LeverageFunging | How other funders respond to the grant. Feeds CEA. |
| Vaccine coverage | Typed coverage figures from the pilot programme (MVIP) in Malawi, Ghana and Kenya, with one calculated ratio per country. No formula elsewhere reads it. |
| Effect on malaria mortality | Malaria mortality at 5 to 59 months, effect of the vaccine on it, and indirect effects on people who are not vaccinated. Feeds CEA and Income increases. |
| Income increases | Long-term income gains from fewer malaria cases in childhood. Feeds CEA. |
| Inputs | Entered values, with the source in column O and links to analyses in column P and in cell notes; burden and population figures looked up from GBD estimates. |
| GBD estimates | Pasted disease-burden and population data for 2019, four tables side by side. No formulas. Feeds Inputs. |

**Output cells:** `CEA!I43:M43`, cost-effectiveness in multiples of GiveDirectly's cash transfers, one per country (row 4 repeats it). `CEA!I44:M44` (cost per life saved, in dollars) is a second headline figure. Use `--watch 'CEA!I43:M43'` with `recalc.py`.

## Things to know

- **This is a threshold analysis, so the result is an input.** The coverage rates with the grant for 2024 to 2026 (`Children vaccinated!I11:M13`) are typed values, chosen so that each country comes out at about 10 times cash (note on `Children vaccinated!E11`). A cost-effectiveness near 10 in every column is by design. The answer the model gives is the coverage gain needed, in `Children vaccinated` row 34.
- From 2027 the rates with the grant are set equal to those without it, also by design (notes on `Children vaccinated!E14` and `E23`). The one exception in form is `I14`, which is typed.
- A correction elsewhere in the model therefore shows up as a result above or below 10, with the coverage rates left as they are.
- Results are in multiples of GiveDirectly's value per dollar in `Inputs!H76` (`xcash`), not of the benchmark used in GiveWell's 2026 malaria vaccine models.
- The grant size is the real one, `Inputs!H8` (18,200,000), split between countries by the shares in `Inputs` row 9.
- Burkina Faso uses the RTS,S vaccine and the other four use R21, so its price per dose in `Inputs!I16` differs on purpose (note on that cell).
- A dash (`-`) is used as text for "not applicable".
- Column G of the model tabs holds a "type" tag for each row (`input`, `calc`, `supp`, `main`, `feed`); the Key tab defines them.
- `recalc.py` reproduces all 889 formulas exactly.
- `sources/` holds snapshots of 12 public spreadsheets this workbook cites. **One more is not public**, listed at the end of `sources/README.md`: the internal workbook behind the deaths averted by seasonal malaria chemoprevention in `Inputs` row 34. Some values also cite unpublished PATH documents (for example `Children vaccinated` row 8 and `Inputs` row 9). A typed value whose row cites one of these cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- Several of the cited workbooks are targets of their own (`targets/givewell-support-*`). An error inside one of them belongs there.
- `targets/givewell-malaria-vaccine-delivery` and `targets/givewell-gavi-malaria-vaccines` are later GiveWell models of the same vaccines and share many rows, though not the same structure.
