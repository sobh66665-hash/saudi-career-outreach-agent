# Saudi Career Outreach Agent / LinkedIn Career Manager

An AI-assisted, human-approved career workflow focused on Saudi Arabia. The project now defines a broader LinkedIn Career Manager operating model for profile improvement, content planning, job discovery, respectful outreach, and measurement.

## Current status
**Operating-plan and template MVP.** The repository contains rules and tracking templates. It does not currently sign in to LinkedIn or edit a profile, publish content, send connection requests/messages, or apply to jobs automatically.

## Integration and permission check
- The connected GitHub identity has admin and push permissions on this private repository.
- No LinkedIn-specific connector/action was exposed in the tools available during the integration check. GitHub permission does not imply LinkedIn access.
- No LinkedIn content or outreach has been published or sent by this workflow.
- Do not store LinkedIn credentials, session cookies, access tokens, CVs, or private contact details in this repository.

## Modules
1. **Profile improvement** — recommend headline, About, experience, skills, Featured section, and keywords based only on verified candidate evidence. Candidate applies changes manually.
2. **Content planning** — prepare original Arabic/English drafts and a weekly calendar. Publishing requires explicit approval.
3. **Job discovery** — identify and verify live Saudi opportunities, record fit evidence and gaps, and prioritize applications.
4. **Professional outreach** — research relevant recruiters/hiring contacts, prepare personalized drafts, and track responses. Exact recipient and message require approval before any external action.
5. **Performance review** — track content, job-search, outreach, referrals, interviews, and data quality weekly.

## Workflow
1. Discover a public source or official job posting.
2. Verify facts and record the source URL and date checked.
3. Match the opportunity to the candidate's approved CV/profile facts.
4. Draft a profile edit, post, application plan, or outreach message.
5. Obtain user approval for the exact proposed external action.
6. Execute only manually or through an authorized, compliant integration.
7. Log the actual outcome; never mark a draft as sent or a post as published without evidence.

## Target roles
- Senior Internal Auditor / Internal Audit Manager
- Internal Controls / SOX / ICFR
- Enterprise Risk Management
- Governance, Risk & Compliance (GRC)
- Compliance and assurance roles closely matching the candidate's verified experience

## Guardrails
- No external messages, connection requests, applications, profile edits, or posts without explicit user approval.
- No bulk messaging, automated connection spam, fabricated personalization, or repeated nudges.
- Maximum one polite follow-up after 7–10 business days; never follow up after rejection or opt-out.
- Do not scrape restricted data, bypass access controls, or automate platform interactions contrary to platform terms.
- Label evidence as FACT / INFERENCE / UNKNOWN.
- Prefer official employer pages and current job listings; re-verify stale postings.
- Keep CV and private contact details in a private, access-controlled location rather than this repository.
- Record unavailable metrics as UNKNOWN, not zero.

## Files
- `docs/LINKEDIN_CAREER_MANAGER.md` — full operating model, integration findings, approvals, and MVP sequence
- `docs/OPERATING_RULES.md` — research, evidence, privacy, and outreach rules
- `docs/SEARCH_PLAN.md` — Saudi search strategy and priority order
- `docs/MESSAGE_TEMPLATES.md` — Arabic and English outreach templates
- `data/LEADS_TEMPLATE.csv` — recruiter/contact tracking
- `data/CONTENT_CALENDAR_TEMPLATE.csv` — post planning and publishing log
- `data/JOBS_TRACKER_TEMPLATE.csv` — job discovery and fit tracking
- `data/WEEKLY_METRICS_TEMPLATE.csv` — weekly activity and outcome review

## Initial operating cadence
- Start with two content drafts per week.
- Research up to 15–20 contact records per day only when verified and relevant; this is a research ceiling, not a sending quota.
- Review job fit and stale postings before application recommendations.
- Hold a weekly review to learn from replies, referrals, interviews, and post analytics actually available.

## Next milestones
1. Validate the current CV and target preferences.
2. Review profile-change recommendations before applying them.
3. Pilot the content calendar and verified job tracker.
4. Review one week's metrics and improve the workflow.
5. Consider a LinkedIn publishing/analytics integration only after its availability, authorization scopes, and supported actions are verified.
