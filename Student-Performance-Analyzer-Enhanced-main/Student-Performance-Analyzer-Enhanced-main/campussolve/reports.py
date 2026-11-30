from pathlib import Path
from datetime import datetime
from .analytics import summarize,subject_averages,warnings_for

def markdown_report(records,path):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True); s=summarize(records)
    lines=["# CampusSolve - Executive Summary","",f"Generated: {datetime.now():%Y-%m-%d %H:%M}","",
      f"- Students analysed: {s['count']}",f"- Overall average: {s['average']:.2f}%",
      f"- Passed all subjects: {s['passed']}",f"- Needs improvement: {s['needs_help']}",""]
    if s["highest"]:
        lines += [f"- Highest average: {s['highest'].name} ({s['highest'].average():.2f}%)",
          f"- Lowest average: {s['lowest'].name} ({s['lowest'].average():.2f}%)","","## Subject averages","","| Subject | Average |","|---|---:|"]
        lines += [f"| {k} | {v:.2f}% |" for k,v in subject_averages(records).items()]
        lines += ["","## Student results","","| ID | Name | Total | Average | Grade | Result |","|---|---|---:|---:|---|---|"]
        for r in sorted(records,key=lambda x:x.average(),reverse=True):
            lines.append(f"| {r.student_id} | {r.name} | {r.total():.1f} | {r.average():.1f}% | {r.grade()} | {r.result()} |")
        lines += ["","## Warning indicators",""]
        flagged=[(r,warnings_for(r)) for r in records if warnings_for(r)]
        lines += [f"- **{r.student_id} {r.name}:** "+"; ".join(ws) for r,ws in flagged] if flagged else ["No warning conditions detected."]
    p.write_text("\n".join(lines)+"\n",encoding="utf-8"); return p

def text_report(records,path):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True); s=summarize(records)
    lines=["CAMPUSSOLVE - EXECUTIVE SUMMARY","="*36,f"Students: {s['count']}",f"Overall average: {s['average']:.2f}%",
           f"Passed: {s['passed']}",f"Needs improvement: {s['needs_help']}","","STUDENT RESULTS"]
    for r in sorted(records,key=lambda x:x.average(),reverse=True):
        lines.append(f"{r.student_id:10} {r.name[:20]:20} Total={r.total():6.1f} Avg={r.average():5.1f}% Grade={r.grade():2} {r.result()}")
    p.write_text("\n".join(lines)+"\n",encoding="utf-8"); return p
