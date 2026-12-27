import json
from pathlib import Path
from database import init_db, add_item, get_items

init_db()
sample_path = Path(__file__).parent / "data" / "sample_records.json"
samples = json.loads(sample_path.read_text(encoding="utf-8"))
existing = get_items()
if existing:
    print(f"Database already contains {len(existing)} active records; skipping seed.")
else:
    for record in samples:
        add_item(record)
    print(f"Inserted {len(samples)} synthetic sample records.")
