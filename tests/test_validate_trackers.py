import importlib.util
import tempfile
import unittest
from pathlib import Path
MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "validate_trackers.py"
spec = importlib.util.spec_from_file_location("validate_trackers", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ValidationTests(unittest.TestCase):
 def test_url_validation(self):
  self.assertTrue(module.valid_url("https://example.com/jobs/1"))
  self.assertTrue(module.valid_url(""))
  self.assertFalse(module.valid_url("example.com/jobs/1"))
  self.assertFalse(module.valid_url("javascript:alert(1)"))
 def test_date_validation(self):
  self.assertTrue(module.valid_date("2026-10-22"))
  self.assertTrue(module.valid_date(""))
  self.assertTrue(module.valid_date("UNKNOWN"))
  self.assertFalse(module.valid_date("22-10-2026"))
 def test_duplicate_source_urls_flagged(self):
  schema={"headers":["job_id","employer","job_title","source_url","date_found","status"],"required":["job_id","employer","job_title","source_url","date_found","status"],"urls":["source_url"],"id":"job_id","dedupe":"source_url"}
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/"jobs.csv"
   path.write_text("job_id,employer,job_title,source_url,date_found,status\nJ1,Acme,Auditor,https://example.com/job,2026-10-22,verified\nJ2,Acme,Auditor,https://example.com/job,2026-10-22,verified\n",encoding="utf-8")
   issues=module.validate_csv(path,schema,"jobs")
  self.assertTrue(any("duplicate source_url" in issue for issue in issues))
if __name__=="__main__": unittest.main()
