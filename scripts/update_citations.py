#!/usr/bin/env python3
"""Fetch Google Scholar citation data via SerpAPI and update _data/citations.json
+ _data/citations_history.json + _data/citation_papers.json (every paper's count and a
log of which papers gained citations each day). Key is read from env SERPAPI_KEY (never hardcoded)."""
import os, sys, json, urllib.request, urllib.parse, datetime

AUTHOR_ID = "EjmzseUAAAAJ"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIT = os.path.join(ROOT, "_data", "citations.json")
HIST = os.path.join(ROOT, "_data", "citations_history.json")
PAPERS = os.path.join(ROOT, "_data", "citation_papers.json")

# per-paper key -> lowercase title substring to match SerpAPI article titles
PAPER_MATCH = {
    "2510.20867": "incentivizing consistent",
    "2510.18053": "adaptive divergence regularized",
    "2510.18072": "fine-tuning flow matching generative models with intermediate",
    "2407.05010": "prance",
    "ORW-CFM-W2": "online reward-weighted fine-tuning of flow matching",
    "LBC":        "learnable behavior control",
    "GDI":        "generalized data distribution iteration",
    "SP-VLA":     "sp-vla",
    "VarCon":     "variational supervised contrastive",
    "2605.29438": "elegantvla",
    "2607.09039": "generalized poisson flow",
    "Tt8lCe1NrW": "boundary-aware evidence selection",
    "8Oc3Mx754M": "=batched contextual reinforcement",   # "=": exact title, so BCR II / the arXiv twin never match
    "d4wrBuJ4xo": "procedure-aware reinforcement learning",
    "2506.07459": "proteinzero",
    "2610.36578": "audiorsi",
    "2610.22236": "=training-free on-policy distillation",
    "2611.21885": "=language models can rewrite their own weights",
}

# Hand corrections the monotonic guard would otherwise undo, held until the given date.
# Scholar briefly merged a stranger's "Co-evolving policy distillation" (8 citations)
# into TF-OPD's entry; the live profile split it back out by 2026-11-16 (TF-OPD = 1).
# SerpAPI's cache can still show the merged 8, so until the date below no fetched
# value raises these entries. Keys are PAPER_MATCH keys or Scholar citation ids.
HOLD = {}   # TF-OPD hold expired 2026-11-30 (re-added entry hMod-77fHWUC shows its true value)

# Entries he deleted from Scholar. A SerpAPI response that still lists one is a cache
# from before the deletion: its totals still count that entry, and the monotonic guard
# would lock them in. Such a fetch is skipped as a whole. Each rule expires on its date.
DELETED = {
    "co-evolving policy distillation": "2026-12-31",   # stranger's paper, removed 2026-11-16
}

def stale_titles(arts, today):
    return [t for t, until in DELETED.items() if today <= until
            and any(t in (a.get("title") or "").lower() for a in arts)]

def held(key, today):
    return key in HOLD and today <= HOLD[key]

def title_match(a, sub):
    t = (a.get("title") or "").strip().lower()
    return t == sub[1:] if sub.startswith("=") else sub in t

def fetch():
    key = os.environ.get("SERPAPI_KEY")
    if not key:
        print("ERROR: SERPAPI_KEY not set", file=sys.stderr); sys.exit(1)
    q = urllib.parse.urlencode({
        "engine": "google_scholar_author", "author_id": AUTHOR_ID,
        "api_key": key, "num": 100})
    with urllib.request.urlopen("https://serpapi.com/search?" + q, timeout=60) as r:
        return json.load(r)

def cites(a): return (a.get("cited_by", {}) or {}).get("value") or 0

def track_papers(arts, today):
    """Keep every paper's count and log each rise as {date, id, title, from, to}.
    Counts only move up, like the totals: SerpAPI's cache can lag the live profile, so a
    lower fetch is ignored and the rise is logged once it passes the highest count seen.
    The first run only records a baseline; a paper that appears later is logged from 0."""
    st = {"papers": {}, "log": []}
    if os.path.exists(PAPERS):
        with open(PAPERS, encoding="utf-8") as f:
            st = json.load(f)
    baseline = not st["papers"]
    for a in arts:
        pid = a.get("citation_id") or a.get("title", "").strip().lower()
        if not pid: continue
        n = int(cites(a))
        if held(pid, today): continue
        p = st["papers"].setdefault(pid, {"cites": n if baseline else 0, "since": today})
        p["title"], p["year"] = a.get("title", ""), a.get("year", "")
        if n <= p["cites"]: continue
        e = next((e for e in st["log"] if e["date"] == today and e["id"] == pid), None)
        if e: e["to"] = n          # a second run on the same day extends today's entry
        else: st["log"].append({"date": today, "id": pid, "title": p["title"], "from": p["cites"], "to": n})
        p["cites"] = n
    with open(PAPERS, "w", encoding="utf-8") as f:
        json.dump(st, f, indent=1, ensure_ascii=False); f.write("\n")
    gains = [e for e in st["log"] if e["date"] == today]
    lines = ["+%d  %s (%d -> %d)" % (e["to"] - e["from"], e["title"][:80], e["from"], e["to"])
             for e in sorted(gains, key=lambda e: e["from"] - e["to"])]
    head = ("Baseline: %d papers" % len(st["papers"]) if baseline else
            "Citation gains today: +%d across %d papers" % (sum(e["to"] - e["from"] for e in gains), len(gains)))
    print(head); print("\n".join(lines))
    summ = os.environ.get("GITHUB_STEP_SUMMARY")
    if summ:
        with open(summ, "a", encoding="utf-8") as f:
            f.write("### %s\n\n" % head + "".join("- %s\n" % l for l in lines))
    return head, lines

