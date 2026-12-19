"""Download US Courts Table F-2 (bankruptcy cases commenced, calendar year) for each year since 2001 into archive/.

The file link is read from each year's data-table page; 2004 exists only as a PDF (its text is extracted with
`pdftotext -layout`, which must be installed). Saves archive/f{year}.{xls,xlsx,pdf}; years already archived are re-fetched only if among the latest two.

    python3 scripts/fetch.py
"""
import datetime, pathlib, re, subprocess, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = "https://www.uscourts.gov/data-news/data-tables/{y}/12/31/bankruptcy-filings/f-2"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    last = datetime.date.today().year - (1 if datetime.date.today().month >= 2 else 2)
    for y in range(2001, last + 1):
        if y < last - 1 and list((ROOT / "archive").glob(f"f{y}.*")):
            continue  # older years do not change; re-check only the latest two
        try:
            html = get(PAGE.format(y=y)).decode("utf-8", "replace")
        except Exception as e:  # a year not yet published
            if y == last:
                print(y, "not published yet:", e)
                break
            raise
        links = [l for l in re.findall(r'href="(/sites/default/files/[^"]+\.(?:xlsx|xls|pdf))"', html) if "guide-vol" not in l]
        sheet = [l for l in links if l.endswith((".xls", ".xlsx"))]
        link = sheet[0] if sheet else next(l for l in links if l.endswith(".pdf"))
        ext = link.rsplit(".", 1)[1]
        body = get("https://www.uscourts.gov" + link)
        (ROOT / "archive" / f"f{y}.{ext}").write_bytes(body)
        if ext == "pdf":
            subprocess.run(["pdftotext", "-layout", str(ROOT / "archive" / f"f{y}.pdf"), str(ROOT / "archive" / f"f{y}.txt")], check=True)
        print(y, link)


if __name__ == "__main__":
    main()
