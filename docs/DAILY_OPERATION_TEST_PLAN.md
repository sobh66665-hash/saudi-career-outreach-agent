# Test Plan — Career Agent Daily Operation

## Proposed operation
1. GitHub Actions runs every day at 07:15 Asia/Riyadh and on manual dispatch.
2. Unit tests validate URL/date helpers and prove duplicate vacancy URLs are detected.
3. Tracker checks validate exact CSV headers, required fields, dates, URL formats, status values, duplicate IDs/URLs, and approval evidence for lead statuses.
4. A Markdown quality report is uploaded as a downloadable Actions artifact for 14 days.
5. A human reviews the report and separately researches live jobs/contacts. This workflow does not contact anyone, submit applications, edit LinkedIn, or publish content.

## What this first version does not do
- It does not independently search the web for new jobs or recruiters.
- It does not write new records into trackers.
- It does not use an LLM/API key or external credentials.
- Passing data-quality checks does not prove a vacancy is open or a person currently works for the listed company.

## Acceptance criteria
- Unit tests pass.
- Current template files pass schema checks.
- A deliberately duplicated vacancy URL is detected by a unit test.
- The report distinguishes structural validation from real-world research verification.

## Manual test
In GitHub, open Actions → Career Agent Data Quality → Run workflow. Inspect the test step, tracker validation step, and uploaded report artifact. The daily schedule is 04:15 UTC (07:15 in Saudi Arabia).
