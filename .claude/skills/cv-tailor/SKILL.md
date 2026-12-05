---
name: cv-tailor
description: Produce an ATS-friendly CV tailored to one specific job from the candidate's real experience only. Use when the user says "جهّز السيرة", "خصّص السيرة", "CV مخصص", "tailor my CV", "ATS CV", or after a job is shortlisted for application.
---

# CV tailor

## Inputs

- `job-hunter/CANDIDATE_PROFILE.md` — the only source of experience, education, courses and figures.
- `job-hunter/private/contact.json` — phone and email (kept out of git). If missing, ask the user; never guess.
- The posting (`python3 job-hunter/scripts/jh.py show <id>`) and its `job-match-ats` keyword list.

## Steps

1. Pick the 8–12 keywords from the posting that are **true for the candidate**. Use the posting's exact wording where the meaning is the same as the profile's ("stakeholder management" for "liaise with stakeholders").
2. Write `job-hunter/applications/<id>_<company-slug>_<role-slug>/cv.json`: headline, summary (3–4 lines aimed at this role), 9 competencies, experience in reverse chronological order with the most relevant bullets first, education, courses, languages.
3. Build the file: `python3 job-hunter/scripts/build_cv.py job-hunter/applications/<folder>/cv.json`. Output: `Sultan_AlQurashi_CV_<Company>_<Role>.docx`.
4. Re-read the DOCX text and compare every line with the profile.

## ATS format (enforced by build_cv.py)

Single column, no tables, text boxes, images, icons or headers/footers; standard headings (PROFESSIONAL SUMMARY, KEY COMPETENCIES, PROFESSIONAL EXPERIENCE, EDUCATION, TRAINING & COURSES, LANGUAGES); a standard font; dates as `Mon YYYY – Mon YYYY`; one to two pages. CV language follows the posting's language; an Arabic posting gets an Arabic CV (RTL), all others English.

## Truth rules — no exceptions

- **Nothing is added that is not in the profile**: no employer, title, date, duty, figure, certificate, system or language level. Reordering, selecting and rewording are allowed; inventing is not.
- Job titles and dates stay exactly as in the profile. Figures (200+ travelers daily, 25%, 85%, 70%) are used only as written there.
- A keyword the candidate does not have (PMP, IATA, Amadeus, Sabre, Opera…) is left out of the CV and listed for the user under "نقاط النقص".
- Points marked "للتأكيد" in the profile (for example overlapping dates) are raised with the user before the CV is sent anywhere.

Then set `python3 job-hunter/scripts/jh.py status <id> docs_ready` once the CV, cover letter and outreach message exist. The application itself waits for the user's approval.
