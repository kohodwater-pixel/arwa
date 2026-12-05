---
name: job-match-ats
description: Score how well a job posting matches the candidate's CV out of 100, with reasons, gaps and ATS keywords. Use after a job search, when the user pastes a job description and asks "هل تناسبني", "قيّم الوظيفة", "نسبة التوافق", "match score", "ATS score", or before tailoring a CV.
---

# Job match and ATS scoring

Inputs: `job-hunter/CANDIDATE_PROFILE.md` and the full posting text (`python3 job-hunter/scripts/jh.py show <id>`, or the text the user pasted). Score only from what the posting says and what the profile says.

## Rubric (100 points)

| Criterion | Points | How to judge |
|---|---|---|
| Role and duties fit | 30 | Share of the posting's main duties the candidate has actually done |
| Sector fit | 15 | Airport, aviation services, hospitality, travel and tourism, project administration, facilities and security score highest |
| Experience level | 15 | Years and seniority asked against the profile; a role asking 8+ years of management loses most of these points |
| Hard requirements | 15 | Degree, certificates (PMP, IATA, GDS such as Amadeus/Sabre), licences, systems. A missing mandatory requirement gives 0 here and caps the total at 60 |
| Language | 10 | Arabic native, English proficient |
| Location | 5 | Madinah 5; elsewhere in Saudi Arabia 3 (relocation); outside 0 |
| Salary | 10 | Stated and inside 8,000–12,000 SAR: 10; stated above: 8; not stated: 5; stated 7,000–7,999: 3; below 7,000: excluded |

Caps: a missing mandatory requirement caps the total at 60. An entry-level role (agent, clerk, trainee, 0–1 year) clearly below the candidate's current level is capped at 65 unless its stated salary is inside the target.

Verdict: 70+ `apply`, 55–69 `consider`, below 55 `skip`.

## Output per job

1. Company, title, city, salary as stated (or «غير معلن»), date posted, original apply link.
2. Score out of 100 with the per-criterion breakdown.
3. **أسباب التوافق:** each tied to a real line of the profile.
4. **نقاط النقص:** every requirement the candidate does not meet, stated plainly. A gap is never hidden and never "covered" by wording.
5. **ATS keywords:** exact phrases from the posting, split into *already true for the candidate* (to use in the CV) and *not true* (must not be added).

Save: `python3 job-hunter/scripts/jh.py score <id> --score N --fit "..." --gaps "..."` (the verdict follows the score unless `--verdict` is given). Write fit and gaps in Arabic.

## Rules

- No invented requirements, salaries or dates. If the posting text is short, say the score is based on limited information.
- If the posting says "Saudi nationals only", record it as a point to confirm with the candidate; nationality is not assumed from the name.
- Duplicates and expired postings are not scored; mark them `python3 job-hunter/scripts/jh.py status <id> excluded --note "..."` or `expired`.
