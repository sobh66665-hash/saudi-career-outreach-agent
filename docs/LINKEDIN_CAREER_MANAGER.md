# LinkedIn Career Manager

## Purpose
Extend the Saudi Career Outreach Agent into a human-approved operating system for profile improvement, content planning, job discovery, professional outreach, and outcome measurement.

## Current integration assessment
- Repository: `sobh66665-hash/saudi-career-outreach-agent`.
- The connected GitHub identity currently has repository admin and push permissions.
- No LinkedIn-specific connector/action is exposed to this workflow in the current tool context. This is not proof that no integration exists elsewhere; its existence and permissions remain `UNKNOWN` until independently checked.
- GitHub access does not grant access to a LinkedIn account. Repository files and scheduled GitHub workflows do not themselves sign in to LinkedIn, edit a profile, publish posts, send connection requests, or send messages.
- Treat all proposed LinkedIn work as drafts or manual tracking unless an authorized integration is verified and a test confirms the specific action.
- Do not store LinkedIn passwords, session cookies, access tokens, CVs, or private contact data in this repository.

## Operating modules

### 1. Profile improvement
Maintain a proposed-change checklist for headline, About/summary, experience and quantified achievements, skills, Featured section/portfolio, certifications and education, and Open-to-work preferences/locations.
For every proposed edit, record current text/source, proposed text, evidence from the candidate's approved CV, reason, and status. Do not claim credentials, years of experience, industries, tools, or achievements unless verified against the current CV or confirmed by the candidate. The candidate manually reviews and applies profile changes unless a separately authorized integration is verified and approved.

### 2. Content planning
Build a weekly calendar of original professional content in English or Arabic, aimed at Saudi employers and relevant to internal audit, internal controls, risk, compliance, governance, technology controls, and practical audit lessons.
- Suggested cadence: 2 posts per week initially; adjust based on actual results.
- Each draft needs audience, purpose, source/evidence for factual claims, hook, body, call to action, language, planned date, status, and approval.
- Avoid confidential employer/client information, copied posts, fabricated case studies, and unsupported statistics.
- Drafting is permitted; publishing requires explicit approval of the final post and a verified permitted execution path.

### 3. Job discovery and fit
Prioritize verified live roles in Saudi Arabia matching the approved candidate profile. Capture employer, title, location, source URL, date checked, closing date if stated, essential requirements, fit evidence, gaps/unknowns, application URL, score, and next action.
- Prefer official employer career pages and current postings.
- Re-check a posting before recommending application; mark closed or stale postings clearly.
- Never invent a vacancy, hiring contact, or candidate qualification.
- Keep recruiter research separate from job records and deduplicate vacancies by canonical URL.

### 4. Outreach and relationship tracking
Prepare a separate draft for each recipient based on a verified professional reason for contact. Log profile/source URL, reason for relevance, exact draft version, approval timestamp, sent status/date (only after user confirms sending or a verified integration reports it), reply, and follow-up due date.
- No external action unless the user approves the exact recipient, channel, and content.
- Never infer that a person is hiring solely from an HR title.
- Maximum one polite follow-up after 7–10 business days; none after rejection or opt-out.
- Respect platform terms and applicable privacy requirements. Do not scrape restricted profile data or automate connection/message actions without an authorized, compliant integration.

### 5. Weekly performance review
Review metrics weekly only when evidence is available:
- Profile edits proposed / approved / applied
- Posts drafted / approved / published
- Post impressions, engagement, profile views, and follower growth
- Relevant live jobs discovered, verified, shortlisted, and applied to
- Recruiters researched, outreach drafts approved, messages sent, replies, positive replies, referrals, and interviews
- Time spent, data quality issues, and next experiments

For each metric, identify its evidence source and reporting period. Record unavailable metrics as `UNKNOWN`, never as zero. Separate activity metrics from outcomes. A draft is not a sent message; an application URL opened is not a submitted application; a planned post is not a published post. Use small experiments and change one major variable at a time when possible.

## Approval state machine
`draft → ready_for_review → approved_for_specific_action → executed_and_verified → outcome_logged`

Also allow `rejected`, `expired`, `revoked`, and `blocked`. Approval must specify the action, recipient/audience, channel, exact content/version, timing, and budget where relevant. Material changes require renewed approval. Only the user can approve an external action; an approved draft is not evidence that it was executed.

## Minimum data and privacy
Store only professional data needed for the workflow. Keep candidate CV and private contact details outside this repository in a private, access-controlled location. Do not commit secrets. Before making the repository public, review all existing files for personal information and remove or relocate sensitive material.

## MVP sequence
1. Confirm the current CV and target role preferences.
2. Draft profile recommendations; user applies approved changes manually.
3. Start a two-post-per-week draft calendar.
4. Track verified live jobs and recruiter leads in separate CSV templates.
5. Review results weekly with evidence sources and explicit `UNKNOWN` values for unavailable metrics.
6. Only then evaluate a permitted publishing or analytics integration. No LinkedIn integration is assumed to exist until its authorization, scopes, supported actions, and test results are verified.
