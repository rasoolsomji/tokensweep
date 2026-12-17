# Target: Supplemental intervention-level adjustments (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1UFFeXbEEFZVw1Hb3kpzDHuD77T4rhMQhEUxYRyX2gyU
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

GiveWell's percentage adjustments for effects its models leave out (side effects, general equilibrium effects and so on), one tab per programme.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!H212` | 0.02 | `ITNs!M13`, `ITNs!M18` |
| nets | `Inputs!H214` | 0.025 | `ITNs!M15` |
| nets | `Inputs!H220` | -0.02 | `Immunizations!M18`, `ITNs!M21` |
| vitamin A | `Inputs!H204` | 0.06 | `VAS!M10`, `Deworming!M9` and 2 more |
| vitamin A | `Inputs!H205`, `Inputs!H207` | 0.09 | `VAS!M11`, `VAS!M13` and 6 more |
| vitamin A | `Inputs!H206` | 0.03 | `VAS!M12`, `SMC!M18` and 1 more |
| vitamin A | `Inputs!I208:AK208` | 0.18 | `VAS!M14` |
| vitamin A | `Inputs!H210` | 0.015 | `VAS!M15` |
| vitamin A | `Inputs!H211` | -0.1 | `Cash!M10`, `Deworming!M17` and 1 more |
| New Incentives | `Inputs!H300`, `Inputs!H306` | 0.06 | `Immunizations!M12`, `Immunizations!M14` and 2 more |
| New Incentives | `Inputs!H301` | 0.007 | `Immunizations!M16` |
| New Incentives | `Inputs!H302` | -0.05 | `Immunizations!M20` |
| New Incentives | `Inputs!H304` | 0.05 | `Immunizations!M23`, `ITNs!M20` and 2 more |
| New Incentives | `Inputs!H307` | 0.125 | `Immunizations!M13` |
| New Incentives | `Inputs!H308` | 0.036 | `Immunizations!M15` |
| New Incentives | `Inputs!H309` | 0.04 | `Immunizations!M17`, `Immunizations!M15` and 5 more |
| New Incentives | `Inputs!H310` | -0.02 | `Immunizations!M18`, `ITNs!M21` |
| New Incentives | `Inputs!H311` | -0.04 | `Immunizations!M19`, `Deworming!M16` and 4 more |
| New Incentives | `Inputs!H312` | 0.035 | `Immunizations!M22`, `Deworming!M11` |

**Output cells** (pass to `recalc.py --watch`): `ITNs!M13`, `ITNs!M15`, `Immunizations!M18`, `VAS!M10`, `VAS!M11`, `VAS!M12`, `VAS!M14`, `VAS!M15`, `Cash!M10`, `Immunizations!M12`, `Immunizations!M16`, `Immunizations!M20`, `Immunizations!M23`, `Immunizations!M13`, `Immunizations!M15`, `Immunizations!M17`, `Immunizations!M19`, `Immunizations!M22`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Deworming | 36 formulas, 125 cells | - |
| Immunizations | 36 formulas, 150 cells | - |
| ITNs | 30 formulas, 127 cells | - |
| SMC | 30 formulas, 127 cells | - |
| Cash | 12 formulas, 59 cells | - |
| VAS | 24 formulas, 112 cells | - |

Pasted data or text, no calculations: Key (39 cells).

## Things to know

- Many numbers are judgements. Their size is not for you to question; the arithmetic that combines them is.
- The chemoprevention model links an older version marked outdated (`targets/givewell-smc/sources/1YgMgML21R`).
- `recalc.py` reproduces all 168 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
