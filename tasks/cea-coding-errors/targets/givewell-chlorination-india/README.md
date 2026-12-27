# Target: In-line Chlorination CEA (Evidence Action, India), 2023 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1aRjyAdYGdZ6N1_AvEU50sj_-LpVTjoGoN_5JasR-uYI
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a GiveWell grant to Evidence Action to scale up in-line chlorination (ILC, devices that dose chlorine into village water tanks) in Andhra Pradesh and Madhya Pradesh. It adds the value of three knock-on effects: a follow-up grant in the same states, uptake by governments in other states, and later grants in other states.
- It is linked from GiveWell's page on the grant, [Evidence Action, Scale-Up of In-Line Chlorination in India](https://www.givewell.org/research/grants/evidence-action-in-line-chlorination-india-september-2023).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, defines terms, units and the "type" labels, and lists the GiveWell analyses behind the model. No calculations, no units. Read it first. |
| Simple CEA | A shortened restatement of the model, pulling from Main CEA, ILC benefits, Program costs and Inputs. Columns I and J hold typed 25th to 75th percentile ranges. |
| Main CEA | The model. Four blocks, one per benefit stream (rows 7, 35, 62 and 83), each ending in a cost-effectiveness figure. Rows 2 to 6 collect the four and add them up. |
| Program reach | People reached per year, with and without the programme, in four blocks that match the benefit streams (rows 38, 89, 135 and 271). Feeds Main CEA and Program costs. |
| Program costs | Expected budgets per year for the first grant, the follow-up grant and grants in other states. Feeds Main CEA and Simple CEA. |
| ILC benefits | Deaths and illness averted and later income gained, in units of value per 100,000 people reached, by state. Feeds Main CEA and Simple CEA. |
| External validity | How far mortality causes, water contamination and use of chlorinated water differ between the trials and each state. Feeds ILC benefits. |
| Inputs | Entered values, with the source in column AL and reasoning in column AM and in cell notes; some values computed from Source data. Feeds all the tabs above. |
| Source data | About 625,000 pasted cells: GBD estimates by Indian state and a table of the government's piped-water schemes (Jal Jeevan Mission, JJM). No formulas, so no units. See below for how to search it. |

**Output cells:** `Main CEA!H6`, the cost-effectiveness of the grant in multiples of GiveDirectly's cash transfers, and `Main CEA!H2:H5`, the four benefit streams it adds up. `Simple CEA!H33` restates the total. Use `--watch 'Main CEA!H2:H6'` with `recalc.py`. A run takes about half a minute or more, because of the size of Source data.

## Things to know

- **Searching Source data.** It has no file in `snapshot/view/`. Use `python3 tools/lookup.py $T 'Source data' 'Rajasthan' 'Enteric infections' 'Under 5' '2019'`, which prints the rows holding all the given texts, or `tools/rows.py` for a few rows by number. Five tables stand side by side, with titles in row 2 and headers in row 3:
  - B to M: deaths from all causes, by state, age and year, 2013 to 2019 (to row 25826);
  - O to Z: deaths from enteric infections, same layout (to row 25826);
  - AB to AM: years lived with disability from enteric infections, 2019 (to row 96);
  - AO to AX: share of under-5 deaths due to enteric infection (to row 363);
  - AZ to BL: JJM household connections by state, for single-village (SVS) and multi-village (MVS) schemes (to row 35).
- **State columns are not the same on every tab.** Overall is column H on Main CEA, Program reach, Program costs, External validity and Inputs, and the states run from I (Andhra Pradesh) to AJ. In ILC benefits everything sits one column to the left (overall in G, states H to AI). In Simple CEA the states run from K to AL.
- **Columns change meaning inside a tab.** Below the yearly headers in Program reach (rows 38, 89, 135 and 271) and Program costs (rows 5, 24 and 42), column I is Year 1, J is Year 2 and so on. There the states are in the rows.
- Main CEA rows 86 to 109 compute every other state, but the overall column uses only Rajasthan, Bihar and Uttar Pradesh (columns K, W and AI). The note on `C86` says why.
- The cost-effectiveness of each stream is divided by the expected spending of the first grant (`Main CEA!H13`), so the four figures add up.
- `Main CEA!H77` is a typed cost taken from unpublished estimates; its note explains it.
- **Labels showing `#NAME?`.** 109 label cells build a link with a custom function (`buildUrl`) that does not exist outside the original sheet. Nothing is calculated from them. The formula's last argument, for example `Inputs!E282`, is the cell with the real label.
- **Values filled by an array formula.** Some rows are filled by one `TRANSPOSE` in their first cell, so the others look typed. They are `Main CEA` rows 65, 66 and 86 to 89, `Program costs` rows 8, 27 and 45, and in `Program reach` rows 42, 45, 46, 57, 58, 93, 96, 97, 108, 109, 139 to 190, 194, 195, 198, 199, 202, 203, 275 and 307 to 309.
- **`recalc.py` does not carry a change through those `TRANSPOSE` rows.** They keep their stored values, so a change in, say, `Program reach!H279` does not reach `Main CEA!K87`. To measure such an effect, set the receiving cells yourself as well.
- A dash (`-`) is used as text for "not applicable".
- Column G (F in ILC benefits) holds a "type" tag for each row (`input`, `calc`, `supp`, `main`, `feed`); the Key tab defines them.
- `recalc.py` reproduces 9,262 of the 9,488 formulas exactly. Ten more, all for Andhra Pradesh and all built on `Inputs!I39`, differ in the seventh digit because that stored value is rounded. The other 216 use functions it does not support and keep their stored values: the 109 labels, 81 `TRANSPOSE` formulas, and the 26 `FILTER` formulas in `Inputs` row 39, which read the JJM table.
- `sources/` holds snapshots of all 11 public spreadsheets this workbook cites. Many inputs cite unpublished documents instead: Evidence Action's coverage and reach estimates, its policy scenarios (`Inputs` rows 42, 51 to 67, 85 to 116 and 124 to 130) and GiveWell's water quality comparison (rows 175 and 177). They cannot be checked against their source: do not call them stale or mistyped on the ground that `whence.py` finds nothing.
