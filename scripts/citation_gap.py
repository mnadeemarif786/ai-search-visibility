"""Citation-gap list from AI search answers.

Input: a JSON dataset export from hyperbach/ai-search-answers on Apify
(one row per answer, with brand_cited and cited_domains fields).

Output: the domains AI engines cite most, and the domains they cite in
answers where your own site is NOT cited. The second list is your
outreach list: pages to get mentioned on.

Usage:
    python citation_gap.py dataset.json
"""
import collections
import json
import sys


def domains(row):
    out = []
    for c in row.get("cited_domains") or []:
        out.append(c if isinstance(c, str) else c.get("domain"))
    return {d for d in out if d}


def main(path):
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)
    answered = [r for r in rows if r.get("status") == "answered"]
    cited = collections.Counter()
    gap = collections.Counter()
    competitors = collections.Counter()
    for r in answered:
        d = domains(r)
        cited.update(d)
        if not r.get("brand_cited"):
            gap.update(d)
        for c in r.get("competitors_named") or []:
            competitors[c if isinstance(c, str) else c.get("name")] += 1

    print(f"{len(answered)} answered rows\n")
    print("Most cited domains:")
    for d, n in cited.most_common(15):
        print(f"  {n:3}  {d}")
    print("\nCited where your site is not (outreach list):")
    for d, n in gap.most_common(15):
        print(f"  {n:3}  {d}")
    print("\nCompetitors named:")
    for c, n in competitors.most_common(10):
        print(f"  {n:3}  {c}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
