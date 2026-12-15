import os

ENTRY = """ONE-CELL PIVOT (Google Sheets) - paste in E1, data A:C, headers row 1:
=QUERY(A2:C,"select A, count(A), sum(C) where A is not null group by A order by sum(C) desc label A 'Category', count(A) 'Orders', sum(C) 'Total'",0)
Counts+sums per category, sorted biggest-first, blanks dropped, new rows auto-included. No pivot rebuild, helper columns, or dragging.

Example (A:C):
Category|Item|Amount
Books|Novel|20
Games|Chess|50
Books|Atlas|30
(blank)||
Games|Dice|10
Returns at E1:
Category|Orders|Total
Games|2|60
Books|2|50

When to use: a growing sales/expense/sign-up log needing live per-group totals.

Error checklist:
- Empty/#N/A: A blank or data not from row 2. Fix: check A2 start.
- Total low: Amount as text ('20) skipped by sum. Fix: Format>Number or =VALUE(C2).
- Group split: "Books " vs "Books". Fix: =TRIM(A2) imports, one spelling.
- #REF!: spill blocked. Fix: clear E:G below/right of E1.
- Wrong columns: query letters must match data. Fix: update A/C if data moves.
"""


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
