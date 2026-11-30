import re
from datetime import date
from .config import SUBJECTS

class ValidationError(ValueError): pass

def text(value, field, limit=60):
    value = " ".join(str(value).strip().split())
    if not value: raise ValidationError(f"{field} cannot be blank.")
    if len(value)>limit: raise ValidationError(f"{field} must be {limit} characters or fewer.")
    return value

def validate_id(value):
    value=text(value,"Student ID",20).upper()
    if not re.fullmatch(r"[A-Z0-9_-]+",value): raise ValidationError("ID may contain letters, numbers, _ and - only.")
    return value

def validate_semester(value):
    try: n=int(value)
    except (ValueError,TypeError): raise ValidationError("Semester must be a whole number from 1 to 8.")
    if not 1<=n<=8: raise ValidationError("Semester must be between 1 and 8.")
    return n

def validate_mark(value, subject):
    try: n=float(value)
    except (ValueError,TypeError): raise ValidationError(f"{subject} mark must be numeric.")
    if not 0<=n<=100: raise ValidationError(f"{subject} mark must be between 0 and 100.")
    return round(n,2)

def validate_record(sid,name,dept,semester,marks,due="",submitted=True):
    missing=[s for s in SUBJECTS if s not in marks]
    if missing: raise ValidationError("Missing marks: "+", ".join(missing))
    due=str(due or "").strip()
    if due:
        try: date.fromisoformat(due)
        except ValueError: raise ValidationError("Due date must be YYYY-MM-DD.")
    return dict(student_id=validate_id(sid), name=text(name,"Name"), department=text(dept,"Department",40),
                semester=validate_semester(semester), marks={s:validate_mark(marks[s],s) for s in SUBJECTS},
                assignment_due=due, assignment_submitted=bool(submitted))
