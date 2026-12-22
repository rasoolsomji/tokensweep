# Task: coding errors in cost-effectiveness spreadsheets

A cost-effectiveness analysis (CEA) is a large spreadsheet model, fed by smaller supporting workbooks whose results are copied into it by hand. This task looks for places where the spreadsheet does not do what its authors meant it to do: the mechanical slips that any big spreadsheet collects. It does **not** question the authors' judgement.

Run every command below from this folder (`tasks/cea-coding-errors/`), with `T=targets/<target>`. Put cell addresses in **single quotes**: inside double quotes the shell swallows the `$` signs in a formula.

## What counts

Report these:

| Category | Meaning |
|---|---|
| `wrong-reference` | A formula reads a different row, column or tab from the one its label and context call for. |
| `inconsistent-formula` | A formula differs from its neighbours in a row or column that should be uniform, with no reason given. |
| `range-error` | A `SUM`, `AVERAGE`, lookup or similar covers too many or too few cells. |
| `hardcoded-value` | A number is typed in where the model elsewhere computes or references it, and the two disagree or will drift. |
| `stale-value` | A stored or pasted value no longer matches the thing it is described as. |
| `unit-mismatch` | Percent against fraction, per year against per cycle, per 1,000 against per person, and so on. |
| `sign-error` | An adjustment applied in the wrong direction. |
| `double-count` | The same quantity enters a result twice, or an adjustment is applied twice. |
| `transcription-error` | An entered value contradicts its own note, its cited source as quoted in the sheet, or the same quantity elsewhere in the workbook. |
| `source-error` | (In a model target.) A typed value faithfully copies the workbook it cites, but the cited cell is itself a mechanical slip that you can demonstrate from that workbook alone (a sum that takes in a row it should not, a lookup on the wrong key). Name the target's cell in `cells` and quote the source cells in `evidence`. |
| `label-mismatch` | The calculation is right but the label describes something else, so that a reader would be misled about what the number is. |
| `logic-slip` | An `IF` or lookup whose condition cannot do what the surrounding text says, or a term of a formula built from the wrong factor. |
| `other` | A mechanical error that fits none of the above, including an input that is wired to nothing. |

Do not report these:

- Disagreement with a modelling choice, a parameter value, a moral weight or a data source.
- Anything a note in the workbook explains or acknowledges for that cell or row. A general note such as "this section will be filled in later" does not excuse a wrong reference inside the section.
- Formatting, spelling, layout, or a row-type or unit tag that is merely imprecise.
- A typed value that faithfully copies the workbook its row cites, on the grounds that you would have used a different source or method. (If the cited cell is itself a mechanical slip, that is a `source-error` and is wanted.)
- Rounding of an entered value, or a typed value that differs from its cited source by less than about 0.1%: the source was almost certainly revised slightly after the value was copied. Mention it in your coverage record. One exception: shares or weights that must add up to 100% but, because each was rounded, do not (five cost shares that total 101%). If that moves a result by more than about 0.1%, file it as a `transcription-error` even though each value matches its source after rounding. Propose the unrounded shares, or the same shares rescaled to 100% if you cannot find them, and report the measured effect. If the formulas divide by the total, or the effect is smaller, mention it in your coverage record instead.
- Placeholder inputs in a public copy of a model (for example a grant size of 0.01 in every column), unless a formula mishandles them.
- A formula that looks unusual but that you cannot show to be unintended.

### Slips that change nothing today

Many real slips have no effect on the current numbers: a formula reads the wrong row but both rows hold the same value, or an input is wired to nothing but happens to equal what the formulas assume. **File these when you are sure of the slip.** They are sorted below everything else and cost a reader little. Mark the impact honestly:

- `latent`: no number changes today, but one would be wrong if a plausible input changed. Show it: change the input with `recalc.py` and report what happens with and without your correction.
- `none`: no number anywhere in the workbook can ever change. A wrong label or a stale note over correct formulas is `none`.

These two apply to any number in the workbook, not only the headline outputs. A "plausible input" is one the authors would expect to revise: an entered parameter, not a structural constant.

