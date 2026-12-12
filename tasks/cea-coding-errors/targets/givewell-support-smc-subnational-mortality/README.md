# Target: GiveWell's analysis of subnational mortality rates for SMC, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1Eet9pIrYpjl6l_6NQz7jYKcupPKr6xiwIGDzmkeyLf0
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Earlier (2024) estimates of malaria mortality and incidence in chemoprevention areas.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!K109` | -0.2 | `South Sudan!B24` |

**Output cells** (pass to `recalc.py --watch`): `South Sudan!B24`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Chad | 81 formulas, 297 cells | - |
| Côte dIvoire | 77 formulas, 135 cells | - |
| DRC | 45 formulas, 77 cells | - |
| Mozambique | 15 formulas, 38 cells | - |
| South Sudan | 29 formulas, 82 cells | - |
| Uganda | 13 formulas, 38 cells | - |

## Things to know

- Largely replaced by `givewell-support-smc-malaria-burden`, which holds many of the same figures. The chemoprevention model still cites this one for two South Sudan and Côte d'Ivoire inputs.
- `recalc.py` reproduces all 260 formulas exactly.
