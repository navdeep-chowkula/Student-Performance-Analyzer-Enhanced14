from dataclasses import dataclass, asdict
from .config import SUBJECTS, GRADE_BANDS, PASS_MARK

@dataclass
class StudentRecord:
    student_id: str
    name: str
    department: str
    semester: int
    marks: dict
    assignment_due: str = ""
    assignment_submitted: bool = True

    def total(self):
        return round(sum(float(self.marks[s]) for s in SUBJECTS), 2)

    def average(self):
        return round(self.total()/len(SUBJECTS), 2)

    def grade(self):
        for cutoff, grade in GRADE_BANDS:
            if self.average() >= cutoff: return grade
        return "F"

    def result(self):
        return "PASS" if all(float(self.marks[s]) >= PASS_MARK for s in SUBJECTS) else "NEEDS IMPROVEMENT"

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, d):
        return cls(str(d["student_id"]), str(d["name"]), str(d["department"]), int(d["semester"]),
                   {s: float(d["marks"][s]) for s in SUBJECTS}, str(d.get("assignment_due","")),
                   bool(d.get("assignment_submitted", True)))