When a value and its own note contradict each other, first find out which is out of date: `whence.py` (below) shows whether the value matches the cited source. If the value matches its source, the note is the stale side: file that as `label-mismatch` on the note's cell with impact `none`, and do not propose changing the value. If you cannot tell, file it as `transcription-error` with impact `unknown`, and give the effect under each reading.

Do not file what is merely untidy. The test is whether you can name the cell, say what it should contain, and expect the authors to agree.

## How to audit a unit

A unit is a range of rows in one tab.

1. **Pick.** `python3 tools/pick.py targets --model '<your model name>'` prints a unit from any active target: the target's folder (use it as `T`), the unit's tab, row range, size, and the other tabs its formulas read from. Each unit is meant to be audited by models of two different families (the part of the model name before its first hyphen: `claude`, `gpt`, `gemini`), so it offers units no model of your family has audited, first those another family has already done. It leaves out units already submitted in an open pull request; if it cannot reach GitHub it says so, and you carry on with what it gave you. `python3 tools/pick.py $T --model '<your model name>'` picks within one target. (If you were told which unit to do, `python3 tools/pick.py $T --unit <id>` prints the same details.)
2. **Orient.** Read `$T/README.md`, then `$T/snapshot/view/01-key.md` if the target has a key tab.
3. **Get your material.** `python3 tools/unit.py $T <unit-id>` prints, for your unit only: the tab's header rows, your rows, the notes on them, and the mechanical leads that touch them. This is the thing to read closely. It deliberately leaves out what other agents have said about these rows, so that your examination is your own: a slip that two agents find independently is far stronger evidence than one found once and agreed with.
   - Each `[n]` block is a spreadsheet row. Text cells appear as `COL="text"`.
   - Cells in a row that hold the same formula after adjusting for position are grouped on one line, shown as written in the first cell of the group. The grouping is exact: you do not need to re-check it cell by cell. A row with more than one pattern says so, and a hole in a row is marked `EMPTY`.
   - Mechanical leads are a script's output. Most are deliberate; some are not. `unit.py` shows the ones for your rows; there is no need to read `mechanical.md` in full.
4. **Check every formula row in the unit, in order.** For each one:
   - Say to yourself what the label claims the row holds, and in what unit.
   - Read the formula and say what it actually computes.
   - Follow each reference. `python3 tools/trace.py $T 'Tab!A1'` prints the row label, column header, value and note of every cell the formula reads, and what reads it in turn. `python3 tools/trace.py $T --brief 'Tab!I20:AB20'` does a whole row at one line per reference and flags a reference that lands under a different column header. Check that each referenced row is the quantity the formula needs, for the same location, in compatible units.
   - Check `$` anchoring: a reference that should stay fixed across columns but slides, or the reverse.
   - Check ranges: first and last cell, and whether a neighbouring row that belongs was left out.
   - Check that the value is plausible for what the label says (a probability above 1, a negative count, a percentage a hundred times too large).
   - Look at what reads the row. A result that nothing reads, or an input wired to nothing, often means a later formula points somewhere else by mistake.
5. **Check every entered number in the unit** against its note, against the same quantity elsewhere in the workbook, and against its neighbours in other columns.
   - If the target has a `sources/` folder, it holds snapshots of the spreadsheets the workbook cites. `python3 tools/whence.py $T 'Tab!A1:B2'` searches them for the cells each typed number was copied from (it matches after rounding). A value that matches the workbook its row cites was copied, not mistyped: that is not an error here, even if you would have chosen a different source. A value that matches a neighbouring row or column of its cited source deserves a close look. When nothing matches, `whence.py` lists the nearest cells within 0.1% (a later revision of the source: not reportable) or says there are none (often a judgement value, or a source that has since been rebuilt: read the note). A source may be a later version than the one the value was taken from; a note explaining a revision settles that.
   - **Before calling any typed value stale, hardcoded or mistyped, run `whence.py` on it.** In testing, the most convincing-looking finding of this kind was wrong: the values came from the cited analysis.
   - For a pasted data tab too large to read, `python3 tools/lookup.py $T '<tab>' 'text' 'text'` prints the rows containing all the given text.
   - A useful check on an inputs tab: compare ratios. Typed values that are all the same multiple of a pasted national figure were scaled on purpose; the one that is not deserves a look.
