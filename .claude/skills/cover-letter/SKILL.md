---
name: cover-letter
description: Write a cover letter for one specific job in the language of the posting (Arabic or English), from the candidate's real experience. Use when the user says "خطاب تقديم", "رسالة تغطية", "cover letter", or as part of preparing an application.
---

# Cover letter

Inputs: `job-hunter/CANDIDATE_PROFILE.md`, `job-hunter/private/contact.json`, the posting, and the tailored CV for the same job.

## Language

Arabic posting → Arabic letter. English posting → English letter. Bilingual posting → English, unless the employer is a Saudi government or semi-government body, then Arabic. Do not translate one into the other; write each natively.

## Structure (250–320 words, one page)

1. **Opening:** the exact job title and company as the posting writes them, and where it was seen.
2. **Why this role:** two or three facts from the profile that answer the posting's main requirements, with the real figures where they exist.
3. **Why this employer:** one specific, verifiable point taken from the posting itself. No flattery and nothing about the company that the posting or its official site does not say.
4. **Close:** availability for an interview, phone and email, thanks.

## Rules

- Only facts from the profile. No invented achievements, certificates, years of experience or systems.
- Do not claim a requirement the candidate lacks. If a major one is missing, the letter stays silent on it; it does not pretend.
- No generic filler ("I am a hard-working team player"). Each sentence carries a fact or a reason.
- Arabic: formal modern standard, Arabic punctuation (، ؛ ؟), no English terms unless they are proper names or the posting's own title.
- Address a named person only if the posting names one; otherwise "Dear Hiring Manager" / «السادة إدارة التوظيف في … المحترمين».
- If the salary or notice period is asked for in the posting, leave a marked line for the user to fill; do not decide it.

Save as `cover-letter_<lang>.md` in the job's folder under `job-hunter/applications/`, and as DOCX when the user will upload it (`python3 job-hunter/scripts/build_cv.py --letter <file.md>`). Nothing is sent to the employer by Claude.
