"""Refresh the site's dated, all-time Google Scholar metrics before a Pages build."""

import json
from datetime import date, datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo


PROFILE = "https://scholar.google.com/citations?user=PPIZ2SkAAAAJ&hl=en"
PUBLISHED_SNAPSHOT = "https://rsdhari.github.io/scholar-metrics.json"
DATA = Path(__file__).resolve().parents[1] / "data" / "scholar_metrics.json"


class MetricsTable(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.in_table = False
        self.row = None
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag == "table" and dict(attrs).get("id") == "gsc_rsb_st":
            self.in_table = True
        if self.in_table:
            if tag == "tr":
                self.row = []
            elif tag in ("th", "td") and self.row is not None:
                self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("th", "td") and self.cell is not None:
            self.row.append("".join(self.cell).strip())
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.rows.append(self.row)
            self.row = None
        elif tag == "table" and self.in_table:
            self.in_table = False


def download(url):
    headers = {"User-Agent": "RSD-Academic-Website-Metrics/1.0 (+https://rsdhari.github.io/)"}
    with urlopen(Request(url, headers=headers), timeout=15) as response:
        return response.read().decode(response.headers.get_content_charset() or "utf-8")


def validate(snapshot):
    citations = snapshot["citations"]
    h_index = snapshot["h_index"]
    observed = date.fromisoformat(snapshot["date"])
    if type(citations) is not int or type(h_index) is not int or not 0 <= h_index <= citations:
        raise ValueError("Invalid citation count or h-index")
    if observed > datetime.now(ZoneInfo("Australia/Perth")).date():
        raise ValueError("Snapshot date is in the future")
    validated = {"citations": citations, "h_index": h_index, "date": observed.isoformat()}
    if "i10_index" in snapshot:
        i10_index = snapshot["i10_index"]
        if type(i10_index) is not int or not 0 <= i10_index <= citations // 10:
            raise ValueError("Invalid i10-index")
        validated["i10_index"] = i10_index
    return validated


def extract_snapshot(html, observed):
    table = MetricsTable()
    table.feed(html)
    if not table.rows or table.rows[0][1:2] != ["All"]:
        raise ValueError("Google Scholar's all-time metrics table was not present")
    metrics = {row[0]: row[1] for row in table.rows[1:] if len(row) >= 2}
    return validate({
        "citations": int(metrics["Citations"].replace(",", "")),
        "h_index": int(metrics["h-index"]),
        "date": observed.isoformat(),
        "i10_index": int(metrics["i10-index"].replace(",", "")),
    })


def main():
    fallback = validate(json.loads(DATA.read_text(encoding="utf-8")))
    try:
        today = datetime.now(ZoneInfo("Australia/Perth")).date()
        snapshot = extract_snapshot(download(PROFILE), today)
        print(f"Refreshed Google Scholar metrics for {snapshot['date']}.")
    except (OSError, ValueError, KeyError) as error:
        print(f"::warning::Could not refresh Google Scholar metrics ({error}).")
        snapshot = fallback
        try:
            published = validate(json.loads(download(PUBLISHED_SNAPSHOT)))
            snapshot = max(published, fallback, key=lambda item: item["date"])
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"::warning::Could not read the published snapshot ({error}).")
        print(f"Keeping the snapshot from {snapshot['date']}.")

    DATA.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
