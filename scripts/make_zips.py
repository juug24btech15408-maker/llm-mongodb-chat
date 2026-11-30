import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "submission" / "experiments"
OUT.mkdir(parents=True, exist_ok=True)

TITLES = {
1:'nosql_database_landscape',2:'cloud_connection',3:'data_model_fundamentals',4:'crud_query_language',
5:'aggregation_framework',6:'indexing_performance',7:'architecture_deep_dive',8:'replication_high_availability',
9:'cap_theorem',10:'transactions',11:'sharding',12:'security_rbac',13:'docker_cloud_deployment',
14:'production_monitoring',15:'multi_tenant_architecture',16:'polyglot_persistence',17:'vector_search_rag',
18:'comparative_capstone'}

for number, slug in TITLES.items():
    folder = ROOT / 'lab' / f'experiment_{number:02d}_{slug}'
    if not folder.exists() and number == 18:
        folder = ROOT / 'lab' / 'experiment_18'
    if not folder.exists():
        continue
    name = f'Exp{number:02d}_{slug}_MohammedFaizan_24BTRCL121'
    temp = OUT / f'.{name}'
    if temp.exists(): shutil.rmtree(temp)
    shutil.copytree(folder, temp / name)

    (temp / name / 'Dockerfile').write_text(
        'FROM python:3.12-slim\nWORKDIR /app\nRUN pip install pymongo\nCOPY . /app\nCMD ["python", "main.py"]\n', encoding='utf-8')
    (temp / name / 'docker-compose.yml').write_text(
        'services:\n  mongo:\n    image: mongodb/mongodb-atlas-local:latest\n    restart: unless-stopped\n    ports:\n      - "27018:27017"\n  runner:\n    build: .\n    environment:\n      MONGO_URI: mongodb://mongo:27017/?directConnection=true\n      MONGO_DB: lab_exp_%02d\n    depends_on:\n      - mongo\n' % number, encoding='utf-8')
    (temp / name / '.env.example').write_text(
        'MONGO_URI=mongodb://mongo:27017/?directConnection=true\nMONGO_DB=lab_exp_%02d\n' % number, encoding='utf-8')

    zip_path = OUT / name
    shutil.make_archive(str(zip_path), 'zip', temp)
    shutil.rmtree(temp)

project_zip = ROOT / 'submission' / 'project'
project_zip.mkdir(parents=True, exist_ok=True)
project_name = 'ThreatIntelChat_Project_MohammedFaizan_24BTRCL121'
stage = ROOT / '.project_zip_stage' / project_name
if stage.parent.exists(): shutil.rmtree(stage.parent)
stage.mkdir(parents=True)
for item in ROOT.iterdir():
    if item.name in {'.git', '.venv', '.env', '__pycache__', 'submission', '.project_zip_stage'}:
        continue
    if item.is_dir(): shutil.copytree(item, stage / item.name, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.venv'))
    else: shutil.copy2(item, stage / item.name)
archive = project_zip / project_name
shutil.make_archive(str(archive), 'zip', stage.parent)
shutil.rmtree(stage.parent)
print(f'Created experiment ZIPs and {project_name}.zip')
