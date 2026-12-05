---
name: application-tracker
description: Keep the job applications database up to date - discovered jobs, match scores, companies, salaries, apply links, application status, replies and interviews. Use when the user says "حدّث حالة الطلب", "قدّمت على", "وصلني رد", "عندي مقابلة", "لوحة المتابعة", "application status", "tracker", or asks what has been applied to.
---

# Application tracker

Database: `job-hunter/data/jobs.db` (SQLite). Tables: `jobs` (one row per posting), `events` (applications, replies, interviews, offers, rejections, follow-ups), `runs` (search log). Readable copies: `job-hunter/data/jobs.csv`, `events.csv` and the Arabic dashboard `job-hunter/data/DASHBOARD_AR.md`.

## Commands (from the repository root)

```
python3 job-hunter/scripts/jh.py stats
python3 job-hunter/scripts/jh.py show <id>
python3 job-hunter/scripts/jh.py status <id> <status> --note "..."
python3 job-hunter/scripts/jh.py event <id> <type> "details" --date YYYY-MM-DD
python3 job-hunter/scripts/jh.py verify
python3 job-hunter/scripts/jh.py export
```

Statuses: `new` → `shortlisted` → `docs_ready` → `approved` → `applied` → `reply` / `interview` → `offer` / `rejected`; also `withdrawn`, `expired`, `excluded`.
Event types: `application`, `reply`, `interview`, `offer`, `rejection`, `follow_up`, `note`. Logging `application`, `reply`, `interview`, `offer` or `rejection` moves the status automatically.

## Rules

- `approved` is set **only** when the user says in the conversation that he approves applying to that job. `applied` is set only when the user says he has submitted the application (Claude does not submit applications).
- Record what the user reports as he reports it: interview date, time, place or link, interviewer name, reply text. Do not fill in details he did not give.
- Rows are never deleted. Unsuitable or closed jobs become `excluded` or `expired` with a note.
- After any change run `export` so the CSV files and the dashboard match the database, then commit `job-hunter/data/`.
- When asked for the state of things, answer from the database, not from memory: counts by status, what is waiting for the user's approval, follow-ups due (applied more than 7 days ago with no reply), upcoming interviews.
