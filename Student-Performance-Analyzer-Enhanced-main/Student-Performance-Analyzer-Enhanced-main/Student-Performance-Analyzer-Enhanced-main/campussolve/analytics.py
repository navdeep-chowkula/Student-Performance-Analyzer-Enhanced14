from datetime import date
from statistics import mean
from .config import SUBJECTS, LOW_AVERAGE_WARNING, HIGH_MARK_WARNING

def summarize(records):
    if not records: return dict(count=0,average=0,highest=None,lowest=None,passed=0,needs_help=0,grades={})
    grades={}
    for r in records: grades[r.grade()]=grades.get(r.grade(),0)+1
    return dict(count=len(records),average=round(mean(r.average() for r in records),2),
        highest=max(records,key=lambda r:r.average()),lowest=min(records,key=lambda r:r.average()),
        passed=sum(r.result()=="PASS" for r in records),needs_help=sum(r.result()!="PASS" for r in records),grades=grades)

def subject_averages(records):
    return {s:round(mean(r.marks[s] for r in records),2) if records else 0 for s in SUBJECTS}

def warnings_for(r):
    out=[]
    if r.average()<LOW_AVERAGE_WARNING: out.append(f"Low average ({r.average():.1f}%)")
    high=[s for s,m in r.marks.items() if m>=HIGH_MARK_WARNING]
    if high: out.append("Unusually high mark(s): "+", ".join(high))
    if any(m<40 for m in r.marks.values()): out.append("Critical limit breach: subject mark below 40")
    if r.assignment_due and not r.assignment_submitted and date.fromisoformat(r.assignment_due)<date.today():
        out.append(f"Overdue assignment (due {r.assignment_due})")
    return out

def search_records(records,query="",department="",semester=None):
    q=query.strip().lower()
    return [r for r in records if (not q or q in r.student_id.lower() or q in r.name.lower() or q in r.department.lower())
            and (not department or department.lower()==r.department.lower())
            and (semester is None or semester==r.semester)]
