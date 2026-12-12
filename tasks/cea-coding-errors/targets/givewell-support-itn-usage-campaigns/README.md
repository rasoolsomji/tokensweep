# Target: GW's analysis of ITN usage following mass campaigns, December 2024

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1-wDxFjmnXUlo8qdx7PAFvJ5ucr0h4c_2uIDBdgumZkQ
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

How many people use a net after a mass campaign: net use from DHS/MIS and MICS household surveys and from the Against Malaria Foundation's (AMF) own monitoring, combined into net use and people-per-net inputs for the nets model.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| nets | `Inputs!I24` | 0.68011 | `Aggregated estimates!E18` |
| nets | `Inputs!J24` | 0.645514 | `AMF monitoring data (copied fro!AA24`, `AMF monitoring data (copied fro!V8` |
| nets | `Inputs!K24`, `Inputs!M24` | 0.75403 | `Aggregated estimates!F18` |
| nets | `Inputs!L24` | 0.62 | `AMF monitoring data (copied fro!AA4`, `DHSMIS data!S14` and 4 more |
| nets | `Inputs!N24`, `Inputs!O24` | 0.72508 | `Aggregated estimates!H18` |
| nets | `Inputs!S24` | 0.7564 | `AMF monitoring data (copied fro!AA55`, `Aggregated estimates!K3` and 2 more |
| nets | `Inputs!T24` | 0.8273 | `DHSMIS data!U130`, `Aggregated estimates!F4` and 2 more |
| nets | `Inputs!U24` | 0.4538 | `DHSMIS data!S6` |
| nets | `Inputs!X24` | 0.7485 | `GW summary of DHSMISMICS data!G58` |
| nets | `Inputs!Z24` | 0.7289 | `AMF monitoring data (copied fro!Y33`, `AMF monitoring data (AMF spread!N50` |
| nets | `Inputs!AB24` | 0.5384 | `GW summary of DHSMISMICS data!P12` |
| nets | `Inputs!AC24` | 0.5676 | `Aggregated estimates!J3`, `GW summary of DHSMISMICS data!G16` |
| nets | `Inputs!I25` | 1.738 | `Aggregated estimates!E36`, `Aggregated estimates!K22` and 2 more |
| nets | `Inputs!J25` | 1.88525 | `AMF monitoring data (AMF spread!F28`, `AMF monitoring data (AMF spread!J60` and 1 more |
| nets | `Inputs!K25`, `Inputs!M25` | 1.8492 | `Aggregated estimates!F36` |
| nets | `Inputs!L25` | 1.81 | `AMF monitoring data (AMF spread!F89`, `AMF monitoring data (AMF spread!F76` and 10 more |
| nets | `Inputs!N25`, `Inputs!O25`, `Inputs!Q25` and 12 more | 1.7129 | `Aggregated estimates!H36` |
| nets | `Inputs!P25` | 1.77 | `AMF monitoring data (copied fro!S53`, `GW summary of DHSMISMICS data!H45` and 9 more |
| nets | `Inputs!I26`, `Inputs!K26`, `Inputs!L26` and 17 more | 0.12381 | `Aggregated estimates!D43`, `Aggregated estimates!D54` and 7 more |
| nets | `Inputs!J26` | 0.125503 | `DHSMIS data!AA131` |

Typed on rows that cite this workbook but matching nothing in it: `givewell-itn-2026` Inputs!Q24, `givewell-itn-2026` Inputs!R24, `givewell-itn-2026` Inputs!V24, `givewell-itn-2026` Inputs!W24, `givewell-itn-2026` Inputs!Y24, `givewell-itn-2026` Inputs!AA24. A row often cites several sources, so this alone is not a sign of an error.

**Output cells** (pass to `recalc.py --watch`): `Aggregated estimates!E18`, `AMF monitoring data (copied fro!AA24`, `Aggregated estimates!F18`, `AMF monitoring data (copied fro!AA4`, `Aggregated estimates!H18`, `AMF monitoring data (copied fro!AA55`, `DHSMIS data!U130`, `DHSMIS data!S6`, `GW summary of DHSMISMICS data!G58`, `AMF monitoring data (copied fro!Y33`, `GW summary of DHSMISMICS data!P12`, `Aggregated estimates!J3`, `Aggregated estimates!E36`, `AMF monitoring data (AMF spread!F28`, and the others in the table.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Aggregated estimates | 286 formulas, 501 cells | AMF PDMs, GW summary of DHSMISMICS data |
| GW summary of DHSMISMICS data | 434 formulas, 736 cells | DHSMIS data, MICS data |
| DHSMIS data | 1,424 formulas, 3,673 cells | - |
| MICS data | 146 formulas, 361 cells | - |
| AMF PDMs | 103 formulas, 220 cells | AMF monitoring data (AMF spread, AMF monitoring data (copied fro, Self-report adjustment |
| Self-report adjustment | 15 formulas, 36 cells | - |
| AMF monitoring data (AMF spread | 575 formulas, 1,107 cells | AMF monitoring data (copied fro |
| AMF monitoring data (copied fro | 1,032 formulas, 2,104 cells | AMF PDMs |

## Things to know

- `Aggregated estimates` is the result; the survey tabs feed `GW summary of DHSMISMICS data`, which feeds it.
- `recalc.py` reproduces all 4,015 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
