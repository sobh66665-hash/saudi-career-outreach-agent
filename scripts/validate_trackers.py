#!/usr/bin/env python3
"""Read-only quality checks for the career agent CSV trackers."""
from __future__ import annotations
import argparse, csv
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
 "data/JOBS_TRACKER_TEMPLATE.csv": {
  "headers": ["job_id","employer","job_title","location","employment_type","source_url","application_url","date_found","date_reverified","closing_date","status","essential_requirements","verified_candidate_match","known_gaps_or_unknowns","fit_score","score_rationale","next_action","owner","notes"],
  "required": ["job_id","employer","job_title","source_url","date_found","status"], "urls": ["source_url","application_url"], "id": "job_id","dedupe": "source_url"},
 "data/LEADS_TEMPLATE.csv": {
  "headers": ["lead_id","full_name","public_role","employer","location_or_saudi_scope","profile_url","source_url","date_checked","verified_vacancy_url","target_function","role_relevance_score","employer_relevance_score","saudi_scope_score","evidence_quality_score","outreach_reason_score","total_score","evidence_notes","proposed_angle","status","last_contact_date","follow_up_due_date","response_summary","do_not_contact","approval_date","message_version","owner"],
  "required": ["lead_id","full_name","employer","source_url","date_checked","status","evidence_notes"], "urls": ["profile_url","source_url","verified_vacancy_url"], "id": "lead_id","dedupe": "profile_url"}}
ALLOWED_STATUS = {
 "jobs": {"discovered","verified","shortlisted","stale","closed","needs_verification","hold"},
 "leads": {"discovered","needs_verification","verified","prioritized","draft_ready","approved_to_send","sent","replied","follow_up_due","closed","do_not_contact","hold"}}

def valid_url(value):
 if not value.strip(): return True
 p=urlparse(value.strip())
 return p.scheme in {"http","https"} and bool(p.netloc)

def valid_date(value):
 if not value.strip() or value.strip().upper()=="UNKNOWN": return True
 try: date.fromisoformat(value.strip()); return True
 except ValueError: return False

def validate_csv(path, schema, kind):
 issues=[]
 if not path.exists(): return [f"ERROR: missing file: {path}"]
 with path.open(newline="",encoding="utf-8-sig") as f:
  reader=csv.DictReader(f)
  if reader.fieldnames != schema["headers"]:
   return [f"ERROR: {path.name} header mismatch; expected exact template header order"]
  rows=list(reader)
 seen_ids=set(); seen_urls=set()
 for line,row in enumerate(rows,start=2):
  if not any((v or "").strip() for v in row.values()): continue
  label=f"{path.name}:{line}"
  for field in schema["required"]:
   if not (row.get(field) or "").strip(): issues.append(f"ERROR: {label} missing required field '{field}'")
  item_id=(row.get(schema["id"]) or "").strip()
  if item_id and item_id in seen_ids: issues.append(f"ERROR: {label} duplicate ID '{item_id}'")
  if item_id: seen_ids.add(item_id)
  dv=(row.get(schema["dedupe"]) or "").strip().rstrip("/")
  if dv and dv.upper()!="UNKNOWN":
   if dv in seen_urls: issues.append(f"ERROR: {label} duplicate {schema['dedupe']} '{dv}'")
   seen_urls.add(dv)
  for field in schema["urls"]:
   value=(row.get(field) or "").strip()
   if value and value.upper()!="UNKNOWN" and not valid_url(value): issues.append(f"ERROR: {label} invalid URL in '{field}'")
  for field in ("date_found","date_reverified","closing_date","date_checked","last_contact_date","follow_up_due_date","approval_date"):
   value=(row.get(field) or "").strip()
   if value and not valid_date(value): issues.append(f"ERROR: {label} invalid ISO date in '{field}': '{value}'")
  status=(row.get("status") or "").strip().lower()
  allowed=ALLOWED_STATUS["jobs" if kind=="jobs" else "leads"]
  if status and status not in allowed: issues.append(f"ERROR: {label} unknown status '{status}'")
  if kind=="leads" and status in {"approved_to_send","sent","replied","follow_up_due"} and not (row.get("approval_date") or "").strip():
   issues.append(f"ERROR: {label} status '{status}' requires approval_date evidence")
  if kind=="leads" and status=="sent" and not (row.get("last_contact_date") or "").strip():
   issues.append(f"ERROR: {label} status 'sent' requires last_contact_date")
 if not rows: issues.append(f"INFO: {path.name} contains headers only; no records to assess")
 return issues

def build_report():
 issues=[]; counts={}
 for rel,schema in SCHEMAS.items():
  kind="jobs" if "JOBS_" in rel else "leads"
  issues.extend(validate_csv(ROOT/rel,schema,kind))
  counts[rel]=sum(1 for x in (ROOT/rel).read_text(encoding="utf-8-sig").splitlines()[1:] if x.strip()) if (ROOT/rel).exists() else 0
 errors=[x for x in issues if x.startswith("ERROR:")]
 lines=["# Career Agent — Data Quality Smoke Test","",f"- Result: **{'FAIL' if errors else 'PASS'}**","- Scope: read-only validation of tracker CSV structure and existing records","- External actions: none","","## Tracker rows"]
 lines.extend([f"- {name}: {count} non-empty data row(s)" for name,count in counts.items()])
 lines += ["","## Findings"]
 lines.extend([f"- {x}" for x in issues] if issues else ["- No issues detected."])
 lines += ["","## Important limitation","A PASS means the CSVs pass structural checks; it does not prove vacancies are live or contacts are current. Research verification remains separate.",""]
 return "\n".join(lines),not errors

def main():
 parser=argparse.ArgumentParser(); parser.add_argument("--report",default="artifacts/data-quality-report.md"); args=parser.parse_args()
 report,passed=build_report(); out=Path(args.report); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(report,encoding="utf-8"); print(report)
 return 0 if passed else 1
if __name__=="__main__": raise SystemExit(main())
