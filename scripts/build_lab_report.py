from pathlib import Path
import yaml
from docx import Document

ROOT = Path(__file__).resolve().parents[1]
config = yaml.safe_load((ROOT / "docs" / "report_config.yaml").read_text(encoding="utf-8"))
experiments = yaml.safe_load((ROOT / "lab" / "experiments.yaml").read_text(encoding="utf-8"))["experiments"]
doc = Document()
section = doc.sections[0]; section.left_margin = __import__('docx').shared.Cm(3.5); section.right_margin = __import__('docx').shared.Cm(2.5)
for name, value in [("Student Name",config["student_name"]),("Faculty Name",config["faculty_name"]),("Subject Name",config["subject_name"]),("Report Title",config["report_title"]),("GitHub Link",config["github_link"])]:
    doc.add_paragraph(f"{name}: {value}")
doc.add_heading("Index", level=1)
for item in experiments:
    doc.add_heading(f"Experiment {item['number']}: {item['title']}", level=1)
    doc.add_heading("Aim", level=2); doc.add_paragraph(item["aim"] or "TO BE FILLED")
    doc.add_heading("Work Done / Procedure", level=2); doc.add_paragraph(item["work_done"] or "TO BE FILLED")
    doc.add_heading("Result", level=2); doc.add_paragraph(item["result"] or "TO BE FILLED")
output = ROOT / "docs" / "reports" / "Lab_Report.docx"; doc.save(output); print(output)
