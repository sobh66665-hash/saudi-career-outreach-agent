# Job Record Schema

## Purpose
Use one record per distinct vacancy. Keep vacancies separate from recruiter/contact records and from applications. This schema describes tracking requirements; it does not imply an automated integration.

## Required fields
| Field | Type / allowed values | Rule |
|---|---|---|
| job_id | Stable internal identifier | Unique; never use as evidence |
| employer_name | Text | Use published employer name; unknown if unverified |
| job_title | Text | Preserve published title |
| location | Text | Include city/region and country when stated |
| work_mode | `onsite`, `hybrid`, `remote`, `UNKNOWN` | Do not infer |
| canonical_job_url | URL | Normalize and deduplicate by URL where possible |
| source_type | `official_employer`, `job_board`, `recruiter_page`, `other_public`, `UNKNOWN` | State the actual source |
| source_url | URL | Exact page inspected |
| published_date | Date or `UNKNOWN` | Do not infer from search indexing |
| closing_date | Date or `UNKNOWN` | Preserve source timezone/context when relevant |
| checked_at | ISO 8601 timestamp | Required for each verification event |
| verification_status | `unverified`, `live_verified`, `stale_or_unclear`, `closed` | Use `live_verified` only when vacancy and application path were observed as available |
| verification_note | Text | Record visible evidence or reason for uncertainty |
| application_url | URL or `UNKNOWN` | Verify destination when possible |
| key_requirements | List of text | Separate essential from preferred criteria |
| candidate_fit_evidence | List of evidence-backed statements | Cite approved CV or candidate confirmation |
| fit_gaps | List of text | Include missing/unclear requirements |
| fit_assessment | `strong`, `possible`, `weak`, `UNKNOWN` | Judgment, not a fact |
| application_status | `not_reviewed`, `shortlisted`, `drafting`, `ready_for_user`, `submitted_confirmed`, `rejected`, `withdrawn`, `UNKNOWN` | Only mark submitted after user confirmation or verified authorized integration evidence |
| application_evidence | URL, confirmation reference, or user-confirmed note | Do not store credentials or unnecessary sensitive data |
| next_action | Text or `none` | Clear, non-external next step |
| owner | Text | Responsible reviewer |
| record_updated_at | ISO 8601 timestamp | Update when record changes |

## Evidence convention
For important claims, label them `FACT`, `INFERENCE`, or `UNKNOWN` / `DATA GAP`. Store source URL, checked date, and short evidence notes. Use a separate verification history if the same vacancy is checked repeatedly; do not overwrite history in a way that loses prior status.

## Quality rules
1. A search-result snippet alone does not verify a vacancy.
2. If a page is inaccessible, dates conflict, or no application path can be confirmed, use `stale_or_unclear`.
3. Re-check before recommending application.
4. Deduplicate vacancies by canonical URL; do not merge separate roles merely because the title matches.
5. Missing values are `UNKNOWN`, not zero or an assumed value.
6. Do not record an application as submitted merely because a user clicked or opened an application link.
7. Store only necessary professional information and do not add private contact details unless needed and lawfully sourced.

## Example status progression
`unverified → live_verified → shortlisted → ready_for_user → submitted_confirmed`

A status change must be backed by evidence. `closed`, `stale_or_unclear`, or `rejected` may occur at appropriate stages; do not force every record through a success path.
