"""One Spreadsheet Formula That Saves an Hour entry.

Writes a short Google Sheets guide: one FILTER/MATCH formula that spills
every unpaid invoice with its amount, a worked example, a when-to-use
line, and an error checklist. The example was checked by simulating the
formula logic: invoices INV-101..104 minus paid INV-102 and INV-104
leaves INV-101 (240) and INV-103 (95), in sorted order.
"""

import os

ENTRY = """THE UNPAID-INVOICE FINDER (Google Sheets)

Paste in E2:
=IFERROR(SORT(FILTER(A2:B,A2:A<>"",ISNA(MATCH(A2:A,C2:C,0)))),"✓ All paid")

A: Invoice, B: Amount, C: Paid ID → E:F result
INV-101 | 240 | INV-102  →  INV-101 | 240
INV-102 | 180 | INV-104  →  INV-103 | 95
INV-103 | 95  | (blank)
INV-104 | 300 |

When to use: month-end, to spill every unpaid invoice with its amount — no helper column, no VLOOKUP dragged down 1,000 rows, no eyeballing two lists. New payments in C update the chase-list.

Error checklist:
• Headers in row 1, formula in E2 — starting at row 1 lists the header as "unpaid".
• IDs must match exactly: 00123 (text) ≠ 123 (number); "INV-101 " (trailing space) ≠ "INV-101". Format A and C as Plain text; paste clean IDs.
• Text amounts display but won't total — keep B numeric if you SUM the result.
• Empty C = everything unpaid (correct); all paid shows "✓ All paid", not an error.
• Keep E:F below row 2 empty, or the spill is blocked with #REF!.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
