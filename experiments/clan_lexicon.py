"""W04 by clan and repertoire. See clan-lexicon-plan.md.

Applies the unchanged W04 rule to three inputs that stay outside this repository:

  --dominica  S01 DominicaCodas.csv (clan, unit and coda type labels)
  --pacific   S02 pacific_coda_data.csv (clan labels)
  --remote    S62R folder with the 33 Haifa .xls sheets (needs xlrd)

Each input is checked against the SHA-256 recorded in SOURCES.md. Run:

  python3 -I experiments/clan_lexicon.py --dominica D.csv --pacific P.csv --remote DIR [--counts out.csv]
"""
import argparse
import collections
import csv
import hashlib
import sys
from pathlib import Path

SHA = {
    "dominica": "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45",
    "pacific": "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf",
}
# Dates scored once in F04. Excluded here as a conservative window, whatever the file.
F04_WINDOW = ("2015-04-01", "2015-12-31")


def check(path, key):
    digest = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    if digest != SHA[key]:
        sys.exit(f"{key}: SHA-256 {digest} does not match SOURCES.md")


def w04(g1, g2, g3):
    """Unchanged W04 label for the first three gaps in seconds, or None."""
    if g1 >= 0.22 and g2 >= 0.22 and 0.015 <= g3 < 0.16:
        return "sharp" if g3 / ((g1 + g2) / 2) < 1 / 3 else "mild"
    return None


class Table:
    def __init__(self):
        self.n = collections.Counter()

    def add(self, label, long):
        self.n[(label, long)] += 1

    def counts(self):
        s1, s0 = self.n[("sharp", True)], self.n[("sharp", False)]
        m1, m0 = self.n[("mild", True)], self.n[("mild", False)]
        return s1, s1 + s0, m1, m1 + m0

    def line(self, name):
        s1, s, m1, m = self.counts()
        odds = (s1 + 0.5) * (m - m1 + 0.5) / ((s - s1 + 0.5) * (m1 + 0.5))
        return f"{name}: sharp {s1}/{s}, mild {m1}/{m}, odds ratio {odds:.1f} (0.5 added to each cell)"


def by_group(tables):
    """Groups with both classes: how many have a higher, lower or equal sharp rate."""
    hi = lo = eq = 0
    for t in tables.values():
        s1, s, m1, m = t.counts()
        if s and m:
            a, b = s1 / s, m1 / m
            hi, lo, eq = hi + (a > b), lo + (a < b), eq + (a == b)
    return hi, lo, eq


def dominica(path, rows_out):
    check(path, "dominica")
    seen, total, clans, units, dates = set(), Table(), {}, {}, {}
    types = collections.Counter()
    dups = 0
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            n = int(r["nClicks"])
            if n < 4:
                continue
            d, m, y = r["Date"].replace("-", "/").split("/")
            iso = f"{y}-{m}-{d}"
            if F04_WINDOW[0] <= iso <= F04_WINDOW[1]:
                continue
            gaps = [float(r[f"ICI{i}"]) for i in range(1, 10)]
            label = w04(*gaps[:3])
            if not label:
                continue
            # Same date, click count and gaps within 2 ms: another view of one coda.
            key = (iso, n, tuple(round(g / 0.002) for g in gaps))
            if key in seen:
                dups += 1
                continue
            seen.add(key)
            long = n >= 7
            total.add(label, long)
            for store, k in ((clans, r["Clan"]), (units, r["Unit"]), (dates, iso)):
                store.setdefault(k, Table()).add(label, long)
            if label == "sharp":
                types[(r["CodaType"], long)] += 1
            rows_out.append(("S01", r["Clan"], r["Unit"], iso, label, long))
    print(f"S01 Dominica (exploratory), {dups} repeated views removed")
    print(" ", total.line("all"))
    for k in sorted(clans):
        print(" ", clans[k].line(f"clan {k}"))
    print("  units with both classes, sharp higher/lower/equal:", by_group(units))
    print("  dates with both classes, sharp higher/lower/equal:", by_group(dates))
    print("  sharp codas by labelled type and outcome:", sorted(types.items(), key=lambda x: -x[1]))


def pacific(path, rows_out):
    check(path, "pacific")
    total, clans, dates = Table(), {}, {}
    types = collections.Counter()
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            try:
                n = int(r["nclicks"])
                gaps = [float(r[f"ICI{i}"]) for i in (1, 2, 3)]
            except ValueError:
                continue
            if n < 4:
                continue
            label = w04(*gaps)
            if not label:
                continue
            long = n >= 7
            total.add(label, long)
            clans.setdefault(r["clan_name"], Table()).add(label, long)
            dates.setdefault(r["date"], Table()).add(label, long)
            if label == "sharp":
                types[(r["clan_name"], r["coda_type"], long)] += 1
            rows_out.append(("S02", r["clan_name"], "", r["date"], label, long))
    print("S02 Pacific (exploratory)")
    print(" ", total.line("all"))
    for k in sorted(clans):
        print(" ", clans[k].line(f"clan {k}"))
    print("  dates with both classes, sharp higher/lower/equal:", by_group(dates))
    print("  sharp codas by clan, type and outcome:", sorted(types.items(), key=lambda x: -x[1]))


def remote(folder, rows_out):
    import xlrd  # only needed for the S62R sheets

    total, files, near_birth = Table(), {}, Table()
    for path in sorted(Path(folder).glob("*.xls")):
        sheet = xlrd.open_workbook(str(path)).sheet_by_index(0)
        for i in range(sheet.nrows):
            t = [v for v in sheet.row_values(i) if v != ""]
            if len(t) < 4:
                continue
            label = w04(*(t[k + 1] - t[k] for k in range(3)))
            if not label:
                continue
            long = len(t) >= 7
            total.add(label, long)
            files.setdefault(path.stem, Table()).add(label, long)
            if not (path.stem.startswith("CETI23-") and 184 <= int(path.stem[6:9]) <= 192):
                near_birth.add(label, long)
            rows_out.append(("S62R", "", path.stem, "", label, long))
    print(f"S62R remote sheets (unseen check, {len(files)} files with eligible codas)")
    print(" ", total.line("all"))
    print(" ", near_birth.line("without CETI23-184 to 192"))
    print("  files with both classes, sharp higher/lower/equal:", by_group(files))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--dominica")
    p.add_argument("--pacific")
    p.add_argument("--remote")
    p.add_argument("--counts", help="optional CSV of per-group counts, no source rows")
    a = p.parse_args()
    rows = []
    if a.dominica:
        dominica(a.dominica, rows)
    if a.pacific:
        pacific(a.pacific, rows)
    if a.remote:
        remote(a.remote, rows)
    if a.counts:
        agg = collections.Counter(rows)
        with open(a.counts, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["source", "clan", "unit_or_file", "date", "label", "seven_or_more", "codas"])
            for key in sorted(agg):
                w.writerow([*key[:5], int(key[5]), agg[key]])
