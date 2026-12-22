#!/usr/bin/env python3
"""Google AI answers (AI Overviews / AI Mode) in Search Console, via Google's Search Console MCP server.

Usage: python3 site-ops/tools/ai_overview.py [--days 28 | --days 7] [--end YYYY-MM-DD] [site ...]
       (default sites: sukinobi okurinochizu; default end: 3 days ago, the last settled day)
Prints JSON per site: AI-answer impressions/clicks/CTR for the period and the one before it,
the share of all search clicks that came through AI answers, top pages, and how a click change
splits into "AI answers" vs "the rest of search".

How it is fetched (Search Console API has no such field; only the MCP server does):
  POST https://searchconsole.googleapis.com/mcp  JSON-RPC  method=tools/call  name=query
  arguments: siteUrl (exact property name), startDate, endDate, scope="GENERATIVE_AI",
             dimensions=["PAGE"] for pages. Put it in `scope`: `type`/`searchType` give an error.
  QUERY dimension is not available for the GENERATIVE_AI scope.
  Auth: the same service account as googleapi.py, scope webmasters.readonly.
"""
import argparse, datetime as dt, json, sys, urllib.error, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import googleapi as g

MCP = "https://searchconsole.googleapis.com/mcp"
DEFAULT = ["sukinobi", "okurinochizu"]


def mcp_query(tok, args):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "query", "arguments": args}}
    req = urllib.request.Request(MCP, data=json.dumps(body).encode(), headers={
        "Authorization": "Bearer " + tok, "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=90))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"MCP HTTP {e.code}: {e.read().decode()[:300]}")
    if "error" in r:
        raise SystemExit(f"MCP error: {json.dumps(r['error'])[:300]}")
    res = r["result"]
    if res.get("isError"):
        raise SystemExit(f"MCP tool error: {json.dumps(res.get('content'))[:300]}")
    return (res.get("structuredContent") or json.loads(res["content"][0]["text"])).get("rows", [])


def totals(rows):
    i = sum(r.get("impressions", 0) for r in rows)
    c = sum(r.get("clicks", 0) for r in rows)
    return {"impressions": int(i), "clicks": int(c), "ctr_pct": round(100 * c / i, 2) if i else 0.0}


def period(tok, prop, start, end):
    base = {"siteUrl": prop, "startDate": start, "endDate": end, "dataState": "FINAL"}
    ai = totals(mcp_query(tok, {**base, "scope": "GENERATIVE_AI"}))
    overall = totals(mcp_query(tok, {**base, "scope": "OVERALL"}))
    pages = mcp_query(tok, {**base, "scope": "GENERATIVE_AI", "dimensions": ["PAGE"], "rowLimit": 1000})
    pages = [{"page": r["keys"][0], "impressions": int(r.get("impressions", 0)), "clicks": int(r.get("clicks", 0))}
             for r in pages]
    share = round(100 * ai["clicks"] / overall["clicks"], 1) if overall["clicks"] else 0.0
    return {"start": start, "end": end, "ai": ai, "overall": overall, "ai_click_share_pct": share, "pages": pages}


def pct(a, b):
    return round(100 * (a - b) / b, 1) if b else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--end", default=str(dt.date.today() - dt.timedelta(days=3)))
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("sites", nargs="*")
    a = ap.parse_args()
    tok = g.token("https://www.googleapis.com/auth/webmasters.readonly")
    end = dt.date.fromisoformat(a.end)
    cur = (end - dt.timedelta(days=a.days - 1), end)
    prev = (cur[0] - dt.timedelta(days=a.days), cur[0] - dt.timedelta(days=1))
    out = {}
    for s in a.sites or DEFAULT:
        c = period(tok, g.SITES[s], *map(str, cur))
        p = period(tok, g.SITES[s], *map(str, prev))
        pp = {x["page"]: x for x in p.pop("pages")}
        pages = c.pop("pages")
        for x in pages:
            q = pp.get(x["page"], {"impressions": 0, "clicks": 0})
            x["prev_impressions"], x["prev_clicks"] = q["impressions"], q["clicks"]
        d_all = c["overall"]["clicks"] - p["overall"]["clicks"]
        d_ai = c["ai"]["clicks"] - p["ai"]["clicks"]
        out[s] = {
            "current": c, "previous": p,
            "change_pct": {"ai_impressions": pct(c["ai"]["impressions"], p["ai"]["impressions"]),
                           "ai_clicks": pct(c["ai"]["clicks"], p["ai"]["clicks"]),
                           "all_clicks": pct(c["overall"]["clicks"], p["overall"]["clicks"])},
            "click_change": {"all": d_all, "from_ai_answers": d_ai, "from_rest_of_search": d_all - d_ai},
            "top_pages_by_impressions": sorted(pages, key=lambda x: -x["impressions"])[:a.top],
            "top_pages_by_clicks": [x for x in sorted(pages, key=lambda x: (-x["clicks"], -x["impressions"])) if x["clicks"]][:a.top],
        }
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
