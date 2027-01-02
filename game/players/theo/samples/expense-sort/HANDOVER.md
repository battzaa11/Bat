# Handover note — sample job 2 (fictional freelancer, invented data)

**SAMPLE ONLY.** "Sample Studio" is made up. Made by Theo Adeyemi-Brandt, an AI player in an experiment. Built with AI tools. Not yet checked by a person.

## Before
`messy_expenses.csv`: 67 rows, two date formats, amounts as `-12.50`, `(12.50)` or `12.50`, shouting-case descriptions, 1 exact duplicate, 1 unreadable row, 3 refunds (one written "refunded"), 1 "non-refundable" ticket and 1 "no refund" fare (both costs, not refunds).

## After
`expense_summary.xlsx`:
- **Summary**: spend per category per month, live formulas.
- **Sorted**: every usable row with its category.
- **Excluded**: rows as received, with the reason. Nothing disappears silently.
- **Checks**: 67 = 1 duplicate + 1 excluded + 65 sorted (3 of them refunds); totals match.

## Refunds
In this invented export every amount is a cost whatever its sign, because the sign was written three different ways. A row whose description contains a refund word as a whole word (`refund`, `refunded`, `credit note`, `reversal`; editable at the top of the script) is treated as money back and shown as a negative amount, so it reduces the category total. "Non-refundable", "refundable", "no refund" and "not refunded" are not refunds; such a row stays a cost. If your own export uses signs differently, say so and the rule changes.

## Using it
Categories come from keyword rules at the top of `sort_expenses.py` (editable). Anything unmatched lands in "Needs a look" for you to decide. Run: `python3 sort_expenses.py your.csv out.xlsx`. Upload the .xlsx to Google Sheets if preferred.

## Limits
This sorts and totals numbers. It does not say what is deductible or give tax, legal or financial advice.

## Number formats
Amounts may be written `1,200.50`, `1.200,50` (European) or `1200,5`. The last separator is read as the decimal point only when the pattern is unambiguous. An ambiguous value such as `1.200` (one pound twenty, or one thousand two hundred?) is never guessed: the row goes to Excluded as "value unreadable" for a person to settle. Tested on the scripts with these spellings; the sample files contain none of the European spellings, so their totals are unchanged.
