# Price curve

**Not run yet.** No buyer price answers exist: the consumer panel has not run
and no real guests have been asked. The acceptable range (PMC to PME) is
unknown.

Plan: ask real guests at the March test sessions the four questions in
`survey/questions.md`, enter answers in `survey/*.csv`, then run:

    python3 .claude/skills/founder-pricing/van_westendorp.py chocolate-business/founder/survey/bonbon-party-answers.csv --price 1190 --out chocolate-business/founder/pricing-curve.md
