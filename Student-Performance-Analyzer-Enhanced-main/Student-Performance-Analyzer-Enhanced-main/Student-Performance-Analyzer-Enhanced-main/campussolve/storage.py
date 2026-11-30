import csv, json
from pathlib import Path
from datetime import datetime
from .config import SUBJECTS
from .models import StudentRecord
from .validation import validate_record, ValidationError

class StorageError(Exception): pass

class Storage:
    def __init__(self, root="."):
        self.root=Path(root); self.data=self.root/"data"; self.reports=self.root/"reports"
        self.data.mkdir(parents=True,exist_ok=True); self.reports.mkdir(parents=True,exist_ok=True)
        self.json_path=self.data/"students.json"; self.csv_path=self.data/"students.csv"; self.audit_path=self.data/"audit.log"

    def audit(self,msg):
        with self.audit_path.open("a",encoding="utf-8") as f: f.write(f"{datetime.now().isoformat(timespec='seconds')} | {msg}\n")

    def load(self):
        if not self.json_path.exists(): return []
        try:
            raw=json.loads(self.json_path.read_text(encoding="utf-8"))
            if not isinstance(raw,list): raise ValueError("JSON root must be a list")
            return [StudentRecord.from_dict(x) for x in raw]
        except (OSError,ValueError,KeyError,TypeError) as e: raise StorageError(f"Cannot read student data: {e}")

    def save(self,records):
        tmp=self.json_path.with_suffix(".tmp")
        try:
            tmp.write_text(json.dumps([r.to_dict() for r in records],indent=2),encoding="utf-8")
            tmp.replace(self.json_path)
        except OSError as e: raise StorageError(f"Cannot save data: {e}")

    def export_csv(self,records,path=None):
        path=Path(path) if path else self.csv_path
        path.parent.mkdir(parents=True,exist_ok=True)
        fields=["student_id","name","department","semester",*SUBJECTS,"assignment_due","assignment_submitted"]
        with path.open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
            for r in records:
                row={"student_id":r.student_id,"name":r.name,"department":r.department,"semester":r.semester,
                     "assignment_due":r.assignment_due,"assignment_submitted":str(r.assignment_submitted).lower()}
                row.update(r.marks); w.writerow(row)
        return path

    def import_csv(self,path,existing):
        added=[]; errors=[]; known={r.student_id for r in existing}
        try:
            with Path(path).open(newline="",encoding="utf-8-sig") as f:
                reader=csv.DictReader(f)
                required={"student_id","name","department","semester",*SUBJECTS}
                if not reader.fieldnames or not required.issubset(reader.fieldnames):
                    raise StorageError("CSV is missing required columns. Use data/students.csv as a template.")
                for line,row in enumerate(reader,2):
                    try:
                        data=validate_record(row.get("student_id",""),row.get("name",""),row.get("department",""),
                            row.get("semester",""),{s:row.get(s,"") for s in SUBJECTS},row.get("assignment_due",""),
                            str(row.get("assignment_submitted","true")).lower() in ("true","1","yes"))
                        if data["student_id"] in known: raise ValidationError("Duplicate student ID")
                        added.append(StudentRecord(**data)); known.add(data["student_id"])
                    except (ValidationError,ValueError,TypeError) as e: errors.append(f"Row {line}: {e}")
        except OSError as e: raise StorageError(f"Cannot open CSV: {e}")
        return added,errors
