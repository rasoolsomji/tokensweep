# Target: GiveWell's CEA for SMC+VAS co-delivery by Malaria Consortium, October 2023 [updated July 2025 after Global Fund cuts 2025] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1my2WcUOm_5NLBBx8uUppLCUqMsabufTeTLNo_2A_5zE
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of adding vitamin A supplements (VAS) to Malaria Consortium's seasonal malaria chemoprevention (SMC) campaigns in eleven places in Nigeria. Two tabs added in 2025 look at one of them, Niger State, after a top-up grant in July 2025.
- It is linked from GiveWell's page on the grant, [Malaria Consortium, Co-Delivery of VAS and SMC](https://www.givewell.org/research/grants/malaria-consortium-VAS-SMC-nigeria-october-2023).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the sheets, defines terms, units and source labels, and links related analyses. No formulas. |
| June 2025 UPDATE Combined benef | A rough estimate for Niger State of the benefits of VAS and better SMC together, over both grants. Reads the next tab. |
| June 2025 UPDATE Simple CEA for | A short CEA for Niger State, VAS mortality benefits first, with 75% confidence intervals for two inputs. Reads column X of Main CEA. |
| Main CEA | The model: costs, children reached, deaths averted, later income, adjustments, final result. |
| Counterfactual mortality | Death rate among children aged 6 to 59 months without VAS, after allowing for deaths that SMC prevents. Feeds Main CEA. |
| External validity | How vitamin A deficiency and causes of death in each place compare with the trials (final row 227). Feeds Main CEA. |
| Inputs | Entered values with sources (`AL`) and discussion (`AM`), and figures drawn from GBD estimates. Feeds all the calculation tabs. |
| LeverageFunging | How other funders would act without the grant, in four scenarios (final rows 127 to 132). Feeds Main CEA. |
| GBD estimates | About 46,000 cells of pasted 2019 Global Burden of Disease data. No formulas, no units, no reading view. |
| Cost per child calculations | Target population and cost by state, expected coverage (`B29`), cost per child. Feeds Inputs, Main CEA and LeverageFunging. |

**Output cells:** `Main CEA!S3:AC3`, cost-effectiveness by state in multiples of GiveDirectly's cash transfers (row 147 holds the calculation); `June 2025 UPDATE Simple CEA for!I32`, the same for Niger State with 2025 figures (12.1); `June 2025 UPDATE Combined benef!B11`, Niger State with SMC benefits included (17.6). Use `--watch 'Main CEA!S3:AC3' 'June 2025 UPDATE Simple CEA for!I32' 'June 2025 UPDATE Combined benef!B11'` with `recalc.py`.

## Things to know

- **Only columns S to AC hold results.** They are ten Nigerian states and the Federal Capital Territory (FCT). The calculation tabs share one column layout, taken over from GiveWell's wider VAS model. Columns I to R and AD to AJ (other countries, Borno, Osun, Rivers, Taraba) are left from it. Their results show `#REF!`, and no result in S to AC reads those errors.
- Two columns are headed "Niger": Q is the country, X is Niger State in Nigeria.
- Column H, "All locations", holds values shared by all places. A dash means not applicable or no separate value for that place.
- The grant paid for Bauchi (one year) and Niger State (two years); see the notes on `Cost per child calculations!A49:A50`. The other states are modelled too.
- `sources/1FMx18d6pM` is GiveWell's October 2023 version of this workbook. In the tabs the two share (GBD estimates was not compared), the 2025 update changed five entries, all for Niger State: the grant size `Inputs!X8`, which now adds the July 2025 top-up of $409,540; `Main CEA!X10`; and the scenario probabilities `LeverageFunging!X35:X37`. The other places keep the 2023 figures. The two June 2025 tabs replace the old Simple CEA.
- The June 2025 Simple CEA has its own figures for children targeted (1.68 million) and for the share who would have had VAS anyway (40%), explained in column L. Row 33 shows the gap from Main CEA that results.
- In the Simple CEA, rows 34 to 65 are a mostly empty copy of a layout for another programme (it mentions nets). Nothing reads them.
- In Combined benef, the SMC figures (`B5`, `B6`) are typed from GiveWell's SMC model for Bauchi, a snapshot of which is in `sources/1De3ZnT2Co`.
- In Counterfactual mortality, rows 71 to 77 are another way of working out the death rate. Row 73 shows `#REF!`, and so does everything that depends on it. The Nigerian columns of Main CEA read row 69 instead.
- Capsules are assumed not to be donated: `Inputs` rows 11 to 15 read the "VAS not donated" block of Cost per child calculations. The "donated" figures there are an alternative.
- `Inputs` uses the Google-only function `FILTER` to look up GBD estimates. That tab holds six tables side by side (starting at columns B, M, X, AK, AX and BK). To look something up: `python3 tools/lookup.py targets/givewell-vas-smc-codelivery 'GBD estimates' 'Bauchi' 'Under 5' 'All causes'`.
- `recalc.py` reproduces 10,356 of the 10,361 formulas exactly. The other five keep their stored values: four imports in column R (Borno) and one link label. None affects columns S to AC.
- `sources/` holds snapshots of 22 public spreadsheets this workbook cites. **Three more are not public**, listed at the end of `sources/README.md`: GiveWell's analyses of coverage in the VAS trials (`Inputs` row 208) and of the internal validity adjustment (`Inputs` rows 154 and 209), and one cited in the note on `Inputs!I268`. Malaria Consortium's emails on population and costs are unpublished too. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
