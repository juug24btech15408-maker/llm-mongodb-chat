import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import time, statistics, json
from backend.app import db

OUT = Path(__file__).resolve().parent / "results"; OUT.mkdir(parents=True, exist_ok=True)
conversation_id = db.create_conversation("DB timing")
insert_times=[]; load_times=[]
for i in range(100):
    start=time.perf_counter(); db.add_message(conversation_id,"user",f"Timing message {i}","timing"); insert_times.append((time.perf_counter()-start)*1000)
    start=time.perf_counter(); db.get_messages(conversation_id)[-10:]; load_times.append((time.perf_counter()-start)*1000)
db.delete_conversation(conversation_id)
result={"insert_message":{"runs":100,"mean_ms":statistics.mean(insert_times),"median_ms":statistics.median(insert_times),"stddev_ms":statistics.stdev(insert_times)},"load_last_10":{"runs":100,"mean_ms":statistics.mean(load_times),"median_ms":statistics.median(load_times),"stddev_ms":statistics.stdev(load_times)}}
(OUT/"db_timing.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
print(json.dumps(result,indent=2))
