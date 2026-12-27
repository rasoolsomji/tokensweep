# Target: GiveWell, Family planning mobile outreach program BOTEC / CEA, 2026 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/13vtsw59btSpqPjpqEn9PmSMIX_Fq885T1S-7yh4NmUk
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- This model estimates the cost-effectiveness of mobile outreach teams that bring family planning services to communities in Sierra Leone and Nigeria. A note on `Main CEA!A10` says the analysis is at an early stage.
- GiveWell's page on [family planning mobile outreach](https://www.givewell.org/international/technical/programs/family-planning-mobile-outreach) links it.

## Orientation

| Tab | Role |
|---|---|
| Main CEA | The model, with sources in column D. Rows 2 to 15 hold costs and reach, 17 to 24 sense checks, 26 to 58 impacts and cost-effectiveness. Rows 61 to 76 ("Simple CEAs") reach the same result over the whole grant period in fewer steps. |
| Estimating counterfactual addit | Sierra Leone only. From client exit interviews: years of contraception per client visit (`D19`) and the share of those years that would not have happened without the programme (`B23`). Both feed Main CEA. |
| Sheet8 | The same tab for Nigeria, with the same layout. `D19` and `B23` feed Main CEA. |

**Output cells:** `Main CEA!B54:C54`, cost-effectiveness in multiples of GiveWell's benchmark, after leverage and funging, for Sierra Leone and Nigeria. `Main CEA!B76:C76` reaches the same two numbers through the Simple CEAs. `Main CEA!B35:C35` is the cost per additional year of contraception. Use `--watch 'Main CEA!B54:C54' 'Main CEA!B76:C76'` with `recalc.py`.

## Things to know

- In `Main CEA`, column B is Sierra Leone and column C is Nigeria. The two grants have different lengths: 30 months in Sierra Leone and 36 in Nigeria. Inputs typed for the whole grant are divided by 30 or 36 and multiplied by 12, so the two columns differ on purpose in those rows.
- Rows 3 to 58 are per year unless the label says otherwise. Rows 29 to 32 are marked "for narrative purposes" and do not feed the result.
- The benchmark is 0.00333 units of value per dollar (`Main CEA!B44:C44`).
- The value of a year of contraception (`Main CEA!B36:C36`) and the pregnancies averted per year (`B30:C30`) are typed from GiveWell's Valuing Contraception workbook. The notes on `B36` and `C36` give the exact cells. That workbook is a target of its own (`givewell-contraception-value`), and an error inside it belongs there. A copy is in `sources/`.
- Years of contraception are measured in couple-years of protection (CYPs). The note on `Main CEA!A10` explains why.
- Many cost, reach and interview figures come from an implementer and are marked "unpublished". No source for them is available here.
- `recalc.py` reproduces all 137 formulas exactly.
- `sources/` holds snapshots of the two public spreadsheets this workbook cites.
