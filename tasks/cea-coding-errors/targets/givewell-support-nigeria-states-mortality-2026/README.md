# Target: [Nigeria orphan states] GW's subnational counterfactual mortality calculations [public]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1ipbxHxnFweP6J-V69Jsw8qUqJ-1-WJaJeQqoEGlu8Sc
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria mortality, incidence and population for Nigerian states, from GBD 2023 and GBD 2021, for the state columns of the nets model.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!N131` | 0.0031444 | `Nigeria 2023!U20` |
| nets | `Inputs!Q131` | 0.0051 | `Nigeria 2023!AE20`, `Abia adjustment!B2` |
| nets | `Inputs!R131`, `Inputs!S131`, `Inputs!T131` | 0.0028 | `Nigeria 2023!AH20`, `Borno adjustment!B2` and 3 more |
| nets | `Inputs!U131`, `Inputs!X131` | 0.0032 | `1-59 month malaria mortality ra!D2`, `Nigeria 2023!AL20` and 6 more |
| nets | `Inputs!V131` | 0.0042 | `Nigeria 2023!AJ20` |
| nets | `Inputs!W131` | 0.0029 | `Nigeria 2023!AK20`, `Nigeria 2023!V20` and 5 more |
| nets | `Inputs!Y131` | 0.0041 | `Nigeria 2023!AM20` |
| nets | `Inputs!Z131` | 0.0027 | `1-59 month malaria mortality ra!E2`, `Nigeria 2023!AN20` and 3 more |
| nets | `Inputs!AA131` | 0.0026 | `GBD 2021 Nigeria w comparison!O13`, `Nigeria 2023!AO20` and 7 more |
| nets | `Inputs!AB131` | 0.0033 | `1-59 month malaria mortality ra!C2`, `Borno adjustment!C7` and 5 more |
| nets | `Inputs!T139` | 843151.73 | `Nigeria 2023!AH11` |
| nets | `Inputs!X139` | 996089 | `Nigeria 2023!AL11` |
| nets | `Inputs!Z139` | 375520 | `Nigeria 2023!AN11` |
| nets | `Inputs!Q147`* | 3634.4609 | `Nigeria 2023!AE16` |
| nets | `Inputs!R147`* | 2554.8911 | `Nigeria 2023!AF16` |
| nets | `Inputs!S147`* | 276.22874 | `Nigeria 2023!AG16` |
| nets | `Inputs!T147`* | 2476.1003 | `Nigeria 2023!AH16` |
| nets | `Inputs!U147`* | 1565.6044 | `Nigeria 2023!AI16` |
| nets | `Inputs!V147`* | 936.02016 | `Nigeria 2023!AJ16` |
| nets | `Inputs!W147`* | 1755.67 | `Nigeria 2023!AK16` |
| nets | `Inputs!X147`* | 3373.567 | `Nigeria 2023!AL16` |
| nets | `Inputs!Y147`* | 6733.6341 | `Nigeria 2023!AM16` |
| nets | `Inputs!Z147`* | 1060.8685 | `Nigeria 2023!AN16` |
| nets | `Inputs!AA147`* | 1659.3331 | `Nigeria 2023!AO16` |
| nets | `Inputs!AB147`* | 1652.9184 | `Nigeria 2023!AP16` |
| nets | `Inputs!AC147`* | 2178.3905 | `Nigeria 2023!AQ16` |
| nets | `Inputs!I170`*, `Inputs!I171`* | 22099.7 | `Chad!G45` |

\* The row does not cite this workbook, but the number has enough digits that a chance match is unlikely.

Typed on rows that cite this workbook but matching nothing in it: `givewell-itn-2026` Inputs!O131, `givewell-itn-2026` Inputs!N139, `givewell-itn-2026` Inputs!O139. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Nigeria 2023!U20`, `Nigeria 2023!AE20`, `Nigeria 2023!AH20`, `1-59 month malaria mortality ra!D2`, `Nigeria 2023!AJ20`, `Nigeria 2023!AK20`, `Nigeria 2023!AM20`, `1-59 month malaria mortality ra!E2`, `GBD 2021 Nigeria w comparison!O13`, `1-59 month malaria mortality ra!C2`, `Nigeria 2023!AH11`, `Nigeria 2023!AL11`, `Nigeria 2023!AN11`, `Nigeria 2023!AE16`, and the others in the table.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Chad | 49 formulas, 272 cells. Not split into units here; see below | GBD estimates |
| 1-59 month malaria mortality ra | 9 formulas, 22 cells | Abia adjustment, Borno adjustment, Nigeria 2023 |
| Nigeria 2023 | 742 formulas, 809 cells | GBD 2023 |
| Abia adjustment | 3 formulas, 13 cells | Nigeria 2023 |
| Borno adjustment | 10 formulas, 20 cells | Nigeria 2023 |
| GBD 2021 Nigeria w comparison | 822 formulas, 966 cells | GBD 2023, GBD estimates |

Pasted data or text, no calculations: GBD 2023 (4,594 cells), GBD estimates (58,121 cells).

## Things to know

- The `Chad` tab is an exact copy of the one in `givewell-support-subnational-mortality-2024` and is audited there.
- `GBD 2021 Nigeria w comparison` sets the older estimates beside the newer.
- `recalc.py` reproduces all 1,635 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
