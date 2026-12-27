# Target: Community-based TB household contact management in India (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1rxsXvePnzCqNUUy9nEQx9af8Iuq6XKBbDgJvwXnCB3k
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of a two-year programme in Bihar and Uttar Pradesh, India. Health workers visit the households of people with tuberculosis (TB), screen children under five, and offer preventive treatment (TPT) at home or refer them to a health facility. Linked from GiveWell's page on the [October 2024 grant to CHAI](https://www.givewell.org/research/grants/clinton-health-access-initiative-tuberculosis-household-contact-management-june-2024) for the programme.

## Orientation

| Tab | Role |
|---|---|
| Simple CEA | A shortened restatement of Full CEA, with 25th to 75th percentile ranges beside it. One cell (`C7`) is read by Additional benefits. |
| Full CEA | The model: costs, children reached, uptake of preventive treatment and TB treatment, deaths averted, other benefits, leverage and funging, results. |
| Additional benefits | Two side calculations: benefits for household contacts aged 5 and over (`B10`, which feeds Full CEA), and benefits that might last after a handover to the government (not in the main result). |
| CFR estimation | Death rate from untreated TB in young children, adjusted for BCG vaccination. Feeds Full CEA. |
| Counterfactual TPT coverage | Share of children who would get preventive treatment without the programme, by state. Feeds Full CEA and Additional benefits. |
| Symptom-based screening | Share of children with TB disease or infection among those who screen positive and negative. Reads Full CEA and feeds it. |
| Age of death due to respiratory | Pasted deaths from respiratory disease in India by age, and the average age of death worked out from them. Feeds Full CEA. |
| Unit Cost Inputs | Entered costs of drugs and tests per person. Feeds Full CEA. |
| Data>> | A divider with no data. No units. |
| Moral weights | Entered values for averting a death, by age. Feeds Full CEA. |
| WHO estimates | Pasted TB notifications and cases for children under 5 in India, 2022, and the ratio between them. Feeds Full CEA. |
| Life expectancy | Pasted life expectancy at two ages in India. No formulas, and no tab reads it. |

**Output cells:** `Full CEA!B276:D276`, cost-effectiveness in multiples of GiveDirectly's cash transfers (row 3 repeats it), and `Full CEA!B281:D281`, cost per life saved. Use `--watch 'Full CEA!B276:D276' --watch 'Full CEA!B281:D281'` with `recalc.py`. `Additional benefits!B30` is a separate result that adds the possible lasting benefits.

## Things to know

- In `Full CEA`, column C is Bihar, column D is Uttar Pradesh, and column B is the two together. Inputs are entered in C and D. To test an input, change both: changing column B alone often does nothing.
- In rows 7 to 11, 14, 15, 26, 27, 51, 59 and 206 of `Full CEA`, column B holds a typed 0, shown as a dash, where a combined figure is not given. Nothing reads these zeros.
- Values per dollar are for spending by the implementer only (`Full CEA` row 41). Row 40 has the cost to all parties.
- Results are in multiples of the value of $100,000 given to GiveDirectly, typed in `Full CEA!B241:D241` (335). `Simple CEA!C18` has the same benchmark typed per dollar (0.00335).
- Many rows are labelled as being for sense-checking or for narrative purposes only. They do not feed the result.
- `Full CEA!C178:D180` show `#REF!`, because they read a tab, `Notifications by district`, that is not in the public workbook. They are sense-check rows and nothing else reads them. The heading in row 36 also mentions a `Non Commodity Cost` tab that is not in the workbook.
- In `Simple CEA`, columns D and E are typed text: ranges for the inputs and the cost-effectiveness over each range.
- Some cells use Google's `AVERAGE.WEIGHTED`. The view says that the export keeps only their stored result, but `recalc.py` does work them out.
- `recalc.py` reproduces all 633 formulas exactly.
- `sources/` holds snapshots of the two public spreadsheets this workbook cites.
