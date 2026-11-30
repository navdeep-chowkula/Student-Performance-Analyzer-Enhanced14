import unittest,tempfile
from campussolve.models import StudentRecord
from campussolve.config import SUBJECTS
from campussolve.validation import validate_record,ValidationError
from campussolve.analytics import summarize,search_records
from campussolve.storage import Storage

class Tests(unittest.TestCase):
    def record(self):
        return StudentRecord("CS001","Test Student","CSE",1,{s:80 for s in SUBJECTS})
    def test_calculations(self):
        r=self.record(); self.assertEqual(r.total(),400); self.assertEqual(r.average(),80)
        self.assertEqual(r.grade(),"A"); self.assertEqual(r.result(),"PASS")
    def test_invalid_mark(self):
        with self.assertRaises(ValidationError):
            validate_record("CS1","Name","CSE",1,{s:101 for s in SUBJECTS})
    def test_search(self):
        self.assertEqual(len(search_records([self.record()],"test")),1)
    def test_json_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            st=Storage(d); st.save([self.record()]); self.assertEqual(st.load()[0].average(),80)
    def test_summary(self):
        self.assertEqual(summarize([self.record()])["passed"],1)

if __name__=="__main__": unittest.main()
