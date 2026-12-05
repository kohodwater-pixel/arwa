---
name: job-hunter
description: Search for real, currently open jobs in Saudi Arabia for the candidate in job-hunter/CANDIDATE_PROFILE.md and store them in the tracker database. Use when the user says "ابحث عن وظائف", "بحث الوظائف", "job search", "find jobs", "Sultan AI Job Hunter", "شغّل البحث", or when the daily scheduled search fires.
---

# Job Hunter — search

Entry point of the Sultan AI Job Hunter system. Everything lives in `job-hunter/`. Run commands from the repository root.

## Before searching

1. Read `job-hunter/CANDIDATE_PROFILE.md` (the only source of facts about the candidate) and `job-hunter/config/search_config.json` (country, salary target, titles, sources). If the profile is missing, stop and ask the user for the CV; do not search from memory of an earlier session.
2. `python3 job-hunter/scripts/jh.py init` (safe to repeat).

## Search, in this order

1. **Workable public job board (direct):** `python3 job-hunter/scripts/jh.py fetch-board`. It searches `jobs.workable.com/jobs.md` for every title in the config, limited to Saudi Arabia and the last 7 and 30 days, opens each relevant posting and skips duplicates. The board gives no exact posting date, only the day range.
2. **Employer career pages on Workable (direct):** `python3 job-hunter/scripts/jh.py fetch-workable` reads `https://apply.workable.com/<company>/jobs.md` for each company in `workable_companies` (Tibah Airports, Eram Talent, Qiddiya, SEVEN, Ninja and others), with the exact posting date and the official apply link. Add a company slug to the config when a new relevant employer is found.
3. **Web search** (WebSearch tool) for LinkedIn, Bayt, Indeed Saudi Arabia, GulfTalent, Naukrigulf and employer career sites. Use the titles in `target_titles`, `similar_titles` and `titles_ar`, with city names (Madinah, Jeddah, Makkah, Riyadh, Dammam, AlUla, NEOM, Red Sea) and the current month. Search in English and in Arabic.
4. Save web-search finds as a JSON list (`source, title, company, city, salary_text, date_posted, url, apply_url, experience_req, language, description, link_verified`) and load them with `python3 job-hunter/scripts/jh.py add <file.json>`. Set `link_verified` to 1 only if you opened the posting itself.
5. `python3 job-hunter/scripts/jh.py verify` to mark closed postings as expired.

Do not stop at the listed titles: any role whose duties match the candidate's real experience (airport and lounge passenger services, hospitality front line, project administration, operations supervision, security and safety supervision, customer service, administration) is in scope.

## Hard rules

- **Never invent** a job, company, salary, date, requirement or link. A field the posting does not state is left empty and reported as «غير معلن».
- **Sabbar is not used** (user instruction, 2026-12-06): do not fetch it, do not cite it, and block it in web searches (`blocked_domains: ["sabbar.com"]`). `jh.py add` refuses its links.
- **Respect the sites.** No bypassing Cloudflare or other bot protection, no logging in, no CAPTCHA solving. LinkedIn, Indeed, Bayt, GulfTalent and Naukrigulf are reached through search-engine results only; Jadarat needs the candidate's own Nafath login and is searched by the candidate. One request per second at most on sites fetched directly.
- A posting found only in a search result is recorded with `link_verified: 0` and the report says so.
- Exclude expired postings, duplicates, roles outside Saudi Arabia, and roles that need a licence, degree or profession the candidate does not have (engineering, medical, accounting, IATA/GDS-only ticketing roles are scored low, not hidden).
- **Never apply, register on a job site, or message an employer.** Applications are sent by the candidate, after explicit approval.

## After searching

Hand over to `job-match-ats` to score every job returned by `python3 job-hunter/scripts/jh.py pending`, then to `daily-job-report`.
