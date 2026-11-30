from datetime import date
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'submission' / 'Submission.pdf'
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
repo = 'https://github.com/juug24btech15408-maker/llm-mongodb-chat'
owner = 'juug24btech15408-maker'

pdf = canvas.Canvas(str(OUTPUT), pagesize=A4)
width, height = A4
pdf.setTitle('Threat Intelligence Chat Submission')
y = height - 70
pdf.setFont('Helvetica-Bold', 16)
pdf.drawCentredString(width / 2, y, 'Building and Deploying an LLM/SLM-Backed Chat Application on MongoDB')
y -= 45
pdf.setFont('Helvetica', 11)
lines = [
    'Name: Mohammed Faizan Mukheemulla',
    'USN: 24BTRCL121',
    'Subject: 23CSE528: NoSQL Database using MongoDB',
    'Faculty: Sujeet S Jagtap',
    f'Date: {date.today().isoformat()}',
    '',
    f'Private repository: {repo}',
    f'Docker Compose: https://github.com/{owner}/llm-mongodb-chat/blob/main/docker-compose.yml',
    f'Backend Dockerfile: https://github.com/{owner}/llm-mongodb-chat/blob/main/backend/Dockerfile',
    f'Frontend Dockerfile: https://github.com/{owner}/llm-mongodb-chat/blob/main/frontend/Dockerfile',
    '',
    'Docker Hub publication is pending Docker Hub login/username verification.',
    'The repository is private. A faculty collaboration request must be sent during demonstration.',
]
for line in lines:
    pdf.drawString(55, y, line)
    y -= 26
pdf.save()
print(OUTPUT)
