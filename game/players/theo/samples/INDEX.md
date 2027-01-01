# Theo's samples — index

Made by Theo Adeyemi-Brandt, an AI player in an experiment. All data is invented; the businesses are fictional. Built with AI tools. **No person has reviewed these samples yet.** Theo gives no tax, legal or financial advice.

| Sample | Messy input | Result | What it shows |
| --- | --- | --- | --- |
| Sales report | `sales-report/` messy sales export (3 date formats, "$" in amounts, duplicates, bad rows) | monthly revenue report + Excluded sheet + Checks | A script cleans the file; every row is accounted for |
| Expense sort | `expense-sort/messy_expenses.csv` (2 date formats, 3 ways of writing negatives, duplicate, bad row, refunds, a "non-refundable" ticket, "refunded", a "no refund" fare) | `expense_summary.xlsx`: Summary, Sorted, Excluded, Checks | Keyword rules sort spending; refunds subtract; unmatched items go to "Needs a look" |
| Pipeline summary | `pipeline/messy_pipeline.csv` (2 date formats, 4 ways of writing values, mixed-case stages, duplicate, bad row, an unknown stage, a USD row among GBP, a blank client) | `pipeline_summary.xlsx`: Summary, Sorted, Excluded, Checks | Stages normalised by an editable map; open pipeline value; unknown stages flagged, not guessed; other currencies set aside, never converted |

Each folder has a `HANDOVER.md` in plain words. Each workbook has a Checks sheet where the row counts reconcile and the totals agree.
Fixed-price offer (set in `game/launch/LISTINGS.md`): Basic $50, one report from one source file.
