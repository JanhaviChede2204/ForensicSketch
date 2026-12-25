from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from pathlib import Path
from datetime import datetime

def create_report(case_id,prompt,image_path):
    Path("reports").mkdir(exist_ok=True)
    out=Path("reports")/f"{case_id}.pdf"
    c=canvas.Canvas(str(out),pagesize=A4)
    c.setFont("Helvetica-Bold",18); c.drawString(50,800,"ForensicSketch — Academic Prototype")
    c.setFont("Helvetica",10)
    c.drawString(50,775,f"Case ID: {case_id}")
    c.drawString(50,758,f"Created: {datetime.now().isoformat(timespec='seconds')}")
    c.setFont("Helvetica-Bold",11); c.drawString(50,725,"Prompt")
    c.setFont("Helvetica",10); c.drawString(50,708,prompt[:110])
    if image_path and Path(image_path).exists():
        c.drawImage(str(image_path),160,380,width=280,height=280,preserveAspectRatio=True)
    c.setFont("Helvetica",8)
    c.drawString(50,330,"Synthetic AI-generated composite. Not an identification or forensic certainty.")
    c.save(); return str(out)
