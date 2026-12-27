# Target: GiveWell's CEA of Malaria RDT Procurement [CHAI, Nigeria] (July 2025) (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1rReve_909lnjR47kUbezN5gtEsA7S53K3V-CL2EAzXI
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of buying malaria rapid diagnostic tests (RDTs, also written mRDTs) for health facilities in Nigeria, through the Clinton Health Access Initiative (CHAI). A test result changes who is given malaria drugs (ACTs) and who is treated for something else.
- It is linked from GiveWell's page on the grant, [CHAI, Malaria RDT Emergency Procurement](https://www.givewell.org/research/grants/CHAI-Malaria-RDT-Emergency-Procurement-in-Nigeria-July-2025).

## Orientation

| Tab | Role |
|---|---|
| Simple BOTEC | A one-page restatement of the model. Its grant size, overhead rate and cash benchmark are typed again; the rest comes from Main. |
| Main | The model, in one column (`C`, Nigeria): tests bought, true malaria cases, treatment with and without tests, deaths averted, income effects, adjustments, result. |
| Sensitivity analyses | The Main calculation repeated in columns C to U, one scenario per column. No other tab reads it. |
| ACT stock savings | Two ways of valuing the malaria drugs saved by testing (`C24` and `C57`). Main uses their average. |
| CFRs | Malaria cases, deaths and case-fatality rates (CFRs) for Nigeria, thirteen states and West Africa. Feeds Main and Sensitivity analyses. |
| GBD 2021 | Pasted Global Burden of Disease data for 2021, in rows 2 to 325. Feeds CFRs, Main and Sensitivity analyses. |
| GW adjustments | Averages of the adjustments in four other GiveWell models, weighted by typed shares. Feeds Main. |

**Output cells:** `Main!C2`, cost-effectiveness in multiples of GiveDirectly's cash transfers (13.5; row 155 holds the calculation); `Main!C120`, dollars per death averted (1,520); `Simple BOTEC!C19`, the restated result (13.6); `Sensitivity analyses!F3:U3`, the result in each scenario. Use `--watch 'Main!C2' 'Main!C120' 'Simple BOTEC!C19' 'Sensitivity analyses!F3:U3'` with `recalc.py`.

## Things to know

- Column B of Main gives each row's type (input, calc, feed, supp). Column D gives the source or reasoning. Many inputs are marked "GiveWell guesstimate".
- **In Sensitivity analyses, columns C to E (Nigeria, Kaduna, Katsina) are an older setup.** They have their own typed budget and test cost, and end in `#REF!` because they read a tab, "Supplementary calcs", that is no longer in the workbook. Nothing else reads them.
- In the same tab, column F ("PMI average") is the base for the scenarios. It follows Main, but takes the first of its two case-fatality estimates from the average of eleven states (`CFRs!B94` and `B114`) instead of all Nigeria, so `F3` differs from `Main!C2`. Columns G to U repeat F with the change named in row 2, usually a typed value.
- Row numbers in Sensitivity analyses do not match those in Main.
- In CFRs, column B is from the Global Burden of Disease project, column C from the World Malaria Report for West Africa, and column D from the Malaria Atlas Project "as sense check only". Nothing reads column D.
- Main and CFRs use the Google-only function `FILTER` to look up GBD 2021 by age, place, measure and unit. To look something up: `python3 tools/lookup.py targets/givewell-malaria-rapid-tests 'GBD 2021' 'Nigeria' 'Under 5' 'Prevalence'`.
- Rows 327 to 338 of GBD 2021 are a list of state names. `C329:C338` are filled by the formula in `C328`. Nothing reads them.
- The figures in GW adjustments are typed, rounded to two decimals, from GiveWell's models of nets (ITNs), seasonal malaria chemoprevention (SMC), vitamin A (VAS) and New Incentives. The tab does not link to the versions used. Its row 27 (grantee-level factors) is not used in Main, which has its own figure with a reason in `D150`.
- `recalc.py` reproduces 1,988 of the 1,989 formulas exactly. The other one is `GBD 2021!C328` (`UNIQUE`), which keeps its stored value.
- `sources/` holds snapshots of 3 public spreadsheets this workbook cites. **Two more are not public**, listed at the end of `sources/README.md`: GiveWell's model of RDT and ACT subsidies, cited for the effectiveness of ACTs (`Main!C40` and `C54`), and a workbook on malaria case-fatality rates cited in the note on `Sensitivity analyses!N2`. The CHAI cost documents and the pilot results are unpublished too. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
