
import json, os
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
FILES = {
    'users': 'users.json',
    'collections': 'collections.json',
    'classifications': 'classifications.json'
}

def ensure():
    os.makedirs(DATA_DIR, exist_ok=True)
    for fn in FILES.values():
        path = os.path.join(DATA_DIR, fn)
        if not os.path.exists(path):
            with open(path, 'w', encoding='utf-8') as f:
                json.dump([], f)

def load(name: str):
    ensure()
    with open(os.path.join(DATA_DIR, FILES[name]), 'r', encoding='utf-8') as f:
        return json.load(f)

def save(name: str, data):
    ensure()
    with open(os.path.join(DATA_DIR, FILES[name]), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
