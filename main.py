"""One spreadsheet formula that saves an hour: raw sign-ups -> clean list."""

from pathlib import Path

ENTRY = """THE ONE-FORMULA MAILING LIST (Google Sheets)
Paste in C2, with raw sign-up emails in A2:A5000:
=IFERROR(LET(clean,MAP(A2:A5000,LAMBDA(e,LOWER(TRIM(e)))),SORT(UNIQUE(FILTER(clean,REGEXMATCH(clean,"^[^@ ]+@[^@ ]+\\.[^@ ]+$"))))),"No valid emails found")

Example — A holds, C spills:
A: " Ana@Mail.com "   C: ana@mail.com
A: bob@mail.com       C: bob@mail.com
A: ana@mail.com
A: not-an-email
A: (blank)
A: BOB@mail.com

When to use it: after any event or shop export, instead of an hour
trimming spaces, fixing capitals and deleting duplicates by hand.

Error checklist:
- #REF!: something is typed in C3:C below the formula; clear that column.
- "No valid emails found": every row failed the pattern; check column A.
- "Ana <ana@mail.com>" is rejected on purpose; keep bare addresses in A.
- More than 4,999 rows: raise 5000 (it appears once, thanks to LET).
- Sheets only: Excel has no REGEXMATCH, so it will not paste there.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
