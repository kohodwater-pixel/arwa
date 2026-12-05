---
name: recruiter-outreach
description: Draft a short professional message from the candidate to a recruiter or hiring manager about a specific job - LinkedIn connection note, LinkedIn message, email, and a follow-up. Use when the user says "رسالة لمسؤول التوظيف", "راسل الريكروتر", "recruiter message", "LinkedIn message", "follow up".
---

# Recruiter outreach

Drafts only. **Claude never sends a message, connection request or email**; the candidate copies and sends it himself.

Inputs: `job-hunter/CANDIDATE_PROFILE.md`, `job-hunter/private/contact.json`, the posting, the match analysis.

## Produce, in the posting's language

| Piece | Limit | Content |
|---|---|---|
| LinkedIn connection note | 300 characters | Who he is, the exact role, one relevant fact |
| LinkedIn message / InMail | 80–120 words | Role and reference, two relevant facts with figures, a clear ask (a short call, or confirmation the CV was received) |
| Email | subject + 120–160 words | Same, with the CV attached and phone number |
| Follow-up (7 days after applying) | 50–70 words | Polite reminder with the application date and one new point |

## Rules

- Facts from the profile only. No exaggeration and no claimed mutual connection or referral.
- The recruiter's name, title and email are used only if they appear in the posting or the user provides them. **Never guess an email address or a name.** If unknown, write `[اسم مسؤول التوظيف]` and tell the user how to find the person (the posting's "Meet the hiring team", the company's LinkedIn page).
- Respectful and brief: no pressure, no repeated chasing — one follow-up, then one final note after another 10 days.
- Arabic messages use a formal greeting («السلام عليكم ورحمة الله وبركاته، الأستاذ/ة …»).

Save as `outreach_<lang>.md` in the job's folder under `job-hunter/applications/`. When the user reports a message was sent or answered, log it: `python3 job-hunter/scripts/jh.py event <id> follow_up "..."` or `reply "..."`.
