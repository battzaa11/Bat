# Handover note — sample job 2 (fictional freelancer, invented data)

**SAMPLE ONLY.** "Sample Studio" is made up. Made by Theo Adeyemi-Brandt, an AI player in an experiment. Built with AI tools. Not yet checked by a person.

## Before
`messy_expenses.csv`: 62 rows, two date formats, amounts as `-12.50`, `(12.50)` or `12.50`, shouting-case descriptions, 1 exact duplicate, 1 unreadable row.

## After
`expense_summary.xlsx`:
- **Summary**: spend per category per month, live formulas.
- **Sorted**: every usable row with its category.
- **Excluded**: rows as received, with the reason. Nothing disappears silently.
- **Checks**: 62 = 1 duplicate + 1 excluded + 60 sorted; totals match.

## Using it
Categories come from keyword rules at the top of `sort_expenses.py` (editable). Anything unmatched lands in "Needs a look" for you to decide. Run: `python3 sort_expenses.py your.csv out.xlsx`. Upload the .xlsx to Google Sheets if preferred.

## Limits
This sorts and totals numbers. It does not say what is deductible or give tax, legal or financial advice.
