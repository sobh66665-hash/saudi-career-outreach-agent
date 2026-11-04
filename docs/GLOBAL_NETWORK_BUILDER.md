# Global Network Builder — Operating Specification

## 1. Mission and success definition
Build and maintain a diverse, worldwide network of meaningful professional relationships. The primary objective is not obtaining a job. Career opportunities may emerge naturally, but they are secondary outcomes.

The system should help the user discover people, understand their public professional context, identify genuine common ground, prepare respectful multilingual introductions, and maintain a reliable history of interactions.

## 2. Relationship portfolio
Suggested categories (not quotas):
- Founders and entrepreneurs
- Investors and ecosystem builders
- Executives, business owners, and operators
- Influencers, writers, podcasters, and creators
- Finance, technology, AI, product, and management experts
- Educators, researchers, and professional communities
- Other people with shared interests or complementary experience

Seek geographic, sector, seniority, and language diversity. Do not add weak or unverifiable records to satisfy a target.

## 3. Person discovery and verification
Permitted sources may include official company/team pages, public professional profiles, conference and speaker pages, public interviews, published articles, and public community directories where use is permitted.

For each candidate:
1. Capture name, public professional role, organization, country/city only when evidenced, and public profile/source URLs.
2. Record when each key fact was checked.
3. State why the person may be relevant using a specific, evidence-backed reason.
4. Separate FACT from INFERENCE and UNKNOWN.
5. Do not infer that a person is open to networking, hiring, investing, or collaboration without evidence.
6. Do not collect sensitive personal data or private contact details.
7. Deduplicate by public profile URL; use name plus organization only as a secondary check.

## 4. Global language policy
- Support all languages the workflow can reliably process.
- Prefer a person's explicitly stated preferred language.
- If no preference is stated, inspect reliable public content authored by that person.
- Country, nationality, name, or location alone is not sufficient evidence of language preference.
- Store the language, its role (preferred / observed content / profile / uncertain), source, confidence, and verification date.
- Preserve the exact original-language message and a separate Arabic translation for the user's review.
- If language identification or translation confidence is low, mark it for human review.
- Never send a translated message without user approval of the final wording.

## 5. Relationship workflow
discovered → evidence_checked → shortlisted → draft_prepared → approval_pending → approved_by_user → sent_confirmed → conversation_started → relationship_active → dormant_or_closed

Statuses must reflect evidence:
- approved_by_user means the user approved the exact recipient, channel, and message; it does not mean the message was sent.
- sent_confirmed requires user confirmation or verified evidence from an authorized integration.
- A reply or meaningful interaction must be recorded only when observed.
- Respect do_not_contact immediately and permanently unless the person explicitly reopens contact.

## 6. Communication principles
- Start with a real, specific reason for connecting.
- Show genuine interest in the person's work or ideas.
- Do not lead with a request for a job, money, investment, favor, or promotion.
- Do not pretend to have read content that was not reviewed.
- Avoid generic mass templates; personalize only from verified public evidence.
- No bulk messaging, automated connection spam, or platform-rule circumvention.
- Follow-up is optional and should be rare, relevant, and respectful; never follow up after rejection or opt-out.

## 7. Data model
The CSV files in data/ are starter schemas, not a production database:
- PEOPLE: one canonical record per person.
- ORGANIZATIONS: organizations linked by stable organization IDs.
- RELATIONSHIP_HISTORY: append-only interaction log.
- RESEARCH_SOURCES: evidence ledger for person and organization facts.
- LANGUAGE_PROFILES: language evidence, role, confidence, and review status.
- COMMUNICATION_DRAFTS: original message, Arabic translation, recipient, channel, and approval/execution evidence.
- FOLLOWUPS: due dates, rationale, status, and do-not-contact safeguards.

Use stable IDs and foreign-key-like references. Do not place credentials, secrets, private contact details, sensitive personal data, or private conversation transcripts in repository CSVs.

## 8. Relationship quality and reporting
Report new people discovered and verified; shortlisted people by category, country, and sector; evidence freshness and unknown fields; language coverage and translation-review queue; connection requests only when the user confirms sending; replies and meaningful conversations only when observed; relationships maintained over time; and collaboration opportunities that arise naturally.

Do not use raw connections or follower counts as the primary success measure. Mark unavailable metrics UNKNOWN, not zero.

## 9. Human approval and integrations
This repository currently has no verified LinkedIn-specific integration. GitHub access does not grant access to LinkedIn or any other social account.

No external action may occur without explicit approval for the exact recipient, channel, and content. Any future integration must first be checked for authorization, supported scopes, platform terms, privacy implications, and a safe test mode.

## 10. MVP boundary and sequencing
Approved foundation scope:
- R1: redefine the repository identity and operating model as Global Network Builder.
- R2: establish normalized, linked CSV data templates and documented data governance.

Deferred scope:
- R3: automated/global people discovery and language intelligence.
- R4: multilingual outreach drafting, translation workflow, and follow-up automation.

No paid services, external messages, publishing, platform integrations, deployment, or production database are included in R1/R2. R3 and R4 require separate approval.
