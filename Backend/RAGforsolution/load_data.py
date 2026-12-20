import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "past_tickets.json"
def load_data():
    # Load the JSON data from the file
    with open(file_path, "r", encoding="utf-8") as f:
        module_notes = json.load(f)

    return module_notes

# ans=load_data()
# fin=[i for i in ans if i['module'] == 'finance']
# print(fin)