# Target: Founders Pledge, Mass Media BOTECs (November 2022)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1fNW_Vptr0xLh88p4AxADyd1k5iglqdy8GZxBamlLNEs
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Four separate back-of-the-envelope calculations (BOTECs) of radio campaigns: two real programmes, Family Empowerment Media (FEM) in Kano, Nigeria, and Development Media International (DMI) in Burkina Faso, and two hypothetical ones.
- It is linked from [Mass media interventions](https://www.founderspledge.com/research/mass-media-interventions) (22 November 2022), which quotes results of 4 to 32 times GiveDirectly.

## Orientation

| Tab | Role |
|---|---|
| FEM Family Planning (Kano, Nige | FEM's family planning campaign: fewer births, so fewer maternal deaths and fistulas. |
| DMI childhood mortality | DMI's campaign as tested in a trial in Burkina Faso: more treatment of diarrhoea, lower respiratory infections and malaria in children under five. |
| Hypothetical anti IPV campaign | An imagined campaign against intimate partner violence, with reach and cost borrowed from the FEM work. |
| Hypothetical anti-alcohol campa | An imagined campaign against drinking, with reach and cost borrowed from the FEM work and disease burden from Gabon. |

The tabs do not read each other. Where one uses a figure from the FEM work, it is typed.

**Output cells:** one per tab, each a multiple of GiveDirectly's cash transfers ("GDX"): `FEM Family Planning (Kano, Nige!B55`, `DMI childhood mortality!B88`, `Hypothetical anti IPV campaign !B30` and `Hypothetical anti-alcohol campa!B35`. Use for example `--watch 'DMI childhood mortality!B88'` with `recalc.py`.

## Things to know

- Tab names are cut off at 31 characters by the export, and `Hypothetical anti IPV campaign ` ends in a space. Copy the names exactly as above when passing them to a tool.
- Every tab has the same shape: inputs, then three scenarios for how long the effect lasts (one year or the length of the show; four years with strongly diminishing effects; eight years), each with a result. The output is the average of the three, weighted by the probabilities entered for them.
- The longer scenarios use `PV` with a high "discount rate" (up to 60%) to represent an effect that fades, as the notes beside them say.
- Value is counted in WELLBYs. The conversions (WELLBYs per DALY, per death) and GiveDirectly's dollars per WELLBY are typed inside the formulas, not held in one place.
- Many inputs are labelled as subjective estimates or rough guesses. Column E gives the reasoning; in the FEM tab, column I lists assumptions and limitations.
- `recalc.py` reproduces all 81 formulas exactly.
- `sources/` is empty. The one spreadsheet this workbook cites, for the disability weights in `DMI childhood mortality` rows 3, 7 and 13, has been deleted. Those values cannot be checked against their source: do not call them stale or mistyped on the ground that `whence.py` finds nothing.