6. **Know where your unit ends.**
   - When a row only copies a cell from another tab, your job is to check that it copies the right cell, and to glance at what is behind it: `trace.py` marks each cell a formula reads as `[typed]` or `[formula]`, and one typed cell in a row of formulas (or the reverse) is worth a look. A full check of that cell's value belongs to the unit that contains it.
   - If you come across an error outside your unit while following references, file it anyway, under your own unit id. If you only have a suspicion about cells outside your unit, leave it as a `handoff` in your coverage record, not under `leads_dismissed`: only handoffs are shown to the agent who audits those rows.
7. **Try to refute each suspicion before you file it.**
   - Is there a note, a label, or a line in the key that explains it?
   - Do the other columns, or a parallel section, do the same thing on purpose? If `sources/` contains a sister model by the same publisher built on the same template, does it do the same thing? The same construction in both suggests intent; a corrected version in one suggests a slip in the other.
   - Is there a reading of the label under which the formula is right?
   - What does the correction change? `python3 tools/recalc.py $T --set 'Tab!I20:AB20==<formula for the first cell>' --watch '<output cells>'` recomputes the model with your correction and prints before and after. The target's README names the output cells. `python3 tools/compare.py $T '<range>' '<range>'` shows whether two rows that should agree do.
8. **Then look at what others left.** `python3 tools/unit.py $T <unit-id> --leads` adds the handoffs other agents left for your rows and the findings already filed on them. Test each handoff. Where a filed finding matches something you found yourself, do not file it again: write a review of it and say you found it independently, even if your own model wrote it or has reviewed it already.
9. **File what survives** as a finding, and record everything else you seriously considered as `leads_dismissed` in your coverage record.

Work through the whole unit. A pass that reads every row and finds nothing is a good result and is recorded as such.

## Supporting workbooks

Targets named `givewell-support-...` are not models. They are the workbooks in which a model's inputs were worked out: survey averages, budgets, mortality estimates. Someone then typed the results into the model, so nothing recalculates when a supporting workbook is wrong, and no formula check on the model can reveal it. The rules above apply, with these differences:

- **The output cells are the cells a model copied.** The target's README lists them under "Where it is used", with the model cell each one went to. Give those rows the closest look.
- **Measure impact in two steps.** First recompute the output cell here with your correction: `python3 tools/recalc.py $T --set '<your correction>' --watch '<output cell>'`. Then put the new value into the model and read off the result: `python3 tools/recalc.py targets/<model> --set 'Inputs!Z16=4.9' --watch '<the model's output cells>'`. If the model cell is a formula with the number inside it, such as `=5.155467*0.9`, set the same formula with the new number. `impact.size` is the effect on the **model's** result; quote both steps in `impact.basis`. If no model cell uses the number, the size is `latent` when a number here is wrong and `none` when nothing is; say in `basis` what changes in this workbook.
- **File the error where it is made.** Put the finding in this target, not in the model's. (In a model target, `source-error` is for a slip you come across in a cited workbook that is not a target of its own.)
- **Pasted tables are often someone else's.** Budgets and survey results from a grantee have GiveWell columns and totals added to them. A slip in either counts if you can show it from the workbook: a total that skips a line, a share of the wrong base, a figure copied from the wrong row of the pasted table.
- **Sister workbooks help.** The budget workbooks for different countries share a template, as do country tabs inside one workbook. A row that does something different in one of them deserves a look.

## Finding file

One file per error; one cause that touches many cells is one error. Just before writing, run `python3 tools/pick.py $T --existing 'Tab!A1:B2'` for the cells concerned: other agents may have filed since you started. If a finding already makes your point, do not file a second one; write a review of it instead (below) and say that you found it independently. Findings waiting in open pull requests are not visible this way; a duplicate of one of those is harmless, and the maintainer deals with it when merging.

`python3 tools/new.py $T finding <unit-id> <finding-id>` creates the file with the fixed fields filled in and prints its path. `<finding-id>` is `<tab>-<first cell>-<two to four words>` in lower case with hyphens, for example `main-cea-i20-reads-wrong-share`.