def main():
    d = fetch()
    if "error" in d:
        print("SerpAPI error:", d["error"], file=sys.stderr); sys.exit(1)
    stale = stale_titles(d.get("articles", []), datetime.date.today().isoformat())
    if stale:
        print("SerpAPI cache predates a Scholar deletion (%s); data left unchanged." % ", ".join(stale))
        return

    # total / indices from cited_by table
    total = h_index = i10 = None
    for row in d.get("cited_by", {}).get("table", []):
        if "citations" in row: total = row["citations"].get("all")
        if "h_index" in row:   h_index = row["h_index"].get("all")
        if "i10_index" in row: i10 = row["i10_index"].get("all")
    if not total:
        print("ERROR: no total citations parsed", file=sys.stderr); sys.exit(1)

    # citations per year (honest Scholar histogram)
    by_year = [{"year": g.get("year"), "citations": g.get("citations")}
               for g in d.get("cited_by", {}).get("graph", []) if g.get("year")]

    # load existing json, preserve unknown fields
    with open(CIT, encoding="utf-8") as f:
        cur = json.load(f)
    cur["_updated"] = datetime.date.today().isoformat()
    cur["_source"]  = "Google Scholar (%s) via SerpAPI" % AUTHOR_ID
    # Monotonic guard: citation counts don't go down. SerpAPI's cached Scholar
    # data can lag the live profile by days, so never let a stale (lower) fetch
    # regress the stored numbers. Once SerpAPI catches up (>= stored), it wins.
    cur["_total"] = max(int(total), int(cur.get("_total") or 0))
    if h_index: cur["_h_index"]   = max(int(h_index), int(cur.get("_h_index") or 0))
    if i10:     cur["_i10_index"] = max(int(i10),     int(cur.get("_i10_index") or 0))
    if by_year:
        # adopt the fetched histogram only if it's at least as fresh as stored
        fetched_sum = sum((y.get("citations") or 0) for y in by_year)
        stored_sum  = sum((y.get("citations") or 0) for y in cur.get("_by_year", []))
        if fetched_sum >= stored_sum:
            cur["_by_year"] = by_year

    # per-paper counts (monotonic; keep old value if a paper isn't matched)
    arts = d.get("articles", [])
    for k, sub in PAPER_MATCH.items():
        if held(k, cur["_updated"]): continue
        hit = next((a for a in arts if title_match(a, sub)), None)
        if hit is not None:
            cur[k] = max(int(cites(hit)), int(cur.get(k) or 0))

    with open(CIT, "w", encoding="utf-8") as f:
        json.dump(cur, f, indent=2, ensure_ascii=False); f.write("\n")

    # append daily history point (idempotent per date)
    hist = []
    if os.path.exists(HIST):
        with open(HIST, encoding="utf-8") as f:
            hist = json.load(f)
    today = datetime.date.today().isoformat()
    hist = [h for h in hist if h.get("date") != today]
    hist.append({"date": today, "total": int(cur["_total"])})  # the number the site shows (monotonic), not a lagging fetch
    hist.sort(key=lambda h: h["date"])
    with open(HIST, "w", encoding="utf-8") as f:
        json.dump(hist, f, indent=2, ensure_ascii=False); f.write("\n")

    print("Updated: total=%s h=%s i10=%s  by_year=%d  papers=%d  history=%d" %
          (total, h_index, i10, len(by_year), len(PAPER_MATCH), len(hist)))

    head, lines = track_papers(arts, today)
    msg = os.environ.get("CITATION_MSG")   # the workflow puts today's gains in the commit message
    if msg:
        with open(msg, "w", encoding="utf-8") as f:
            f.write("chore: daily citation update [skip ci]\n\n%s\n%s\n" % (head, "\n".join(lines)))

if __name__ == "__main__":
    main()
