from pathlib import Path
from .config import APP_NAME,SUBJECTS
from .models import StudentRecord
from .validation import validate_record,ValidationError
from .storage import Storage,StorageError
from .analytics import summarize,search_records,warnings_for,subject_averages
from .reports import markdown_report,text_report
from .charts import create_chart

class App:
    def __init__(self):
        self.root=Path(__file__).resolve().parent.parent
        self.store=Storage(self.root)
        try: self.records=self.store.load()
        except StorageError as e:
            print("WARNING:",e,"Starting with empty in-memory records; the original file is untouched.")
            self.records=[]

    def save(self): self.store.save(self.records)

    def add(self):
        print("\nADD STUDENT")
        try:
            sid=input("Student ID: "); name=input("Name: "); dept=input("Department: "); sem=input("Semester (1-8): ")
            marks={s:input(f"{s} marks (0-100): ") for s in SUBJECTS}
            due=input("Assignment due date YYYY-MM-DD (optional): ").strip()
            submitted=True if not due else input("Assignment submitted? (y/n, default y): ").strip().lower() not in ("n","no")
            data=validate_record(sid,name,dept,sem,marks,due,submitted)
            if any(r.student_id==data["student_id"] for r in self.records): raise ValidationError("Student ID already exists.")
            r=StudentRecord(**data); self.records.append(r); self.save(); self.store.audit(f"Added {r.student_id}")
            print(f"Saved. Total={r.total():.1f}, Average={r.average():.1f}%, Grade={r.grade()}, {r.result()}")
            self.show_warnings(r)
        except (ValidationError,StorageError) as e: print("Error:",e)

    def show_warnings(self,r):
        ws=warnings_for(r)
        if ws:
            print("WARNING INDICATORS:")
            for w in ws: print(" !",w)

    def listing(self,records=None):
        rows=self.records if records is None else records
        if not rows: print("No student records found."); return
        print(f"\n{'ID':<10} {'NAME':<20} {'DEPARTMENT':<14} {'SEM':>3} {'TOTAL':>7} {'AVG':>7} {'GRADE':<5}")
        print("-"*74)
        for r in rows: print(f"{r.student_id:<10} {r.name[:20]:<20} {r.department[:14]:<14} {r.semester:>3} {r.total():>7.1f} {r.average():>6.1f}% {r.grade():<5}")

    def search(self):
        q=input("Keyword (ID/name/department, blank=all): "); d=input("Exact department (optional): ").strip()
        sem=input("Semester 1-8 (optional): ").strip()
        try:
            n=int(sem) if sem else None
            if n is not None and not 1<=n<=8: raise ValueError
            self.listing(search_records(self.records,q,d,n))
        except ValueError: print("Semester must be 1-8.")

    def summary(self):
        s=summarize(self.records); print("\nEXECUTIVE SUMMARY")
        print(f"Students: {s['count']} | Overall average: {s['average']:.2f}%")
        print(f"Passed all subjects: {s['passed']} | Needs improvement: {s['needs_help']}")
        if s["highest"]:
            print(f"Highest: {s['highest'].name} ({s['highest'].average():.1f}%)")
            print(f"Lowest : {s['lowest'].name} ({s['lowest'].average():.1f}%)")
            print("Subject averages:")
            for sub,avg in subject_averages(self.records).items(): print(f"  {sub:<20} {avg:>6.2f}%")
            print("Grade distribution:",s["grades"])
            print("Students needing attention:")
            flagged=False
            for r in self.records:
                ws=warnings_for(r)
                if ws: flagged=True; print(f"  {r.student_id} {r.name}: "+"; ".join(ws))
            if not flagged: print("  None")

    def import_file(self):
        path=input("CSV file path: ").strip().strip('"')
        if not path: print("No path supplied."); return
        try:
            added,errors=self.store.import_csv(path,self.records); self.records.extend(added); self.save()
            self.store.audit(f"Imported {len(added)} rows; {len(errors)} rejected")
            print(f"Imported {len(added)}; rejected {len(errors)}.")
            for e in errors[:20]: print(" ",e)
            if len(errors)>20: print(f" ... and {len(errors)-20} more row errors.")
        except StorageError as e: print("Import failed:",e)

    def export(self):
        try:
            self.store.export_csv(self.records)
            a=markdown_report(self.records,self.root/"reports/executive_summary.md")
            b=text_report(self.records,self.root/"reports/executive_summary.txt")
            print("Created data/students.csv, reports/executive_summary.md and reports/executive_summary.txt")
        except OSError as e: print("Export failed:",e)

    def chart(self):
        try: print("Chart saved:",create_chart(self.records,self.root/"reports/subject_averages.png"))
        except (RuntimeError,ValueError,OSError) as e: print("Chart unavailable:",e)

    def run(self):
        print("\n"+"="*58+"\n "+APP_NAME+"\n"+"="*58)
        print(f"Loaded {len(self.records)} records. Data is stored locally.")
        actions={"1":self.add,"2":self.listing,"3":self.search,"4":self.summary,
                 "5":self.import_file,"6":self.export,"7":self.chart}
        while True:
            print("\nMAIN MENU\n1. Add student record\n2. View all students\n3. Search/filter records")
            print("4. Executive summary and warnings\n5. Bulk import CSV\n6. Export CSV and reports")
            print("7. Generate subject chart\n0. Save and exit")
            choice=input("Choose an option: ").strip()
            if choice=="0":
                try: self.save(); self.store.audit("Application closed")
                except StorageError as e: print("Save error:",e)
                print("Thank you for using CampusSolve!"); break
            if choice in actions:
                try: actions[choice]()
                except (KeyboardInterrupt,EOFError): print("\nAction cancelled.")
                except StorageError as e: print("Storage error:",e)
            else: print("Please choose a valid menu option.")
