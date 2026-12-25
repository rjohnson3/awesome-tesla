#!/usr/bin/env python3
"""Report reachable links and GitHub project health. Never delete or modify entries."""
from __future__ import annotations
import argparse
import concurrent.futures as futures
import datetime as dt
import json
import os
from pathlib import Path
import re
import urllib.error
import urllib.parse
import urllib.request

from build import load_catalog

USER_AGENT = "AwesomeTeslaLinkAudit/1.0 (+https://github.com/rjohnson3/awesome-tesla)"
TIMEOUT = 9

def request(url, method="GET", headers=None):
    return urllib.request.urlopen(urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT, **(headers or {})}), timeout=TIMEOUT)

def check_link(url):
    # GET fallback for sites that block or mishandle HEAD. Do not send secrets to providers.
    for method in ("HEAD", "GET"):
        try:
            with request(url, method, {"Range": "bytes=0-1023"} if method == "GET" else {}) as r:
                return {"url":url,"result":"reachable","code":r.status,"final":r.geturl()}
        except urllib.error.HTTPError as e:
            code = e.code
            if method == "HEAD":
                continue
            return {"url":url,"result":"potentially broken" if code in (404,410) else "indeterminate","code":code,"detail":str(e.reason)}
        except (OSError, ValueError) as e:
            if method == "HEAD": continue
            return {"url":url,"result":"indeterminate","detail":str(e)[:100]}
    return {"url":url,"result":"indeterminate","detail":"No response"}

def repository(url):
    u = urllib.parse.urlsplit(url)
    p = [i for i in u.path.split("/") if i]
    if u.hostname == "github.com" and len(p) >= 2 and re.fullmatch(r"[A-Za-z0-9_.-]+",p[0]) and re.fullmatch(r"[A-Za-z0-9_.-]+",p[1]):
        return p[0]+"/"+p[1].removesuffix(".git")
    return None

def check_repo(name):
    # API token is only sent to the official GitHub API; do not follow redirects with auth.
    api = "https://api.github.com/repos/" + name
    try:
        with request(api, headers={"Accept":"application/vnd.github+json"}) as f:
            r = json.load(f)
        pushed = dt.datetime.fromisoformat(r["pushed_at"].replace("Z","+00:00"))
        stale = (dt.datetime.now(dt.timezone.utc)-pushed).days > 548
        return {"repo":name,"canonical":r["full_name"],"archived":bool(r["archived"]),"disabled":bool(r.get("disabled")),"stale":stale,"last_push":r["pushed_at"]}
    except (OSError, KeyError, ValueError) as e:
        return {"repo":name,"error":str(e)[:120]}

def cell(v):
    return str(v).replace("|","\\|").replace("\n"," ").replace("\r"," ")

def report(results, repos, today):
    reachable = sum(r["result"]=="reachable" for r in results)
    broken = [r for r in results if r["result"]=="potentially broken"]
    uncertain = [r for r in results if r["result"]=="indeterminate"]
    redirected = [r for r in results if r.get("final") and r["final"].rstrip("/") != r["url"].rstrip("/") and urllib.parse.urlsplit(r["url"]).hostname != urllib.parse.urlsplit(r["final"]).hostname]
    flagged = [r for r in repos if r.get("error") or r.get("archived") or r.get("disabled") or r.get("stale") or r.get("canonical") != r["repo"]]
    lines = ["# Public link and maintenance audit", "", f"Run: {today}", "", f"- {len(results)} unique public URLs: {reachable} reachable, {len(broken)} potential broken links, {len(uncertain)} indeterminate.", f"- {len(repos)} GitHub source repositories checked; {len(flagged)} maintenance observations.", "", "Results are signals for manual review, not proof of shutdown, current functionality or security. Rate limits, bot protection and travel regions can affect responses. No accounts were connected and no listings were changed.", "", "## Potential broken links", ""]
    lines += [f"- {cell(r['url'])} (HTTP {r.get('code','?')})" for r in broken] or ["None observed."]
    lines += ["","## Indeterminate requests", ""]
    lines += [f"- {cell(r['url'])} — {cell(r.get('code',r.get('detail','unknown')))}" for r in uncertain] or ["None observed."]
    lines += ["","## Cross-host redirects (check destination)", ""]
    lines += [f"- {cell(r['url'])} → {cell(r['final'])}" for r in redirected] or ["None observed."]
    lines += ["","## Repository health observations", ""]
    for r in flagged:
        if r.get("error"): detail = "Could not verify: " + r["error"]
        else:
            detail = "; ".join(filter(None, ["archived" if r["archived"] else "", "disabled" if r["disabled"] else "", "no push in approximately 18 months" if r["stale"] else "", "canonical repository changed to " + r["canonical"] if r["canonical"] != r["repo"] else "", "last push " + r["last_push"]]))
        lines.append(f"- {cell(r['repo'])}: {cell(detail)}")
    if not flagged: lines.append("None observed.")
    lines += ["","## Unencrypted HTTP links", ""]
    lines += [f"- {cell(r['url'])}" for r in results if r["url"].startswith("http://")] or ["None observed."]
    return "\n".join(lines)+"\n"

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report",type=Path,default=Path("audit-report.md"))
    parser.add_argument("--json",type=Path,default=Path("audit-report.json"))
    parser.add_argument("--workers",type=int,default=10)
    args=parser.parse_args()
    data=load_catalog()
    urls=sorted({link for r in data["resources"] for link in [r["url"],r["privacy_url"],*[s["url"] for s in r["review"]["sources"]]] if link})
    # Only repository-level canonical listing links are checked for activity; individual
    # evidence references do not make their project part of the active directory.
    names=sorted({n for r in data["resources"] if (n:=repository(r["url"]))})
    with futures.ThreadPoolExecutor(max_workers=max(1,min(args.workers,12))) as p:
        results=list(p.map(check_link,urls))
        repos=list(p.map(check_repo,names))
    today=dt.datetime.now(dt.timezone.utc).date().isoformat()
    markdown=report(results,repos,today)
    args.report.write_text(markdown,encoding="utf-8")
    args.json.write_text(json.dumps({"run_date":today,"links":results,"repositories":repos},indent=2)+"\n",encoding="utf-8")
    print(markdown)
    if any(r["result"]=="potentially broken" for r in results):
        print("::warning::Some catalog URLs returned HTTP 404 or 410. Review the audit report.")

if __name__ == "__main__":
    main()
