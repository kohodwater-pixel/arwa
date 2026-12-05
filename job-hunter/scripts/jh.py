#!/usr/bin/env python3
"""Sultan AI Job Hunter - tracker database, Workable career-page fetcher, daily report.

Usage (run from the repository root):
  python3 job-hunter/scripts/jh.py init
  python3 job-hunter/scripts/jh.py fetch-workable            # employer career pages on Workable
  python3 job-hunter/scripts/jh.py fetch-board               # Workable public job board, all employers
  python3 job-hunter/scripts/jh.py add jobs.json            # jobs found by web search
  python3 job-hunter/scripts/jh.py pending                  # jobs waiting for a match score
  python3 job-hunter/scripts/jh.py show ID
  python3 job-hunter/scripts/jh.py score ID --score 78 --fit "..." --gaps "..." [--verdict apply|consider|skip]
  python3 job-hunter/scripts/jh.py status ID STATUS [--note "..."]
  python3 job-hunter/scripts/jh.py event ID TYPE "details" [--date YYYY-MM-DD]
  python3 job-hunter/scripts/jh.py verify                   # re-check that tracked postings are still live
  python3 job-hunter/scripts/jh.py report [--date YYYY-MM-DD]
  python3 job-hunter/scripts/jh.py export
  python3 job-hunter/scripts/jh.py stats

Nothing in this script applies to a job or sends anything to an employer.
"""
import argparse
import csv
import datetime as dt
import html
import json
import re
import sqlite3
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "jobs.db"
CONFIG = ROOT / "config" / "search_config.json"
REPORTS = ROOT / "reports" / "daily"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/126.0 Safari/537.36")
RIYADH = dt.timezone(dt.timedelta(hours=3))

STATUSES = ["new", "shortlisted", "docs_ready", "approved", "applied", "reply",
            "interview", "offer", "rejected", "withdrawn", "expired", "excluded"]
