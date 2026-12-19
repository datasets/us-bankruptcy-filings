"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
pkg = {
    "name": "us-bankruptcy-filings",
    "title": "US Bankruptcy Filings per Year since 2001",
    "description": "US bankruptcy filings have risen for three years, from 388,000 in 2022 to 574,000 in 2025, but are still about a quarter of the 2.1 million filed in 2005, before the law was tightened. Bankruptcy cases filed in US courts each calendar year since 2001, business and personal, by chapter, from the Administrative Office of the US Courts. Checked monthly; new figures each year.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "US bankruptcy filings by year", "personal bankruptcy statistics", "business bankruptcies US", "chapter 7 chapter 13 filings",
        "chapter 11 filings by year", "bankruptcy filings 2025", "BAPCPA 2005 bankruptcy spike", "US Courts Table F-2",
        "consumer bankruptcies", "bankruptcy trends United States", "nonbusiness bankruptcy", "financial distress indicator",
    ],
    "licenses": [{"name": "US-PD", "title": "Public domain in the United States: a work of the Administrative Office of the US Courts (17 U.S.C. 105)",
                  "path": "https://www.law.cornell.edu/uscode/text/17/105"}],
    "sources": [
        {"title": "Administrative Office of the US Courts, Table F-2: U.S. Bankruptcy Courts, Business and Nonbusiness Cases Commenced, by Chapter, 12-month periods ending 31 December",
         "path": "https://www.uscourts.gov/data-news/data-tables/2025/12/31/bankruptcy-filings/f-2"},
        {"title": "US Courts bankruptcy statistics", "path": "https://www.uscourts.gov/data-news/reports/statistical-reports/bankruptcy-filings-statistics"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
               "gate": {"resources": {"bankruptcy-filings": {"key": "year", "dateField": "year", "maxKeyLoss": 0, "minRows": 25}}}},
    "resources": [{
        "path": "data/bankruptcy-filings.csv", "name": "bankruptcy-filings", "title": "Bankruptcy cases filed in US courts per calendar year, by type and chapter",
        "mediatype": "text/csv", "encoding": "utf-8",
        "schema": {"fields": [
            F("year", "integer", "Calendar year (12 months ending 31 December)."),
            F("total", "integer", "All bankruptcy cases filed."),
            F("business", "integer", "Cases where the debts are predominantly business debts."),
            F("nonbusiness", "integer", "Cases where the debts are predominantly consumer debts (personal bankruptcies)."),
            F("chapter_7", "integer", "Chapter 7 (liquidation) cases."), F("chapter_11", "integer", "Chapter 11 (reorganisation) cases."),
            F("chapter_13", "integer", "Chapter 13 (repayment plan for individuals) cases."),
            F("chapter_12_or_other", "integer", "Chapter 12 (family farmers and fishermen) to 2017; from 2018 all other chapters (9, 12, 15 and others)."),
            F("business_chapter_7", "integer", "Business chapter 7 cases."), F("business_chapter_11", "integer", "Business chapter 11 cases."),
            F("business_chapter_13", "integer", "Business chapter 13 cases."), F("business_chapter_12_or_other", "integer", "Business chapter 12 cases to 2017; other chapters from 2018."),
            F("nonbusiness_chapter_7", "integer", "Nonbusiness chapter 7 cases."), F("nonbusiness_chapter_11", "integer", "Nonbusiness chapter 11 cases."),
            F("nonbusiness_chapter_13", "integer", "Nonbusiness chapter 13 cases."),
            F("other_is_chapter_12_only", "boolean", "True where chapter_12_or_other is chapter 12 only (the older table layout)."),
            F("not_in_chapter_columns", "integer", "Cases in the total but in no chapter column (chapters 9 and 15 and Section 304 in the older layout; 0 from the newer layout). The older layout also has no nonbusiness chapter 12 column."),
        ], "primaryKey": ["year"]},
    }],
    "views": [{
        "name": "filings-per-year",
        "title": "US bankruptcies have risen for three years but are a quarter of their 2005 peak",
        "description": "Bankruptcy cases filed in US courts each calendar year, 2001 to 2025. 2.1 million in 2005, as people rushed to file before a stricter law took effect in October; 1.6 million in 2010 after the financial crisis; 388,000 in 2022; 574,000 in 2025.",
        "resourceName": "bankruptcy-filings",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 55,
            "x": {"tickFormat": "d", "label": None},
            "y": {"grid": True, "label": "Cases filed per year", "tickFormat": "~s", "domain": [0, 2200000]},
            "marks": [{"type": "line", "x": "year", "y": "total", "stroke": "#111827"},
                      {"type": "dot", "x": "year", "y": "total", "fill": "#111827", "r": 3}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
