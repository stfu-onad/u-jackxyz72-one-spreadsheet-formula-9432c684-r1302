import os

TEXT = """Month-end totals by rep, no pivot table (Google Sheets)
Paste in E1; data in A1:C (Rep | Item | Amount):
=QUERY(A1:C,"select A,sum(C) where A is not null group by A order by sum(C) desc label A 'Rep',sum(C) 'Total'",1)

Example input:
Ana | Pen | 10
Bob | Pen | 7
Ana | Book | 5
Result spilling from E1:
Rep | Total
Ana | 15
Bob | 7

When to use: weekly/month-end sales reports. Append rows under A:C and ranked totals rebuild themselves - no pivot refresh, no SUMIF dragged down hundreds of rows, no manual re-sort.

Error checklist:
- Totals 0 or #VALUE!: amounts stored as text. Select C, Format > Number; ISNUMBER(C2) must be TRUE.
- First row missing/header counted: final 1 = row 1 is headers; use 0 if data has none.
- Blank group: spaces-only Rep cells survive; trim them (true blanks are already dropped).
- Wrong column summed: a column inserted inside A:C moved Amount out of C; update sum(C).
- #SPILL!: cells right of/below E1 not empty; clear them so the result can spill.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