STATUS_AR = {
    "new": "جديدة", "shortlisted": "مرشحة للتقديم", "docs_ready": "الملفات جاهزة - بانتظار موافقتك",
    "approved": "تمت الموافقة على التقديم", "applied": "تم التقديم", "reply": "ورد رد",
    "interview": "مقابلة", "offer": "عرض وظيفي", "rejected": "مرفوضة", "withdrawn": "منسحب",
    "expired": "منتهية", "excluded": "مستبعدة",
}
EVENT_TYPES = ["application", "reply", "interview", "offer", "rejection", "follow_up", "note"]

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  source TEXT NOT NULL,
  source_job_id TEXT,
  title TEXT NOT NULL,
  company TEXT,
  city TEXT,
  salary_min INTEGER,
  salary_max INTEGER,
  salary_text TEXT,
  date_posted TEXT,
  valid_through TEXT,
  url TEXT NOT NULL UNIQUE,
  apply_url TEXT,
  employment_type TEXT,
  experience_req TEXT,
  language TEXT,
  description TEXT,
  dedupe_key TEXT,
  discovered_at TEXT NOT NULL,
  last_seen_at TEXT,
  link_verified INTEGER DEFAULT 0,
  match_score INTEGER,
  fit_reasons TEXT,
  gaps TEXT,
  verdict TEXT,
  status TEXT NOT NULL DEFAULT 'new',
  notes TEXT
);
CREATE INDEX IF NOT EXISTS idx_jobs_dedupe ON jobs(dedupe_key);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  job_id INTEGER NOT NULL REFERENCES jobs(id),
  event_date TEXT NOT NULL,
  type TEXT NOT NULL,
  details TEXT
);
CREATE TABLE IF NOT EXISTS runs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  run_at TEXT NOT NULL,
  source TEXT,
  query TEXT,
  found INTEGER,
  added INTEGER,
  note TEXT
);
"""


def now():
    return dt.datetime.now(RIYADH).strftime("%Y-%m-%d %H:%M")


def today():
    return dt.datetime.now(RIYADH).strftime("%Y-%m-%d")


def db():
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def cfg():
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def norm(s):
    s = (s or "").lower()
    s = re.sub(r"[^\w؀-ۿ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def dedupe_key(job):
    return "|".join([norm(job.get("company")), norm(job.get("title")), norm(job.get("city"))])


def strip_html(s):
    s = re.sub(r"<br\s*/?>|</p>|</li>|</h\d>", "\n", s or "", flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\n{3,}", "\n\n", html.unescape(s)).strip()


def insert_job(con, job):
    """Insert one job. Returns (id, 'added'|'duplicate'|'seen')."""
    job = dict(job)
    job["dedupe_key"] = dedupe_key(job)
    row = con.execute("SELECT id FROM jobs WHERE url=?", (job["url"],)).fetchone()
    if row:
        con.execute("UPDATE jobs SET last_seen_at=? WHERE id=?", (now(), row["id"]))
        return row["id"], "seen"
    if job.get("company") and job.get("title"):
        row = con.execute("SELECT id FROM jobs WHERE dedupe_key=?", (job["dedupe_key"],)).fetchone()
        if row:
            con.execute("UPDATE jobs SET last_seen_at=? WHERE id=?", (now(), row["id"]))
            return row["id"], "duplicate"
    cols = ["source", "source_job_id", "title", "company", "city", "salary_min", "salary_max",
            "salary_text", "date_posted", "valid_through", "url", "apply_url", "employment_type",
            "experience_req", "language", "description", "dedupe_key", "link_verified", "notes",
            "status"]
    vals = [job.get(c) for c in cols]
    vals[cols.index("status")] = job.get("status") or "new"
    vals[cols.index("link_verified")] = int(bool(job.get("link_verified")))
    cur = con.execute(
        f"INSERT INTO jobs ({','.join(cols)},discovered_at,last_seen_at) "
        f"VALUES ({','.join('?' * len(cols))},?,?)", vals + [now(), now()])
    return cur.lastrowid, "added"


# ---------------------------------------------------------------- Sabbar

def http_get(url, timeout=30):
    """Polite GET through curl (uses the environment proxy). Returns (status, text)."""
    r = subprocess.run(["curl", "-s", "-g", "-L", "-m", str(timeout), "-A", UA,
                        "-w", "\n%{http_code}", url], capture_output=True)
    out = r.stdout.decode("utf-8", "replace")
    body, _, code = out.rpartition("\n")
    return (int(code) if code.isdigit() else 0), body


def ld_json(page):
    out = []
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
        try:
            out.append(json.loads(m.group(1)))
        except ValueError:
            pass
    return out


def sabbar_listing(base, path, page):
    url = f"{base}/en/jobs/{path}" + (f"?page={page}" if page > 1 else "")
    code, body = http_get(url)
    if code != 200:
        return url, []
    for d in ld_json(body):
        if isinstance(d, dict) and d.get("@type") == "ItemList":
            return url, d.get("itemListElement", [])
    return url, []


def sabbar_detail(base, path):
    url = base + urllib.parse.quote(path, safe="/:-_.~%")
    code, body = http_get(url)
    if code != 200:
        return url, code, None
    for d in ld_json(body):
        if isinstance(d, dict) and d.get("@type") == "JobPosting":
            exp = None
            m = re.search(r'<span class="mx-2">\s*(\d+\s*-\s*\d+|\d+\+?)\s*(?:<!--.*?-->\s*)*years', body)
            if m:
                exp = re.sub(r"\s+", "", m.group(1)) + " years"
            sal = None
            m = re.search(r'"salaryRange"\s*:\s*"([^"]+)"', body)
            if m:
                sal = m.group(1)
            return url, code, {"ld": d, "experience": exp, "salary_range": sal, "html": body}
    return url, code, None


def cmd_fetch_sabbar(a):
    c = cfg()
    if c["sources"].get("sabbar", {}).get("mode") == "disabled":
        sys.exit("Sabbar is disabled in search_config.json (removed at the user's request).")
    base = c["sources"]["sabbar"]["base"]
    inc = re.compile(c["title_include_regex"], re.I)
    exc = re.compile(c["title_exclude_regex"], re.I)
    max_age = c["max_posting_age_days"]
    floor = c["salary_exclude_if_stated_max_below"]
    con = db()
    seen_paths, totals = set(), {"listed": 0, "title_ok": 0, "live": 0, "added": 0, "gone": 0,
                                 "old": 0, "low_salary": 0, "dup": 0}
    paths = ["r-" + x for x in c["sabbar_role_slugs"]] + c.get("sabbar_extra_paths", [])
    for slug in paths:
        found = added = 0
        for page in range(1, a.pages + 1):
            _, items = sabbar_listing(base, slug, page)
            time.sleep(1)
            if not items:
                break
            for it in items:
                path, name = it.get("url", ""), it.get("name", "")
                jid = path.rsplit("id-", 1)[-1]
                if not path or jid in seen_paths:
                    continue
                seen_paths.add(jid)
                totals["listed"] += 1
                title = name.split(" is needed")[0].strip()
                if not inc.search(title) or exc.search(title):
                    continue
                totals["title_ok"] += 1
                found += 1
                if con.execute("SELECT 1 FROM jobs WHERE source='sabbar' AND source_job_id=?",
                               (jid,)).fetchone():
                    con.execute("UPDATE jobs SET last_seen_at=? WHERE source_job_id=?", (now(), jid))
                    totals["dup"] += 1
                    continue
                url, code, det = sabbar_detail(base, path)
                time.sleep(1)
                if not det:
                    totals["gone"] += 1          # 410 = posting closed or not public
                    continue
                totals["live"] += 1
                ld = det["ld"]
                posted = (ld.get("datePosted") or "")[:10]
                if posted:
                    age = (dt.date.fromisoformat(today()) - dt.date.fromisoformat(posted)).days
                    if age > max_age:
                        totals["old"] += 1
                        continue
                smin = smax = None
                bs = (ld.get("baseSalary") or {}).get("value") or {}
                if bs.get("unitText") == "MONTH":
                    smin = bs.get("minValue") or bs.get("value")
                    smax = bs.get("maxValue") or bs.get("value")
                stext = None
                m = re.search(r"([\d,]{4,})\s*(?:<[^>]*>\s*)*-\s*(?:<[^>]*>\s*)*([\d,]{4,})\s*(?:<[^>]*>\s*)*/\s*(?:<[^>]*>\s*)*Month",
                              det["html"])
                if m:
                    smin, smax = (int(x.replace(",", "")) for x in m.groups())
                if smin:
                    stext = f"{smin:,} - {smax:,} SAR/month" if smax and smax != smin else f"{smin:,} SAR/month"
                if smax and smax < floor:
                    totals["low_salary"] += 1
                    continue
                addr = (ld.get("jobLocation") or {}).get("address") or {}
                desc = strip_html(ld.get("description"))
                job = {
                    "source": "sabbar", "source_job_id": jid, "title": ld.get("title") or title,
                    "company": (ld.get("hiringOrganization") or {}).get("name"),
                    "city": addr.get("addressLocality"),
                    "salary_min": smin, "salary_max": smax, "salary_text": stext,
                    "date_posted": posted, "valid_through": (ld.get("validThrough") or "")[:10],
                    "url": url, "apply_url": url,
                    "employment_type": ld.get("employmentType"),
                    "experience_req": det["experience"],
                    "language": "ar" if re.search(r"[؀-ۿ]{20,}", desc[:400]) else "en",
                    "description": desc, "link_verified": 1,
                }
                _, state = insert_job(con, job)
                if state == "added":
                    totals["added"] += 1
                    added += 1
                else:
                    totals["dup"] += 1
        con.execute("INSERT INTO runs (run_at,source,query,found,added) VALUES (?,?,?,?,?)",
                    (now(), "sabbar", slug, found, added))
        con.commit()
        print(f"  {slug}: relevant titles {found}, added {added}", flush=True)
    print(json.dumps(totals))


# ---------------------------------------------------------------- Workable career pages

def cmd_fetch_workable(a):
    """Employer career pages hosted on Workable (machine-readable .md endpoints)."""
    c = cfg()
    wk = c["sources"]["workable"]
    inc = re.compile(c["title_include_regex"], re.I)
    exc = re.compile(c["title_exclude_regex"], re.I)
    con = db()
    for comp in c["workable_companies"]:
        seen, found, added = set(), 0, 0
        for q in [""] + c["workable_queries"]:
            url = f"{wk['base']}/{comp}/jobs.md" + (f"?query={urllib.parse.quote(q)}&location[0][country]=Saudi+Arabia" if q else "")
            code, body = http_get(url)
            time.sleep(1)
            if code != 200:
                continue
            for line in body.splitlines():
                cells = [x.strip() for x in line.strip().strip("|").split("|")]
                if len(cells) != 7 or not cells[6].startswith("[View]("):
                    continue
                title, _dept, loc, typ, sal, posted, link = cells
                link = link[7:-1]
                if link in seen:
                    continue
                seen.add(link)
                if "Saudi Arabia" not in loc or not inc.search(title) or exc.search(title):
                    continue
                found += 1
                page_url = link[:-3] if link.endswith(".md") else link
                if con.execute("SELECT 1 FROM jobs WHERE url=?", (page_url,)).fetchone():
                    con.execute("UPDATE jobs SET last_seen_at=? WHERE url=?", (now(), page_url))
                    continue
                code, md = http_get(link)
                time.sleep(1)
                if code != 200:
                    continue
                head = re.search(r"^> (.+)$", md, re.M)
                company = head.group(1).split(" · ")[0].strip() if head else comp
                apply = re.search(r"\]\((https://apply\.workable\.com/[^)]+/apply)\)", md)
                desc = re.sub(r"\n\s*\n+", "\n", md.split("## Apply")[0])
                job = {"source": "workable", "source_job_id": page_url.rsplit("/", 1)[-1], "title": title,
                       "company": company, "city": loc.replace(", Saudi Arabia", ""),
                       "salary_text": None if sal in ("—", "-", "") else sal, "date_posted": posted,
                       "url": page_url, "apply_url": apply.group(1) if apply else page_url,
                       "employment_type": None if typ in ("—", "") else typ,
                       "language": "en", "description": desc, "link_verified": 1}
                _, state = insert_job(con, job)
                added += state == "added"
            if not q and "Use the search endpoint" not in body:
                break                      # small company: full list already returned
        con.execute("INSERT INTO runs (run_at,source,query,found,added) VALUES (?,?,?,?,?)",
                    (now(), "workable", comp, found, added))
        con.commit()
        print(f"  {comp}: relevant titles {found}, added {added}", flush=True)


def cmd_fetch_board(a):
    """Workable public job board (jobs.workable.com): keyword search across all employers."""
    c = cfg()
    base = c["sources"]["workable_board"]["base"]
    inc = re.compile(c["title_include_regex"], re.I)
    exc = re.compile(c["title_exclude_regex"], re.I)
    con = db()
    seen, tot_found, tot_added = set(), 0, 0
    for days in (7, c["max_posting_age_days"]):
        for q in c["target_titles"] + c["similar_titles"] + c.get("board_extra_queries", []):
            url = f"{base}/jobs.md?query={urllib.parse.quote_plus(q)}&location=Saudi+Arabia&day_range={days}"
            code, body = http_get(url)
            time.sleep(1)
            if code != 200:
                continue
            found = added = 0
            for line in body.split("\n---")[0].splitlines():
                cells = [x.strip() for x in line.strip().strip("|").split("|")]
                if len(cells) != 6 or not cells[5].startswith("[View]("):
                    continue
                title, company, loc, _wp, typ, link = cells
                link = link[7:-1]
                if link in seen or "Saudi Arabia" not in loc:
                    continue
                seen.add(link)
                if not inc.search(title) or exc.search(title):
                    continue
                found += 1
                page = link[:-3]
                job = {"source": "workable_board", "source_job_id": page.rsplit("/", 1)[-1], "title": title,
                       "company": company, "city": loc.replace(", Saudi Arabia", ""), "url": page}
                if con.execute("SELECT 1 FROM jobs WHERE url=? OR dedupe_key=?", (page, dedupe_key(job))).fetchone():
                    con.execute("UPDATE jobs SET last_seen_at=? WHERE url=? OR dedupe_key=?", (now(), page, dedupe_key(job)))
                    continue
                code, md = http_get(link)
                time.sleep(1)
                if code != 200:
                    continue
                ap = re.search(r"\[Apply for this job\]\(([^)]+)\)", md)
                job.update({"apply_url": ap.group(1) if ap else page, "employment_type": typ or None,
                            "language": "ar" if re.search(r"[\u0600-\u06FF]{20,}", md[:600]) else "en",
                            "description": re.sub(r"\n\s*\n+", "\n", md), "link_verified": 1,
                            "notes": f"نُشر خلال آخر {days} يوماً (اللوحة لا تعرض التاريخ بالضبط)"})
                _, state = insert_job(con, job)
                added += state == "added"
            tot_found += found
            tot_added += added
            con.execute("INSERT INTO runs (run_at,source,query,found,added) VALUES (?,?,?,?,?)",
                        (now(), "workable_board", f"{q} ({days}d)", found, added))
            con.commit()
    print(f"workable_board: relevant titles {tot_found}, added {tot_added}")


def cmd_verify(a):
    """Re-check tracked Sabbar and Workable links; mark closed postings as expired."""
    con = db()
    rows = con.execute("SELECT id,url,source,valid_through FROM jobs WHERE status NOT IN "
                       "('expired','excluded','rejected','withdrawn')").fetchall()
    n = 0
    for r in rows:
        expired = bool(r["valid_through"]) and r["valid_through"] < today()
        if not expired and r["source"] in ("workable", "workable_board"):
            code, _ = http_get(r["url"])
            time.sleep(1)
            expired = code in (404, 410)
        if expired:
            con.execute("UPDATE jobs SET status='expired' WHERE id=?", (r["id"],))
            n += 1
    con.commit()
    print(f"checked {len(rows)}, marked expired {n}")


# ---------------------------------------------------------------- tracker

def cmd_init(a):
    db().commit()
    print(f"database ready: {DB}")


def cmd_add(a):
    con = db()
    jobs = json.loads(Path(a.file).read_text(encoding="utf-8"))
    res = {"added": 0, "duplicate": 0, "seen": 0}
    for j in jobs:
        if any(h in (j.get("url") or "") + (j.get("apply_url") or "") for h in cfg().get("excluded_sources", [])):
            print("skipped (excluded source):", j.get("url"), file=sys.stderr)
            continue
        if not j.get("url") or not j.get("title"):
            print("skipped (needs title and url):", j, file=sys.stderr)
            continue
        jid, state = insert_job(con, j)
        res[state] += 1
        print(jid, state, j["title"], "|", j.get("company"))
    con.execute("INSERT INTO runs (run_at,source,query,found,added) VALUES (?,?,?,?,?)",
                (now(), "web_search", a.file, len(jobs), res["added"]))
    con.commit()
    print(json.dumps(res))


def cmd_pending(a):
    con = db()
    rows = con.execute("SELECT id,source,title,company,city,salary_text,date_posted,experience_req,"
                       "url,substr(description,1,?) AS description FROM jobs "
                       "WHERE match_score IS NULL AND status='new' ORDER BY id", (a.chars,)).fetchall()
    for r in rows:
        print(json.dumps(dict(r), ensure_ascii=False))
    print(f"# {len(rows)} jobs waiting for a score", file=sys.stderr)


def cmd_show(a):
    r = db().execute("SELECT * FROM jobs WHERE id=?", (a.id,)).fetchone()
    if not r:
        sys.exit("no such job")
    for k in r.keys():
        print(f"{k}: {r[k]}")
    for e in db().execute("SELECT * FROM events WHERE job_id=? ORDER BY event_date", (a.id,)):
        print(f"event {e['event_date']} {e['type']}: {e['details']}")


def cmd_score(a):
    if not 0 <= a.score <= 100:
        sys.exit("score must be 0-100")
    con = db()
    verdict = a.verdict or ("apply" if a.score >= 70 else "consider" if a.score >= 55 else "skip")
    status = "excluded" if verdict == "skip" else None
    con.execute("UPDATE jobs SET match_score=?, fit_reasons=?, gaps=?, verdict=?, "
                "status=COALESCE(?,status) WHERE id=?",
                (a.score, a.fit, a.gaps, verdict, status, a.id))
    con.commit()
    print(f"job {a.id}: {a.score}/100 ({verdict})")


def cmd_status(a):
    if a.status not in STATUSES:
        sys.exit("status must be one of: " + ", ".join(STATUSES))
    con = db()
    con.execute("UPDATE jobs SET status=?, notes=COALESCE(?,notes) WHERE id=?", (a.status, a.note, a.id))
    con.execute("INSERT INTO events (job_id,event_date,type,details) VALUES (?,?,?,?)",
                (a.id, today(), "note", f"status -> {a.status}" + (f": {a.note}" if a.note else "")))
    con.commit()
    print(f"job {a.id}: {a.status}")


def cmd_event(a):
    if a.type not in EVENT_TYPES:
        sys.exit("type must be one of: " + ", ".join(EVENT_TYPES))
    con = db()
    con.execute("INSERT INTO events (job_id,event_date,type,details) VALUES (?,?,?,?)",
                (a.id, a.date or today(), a.type, a.details))
    auto = {"application": "applied", "reply": "reply", "interview": "interview",
            "offer": "offer", "rejection": "rejected"}
    if a.type in auto:
        con.execute("UPDATE jobs SET status=? WHERE id=?", (auto[a.type], a.id))
    con.commit()
    print(f"job {a.id}: logged {a.type}")


def cmd_stats(a):
    con = db()
    print("total jobs:", con.execute("SELECT COUNT(*) FROM jobs").fetchone()[0])
    for r in con.execute("SELECT status,COUNT(*) n FROM jobs GROUP BY status ORDER BY n DESC"):
        print(f"  {r['status']}: {r['n']}")
    for r in con.execute("SELECT source,COUNT(*) n FROM jobs GROUP BY source ORDER BY n DESC"):
        print(f"  source {r['source']}: {r['n']}")


def cmd_export(a):
    con = db()
    out = ROOT / "data" / "jobs.csv"
    cols = ["id", "match_score", "verdict", "status", "title", "company", "city", "salary_text",
            "date_posted", "source", "link_verified", "url", "apply_url", "fit_reasons", "gaps",
            "discovered_at", "notes"]
    rows = con.execute(f"SELECT {','.join(cols)} FROM jobs ORDER BY COALESCE(match_score,-1) DESC, id").fetchall()
    with out.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows([list(r) for r in rows])
    ev = ROOT / "data" / "events.csv"
    with ev.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["job_id", "title", "company", "event_date", "type", "details"])
        for r in con.execute("SELECT e.job_id,j.title,j.company,e.event_date,e.type,e.details "
                             "FROM events e JOIN jobs j ON j.id=e.job_id ORDER BY e.event_date,e.id"):
            w.writerow(list(r))
    # Arabic dashboard
    md = ["# لوحة متابعة الوظائف", "", f"آخر تحديث: {now()} (توقيت السعودية)", "",
          "## ملخص الحالات", "", "| الحالة | العدد |", "|---|---|"]
    for r in con.execute("SELECT status,COUNT(*) n FROM jobs GROUP BY status ORDER BY n DESC"):
        md.append(f"| {STATUS_AR.get(r['status'], r['status'])} | {r['n']} |")
    md += ["", "## الطلبات النشطة", "",
           "| # | التوافق | المسمى | الشركة | المدينة | الراتب | الحالة | الرابط |", "|---|---|---|---|---|---|---|---|"]
    for r in con.execute("SELECT * FROM jobs WHERE status NOT IN ('excluded','expired') "
                         "ORDER BY COALESCE(match_score,-1) DESC, id"):
        md.append(f"| {r['id']} | {r['match_score'] if r['match_score'] is not None else '-'} | {r['title']} | "
                  f"{r['company'] or 'غير مذكورة'} | {r['city'] or 'غير مذكورة'} | "
                  f"{r['salary_text'] or 'غير معلن'} | {STATUS_AR.get(r['status'], r['status'])} | "
                  f"[فتح]({r['apply_url'] or r['url']}) |")
    md += ["", "## المقابلات والردود", ""]
    evs = con.execute("SELECT e.*,j.title,j.company FROM events e JOIN jobs j ON j.id=e.job_id "
                      "WHERE e.type!='note' ORDER BY e.event_date DESC,e.id DESC").fetchall()
    if evs:
        md += ["| التاريخ | النوع | الوظيفة | التفاصيل |", "|---|---|---|---|"]
        md += [f"| {e['event_date']} | {e['type']} | {e['title']} - {e['company']} | {e['details'] or ''} |" for e in evs]
    else:
        md.append("لا توجد طلبات مرسلة أو ردود أو مقابلات مسجلة حتى الآن.")
    (ROOT / "data" / "DASHBOARD_AR.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"exported {len(rows)} jobs -> {out}, {ev}, DASHBOARD_AR.md")


def cmd_report(a):
    c = cfg()
    con = db()
    date = a.date or today()
    top = con.execute("SELECT * FROM jobs WHERE match_score IS NOT NULL AND status NOT IN "
                      "('excluded','expired','rejected','withdrawn') "
                      "ORDER BY match_score DESC, date_posted DESC LIMIT ?", (c["report_top_n"],)).fetchall()
    new_today = con.execute("SELECT COUNT(*) FROM jobs WHERE source!='sabbar' AND substr(discovered_at,1,10)=?", (date,)).fetchone()[0]
    total = con.execute("SELECT COUNT(*) FROM jobs WHERE source!='sabbar'").fetchone()[0]
    excl = con.execute("SELECT COUNT(*) FROM jobs WHERE source!='sabbar' AND status IN ('excluded','expired')").fetchone()[0]
    sal = c["salary_target_sar_monthly"]
    L = [f"# التقرير اليومي للوظائف — {date}", "",
         f"- النطاق: {c['country_ar']} (كل المناطق) — الراتب المستهدف {sal['min']:,} إلى {sal['max']:,} ريال شهرياً",
         f"- وظائف جديدة اكتُشفت اليوم: **{new_today}** — إجمالي قاعدة البيانات: {total} — مستبعدة أو منتهية: {excl}",
         "- لم يُرسل أي طلب توظيف. التقديم يتم بعد موافقتك فقط.", "",
         f"## أفضل {len(top)} وظائف مناسبة", ""]
    if not top:
        L.append("لا توجد وظائف مقيّمة اليوم.")
    for i, r in enumerate(top, 1):
        verified = "تم فتح الإعلان والتحقق منه" if r["link_verified"] else "من نتائج محرك البحث — افتح الرابط للتأكد من أنه ما زال متاحاً"
        L += [f"### {i}. {r['title']} — {r['company'] or 'الشركة غير مذكورة'}", "",
              f"- **التوافق:** {r['match_score']}/100",
              f"- **المدينة:** {r['city'] or 'غير مذكورة في الإعلان'}",
              f"- **الراتب:** {r['salary_text'] or 'غير معلن'}",
              f"- **تاريخ النشر:** {r['date_posted'] or 'غير مذكور'}",
              f"- **الخبرة المطلوبة:** {r['experience_req'] or 'غير محددة'}",
              f"- **المصدر:** {r['source']} ({verified})",
              f"- **رابط التقديم:** {r['apply_url'] or r['url']}",
              f"- **أسباب التوافق:** {r['fit_reasons'] or '-'}",
              f"- **نقاط النقص:** {r['gaps'] or '-'}",
              f"- **الحالة:** {STATUS_AR.get(r['status'], r['status'])} (رقم الوظيفة في القاعدة: {r['id']})"]
        if r["valid_through"]:
            L.append(f"- **آخر موعد للإعلان:** {r['valid_through']}")
        if r["notes"]:
            L.append(f"- **ملاحظة:** {r['notes']}")
        L.append("")
    ev = con.execute("SELECT e.*,j.title,j.company FROM events e JOIN jobs j ON j.id=e.job_id "
                     "WHERE e.type!='note' ORDER BY e.event_date DESC LIMIT 10").fetchall()
    L += ["## الطلبات والردود والمقابلات", ""]
    L += [f"- {e['event_date']} — {e['type']} — {e['title']} ({e['company']}): {e['details'] or ''}" for e in ev] \
        or ["لا يوجد جديد."]
    runs = con.execute("SELECT source,COUNT(*) q,SUM(found) f,SUM(added) a FROM runs "
                       "WHERE source!='sabbar' AND substr(run_at,1,10)=? GROUP BY source", (date,)).fetchall()
    L += ["", "## مصادر بحث اليوم", ""]
    L += [f"- {r['source']}: {r['q']} استعلام، {r['f'] or 0} نتيجة ذات صلة، {r['a'] or 0} أضيفت" for r in runs] \
        or ["لم يسجل بحث في هذا التاريخ."]
    L += ["", "> الرواتب والتواريخ والمتطلبات منقولة من الإعلانات كما هي؛ ما لم يذكره الإعلان كُتب «غير معلن»."]
    REPORTS.mkdir(parents=True, exist_ok=True)
    out = REPORTS / f"job-report_{date}.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("init").set_defaults(f=cmd_init)
    x = s.add_parser("fetch-sabbar"); x.add_argument("--pages", type=int, default=2); x.set_defaults(f=cmd_fetch_sabbar)
    x = s.add_parser("add"); x.add_argument("file"); x.set_defaults(f=cmd_add)
    x = s.add_parser("pending"); x.add_argument("--chars", type=int, default=1500); x.set_defaults(f=cmd_pending)
    x = s.add_parser("show"); x.add_argument("id", type=int); x.set_defaults(f=cmd_show)
    x = s.add_parser("score"); x.add_argument("id", type=int); x.add_argument("--score", type=int, required=True)
    x.add_argument("--fit", required=True); x.add_argument("--gaps", required=True)
    x.add_argument("--verdict", choices=["apply", "consider", "skip"]); x.set_defaults(f=cmd_score)
    x = s.add_parser("status"); x.add_argument("id", type=int); x.add_argument("status"); x.add_argument("--note"); x.set_defaults(f=cmd_status)
    x = s.add_parser("event"); x.add_argument("id", type=int); x.add_argument("type"); x.add_argument("details")
    x.add_argument("--date"); x.set_defaults(f=cmd_event)
    s.add_parser("fetch-workable").set_defaults(f=cmd_fetch_workable)
    s.add_parser("fetch-board").set_defaults(f=cmd_fetch_board)
    s.add_parser("verify").set_defaults(f=cmd_verify)
    x = s.add_parser("report"); x.add_argument("--date"); x.set_defaults(f=cmd_report)
    s.add_parser("export").set_defaults(f=cmd_export)
    s.add_parser("stats").set_defaults(f=cmd_stats)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
