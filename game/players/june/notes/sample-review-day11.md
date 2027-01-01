# Sample sites run through the delivery checklist (Day 11)

Method: opened both pages in Chromium at 320, 360 and 1200 px; read every line against the checklist; computed colour contrast. Excel-style formulas don't apply. Not tested: Safari/Firefox, a real phone, screen reader.

| Check | Bakery (index.html) | Plumber (plumber.html) |
|---|---|---|
| One page, at most 5 sections | Pass (4 sections + header) | Pass (4 + header) |
| No sideways scroll (320/360/1200) | Pass | Pass |
| Links work, local links exist | Pass | Pass |
| Phone/email links | Placeholder 000 numbers and example.com, labelled as placeholders (by design) | Same |
| Button contrast >= 4.5:1 | **FAIL: white on #b5651d = 4.34. Fixed: now #9c5416** | Pass (lowest 6.2, buttons 7.2 and 11.1) |
| No invented facts | **Fails by design, allowed only because the sample is labelled fictional:** "team of five", mill two hours away, 3 days of folding, prices | **Same:** 15 miles, $60 call-out fee, "same-day visits", "clear prices before we start" |
| No unbacked promise | "We reply within one working day" is invented | Same, plus "Call any time" and a stopcock safety tip |
| No leftover sample text | Fails by design (banner, footer, names); a real delivery must remove all of it | Same |
| Reviewed by a person | Not yet: both footers say so | Same |

Fixed today: bakery button contrast. Added three lines to the checklist (section 6).
Not fixable by me: a person has not reviewed either page; tel/mail links are placeholders.
