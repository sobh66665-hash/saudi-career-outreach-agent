# Saudi Career Outreach Agent

An AI-assisted, human-approved job-search workflow focused on Saudi Arabia.

## Goal
Find relevant public professional profiles and hiring channels for roles aligned with **Senior Internal Audit, Internal Controls, Risk, Compliance, and Governance**, then prepare concise, personalized outreach and track follow-ups without spamming people.

## Current status
**Foundation / manual-review MVP.** This repository provides workflow rules, a lead schema, a search plan, and message templates. It does not yet run a scheduled search or send messages automatically.

## Workflow
1. Search public sources and company career pages for relevant recruiters, talent-acquisition professionals, and hiring managers.
2. Record work-relevant information with a source URL and date checked.
3. Score relevance and prioritize strong contacts.
4. Draft a message based on a genuine, verified professional context.
5. Review the recipient, message, and CV attachment before sending.
6. Log the outcome and respect requests not to be contacted.

## Target roles
- Senior Internal Auditor / Internal Audit Manager
- Internal Controls / SOX / ICFR
- Enterprise Risk Management
- Governance, Risk & Compliance (GRC)
- Compliance and assurance roles closely matching the candidate's experience

## Guardrails
- Human approval is required before every external message or CV transmission.
- No bulk messaging, automated connection spam, fabricated personalization, or repeated nudges.
- Do not collect sensitive personal information or infer personal traits.
- Prefer public professional contact channels and platform features that permit the intended use.
- Store source URLs, dates, status, and do-not-contact flags.
- Do not upload the candidate's CV or personal contact details to this repository. Keep the CV in a private, access-controlled location.

## Files
- `docs/OPERATING_RULES.md` — research and outreach rules
- `docs/SEARCH_PLAN.md` — search strategy and priority order
- `docs/MESSAGE_TEMPLATES.md` — concise Arabic and English message templates
- `data/LEADS_TEMPLATE.csv` — lead tracking schema

## First operating target
Research up to 15–20 candidate records per day only when each record has a verifiable source and meets the relevance threshold. This is a research target, not a message-sending quota. Quality beats volume.

## Next milestones
1. Validate the candidate's current CV and target role/location preferences.
2. Pilot with 10 manually verified contacts.
3. Measure positive replies, referrals, and relevant job leads.
4. Automate permitted public-source discovery and draft generation only after the pilot; keep external sending approval-gated.
