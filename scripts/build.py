"""Build data/bankruptcy-filings.csv from US Courts Table F-2 files in archive/ (one per calendar year since 2001).

Reads the national TOTAL row. Up to 2017 the table has a Chapter 12 column; from 2018 it has "Other chapters"
(chapters 9, 12, 15 and others) instead; before 2018 the few cases under chapters 9, 15 and 304 are in the totals
but in no chapter column (not_in_chapter_columns). Needs xlrd for the old .xls files (pip install xlrd).

    python3 scripts/build.py
"""
import csv, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from xlsxread import rows as read_xlsx  # noqa: E402
import xlrd  # noqa: E402

OLD = ["total", "chapter_7", "chapter_11", "chapter_12_or_other", "chapter_13", "business", "business_chapter_7",
       "business_chapter_11", "business_chapter_12_or_other", "business_chapter_13", "nonbusiness", "nonbusiness_chapter_7",
       "nonbusiness_chapter_11", "nonbusiness_chapter_13"]
NEW = ["total", "chapter_7", "chapter_11", "chapter_13", "chapter_12_or_other", "business", "business_chapter_7",
       "business_chapter_11", "business_chapter_13", "business_chapter_12_or_other", "nonbusiness", "nonbusiness_chapter_7",
       "nonbusiness_chapter_11", "nonbusiness_chapter_13"]


def num(v):
    v = str(v).strip().replace(",", "")
    return 0 if v in ("-", "") else int(float(v))


def load(path):
    if path.suffix == ".xlsx":
        return [[str(c) for c in r] for r in read_xlsx(path)]
    if path.suffix == ".xls":
        s = xlrd.open_workbook(path, logfile=open("/dev/null", "w")).sheet_by_index(0)
        return [[str(c) for c in s.row_values(i)] for i in range(s.nrows)]
    rows = []
    for line in path.read_text().splitlines():  # pdftotext output
        if re.match(r"\s*TOTAL\.\.\.", line):
            rows.append(["TOTAL"] + line.split()[1:])
    return rows


def main():
    out = []
    for path in sorted((ROOT / "archive").glob("f20*.*")):
        if path.suffix == ".pdf" or (path.suffix == ".xls" and path.with_suffix(".xlsx").exists()):
            continue
        year = int(re.search(r"f(\d{4})", path.name)[1])
        rows = load(path)
        i = next(n for n, r in enumerate(rows) if r and r[0].strip().upper().startswith("TOTAL"))
        header = " ".join(" ".join(r) for r in rows[max(0, i - 5):i])
        cols = NEW if "Other" in header else OLD
        vals = [num(v) for v in rows[i][1:15]]
        rec = dict(zip(cols, vals))
        assert rec["total"] == rec["business"] + rec["nonbusiness"], (year, rec)
        shown = rec["chapter_7"] + rec["chapter_11"] + rec["chapter_12_or_other"] + rec["chapter_13"]
        # Before 2019 a few cases under other chapters (9, 15, 304) are in the total but have no column.
        assert 0 <= rec["total"] - shown <= rec["total"] * 0.002, (year, rec["total"], shown)
        out.append({"year": year, **{c: rec[c] for c in OLD}, "other_is_chapter_12_only": "true" if cols is OLD else "false",
                    "not_in_chapter_columns": rec["total"] - shown})
    out.sort(key=lambda r: r["year"])
    assert [r["year"] for r in out] == list(range(2001, out[-1]["year"] + 1)), [r["year"] for r in out]
    (ROOT / "data").mkdir(exist_ok=True)
    fields = ["year", "total", "business", "nonbusiness", "chapter_7", "chapter_11", "chapter_13", "chapter_12_or_other",
              "business_chapter_7", "business_chapter_11", "business_chapter_13", "business_chapter_12_or_other",
              "nonbusiness_chapter_7", "nonbusiness_chapter_11", "nonbusiness_chapter_13", "other_is_chapter_12_only",
              "not_in_chapter_columns"]
    with open(ROOT / "data" / "bankruptcy-filings.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows({k: r[k] for k in fields} for r in out)
    print(len(out), "years")


if __name__ == "__main__":
    main()
