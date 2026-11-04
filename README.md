# Global Network Builder

A human-approved, multilingual operating system for discovering, understanding, building, and maintaining meaningful professional relationships worldwide.

## Product direction
The primary objective is global relationship capital, not job hunting. Build a diverse network across founders, entrepreneurs, investors, executives, creators, subject-matter experts, professional communities, and people with shared interests or complementary experience. The former Saudi career workflow remains a secondary capability.

## Current implementation status
Foundation / design-and-template MVP. This branch introduces the Global Network Builder operating model and normalized CSV templates for people, organizations, relationship history, research sources, language profiles, communication drafts, and follow-ups. These are schemas/templates, not a live database or deployed application.

This repository does not sign in to LinkedIn or other social platforms, scrape restricted data, publish content, send connection requests/messages, or execute follow-ups automatically.

## Core modules
1. Global People Discovery — identify relevant people from public, permitted sources and verify their current professional context.
2. Relationship Intelligence — record why a relationship may be meaningful, shared interests, context, and mutually relevant value.
3. Multilingual Context — choose communication language from a person's stated preference or reliable evidence. Country is a discovery clue, never proof of an individual's language.
4. Engagement Preparation — draft individualized connection notes, replies, comments, and follow-ups for human review.
5. Relationship Management — maintain an evidence-based interaction history and respectful follow-up schedule.
6. Network Analytics — measure verified network growth, geographic and sector diversity, meaningful conversations, and sustained relationships.
7. Career Opportunities (secondary) — retain verified job discovery as an optional use case, not the main success metric.

## Global discovery principles
- Include people across countries, regions, industries, languages, and career stages.
- Suggested categories: founders/entrepreneurs, investors, executives/business owners, creators/influencers, finance and technology experts, educators, and professional communities.
- Avoid geographic or sector quotas that encourage weak records. Diversity is a portfolio objective, not a reason to lower evidence standards.
- Prefer official organization pages, public professional profiles, event-speaker pages, public interviews, and other lawful, accessible sources.
- Record the exact source URL and date checked. Mark uncertain facts UNKNOWN; do not infer current role, location, or language from weak evidence.
- Do not scrape restricted profile data, bypass access controls, or automate platform activity contrary to platform terms.

## Language policy — all languages
- Support any language the workflow can reliably identify and process; do not limit the system to Arabic and English.
- Prefer a person's explicitly stated preferred language.
- Otherwise use reliable evidence from their own public posts, profile, interviews, or official materials.
- Country or nationality alone must never be treated as proof of language.
- Preserve the original-language draft and provide an Arabic translation for the user's review when translation is available.
- Record language evidence, confidence, and translation-review status. If uncertain, ask for review rather than pretending certainty.
- Do not send machine-translated text without the user's approval of the exact recipient, channel, and final text.

## Approval and external-action policy
draft → ready_for_review → approved_by_user → executed_by_user_or_authorized_integration → outcome_logged

- Discovery and draft preparation do not authorize external contact.
- No connection request, direct message, comment, post, email, invitation, or follow-up without explicit approval of the exact person, channel, and content.
- An approved draft is not evidence it was sent. Mark it sent only after user confirmation or verified evidence from an authorized integration.
- No bulk messaging, spam, fabricated personalization, or repeated nudges.
- Respect opt-outs and do-not-contact flags.
- No platform integration is assumed to exist until authorization, scopes, terms, and supported actions are verified.

## Privacy and data minimization
- Store only professional information necessary to manage the relationship.
- Use public professional sources; do not collect sensitive personal information.
- Do not commit passwords, session cookies, access tokens, private email/phone details, CVs, or private conversation contents.
- Keep the repository private and review data before any visibility change.
- Record source and verification date for material profile facts.

## Measurement
Primary measures: verified people and organizations added; geographic and sector diversity; evidence quality and freshness; connection acceptance when actually observable; meaningful conversations and mutual engagement; relationship continuity and collaboration opportunities.

Treat unavailable metrics as UNKNOWN, not zero. Do not optimize for raw contact counts at the expense of relevance or trust.

## Files
- docs/GLOBAL_NETWORK_BUILDER.md — product scope, workflows, governance, privacy, and MVP sequence
- docs/LINKEDIN_CAREER_MANAGER.md — legacy operating notes retained for reference; apply the global policy in the new document
- docs/SEARCH_PLAN.md — legacy Saudi-focused search plan; secondary only until replaced by a global research plan
- data/PEOPLE_TEMPLATE.csv — person records
- data/ORGANIZATIONS_TEMPLATE.csv — organization records
- data/RELATIONSHIP_HISTORY_TEMPLATE.csv — interaction history
- data/RESEARCH_SOURCES_TEMPLATE.csv — source and verification ledger
- data/LANGUAGE_PROFILES_TEMPLATE.csv — language evidence and confidence
- data/COMMUNICATION_DRAFTS_TEMPLATE.csv — multilingual drafts and approval evidence
- data/FOLLOWUPS_TEMPLATE.csv — consent-aware follow-up queue
- Existing job and content templates remain available for secondary workflows.

## Initial pilot
Begin with a small, diverse research batch (for example, 10 candidates discovered and 5 shortlisted per day only when verified). These are optional research limits, not quotas and not sending targets. Review quality, language accuracy, and usefulness before increasing volume.

## Explicitly out of scope in this phase
- LinkedIn or other social-platform login and API integration
- Automated scraping or outbound actions
- Automatic publishing or messaging
- Paid data providers or new subscriptions
- Deployment, database hosting, or production changes
- Enabling R3 discovery automation or R4 engagement automation before separate approval
