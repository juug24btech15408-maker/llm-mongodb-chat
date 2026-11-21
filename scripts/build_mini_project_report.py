from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
import yaml

ROOT = Path(__file__).resolve().parents[1]
config = yaml.safe_load((ROOT / "docs" / "report_config.yaml").read_text(encoding="utf-8"))
doc = Document()
section = doc.sections[0]
section.page_height = __import__('docx').shared.Mm(297)
section.page_width = __import__('docx').shared.Mm(210)
section.left_margin = Cm(3.5); section.right_margin = Cm(2.5); section.top_margin = Cm(2.5); section.bottom_margin = Cm(2.5)
style = doc.styles['Normal']; style.font.name = 'Times New Roman'; style.font.size = Pt(12)
style._element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia','Times New Roman')
style.paragraph_format.line_spacing = 1.5

for name, value in [("Student Name", config['student_name']), ("Faculty Name", config['faculty_name']), ("Subject Name", config['subject_name']), ("Report Title", config['report_title']), ("GitHub Link", config['github_link'])]:
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f"{name}: {value}"); r.bold = True; r.font.size = Pt(16)
    doc.add_paragraph()
doc.add_page_break()

doc.add_heading('Table of Contents', level=1)
doc.add_paragraph('Abstract\nIntroduction\nLiterature Review\nObjectives\nProposed Methodology / Implementation\nResults\nConclusion\nFuture Work\nReferences')
doc.add_page_break()

def heading(title):
    doc.add_heading(title, level=1)
def body(text):
    p = doc.add_paragraph(text); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

heading('Abstract')
body('This project presents a small, locally deployed chat application that combines a pre-trained Small Language Model with MongoDB conversation memory. Ollama runs the selected language model on the Windows machine, while FastAPI exposes chat and conversation APIs. A Streamlit interface allows a beginner to create, reopen, and delete chats. MongoDB stores both conversation records and individual messages, and recent history is sent back to the model so that the assistant can answer follow-up questions in context. Streaming is implemented so that generated text appears gradually in the browser. Docker Compose provides container deployment for MongoDB and the Python applications, while Ollama remains on the Windows host. The project also includes repeatable benchmark scripts, database timing measurements, tests, diagrams, technical documents, and report generators. Its purpose is to demonstrate a practical NoSQL-backed generative AI application without training a model from scratch.')

heading('Introduction')
body('Large Language Models learn patterns from very large collections of text and generate useful responses after receiving a prompt. Small Language Models use fewer parameters and can be more practical for a single computer. This project uses a pre-trained SLM through Ollama, which means no model training or expensive training dataset is required. The problem is that a normal chat interface must remember earlier exchanges, identify conversations, and keep data available after restarting the application. MongoDB provides a suitable document-based solution because each conversation and message can be represented naturally as JSON-like records.')

heading('Literature Review')
body('Transformer architectures use attention to relate words and fragments throughout an input sequence. Vaswani et al. showed that this design can learn effective language representations without recurrence. Brown et al. described how very large language models can perform tasks from instructions and examples in a prompt. Touvron et al. introduced efficient LLaMA models and later the Llama 2 family, showing that smaller open-weight model families can support useful deployment scenarios. Abdin et al. described Phi-3, which is another example of a compact model intended for strong results on small deployments. A cloud-hosted model may offer more capacity but depends on a network and provider limits. A local SLM offers lower ongoing cost and stronger privacy, although it uses local CPU or GPU resources. SQL databases organise fixed rows in tables, but MongoDB stores flexible documents in collections. This flexibility is useful for chat data that may include roles, models, timestamps, and optional performance values.')

heading('Objectives')
for text in ['Deploy a local pre-trained SLM with Ollama.', 'Store conversations and messages in MongoDB.', 'Provide a streamed two-way chat interface.', 'Implement recent-history context and conversation management.', 'Measure model and database performance on the available machine.', 'Produce technical documentation and printable academic reports.']:
    doc.add_paragraph(text, style='List Bullet')

heading('Proposed Methodology / Implementation')
body('The system follows a browser-to-service architecture. Streamlit accepts user input and displays chat messages. FastAPI receives the request, stores the user message, reads recent history, and calls the selected model provider. Ollama streams generated text. FastAPI forwards these pieces to Streamlit and saves the completed assistant message.')
for file, caption in [('architecture.png','Figure 1: System architecture'),('chat_flow.png','Figure 2: Seven-step chat request flow'),('mongodb_schema.png','Figure 3: MongoDB collection relationship'),('deployment.png','Figure 4: Docker deployment architecture')]:
    doc.add_picture(str(ROOT/'docs'/'diagrams'/file), width=Cm(15)); p=doc.add_paragraph(caption); p.alignment=WD_ALIGN_PARAGRAPH.CENTER