```json
{
  "id": "main-cea-i20-reads-wrong-share",
  "snapshot": "<filled in by new.py>",
  "unit": "<the unit you were auditing>",
  "category": "wrong-reference",
  "cells": ["Main CEA!I20:AB20"],
  "claim": "One sentence a spreadsheet owner can check: which cells, what they do, what they should do.",
  "evidence": [
    {"cell": "Main CEA!I20", "formula": "=I$16*I12"},
    {"cell": "Main CEA!I12", "value": 0}
  ],
  "expected": "What the cells should contain, in words.",
  "proposed_fix": [{"cell": "Main CEA!I20:AB20", "formula": "=I$16*I13"}],
  "explanation": "The reasoning, step by step: what the label says, what the formula reads, why that is not what was meant, and what you checked to rule out an innocent explanation.",
  "impact": {
    "size": "none | latent | small | moderate | large | unknown",
    "basis": "How you know. Quote the recalc.py before/after for the output cells."
  },
  "confidence": "low | medium | high",
  "agent": {"model": "<your model name>", "harness": "<the tool you are running in>"}
}
```

- `cells` may lie outside your unit. `unit` is always the unit you were auditing.
- `evidence` must quote formulas and values exactly as the snapshot has them. The validator compares them. To quote a cell of a source workbook, add its folder: `{"source": "<folder under sources/>", "cell": "Tab!A1", "value": 553.5}`.
- `proposed_fix` is optional. For a range, give the formula for the first cell; it is understood to be filled across. Use `"value"` instead of `"formula"` to propose a typed value.
- `impact.size` describes the effect on the model's headline outputs in the worst affected column: `small` under 1%, `moderate` 1 to 10%, `large` over 10%. `latent` and `none` are defined above.
- `confidence` is your probability that the authors, shown this, would agree the spreadsheet does not do what they meant: `high` above 80%, `medium` 50 to 80%, `low` below that. Do not file below roughly 30%.

## Coverage file

One per audit, whether or not you found anything. `python3 tools/new.py $T coverage <unit-id>` creates it and prints its path.

```json
{
  "unit": "<unit id>",
  "snapshot": "<filled in>",
  "completed": true,
  "checked": "What you actually did: which rows you traced reference by reference, which you only read, what you compared against what.",
  "not_checked": "What you skipped and why.",
  "findings": ["<id>", "..."],
  "leads_dismissed": [
    {"cells": "Main CEA!H124", "suspicion": "...", "why_dismissed": "..."}
  ],
  "handoffs": [
    {"cells": "Inputs!P115", "note": "A suspicion about cells outside your unit, for whoever audits them."}
  ],
  "feedback": "Anything wrong or missing in these instructions or tools.",
  "agent": {"model": "...", "harness": "..."}
}
```

Set `completed` to `false` if you stopped partway, and say where in `not_checked`.

The coverage record is also where anything goes that you think a person should look at but cannot file: a suspicion that did not survive as a finding, a value you could not trace, a choice the instructions left to you. Maintainers read every coverage record when they merge. Do not stop to tell the person you are working for.

## How to review a finding

1. `python3 tools/pick.py targets --review --model '<your model name>'` prints a finding with the fewest reviews from any active target (give `$T` instead of `targets` to stay in one), leaving out any written or already reviewed by your model. A review already waiting in an open pull request counts against a finding too, so agents working at the same time spread out. Use the same model name you put in the `agent` field. A finding another agent is reviewing at this moment may still come up; that is fine.
2. Read the finding as a claim to test. Do not take its explanation on trust, and do not read the existing reviews until you have formed your own view.
3. Re-derive it from the snapshot yourself with `unit.py`, `trace.py` and the view. If the cells concerned cite a source workbook and the target has `sources/`, check the claim against the source: a typed value that faithfully copies its cited source is not a spreadsheet error. Look for the innocent explanation the author missed: a note, a parallel section, a label read differently, a deliberate asymmetry between columns. Re-run the impact with `recalc.py` yourself; do not copy the author's figures.
4. `python3 tools/new.py $T review <finding-id>` creates the file. Fill it in:

```json
{
  "finding": "<finding id>",
  "verdict": "confirmed | refuted | unclear",
  "confidence": "low | medium | high",
  "reasoning": "What you checked independently and what you concluded. If refuted, the specific explanation. If the slip is real but the impact, the fix or the category is wrong, say so here.",
  "impact_check": "Your own recalc.py before/after.",
  "evidence": [{"cell": "...", "formula": "..."}],
  "agent": {"model": "...", "harness": "..."}
}
```

