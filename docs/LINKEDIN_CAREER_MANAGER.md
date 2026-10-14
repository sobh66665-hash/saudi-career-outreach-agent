# LinkedIn Career Manager

## Purpose
Extend the Saudi Career Outreach Agent into a human-approved operating system for profile improvement, content planning, job discovery, professional outreach, and outcome measurement.

## Current integration assessment
- Repository: `sobh66665-hash/saudi-career-outreach-agent`.
- The connected GitHub identity currently has repository admin and push permissions.
- No LinkedIn-specific connector/action is exposed in the tools available to this workflow. GitHub access does not grant access to a LinkedIn account.
- Therefore this repository currently stores the operating plan and templates; it does not itself sign in to LinkedIn, edit the profile, publish posts, send connection requests, or send messages.
- Do not store LinkedIn passwords, session cookies, access tokens, CVs, or private contact data in this repository.

## Operating modules

### 1. Profile improvement
Maintain a proposed-change checklist for:
- Headline
- About / summary
- Experience and quantified achievements
- Skills and keyword alignment
- Featured section / portfolio
- Certifications and education
- Open-to-work preferences and target locations

For every proposed edit, record current text/source, proposed text, evidence from the candidate's approved CV, reason, and status. Do not claim credentials, years of experience, industries, tools, or achievements unless verified against the current CV or confirmed by the candidate. The candidate manually reviews and applies profile changes.

### 2. Content planning
Build a weekly calendar of original professional content in English or Arabic, aimed at Saudi employers and relevant to internal audit, internal controls, risk, compliance, governance, technology controls, and practical audit lessons.
- Suggested cadence: 2 posts per week initially; adjust based on actual results.
- Each draft needs audience, purpose, source/evidence for factual claims, hook, body, call to action, language, planned date, status, and approval.
- Avoid confidential employer information, client information, copied posts, fabricated case studies, and unsupported statistics.
- Drafting is permitted; publishing requires explicit approval of the final post.

### 3. Job discovery and fit
Prioritize verified live roles in Saudi Arabia matching the approved candidate profile. Capture employer, title, location, source URL, date checked, closing date if stated, essential requirements, fit evidence, gaps/unknowns, application URL, score, and next action.
- Prefer official employer career pages and current postings.
- Re-check a posting before recommending application; mark closed or stale postings clearly.
- Never invent a vacancy, hiring contact, or candidate qualification.
- Keep recruiter research separate from job records and deduplicate by canonical URL.

### 4. Outreach and relationship tracking
Prepare a separate draft for each recipient based on a verified professional reason for contact. Log profile/source URL, reason for relevance, exact draft version, approval timestamp, sent status/date (only after user confirms sending or a verified integration reports it), reply, and follow-up due date.
- No external action unless the user approves the exact recipient, channel, and content.
- Never infer that a person is hiring solely from an HR title.
- Maximum one polite follow-up after 7–10 business days; none after rejection or opt-out.
- Respect platform terms and applicable privacy requirements. Do not scrape restricted profile data or automate connection/message actions without an authorized, compliant integration.

### 5. Weekly performance review
Review the following metrics weekly:
- Profile edits proposed / approved / applied
- Posts drafted / approved / published
- Post impressions, engagement, profile views, and follower growth only when the platform makes these metrics available
- Relevant live jobs discovered, verified, shortlisted, and applied to
- Recruiters researched, outreach drafts approved, messages sent, replies, positive replies, referrals, and interviews
- Time spent, data quality issues, and next experiments

Record unavailable metrics as `UNKNOWN`, never as zero. Separate activity metrics from outcomes. Use small experiments and change one major variable at a time when possible.

## Approval state machine
`draft → ready_for_review → approved_by_user → executed_by_user_or_authorized_integration → outcome_logged`

Only the user can approve an external action. A draft must never be treated as sent, and an approved draft is not evidence that it was actually sent.

## Minimum data and privacy
Store only professional data needed for the workflow. Keep candidate CV and private contact details outside this repository in a private, access-controlled location. Do not commit secrets. Before making the repository public, review all existing files for personal information and remove or relocate sensitive material.

## MVP sequence
1. Confirm the current CV and target role preferences.
2. Draft profile recommendations; user applies approved changes manually.
3. Start a two-post-per-week draft calendar.
4. Track verified live jobs and recruiter leads in separate CSV templates.
5. Review results weekly.
6. Only then evaluate a permitted publishing or analytics integration. No LinkedIn integration is assumed to exist until its authorization, available scopes, and supported actions are verified.
