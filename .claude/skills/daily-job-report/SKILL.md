---
name: daily-job-report
description: Run the daily job search cycle and write the Arabic daily report with the 10 best-matching jobs. Use when the scheduled 8:00 Saudi-time task fires, or when the user says "التقرير اليومي", "تقرير الوظائف", "daily job report", "أفضل 10 وظائف".
---

# Daily job report

## Cycle

1. `job-hunter` skill — search all sources and store new postings; `python3 job-hunter/scripts/jh.py verify`.
2. `job-match-ats` skill — score every job from `python3 job-hunter/scripts/jh.py pending`.
3. `python3 job-hunter/scripts/jh.py report` — writes `job-hunter/reports/daily/job-report_<YYYY-MM-DD>.md` (Saudi date) with the top 10 active jobs by score: company, title, city, salary, date posted, required experience, source, original link, reasons for the match, gaps, status.
4. `python3 job-hunter/scripts/jh.py export` — refreshes the CSV files and `DASHBOARD_AR.md`.
5. Read the report once; fix anything that is wrong in the database (not in the report file) and regenerate.
6. Commit `job-hunter/data/` and `job-hunter/reports/` and push to the working branch.
7. Tell the user, in Arabic: how many new jobs, the top 10 as a short table with links, which of them are new today, follow-ups due, and which jobs are waiting for his approval to prepare or send an application.

## Rules

- The report is in Arabic. Job titles and company names stay as the posting wrote them.
- A day with few or no new suitable jobs is reported as such; the list is not padded with weak matches or old postings.
- Jobs found only through search-engine results are marked as unverified in the report.
- For the three best new jobs scoring 70 or more, offer to prepare the tailored CV, cover letter and recruiter message (`cv-tailor`, `cover-letter`, `recruiter-outreach`). Prepare them without asking only if the user has said so as a standing instruction.
- **No application is ever sent** by this cycle.
- State which sources could not be reached that day and why.