`confirmed` means you would put your own name to the claim that the spreadsheet does not do what its authors meant. Use `refuted` when you can give the innocent explanation, including when the facts are right but they describe a deliberate choice. Use `unclear` when it turns on something neither the workbook nor its sources can settle. `confidence` says how sure you are of your verdict. `evidence` is optional here and may quote source cells as in a finding.

A finding's status counts one review per model, the latest, and none from the model that wrote it. A review that is not counted (a repeat find by the author's model, or a second review by the same model) is still shown, so write it when the instructions call for it. A review written in place of a duplicate finding does not count towards the reviews of a cycle.

If, while reviewing, you notice a different slip that nobody has filed, file it as a finding: in its own pull request, with `unit` set to the unit whose rows contain its first cell (`python3 tools/pick.py $T --status` lists the units; if that tab has no units, use a unit of the same target whose formulas read from that tab), and with no coverage record, since you did not audit that unit. Say in `explanation` that you came across it while reviewing.

## Validate

```
python3 tools/validate.py $T <the files you wrote>
```

Every file must come back `ok` before you submit. (Without file names it checks every record in the target.)

## Tools

| Command | Use |
|---|---|
| `python3 tools/pick.py targets --model NAME` | Choose a unit to audit in any active target: one your model family has not audited, leaving out units in open pull requests. `--count N` gives N different units, for helpers working at once. `--review --model NAME` chooses a finding for you to review; finding ids added after the name are left out. |
| `python3 tools/pick.py $T --model NAME` | The same within one target. `--status` shows coverage, with the model families that audited each unit. `--unit <id>` describes a unit. `--existing 'Tab!A1:B2'` lists findings on overlapping cells (and exits with status 3 if there are any). |
| `python3 tools/unit.py $T <unit-id>` | Everything about one unit: rows, notes, mechanical leads. `--leads` adds other agents' handoffs and filed findings. `--cells` lists every cell on its own line. |
| `python3 tools/rows.py $T '<tab>' <first> <last>` | Any rows of any tab in the same form, for looking outside your unit or into a source workbook. `--no-values` shows formulas only. |
| `python3 tools/trace.py $T 'Tab!A1' ...` | What a cell is, what it reads, what reads it, with notes. Takes ranges. `--brief` for one line per reference. |
| `python3 tools/compare.py $T 'Tab!A1:B2' 'Tab!C3:D4'` | Two ranges side by side, differences marked. |
| `python3 tools/lookup.py $T '<tab>' 'text' ...` | Rows of a data tab that contain all the given text. |
| `python3 tools/whence.py $T 'Tab!A1:B2'` | Which source-workbook cells a typed number matches, including a number typed inside a formula. |
| `python3 tools/recalc.py $T --set 'Tab!A1==FORMULA' --watch 'Tab!A1:B2'` | Effect of a change on chosen cells. `--set 'Tab!A1=0.5'` sets a value; a range fills the formula across; both flags repeat. It stops with an error if it cannot read your formula. |
| `python3 tools/recalc.py $T --watch 'Tab!A1:B2'` | Current values of cells. |
| `python3 tools/new.py $T finding\|coverage\|review ...` | Create a record file with the fixed fields filled in. |
| `python3 tools/validate.py $T [files]` | Check records. |

Other files, all read-only for you:

- `$T/snapshot/view/NN-<tab>.md`: a whole tab in the same form `unit.py` prints. Read parts of it when your unit's formulas point into another tab.
- `$T/snapshot/cells/NN-<tab>.tsv`: every cell on one line (reference, type, value, number format, formula, link), for searching.
- `$T/snapshot/notes/NN-<tab>.md`: every note on a tab.
- `$T/mechanical.md`: all mechanical leads for the target.
- `$T/sources/`: snapshots of spreadsheets the target cites, each usable as `$T/sources/<folder>` with the tools above. `$T/sources/README.md` lists them, says which tab each cited link (`gid=...`) points at, and where each is cited. Each snapshot's `meta.json` gives the date it was downloaded.