body('The MongoDB database is named chatapp. The conversations collection has a title and creation and update timestamps. The messages collection has a conversation identifier, role, content, model name, timestamp, latency, and generated-token count. A compound index on conversation identifier and timestamp supports ordered history loading. A descending conversation index supports the newest-chat sidebar.')
body('When a message arrives, the application saves it and loads the latest configured number of messages. These records become an ordered prompt containing the system instruction and conversation history. Ollama receives the messages and uses autoregressive generation. The model predicts a probability distribution over the next token, chooses or samples a token, appends it to the sequence, and repeats this process. Quantised model formats store weights with a smaller numeric representation, reducing memory and helping the model run on consumer GPUs.')
for file, caption in [('transformer_block.png','Figure 5: Transformer generation block'),('generation_loop.png','Figure 6: Autoregressive generation loop')]:
    doc.add_picture(str(ROOT/'docs'/'diagrams'/file), width=Cm(15)); p=doc.add_paragraph(caption); p.alignment=WD_ALIGN_PARAGRAPH.CENTER

body('Docker Compose runs MongoDB and the two Python services. The backend container reaches Ollama on the Windows host through host.docker.internal. Docker names the MongoDB volume and keeps database data across restarts. Ollama remains a host process because it can access the local GPU directly.')

heading('Results')
body('Real application benchmark values are recorded in benchmarks/results when the benchmark script has been run successfully on this machine. Database timing and functional test results must be taken from actual executed tests and must not be guessed. The benchmark script compares llama3.2:1b, llama3.2:3b, and llama3.1:8b over repeated prompts. It records first-token latency, total latency, tokens, tokens per second, and response length.')
summary = ROOT/'benchmarks'/'results'/'summary.md'
body(summary.read_text(encoding='utf-8') if summary.exists() else 'Benchmark results are pending execution. No benchmark result has been invented.')

table = doc.add_table(rows=1, cols=4); table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.rows[0].cells[0].text='Test'; table.rows[0].cells[1].text='Check'; table.rows[0].cells[2].text='Method'; table.rows[0].cells[3].text='Status'
for row in [('Create conversation','New chat record','MongoDB test','Run with pytest'),('Add and load message','History is returned','MongoDB test','Run with pytest'),('Delete conversation','Messages are removed','MongoDB test','Run with pytest'),('Health route','API responds','FastAPI test','Run with pytest')]:
    cells=table.add_row().cells
    for i,value in enumerate(row): cells[i].text=value
p=doc.add_paragraph('Table 1: Functional test plan'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER

heading('Conclusion')
body('The project demonstrates how a pre-trained local SLM can be wrapped in a practical MongoDB-backed chat application. It separates the database, model provider, API, and interface into simple Python components. It also demonstrates streaming, conversation memory, container deployment, testing, benchmarking, and academic report generation.')

heading('Future Work')
body('Future work could add authentication, multiple users, retrieval-augmented generation over local documents, MongoDB Atlas Vector Search, larger models, improved moderation, and more provider options. It could also add backup automation and production-grade security.')

heading('References')
refs=[
'[1] A. Vaswani et al., “Attention Is All You Need,” NeurIPS, 2017.',
'[2] T. B. Brown et al., “Language Models are Few-Shot Learners,” NeurIPS, 2020.',
'[3] H. Touvron et al., “LLaMA: Open and Efficient Foundation Language Models,” 2023.',
'[4] H. Touvron et al., “Llama 2: Open Foundation and Fine-Tuned Chat Models,” 2023.',
'[5] P. Lewis et al., “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks,” NeurIPS, 2020.',
'[6] M. Abdin et al., “Phi-3 Technical Report,” Microsoft, 2024.',
'[7] MongoDB, “MongoDB Manual,” mongodb.com, Accessed: 2026-11-21.',
'[8] FastAPI, “FastAPI Documentation,” fastapi.tiangolo.com, Accessed: 2026-11-21.',
'[9] Streamlit, “Streamlit Documentation,” streamlit.io, Accessed: 2026-11-21.',
'[10] Ollama, “Ollama Documentation,” ollama.com, Accessed: 2026-11-21.',
'[11] Docker, “Docker Documentation,” docker.com, Accessed: 2026-11-21.'
]
for ref in refs: doc.add_paragraph(ref)

output = ROOT/'docs'/'reports'/'Mini_Project_Report.docx'; doc.save(output)
print(output)
